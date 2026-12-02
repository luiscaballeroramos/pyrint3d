# Pyrint3D

Aplicación personal local para registrar impresiones 3D, comparar intentos y
diagnosticar problemas. Complementa Orca Slicer; no lo sustituye.

## Alcance inicial

- Proyectos e intentos con impresora, material, ajustes y archivos.
- Evaluación con notas, fotos y etiquetas de problemas.
- Historial y comparación de intentos.
- Diagnóstico con reglas e historial; seguimiento de pruebas y resultados.

Registrar debe ser rápido. Las recomendaciones explican motivos e incertidumbre;
la persona decide los cambios. Los originales y perfiles no se modifican automáticamente.

## Tecnología inicial

La base es una aplicación web local en Python y Streamlit. Por ahora muestra
una pantalla vacía; el registro, el acceso móvil y las fotos están pendientes.

La aplicación utiliza el componente de distribución del proyecto independiente
`streamlit-template`, incluido en el espacio de trabajo. Se instala como
dependencia desde la carpeta hermana. Añadirla al espacio de trabajo no la
instala por sí solo; después de cambiar la plantilla hay que volver a instalar
las dependencias y reiniciar la aplicación para aplicar los cambios.

## Preparación y ejecución en Windows

Se necesita Python 3.10 o posterior y los repositorios `pyrint3d` y
`streamlit-template` en carpetas hermanas. Abre una terminal en la carpeta
`pyrint3d` y ejecuta:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

La dirección local aparece en la terminal. Para detener la aplicación, pulsa
**Ctrl+C**. No es necesario activar el entorno; para que VS Code lo utilice
también, selecciona `.venv\Scripts\python.exe` con **Python: Select Interpreter**.

La aplicación escucha solo en el propio ordenador. El acceso desde el móvil,
HTTPS y los permisos de cámara se configurarán y probarán más adelante.

Para comprobar la pantalla inicial:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Fuera del primer alcance

Control de impresoras, vigilancia por cámara, integración profunda con Blender
y aprendizaje automático propio. Sincronización e importación quedan para después.

## Documentación

- [Flujo de trabajo](docs/workflow.md).
- [Arquitectura](docs/arquitectura.md): módulos, datos y decisiones pendientes.
- [Plan de desarrollo](docs/plan-desarrollo.md): fases y validación.
- [Espacio de trabajo](docs/pyrint3d.code-workspace): agrupa Pyrint3D y la
  plantilla en carpetas hermanas.
