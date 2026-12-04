# Calidad y medidas

[Índice](../README.md) · [Calibración previa](calibracion.md)

Ámbito: principios FDM y OrcaSlicer. Los ajustes dependen de la versión; las pruebas en otros laminadores no garantizan el mismo resultado en Orca.

## Capas y detalles

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| QUA-001 | Elegir altura de capa | Guía orientativa: 20-80% del diámetro de boquilla; para 0.4 mm, 0.08-0.32 mm. Respetar además los límites del perfil. | [O09](../fuentes.md#o09) |
| QUA-002 | Curvas escalonadas, paredes simples | Usar `Variable Layer Height`: capas finas en curvas y gruesas en zonas sencillas, en vez de afinar toda la pieza. | [O10](../fuentes.md#o10) |
| QUA-003 | Transiciones bruscas de altura | Aplicar `Smooth` en altura variable; revisar el resultado y los límites mínimo/máximo definidos para el extrusor. | [O10](../fuentes.md#o10) |
| QUA-053 | Una foto muestra líneas separadas | No diagnosticar solo por apariencia: caudal bajo y Z alto pueden producir trazos parecidos. Contrastar primera capa, perfil y contexto antes de corregir. | [E40](../fuentes.md#e40) |
| QUA-004 | Detalles finos desaparecen al laminar | Probar `Arachne`, que adapta anchuras; revisar en Preview que los detalles existan, sin asumir que imprimirá cualquier grosor. | [O13](../fuentes.md#o13) |
| QUA-005 | No encuentras Detect thin wall | Con Arachne no se usa ese ajuste; con Classic permite líneas únicas, pero pueden ser más débiles y menos limpias. | [O14](../fuentes.md#o14) |
| QUA-051 | Texto pequeño pierde trazos | Revisar grosor de trazos y Preview; probar una fuente sencilla o engrosarlos. Arachne puede ayudar, pero no garantiza legibilidad. | [E27](../fuentes.md#e27), [E28](../fuentes.md#e28) |
| QUA-052 | Relieve fino desaparece en altura | Comprobar capas del relieve; reducir altura de capa puede ayudar en Z, pero no ensancha trazos XY. Revisar Preview. | [E28](../fuentes.md#e28) |
| QUA-048 | Huecos en Preview de Orca 2.2.0 | Probar Fan speedup time a cero en copia y volver a laminar; hubo un error con extrusión absoluta y corrección posterior. Revisar refrigeración. | [O53](../fuentes.md#o53), [O54](../fuentes.md#o54) |
| QUA-049 | Pared PETG se separa entre perímetros | Comparar igual 3MF y perfil con un laminado anterior: un usuario de Bambu X1C informó separación en 2.3.1, no en 2.3.0. Causa desconocida. | [O52](../fuentes.md#o52) |

## Costura

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| QUA-006 | Costura visible de frente | Usar `Aligned`/`Back` o pintar la costura hacia una zona oculta; comprobar la ubicación tras laminar. | [O11](../fuentes.md#o11) |
| QUA-007 | Piensas usar Random para ocultarla | `Random` reparte puntos de costura; no los elimina. Evitarlo si prefieres una cara visible limpia y una única costura escondida. | [O11](../fuentes.md#o11) |
| QUA-008 | Cilindro con costura marcada | Probar `Scarf joint seam` si está disponible; necesita ajuste y suele aportar menos en esquinas pronunciadas o voladizos. | [O11](../fuentes.md#o11) |
| QUA-009 | Bulto o hueco justo en costura | Tras calibrar PA/retracción, ajustar `Seam gap`: aumentarlo puede reducir bulto; demasiado deja hueco. | [O11](../fuentes.md#o11) |
| QUA-045 | Costura scarf escalonada con Arachne y arcos en 2.5.0-beta | Comparar vista previa con Classic o sin ajuste de arcos; la versión 2.5.0 declara corregir ese caso, no todos los defectos de costura. | [O39](../fuentes.md#o39), [O42](../fuentes.md#o42), [O44](../fuentes.md#o44) |
| QUA-047 | Scarf parcial deja hueco en pared interior | Revisar Seam gap: un usuario de Orca 2.3.1 aceptó probarlo a cero como alternativa. No asumir que corrige cualquier costura o versión. | [O51](../fuentes.md#o51) |

## Medidas

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| QUA-010 | Agujeros XY pequeños, exterior correcto | Probar `X-Y hole compensation` positivo; no escalar toda la pieza para corregir solo sus agujeros. | [O08](../fuentes.md#o08) |
| QUA-011 | Contorno XY demasiado grande | Probar `X-Y contour compensation` negativo; positivo agranda. Verificar con una probeta antes de repetir una pieza larga. | [O08](../fuentes.md#o08) |
| QUA-012 | Base ensanchada, resto correcto | Revisar altura de boquilla y temperatura de cama; después ajustar `Elephant foot compensation`, no el tamaño global. | [O08](../fuentes.md#o08) |
| QUA-013 | Compensación de base parece ignorada | `Elephant foot compensation` no actúa sobre objetos impresos en raft; comprobar cómo apoya realmente la pieza. | [O08](../fuentes.md#o08) |
| QUA-014 | Activar Arc fitting por calidad | Verificar soporte G2/G3; no es una mejora automática de acabado. La wiki recomienda desactivarlo en Klipper. | [O08](../fuentes.md#o08) |

## Tapas y refrigeración

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| QUA-015 | Agujeros en tapa superior | Aumentar capas/espesor superior para cubrir el relleno; el ironing no sustituye una tapa bien formada. | [O15](../fuentes.md#o15), [O12](../fuentes.md#o12) |
| QUA-016 | Reducir altura de capa adelgaza la tapa | Definir `Top shell thickness` además del número de capas; Orca aumenta capas para alcanzar ese espesor mínimo. | [O15](../fuentes.md#o15) |
| QUA-017 | Quieres alisar solo la última cara | Elegir ironing `Topmost surface only`; evita repasar innecesariamente todas las superficies o capas sólidas. | [O12](../fuentes.md#o12) |
| QUA-018 | Ironing deja surcos o acumulación | Ajustar su flujo en una muestra: demasiado poco deja zonas sin cubrir; demasiado puede empeorar la superficie. | [O12](../fuentes.md#o12) |
| QUA-019 | Ironing largo empieza a atascar | Comprobar refrigeración del hotend; el avance muy lento de filamento aumenta el riesgo de heat creep. | [O12](../fuentes.md#o12) |
| QUA-020 | Puntas pequeñas blandas o deformadas | Activar ralentización por refrigeración de capa; aumentar tiempo útil de enfriamiento, respetando las necesidades del material. | [O19](../fuentes.md#o19) |
| QUA-021 | Preview muestra menos velocidad que configurada | Revisar tiempo mínimo de capa y límite volumétrico antes de subir mm/s; ambos pueden ralentizar automáticamente. | [O19](../fuentes.md#o19), [O07](../fuentes.md#o07) |
| QUA-022 | Primeras capas se despegan | Revisar `No cooling for the first`: reducir ventilación de pieza al inicio puede ayudar. No apagar el ventilador del disipador. | [O19](../fuentes.md#o19) |

## Puentes y tiempo de enfriamiento

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| QUA-023 | Tiempo mínimo de capa no se alcanza | Revisar `Min print speed`: actúa como suelo de velocidad; alcanzarlo puede impedir cumplir el tiempo solicitado. | [O19](../fuentes.md#o19) |
| QUA-024 | Puntas siguen blandas al mínimo de velocidad | Imprimir varias copias por capas para dar tiempo entre pasadas; no usar impresión secuencial para ese objetivo. | [O19](../fuentes.md#o19) |
| QUA-025 | Brillo cambia por ralentizaciones exteriores | Probar `Don't slow down outer walls`; conserva velocidad exterior, pero reduce margen de enfriamiento en capas pequeñas. Revisar ambas consecuencias. | [O19](../fuentes.md#o19) |
| QUA-026 | Necesitas ventilación progresiva tras la base | Ajustar `Full fan speed at layer` después de las capas sin ventilación; un valor anterior puede anular la rampa prevista. | [O19](../fuentes.md#o19) |
| QUA-027 | Puente exterior se comba | Probar menor `Bridge flow ratio` con una probeta; mantener anclaje y continuidad. No bajar el flujo global del filamento. | [O27](../fuentes.md#o27), [M11](../fuentes.md#m11) |
| QUA-028 | Confundes densidad y flujo de puente | Densidad modifica separación de hilos; flujo modifica material por hilo. Variar uno cada vez para identificar la causa. | [O27](../fuentes.md#o27) |
| QUA-029 | Tapa sobre relleno poco denso falla | Valorar `Thick internal bridges`: mejora soporte interno usando hilos más altos, con posible acabado más rugoso. | [O27](../fuentes.md#o27) |
| QUA-030 | Puente demasiado largo para la refrigeración | Cambiar orientación o añadir apoyo intermedio; reducir luz libre puede resolverlo mejor que extremos de velocidad o temperatura. | [M11](../fuentes.md#m11) |
| QUA-046 | Puentes lentos en Orca 2.5.0-beta o RC | Revisar velocidad en vista previa y ralentización de perímetros curvados; 2.5.0 declara corregir una regresión concreta. No asumir problema de extrusión. | [O39](../fuentes.md#o39), [O41](../fuentes.md#o41), [O43](../fuentes.md#o43) |
| QUA-050 | Pared cierra agujero ciego en el aire | Caso Bambu X1C: si existe, probar `Unsupported wall last` con `Detect overhang wall`; revisar Preview. No garantiza resolver paredes parcialmente apoyadas. | [O55](../fuentes.md#o55), [O56](../fuentes.md#o56) |

## Acabados selectivos

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| QUA-031 | Esperas alisar caras inclinadas | Ironing trabaja sobre tapas horizontales; no elimina escalones en curvas o pendientes. Comparar orientación y altura de capa. | [M12](../fuentes.md#m12) |
| QUA-032 | Cara plana visible necesita textura uniforme | Considerar imprimirla contra la placa; hereda su textura y evita ironing, siempre que geometría y adhesión lo permitan. | [M12](../fuentes.md#m12) |
| QUA-033 | Quieres textura sin alterar agujeros | Usar Fuzzy Skin solo `Contour` o zonas pintadas; evitar texturizar superficies de ajuste. Afecta dimensiones y duración. | [O28](../fuentes.md#o28) |
| QUA-034 | Pintaste textura pero no aparece | Comprobar modo Fuzzy Skin: `Disabled` ignora pintura; `Painted Only` la aplica. Verificar disponibilidad en tu versión. | [O28](../fuentes.md#o28) |
| QUA-035 | Tapas alisadas reflejan franjas distintas | Probar `Fixed Angle` con ironing rectilíneo; fija dirección absoluta, en vez de seguir alternancia del relleno superior. | [O12](../fuentes.md#o12) |
| QUA-036 | Ironing redondea una arista importante | Comparar sin alisado; el repaso puede desplazar material sobre el borde. Priorizar ajuste funcional frente a brillo. | [M12](../fuentes.md#m12) |

## Medición reproducible

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| QUA-037 | Configuras `Shrinkage (XY)` | Introducir porcentaje conservado tras enfriar, no porcentaje perdido: 99 mm de 100 mm corresponde a 99%, no 1%. | [O33](../fuentes.md#o33) |
| QUA-038 | Compensas contracción en todas las direcciones | Medir XY y Z por separado; existen campos distintos. No copiar automáticamente la corrección horizontal al eje vertical. | [O33](../fuentes.md#o33) |
| QUA-039 | Distribución muy apretada con contracción compensada | Dejar separación adicional: el escalado por filamento se aplica después de las comprobaciones de espacio. Inspeccionar trayectorias finales. | [O33](../fuentes.md#o33) |
| QUA-040 | Medición cambia según dónde apoyas calibre | Medir caras planas, evitando costura y esquinas abultadas; esos defectos no representan contracción uniforme. | [E01](../fuentes.md#e01) |
| QUA-041 | Un cubo pequeño induce a cambiar pasos XY | Descartar contracción, abultamiento y variación de capas antes; no recalibrar movimiento mecánico para ocultar error de material. | [E01](../fuentes.md#e01) |
| QUA-042 | Test de tolerancia entra pero mide mal | Medir tanto hueco como pieza macho; un encaje exitoso puede ocultar errores compensados entre ambos. | [O32](../fuentes.md#o32) |
| QUA-043 | Altura CAD no es múltiplo de capa | Probar `Precise Z Height`; ajusta últimas capas al alto nominal. Corrige laminado, no garantiza precisión física de la máquina. | [O08](../fuentes.md#o08) |
| QUA-044 | Exterior desplazado con orden Inner/Outer | Comparar `Precise wall`, que modifica separación con la pared interna; medir probeta antes de acumular otras compensaciones. | [O08](../fuentes.md#o08) |
