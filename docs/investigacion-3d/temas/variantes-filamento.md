# Variantes de filamento

[Índice](../README.md) · [Materiales y conservación](materiales.md)

**D: documentación de fabricante o ensayo publicado citado**, no pruebas propias ni perfiles certificados para KE.
La referencia comercial completa importa más que «PLA», «PETG» o «TPU».

## PLA decorativo y especial

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| FIL-001 | Silk para pieza cargada mecánicamente | Panchroma Silk prioriza estética; su fabricante desaconseja alta carga/desgaste. No elegirlo solo porque diga «adhesión mejorada». | [M15](../fuentes.md#m15) |
| FIL-002 | Copias receta de otro PLA Silk | No trasladar temperaturas entre productos: Bambu Silk/Silk+ y Panchroma Silk publican recomendaciones distintas. Usar ficha de tu bobina. | [M15](../fuentes.md#m15), [M16](../fuentes.md#m16) |
| FIL-003 | Recompras Silk bajo nombre parecido | Verificar formulación: Panchroma Silk declara actualización respecto a PolyLite Silk; no asumir que conserva perfil anterior. | [M15](../fuentes.md#m15) |
| FIL-004 | Cara curva Silk pierde brillo | Comparar orientación con cara principal vertical; tumbada puede acentuar escalones. Valorar soportes y resistencia antes de elegir solo por brillo. | [M16](../fuentes.md#m16) |
| FIL-005 | Tapa Silk refleja líneas poco uniformes | Comparar patrón concéntrico o Archimedean Chords en muestra; el resultado depende de geometría, no es garantía de brillo. | [M16](../fuentes.md#m16), [O30](../fuentes.md#o30) |
| FIL-006 | Silk bicolor cambia distribución de colores | Considerar giro del propio filamento durante alimentación; no culpar automáticamente al pintado del modelo o a un cambio de temperatura. | [M16](../fuentes.md#m16) |
| FIL-007 | Usas mucho Panchroma Matte | Vigilar desgaste: Polymaker lo describe ligeramente más abrasivo que PLA normal; endurecida puede convenir por duración, no obligación universal. | [M17](../fuentes.md#m17) |
| FIL-008 | HTPLA para resistir calor | Confirmar si la propiedad exige recocido; en Protopasta HTPLA puede cambiar dimensiones/deformar. Ensayar antes de fabricar encajes definitivos. | [M18](../fuentes.md#m18) |

## PETG, PCTG y reciclados

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| FIL-009 | Cambias PolyLite PETG por Polymaker PETG nuevo | Revisar refrigeración: la nueva formulación publica 20-60%; no heredar automáticamente ventilación del producto antiguo ni tomarlo como ajuste KE validado. | [M19](../fuentes.md#m19) |
| FIL-010 | Retirar Polymaker PETG de PEI texturizado | Dejar pieza y chapa a temperatura ambiente antes de despegar; usar separador compatible si hace falta. | [M19](../fuentes.md#m19) |
| FIL-011 | PCTG parece una variante de PC | No lo tratar como policarbonato: es copoliéster. Elegir perfil y expectativas térmicas por ficha, no por letras parecidas. | [E05](../fuentes.md#e05), [M20](../fuentes.md#m20) |
| FIL-012 | Evaluar Fiberlogy PCTG en KE de serie | Publica boquilla 250-270 C y cama 90 C, dentro de techos KE; falta validar adhesión, caudal y pieza concreta. | [M20](../fuentes.md#m20), [C01](../fuentes.md#c01) |
| FIL-013 | PCTG para pieza caliente y cargada | Mirar carga del ensayo: Fiberlogy indica HDT 64 C a 1.8 MPa y 76 C a 0.45 MPa; no usar 76 C universalmente. | [M20](../fuentes.md#m20) |
| FIL-014 | rPETG cambia de tono entre compras | Fiberlogy advierte variaciones y trazas de brillo por reciclado; reservar lote si uniformidad visual importa. | [M21](../fuentes.md#m21) |
| FIL-015 | Necesitas rigidez y alta resistencia a golpes | No confundir tenacidad con rigidez: el PCTG Essentium ensayado absorbía impactos, pero era relativamente flexible. Comparar módulo, no solo impacto. | [E05](../fuentes.md#e05) |
| FIL-016 | Ficha PCTG anuncia contacto alimentario | En Fiberlogy la declaración se limita a Pure TR; no extenderla a colores ni certificar automáticamente la pieza FDM final. | [M20](../fuentes.md#m20), [M03](../fuentes.md#m03) |

## Flexibles

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| FIL-017 | Comparas PolyFlex TPU95 con TPU95-HF | Polymaker describe HF más cerca de 98A; el nombre «95» no asegura tacto idéntico. Confirmar ficha y geometría de prueba. | [M22](../fuentes.md#m22), [M23](../fuentes.md#m23) |
| FIL-018 | Un TPU anuncia alta velocidad | Verificar formulación y extrusor: los valores HF no pertenecen al TPU convencional. Calibrar sin asumir caudal por dureza nominal. | [M22](../fuentes.md#m22), [M23](../fuentes.md#m23) |
| FIL-019 | Tabla TPU recomienda mucha retracción | No copiar rangos genéricos sin distinguir Bowden/directo; conservar ensayo conservador para KE y comprobar alimentación antes de aumentarlos. | [M22](../fuentes.md#m22), [M04](../fuentes.md#m04) |
| FIL-020 | TPU necesita soporte del mismo material | Minimizar contactos por orientación/diseño; su fuerte unión de capas dificulta retirarlo. Soporte soluble requiere un flujo multimaterial no presente automáticamente en KE. | [M22](../fuentes.md#m22), [M23](../fuentes.md#m23) |
| FIL-021 | FiberFlex 40D deja polvo en arrastre | El fabricante admite pequeñas cantidades; retirar acumulación con máquina apagada si afecta alimentación. No generalizar a polvo de otros filamentos. | [M24](../fuentes.md#m24) |
| FIL-022 | Guía FiberFlex propone cama a 110 C para retirar | No hacerlo en KE: supera su límite de 100 C. Elegir placa/separador compatible y consultar método de retirada del fabricante. | [M24](../fuentes.md#m24), [C01](../fuentes.md#c01) |

## ASA y ABS: compatibilidad condicionada

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| FIL-023 | Buscas ASA con cama dentro de límites KE | Polymaker ASA publica 75-95 C; eso elimina ese conflicto térmico concreto, no la necesidad de entorno controlado y gestión de emisiones. | [M26](../fuentes.md#m26), [C01](../fuentes.md#c01) |
| FIL-024 | ABS pequeño salió bien en máquina abierta | No extrapolar a pieza grande: Polymaker advierte dependencia del tamaño y necesidad creciente de control térmico. | [M25](../fuentes.md#m25) |
| FIL-025 | Receta requiere cámara activamente calefactada | No convertir una funda KE en cámara caliente improvisada; compatibilidad del conjunto/electrónica no está establecida por soportar esa boquilla. | [M25](../fuentes.md#m25), [C01](../fuentes.md#c01) |
| FIL-026 | ASA/ABS une bien capas pero estropea voladizos | Comparar temperatura, velocidad y refrigeración con muestra representativa; más calor/menos ventilador puede mejorar unión y empeorar geometría suspendida. | [M25](../fuentes.md#m25), [M26](../fuentes.md#m26) |
| FIL-027 | ABS se anuncia de bajo olor | No interpretar bajo olor como ausencia de partículas/VOC; conservar controles de exposición adecuados al entorno. | [M25](../fuentes.md#m25), [S01](../fuentes.md#s01) |
| FIL-028 | ASA exterior debe conservar color exacto | Resistencia UV no garantiza color invariable; incluso ensayos de envejecimiento del fabricante registran cambios. Probar color/producto en su exposición prevista. | [M26](../fuentes.md#m26) |
| FIL-029 | FiberFlex 40D: páginas oficiales discrepan sobre 50–75% | Inglés dice «Humidity» y polaco «Nawiew» (ventilación); la TDS no aclara. No usarlo como humedad de almacenamiento ni fijar ventilador sin confirmación. | [M24](../fuentes.md#m24), [M40](../fuentes.md#m40), [M45](../fuentes.md#m45), [M51](../fuentes.md#m51), [M52](../fuentes.md#m52) |
| FIL-030 | PolyFlex TPU95 anuncia 551% de elongación | Es un valor típico de probeta XY con relleno completo, no garantía para otra orientación, geometría o pieza final. | [M41](../fuentes.md#m41) |
| FIL-031 | Comparas dureza de FiberFlex 40D | Distinguir escalas: TDS oficial declara 91 Shore A y 40 Shore D. No leer 40D como 40A ni garantizar dureza de una pieza. | [M45](../fuentes.md#m45), [M24](../fuentes.md#m24) |
