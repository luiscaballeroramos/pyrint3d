# Plan de desarrollo

Uso personal con Python y Streamlit; desarrollo local y despliegue Cloud posterior. La pantalla utiliza
`streamlit-template`, incluido en el espacio de trabajo.
[Arquitectura propuesta](arquitectura.md).
Cada fase depende de la anterior y se valida con impresiones reales.

| Fase | Entrega | Criterio de salida |
| --- | --- | --- |
| 0 — Configuración | Repositorios privados, permisos y respaldo real; validar `data-core` | Configurar y probar dónde se guardan y recuperan registros y archivos |
| P0 — Registro | Proyectos, intentos, evaluación, adjuntos y copia | Implementado con pruebas simuladas; falta verificar con repositorios privados reales |
| P1 — Comparación | Historial, filtros, diferencias e intento de referencia | Identificar cambios y datos faltantes entre dos intentos |
| P2 — Diagnóstico | Reglas e historial; hipótesis explicadas y seguimiento de pruebas | Vincular recomendación, nuevo intento y resultado sin prometer una solución |
| Posterior | Cloud, importación 3MF/G-code y sincronización | Distribuir dependencias y verificar privacidad, persistencia y recuperación en Cloud |

P0 es el primer flujo útil; P1 y P2 completan el alcance inicial.
Antes de cada fase se concretan sus campos, reglas y criterios pendientes.
El nombre del proyecto, la impresora y el material son obligatorios; se
conservarán los datos y no se ha decidido el borrado.
La forma de incorporar imágenes y el acceso móvil se concretarán más adelante.

## Comprobaciones imprescindibles

- Editar catálogos no cambia intentos anteriores.
- Comparar distingue datos ausentes de cero.
- Los fallos de archivos son visibles; los originales permanecen intactos.
- Una copia completa recupera registros y adjuntos y detecta ausencias.
- Con el acceso móvil configurado, registrar un intento y asociarle una foto.
- El diagnóstico conserva contexto, incertidumbre y resultado de la prueba.

El respaldo debe funcionar antes de guardar información irremplazable.
El registro y la copia se han implementado y probado con almacenamiento simulado.
La configuración real y la restauración real siguen pendientes; la copia de la
interfaz está limitada a 64 MiB comprimidos y sin comprimir. La API cifrada
independiente aún no está conectada a la interfaz ni incluida en esa copia.
