# Soportes, adhesión y diseño

[Índice](../README.md) · [Diagnóstico](../diagnostico.md)

Ámbito: OrcaSlicer y principios FDM; no incluye perfiles de otras impresoras.

## Soportes

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| SOP-001 | Quieres menos soportes | Reorientar o dividir el modelo antes de tocar densidades; evitar que las caras importantes queden sobre soporte. | [M10](../fuentes.md#m10) |
| SOP-002 | Zonas pequeñas dispersas por sostener | Probar soportes Tree; para grandes superficies planas comparar Normal o Tree Hybrid y su estabilidad. | [O16](../fuentes.md#o16) |
| SOP-003 | Solo unas zonas necesitan soporte | Usar modo Manual con zonas forzadas/pintadas; en huecos probar solo el borde necesario. Revisar Preview para no dejar islas sin sostén. | [O16](../fuentes.md#o16), [E25](../fuentes.md#e25) |
| SOP-004 | Soportes dejan marcas sobre la pieza | Probar `On build plate only`; comprobar que desde la cama puedan alcanzar todos los voladizos necesarios. | [O16](../fuentes.md#o16) |
| SOP-005 | Cambias el ángulo de soporte | En Orca se soportan pendientes bajo el umbral: reducirlo suele generar menos soporte. No asumir el mismo sentido que otro slicer. | [O16](../fuentes.md#o16) |
| SOP-006 | Soporte del mismo material queda soldado | Revisar `Top Z distance`: cero puede soldar el mismo filamento. Interfaces solubles o de otro material requieren un proceso compatible. | [O17](../fuentes.md#o17), [E20](../fuentes.md#e20), [M46](../fuentes.md#m46) |
| SOP-007 | Cambios pequeños de hueco Z no se notan | El hueco se redondea a múltiplos de capa salvo con `Independent support layer height`; comprobar Preview antes de repetir. | [O17](../fuentes.md#o17) |
| SOP-008 | Cara sobre soporte muy rugosa | Probar más capas de interfaz; mejora el apoyo, pero aumenta tiempo y puede dificultar retirarlo. | [O17](../fuentes.md#o17) |
| SOP-009 | Soporte roza paredes laterales | Ajustar `Support/object XY distance`; no confundir separación lateral con hueco Z de la cara sostenida. | [O17](../fuentes.md#o17) |
| SOP-010 | Necesitas interfaz menos densa | Aumentar `Interface spacing`; cero significa interfaz sólida, no interfaz desactivada. | [O17](../fuentes.md#o17) |

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| SOP-020 | Soporte nace encima del modelo | Revisar interfaz inferior y `Bottom Z distance`; la interfaz superior gobierna otra cara. Ajustarlas por separado. | [O17](../fuentes.md#o17) |
| SOP-021 | Ramas Organic demasiado horizontales | Reducir ángulo preferido para ramas más verticales y estables; puede cambiar alcance y cantidad de soporte. | [O29](../fuentes.md#o29), [M13](../fuentes.md#m13) |
| SOP-022 | Ramas Organic finas se rompen | Probar mayor diámetro de rama antes de densificar todo; comprobar coste y acceso para retirarlas. | [O29](../fuentes.md#o29), [M13](../fuentes.md#m13) |
| SOP-023 | Organic sostiene mal la superficie | Comparar interfaz superior antes de disparar densidad de ramas; demasiados puntos de contacto dificultan la retirada. | [O29](../fuentes.md#o29) |
| SOP-024 | Tree omite soporte bajo un puente | Revisar `Max bridge length`; cero soporta todos los puentes. `Don't support bridges` corresponde a soportes normales. | [O17](../fuentes.md#o17) |
| SOP-025 | Tree Hybrid consume mucho de repente | Comparar patrón base: `Default` deja ramas huecas; `Rectilinear` también rellena ramas. Revisar Preview, no solo densidad. | [O17](../fuentes.md#o17) |
| SOP-026 | Organic no ofrece altura independiente | Es una limitación documentada del estilo; no asumir que todo ajuste Tree funciona igual en Organic. | [O17](../fuentes.md#o17) |
| SOP-027 | Cambias separación de interfaz sin efecto | Comprobar `Support ironing`, si existe: fuerza interfaz superior sólida e ignora su separación. | [O17](../fuentes.md#o17) |
| SOP-037 | PLA/PETG como interfaz de soporte | En equipos multimaterial pueden separarse bien o despegarse antes; probar interfaz, purga y estabilidad. La KE de serie no cambia filamento automáticamente. | [E20](../fuentes.md#e20), [M46](../fuentes.md#m46) |
| SOP-042 | Soporte aparece en canal inaccesible | Revisar Preview capa a capa, incluso con bloqueo pintado; probar otra orientación o bloqueo y comprobar que el resto siga sostenido. | [O57](../fuentes.md#o57), [E34](../fuentes.md#e34) |

## Sujeción a la cama

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| SOP-011 | Pieza alta con base pequeña | Probar brim exterior para aumentar contacto; no sustituye una cama limpia ni una primera capa correcta. | [O18](../fuentes.md#o18), [M09](../fuentes.md#m09) |
| SOP-012 | Solo se levantan esquinas | Probar `Mouse Ears` en esas zonas; emplea menos material que rodear toda la pieza con brim. | [O18](../fuentes.md#o18) |
| SOP-013 | Brim dentro de agujeros molesta | Preferir brim exterior cuando baste; el interior es más difícil de retirar y puede tapar detalles. | [O18](../fuentes.md#o18) |
| SOP-038 | Pieza plana se deforma, pero sigue pegada | Sin tocar durante el movimiento, observar si también se levanta la chapa magnética; no confundirlo con despegue de la pieza. No improvisar pinzas. | [E18](../fuentes.md#e18), [E19](../fuentes.md#e19) |
| SOP-039 | Acabó pieza grande todavía caliente | Dejar sobre la plataforma hasta temperatura ambiente; puede deformarse al enfriar sin apoyo. PETG muy adherido: no forzar la superficie. | [E18](../fuentes.md#e18), [M09](../fuentes.md#m09) |
| SOP-040 | Esperas que skirt evite despegue | El skirt separado sirve para cebar y observar primera capa; no ancla la pieza. Para adhesión considerar brim unido y revisar cama y primera capa. | [M48](../fuentes.md#m48), [O18](../fuentes.md#o18) |
| SOP-041 | Brim cuesta retirarlo | Probar más Brim-Object Gap en una muestra: facilita retirada, pero reduce el anclaje; una separación excesiva puede anularlo. | [O18](../fuentes.md#o18) |

## Resistencia y geometría

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| SOP-014 | Pieza funcional débil | Comparar más paredes antes de aumentar masivamente relleno; mejora rigidez y resistencia, con coste de tiempo y material. | [O14](../fuentes.md#o14), [M03](../fuentes.md#m03) |
| SOP-015 | Pieza sometida a carga | Orientar pensando en la dirección del esfuerzo: FDM no tiene igual resistencia entre capas que dentro de ellas; probar la pieza real. | [M10](../fuentes.md#m10) |
| SOP-016 | Redondeo inferior sale mal | En diseño, sustituir el redondeo hacia la cama por chaflán cuando sea viable; evita el voladizo inicial pronunciado. | [M10](../fuentes.md#m10) |
| SOP-017 | Encajes nunca entran a la primera | Diseñar holgura según material, orientación y tipo de ajuste; no existe una tolerancia universal ni conviene diseñar a cero. | [M10](../fuentes.md#m10) |
| SOP-018 | Círculo sale poligonal | Revisar resolución geométrica del modelo exportado; el sombreado suave del CAD puede ocultar facetas reales. | [M10](../fuentes.md#m10) |
| SOP-019 | El laminador pierde caras o volúmenes | Reparar geometría no sólida/manifold antes de calibrar la máquina; revisar huecos y caras internas en el modelo. | [M10](../fuentes.md#m10) |

## Comparar rellenos

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| SOP-028 | Interpretas porcentaje de relleno | Es porcentaje del interior rellenable, no del volumen total de pieza; paredes y tapas se añaden aparte. | [O31](../fuentes.md#o31) |
| SOP-029 | Comparas patrones al mismo porcentaje | Comparar también gramos y tiempo laminados: distintos patrones no necesariamente depositan la misma masa con igual porcentaje. | [O30](../fuentes.md#o30), [E04](../fuentes.md#e04) |
| SOP-030 | Una tabla promete el patrón más rápido | Revisar modelo, perfil y si son tiempos estimados; la comparación de la wiki no es un ensayo impreso en KE. | [O30](../fuentes.md#o30) |
| SOP-031 | Pruebas `Fill Multiline` en Orca | Agrupa líneas manteniendo densidad global; no equivale a multiplicar material por número de líneas. Comprobar soporte del patrón y versión. | [O31](../fuentes.md#o31) |
| SOP-032 | Relleno con cruces queda abultado | Comparar estrategia `Non-Crossing`, si disponible; evita superposiciones pero añade giros y puede tardar más. | [O31](../fuentes.md#o31) |
| SOP-033 | Exterior cambia al cambiar relleno | Revisar tiempos por capa: patrones con duración variable alteran refrigeración y flujo, aunque el ajuste exterior no cambie. | [O30](../fuentes.md#o30) |
| SOP-034 | Un refuerzo experimental promete más resistencia | Exigir comparación con masa, geometría y carga equivalentes; en E04 las vigas mejoraron, pero los ganchos no mostraron mejora significativa. | [E04](../fuentes.md#e04) |
| SOP-035 | Tapa acumula material contra perímetro | Comparar `Monotonic line` con `Monotonic`: reduce solape perimetral, pero puede introducir uniones visibles y más tiempo. | [O30](../fuentes.md#o30) |
| SOP-036 | Refuerzas localmente una escuadra | Comparar carga, masa y tiempo con una referencia: un estudio encontró que subir más el relleno local podía reducir la carga de rotura. | [E10](../fuentes.md#e10) |
