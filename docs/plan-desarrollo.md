# Plan de desarrollo

Uso personal local con Python y Streamlit. La pantalla inicial utiliza
`streamlit-template`, incluido en el espacio de trabajo.
[Arquitectura propuesta](arquitectura.md).
Cada fase depende de la anterior y se valida con impresiones reales.

| Fase | Entrega | Criterio de salida |
| --- | --- | --- |
| 0 — Decisiones | Persistencia, privacidad, adjuntos y respaldo; estudiar código común con `spoty-data` | Representar un caso real y resolver lo necesario para P0 |
| P0 — Registro | Proyectos, intentos, catálogos, evaluación, fotos y recuperación | Registrar, reabrir y restaurar una impresión con sus adjuntos |
| P1 — Comparación | Historial, filtros, diferencias e intento de referencia | Identificar cambios y datos faltantes entre dos intentos |
| P2 — Diagnóstico | Reglas e historial; hipótesis explicadas y seguimiento de pruebas | Vincular recomendación, nuevo intento y resultado sin prometer una solución |
| Posterior | Investigar importación 3MF/G-code; valorar sincronización | Definir alcance y validación propios según necesidades reales |

P0 es el primer flujo útil; P1 y P2 completan el alcance inicial.
Antes de cada fase se concretan sus campos, reglas y criterios pendientes.
El nombre del proyecto, la impresora y el material son obligatorios; se
conservarán los datos y no se ha decidido el borrado.
La forma de incorporar imágenes y el acceso móvil se concretarán más adelante.

## Comprobaciones imprescindibles

- Editar catálogos no cambia intentos anteriores.
- Comparar distingue datos ausentes de cero.
- Los fallos de archivos son visibles; los originales permanecen intactos.
- Restaurar recupera registros y adjuntos y detecta ausencias.
- Con el acceso móvil configurado, registrar un intento y asociarle una foto.
- El diagnóstico conserva contexto, incertidumbre y resultado de la prueba.

El respaldo debe funcionar antes de guardar información irremplazable.
La pantalla inicial está creada; las funcionalidades del plan siguen pendientes.
