# Investigación profunda: seguimiento

[Índice](README.md) · [Plan aprobado](plan-investigacion.md) · [Pendientes](por-verificar.md)

## Cuarta pasada: procedencia e ingesta fiable: 2026-12-04

Se leyeron los patrones del README compartido y se contrastaron con recomendaciones formales de trazabilidad y documentación de formatos/datasets:

- Tres fuentes (M54, D01–D02) y tres evidencias nuevas; 3MF se distingue como formato con Core/extensiones, PROV-O como modelo general de procedencia y Mendeley Data como depósito versionado.
- Adaptación propuesta: identidad de intento independiente de la clave de reintento; experimento/configuración y réplica separados; origen de cada campo, cambios corregidos y conflictos visibles.
- El README de Pyrint3D confirma almacenamiento privado sin cifrado propio y módulo cifrado aún desconectado; no se conectó entrenamiento ni se alteró la política de copia.
- Balance total: 199 fuentes, 195 evidencias, 363 fichas vigentes y una retirada; 61 rutas.

## Tercera pasada: dataset FDM e interfaz de registro: 2026-12-04

Se evaluó el dataset multimaterial Mendeley v2 y se revisó la documentación vigente de exportación OrcaSlicer para conectarlos con los datos que la interfaz ya guarda:

- Dos fuentes nuevas (E48 y M53) y dos evidencias: el candidato Mendeley sigue provisional por conteo de réplicas, archivos/licencia no inspeccionados y validación agrupada no documentada; O20 se amplía con formatos y estadísticas de exportación.
- El artículo indexado declara 500 configuraciones × 3 réplicas (1500 piezas), pero también menciona 500 muestras físicas. No se resuelve el número de filas; no se acusa fuga de datos.
- La interfaz admite ajustes básicos, resultados generales, comentarios y adjuntos. Se propone como investigación añadir contexto reproducible, observaciones medibles y agrupación de réplicas si se amplía; no se cambió código ni se descargó un dataset.
- Balance total: 196 fuentes, 192 evidencias, 363 fichas vigentes y una retirada; 61 rutas.

## Segunda pasada: cuestiones pendientes, PETG y datasets: 2026-12-04

Se revisaron las cinco dudas marcadas en [por verificar](por-verificar.md) y
se ampliaron búsquedas de puentes, fluencia y datos tabulares:

- Nueve fuentes añadidas (E44–E47, M51–M52, C28–C29, K06) y seis evidencias nuevas. Cuatro permanecen provisionales por resumen o metadatos incompletos.
- Fiberlogy: las fichas S1/S2 inglesas dicen Airflow 50–75% y la ficha polaca S2 dice Nawiew; la página general inglesa dice Humidity. La TDS no define ese campo.
- Polymaker: su página de producto y TDS HTML consultada confirman 70 C/8 h; el canal EU mantiene 65 C/8 h condicionado a absorción. La discrepancia no queda resuelta para un lote.
- Creality: el repositorio oficial contiene M600 en configuración histórica y de ejemplo; ninguna acredita instalación predeterminada. Se localizó el tutorial KE de limpieza, pero no se reprodujo.
- Dos resúmenes recientes (puentes PLA y fluencia PETG) agregan preguntas útiles, no procedimientos transferibles. Un dataset PETG Zenodo declara CC BY 4.0 y suma 1 409 290 513 bytes; otro catálogo Mendeley tiene licencia no confirmada en su página.
- Balance total: 194 fuentes, 190 evidencias, 363 fichas vigentes y una retirada; 61 rutas. Sin descargas de datasets ni pruebas físicas.

## Ensayos y datasets: 2026-12-04

La [síntesis de investigación](ensayos-y-datos.md) desarrolla resistencia por masa,
variables confundidas al comparar capas, humedad de PA-CF, fluencia, secado,
caudal, precisión dimensional y candidatos de datos visuales y mecánicos.

- Nueve fuentes originales nuevas (E35–E43), trece evidencias y seis fichas; dos fichas previas reforzadas.
- Once evidencias aceptadas con su alcance explícito y dos provisionales: resumen dimensional y catálogo Mendeley sin licencia verificada. Un catálogo aceptado no implica imágenes inspeccionadas.
- Balance vigente: 185 fuentes, 184 evidencias, 363 fichas activas y una retirada; 61 rutas sin cambios.
- Zenodo declara CC BY 4.0 y 48 391 611 384 bytes comprimidos. Se avisó del tamaño; no se descargaron archivos.
- No se trasladan temperaturas, cargas o caudales a la KE. No hay pruebas físicas, entrenamiento, control automático ni procesos programados.
- El conflicto TPU95 65/70 C sigue abierto; la nueva lectura de métodos de secado no lo resuelve.

## Ampliación de retos de calibración: 2026-12-03

