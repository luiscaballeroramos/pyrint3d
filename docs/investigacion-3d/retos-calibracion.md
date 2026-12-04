# Retos y pruebas de calibración para la Ender-3 V3 KE

[Índice](README.md) · [Calibración OrcaSlicer](temas/calibracion.md) ·
[Diagnóstico](diagnostico.md) · [Ender-3 V3 KE](temas/ender-3-v3-ke.md)

Investigación documental consultada el **3 de diciembre de 2026**. Es una guía
para diseñar y evaluar experimentos, no un perfil ya calibrado. **No se ha
impreso ni medido ninguna de estas pruebas en tu máquina.** Las propuestas de
ensayo y criterios de aceptación son nuestros; las fuentes y sus límites están
al final. Este documento editorial es independiente de las fichas y fuentes
generadas a partir de JSONL; no modifica ni sustituye esos datos.

## Contexto de tu equipo

- La biblioteca registra una **Ender-3 V3 KE de serie** y OrcaSlicer como
  laminador habitual. No se han leído el perfil activo, las versiones de
  firmware y Orca, el estado del equipo ni las bobinas disponibles.
- Creality especifica para la KE un volumen de **220 × 220 × 240 mm**, extrusor
  directo, calibración automática e Input Shaping. El G-Sensor es opcional; no
  se supone que lo tengas. La capacidad anunciada no determina el caudal
  práctico de cada filamento. [S1](#fuentes-y-alcance) [S2](#fuentes-y-alcance)
- Usa el perfil específico de la KE y verifica boquilla y placa realmente
  instaladas. De serie se documenta boquilla de 0,4 mm. El límite anunciado de
  300 °C para boquilla y 100 °C para cama no es una recomendación de impresión;
  respeta también los límites del filamento y de los componentes instalados.
- No sustituir el G-code inicial, macros ni configuración de firmware por los
  de una Ender SE, otra impresora o una guía genérica de Klipper. No se ha
  comprobado qué comandos y funciones admite tu instalación.

## Preparar un experimento fiable

1. Guarda una copia del perfil y del proyecto. Comprueba que la placa y boquilla
   están limpias, que el material se extruye y que la primera capa es uniforme.
   Si hay holgura, choque o fallo térmico, resuélvelo antes de calibrar.
2. Usa una bobina identificada, preferiblemente en buen estado y dentro de las
   indicaciones de su fabricante. Humedad, variaciones del material, placa y
   ambiente pueden confundir la comparación.
3. Elige un defecto y una métrica **antes** de imprimir. Conserva geometría,
   orientación, posición en la cama, capa, material y demás ajustes. Cambia
   solo una variable por comparación; en una torre, verifica que cambie
   realmente por tramo.
4. Guarda el 3MF, las fotos sin retoques y el G-code generado; registra la
   versión del laminador y los valores efectivos. En `Preview` comprueba
   geometría, soportes, velocidades, caudal y cambios de temperatura según
   corresponda. La velocidad solicitada no siempre es la alcanzada.
5. Si la diferencia es pequeña, repite el control y la alternativa; cuando sea
   posible alterna A-B-B-A para reducir sesgos por cambios a lo largo del
   tiempo. Repite una impresión completa del ajuste ganador: una única muestra
   no demuestra repetibilidad.
6. Define la prioridad: **función y seguridad de la pieza > precisión necesaria
   > aspecto > tiempo**. Un acabado bonito o un benchmark superado no prueban
   resistencia ni seguridad en uso.

Para descargar modelos, usa enlaces a los autores y comprueba licencia y
dimensiones. Preferir **STL/STEP laminado con el perfil propio de la KE**; un
3MF ajeno puede incluir perfiles y comandos de otra máquina. Evita G-code ya
laminado para otra impresora. Las páginas de pruebas que lo generan pueden usar
supuestos Marlin y una secuencia inicial distinta; no las ejecutes tal cual.
[S10](#fuentes-y-alcance)

**Seguridad:** vigila las pruebas, especialmente la primera capa y torres de
flujo o movimiento. Para ante colisiones, fallos térmicos, humo anormal,
desprendimiento o vibraciones excesivas. No anules protecciones. Mantén
ventilación adecuada y sigue las indicaciones del material; no uses estos
ensayos para justificar piezas críticas o contacto alimentario.

## Secuencia básica por bobina

Con primera capa y equipo mecánicamente correctos, la guía actual de Orca
propone **temperatura → caudal volumétrico máximo → Pressure Advance (PA) →
Flow ratio → retracción → tolerancias**. Si el flujo cambia mucho, conviene
revisar PA. Algunas versiones o guías anteriores ordenan flujo y PA de otra
forma: ambos interactúan; comprueba el procedimiento disponible en tu versión.
Después de cada calibración crea un proyecto nuevo para salir de ese modo.
[S3](#fuentes-y-alcance)

| Prueba | Preparación y lectura | Decisión / límite |
| --- | --- | --- |
| Temperatura | Torre del material dentro de los rangos del fabricante y de la máquina. Verifica los cambios por altura; compara puentes, voladizos, hilos y unión entre capas. | Prioriza el compromiso para la pieza. Si varias zonas sirven, Orca propone el centro; para más caudal, ensayar el extremo alto del intervalo válido. Una rotura manual es orientativa, no un ensayo normalizado. [S4](#fuentes-y-alcance) |
| Caudal máximo | Torre de `Max volumetric speed` con la temperatura elegida. Marca dónde cambia el acabado, dónde se deforma la pared y dónde falla. Lee el caudal en `Preview > Flow` a la altura correspondiente. | Elige por debajo de la **pérdida de calidad**, no del fallo total; Orca propone un margen inicial de 10–20 % o mayor. Si existe límite externo, el cambio de acabado orienta ese límite separado. Ningún valor es universal. [S5](#fuentes-y-alcance) |
| Pressure Advance | Elige `Direct Drive` y método compatible con la versión. En torre, compara varias esquinas, excluyendo la costura, y mide la altura buena. | Para el método de torre descrito por Orca: inicio + paso × altura en mm, usando los parámetros de **tu** prueba. Evita PA alto si hay pérdida de material antes de esquinas o saltos del extrusor. [S6](#fuentes-y-alcance) |
| Flow ratio | En YOLO compara superficies a luz rasante; busca continuidad sin exceso ni huecos. En 2-Pass realiza y guarda cada pasada. | YOLO suma el modificador con signo; 2-Pass usa `anterior × (100 + modificador) / 100`. No intercambiar fórmulas ni tocar pasos del firmware por cada bobina. [S7](#fuentes-y-alcance) |
| Retracción | Torre y lectura de la longitud por tramo. Mantén temperatura, velocidad de retracción y material iguales. Comprueba humedad si hay hilos persistentes. | Elige la menor longitud que funcione sin comprometer la extrusión. Busca `Calib_Retraction_tower` en el G-code de vista previa: `; retract` puede no reflejar todo el movimiento con wipe. [S8](#fuentes-y-alcance) |
| Tolerancia | En `Add Handy Model`, si existe en tu versión, prueba el modelo de hexágonos de Orca. Mide tanto el hueco como el macho y prueba el ajuste. | Busca el ajuste requerido por la pieza, no una holgura universal. No compenses un error de flujo, primera capa o mecánica únicamente con ajustes XY. [S9](#fuentes-y-alcance) |

El caudal `mm³/s` y el multiplicador `Flow ratio` son ajustes distintos. Como
aproximación para comparar líneas, **caudal ≈ ancho de línea × altura de capa ×
velocidad**; no sustituye al valor real calculado en `Preview`, pues la sección
de la línea y la velocidad efectiva pueden diferir. Más temperatura puede
aumentar caudal pero también empeorar voladizos, acabado o degradación.

## Catálogo de modelos y qué demuestra cada uno

| Modelo / acceso | Qué permite observar | Límites al interpretarlo |
| --- | --- | --- |
| [Orca: calibraciones incorporadas](https://github.com/OrcaSlicer/OrcaSlicer/wiki/calibration_guide) | Torres y patrones para aislar temperatura, caudal, PA, flujo y retracción. | Son preferibles para ajustar una variable; su disponibilidad y menús dependen de la versión. |
| [Orca Tolerance Test](https://www.orcaslicer.com/wiki/calibration/tolerance_calib) | Seis huecos hexagonales y un macho para comparar precisión y encaje. | Un encaje no demuestra que ambos tamaños sean correctos; medir los dos. La holgura depende de orientación y geometría. |
| [3DBenchy clásico](https://www.3dbenchy.com/download/) | Comparación integral de casco, puente, huecos, esquinas y detalles en una geometría conocida. | No identifica una causa única ni sustituye pruebas aisladas. Sin escalar y sin soportes para el desafío clásico. [S11](#fuentes-y-alcance) [S12](#fuentes-y-alcance) |
| [Testing Suite paramétrica de domi119017](https://github.com/domi119017/3d-printer-testing-suite) | Pruebas independientes o agrupadas de hilos, puentes, voladizos, dimensiones, texto, soportes y primera capa. | El autor advierte errores de paso en tolerancias y esfera; revisar geometría y etiquetas antes de usarla. La tolerancia indicada es por lado: la diferencia total del hueco es el doble. Es un diagnóstico, no una calibración automática. |
| [Calistar](https://github.com/dirtdigger/fleur_de_cali) | Comparar medidas interiores/exteriores y diagonales con varias escalas, considerando repetibilidad e incertidumbre del calibre. | El autor advierte de una hipótesis de movimiento lineal y limitaciones para algunas Ender; **no está validado aquí para la KE**. No usar una hoja de cálculo para cambiar firmware automáticamente. |
| [Cubo o probeta propia con agujeros y espigas](temas/diseno-funcional.md) | Comparar cotas exteriores, agujeros y encajes de una pieza cercana a tu uso real. | Un cubo pequeño no separa contracción, flujo, precisión geométrica y error de medición; no recalcular pasos de ejes por un cubo. |

La suite y Calistar son proyectos comunitarios; sus afirmaciones de
funcionamiento no son pruebas propias ni validación independiente en la KE.
No se han descargado ni impreso sus archivos.

## Retos progresivos para practicar

Cada reto es una propuesta de experimento, no un valor confirmado para tu
impresora. Haz primero una prueba de referencia A y cambia solo lo indicado en B.
Si el reto falla, diagnostica con una probeta aislada antes de repetir el modelo
completo. Para ángulos, apunta siempre si se miden desde la horizontal o la
vertical: dos modelos pueden etiquetarlos de manera diferente.

### R1 · Primera capa reproducible

- **Preparación:** cinco pequeñas zonas de una sola capa, una en el centro y
  cuatro separadas hacia las esquinas, dentro del área útil y lejos de la purga.
  Misma orientación, material y temperatura de cama.
- **Medir:** adherencia, continuidad de líneas, exceso de aplastamiento y
  diferencias entre posiciones. Fotografiar cada zona antes de retirarla.
- **Comparación:** si todas presentan el mismo problema, comparar una pequeña
  corrección de Z por vez siguiendo la interfaz de la KE; si solo falla una
  zona, revisar placa limpia, apoyo y mecánica antes de cambiar flujo global.
- **Superado para continuar:** cinco zonas adheridas y continuas sin arrastre,
  perforaciones ni zonas visiblemente aplastadas. Parar ante contacto de la
  boquilla con la placa. No copiar el offset de otra máquina.

### R2 · Cierre superior sin exceso

- **Preparación:** bloques de `Flow ratio` de Orca, con temperatura y PA
  fijados. Guarda el perfil de partida y el método usado.
- **Medir:** huecos entre líneas, acumulación, textura bajo luz rasante y
  continuidad cerca de bordes; distingue costura de sobreextrusión.
- **Comparación:** el bloque elegido frente al bloque con modificador cero;
  confirma imprimiendo otro bloque con el valor guardado.
- **Superado:** superficie continua sin acumulaciones evidentes en ambas
  impresiones; anotar el valor, la fórmula y cualquier empate. No afirmar que
  la superficie por sí sola demuestra resistencia.

### R3 · Hilos con el mínimo de retracción

- **Preparación:** torre de retracción de Orca con bobina identificada y en
  buen estado; mantener constantes velocidad, temperatura y Z-hop.
- **Medir:** zona más baja limpia, número aproximado de hilos visibles entre
  las mismas dos columnas y defectos de reinicio.
- **Comparación:** imprimir una probeta corta con la longitud elegida y otra
  con la longitud anterior, sin variar otra opción.
- **Superado:** menos hilos sin huecos en reinicios ni síntomas de atasco.
  Si no mejora, investigar humedad, temperatura, recorridos y boquilla antes
  de seguir aumentando la retracción. Para flexibles consultar su fabricante.

### R4 · Puentes con dos prioridades opuestas

- **Preparación:** una misma probeta con luces conocidas, por ejemplo 10, 20 y
  30 mm, si el modelo permite configurarlas. Sin soportes; inspecciona el
  sentido de los puentes y sus anclajes en Preview.
- **Medir:** luz nominal, flecha máxima en el centro respecto a la línea entre
  apoyos, continuidad y adherencia a los extremos. Mide la pieza fría y marca
  `no medible` si la geometría no permite un calibre fiable.
- **Comparación:** A frente a B cambiando **solo** `Bridge flow ratio`; conserva
  velocidad y ventilación. Si falta continuidad o anclaje, no sigas bajando
  flujo. En otra pareja, prueba la ventilación por separado.
- **Superado:** la luz requerida para tu pieza se mantiene continua y anclada,
  con flecha dentro del límite elegido antes de imprimir. Si no alcanza, reduce
  la luz mediante orientación o apoyo; no hay una longitud universal.

### R5 · Voladizo exigente sin soportes

- **Preparación:** abanico o escalera de ángulos etiquetados con convención
  explícita; elegir un tramo inicialmente fallido y reproducible.
- **Medir:** mayor inclinación aceptable según la convención del modelo, borde
  inferior, caída y deformación. Fotografiar mismo lado y con la misma luz.
- **Comparación:** cambiar solo velocidad específica de voladizo o, en otro
  experimento, ventilación de pieza dentro de lo apto para el material.
- **Superado:** el ángulo que necesita la pieza conserva su geometría y
  superficie útil, sin desprendimiento ni pérdida de unión entre capas. No
  extrapolar de un PLA a ABS, PETG o TPU. Revisar en Preview que las opciones
  actúan sobre la zona; funciones recientes pueden faltar en tu Orca. [S13](#fuentes-y-alcance)

### R6 · Encaje real y articulación impresa

- **Preparación:** hexágonos de Orca y, después, una bisagra o unión pequeña
  representativa de tu diseño, con varias holguras etiquetadas. No escalar el
  modelo sin recalcular los huecos; verificar en Preview que queden abiertos.
- **Medir:** dimensiones nominales y reales de macho y hueco, holgura indicada
  **por lado o total**, separación tras enfriar y movimiento sin forzar.
  Diferenciar pie de elefante de error en todo el alto.
- **Comparación:** elegir la menor holgura que dé el movimiento deseado;
  conservar el resto del perfil. Si necesitas corregir agujeros, comparar
  después compensación de agujeros en una probeta nueva, no en toda la bobina.
- **Superado:** la pieza se monta o articula como se necesita sin rotura ni
  fuerza excesiva; las cotas medidas también cumplen el requisito del diseño.
  Una holgura válida en un eje o material no garantiza otra orientación.

### R7 · Benchy de referencia y mejora controlada

- **Preparación:** [modelo clásico](https://www.3dbenchy.com/download/) al
  100 %, sin soportes. Guarda orientación, perfil y Preview. No comparar
  tiempos si se cambian simultáneamente material, capa o calidad.
- **Medir:** dimensiones nominales **60 × 31 × 48 mm**, puente del techo
  **23 mm**, chimenea **7 mm exterior / 3 mm interior** y aspecto de proa,
  ventanas, techo y costura. Son dimensiones del modelo, no tolerancias de
  aceptación. [S12](#fuentes-y-alcance)
- **Comparación:** selecciona un defecto principal y aplica el cambio que haya
  mejorado una probeta aislada; conserva todo lo demás. Fotografía las mismas
  caras y mide los mismos puntos en A y B.
- **Superado:** mejora el defecto elegido sin empeorar las cotas funcionales,
  adherencia o continuidad fijadas para la comparación. Benchy es un examen
  global, no prueba concluyente de por qué ocurrió un defecto.

### R8 · Más rápido sin perder función

- **Preparación:** pieza de referencia con pared, parte superior, puente y
  encaje que represente el proyecto. Elige por adelantado límites de calidad,
  tiempo y precisión. Mantén temperatura, altura y ancho de línea constantes.
- **Medir:** tiempo real de impresión y estimado, masa, dimensiones, encaje,
  continuidad de pared y puente. Consulta en Preview `Flow` y velocidad:
  comparar la velocidad pedida por sí sola no prueba un aumento real.
- **Comparación:** prueba un aumento moderado de velocidad en el perfil copiado
  sin superar el caudal calibrado; si el laminador limita el caudal, registrar
  que no se ha aplicado el aumento solicitado. No aumentar a la vez aceleración.
- **Superado:** menor tiempo real con todas las métricas y encajes dentro de
  los límites definidos; repetir el ganador. Si la pared pierde continuidad,
  adherencia o unión, vuelve al perfil anterior. El brillo no es una medida de
  resistencia; el límite visual de una torre es solo un punto de partida.

### Reto opcional · Vibraciones sin modificar firmware

Imprime la misma probeta con marcas X/Y y registra ecos, orientación y
aceleración del perfil actual. Compara una aceleración más baja, dentro de los
límites existentes, sin cambiar PA ni velocidad. Si mejora, es una pista, no
prueba exclusiva de resonancia. Revisa primero rigidez, correas y fijaciones;
Input Shaping no repara holguras. El procedimiento genérico de Klipper cambia
parámetros de movimiento y no debe copiarse a la KE sin comprobar compatibilidad
y método de restauración. Si dispones del G-Sensor, usa el procedimiento
específico de Creality. [S14](#fuentes-y-alcance)

## Ficha para registrar una prueba

Copiar este bloque para cada ensayo; conservar también los fallos y los
resultados inconclusos. La información privada y las fotos personales no
necesitan incluirse en el repositorio.

```text
ID / fecha:
Objetivo / pieza final:
Máquina y componentes reales / firmware:
Orca y perfiles originales (impresora, proceso, filamento):
Bobina: fabricante, material, color, lote y estado de secado:
Boquilla / placa / altura y ancho de línea:
Archivo de modelo y versión / orientación / posición:
Proyecto 3MF y G-code / fotos:
Temperatura boquilla y cama / ventilación:
Caudal máximo / PA / Flow ratio / retracción:
Velocidades y aceleraciones efectivas / tiempo / masa:
Referencia A / única variable y valor B:
Métrica, unidad, instrumento y umbral elegido antes:
Condiciones y puntos de medida / repeticiones:
Resultado A / resultado B / incertidumbre o no medible:
Otros defectos, fallo o parada:
Conclusión: mejora / empeora / empate / inconcluso:
Siguiente prueba / perfil conservado:
```

### Ejemplo de decisión medible, no de ajuste recomendado

Para un puente de **20 mm**, decidir antes que A y B deben estar anclados,
continuos y tener una flecha máxima de **1 mm** en frío. Si A mide 0,8 mm y B
0,5 mm, y ambos cumplen los demás criterios, B mejora esa métrica en esa
probeta; repetirlo antes de aplicarlo. Si B mide 0,5 mm pero se despega de un
extremo, **no supera** el reto. El límite de 1 mm es un ejemplo elegido para
ilustrar el método, no una especificación de la KE.

## Fuentes y alcance

Todas consultadas el 2026-12-03. Las fuentes de documentación describen
procedimientos o especificaciones, no ensayos propios en la impresora.

- **S1** [Creality: especificaciones y soporte KE](https://www.creality.com/support/creality-ender-3-v3-ke): volumen e Input Shaping anunciados; no versión instalada.
- **S2** [Creality: producto Ender-3 V3 KE](https://www.creality.com/eu/products/creality-ender-3-v3-ke): extrusor directo, calibración y accesorios; afirmaciones de fabricante.
- **S3** [OrcaSlicer: guía de calibración](https://github.com/OrcaSlicer/OrcaSlicer/wiki/calibration_guide): secuencia actual y dependencia entre PA y flujo; la página puede adelantarse a la versión instalada.
- **S4** [OrcaSlicer: torre de temperatura](https://www.orcaslicer.com/wiki/calibration/temp_calib): interpretación y compromiso entre propiedades.
- **S5** [OrcaSlicer: caudal volumétrico](https://www.orcaslicer.com/wiki/calibration/volumetric_speed_calib): lectura por altura y margen; ensayo visual en condiciones favorables.
- **S6** [OrcaSlicer: Pressure Advance](https://www.orcaslicer.com/wiki/calibration/pressure_advance_calib) y [Klipper: PA](https://www.klipper3d.org/Pressure_Advance.html): métodos y efecto de aceleración; la guía Klipper no acredita compatibilidad de comandos con la instalación del usuario.
- **S7** [OrcaSlicer: Flow ratio](https://www.orcaslicer.com/wiki/calibration/flow_ratio_calib): fórmulas distintas para YOLO y 2-Pass.
- **S8** [OrcaSlicer: retracción](https://www.orcaslicer.com/wiki/calibration/retraction_calib): elección de longitud y lectura con wipe.
- **S9** [OrcaSlicer: tolerancias](https://www.orcaslicer.com/wiki/calibration/tolerance_calib): modelo hexagonal y medición de piezas complementarias.
- **S10** [Teaching Tech: calibración](https://teachingtechyt.github.io/calibration.html): explica que su generador parte de G-code Marlin y advierte sobre G-code ajeno; se usa como referencia, no se recomienda ejecutar su salida.
- **S11** [Creative Tools: descarga Benchy](https://www.3dbenchy.com/download/) y [folleto original](https://www.3dbenchy.com/wp-content/uploads/2015/04/3DBenchy_Broschure_3DBenchy.com_.pdf): modelo clásico y uso sin soportes; no se atribuyen resultados físicos propios.
- **S12** [3DBenchy: dimensiones](https://www.3dbenchy.com/dimensions/): medidas nominales del modelo, no tolerancias de la impresora.
- **S13** [OrcaSlicer: opciones de voladizo](https://github.com/OrcaSlicer/OrcaSlicer/wiki/quality_settings_overhangs): condiciones y opciones; comprobar versión y geometría.
- **S14** [Klipper: compensación de resonancias](https://www.klipper3d.org/Resonance_Compensation.html): relación entre vibraciones, mecánica y ajuste; no equivale a instrucciones para modificar la KE.
- **Experimentos ajenos:** [CNC Kitchen: medición de caudal](https://www.cnckitchen.com/blog/flow-rate-benchmarking-of-a-hotend), Prusa MK3s/E3D V6 y PLA concretos; detecta deslizamiento antes de saltos audibles. Sus cifras y temperaturas no son límites para la KE.
- **Modelos comunitarios:** [Testing Suite](https://github.com/domi119017/3d-printer-testing-suite) y [Calistar](https://github.com/dirtdigger/fleur_de_cali): documentación y limitaciones declaradas por sus autores; sin ensayo independiente en esta KE.

**Descartado como base confirmada:** una prueba de bisagra en Printables
apareció en el buscador, pero su página devolvió HTTP 403 al consultarla; no se
han verificado sus archivos ni sus holguras. No se ha reproducido ningún
ensayo, descargado ningún modelo ni cambiado configuración de la impresora.
