# Preparación avanzada

[Índice](../README.md) · [Perfiles y archivos](perfiles-archivos.md)

OrcaSlicer; comprobar opciones en la versión instalada. No se modifican perfiles reales.

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| PRE-001 | Una importación contiene varias mallas | `Split to Parts` conserva partes dentro del objeto; `Split to Objects` crea objetos separados. Elegir según manipulación y ajustes deseados. | [O35](../fuentes.md#o35) |
| PRE-002 | Comparar ajustes entre copias | No usar instancias enlazadas como si fueran independientes: comparten tamaño, partes y ajustes; pueden variar posición y rotación. | [O35](../fuentes.md#o35) |
| PRE-003 | Reforzar solo alrededor de un tornillo | Usar modificador local para paredes/relleno; un volumen negativo elimina material, no lo refuerza. Comprobar intersección en Preview. | [O37](../fuentes.md#o37) |
| PRE-004 | Ajuste distinto solo en cierta altura | Usar rango de altura para parámetros admitidos; no todos los ajustes globales permiten sobrescritura por región. Revisar capas resultantes. | [O37](../fuentes.md#o37) |
| PRE-005 | Imprimir objetos uno tras otro | Verificar espacio real de cabezal y travesaño; no reducir valores de clearance para silenciar advertencias de colisión. | [O34](../fuentes.md#o34), [O36](../fuentes.md#o36) |
| PRE-006 | Objeto alto impide modo secuencial | Revisar orden: solo el último puede usar toda la altura nominal. Aun así comprobar separaciones y geometría real del equipo. | [O34](../fuentes.md#o34) |
| PRE-007 | Preparar un jarrón sin costura | `Spiral vase` convierte modelo sólido en pared única con base; no ofrece la resistencia de una pieza de varias paredes. | [O34](../fuentes.md#o34) |
| PRE-008 | Espiral suave pierde fidelidad geométrica | Reducir `Max XY Smoothing` si deforma el contorno; suavidad y exactitud compiten. Revisar también uso de extrusión relativa. | [O34](../fuentes.md#o34) |
| PRE-009 | Desaparecen agujeros intencionados | Revisar `Slicing Mode`: `Close Holes` cierra huecos XY deliberadamente; no es una reparación neutra de cualquier modelo. | [O34](../fuentes.md#o34) |