La guía editorial [Retos de calibración para la KE](retos-calibracion.md)
recoge procedimientos, modelos, experimentos comparables y fuentes originales,
con criterios explícitos de evaluación y límites. No añade fichas ni fuentes
al corpus JSONL, y no declara resultados de impresión propios. La página de
una bisagra en Printables devolvió 403 y se dejó como no verificada.

## Base auditada

- 302 fichas en 13 temas; 115 fuentes; 40 rutas. Validador inicial: UTF-8, enlaces, IDs y máximo 29 palabras, correcto.
- 238 fichas citan una fuente, 63 citan dos y una cita tres. Dos están etiquetadas C; tener varias fuentes no prueba por sí mismo contraste independiente.
- Se detectaron 32 filas con una cifra seguida de unidad frecuente; es un indicador aproximado, no un inventario completo de cifras.
- Hay 40 secciones temáticas. ACC-002 está retirado en favor de VEL-010 y no puede reutilizarse.
- Las fuentes heredadas mezclan títulos, localizadores y observaciones en texto; muchas no registran de forma estructurada método, muestra, fecha de publicación ni versión.
- El diagnóstico inicial tiene 40 rutas y cinco dudas pendientes. No se han probado físicamente sus consejos.

## Preguntas prioritarias

1. ¿Qué versión publicada respalda cada función o corrección de Orca, y qué cambia entre versiones?
2. ¿Qué fallos KE presentan síntomas parecidos pero causas verificadas diferentes?
3. ¿Qué pruebas de calibración muestran condiciones, variable, lectura y límite, además de consejos genéricos?
4. ¿Qué datos de materiales realmente son comparables y bajo qué carga, método y orientación?
5. ¿Qué evidencia específica justifica compatibilidad de repuestos o modificaciones, sin confundir modelos?
6. ¿Qué resultados negativos, restricciones y contradicciones permanecen fuera de la documentación comercial?

## Progreso

| Bloque | Estado | Resultado y siguiente acción |
| --- | --- | --- |
| Auditoría | Completo | Inventario y preguntas anteriores; contraste C no equivale a ensayo independiente. |
| Contrato y migración piloto | Completo | Seis pruebas y vuelta exacta normalizando finales de línea; [contrato v1](contrato-datos.md). Las citas no se convierten en resultados observados. |
| Corpus estructurado | Completo | 302 fichas vigentes, una retirada, 115 fuentes, 115 referencias heredadas y 14 vistas reproducidas sin cambios. |
| Versiones/funciones Orca | Revisado con límites | Matriz en perfiles; dos regresiones y casos negativos con versión. Primera versión estable de una corrección PA Line no identificada. |
| KE y casos | Revisado con límites | PA Line, malla y M600 históricos, además de un caso con GuppyScreen opcional. No se verificó la instalación del usuario ni se encontró caso mecánico independiente suficientemente específico. |
| Calibraciones | Revisado con límites | Orden y lectura originales, PA adaptativo, límites y casos de PA Line. Protocolos documentados, no probetas propias. |
| Materiales | Revisado con límites | Fichas y ensayos por producto; TDS FiberFlex accesible, conflicto de TPU95 conservado y datos de inmersión separados del secado. Sin inventario de bobinas del usuario. |
| Componentes/modificaciones | Revisado con límites | Matriz y referencias de ventiladores; FlowTech declara compatibilidad, pero falta comparación independiente y revisión instalada. |
| Diseño/usos/eficiencia | Revisado con límites | Insertos, Brick Layers, escuadras y boquillas con condiciones y contrapartidas; no extrapolar cargas ni energía estimada a KE. |
| Contraste y contradicciones | Revisado con pendientes explícitos | Cinco dudas iniciales documentadas; M600, dureza y ventiladores parcialmente aclarados, pero no verificados en equipo/lote concreto. |
| Diagnóstico y validación | Revisado | 61 rutas; generación reproducible, referencias y síntesis verificadas; no sustituye pruebas físicas. |

## Consultas y límites de esta campaña

