# Arquitectura

Propuesta para uso personal local. La base de Pyrint3D es una aplicación web
vacía en Python y Streamlit; las funcionalidades descritas siguen pendientes.

## Enfoque

**Monolito modular**: una aplicación organizada por funcionalidades.
Las capas globales dispersan cada funcionalidad; los microservicios añaden
complejidad innecesaria. Separar servicios solo ante necesidades medidas.

## Interfaz y plantilla

Streamlit se ejecuta en el ordenador y se abre desde el navegador. La base
actual escucha solo en el propio ordenador. Se busca que más adelante el
registro también pueda hacerse desde el móvil y permita incorporar fotos
mediante cámara o selección de archivos. Para acceder desde el móvil, la
aplicación debe estar en marcha y la conexión debe configurarse de forma segura.
La cámara del navegador requiere un contexto seguro, normalmente HTTPS, y
permiso de la persona usuaria. Esto no implica vigilancia continua.

El [espacio de trabajo](pyrint3d.code-workspace) agrupa este proyecto y
`streamlit-template` como carpetas hermanas. La pantalla inicial reutiliza el
componente de distribución y el tema de la plantilla. Esta se instala como
dependencia local; compartir espacio de trabajo no la instala por sí solo y los
cambios en la plantilla requieren reinstalarla y reiniciar la aplicación.

## Módulos

| Módulo | Responsabilidad |
| --- | --- |
| Registro | Proyectos, intentos, evaluación, notas y problemas |
| Catálogos | Impresoras y materiales reutilizables |
| Archivos | Modelos, configuraciones y fotos |
| Comparación | Historial, filtros y diferencias entre intentos |
| Diagnóstico | Hipótesis explicadas, pruebas y resultados |

## Datos esenciales

- Un proyecto agrupa intentos y puede marcar uno como referencia.
- Cada intento conserva ajustes, unidades y una instantánea de impresora/material;
  editar catálogos no altera el historial.
- Son obligatorios el nombre del proyecto y la impresora y el material del intento.
- La evaluación recoge resultado, notas y problemas; los adjuntos referencian archivos.
- El diagnóstico conserva contexto, origen e incertidumbre de sus hipótesis.
- Una prueba vincula el cambio previsto, el nuevo intento y su conclusión.
- Distinguir datos desconocidos de cero; usar identificadores estables y migraciones.

## Código y dependencias

La base actual está en `app.py`. Esta estructura es orientativa para cuando
crezca la aplicación:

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

Una carpeta dentro del proyecto **no implica** subirla a Git. Git puede versionar
CSV, pero las fotos y modelos grandes requieren otra estrategia: GitHub
[limita el tamaño de archivos](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).

**Dirección a evaluar:** datos separados por aplicación y operaciones comunes
solo si se identifica reutilización real; los esquemas y reglas siguen siendo
propios de cada aplicación. Un paquete común no exige un único repositorio de
datos ni cambiar `spoty-data`. CSV facilita inspección; SQLite simplifica
relaciones y transacciones locales. Aún no se ha elegido entre ellos.

Los datos deben ser privados o cifrados. Un repositorio privado restringe acceso,
pero no equivale a cifrado con claves propias. Cifrar también implica proteger
las claves y conservar una forma de recuperación; perderlas puede impedir
restaurar los datos. No publicar datos o fotos hasta acordar protección,
ubicación y permisos. La copia debe incluir metadatos y archivos y guardarse
aparte; Git por sí solo no garantiza recuperación.

Pendiente: formato y ubicación, privacidad/cifrado, copias, adjuntos, borrado y
acceso móvil. Referencias: [SQLite](https://sqlite.org/whentouse.html) y
[HTTPS en Streamlit](https://docs.streamlit.io/develop/concepts/configuration/https-support).

Prioridades y validación: [plan de desarrollo](plan-desarrollo.md).
