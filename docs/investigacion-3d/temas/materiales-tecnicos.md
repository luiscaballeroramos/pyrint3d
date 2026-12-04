# Materiales técnicos y cargados

[Índice](../README.md) · [Límites KE](ender-3-v3-ke.md#perfil-y-límites-de-serie)

**No son certificaciones de compatibilidad KE.** Separar temperatura, superficie, humedad, abrasión y equipo adicional.
D: recomendaciones documentadas; ninguna impresión física propia.

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| TEC-001 | Nylon con receta Prusa de cama 110 C | No trasladarla a KE de serie; buscar producto con requisitos completos compatibles, no solo temperatura de boquilla admisible. | [M27](../fuentes.md#m27), [C01](../fuentes.md#c01) |
| TEC-002 | Nylon con fibra deforma menos | No extrapolar a nylon puro: formulación cambia contracción y requisitos; seguir necesitando secado y boquilla adecuada a la carga. | [M27](../fuentes.md#m27), [M06](../fuentes.md#m06) |
| TEC-003 | Elegir policarbonato para KE | PC y PC Blend no son equivalentes; receta Prusa de cama 110-115 C excede KE. No dar compatibilidad por disponer de 300 C. | [M28](../fuentes.md#m28), [C01](../fuentes.md#c01) |
| TEC-004 | Fiberlogy PP no pega al PEI habitual | Usar superficie específica PP o cinta PP indicada por fabricante; más temperatura no reemplaza compatibilidad química de la base. | [M29](../fuentes.md#m29) |
| TEC-005 | Ficha PP muestra Vicat 110 C | No usarlo como temperatura de servicio: Fiberlogy también publica HDT de 51 C a 1.8 MPa. Son ensayos distintos. | [M29](../fuentes.md#m29) |
| TEC-006 | Quieres PVA/BVOH como soporte en KE | Requiere estrategia multimaterial compatible; asignarlo en Orca no crea segundo extrusor ni cambio automático. Evaluar equipo/proceso antes de comprar. | [M30](../fuentes.md#m30) |
| TEC-007 | Soporte soluble deja restos insolubles | Considerar contaminación por polímero principal durante cambios; revisar purga antes de aumentar temperatura del agua. | [M30](../fuentes.md#m30) |
| TEC-008 | PVA/BVOH seco al inicio pero falla después | Mantenerlo protegido durante impresión, no solo almacenado antes; humedad favorece mala adhesión, atascos y enredo. | [M30](../fuentes.md#m30) |
| TEC-009 | Panchroma Luminous parece PLA normal | Sus aditivos luminosos son abrasivos: requiere boquilla endurecida; revisar también desgaste de tubos/arrastre, no únicamente temperatura. | [M31](../fuentes.md#m31) |
| TEC-010 | woodFill para pieza caliente | Es compuesto PLA/PHA con fibras, no madera maciza; colorFabb declara Tg de 55 C. No inferir resistencia térmica por aspecto. | [M32](../fuentes.md#m32) |
| TEC-011 | PETG con fibra de carbono para resistencia | Revisar el producto: Prusa describe su PETG Carbon Fiber black como estético. La fibra por sí sola no certifica mejora mecánica. | [M43](../fuentes.md#m43) |
| TEC-012 | Pieza PA-CF trabaja tras absorber humedad | Comparar propiedades acondicionadas, no solo recién impresas: el PA6-CF ensayado perdió rigidez/resistencia y ganó tenacidad. No extrapolar a otra formulación. | [E36](../fuentes.md#e36) |
