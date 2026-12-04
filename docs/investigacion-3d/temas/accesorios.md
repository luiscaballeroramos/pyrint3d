# Boquillas, placas y accesorios

[Índice](../README.md) · [Mantenimiento KE](ender-3-v3-ke.md#mantenimiento-y-diagnóstico)

No presupone accesorios instalados ni recomienda comprar todo. Elegir por necesidad demostrada.
Compatibilidad de montaje no implica rendimiento idéntico. D: documentación, sin prueba física propia.

## Boquillas y superficies

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| ACC-001 | Anuncio pone «K1 / Ender V3» | Comprobar referencia exacta: kit K1 Max 2023 enumera KE; Unicorn integrado pertenece a otra familia/revisión. No comprar solo por nombre similar. | [C23](../fuentes.md#c23), [C24](../fuentes.md#c24) |
| ACC-003 | Boquilla tiene recubrimiento especial | Consultar limpieza específica: algunas prohíben agujas, cepillos o cold pulls. No trasladar mantenimiento de latón a cualquier recubrimiento. | [M35](../fuentes.md#m35) |
| ACC-004 | Buscas detalle mediante boquilla diminuta | Valorar compatibilidad del filamento y tiempo; diámetros experimentales no garantizan mejora proporcional. Revisar trayectorias antes de una pieza larga. | [M35](../fuentes.md#m35) |
| ACC-005 | Cambias diámetro de boquilla | Revisar también anchos de extrusión y límites de altura del preset; cambiar solo el campo diámetro no completa la adaptación del proceso. | [M35](../fuentes.md#m35) |
| ACC-006 | Placa limpia vuelve a fallar | Limpiar también herramientas que la tocan; una espátula sucia puede recontaminar la superficie recién desengrasada. | [M09](../fuentes.md#m09) |
| ACC-007 | Compras placa especial PA o PP | Aplicar limpieza y adhesión de esa placa, no rutina genérica PEI; comprobar también dimensiones y compatibilidad física KE. | [M09](../fuentes.md#m09), [C01](../fuentes.md#c01) |
| ACC-008 | Pieza grande cuesta retirar | Evitar flexión excesiva y fuerza brusca: PEI liso puede desgarrarse. Confirmar separador adecuado antes de repetir la misma combinación. | [M09](../fuentes.md#m09) |
| ACC-017 | Valoras FlowTech para KE | El fabricante identifica M3103 para KE y afirma conservar firmware y volumen; verificar revisión, instalación y garantías. Es una declaración comercial, no prueba propia. | [M42](../fuentes.md#m42) |
| ACC-018 | Cambiar boquilla de FlowTech M3103 | El kit usa boquillas de la familia FlowTech; confirmar referencia concreta. No suponer intercambiabilidad con la boquilla original KE. | [M42](../fuentes.md#m42) |

## Alimentación, vigilancia y aire

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| ACC-009 | Cámara Nebula muestra imagen borrosa | Ajustar su lente enfocando la zona de impresión; compatibilidad USB no garantiza enfoque adecuado desde cualquier distancia. | [C25](../fuentes.md#c25) |
| ACC-010 | Cámara ofrece detección de espagueti | Sirve de ayuda a vigilancia, no certifica seguridad ni detecta todos los fallos. Mantener precauciones y límites del manual KE. | [C25](../fuentes.md#c25), [C02](../fuentes.md#c02) |
| ACC-011 | Comprar PolyDryer para bobina de 1 kg | Medir bobina: capacidad publicada 205 mm de diámetro y 78 mm de ancho. Igual peso no asegura dimensiones compatibles. | [M33](../fuentes.md#m33) |
| ACC-012 | Nuevo portabobinas o recorrido externo | Comparar alimentación con montaje original antes de adoptar la modificación; un accesorio puede empeorar fiabilidad aunque la bobina gire. | [M36](../fuentes.md#m36) |
| ACC-013 | Higrómetro de drybox marca humedad baja | Mide aire, no bobina; al subir temperatura puede bajar %HR sin retirar agua. Comparar a igual temperatura y seguir indicaciones de secado del producto. | [M36](../fuentes.md#m36), [M01](../fuentes.md#m01), [E23](../fuentes.md#e23), [E26](../fuentes.md#e26) |
| ACC-014 | Purificador anuncia CADR alto | Es capacidad para partículas, normalmente a máxima velocidad; no mide retirada de VOC ni garantiza igual rendimiento en modo silencioso. | [S02](../fuentes.md#s02) |
| ACC-015 | Purificador promete eliminar olores con ozono | Evitar dispositivos que produzcan ozono intencionadamente; EPA advierte que es irritante pulmonar. No añadir otro contaminante para ocultar el olor. | [S02](../fuentes.md#s02) |
| ACC-016 | Filtro lleva mucho tiempo instalado | Seguir sustitución del fabricante; saturación/suciedad reducen rendimiento. La presencia física de un filtro no demuestra protección mantenida. | [S02](../fuentes.md#s02) |
| ACC-019 | Deshumidificador promete secar sin calentar bobina | Puede secar lentamente algunos materiales; en un ensayo patrocinado el nylon seguía húmedo. No extrapolar a cajas pasivas ni dar por seca cualquier bobina. | [E11](../fuentes.md#e11) |
| ACC-020 | Buscas ventilador 2510 de recambio KE | La lista Creality incluye dos SKU 2510 de 24 V; verificar referencia y revisión reales con soporte. Voltaje o tamaño no prueban conector ni polaridad. | [C26](../fuentes.md#c26) |

## Matriz de componentes y decisiones

| Opción | Requisito o referencia | Beneficio documentado | Límite y riesgo |
| --- | --- | --- | --- |
| Kit original de calentamiento | [C26](../fuentes.md#c26): SKU 4001030130 para KE | Recambio listado por Creality | Identificar revisión y pieza instalada; no sustituir por kit de otro modelo. |
| Micro Swiss FlowTech | [M42](../fuentes.md#m42): M3103, boquillas FlowTech | El fabricante afirma conservar firmware y volumen y permitir cambio de boquilla en frío | Es accesorio opcional y declaración comercial; montaje y rendimiento no probados aquí. |
| Ventiladores de recambio | [C26](../fuentes.md#c26): SKU específicos 2510 y 4010 | Recambios listados para KE | Referencia instalada, polaridad y conector no confirmados; consultar soporte antes de intercambiar. |
| Sensor de vibraciones | [KE-019/020](ender-3-v3-ke.md#movimiento) | Calibración según guía Creality | Accesorio opcional; no corrige holguras ni demuestra mejora sin comparación. |
| Secador o armario deshumidificador | [MAT-039/040](materiales.md#secado-por-producto-y-equipo), ACC-011/019 | Control de humedad condicionado por equipo y material | Aire seco no garantiza bobina seca; comparar dimensiones, receta y resultados. |
| Cerramiento y filtrado | [FIL-023/025](variantes-filamento.md#asa-y-abs-compatibilidad-condicionada), ACC-014/015 | Reducir corrientes o tratar contaminantes según dispositivo | No exceder límites térmicos; un cerramiento no equivale a ventilación y HEPA no elimina todos los gases. |

## Elegir sin duplicar compras

- **ACC-002 consolidada en VEL-010:** [cambio de latón a acero](velocidad.md); ID retirado, no reutilizar.
- Resonancias: revisar primero [mecánica y G-Sensor](ender-3-v3-ke.md#movimiento); procedimiento del accesorio en KE-019/020.
- Humedad: [secado por producto](materiales.md#secado-por-producto-y-equipo); conservar en seco no garantiza secado suficiente. Algunos deshumidificadores pueden secar lentamente, según material y equipo.
- Cerramiento: [ASA/ABS](variantes-filamento.md#asa-y-abs-compatibilidad-condicionada) y [aire](materiales.md#aire-y-entorno); no es cámara calefactada ni extractor por sí mismo.
- Boquilla abrasiva: [materiales técnicos](materiales-tecnicos.md); no necesaria para todos los PLA/PETG.
