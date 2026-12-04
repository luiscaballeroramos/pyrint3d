"""Interfaz de registro y gestión de copias de seguridad."""

import json

import streamlit as st
from data_core import DataStore, GitHubGitStore, PublicationConflict, RequestsGitHubTransport, StorageError

from pyrint3d.copias import MAX_BACKUP_BYTES, create_backup, prepare_restore
from pyrint3d.registro import (
    FORMATS,
    SETTINGS,
    Attempt,
    PendingWrite,
    Project,
    decode_project,
    list_projects,
    make_attachment,
    new_id,
    prepare_write,
    verified_file,
)


def get_store() -> DataStore | None:
    try:
        config = st.secrets.get("data_core")
    except FileNotFoundError:
        return None
    if config is None:
        return None
    try:
        owner = config["owner"]
        repository = config["repository"]
        token = config["token"]
        branch = config.get("branch", "main")
    except (KeyError, TypeError) as error:
        raise ValueError("Configuración data_core incompleta: owner, repository y token son obligatorios.") from error
    return GitHubGitStore(owner, repository, RequestsGitHubTransport(lambda: token), branch=branch)


def _go(screen: str, **state: object) -> None:
    st.session_state.screen = screen
    for key, value in state.items():
        st.session_state[key] = value
    st.rerun()


def _try_pending(store: DataStore) -> None:
    pending: PendingWrite = st.session_state.pending_write
    try:
        pending.publish(store)
    except PublicationConflict:
        st.error("El repositorio cambió desde que abriste el formulario. Tus datos siguen aquí; revisa el conflicto antes de descartarlos.")
    except (StorageError, ValueError) as error:
        st.error(f"No se pudo confirmar el guardado: {error}")
        st.warning("El resultado puede ser incierto. Verifica o reintenta la misma operación; no crees otra copia del registro.")
    else:
        del st.session_state.pending_write
        st.session_state.notice = "Guardado confirmado."
        _go("Inicio")


def _queue(store: DataStore, operation: PendingWrite) -> None:
    st.session_state.pending_write = operation
    _try_pending(store)


def _pending_panel(store: DataStore) -> bool:
    if "pending_write" not in st.session_state:
        return False
    st.warning("Hay un guardado sin confirmar. No cierres esta sesión hasta resolverlo.")
    if st.button("Verificar o reintentar el mismo guardado"):
        _try_pending(store)
    pending: PendingWrite = st.session_state.pending_write
    with st.expander("Recuperar los datos del formulario"):
        for path, data in pending.changes.items():
            if path.endswith(".json"):
                project = decode_project(data, path)
                st.text_area("Datos pendientes", value=json.dumps(json.loads(data), ensure_ascii=False, indent=2), height=250)
                for attempt in project.attempts:
                    for attachment in attempt.attachments:
                        if attachment.path in pending.changes:
                            st.download_button(
                                f"Descargar {attachment.name}", pending.changes[attachment.path],
                                file_name=attachment.name, key=f"pending-{attachment.id}",
                            )
    if st.button("Comprobar si se puede guardar sobre la nueva revisión"):
        try:
            pending.rebase_if_unchanged(store)
            _try_pending(store)
        except (StorageError, ValueError) as error:
            st.error(f"No se puede combinar automáticamente: {error}")
    confirm_discard = st.checkbox("Entiendo que se descartarán los cambios locales pendientes")
    if st.button("Descartar los cambios locales pendientes", disabled=not confirm_discard):
        del st.session_state.pending_write
        st.session_state.notice = "Se descartó el formulario local. Comprueba el repositorio si el resultado era incierto."
        _go("Inicio")
    return True


def _open_project(store: DataStore, revision: str, project_id: str) -> Project:
    projects = list_projects(store, revision)
    for project in projects:
        if project.id == project_id:
            return project
    raise StorageError("No se encontró el proyecto en la revisión seleccionada.")


def _home(store: DataStore) -> None:
    revision = store.head()
    projects = list_projects(store, revision)
    st.subheader("Mis impresiones")
    left, right = st.columns(2)
    if left.button("Nuevo proyecto", use_container_width=True):
        _go("Proyecto nuevo", base_revision=revision)
    if right.button("Copia y restauración", use_container_width=True):
        _go("Copias")
    search = st.text_input("Buscar proyecto")
    matches = [project for project in projects if search.casefold() in project.name.casefold()]
    if not matches:
        st.info("No hay proyectos que mostrar.")
    for project in sorted(matches, key=lambda item: item.name.casefold()):
        if st.button(f"{project.name} · {len(project.attempts)} intento(s)", key=f"open-{project.id}"):
            _go("Detalle", project_id=project.id)


