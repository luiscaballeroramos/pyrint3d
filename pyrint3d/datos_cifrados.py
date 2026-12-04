"""Almacenamiento cifrado de Pyrint3D, independiente de la interfaz."""

import base64
import binascii
import hashlib
import io
import json
import re
import tempfile
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import BinaryIO

from data_core import (
    MAX_FILE_BYTES,
    BinaryReader,
    BinaryWriter,
    DataStore,
    FileStore,
    GitHubGitStore,
    LocalFileStore,
    PublicationConflict,
    StorageError,
)
from data_core.crypto import DecryptionError, PasswordCipher, new_salt

from pyrint3d.registro import (
    PROJECTS,
    Attachment,
    Project,
    _id,
    _validate_photo,
    decode_project,
    encode_project,
    new_id,
)


ROOT = "pyrint3d-encrypted"
CONFIG = f"{ROOT}/vault.json"
PROJECT_ROOT = f"{ROOT}/projects"
OPERATION_ROOT = f"{ROOT}/operations"
_CHECK = b"pyrint3d encrypted storage v1"
_CHUNK_BYTES = 1024 * 1024
_MAX_JOURNAL_BYTES = 2 * MAX_FILE_BYTES
_TRAILER = "\n\nCo-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"


def _json_bytes(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def _json_object(data: bytes) -> dict:
    try:
        value = json.loads(data.decode("utf-8"))
    except (UnicodeError, json.JSONDecodeError):
        raise StorageError("Los datos cifrados tienen un formato inválido.") from None
    if not isinstance(value, dict):
        raise StorageError("Los datos cifrados tienen un formato inválido.")
    return value


def _base64(value: object) -> bytes:
    if not isinstance(value, str):
        raise StorageError("Los datos cifrados tienen un formato inválido.")
    try:
        return base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error):
        raise StorageError("Los datos cifrados tienen un formato inválido.") from None


def _encrypt_bytes(cipher: PasswordCipher, data: bytes, path: str) -> bytes:
    output = io.BytesIO()
    cipher.encrypt(io.BytesIO(data), output, context=path.encode("ascii"))
    return output.getvalue()


class _BoundedBuffer:
    def __init__(self, limit: int):
        self._buffer = io.BytesIO()
        self.limit = limit

    def write(self, data: bytes | bytearray | memoryview) -> int:
        if self._buffer.tell() + len(data) > self.limit:
            raise StorageError("Los datos cifrados superan el límite permitido.")
        return self._buffer.write(data)

    def getvalue(self) -> bytes:
        return self._buffer.getvalue()


def _decrypt_bytes(cipher: PasswordCipher, source: BinaryReader, path: str, limit: int) -> bytes:
    output = _BoundedBuffer(limit)
    cipher.decrypt(source, output, context=path.encode("ascii"))
    return output.getvalue()


def _position(source: BinaryIO) -> int:
    try:
        position = source.tell()
        source.seek(position)
    except (AttributeError, OSError, TypeError, ValueError):
        raise ValueError("El archivo debe permitir lectura y posicionamiento.") from None
    if type(position) is not int or position < 0:
        raise ValueError("La posición del archivo no es válida.")
    return position


def _seek(source: BinaryIO, position: int) -> None:
    try:
        source.seek(position)
    except (OSError, TypeError, ValueError):
        raise StorageError("No se pudo volver al inicio del archivo.") from None


def _validate_source(name: str, source: BinaryIO) -> None:
    _seek(source, 0)
    try:
        _validate_photo(name, source)
    except ValueError:
        raise ValueError("La imagen no es válida o supera los límites de seguridad.") from None
    finally:
        _seek(source, 0)


class _HashingReader:
    def __init__(self, source: BinaryIO):
        self.source = source
        self.size = 0
        self.digest = hashlib.sha256()

    def read(self, size: int = _CHUNK_BYTES) -> bytes:
        try:
            data = self.source.read(size)
        except (OSError, ValueError):
            raise StorageError("No se pudo leer el archivo de origen.") from None
        if not isinstance(data, bytes) or len(data) > size:
            raise ValueError("El archivo debe proporcionar datos binarios por bloques.")
        self.size += len(data)
        self.digest.update(data)
        return data


class _Discard:
    def write(self, data: bytes | bytearray | memoryview) -> int:
        return len(data)


