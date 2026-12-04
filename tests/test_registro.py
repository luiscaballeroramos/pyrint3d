import io
import unittest
import zipfile
from unittest.mock import patch

from data_core import MAX_FILE_BYTES, PublicationConflict, StorageError
from PIL import Image

from pyrint3d.copias import create_backup, prepare_restore, read_backup
from pyrint3d.registro import (
    Attempt,
    Project,
    decode_project,
    list_projects,
    make_attachment,
    new_id,
    prepare_write,
    verified_file,
)


class FakeStore:
    def __init__(self):
        self.revisions = {"0": {}}
        self.current = "0"
        self.fail_after_publish = False

    def head(self):
        return self.current

    def list_paths(self, revision, prefix=None):
        return sorted(
            path for path in self.revisions[revision]
            if prefix is None or path == prefix or path.startswith(prefix + "/")
        )

    def read(self, revision, path):
        try:
            return self.revisions[revision][path]
        except KeyError as error:
            raise StorageError("Archivo no encontrado.") from error

    def publish(self, expected_revision, changes, message):
        if expected_revision != self.current:
            raise PublicationConflict("Revisión modificada.")
        files = self.revisions[self.current].copy()
        for path, data in changes.items():
            if data is None:
                files.pop(path, None)
            else:
                files[path] = data
        self.current = str(len(self.revisions))
        self.revisions[self.current] = files
        if self.fail_after_publish:
            self.fail_after_publish = False
            raise StorageError("Resultado incierto.")
        return self.current