def _detail(store: DataStore) -> None:
    revision = store.head()
    project = _open_project(store, revision, st.session_state.project_id)
    if st.button("← Proyectos"):
        _go("Inicio")
    st.subheader(project.name)
    if project.description:
        st.write(project.description)
    left, right = st.columns(2)
    if left.button("Editar proyecto", use_container_width=True):
        _go("Editar proyecto", base_revision=revision)
    if right.button("Nuevo intento", use_container_width=True):
        _go("Nuevo intento", base_revision=revision)
    if not project.attempts:
        st.info("Este proyecto todavía no tiene intentos.")
    for attempt in project.attempts:
        with st.container(border=True):
            st.markdown(f"**{attempt.date or 'Sin fecha'} · {attempt.result}**")
            st.write(f"Impresora: {attempt.printer} · Material: {attempt.material}")
            if attempt.comments:
                st.write(attempt.comments)
            settings = [f"{SETTINGS[key]}: {value}" for key, value in attempt.settings.items() if value is not None]
            if settings:
                st.caption(" · ".join(settings))
            if st.button("Editar intento", key=f"edit-{attempt.id}"):
                _go("Editar intento", attempt_id=attempt.id, base_revision=revision)
            for attachment in attempt.attachments:
                key = f"loaded-{attachment.id}"
                st.write(f"📎 {attachment.name} ({attachment.size} bytes)")
                if st.button("Cargar adjunto", key=f"load-{attachment.id}"):
                    st.session_state[key] = verified_file(store, revision, attachment)
                if key in st.session_state:
                    content = st.session_state[key]
                    if attachment.is_photo:
                        st.image(content, caption=attachment.name)
                    st.download_button(
                        "Descargar original", data=content, file_name=attachment.name,
                        key=f"download-{attachment.id}",
                    )


def _project_form(store: DataStore, editing: bool) -> None:
    revision = st.session_state.base_revision
    project = _open_project(store, revision, st.session_state.project_id) if editing else Project(new_id(), "")
    st.subheader("Editar proyecto" if editing else "Nuevo proyecto")
    if st.button("Cancelar"):
        _go("Detalle" if editing else "Inicio")
    with st.form("project-form"):
        name = st.text_input("Nombre del proyecto *", value=project.name, max_chars=160)
        description = st.text_area("Descripción", value=project.description, max_chars=10000)
        submitted = st.form_submit_button("Guardar proyecto")
    if submitted:
        try:
            project.name = name
            project.description = description
            _queue(store, prepare_write(revision, project))
        except ValueError as error:
            st.error(str(error))


def _numeric(value: str, label: str) -> float | None:
    if not value.strip():
        return None
    try:
        return float(value.strip().replace(",", "."))
    except ValueError as error:
        raise ValueError(f"{label} debe ser un número o quedar vacío.") from error


def _attempt_form(store: DataStore, editing: bool) -> None:
    revision = st.session_state.base_revision
    project = _open_project(store, revision, st.session_state.project_id)
    if editing:
        attempt = next((item for item in project.attempts if item.id == st.session_state.attempt_id), None)
        if attempt is None:
            raise StorageError("No se encontró el intento en la revisión seleccionada.")
    else:
        attempt = Attempt(new_id(), "", "")
    st.subheader("Editar intento" if editing else "Nuevo intento")
    st.caption(f"Proyecto: {project.name}")
    if st.button("Cancelar"):
        _go("Detalle")
    with st.form("attempt-form"):
        printer = st.text_input("Impresora *", value=attempt.printer, max_chars=160)
        material = st.text_input("Material *", value=attempt.material, max_chars=160)
        date_text = st.text_input("Fecha (AAAA-MM-DD, opcional)", value=attempt.date)
        choices = ["Pendiente", "Éxito", "Parcial", "Fallida"]
        result = st.selectbox("Resultado", choices, index=choices.index(attempt.result))
        comments = st.text_area("Comentarios", value=attempt.comments, max_chars=10000)
        st.markdown("**Ajustes conocidos**")
        settings = {}
        for key, label in SETTINGS.items():
            value = attempt.settings.get(key)
            settings[key] = st.text_input(label, value="" if value is None else str(value), key=f"setting-{key}")
        st.caption("Formatos: STL, 3MF, G-code, JPEG y PNG. Máximo 20 MiB por archivo y 64 MiB por envío.")
        files = st.file_uploader(
            "Añadir fotos y archivos", type=[ext.lstrip(".") for ext in sorted(FORMATS)],
            accept_multiple_files=True,
        )
        if editing and attempt.attachments:
            st.caption("Se conservan los adjuntos existentes: " + ", ".join(item.name for item in attempt.attachments))
        submitted = st.form_submit_button("Guardar intento")
    if submitted:
        try:
            if sum(upload.size for upload in files) > MAX_BACKUP_BYTES:
                raise ValueError("El envío supera el límite total de 64 MiB.")
            attempt.printer = printer
            attempt.material = material
            attempt.date = date_text.strip()
            attempt.result = result
            attempt.comments = comments
            attempt.settings = {key: _numeric(value, SETTINGS[key]) for key, value in settings.items()}
            new_files = {}
            for upload in files:
                content = upload.getvalue()
                attachment = make_attachment(upload.name, content)
                attempt.attachments.append(attachment)
                new_files[attachment.path] = content
            if not editing:
                project.attempts.append(attempt)
            _queue(store, prepare_write(revision, project, new_files))
        except ValueError as error:
            st.error(str(error))