def describe_attachment(name: str, source: BinaryIO) -> Attachment:
    """Describir el archivo completo conservando la posición original."""
    attachment = Attachment(new_id(), name, 1, "0" * 64)
    attachment.validate(allow_large=True)
    position = _position(source)
    try:
        _validate_source(name, source)
        reader = _HashingReader(source)
        while reader.read(_CHUNK_BYTES):
            pass
        attachment.size = reader.size
        attachment.sha256 = reader.digest.hexdigest()
        attachment.validate(allow_large=True)
        return attachment
    finally:
        _seek(source, position)


def _check_stores(store: DataStore, files: FileStore) -> None:
    if isinstance(store, GitHubGitStore) and store.allow_public:
        raise ValueError("Pyrint3D necesita un repositorio privado.")
    if isinstance(files, LocalFileStore):
        for directory in (files.root, *files.root.parents):
            git = directory / ".git"
            if git.exists() or git.is_symlink():
                raise ValueError("Los archivos locales deben estar fuera de Git.")


def _preserve_existing(previous: Project, updated: Project) -> None:
    attempts = {attempt.id: attempt for attempt in updated.attempts}
    for old in previous.attempts:
        current = attempts.get(old.id)
        if current is None:
            raise ValueError("No se pueden eliminar intentos existentes.")
        attachments = {attachment.id: attachment for attachment in current.attachments}
        for attachment in old.attachments:
            if attachments.get(attachment.id) != attachment:
                raise ValueError("No se pueden eliminar ni modificar adjuntos existentes.")


