# Velocidad, caudal y aceleración

[Índice](../README.md) · [Calibración](calibracion.md)

FDM/OrcaSlicer; no son nuevos máximos para la KE. Evidencia D salvo C explícita.

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| VEL-001 | Estimar demanda de plástico | Usar aproximadamente `Q = velocidad × ancho × altura`, en mm³/s; Preview es más preciso por sección redondeada y Flow ratio. | [E02](../fuentes.md#e02), [O26](../fuentes.md#o26) |
| VEL-002 | Opción nueva `Volumetric speeds` | Leer unidades: cambia velocidades de mm/s a mm³/s. Según wiki requiere nightly o versión posterior a 2.5.1; no copiar cifras entre modos. | [O26](../fuentes.md#o26) |
| VEL-003 | Aceleraciones específicas no actúan | Revisar `Normal printing`: con cero, Orca no envía aceleraciones y desactiva esos ajustes; manda la configuración del firmware. | [O25](../fuentes.md#o25) |
| VEL-004 | Exterior vibra pero interior admite rapidez | Reducir aceleración de pared externa sin frenar todo el relleno; comprobar calidad y tiempo tras laminar. | [O25](../fuentes.md#o25) |
| VEL-005 | Aceleración expresada en porcentaje | Comprobar referencia: puentes usan aceleración exterior; relleno disperso usa la normal. El mismo porcentaje no implica igual mm/s². | [O25](../fuentes.md#o25) |
| VEL-006 | Pretendes ganar caudal con PA | PA redistribuye extrusión durante aceleración/frenado; no aumenta capacidad de fusión ni cantidad total extruida. Calibrar ambos límites por separado. | [K01](../fuentes.md#k01), [O07](../fuentes.md#o07) |
| VEL-007 | Copias un máximo de otro hotend | No trasladar máximos de V6/MK3s o Mosquito a KE: temperatura, material, boquilla, arrastre y entorno condicionan el resultado. | [E03](../fuentes.md#e03), [O03](../fuentes.md#o03), [E38](../fuentes.md#e38) |
| VEL-008 | Extrusor silencioso a velocidad alta | No usar ausencia de clics como prueba de caudal correcto; puede haber pérdida de extrusión antes de los saltos audibles. | [E03](../fuentes.md#e03), [O03](../fuentes.md#o03) |
| VEL-009 | Resultado obtenido extruyendo al aire | Confirmarlo con pieza impresa: extrusión libre y deposición contra otra capa tienen distinta resistencia. Mantener margen de caudal. | [E02](../fuentes.md#e02), [O03](../fuentes.md#o03) |
| VEL-010 | Cambias latón por acero endurecido | Recalibrar temperatura/caudal; no añadir grados automáticamente. La necesidad depende del diseño, material y condiciones, no solo del nombre del metal. | [E02](../fuentes.md#e02), [E03](../fuentes.md#e03), [M35](../fuentes.md#m35) |
| VEL-011 | Pides mucha velocidad en tramos cortos | Aceleración y esquinas pueden impedir alcanzarla; Preview no mide la velocidad física. No subir límites sin comprobar la máquina. | [K05](../fuentes.md#k05) |
