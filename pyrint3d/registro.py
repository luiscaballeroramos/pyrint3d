"""Modelo y operaciones de registro sobre el contrato de data-core."""

import hashlib
import io
import json
import math
import re
import uuid
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import PurePosixPath
from typing import BinaryIO

from data_core import DataStore, MAX_FILE_BYTES, PublicationConflict, StorageError
from PIL import Image, UnidentifiedImageError


ROOT = "pyrint3d"
PROJECTS = f"{ROOT}/projects"
FILES = f"{ROOT}/files"
FORMATS = {".stl", ".3mf", ".gcode", ".jpg", ".jpeg", ".png"}
PHOTOS = {".jpg", ".jpeg", ".png"}
SETTINGS = {
    "boquilla_mm": "Boquilla (mm)",
    "altura_capa_mm": "Altura de capa (mm)",
    "temperatura_boquilla_c": "Temperatura de boquilla (°C)",
    "temperatura_cama_c": "Temperatura de cama (°C)",
    "velocidad_mm_s": "Velocidad (mm/s)",
    "flujo": "Flow ratio",
    "pressure_advance": "Pressure Advance",
}


def new_id() -> str:
    return uuid.uuid4().hex


def _id(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[a-f0-9]{32}", value):
        raise ValueError("Identificador de registro inválido.")
    return value


def _text(value: str, label: str, *, required: bool = False, limit: int = 10000) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{label} debe ser texto.")
    value = value.strip()
    if (required and not value) or len(value) > limit:
        raise ValueError(f"{label} debe contener entre {1 if required else 0} y {limit} caracteres.")
    return value


@dataclass
class Attachment:
    id: str
    name: str
    size: int
    sha256: str

    @property
    def path(self) -> str:
        return f"{FILES}/{_id(self.id)}"

    @property
    def is_photo(self) -> bool:
        return PurePosixPath(self.name).suffix.lower() in PHOTOS

    def validate(self, *, allow_large: bool = False) -> None:
        _id(self.id)
        name = _text(self.name, "Nombre del archivo", required=True, limit=255)
        if name != self.name or "/" in name or "\\" in name or PurePosixPath(name).suffix.lower() not in FORMATS:
            raise ValueError("Nombre o formato de archivo no admitido.")
        if type(self.size) is not int or self.size <= 0 or (
            not allow_large and self.size > MAX_FILE_BYTES
        ):
            if allow_large:
                raise ValueError("El archivo debe tener al menos 1 byte.")
            raise ValueError("El archivo debe tener entre 1 byte y 20 MiB.")
        if not isinstance(self.sha256, str) or not re.fullmatch(r"[a-f0-9]{64}", self.sha256):
            raise ValueError("Huella del archivo inválida.")


@dataclass
class Attempt:
    id: str
    printer: str
    material: str
    date: str = ""
    result: str = "Pendiente"
    comments: str = ""
    settings: dict[str, float | None] = field(default_factory=dict)
    attachments: list[Attachment] = field(default_factory=list)

    def validate(self, *, allow_large: bool = False) -> None:
        _id(self.id)
        self.printer = _text(self.printer, "Impresora", required=True, limit=160)
        self.material = _text(self.material, "Material", required=True, limit=160)
        self.comments = _text(self.comments, "Comentarios")
        if not isinstance(self.date, str):
            raise ValueError("La fecha no es válida.")
        if self.date:
            try:
                date.fromisoformat(self.date)
            except ValueError as error:
                raise ValueError("La fecha debe tener formato AAAA-MM-DD.") from error
        if self.result not in ("Pendiente", "Éxito", "Parcial", "Fallida"):
            raise ValueError("Resultado no válido.")
        if not isinstance(self.settings, dict) or set(self.settings) - set(SETTINGS):
            raise ValueError("Ajustes desconocidos.")
        for key, value in self.settings.items():
            if value is not None and (
                type(value) not in (int, float)
                or not math.isfinite(value)
                or value < 0
                or (key in ("boquilla_mm", "altura_capa_mm", "flujo") and value == 0)
            ):
                raise ValueError(f"Valor no válido para {SETTINGS[key]}.")
        if not isinstance(self.attachments, list):
            raise ValueError("Lista de adjuntos no válida.")
        for attachment in self.attachments:
            if not isinstance(attachment, Attachment):
                raise ValueError("Adjunto no válido.")
            attachment.validate(allow_large=allow_large)
        if len({item.id for item in self.attachments}) != len(self.attachments):
            raise ValueError("Adjuntos duplicados.")


@dataclass
class Project:
    id: str
    name: str
    description: str = ""
    attempts: list[Attempt] = field(default_factory=list)
    version: int = 1

    @property
    def path(self) -> str:
        return f"{PROJECTS}/{_id(self.id)}.json"

    def validate(self, *, allow_large: bool = False) -> None:
        _id(self.id)
        if type(self.version) is not int or self.version != 1:
            raise ValueError("Versión de proyecto no compatible.")
        self.name = _text(self.name, "Nombre del proyecto", required=True, limit=160)
        self.description = _text(self.description, "Descripción")
        if not isinstance(self.attempts, list):
            raise ValueError("Lista de intentos no válida.")
        for attempt in self.attempts:
            if not isinstance(attempt, Attempt):
                raise ValueError("Intento no válido.")
            attempt.validate(allow_large=allow_large)
        if len({item.id for item in self.attempts}) != len(self.attempts):
            raise ValueError("Intentos duplicados.")
        ids = [file.id for attempt in self.attempts for file in attempt.attachments]
        if len(ids) != len(set(ids)):
            raise ValueError("Adjuntos repetidos en el proyecto.")


def encode_project(project: Project, *, allow_large: bool = False) -> bytes:
    project.validate(allow_large=allow_large)
    data = json.dumps(asdict(project), ensure_ascii=False, indent=2, allow_nan=False).encode("utf-8")
    if len(data) > MAX_FILE_BYTES:
        raise ValueError("El registro supera el límite de 20 MiB.")
    return data


def decode_project(data: bytes, path: str, *, allow_large: bool = False) -> Project:
    try:
        obj = json.loads(data.decode("utf-8"))
        attempts = []
        for item in obj.pop("attempts"):
            attachments = [Attachment(**attachment) for attachment in item.pop("attachments")]
            attempts.append(Attempt(**item, attachments=attachments))
        project = Project(**obj, attempts=attempts)
        project.validate(allow_large=allow_large)
        if project.path != path:
            raise ValueError("La ruta no coincide con el identificador.")
        return project
    except (UnicodeError, json.JSONDecodeError, KeyError, TypeError, AttributeError, ValueError) as error:
        raise StorageError(f"Proyecto inválido o incompatible: {path}.") from error


def _validate_photo(name: str, source: BinaryIO) -> None:
    ext = PurePosixPath(name).suffix.lower()
    if ext in PHOTOS:
        try:
            with Image.open(source) as image:
                expected = "PNG" if ext == ".png" else "JPEG"
                if image.format != expected or image.width * image.height > 50_000_000:
                    raise ValueError(f"La imagen {name} tiene formato o dimensiones no válidos.")
                image.verify()
        except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as error:
            raise ValueError(f"La imagen {name} no es válida o supera los límites de seguridad.") from error


def make_attachment(name: str, data: bytes) -> Attachment:
    if not isinstance(data, bytes):
        raise ValueError("El archivo debe contener datos binarios.")
    attachment = Attachment(new_id(), name, len(data), hashlib.sha256(data).hexdigest())
    attachment.validate()
    _validate_photo(name, io.BytesIO(data))
    return attachment


def verified_file(store: DataStore, revision: str, attachment: Attachment) -> bytes:
    attachment.validate()
    data = store.read(revision, attachment.path)
    if len(data) != attachment.size or hashlib.sha256(data).hexdigest() != attachment.sha256:
        raise StorageError(f"El archivo {attachment.name} no coincide con su registro.")
    return data


def list_projects(store: DataStore, revision: str) -> list[Project]:
    return [
        decode_project(store.read(revision, path), path)
        for path in store.list_paths(revision, PROJECTS)
    ]


@dataclass
class PendingWrite:
    revision: str
    changes: dict[str, bytes]
    message: str

    def is_published(self, store: DataStore) -> bool:
        current = store.head()
        paths = set(store.list_paths(current, ROOT))
        return all(path in paths and store.read(current, path) == data for path, data in self.changes.items())

    def publish(self, store: DataStore) -> str:
        if self.is_published(store):
            return store.head()
        if store.head() != self.revision:
            raise PublicationConflict("Los datos han cambiado; conserva el formulario y revisa el conflicto.")
        return store.publish(self.revision, self.changes, self.message)

    def rebase_if_unchanged(self, store: DataStore) -> None:
        current = store.head()
        original_paths = set(store.list_paths(self.revision, ROOT))
        current_paths = set(store.list_paths(current, ROOT))
        for path in self.changes:
            if (path in original_paths) != (path in current_paths):
                raise PublicationConflict("El mismo registro o adjunto ha cambiado; no se puede combinar automáticamente.")
            if path in original_paths and store.read(self.revision, path) != store.read(current, path):
                raise PublicationConflict("El mismo registro o adjunto ha cambiado; no se puede combinar automáticamente.")
        self.revision = current


def prepare_write(revision: str, project: Project, files: dict[str, bytes] | None = None) -> PendingWrite:
    files = files or {}
    referenced = {attachment.path: attachment for attempt in project.attempts for attachment in attempt.attachments}
    for path, content in files.items():
        attachment = referenced.get(path)
        if attachment is None or len(content) != attachment.size or hashlib.sha256(content).hexdigest() != attachment.sha256:
            raise ValueError("Los adjuntos no coinciden con el proyecto.")
    changes = {project.path: encode_project(project), **files}
    return PendingWrite(revision, changes, "Actualizar registro Pyrint3D")