class EncryptedRepository:
    def __init__(self, store: DataStore, files: FileStore, cipher: PasswordCipher, vault_id: str):
        _check_stores(store, files)
        self._store = store
        self._files = files
        self._cipher = cipher
        self._vault_id = _id(vault_id)

    @classmethod
    def initialize(cls, store: DataStore, files: FileStore, password: str) -> "EncryptedRepository":
        _check_stores(store, files)
        revision = store.head()
        if store.list_paths(revision, ROOT):
            raise StorageError("El repositorio cifrado ya contiene datos.")
        salt = new_salt()
        cipher = PasswordCipher(password, salt)
        vault_id = new_id()
        config = _json_bytes({
            "version": 1,
            "id": vault_id,
            "salt": salt.hex(),
            "check": base64.b64encode(
                _encrypt_bytes(cipher, _CHECK, f"{CONFIG}/{vault_id}/{salt.hex()}")
            ).decode("ascii"),
        })
        published = store.publish(revision, {CONFIG: config}, "Inicializar datos cifrados" + _TRAILER)
        if store.read(published, CONFIG) != config:
            raise StorageError("No se pudo confirmar la inicialización del repositorio cifrado.")
        return cls(store, files, cipher, vault_id)

    @classmethod
    def unlock(cls, store: DataStore, files: FileStore, password: str) -> "EncryptedRepository":
        _check_stores(store, files)
        if not isinstance(password, str) or not password:
            raise ValueError("Se necesita una contraseña.")
        revision = store.head()
        config_data = store.read(revision, CONFIG)
        if len(config_data) > 4096:
            raise StorageError("La configuración cifrada es demasiado grande.")
        config = _json_object(config_data)
        if set(config) != {"version", "id", "salt", "check"} or type(config["version"]) is not int or config["version"] != 1:
            raise StorageError("La configuración cifrada no es compatible.")
        try:
            vault_id = _id(config["id"])
            salt = bytes.fromhex(config["salt"])
            cipher = PasswordCipher(password, salt)
        except (TypeError, ValueError):
            raise StorageError("La configuración cifrada no es válida.") from None
        check = _decrypt_bytes(
            cipher, io.BytesIO(_base64(config["check"])),
            f"{CONFIG}/{vault_id}/{salt.hex()}", 1024,
        )
        if check != _CHECK:
            raise DecryptionError("La contraseña o la configuración cifrada no son válidas.")
        return cls(store, files, cipher, vault_id)

    def _project_path(self, project_id: str) -> str:
        return f"{PROJECT_ROOT}/{_id(project_id)}.enc"

    def _operation_path(self, operation_id: str) -> str:
        return f"{OPERATION_ROOT}/{_id(operation_id)}"

    def _asset_path(self, attachment_id: str) -> str:
        return f"vaults/{self._vault_id}/assets/{_id(attachment_id)}"

    def _journal_path(self, operation_id: str) -> str:
        return f"vaults/{self._vault_id}/pending/{_id(operation_id)}"

    def read_project(self, project_id: str, revision: str | None = None) -> Project:
        revision = self._store.head() if revision is None else revision
        path = self._project_path(project_id)
        encrypted = self._store.read(revision, path)
        data = _decrypt_bytes(self._cipher, io.BytesIO(encrypted), path, MAX_FILE_BYTES)
        return decode_project(data, f"{PROJECTS}/{_id(project_id)}.json", allow_large=True)

    def list_projects(self, revision: str | None = None) -> list[Project]:
        revision = self._store.head() if revision is None else revision
        projects = []
        for path in self._store.list_paths(revision, PROJECT_ROOT):
            match = re.fullmatch(re.escape(PROJECT_ROOT) + r"/([a-f0-9]{32})\.enc", path)
            if match is None:
                raise StorageError("El repositorio contiene una ruta de proyecto inválida.")
            projects.append(self.read_project(match.group(1), revision))
        return projects

    def read_attachment(self, attachment: Attachment, destination: BinaryWriter) -> None:
        attachment.validate(allow_large=True)
        path = self._asset_path(attachment.id)
        with self._files.open(path) as encrypted:
            self._cipher.decrypt(
                encrypted, destination, context=path.encode("ascii"),
                expected_size=attachment.size, expected_sha256=attachment.sha256,
            )

    def _stage_attachment(self, attachment: Attachment, source: BinaryIO) -> None:
        position = _position(source)
        path = self._asset_path(attachment.id)
        try:
            _validate_source(attachment.name, source)
            reader = _HashingReader(source)
            try:
                with tempfile.TemporaryFile(mode="w+b") as encrypted:
                    self._cipher.encrypt(reader, encrypted, context=path.encode("ascii"))
                    if reader.size != attachment.size or reader.digest.hexdigest() != attachment.sha256:
                        raise ValueError("El archivo de origen no coincide con sus metadatos.")
                    encrypted.seek(0)
                    self._files.put_new(path, encrypted)
            except OSError:
                raise StorageError("No se pudo preparar el archivo cifrado.") from None
            self.read_attachment(attachment, _Discard())
        finally:
            _seek(source, position)

    def prepare_write(
        self,
        revision: str,
        project: Project,
        sources: Mapping[str, BinaryIO] | None = None,
    ) -> "EncryptedPendingWrite":
        if not isinstance(revision, str) or not revision:
            raise ValueError("Se necesita una revisión de datos.")
        if not isinstance(project, Project):
            raise ValueError("Se necesita un proyecto válido.")
        if sources is None:
            sources = {}
        if not isinstance(sources, Mapping):
            raise ValueError("Los archivos de origen deben estar asociados a sus identificadores.")
        if self._store.head() != revision:
            raise PublicationConflict("Los datos han cambiado; revisa el conflicto.")
        data = encode_project(project, allow_large=True)
        snapshot = decode_project(data, project.path, allow_large=True)
        project_path = self._project_path(snapshot.id)
        existing = self._store.list_paths(revision, project_path)
        if existing and existing != [project_path]:
            raise StorageError("La ruta del proyecto cifrado no es un archivo.")
        previous = self.read_project(snapshot.id, revision) if existing else None
        if previous is not None:
            _preserve_existing(previous, snapshot)
        attachments = {
            attachment.id: attachment
            for attempt in snapshot.attempts for attachment in attempt.attachments
        }
        old_ids = {
            attachment.id
            for attempt in previous.attempts for attachment in attempt.attachments
        } if previous is not None else set()
        if set(sources) != set(attachments) - old_ids:
            raise ValueError("Se necesita un archivo de origen para cada adjunto nuevo.")
        for attachment_id in attachments:
            path = self._asset_path(attachment_id)
            paths = self._files.list_paths(path)
            if attachment_id in old_ids:
                if paths != [path]:
                    raise StorageError("Falta un adjunto local cifrado.")
            elif paths:
                raise StorageError("El identificador del adjunto ya está ocupado.")
        encrypted_project = _encrypt_bytes(self._cipher, data, project_path)
        if len(encrypted_project) > MAX_FILE_BYTES:
            raise ValueError("El registro cifrado supera el límite de 20 MiB.")
        operation_id = new_id()
        operation_path = self._operation_path(operation_id)
        journal_path = self._journal_path(operation_id)
        if self._store.list_paths(revision, operation_path) or self._files.list_paths(journal_path):
            raise StorageError("El identificador de operación ya está ocupado.")
        for attachment_id, source in sources.items():
            self._stage_attachment(attachments[attachment_id], source)
        marker = _encrypt_bytes(self._cipher, _json_bytes({
            "version": 1,
            "id": operation_id,
            "project": snapshot.id,
            "sha256": hashlib.sha256(encrypted_project).hexdigest(),
        }), operation_path)
        journal = _json_bytes({
            "version": 1,
            "id": operation_id,
            "revision": revision,
            "project": snapshot.id,
            "project_blob": base64.b64encode(encrypted_project).decode("ascii"),
            "marker_blob": base64.b64encode(marker).decode("ascii"),
        })
        encrypted_journal = _encrypt_bytes(self._cipher, journal, journal_path)
        self._files.put_new(journal_path, io.BytesIO(encrypted_journal))
        return self.resume(operation_id)

    def pending_operations(self) -> list[str]:
        prefix = f"vaults/{self._vault_id}/pending"
        result = []
        for path in self._files.list_paths(prefix):
            match = re.fullmatch(re.escape(prefix) + r"/([a-f0-9]{32})", path)
            if match is None:
                raise StorageError("El diario cifrado contiene una ruta inválida.")
            result.append(match.group(1))
        return sorted(result)

    def resume(self, operation_id: str) -> "EncryptedPendingWrite":
        operation_id = _id(operation_id)
        journal_path = self._journal_path(operation_id)
        with self._files.open(journal_path) as source:
            journal_data = _decrypt_bytes(self._cipher, source, journal_path, _MAX_JOURNAL_BYTES)
        journal = _json_object(journal_data)
        if (
            set(journal) != {"version", "id", "revision", "project", "project_blob", "marker_blob"}
            or type(journal["version"]) is not int or journal["version"] != 1
            or journal["id"] != operation_id
            or not isinstance(journal["revision"], str) or not journal["revision"]
        ):
            raise StorageError("El diario cifrado no es compatible.")
        try:
            project_id = _id(journal["project"])
        except ValueError:
            raise StorageError("El diario cifrado no es compatible.") from None
        project_path = self._project_path(project_id)
        project_blob = _base64(journal["project_blob"])
        marker_blob = _base64(journal["marker_blob"])
        if len(project_blob) > MAX_FILE_BYTES or len(marker_blob) > 4096:
            raise StorageError("El diario cifrado supera el límite permitido.")
        marker_path = self._operation_path(operation_id)
        marker = _json_object(_decrypt_bytes(self._cipher, io.BytesIO(marker_blob), marker_path, 4096))
        if marker != {
            "version": 1,
            "id": operation_id,
            "project": project_id,
            "sha256": hashlib.sha256(project_blob).hexdigest(),
        }:
            raise StorageError("La operación cifrada no coincide con su diario.")
        data = _decrypt_bytes(self._cipher, io.BytesIO(project_blob), project_path, MAX_FILE_BYTES)
        project = decode_project(data, f"{PROJECTS}/{project_id}.json", allow_large=True)
        return EncryptedPendingWrite(
            self, operation_id, journal["revision"], project, project_blob, marker_blob,
        )


