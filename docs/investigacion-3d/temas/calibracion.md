# Calibración OrcaSlicer

[Índice](../README.md) · [Fuentes](../fuentes.md)

Documentado; pendiente de validar en tu combinación de máquina y filamento.
Menú principal: `Calibration`. No cambies firmware para seguir esta guía.

## Orden y preparación

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| CAL-001 | Bobina por calibrar | Seguir la guía actual: temperatura -> caudal máximo -> Pressure Advance -> Flow ratio -> retracción. La primera capa debe funcionar previamente. | [O01](../fuentes.md#o01) |
| CAL-002 | Terminaste una calibración | Crear un proyecto nuevo para salir del modo de calibración antes de imprimir otra pieza. | [O01](../fuentes.md#o01) |
| CAL-003 | Cambia filamento, marca o color | Revisar la calibración del material; el mismo polímero no garantiza igual caudal ni comportamiento. | [O01](../fuentes.md#o01), [O03](../fuentes.md#o03) |
| CAL-004 | Pequeña diferencia entre bobinas | Corregir con `Flow ratio`; no modificar E-steps/rotation distance del firmware para compensar cada filamento. | [O01](../fuentes.md#o01) |

## Temperatura y velocidad real

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| CAL-005 | Elegir temperatura | Imprimir una torre dentro del rango del fabricante y de la máquina; evaluar unión de capas, puentes y acabado, no solo hilos. | [O02](../fuentes.md#o02) |
| CAL-006 | Varios tramos de torre salen bien | Elegir el centro del rango; para mayor caudal, probar su extremo superior sin superar los límites del filamento. | [O02](../fuentes.md#o02) |
| CAL-007 | Más mm/s no dan más velocidad | Revisar `Max volumetric speed`: limita el material que puede fundirse por segundo, independientemente de la velocidad solicitada. | [O07](../fuentes.md#o07) |
| CAL-008 | Torre de caudal terminada | Fijar el límite por debajo de la pérdida de calidad, no del fallo total; dejar inicialmente un margen del 10-20%. | [O03](../fuentes.md#o03) |
| CAL-009 | Leer el límite de caudal | En `Preview`, seleccionar `Flow` y la altura del primer deterioro; obtener el caudal correspondiente sin confundir altura con número de capa. | [O03](../fuentes.md#o03) |
| CAL-010 | Caudal alto cambia brillo | Si existe `Max external volumetric speed`, limitar exteriores bajo el cambio de acabado; requiere nightly o versión posterior a 2.5.1 según la wiki. | [O07](../fuentes.md#o07) |

## Pressure Advance y cantidad extruida

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| CAL-011 | Calibrar PA en una KE de serie | Elegir la variante `Direct Drive`, no Bowden; no copiar un valor de otra impresora. | [O04](../fuentes.md#o04), [C01](../fuentes.md#c01) |
| CAL-012 | PA difícil de interpretar | El método de torre depende menos del acabado de primera capa; el método de líneas necesita una primera capa muy uniforme. | [O04](../fuentes.md#o04) |
| CAL-013 | Torre de PA elegida | Calcular `PA = inicio + paso * altura_mm`; guardar y habilitar el resultado en el perfil de material. Usar los parámetros de tu torre. | [O04](../fuentes.md#o04) |
| CAL-014 | Flow ratio con método YOLO | Sumar el modificador con su signo: `0.98 + 0.01 = 0.99`. No aplicar la fórmula porcentual del método antiguo. | [O05](../fuentes.md#o05) |
| CAL-015 | Flow ratio con Pass 1/Pass 2 | Usar `nuevo = anterior * (100 + modificador) / 100`; guardar Pass 1 antes de generar Pass 2. | [O05](../fuentes.md#o05) |
| CAL-016 | Elegir bloque de flujo | Buscar superficie lisa sin huecos ni acumulación; guardar el nuevo `Flow ratio` en el filamento seleccionado. | [O05](../fuentes.md#o05), [E01](../fuentes.md#e01) |
| CAL-017 | Flow ratio cambió mucho | Repetir una prueba breve de PA: ambos ajustes interactúan; no dar por definitivo el valor previo. | [O01](../fuentes.md#o01) |

## Retracción y cierre

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| CAL-018 | Elegir retracción | Escoger la menor longitud que deje limpia la torre; más retracción no es automáticamente mejor. | [O06](../fuentes.md#o06) |
| CAL-019 | Empezar prueba en extrusión directa | Orca propone 0-2 mm, paso 0.1 mm, como barrido genérico; no como ajuste final. TPU necesita un enfoque conservador específico. | [O06](../fuentes.md#o06), [M04](../fuentes.md#m04) |
| CAL-020 | Leer torre de retracción | Buscar `Calib_Retraction_tower` en la previsualización G-code; `; retract` puede omitir parte de la retracción asociada al wipe. | [O06](../fuentes.md#o06) |
| CAL-021 | Ajustar encajes | Calibrar tolerancias al final; un cambio de flujo o temperatura puede invalidar la compensación dimensional. | [O01](../fuentes.md#o01) |
| CAL-022 | Quieres calibrarlo absolutamente todo | Cornering, Input Shaping, VFA y PA adaptativo son pruebas avanzadas opcionales; empezar por material y comprobar compatibilidad antes de utilizarlas. | [O01](../fuentes.md#o01) |
| CAL-039 | Hilos persisten con material seco | Probar menor Z-hop en una muestra: puede reducir hilos, pero aumenta riesgo de roce o choque. Vigilar y detener ante contacto. | [M08](../fuentes.md#m08) |

## Leer pruebas sin falsearlas

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| CAL-023 | YOLO conserva una línea de unión | No seguir bajando flujo solo para borrarla si aparecen huecos entre arcos; priorizar superficie completa sin acumulaciones. | [O05](../fuentes.md#o05) |
| CAL-024 | Bloques de flujo parecen iguales | Examinar con luz rasante y distintos ángulos; comparar zonas amplias, no únicamente esquinas. Método visual de Ellis, no medición de resistencia. | [E01](../fuentes.md#e01), [O05](../fuentes.md#o05) |
| CAL-025 | Repetir una comparación de ajustes | Conservar proyecto 3MF y anotar versión, material y cambio probado; un STL solo no conserva el experimento. | [O20](../fuentes.md#o20) |
| CAL-026 | Una esquina de torre PA difiere | Localizar la costura y evaluar las otras tres; no elegir PA por el defecto del cambio de capa. | [K01](../fuentes.md#k01) |
| CAL-027 | Torre PA del método Klipper | Desactivar scarf y aceleración dinámica durante esa prueba; no mezclar sus condiciones con otros métodos de calibración. | [K01](../fuentes.md#k01) |
| CAL-028 | PA funciona en torre pero extrusor salta | Revisar aceleración habitual y PA excesivo; la demanda transitoria puede superar el par disponible. No compensarlo subiendo Flow ratio. | [K01](../fuentes.md#k01) |
| CAL-029 | Aviso de Adaptive Pressure Advance tras cambiar versión | Revisar líneas y separadores del modelo: en un caso antiguo, una línea inválida se ignoraba sin aviso. No asumir que todas las causas son iguales. | [O45](../fuentes.md#o45) |
| CAL-030 | Preparar Pressure Advance adaptativo | Calibrar primero PA y flujo; no ensayar aceleraciones por encima del límite recomendado por Input Shaping. Confirmar compatibilidad de firmware. | [O46](../fuentes.md#o46) |
| CAL-031 | Las pruebas de PA apenas difieren con velocidad | La guía considera redundante el PA adaptativo si no hay variación apreciable; conservar un PA convencional calibrado. | [O46](../fuentes.md#o46) |
| CAL-032 | Activar PA adaptativo | Mantener calibrado también el PA convencional: Orca lo usa como respaldo si no puede aplicar el modelo y en algunos cambios de herramienta. | [O46](../fuentes.md#o46) |
| CAL-033 | Crear matriz de pruebas PA en Orca | Desde 2.3 la guía describe lotes de velocidades y aceleraciones; confirmar versión y límites reales antes de iniciar. | [O46](../fuentes.md#o46) |
| CAL-034 | Usar PA adaptativo en voladizos | Empezar con esa opción experimental desactivada; un modelo mal calibrado puede alterar la uniformidad exterior alrededor del voladizo. | [O46](../fuentes.md#o46) |
| CAL-035 | PA adaptativo causa artefactos o pausas | Comparar con PA convencional y comprobar firmware: la wiki advierte sobre Klipper antiguo y paradas en Marlin. No actualizar firmware sin verificar compatibilidad. | [O46](../fuentes.md#o46) |
| CAL-036 | PA Line informa trayecto fuera de placa | Revisar perfil y límites; existe un caso KE en 2.3.2 beta/RC y una corrección posterior. No ignorar el aviso ni asumir que siempre es falso. | [O47](../fuentes.md#o47), [O48](../fuentes.md#o48) |
| CAL-037 | PA Line usa aceleración distinta de la esperada | Revisar versión y G-code: en un caso 2.3.2 con pared exterior a cero no se establecía la aceleración del ensayo. No asumir corrección en otras versiones. | [O49](../fuentes.md#o49) |
| CAL-038 | Calibras flujo midiendo dos paredes | No asumir que el espesor suma exactamente dos anchos: algunos laminadores solapan líneas y depende de la altura de capa. Comparar con prueba de superficie. | [E29](../fuentes.md#e29), [E30](../fuentes.md#e30), [M10](../fuentes.md#m10) |
| CAL-040 | Comparas alturas de capa | Controlar espesor físico de tapas, paredes y masa: fijar solo el número de capas cambia la estructura y confunde el efecto de altura. | [E35](../fuentes.md#e35) |