- Orca 2.4/2.5: leídas notas estables O39/O40, los informes O43/O44 y correcciones O41/O42; O45 documenta un aviso APA y la causa concreta. O47/O48 muestran un aviso de límites reportado en KE y una corrección integrada, pero no permiten afirmar que todos los avisos sean falsos ni identificar aquí su primera versión estable. O49 muestra un caso PA Line distinto en Prusa 2.3.2, cerrado por inactividad, no corrección. No son ensayos independientes entre sí; versiones instaladas desconocidas.
- KE: consultados soporte y guía de diagnóstico Creality; sus problemas de capas, roce y ruido ya estaban recogidos en C05/C06/C10/C11, por lo que se descartó una ficha duplicada. La búsqueda encontró una guía Ender-3 V3 sin KE: se excluyó por ser otro modelo. O50 recoge una propuesta M420 cuestionada para la configuración KE de un usuario; no presupone cómo se carga la malla en esta máquina. E13 documenta un caso de atascos recurrentes con GuppyScreen opcional y configuración modificada; no prueba un defecto de serie ni causalidad física.
- Calibración: releídas O01/O03/O05/O06; orden, flujo, lectura y retracción ya cubiertos. O46 añade límites de APA, opción experimental y advertencias de firmware; sus ejemplos CoreXY no son recetas KE.
- Materiales: M23/M34/M41 confirman el desacuerdo 65/70 C; ambas temperaturas son del mismo fabricante y siguen sin resolución. M24/M40 muestran etiquetas divergentes entre idiomas; las fuentes no prueban humedad de conservación. E08 ofrece solo resumen; la solicitud del XML fue rechazada y no se afirma leer su texto completo. M43 describe PETG-CF estético de Prusa, no todos los productos con fibra. E11 es un ensayo patrocinado: el armario activo secó parcialmente algunas bobinas sin calentarlas, no suficientemente el nylon; un TPU conservó hilos incluso tras secado térmico. Una caja pasiva no equivale al equipo probado.
- Componentes: M42 es la ficha comercial original de Micro Swiss M3103; las afirmaciones de conservar firmware y volumen no son prueba de funcionamiento aquí. C26 aporta referencias oficiales KE para ventiladores 2510 de 24 V y un 4010 descrito literalmente como «24VV»; no identifica revisión instalada, polaridad ni conector completo. La duda eléctrica queda parcialmente abierta. No se ha leído el PDF de instalación Micro Swiss ni realizado modificaciones. Una reproducción en manuals.plus devolvió 403 y no se trató como ensayo independiente; otra búsqueda solo arrojó una reseña comercial sin comparativa medible.
- Funciones avanzadas: O51 recoge un caso de pared interior Scarf con Seam gap en Orca 2.3.1/K1 y alternativa aceptada por su autor; no se afirma corregido ni reproducido en KE.
- Diseño y eficiencia: E06 refuerza DIS-002 con tres muestras por diámetro, comparación de agujeros impresos y taladrados y venta de insertos por el autor; no se copia su tolerancia a KE. E09 documenta cuatro probetas por método, PLA 944/1072 N y PETG +10 % a 0,25 mm; también grietas secundarias y 0,2/0,3 mm inconclusos. E10 ensaya ocho escuadras por configuración y estima energía con 200 W constantes sin precalentamiento; tabla 5 contiene cocientes/porcentajes que no reproducen exactamente sus valores publicados. E12 compara ganchos PLA con paredes equivalentes y distintas boquillas, tres por combinación. No extrapolar cargas ni consumo a KE. Un artículo Springer devolvió 406 y el original sobre energía de ScienceDirect no fue accesible; ninguno se utiliza como prueba.
- Los PDF directos previamente intentados devolvieron 403 y el visor compartido no mostró contenido. La TDS oficial M45 compartida por el usuario confirma 91 Shore A y 40 Shore D bajo ASTM D2240. Las páginas oficiales actuales aún discrepan: inglés dice Humidity 50–75%, polaco dice Nawiew (ventilación) 50–75%; la TDS no incluye ese parámetro y no hay aclaración. Registrar como discrepancia de localización, no como recomendación de almacenamiento ni ajuste confirmado de ventilador. El enlace directo a TDS TPU95 devolvió 403; su contenido no se atribuye al PDF.
- Descartes tras leer originales: una [guía de atasco SE/KE](https://usi3d.com/en/guias/creality-ender3-v3-se-ke-atasco-extrusor/) declara resumir documentación Creality ya consultada, no es caso independiente; no trasladar a KE su receta específica SE. Un [caso comercial de primera capa KE](https://pcmacgicians.co.uk/support-centre/case-studies/creality-ender-3-v3-ke-first-layer-z-banding-fulham-sw6/) cambió varios elementos a la vez y menciona excéntricas del carro X sin aclarar revisión; [Creality anuncia guía lineal X](https://www.creality.com/products/creality-ender-3-v3-ke). No se atribuye causalidad ni se usa como guía de reparación.
- Otros descartes: un [artículo sobre humedad](https://layercraftlog.com/fdm-printing/filament-moisture-layer-adhesion-testing) identifica Taulman Bridge como ABS, mientras un [distribuidor lo describe como nylon](https://www.matterhackers.com/store/3d-printer-filament/taulman-bridge-filament-175mm); no se aceptan sus cifras sin aclaración. Un [ensayo de insertos de Sculpteo](https://www.sculpteo.com/en/3d-learning-hub/design-guidelines/pull-out-resistance-of-threaded-inserts-testing-and-results/) usa MJF PA12, no FDM: su tabla llama B al espesor pero los números no reproducen la fórmula indicada; se excluye como dimensionamiento KE.
- M600: además del ejemplo genérico K02, C27 es una configuración histórica oficial identificada como KE que contiene M600. No se ha inspeccionado la instalación del usuario y no se presume que todas las versiones la carguen o funcionen igual.
- Dos artículos MDPI sobre humedad devolvieron 403 al abrir sus originales; los resultados del buscador no se usan como prueba. El PDF alternativo de descripción FiberFlex no proporcionó texto extraíble en la consulta; no se atribuye contenido al PDF.
- Contraste final: se revisaron las fichas apoyadas por evidencias nuevas y candidatos de coincidencia léxica; no se encontraron duplicados claros entre ellos. Es un control acotado, no demostración de ausencia de duplicados semánticos en toda la biblioteca. Los cambios y las incidencias ligadas no se cuentan como ensayos independientes.

### Ampliación comunitaria

- Se añadieron 20 fuentes (E14–E26, O52–O56 y M46–M47), 15 evidencias y 12 fichas; se reforzaron cinco fichas existentes y se añadieron siete rutas. Los relatos aceptados se atribuyen a sus autores: no se convierten en ensayos propios ni en causas confirmadas.
- En KE, un usuario cambió simultáneamente patrón, densidad y offset al reducir el roce; dos casos de primera capa localizada incluyeron cambios de cama o máquina y calibración. Ninguno prueba que el calentador o el relleno sean la causa universal.
- Los casos de Orca y PETG proceden de otras máquinas. O53/O54 recogen un problema de `Fan speedup time` y su corrección integrada, no identifican la primera versión estable con ella. O55/O56 relacionan un caso de pared sobre agujero ciego con una opción documentada posteriormente, sin demostrar que lo resuelva.
- Los ejemplos de soportes PLA/PETG usan equipos Prusa multimaterial; existen tanto separaciones fáciles como fallos prematuros. No son soportes solubles y la KE de serie no cambia filamento automáticamente. No se trasladan perfiles ni temperaturas.
- Dos casos de chapa levantada y un consejo de enfriamiento son comunitarios; no se recomiendan pinzas improvisadas. La geometría de gota altera el agujero y exige comprobar el encaje.
- La humedad relativa puede disminuir al subir la temperatura sin retirar agua; mide aire, no el interior de la bobina. Los relatos sobre bobinas nuevas son dispares y la declaración de secado de Polymaker es comercial, no una medición de otro producto.

### Ampliación general FDM

- Se añadieron 13 fichas, 14 fuentes, 13 evidencias y diez rutas; MAT-032 se reforzó con la advertencia de NIOSH de que la ausencia de olor no mide la exposición.
- E28 compara únicamente laminados en PrusaSlicer 2.9.6: no demuestra legibilidad física ni reproduce el resultado en Orca. E27 es consejo de un foro. E29 deriva del modelo E30, aplicable a Slic3r y derivados identificados; M10 ofrece múltiplos aproximados. No se asigna su fórmula a Orca.
- O57 y E34 describen soportes en huecos difíciles de limpiar. En O57 otro usuario observó resultados distintos y el autor declaró resolver el problema sin especificar el cambio; no se presume una corrección del programa.
- E31 plantea dimensiones e inserción de tuercas de forma analítica, sin ensayo de montaje. E32 propone una membrana sacrificable para un agujero sobre cavidad, sin validar ese caso. M49 advierte que estanqueidad no implica seguridad alimentaria; no se adoptan sus cifras de temperatura o flujo.
- E33 describe STL sin unidades y M50 especifica la unidad declarada o predeterminada de 3MF. Una relación de 25,4 orienta, pero no identifica por sí sola el tamaño previsto. K05 describe planificación de movimiento, no velocidad física medida.
- M48 distingue falda y brim; O18 advierte que separar demasiado el brim puede anular su anclaje. M08 relaciona Z-hop y posibles hilos, pero advierte de choques al desactivarlo.

**Balance anterior a la campaña de ensayos y datasets:** 357 fichas vigentes, 176 fuentes, 61 rutas y 171 evidencias: 115 referencias heredadas y 56 evidencias nuevas. Una ficha está retirada y una evidencia de discrepancia permanece fuera de recomendaciones. Son 55 fichas y 61 fuentes adicionales a la base. No son pruebas físicas propias.

La campaña documental se cierra con los límites anteriores, no como búsqueda exhaustiva de internet. Los consejos generales no requieren conocer versiones; las opciones concretas sí deben contrastarse con el equipo real. Para dudas pendientes consultar [por verificar](por-verificar.md). No hay búsqueda en segundo plano ni trabajo hasta una hora garantizada.