@dataclass(repr=False)
class EncryptedPendingWrite:
    _repository: EncryptedRepository
    operation_id: str
    _revision: str
    _project: Project
    _project_blob: bytes
    _marker_blob: bytes

    def _verify_attachments(self) -> None:
        for attempt in self._project.attempts:
            for attachment in attempt.attachments:
                self._repository.read_attachment(attachment, _Discard())

    def _clear_journal(self) -> None:
        path = self._repository._journal_path(self.operation_id)
        try:
            paths = self._repository._files.list_paths(path)
            if paths and paths != [path]:
                raise StorageError("La ruta del diario no es un archivo.")
            if paths:
                self._repository._files.delete(path)
        except StorageError:
            raise StorageError("El guardado se confirmó, pero no se pudo limpiar el diario local.") from None

    def publish(self) -> str:
        store = self._repository._store
        marker_path = self._repository._operation_path(self.operation_id)
        current = store.head()
        paths = store.list_paths(current, marker_path)
        if paths:
            if paths != [marker_path] or store.read(current, marker_path) != self._marker_blob:
                raise StorageError("La operación existente no coincide con el diario cifrado.")
            self._verify_attachments()
            self._clear_journal()
            return current
        if current != self._revision:
            raise PublicationConflict("Los datos han cambiado; conserva la operación y revisa el conflicto.")
        self._verify_attachments()
        published = store.publish(self._revision, {
            self._repository._project_path(self._project.id): self._project_blob,
            marker_path: self._marker_blob,
        }, "Actualizar registro cifrado" + _TRAILER)
        if store.read(published, marker_path) != self._marker_blob:
            raise StorageError("No se pudo confirmar la operación cifrada.")
        self._clear_journal()
        return published
