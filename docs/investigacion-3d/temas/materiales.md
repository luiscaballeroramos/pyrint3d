# Filamentos y conservación

[Índice](../README.md) · [Límites KE](ender-3-v3-ke.md#perfil-y-límites-de-serie)

Principios generales. Mandan la ficha de **tu producto** y la superficie instalada.
No importar los perfiles térmicos Prusa a la KE sin comprobar compatibilidad.

## Humedad y almacenamiento

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| MAT-001 | Guardar bobinas abiertas | Usar recipiente o bolsa cerrada con desecante; priorizar materiales más higroscópicos como nylon y TPU. | [M01](../fuentes.md#m01) |
| MAT-002 | Filamento ya húmedo | No confundir conservación con secado activo: usar un secador compatible con la temperatura requerida por el fabricante. | [M01](../fuentes.md#m01), [E37](../fuentes.md#e37) |
| MAT-003 | Burbujas, superficie pobre o hilos, incluso con bobina nueva | Investigar humedad y comparar con material seco; estos síntomas orientan, pero no prueban por sí solos que la bobina esté húmeda. | [M01](../fuentes.md#m01), [E24](../fuentes.md#e24), [M47](../fuentes.md#m47) |
| MAT-004 | Antes de secar | Comprobar límite del filamento y de la propia bobina; una bobina puede deformarse o desmontarse antes que el material. | [M01](../fuentes.md#m01) |
| MAT-005 | Quieres usar horno doméstico | Preferir secador adecuado: el horno puede oscilar o no mantener temperaturas suficientemente bajas, dañando especialmente PLA. | [M01](../fuentes.md#m01) |
| MAT-006 | Terminó el secado | Volver a almacenamiento seco; no exceder tiempo/temperatura recomendados buscando «secar más». | [M01](../fuentes.md#m01) |
| MAT-047 | Secador muestra temperatura objetivo | No asumir temperatura uniforme de bobina: registrar posición y medición real con equipo adecuado. Un ensayo encontró diferencias entre niveles; respetar límites del material y soporte. | [E37](../fuentes.md#e37) |

### Referencias de secado, no recetas universales

Solo valores publicados para **Prusament**, sujetos a compatibilidad de bobina/secador. Para otra marca, consultar su ficha; no extrapolar.

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| MAT-007 | Secar Prusament PLA/rPLA | Referencia: 45 C, 6 h; verificar primero el tipo de bobina. No es una temperatura de impresión. | [M01](../fuentes.md#m01) |
| MAT-008 | Secar Prusament PETG | Referencia: 55 C, 6 h; verificar resistencia de la bobina, especialmente diseños antiguos. | [M01](../fuentes.md#m01) |
| MAT-009 | Secar Prusament TPU | Referencia: 60 C, 4-6 h; confirmar producto y capacidad del secador. | [M01](../fuentes.md#m01) |

## Elegir material

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| MAT-010 | Prototipo visual o detalle fino | PLA suele ser un buen inicio; evitar asumir resistencia a calor, intemperie o impactos por su facilidad de impresión. | [M02](../fuentes.md#m02) |
| MAT-011 | Pieza expuesta al calor | PLA puede ablandarse alrededor de 60 C; elegir por ficha técnica y carga real, no solo por temperatura de extrusión. | [M02](../fuentes.md#m02) |
| MAT-012 | Soporte funcional de uso cotidiano | Considerar PETG por tenacidad y unión de capas; sus puentes y soportes suelen ser menos fáciles que con PLA. | [M03](../fuentes.md#m03) |
| MAT-013 | Exterior con exposición UV | Considerar ASA por resistencia UV; en KE exige comprobar cama, entorno térmico y ventilación, no basta con que figure como compatible. | [M05](../fuentes.md#m05), [C01](../fuentes.md#c01) |
| MAT-014 | Guía ASA pide cama a 105-110 C | No copiarla a la KE: su cama admite hasta 100 C. Buscar un material/proceso compatible, sin elevar límites del firmware. | [M05](../fuentes.md#m05), [C01](../fuentes.md#c01) |
| MAT-015 | Imprimir ASA | Controlar emisiones con ventilación adecuada y evitar corrientes sobre la pieza; una caja cerrada no sustituye la gestión de emisiones. | [M05](../fuentes.md#m05) |

## PETG y TPU

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| MAT-016 | PETG sobre PEI liso | Puede adherir demasiado y arrancar la superficie; usar separación compatible o una placa recomendada para ese material. | [M03](../fuentes.md#m03) |
| MAT-017 | PETG: detalle frente a resistencia | Más refrigeración puede mejorar detalles; menos puede favorecer unión de capas. Probar según la función, sin copiar un porcentaje universal. | [M03](../fuentes.md#m03) |
| MAT-018 | TPU se atasca o enreda | Reducir velocidad y resistencia del recorrido; no usar el perfil rápido de PLA. Los flexibles más blandos suelen ser más difíciles. | [M04](../fuentes.md#m04) |
| MAT-019 | TPU falla tras muchas retracciones | Probar retracción baja o inicialmente desactivada y subir solo si mejora; evitar perseguir cero hilos a costa de atascos. | [M04](../fuentes.md#m04) |
| MAT-020 | TPU impreso demasiado rígido | Reducir paredes, tapas o relleno según la pieza; comprobar que siga cerrando bien porque TPU puentea mal. | [M04](../fuentes.md#m04) |
| MAT-021 | TPU se pega demasiado a placa | Consultar la combinación exacta TPU/superficie; puede necesitar separador incluso donde PLA se libera fácilmente. | [M04](../fuentes.md#m04) |
| MAT-043 | TPU sigue haciendo hilos tras secar | Comparar misma probeta y ajustes: un TPU ensayado siguió con hilos tras secado térmico. Revisar también perfil; no asumir humedad como causa única. | [E11](../fuentes.md#e11) |
| MAT-046 | Boquilla acumula PETG en primeras capas | Revisar primera capa y altura antes de cambiar flujo: un usuario de Prusa XL mejoró al corregir Z. No copiar su offset. | [E21](../fuentes.md#e21) |

## Bobinas y alimentación

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| MAT-044 | Retiras una bobina | Sujetar el extremo hasta fijarlo con ranura o clip para reducir cruces; no garantiza ausencia de defectos de bobinado. | [E22](../fuentes.md#e22) |
| MAT-045 | Bobina se traba durante una impresión | Detener y revisar vueltas cruzadas, giro y recorrido antes de culpar a la boquilla. Un atasco en la bobina puede aparecer horas después. | [E22](../fuentes.md#e22) |

## Cargas, limpieza y defectos

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| MAT-022 | Filamento con fibra de carbono/vidrio | Verificar boquilla resistente a abrasión y compatible con KE; no asumir que la boquilla instalada sirve por alcanzar la temperatura. | [M06](../fuentes.md#m06) |
| MAT-023 | «Con fibra» parece siempre más resistente | Comparar propiedades: puede mejorar rigidez/estabilidad y empeorar impacto o unión entre capas. Elegir por la ficha del producto. | [M06](../fuentes.md#m06) |
| MAT-042 | Pieza PLA-madera estará sumergida | Un estudio de probetas informa pérdida de resistencia a flexión tras inmersión; no extrapolar su porcentaje a cualquier marca o exposición. | [E08](../fuentes.md#e08) |
| MAT-024 | Hilos persisten con material seco | Revisar residuos de boquilla, temperatura y retracción; bajar temperatura solo dentro del rango útil y sin perder unión de capas. | [M08](../fuentes.md#m08), [O02](../fuentes.md#o02) |
| MAT-025 | Esquinas se levantan | Revisar adhesión y corrientes; ajustar refrigeración según material. No aplicar «más ventilador» o «menos ventilador» a todos los casos. | [M07](../fuentes.md#m07) |
| MAT-026 | PLA/PETG dentro de cerramiento caliente | Vigilar refrigeración y acumulación térmica; el cerramiento que ayuda a ASA puede perjudicar estos materiales. | [M07](../fuentes.md#m07) |
| MAT-027 | Pierde adhesión una placa PEI | No tocar la zona de impresión; limpiar según su fabricante. IPA sin aceites/aditivos es una opción habitual para PEI compatible. | [M09](../fuentes.md#m09) |
| MAT-028 | IPA ya no elimina suciedad | Si la placa admite lavado, usar agua templada y detergente, aclarar y secar bien; no mojar la impresora ni sumergir la placa prolongadamente. | [M09](../fuentes.md#m09) |
| MAT-029 | Limpiar PEI texturizado o satinado | Evitar acetona; no trasladar recomendaciones para PEI liso a otra superficie. | [M09](../fuentes.md#m09) |
| MAT-030 | Usar adhesivo en la cama | La barra PVA puede servir de separador, no solo de adhesivo; nunca sustituirla por cianoacrilato/superglue. | [M09](../fuentes.md#m09) |
| MAT-031 | Pieza para contacto alimentario | No asumir seguridad por usar PLA/PETG «food-safe»: material, aditivos, boquilla, porosidad y limpieza del objeto final también importan. | [M02](../fuentes.md#m02), [M03](../fuentes.md#m03) |

## Aire y entorno

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| MAT-032 | Imprimes en espacio ocupado | PLA también puede emitir partículas y gases, aunque no huela. Priorizar control en origen y ventilación; no reservar precauciones para ABS/ASA. | [S01](../fuentes.md#s01), [S03](../fuentes.md#s03) |
| MAT-033 | Compras filtro para emisiones | HEPA aborda partículas, no garantiza retirada de gases; estos requieren medio específico. Filtrar complementa control de fuente/ventilación, no elimina todos los contaminantes. | [S02](../fuentes.md#s02) |

## Secado por producto y equipo

Valores documentales, sujetos a bobina y secador compatibles. La discrepancia PolyFlex TPU95 está en [pendientes](../por-verificar.md), no convertida en receta.

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| MAT-034 | Panchroma Silk absorbió humedad | Polymaker indica 55 C durante 6 h; no sustituir automáticamente la referencia distinta de Prusament PLA. | [M15](../fuentes.md#m15), [M01](../fuentes.md#m01) |
| MAT-035 | Secar Polymaker PETG nuevo | Referencia específica: 60 C durante 6 h. No extenderla a todos los PETG ni a bobinas sin resistencia térmica comprobada. | [M19](../fuentes.md#m19) |
| MAT-036 | Secar Fiberlogy PCTG o rPETG | Ambos publican 60 C durante 4 h; identificar el producto antes de reutilizar esta receta para otros copoliésteres. | [M20](../fuentes.md#m20), [M21](../fuentes.md#m21) |
| MAT-037 | Dos fabricantes dan secados ASA diferentes | Polymaker: 70 C/7 h; Prusament: 80 C/4 h. Elegir según producto y bobina; no promediar tiempos ni temperaturas. | [M26](../fuentes.md#m26), [M01](../fuentes.md#m01) |
| MAT-038 | Bobina Prusament negra antigua | Por encima de 45 C puede aflojarse su montaje; consultar preparación específica. No confundirla con la nueva bobina negra declarada para 90 C. | [M01](../fuentes.md#m01) |
| MAT-039 | PolyDryer anuncia niveles 50/60/70 C | Son temperaturas aproximadas de salida del aire, no temperatura uniforme del filamento. Usar tabla del equipo/material, no equivalencia automática con horno. | [M33](../fuentes.md#m33) |
| MAT-040 | Quieres imprimir directamente desde secador | La opción de secado continuo no demuestra que la bobina húmeda ya esté seca; completar preparación requerida antes de evaluar el perfil. | [M33](../fuentes.md#m33), [M01](../fuentes.md#m01) |
| MAT-041 | Termina ciclo en PolyDryer | Sellar puertos según su manual; el modo continuo no se detiene hasta apagarlo. No confundir almacenamiento sellado con funcionamiento indefinido. | [M33](../fuentes.md#m33) |