def _backup(store: DataStore) -> None:
    if st.button("← Proyectos"):
        _go("Inicio")
    st.subheader("Copia y restauración")
    st.write("La copia incluye registros y adjuntos de una revisión. Guárdala en un lugar privado e independiente.")
    st.caption("Límite: 64 MiB comprimidos y sin comprimir. Una copia mayor necesita otro procedimiento.")
    if st.button("Preparar copia"):
        revision = store.head()
        st.session_state.backup = (revision, create_backup(store, revision))
    if "backup" in st.session_state:
        revision, data = st.session_state.backup
        st.caption(f"Revisión incluida: {revision}. Prepara una copia nueva después de guardar cambios.")
        st.download_button("Descargar copia", data, file_name="pyrint3d-copia.zip", mime="application/zip")
    st.markdown("**Restaurar en un repositorio privado diferente**")
    st.caption("El destino debe tener una rama inicializada y no contener datos de Pyrint3D. No se sobrescriben registros.")
    with st.form("restore-form"):
        owner = st.text_input("Propietario del repositorio de destino")
        repository = st.text_input("Repositorio de destino")
        branch = st.text_input("Rama de destino", value="main")
        upload = st.file_uploader("Copia ZIP", type=["zip"])
        confirm = st.checkbox("Confirmo que es un destino privado separado y de prueba o vacío")
        submitted = st.form_submit_button("Restaurar copia")
    if submitted:
        try:
            config = st.secrets["data_core"]
            if owner.lower() == config["owner"].lower() and repository.lower() == config["repository"].lower():
                raise ValueError("El destino debe ser un repositorio distinto al de origen.")
            if not confirm or upload is None:
                raise ValueError("Selecciona una copia y confirma el destino.")
            if upload.size > MAX_BACKUP_BYTES:
                raise ValueError("La copia supera el límite de 64 MiB.")
            destination = GitHubGitStore(
                owner, repository, RequestsGitHubTransport(lambda: config["token"]), branch=branch,
            )
            operation = prepare_restore(destination, upload.getvalue())
            st.session_state.restore_pending = operation
            st.session_state.restore_destination = (owner, repository, branch)
            _try_restore()
        except (ValueError, StorageError, KeyError) as error:
            st.error(f"No se pudo preparar la restauración: {error}")
def _try_restore() -> None:
    owner, repository, branch = st.session_state.restore_destination
    token = st.secrets["data_core"]["token"]
    store = GitHubGitStore(owner, repository, RequestsGitHubTransport(lambda: token), branch=branch)
    try:
        st.session_state.restore_pending.publish(store)
    except (StorageError, ValueError) as error:
        st.error(f"No se pudo confirmar la restauración: {error}")
    else:
        del st.session_state.restore_pending
        del st.session_state.restore_destination
        st.success("Restauración confirmada en el destino. Comprueba la reapertura antes de utilizarla.")


def _restore_panel() -> bool:
    if "restore_pending" not in st.session_state:
        return False
    st.warning("Hay una restauración sin confirmar. Verifica la misma operación antes de continuar.")
    if st.button("Verificar o reintentar restauración"):
        _try_restore()
    if st.button("Descartar la restauración pendiente"):
        del st.session_state.restore_pending
        del st.session_state.restore_destination
        st.warning("Comprueba el destino: la restauración podría haberse completado.")
        st.rerun()
    return True


def render() -> None:
    st.session_state.setdefault("screen", "Inicio")
    if "notice" in st.session_state:
        st.success(st.session_state.pop("notice"))
    try:
        store = get_store()
        if store is None:
            st.info("Configura el repositorio privado y las credenciales de data-core para registrar impresiones.")
            st.caption("Consulta la preparación en el README. No se guardan datos hasta configurar el almacenamiento.")
            return
        if _restore_panel() or _pending_panel(store):
            return
        screen = st.session_state.screen
        if screen == "Inicio":
            _home(store)
        elif screen == "Detalle":
            _detail(store)
        elif screen in ("Proyecto nuevo", "Editar proyecto"):
            _project_form(store, screen == "Editar proyecto")
        elif screen in ("Nuevo intento", "Editar intento"):
            _attempt_form(store, screen == "Editar intento")
        elif screen == "Copias":
            _backup(store)
        else:
            st.error("La pantalla solicitada no existe.")
    except (StorageError, ValueError) as error:
        st.error(f"No se pueden cargar los datos: {error}")
