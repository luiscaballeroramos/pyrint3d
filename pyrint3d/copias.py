"""Copia y restauración de una revisión completa, sin extraer rutas a disco."""

import hashlib
import io
import json
import zipfile

from data_core import DataStore, MAX_FILE_BYTES, StorageError, validate_path

from pyrint3d.registro import FILES, PROJECTS, ROOT, PendingWrite, decode_project


MAX_BACKUP_BYTES = 64 * 1024 * 1024
MANIFEST = "manifest.json"


def _validate_snapshot(files: dict[str, bytes]) -> None:
    references = {}
    for path, data in files.items():
        validate_path(path)
        if not path.startswith(ROOT + "/") or len(data) > MAX_FILE_BYTES:
            raise ValueError("La copia contiene una ruta o archivo no válido.")
        if path.startswith(PROJECTS + "/"):
            project = decode_project(data, path)
            for attempt in project.attempts:
                for attachment in attempt.attachments:
                    if attachment.path in references:
                        raise ValueError("Un adjunto aparece en varios registros.")
                    references[attachment.path] = attachment
        elif not path.startswith(FILES + "/"):
            raise ValueError("La copia contiene una ruta desconocida.")
    assets = {path for path in files if path.startswith(FILES + "/")}
    if assets != set(references):
        raise ValueError("La copia contiene adjuntos ausentes o sin referencia.")
    for path, attachment in references.items():
        data = files[path]
        if len(data) != attachment.size or hashlib.sha256(data).hexdigest() != attachment.sha256:
            raise ValueError("La copia contiene un adjunto corrupto.")


def create_backup(store: DataStore, revision: str) -> bytes:
    files = {}
    total = 0
    for path in store.list_paths(revision, ROOT):
        data = store.read(revision, path)
        total += len(data)
        if total > MAX_BACKUP_BYTES:
            raise ValueError("La copia supera el límite de 64 MiB sin comprimir.")
        files[path] = data
    _validate_snapshot(files)
    manifest = {
        "version": 1,
        "revision": revision,
        "files": {
            path: {"size": len(data), "sha256": hashlib.sha256(data).hexdigest()}
            for path, data in sorted(files.items())
        },
    }
    manifest_data = json.dumps(manifest, ensure_ascii=False).encode("utf-8")
    if total + len(manifest_data) > MAX_BACKUP_BYTES:
        raise ValueError("La copia y su manifiesto superan el límite de 64 MiB sin comprimir.")
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(MANIFEST, manifest_data)
        for path, data in sorted(files.items()):
            archive.writestr(path, data)
    result = buffer.getvalue()
    if len(result) > MAX_BACKUP_BYTES:
        raise ValueError("La copia supera el límite de 64 MiB comprimidos.")
    return result


def read_backup(data: bytes) -> dict[str, bytes]:
    if not isinstance(data, bytes) or len(data) > MAX_BACKUP_BYTES:
        raise ValueError("La copia supera el límite de 64 MiB.")
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            entries = archive.infolist()
            names = [entry.filename for entry in entries]
            if (
                len(names) != len(set(names))
                or MANIFEST not in names
                or sum(entry.file_size for entry in entries) > MAX_BACKUP_BYTES
                or any(entry.is_dir() for entry in entries)
            ):
                raise ValueError("La copia contiene entradas duplicadas o demasiado grandes.")
            manifest = json.loads(archive.read(MANIFEST).decode("utf-8"))
            if not isinstance(manifest, dict) or manifest.get("version") != 1 or not isinstance(manifest.get("files"), dict):
                raise ValueError("Manifiesto de copia no compatible.")
            expected = manifest["files"]
            if set(names) != {MANIFEST, *expected}:
                raise ValueError("El contenido no coincide con el manifiesto.")
            files = {}
            for path, info in expected.items():
                validate_path(path)
                if not isinstance(info, dict) or type(info.get("size")) is not int or not 0 <= info["size"] <= MAX_FILE_BYTES:
                    raise ValueError("Tamaño de archivo inválido en la copia.")
                entry = archive.getinfo(path)
                if entry.file_size != info["size"]:
                    raise ValueError("El tamaño del archivo no coincide.")
                content = archive.read(path)
                if hashlib.sha256(content).hexdigest() != info.get("sha256"):
                    raise ValueError("La huella del archivo no coincide.")
                files[path] = content
    except (zipfile.BadZipFile, UnicodeError, json.JSONDecodeError, KeyError, RuntimeError, NotImplementedError) as error:
        raise ValueError("No se puede leer la copia de seguridad.") from error
    _validate_snapshot(files)
    return files


def prepare_restore(store: DataStore, data: bytes) -> PendingWrite:
    files = read_backup(data)
    if not files:
        raise ValueError("La copia no contiene registros para restaurar.")
    revision = store.head()
    if store.list_paths(revision, ROOT):
        raise StorageError("El destino ya contiene datos de Pyrint3D; no se sobrescribirán.")
    return PendingWrite(revision, files, "Restaurar copia Pyrint3D")
