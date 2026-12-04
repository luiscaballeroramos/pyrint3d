# Arquitectura

Aplicación personal en Python y Streamlit. El registro de proyectos e intentos
está implementado; comparación, diagnóstico y despliegue en la nube siguen
pendientes.

## Enfoque

**Monolito modular**: una aplicación organizada por funcionalidades.
Las capas globales dispersan cada funcionalidad; los microservicios añaden
complejidad innecesaria. Separar servicios solo ante necesidades medidas.

## Interfaz y plantilla

Streamlit se ejecuta en el ordenador y se abre desde el navegador. La base
actual escucha solo en el propio ordenador y permite seleccionar fotos ya
existentes. El acceso desde móvil y la captura directa por cámara quedan para
más adelante y requieren configuración segura.

El [workspace común](../../apps.code-workspace) agrupa las aplicaciones y sus
repositorios de datos y soporte. `streamlit-template` se instala como dependencia
local; incluirlo en el workspace no lo instala por sí solo.

## Módulos

| Módulo | Responsabilidad |
| --- | --- |
| Registro | Proyectos, intentos, evaluación, notas y problemas |
| Catálogos | Impresoras y materiales reutilizables |
| Archivos | Modelos, configuraciones y fotos |
| Comparación | Historial, filtros y diferencias entre intentos |
| Diagnóstico | Hipótesis explicadas, pruebas y resultados |

## Datos esenciales

- Un proyecto agrupa intentos; marcar uno como referencia queda pendiente.
- Cada intento conserva ajustes, unidades y una instantánea de impresora/material;
  editar catálogos no altera el historial.
- Son obligatorios el nombre del proyecto y la impresora y el material del intento.
- Cada intento recoge resultado y notas; los adjuntos referencian archivos.
- El diagnóstico y la vinculación de pruebas quedan pendientes.
- Distinguir datos desconocidos de cero; usar identificadores estables y migraciones.

## Código y dependencias

El arranque está en `app.py`; `pyrint3d/registro.py` contiene el modelo y las
operaciones, `pyrint3d/interfaz.py` la interfaz, y `pyrint3d/copias.py` las
copias. Esta estructura adicional es orientativa para cuando crezca la aplicación:

```text
src/
  app/              arranque y composición
  ui/               interfaz
  modules/          registro, catalogos, archivos, comparacion, diagnostico
  infrastructure/   persistencia, almacenamiento e importadores futuros
tests/
```

La UI llama casos de uso; el dominio no depende de UI ni infraestructura.
Infraestructura implementa los contratos de los módulos; `app` conecta las piezas.
Comparación y diagnóstico consultan registro mediante interfaces, no sus tablas.
Diagnóstico coordina pruebas y nuevos intentos; registro no depende de diagnóstico.
Evitar ciclos y capas sin utilidad.

## Fiabilidad y crecimiento

- Conservar originales; notificar fallos y recuperar guardados incompletos.
- Respaldar y restaurar conjuntamente registros y adjuntos.
- Conservar los datos; no se ha decidido implementar el borrado.
- Paginar consultas, cargar archivos bajo demanda e indexar según el uso.
- Importadores futuros validan formatos y usan los casos de uso existentes.
- Sincronización y multiusuario requieren diseño propio; no se implementan ahora.

## Estudio de almacenamiento

`spoty-data` guarda CSV en un repositorio propio. Una acción valida los datos y
publica commits; su código actual es específico de Spotify. Un envío aceptado
no confirma que se haya guardado, y reemplazar varios CSV localmente no es una
transacción única.

| Alternativa | Ventaja | Límite para Pyrint3D |
| --- | --- | --- |
| CSV/JSON locales | Legibles, sin servidor, similares a `spoty-data` | Relaciones, búsquedas y escrituras consistentes requieren código propio |
| SQLite local | Transacciones y consultas sin servidor | Un escritor a la vez; los adjuntos necesitan gestión aparte |
| Parquet/DuckDB | Útiles para análisis de grandes conjuntos | Menos adecuados para edición interactiva frecuente |
| PostgreSQL u otra base servidor | Consultas y concurrencia multiusuario | Instalación, operación y copias más complejas |
| Base documental remota | Datos flexibles y acceso desde varios clientes | Servicio, costes y políticas de privacidad adicionales |

| Ubicación | Ventaja | Límite |
| --- | --- | --- |
| Carpeta local en Pyrint3D | Simple y disponible sin red | Requiere protección y copia independiente |
| Repositorio Git de datos, compartido o por aplicación | Versionado y separación del código | Sincronización y conflictos; Git no es copia independiente |
| Almacenamiento remoto de objetos | Adecuado para fotos y modelos | Requiere servicio, control de acceso y copia de metadatos |

Git puede versionar registros y archivos, pero las fotos y modelos grandes
aumentan su historial: GitHub
[limita el tamaño de archivos](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).

**Decisión actual:** `data-core` comparte operaciones, no datos ni modelos.
Spoty conserva sus CSV; su lectura y escritura compartidas son optativas y aún
no están activadas.

La interfaz de Pyrint3D sigue usando Git privado **sin cifrado propio** y
adjuntos de hasta 20 MiB. Su ZIP cubre solo ese sistema y admite hasta 64 MiB.
La nueva API, independiente de la interfaz, cifra los proyectos en Git y los
adjuntos grandes en una carpeta local; conserva un diario cifrado para recuperar
publicaciones inciertas. Necesita una copia independiente, no incluida en el ZIP.

La publicación y recuperación incierta pasaron una prueba sintética en una rama
privada temporal. No se han probado datos reales ni restauración; Git no
sustituye una copia.

Pendiente: distribución de dependencias en Cloud, permisos reales, copia y
restauración reales, borrado y acceso móvil. Referencia: [HTTPS en Streamlit](https://docs.streamlit.io/develop/concepts/configuration/https-support).

Prioridades y validación: [plan de desarrollo](plan-desarrollo.md).
