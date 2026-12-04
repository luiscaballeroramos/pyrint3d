import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from data_core import GitHubGitStore, LocalFileStore, MAX_FILE_BYTES, PublicationConflict, StorageError
from data_core.crypto import DecryptionError
from PIL import Image

from pyrint3d.datos_cifrados import CONFIG, EncryptedRepository, describe_attachment
from pyrint3d.registro import Attempt, Project, new_id
from test_registro import FakeStore


PASSWORD = "synthetic passphrase"


class NetworkStore(FakeStore):
    def __init__(self):
        super().__init__()
        self.offline = False

    def head(self):
        if self.offline:
            raise StorageError("Synthetic network failure.")
        return super().head()


class LimitedSource(io.BytesIO):
    def read(self, size=-1):
        if size < 0 or size > 1024 * 1024:
            raise AssertionError("A whole-file read was attempted.")
        return super().read(size)


class HashSink:
    def __init__(self):
        self.size = 0
        self.digest = hashlib.sha256()

    def write(self, data):
        self.size += len(data)
        self.digest.update(data)
        return len(data)


class EncryptedRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.store = NetworkStore()
        self.files = LocalFileStore(Path(self.directory.name) / "assets")
        self.repository = EncryptedRepository.initialize(self.store, self.files, PASSWORD)

    def project_with_attachment(self, content=b"synthetic model"):
        source = LimitedSource(content)
        attachment = describe_attachment("nombre-sensible.stl", source)
        attempt = Attempt(new_id(), "Synthetic printer", "PLA", attachments=[attachment])
        project = Project(new_id(), "Proyecto sensible", attempts=[attempt])
        return project, attachment, source

    def test_round_trip_hides_records_and_filenames_and_preserves_history(self):
        project, attachment, source = self.project_with_attachment()
        operation = self.repository.prepare_write(
            self.store.head(), project, {attachment.id: source},
        )
        first = operation.publish()
        self.assertEqual(source.getvalue(), b"synthetic model")
        for path, data in self.store.revisions[first].items():
            self.assertNotIn("sensible", path)
            self.assertNotIn(b"Proyecto sensible", data)
            self.assertNotIn(b"nombre-sensible.stl", data)
        for path in self.files.list_paths():
            self.assertNotIn("sensible", path)
            with self.files.open(path) as stored:
                self.assertNotIn(b"synthetic model", stored.read())

        loaded = self.repository.read_project(project.id)
        self.assertEqual(loaded.name, project.name)
        output = io.BytesIO()
        self.repository.read_attachment(loaded.attempts[0].attachments[0], output)
        self.assertEqual(output.getvalue(), source.getvalue())

        loaded.name = "Proyecto actualizado"
        self.repository.prepare_write(self.store.head(), loaded).publish()
        self.assertEqual(self.repository.read_project(project.id, first).name, project.name)
        self.assertEqual(self.repository.read_project(project.id).name, "Proyecto actualizado")

    def test_uncertain_publication_survives_restart_without_duplication(self):
        project, attachment, source = self.project_with_attachment()
        operation = self.repository.prepare_write(
            self.store.head(), project, {attachment.id: source},
        )
        self.store.fail_after_publish = True
        with self.assertRaises(StorageError):
            operation.publish()
        updated = self.repository.read_project(project.id)
        updated.name = "Edición posterior"
        self.repository.prepare_write(self.store.head(), updated).publish()
        expected = self.store.head()

        reopened = EncryptedRepository.unlock(self.store, self.files, PASSWORD)
        self.assertIn(operation.operation_id, reopened.pending_operations())
        self.assertEqual(reopened.resume(operation.operation_id).publish(), expected)
        self.assertEqual(len(reopened.list_projects()), 1)
        self.assertEqual(reopened.read_project(project.id).name, "Edición posterior")
        self.assertEqual(reopened.pending_operations(), [])
        self.assertEqual(operation.publish(), expected)

    def test_offline_and_conflicting_publications_are_not_reported_as_saved(self):
        project = Project(new_id(), "Proyecto")
        self.store.offline = True
        with self.assertRaises(StorageError):
            self.repository.prepare_write("1", project)
        self.assertEqual(self.files.list_paths(), [])
        self.store.offline = False
        operation = self.repository.prepare_write(self.store.head(), project)
        self.store.publish(self.store.head(), {"other/file": b"change"}, "Other")
        with self.assertRaises(PublicationConflict):
            operation.publish()
        self.assertEqual(self.repository.list_projects(), [])
        self.assertIn(operation.operation_id, self.repository.pending_operations())

    def test_wrong_password_and_corrupt_attachment_never_expose_content(self):
        with self.assertRaises(DecryptionError):
            EncryptedRepository.unlock(self.store, self.files, "wrong passphrase")
        project, attachment, source = self.project_with_attachment()
        operation = self.repository.prepare_write(
            self.store.head(), project, {attachment.id: source},
        )
        operation.publish()
        asset = next(path for path in self.files.list_paths() if "/assets/" in path)
        with self.files.open(asset) as stored:
            encrypted = stored.read()
        self.files.put(asset, io.BytesIO(encrypted[:-1]))
        output = io.BytesIO()
        with self.assertRaises(DecryptionError):
            self.repository.read_attachment(attachment, output)
        self.assertEqual(output.getvalue(), b"")

    def test_large_attachment_is_streamed_and_verified(self):
        content = b"x" * (MAX_FILE_BYTES + 1)
        project, attachment, source = self.project_with_attachment(content)
        operation = self.repository.prepare_write(
            self.store.head(), project, {attachment.id: source},
        )
        operation.publish()
        output = HashSink()
        self.repository.read_attachment(attachment, output)
        self.assertEqual(output.size, len(content))
        self.assertEqual(output.digest.digest(), hashlib.sha256(content).digest())

    def test_vault_identity_is_authenticated(self):
        config = json.loads(self.store.read(self.store.head(), CONFIG))
        config["id"] = new_id()
        self.store.publish(self.store.head(), {CONFIG: json.dumps(config).encode()}, "Tamper")
        with self.assertRaises(DecryptionError):
            EncryptedRepository.unlock(self.store, self.files, PASSWORD)

    def test_photo_validation_and_source_position(self):
        image = io.BytesIO()
        Image.new("RGB", (2, 2), "blue").save(image, format="PNG")
        image.seek(3)
        attachment = describe_attachment("foto.png", image)
        self.assertTrue(attachment.is_photo)
        self.assertEqual(image.tell(), 3)
        self.assertEqual(attachment.size, len(image.getvalue()))
        project = Project(
            new_id(), "Proyecto",
            attempts=[Attempt(new_id(), "Printer", "PLA", attachments=[attachment])],
        )
        self.repository.prepare_write(
            self.store.head(), project, {attachment.id: image},
        ).publish()
        self.assertEqual(image.tell(), 3)
        output = io.BytesIO()
        self.repository.read_attachment(attachment, output)
        self.assertEqual(output.getvalue(), image.getvalue())
        with self.assertRaises(ValueError):
            describe_attachment("foto.jpg", io.BytesIO(image.getvalue()))

    def test_model_source_position_is_preserved_and_entire_file_is_stored(self):
        project, attachment, source = self.project_with_attachment()
        source.seek(4)
        self.repository.prepare_write(
            self.store.head(), project, {attachment.id: source},
        ).publish()
        self.assertEqual(source.tell(), 4)
        output = io.BytesIO()
        self.repository.read_attachment(attachment, output)
        self.assertEqual(output.getvalue(), source.getvalue())

    def test_empty_password_is_rejected(self):
        with self.assertRaises(ValueError):
            EncryptedRepository.unlock(self.store, self.files, "")

    def test_missing_staged_attachment_prevents_publication(self):
        project, attachment, source = self.project_with_attachment()
        operation = self.repository.prepare_write(
            self.store.head(), project, {attachment.id: source},
        )
        asset = next(path for path in self.files.list_paths() if "/assets/" in path)
        self.files.delete(asset)
        with self.assertRaises(StorageError):
            operation.publish()
        self.assertEqual(self.repository.list_projects(), [])
        self.assertIn(operation.operation_id, self.repository.pending_operations())

    def test_concurrent_asset_or_journal_creation_is_never_overwritten(self):
        class RacingFiles(LocalFileStore):
            def __init__(self, root, category):
                super().__init__(root)
                self.category = f"/{category}/"
                self.injected = False

            def put_new(self, key, source):
                if self.category in key and not self.injected:
                    self.injected = True
                    super().put_new(key, io.BytesIO(b"concurrent"))
                super().put_new(key, source)

        for category in ("assets", "pending"):
            with self.subTest(category=category):
                files = RacingFiles(Path(self.directory.name) / category, category)
                repository = EncryptedRepository.unlock(self.store, files, PASSWORD)
                if category == "assets":
                    project, attachment, source = self.project_with_attachment()
                    sources = {attachment.id: source}
                else:
                    project, sources = Project(new_id(), "Proyecto"), {}
                revision = self.store.head()
                with self.assertRaises(StorageError):
                    repository.prepare_write(revision, project, sources)
                paths = files.list_paths()
                self.assertEqual(len(paths), 1)
                with files.open(paths[0]) as stored:
                    self.assertEqual(stored.read(), b"concurrent")
                self.assertEqual(self.store.head(), revision)
                self.assertEqual(repository.list_projects(), [])

    def test_changed_or_removed_attachments_cannot_overwrite_existing_data(self):
        project, attachment, source = self.project_with_attachment()
        with self.assertRaises(ValueError):
            self.repository.prepare_write(
                self.store.head(), project, {attachment.id: io.BytesIO(b"different")},
            )
        self.assertEqual(self.files.list_paths(), [])
        self.repository.prepare_write(
            self.store.head(), project, {attachment.id: source},
        ).publish()
        project.attempts[0].attachments.clear()
        with self.assertRaises(ValueError):
            self.repository.prepare_write(self.store.head(), project)

    def test_files_inside_git_and_public_store_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".git").mkdir()
            local = LocalFileStore(root / "assets")
            with self.assertRaises(ValueError):
                EncryptedRepository.initialize(NetworkStore(), local, PASSWORD)
        public = GitHubGitStore("demo", "data", lambda *_: None, allow_public=True)
        with self.assertRaises(ValueError):
            EncryptedRepository.initialize(public, self.files, PASSWORD)


if __name__ == "__main__":
    unittest.main()
