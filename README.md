# Pyrint3D

Aplicación personal local para registrar impresiones 3D, comparar intentos y
diagnosticar problemas. Complementa Orca Slicer; no lo sustituye.

La interfaz actual guarda registros y adjuntos **sin cifrado propio** mediante
`data-core` en un repositorio GitHub privado. Requiere configurar el repositorio
y las credenciales.

## Estado actual

- Crear, consultar y editar proyectos e intentos, con impresora, material,
  ajustes opcionales, resultado, comentarios, fotos y archivos.
- Descargar los originales y preparar una copia ZIP verificable para restaurar
  en otro repositorio privado.
- Pendiente: comparación automática, diagnóstico, etiquetas y acceso móvil
  desde una aplicación desplegada.

Registrar debe ser rápido. Las recomendaciones explican motivos e incertidumbre;
la persona decide los cambios. Los originales y perfiles no se modifican automáticamente.

## Tecnología inicial

La aplicación es una web local en Python y Streamlit; guarda en GitHub y
necesita conexión de red para leer o publicar. Sin configuración muestra una
pantalla informativa y no guarda datos. No hay modo offline.

`streamlit-template` se usa desde una carpeta hermana. `data-core` se instala
desde una revisión pública fija; el workspace no instala dependencias.

## API cifrada independiente

`pyrint3d.datos_cifrados` aún no está conectada a la interfaz. Cifra un JSON
por proyecto en Git y los adjuntos en una carpeta local fuera de Git; admite
archivos mayores de 20 MiB. La copia ZIP actual **no incluye estos datos**:
necesitan una copia independiente comprobada. La prueba sintética en rama
privada temporal pasó; la restauración real sigue pendiente. Perder la
contraseña impide recuperar los datos.

## Preparación y ejecución en Windows

Se necesita Python 3.10 o posterior y las carpetas hermanas `pyrint3d` y
`streamlit-template`. Abre una terminal en `pyrint3d` y ejecuta:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

La dirección local aparece en la terminal. Para detener la aplicación, pulsa
**Ctrl+C**. No es necesario activar el entorno; para que VS Code lo utilice
también, selecciona `.venv\Scripts\python.exe` con **Python: Select Interpreter**.

### Configurar el almacenamiento privado

1. Prepara un repositorio de datos **privado**, separado del código, con una
   rama inicializada. No utilices `spoty-data`.
2. Prepara una credencial GitHub con acceso mínimo necesario para leer y
   escribir ese repositorio. Guárdala fuera del código y no la compartas.
3. Crea `.streamlit\secrets.toml` en este proyecto, con tus propios valores:

   ```toml
   [data_core]
   owner = "PROPIETARIO"
   repository = "REPOSITORIO-PRIVADO"
   branch = "main"
   token = "CREDENCIAL"
   ```

   El archivo está excluido de Git. Nunca publiques valores reales; el token
   también debe tener acceso al repositorio de destino cuando restaures.
4. Reinicia Streamlit. Prueba primero con datos ficticios. El repositorio debe
   seguir siendo privado: un repositorio privado no equivale a cifrado con una
   clave propia.

La aplicación escucha solo en el propio ordenador. Streamlit Cloud y el acceso
móvil no se han configurado ni probado. `streamlit-template` sigue dependiendo
de la carpeta hermana y no está listo para Cloud. Configura los secretos
privados en la plataforma antes de desplegar.

### Archivos y copias

- Se aceptan STL, 3MF, G-code, JPEG y PNG; cada archivo admite hasta 20 MiB.
  Cada envío de adjuntos admite hasta 64 MiB en total. Los archivos se guardan
  sin modificación; no se ejecuta G-code.
- Las copias ZIP contienen los registros y adjuntos de una revisión, con
  hashes de integridad. El límite actual es **64 MiB comprimidos y también
  sin comprimir**, incluido el manifiesto. Si se supera, la app informa del
  error: todavía no ofrece copia o restauración desde la interfaz para volúmenes
  mayores.
- Descarga y guarda la copia fuera de Git, en un lugar privado. Para restaurarla,
  usa un segundo repositorio privado y rama inicializada, sin datos de Pyrint3D.
  No se sobrescriben registros. Comprueba los datos restaurados antes de
  depender de ellos; todavía no se ha probado con un repositorio real.
- Git conserva el historial, por lo que añadir o reemplazar binarios incrementa
  el tamaño del repositorio. Actualmente no hay borrado de registros ni
  eliminación definitiva del historial.
- Si un guardado falla o su resultado es incierto, no cierres la sesión: verifica
  la operación pendiente. Los formularios no guardados no sobreviven al cierre
  del navegador. Si hubo un conflicto, se pueden recuperar los datos mostrados
  y los archivos nuevos o intentar guardar cuando el registro no cambió.

Para comprobar la pantalla inicial:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Fuera del primer alcance

Control de impresoras, captura directa por cámara, vigilancia, integración
profunda con Blender y aprendizaje automático propio. Sincronización offline,
importación de ajustes y borrado quedan para después.

## Documentación

- [Biblioteca de investigación 3D](docs/investigacion-3d/README.md): consejos,
  fuentes y diagnóstico para OrcaSlicer, Ender-3 V3 KE y filamentos.
  [Plan de ampliación](docs/investigacion-3d/plan-investigacion.md).
- [Flujo de trabajo](docs/workflow.md).
- [Arquitectura](docs/arquitectura.md): módulos, datos y decisiones pendientes.
- [Plan de desarrollo](docs/plan-desarrollo.md): fases y validación.
- [Workspace común](../apps.code-workspace): incluye Pyrint3D, Spoty,
  spoty-data, data-core y la plantilla.
- [data-core](../data-core/README.md): contrato común; los datos de cada
  aplicación siguen separados.