class RegistroTests(unittest.TestCase):
    def setUp(self):
        self.store = FakeStore()

    def project_with_attachment(self):
        content = b"example model"
        attachment = make_attachment("pieza.stl", content)
        first = Attempt(new_id(), "Ender-3 V3 KE", "PLA", settings={"flujo": None}, attachments=[attachment])
        project = Project(new_id(), "Soporte", attempts=[first])
        return project, attachment, content

    def test_create_reopen_edit_and_preserve_other_attempt_and_attachment(self):
        project, attachment, content = self.project_with_attachment()
        project.attempts.append(Attempt(new_id(), "Ender-3 V3 KE", "PETG", comments="Segundo"))
        prepare_write(self.store.head(), project, {attachment.path: content}).publish(self.store)
        loaded = list_projects(self.store, self.store.head())[0]
        self.assertEqual(verified_file(self.store, self.store.head(), loaded.attempts[0].attachments[0]), content)
        self.assertIsNone(loaded.attempts[0].settings["flujo"])
        loaded.attempts[0].comments = "Corregido"
        prepare_write(self.store.head(), loaded).publish(self.store)
        reopened = list_projects(self.store, self.store.head())[0]
        self.assertEqual(reopened.attempts[0].comments, "Corregido")
        self.assertEqual(reopened.attempts[1].comments, "Segundo")
        self.assertEqual(verified_file(self.store, self.store.head(), reopened.attempts[0].attachments[0]), content)

    def test_requires_project_printer_material_and_valid_settings(self):
        for project in (
            Project(new_id(), ""),
            Project(new_id(), "P", attempts=[Attempt(new_id(), "", "PLA")]),
            Project(new_id(), "P", attempts=[Attempt(new_id(), "KE", "")]),
            Project(new_id(), "P", attempts=[Attempt(new_id(), "KE", "PLA", settings={"flujo": -1})]),
            Project(new_id(), "P", attempts=[Attempt(new_id(), "KE", "PLA", date="2026-02-31")]),
        ):
            with self.subTest(project=project), self.assertRaises(ValueError):
                prepare_write(self.store.head(), project)

    def test_file_limits_formats_and_integrity(self):
        self.assertEqual(make_attachment("maximo.stl", b"x" * MAX_FILE_BYTES).size, MAX_FILE_BYTES)
        with self.assertRaisesRegex(ValueError, "20 MiB"):
            make_attachment("grande.stl", b"x" * (MAX_FILE_BYTES + 1))
        with self.assertRaises(ValueError):
            make_attachment("../file.stl", b"x")
        with self.assertRaises(ValueError):
            make_attachment("fake.png", b"not png")
        image = io.BytesIO()
        Image.new("RGB", (2, 2), "blue").save(image, format="PNG")
        self.assertTrue(make_attachment("foto.png", image.getvalue()).is_photo)
        with self.assertRaises(ValueError):
            make_attachment("fake.jpg", image.getvalue())
        project, attachment, content = self.project_with_attachment()
        with self.assertRaises(ValueError):
            prepare_write(self.store.head(), project, {attachment.path: b"incorrect"})
        prepare_write(self.store.head(), project, {attachment.path: content}).publish(self.store)
        self.store.revisions[self.store.head()][attachment.path] = b"corrupt"
        with self.assertRaises(StorageError):
            verified_file(self.store, self.store.head(), attachment)

    def test_conflict_does_not_overwrite(self):
        project = Project(new_id(), "Original")
        pending = prepare_write(self.store.head(), project)
        self.store.publish(self.store.head(), {"other": b"data"}, "Other")
        with self.assertRaises(PublicationConflict):
            pending.publish(self.store)
        self.assertNotIn(project.path, self.store.revisions[self.store.head()])

    def test_uncertain_publication_retry_is_idempotent(self):
        project = Project(new_id(), "P")
        pending = prepare_write(self.store.head(), project)
        self.store.fail_after_publish = True
        with self.assertRaises(StorageError):
            pending.publish(self.store)
        revision = self.store.head()
        self.assertEqual(pending.publish(self.store), revision)
        self.assertEqual(len(self.store.revisions), 2)

    def test_conflict_can_rebase_only_when_same_project_is_unchanged(self):
        project = Project(new_id(), "P")
        prepare_write(self.store.head(), project).publish(self.store)
        project.name = "Nueva versión"
        pending = prepare_write(self.store.head(), project)
        other = Project(new_id(), "Otro")
        prepare_write(self.store.head(), other).publish(self.store)
        pending.rebase_if_unchanged(self.store)
        pending.publish(self.store)
        self.assertEqual(len(list_projects(self.store, self.store.head())), 2)
        stale = prepare_write(self.store.head(), project)
        project.name = "Edición concurrente"
        prepare_write(self.store.head(), project).publish(self.store)
        with self.assertRaises(PublicationConflict):
            stale.rebase_if_unchanged(self.store)

    def test_invalid_project_fails_explicitly(self):
        with self.assertRaises(StorageError):
            decode_project(b"{}", "pyrint3d/projects/invalid.json")

    def test_backup_restores_full_consistent_snapshot(self):
        project, attachment, content = self.project_with_attachment()
        prepare_write(self.store.head(), project, {attachment.path: content}).publish(self.store)
        backup = create_backup(self.store, self.store.head())
        destination = FakeStore()
        operation = prepare_restore(destination, backup)
        operation.publish(destination)
        restored = list_projects(destination, destination.head())[0]
        self.assertEqual(restored.name, project.name)
        self.assertEqual(verified_file(destination, destination.head(), restored.attempts[0].attachments[0]), content)
        with self.assertRaises(StorageError):
            prepare_restore(destination, backup)

    def test_backup_rejects_missing_corrupt_and_unexpected_files(self):
        project, attachment, content = self.project_with_attachment()
        prepare_write(self.store.head(), project, {attachment.path: content}).publish(self.store)
        backup = create_backup(self.store, self.store.head())
        with zipfile.ZipFile(io.BytesIO(backup)) as source:
            entries = {name: source.read(name) for name in source.namelist()}
        entries[attachment.path] = b"tampered"
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            for name, value in entries.items():
                archive.writestr(name, value)
        with self.assertRaises(ValueError):
            read_backup(buffer.getvalue())
        del self.store.revisions[self.store.head()][attachment.path]
        with self.assertRaises(ValueError):
            create_backup(self.store, self.store.head())

    def test_backup_size_is_bounded(self):
        project, attachment, content = self.project_with_attachment()
        prepare_write(self.store.head(), project, {attachment.path: content}).publish(self.store)
        with patch("pyrint3d.copias.MAX_BACKUP_BYTES", 4), self.assertRaises(ValueError):
            create_backup(self.store, self.store.head())
        total = sum(len(data) for data in self.store.revisions[self.store.head()].values())
        with patch("pyrint3d.copias.MAX_BACKUP_BYTES", total), self.assertRaisesRegex(ValueError, "manifiesto"):
            create_backup(self.store, self.store.head())


if __name__ == "__main__":
    unittest.main()
