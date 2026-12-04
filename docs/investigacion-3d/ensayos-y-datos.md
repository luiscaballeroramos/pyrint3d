# Ensayos, materiales y datos para futuras recomendaciones

[Índice](README.md) · [Fuentes](fuentes.md) · [Seguimiento](cobertura-profunda.md) · [Contrato de datos](contrato-datos.md)

Campaña documental: **2026-12-04**. Síntesis propia de fuentes originales, con métodos, resultados negativos y límites. No son ensayos realizados en la Ender-3 V3 KE.

## Alcance y resultados

La primera pasada investigó resistencia y masa, humedad, fluencia, secado, caudal, precisión dimensional y datasets visuales. Incorporó **9 fuentes, 13 evidencias y 6 fichas**; reforzó otras dos. Una segunda pasada sobre dudas pendientes añadió nueve fuentes y seis evidencias; cuatro siguen provisionales. La tercera añadió dos fuentes y dos evidencias sobre datos multimaterial y exportación OrcaSlicer. La cuarta añadió tres fuentes y tres evidencias sobre trazabilidad, estándar 3MF y versionado de datasets.

El objetivo no es acumular enlaces indiscriminadamente, sino conservar información que permita responder después: **qué se midió, en qué condiciones, qué significa y qué no demuestra**. Una evidencia aceptada puede describir únicamente metadatos de un catálogo; no equivale a haber validado sus imágenes.

No se descargaron artículos completos, vídeos, imágenes ni archivos de datasets. Se guardaron resúmenes propios y metadatos. No se activaron tareas programadas ni se modificó la impresora.

## 1. Más relleno no siempre significa más resistencia por gramo

[E35: artículo original de Bembenek y colaboradores](fuentes.md#e35) ensayó PLA y PET-G Spectrum en una **Ender 3 v2, no KE**, con tres probetas por configuración: 57 de cada material.

Una comparación especialmente útil está en los conjuntos PET-G 9 y 13:

| Magnitud publicada | Relleno 0% | Relleno 100% |
| --- | ---: | ---: |
| Masa media | 7,70 g | 16,35 g |
| Resistencia nominal a tracción | 16,440 MPa | 21,752 MPa |
| Resistencia específica calculada | 33 516,4 N m/kg | 20 885,0 N m/kg |

El 0% **conserva paredes de 1,2 mm y tapas**. No representa una pieza sin estructura. La resistencia nominal se calcula usando la sección exterior como si fuera maciza; la específica emplea la densidad aparente obtenida de masa y volumen CAD.

**Qué permite concluir:** el objetivo importa. Maximizar carga de rotura, minimizar masa y obtener rigidez son problemas distintos. Un resultado favorable por gramo no convierte una pieza hueca en la mejor opción para compresión, pandeo, tornillos o impacto.

**Qué no se adopta:** un porcentaje universal de relleno. El artículo contiene porcentajes resumidos y una propuesta de alrededor de 50% que no deben confundirse con un óptimo demostrado para todas las piezas. Se conservan los valores tabulados y la discrepancia, sin fabricar un consenso.

Para un futuro recomendador, interesaría almacenar masa, geometría, paredes, tapas, orientación, modo de carga y resultado por probeta. Las medias de tres muestras no deben convertirse artificialmente en tres resultados individuales.

## 2. Un ensayo de altura de capa puede estar cambiando también las tapas

El mismo [E35](fuentes.md#e35) mantuvo cinco capas sólidas arriba y abajo al comparar alturas de 0,12 y 0,28 mm. Eso cambia el espesor de cada tapa de **0,6 a 1,4 mm**.

Por tanto, el resultado no aísla únicamente altura de capa o adhesión entre capas: también cambian estructura y masa. Es una advertencia útil para leer comparativas de internet y diseñar pruebas propias.

**Información que conviene obtener:** espesor físico de paredes/tapas, masa, orientación y trayectorias, además de la altura nominal. Si se busca estudiar el efecto de altura, controlar esas variables; si interesa comparar perfiles completos, declarar que se comparan configuraciones y no una única causa.

## 3. La humedad de una pieza PA-CF cambia el significado de su ficha técnica

[E36: ensayo de CNC Kitchen](fuentes.md#e36) comparó productos SUNLU PA6-CF y PA12-CF recién impresos, acondicionados y tratados térmicamente antes del acondicionamiento. El autor recibió los materiales y declara enlaces afiliados; no es una comparación independiente de esos intereses.

El acondicionamiento descrito fue de tres días alrededor de 75% HR y 35 C, seguido de al menos un día de equilibrado. El PA6-CF acondicionado retuvo aproximadamente **56% de la resistencia XY** del estado recién impreso; en el PA12-CF sin recocido se reportó una pérdida cercana a **15%**. El comportamiento al impacto mejoró con humedad en las pruebas descritas.

Esto no significa que haya que imprimir filamento húmedo. Son dos preguntas diferentes:

- **Antes de extruir:** humedad del filamento y calidad del proceso.
- **Después de imprimir:** propiedades de la pieza tras equilibrarse con su ambiente.

**Utilidad futura:** comparar propiedades en el estado de servicio, registrando producto concreto, orientación, acondicionamiento y método. No mezclar resistencia seca de una marca con resistencia acondicionada de otra para construir un ranking.

El número de réplicas no quedó establecido en el texto leído. No se adoptan recetas de recocido ni temperaturas del ensayo como límites de servicio o prueba de compatibilidad con la KE.

## 4. Una prueba de rotura breve no responde cuánto se deformará una pieza

[E36](fuentes.md#e36) incluye bloques comprimidos por tornillos y piezas tipo resorte cargadas durante días. El orden de comportamiento de los materiales cambia entre ambas pruebas. Reapretar un tornillo modifica la historia de carga, y su par no es una medición directa de fuerza constante.

[E43: metodología de fluencia a compresión](fuentes.md#e43) aporta una distinción importante: medir deformación con el tiempo exige controlar carga, alineación, fricción y ambiente. Se leyeron las secciones metodológicas indicadas, no toda la construcción ni validación del equipo.

**Datos valiosos para piezas funcionales:** deformación inicial, evolución temporal, recuperación al retirar carga, temperatura, humedad, geometría y modo de carga. No basta con «aguantó X» una sola vez.

No se propone construir el equipo del artículo ni usar cargas potencialmente peligrosas. Para piezas críticas, estos ensayos publicados no sustituyen dimensionamiento y validación profesional. Las dos fuentes tampoco son réplicas independientes del mismo experimento PA6-CF.

## 5. Secado: consigna, masa y humedad no son la misma medida

[E37: comparación de métodos de secado](fuentes.md#e37) aporta resultados negativos útiles:

- En su sistema de vacío sin calentamiento, diez días produjeron una pérdida de masa de aproximadamente 0,1–0,2% por bobina. No hubo una mejora clara del Benchy PETG mostrado.
- Al devolver las bobinas al aire recuperaron aproximadamente la masa perdida en unos cinco días.
- El deshidratador calentado retiró más masa y más rápidamente en esa comparación.
- Con consigna de 75 C, el autor reportó unos 65 C en el nivel inferior y 55 C en el superior.

**Límites:** la pesada de bobina completa no identifica químicamente agua del polímero; puede incluir el soporte. Una meseta de masa no demuestra por sí sola sequedad del núcleo. Material y posición cambiaron a la vez en el deshidratador, por lo que tampoco se aíslan sus efectos.

El texto presenta una inconsistencia entre la lista inicial de materiales y los resultados atribuidos a PETG; queda registrada. No se traslada el resultado a ABS ni se generaliza a todos los equipos de vacío.

**Aplicación:** registrar aparato, posición, temperatura medida, tiempo, tara y evolución de masa, manteniendo los límites del fabricante del material y la bobina. Las temperaturas anteriores son observaciones del ensayo, **no instrucciones de secado**. No se recomienda horno doméstico ni vacío improvisado.

Esta investigación **no resuelve** el desacuerdo 65/70 C de PolyFlex TPU95, que permanece en [por verificar](por-verificar.md).

## 6. Caudal: una cifra sin montaje y criterio de fallo es poco reutilizable

[E38: ensayo de Mosquito/Voron 0](fuentes.md#e38) utilizó extrusión libre y pesadas, no impresión sobre una capa. Con DuraPro ABS, el autor situó la caída apreciable de caudal alrededor de 15 mm3/s a 210 C y 20 mm3/s a 240 C en el hotend estándar.

Estos valores **no son máximos de la KE**. El entorno térmico, aislamiento, material, extrusor y método importan. Que salga una masa determinada tampoco garantiza adhesión, acabado o estabilidad durante una pieza.

Para reutilizar ensayos, registrar qué significa «máximo»: pérdida de masa, patinamiento, defecto superficial, unión insuficiente u otro criterio. No combinar umbrales distintos en una tabla como si midieran lo mismo.

No se adoptan las pruebas del artículo fuera de rangos del fabricante ni sus modificaciones. Ante errores térmicos se detiene la impresión y se sigue el diagnóstico del fabricante, sin anular protecciones.

## 7. Precisión dimensional: candidato prometedor, resultado todavía provisional

[E39: resumen original de Fales y colaboradores](fuentes.md#e39) describe **480 réplicas** de una viga VEX: dos materiales, cuatro patrones, seis densidades y diez muestras por combinación, realizadas en Prusa MK4. La referencia son dimensiones medias de diez piezas originales, medidas con CMM.

Es interesante por las réplicas y el diseño comparativo, pero aquí solo se leyó el resumen y los metadatos editoriales. Falta examinar métodos completos, parámetros, geometría y distribución por muestra.

No se convierte en tolerancia garantizada de la KE ni en recomendación de patrón. La fecha de recepción no es la de publicación: el editor indica publicación el **2026-04-23**. Su licencia declarada es **CC BY-NC 4.0**, no permiso irrestricto de reutilización comercial.

## 8. Datasets para IA: candidatos con niveles de preparación diferentes

| Candidato | Tarea y contenido declarado | Tamaño o cantidad verificados | Derechos y estado |
| --- | --- | --- | --- |
| [CAXTON, E40](fuentes.md#e40) | Estimar caudal, velocidad, Z y temperatura desde imágenes próximas a la boquilla | Artículo: 1 272 273 imágenes iniciales y 946 283 tras filtrado; 192 impresiones, ocho CR-20 Pro | Dataset no inspeccionado; licencia no verificada; catálogo Cambridge inaccesible en esta consulta |
| [Zenodo defectos v2.0.0, E41](fuentes.md#e41) | Imágenes normales y defectos de extrusión, desplazamientos e hilos; tres ángulos y recortes | API: 48 391 611 384 bytes en tres ZIP; cantidad de imágenes no comprobada | Metadatos declaran CC BY 4.0; contenido y particiones no inspeccionados |
| [Mendeley defectos v1, E42](fuentes.md#e42) | Warping, delaminación y huecos entre trazos; imágenes preprocesadas | Tamaño y número de imágenes desconocidos | Licencia no verificable en la respuesta leída; provisional, no listo para entrenar |
| [Mendeley PETG tracción v1, E46](fuentes.md#e46) | Datos tabulares de diseño de impresión y propiedades de tracción PETG | Número de filas y tamaño no visibles; catálogo describe hojas de diseño factorial y resultados | El resultado indexado oficial menciona CC BY 4.0, pero la página consultada deja el campo vacío; provisional |
| [Zenodo PETG fatiga v2, E47](fuentes.md#e47) | Dimensiones, tensión, compresión, fatiga, SEM, fotos y modelos | Nueve archivos; 1 409 290 513 bytes según API, ≈1,41 GB decimal | Metadatos API declaran CC BY 4.0; archivos y método no inspeccionados |
| [Mendeley FDM multimaterial v2, M53](fuentes.md#m53) | Parámetros de impresión y respuestas de tracción, dureza y rugosidad en diez polímeros | El catálogo declara 500 ejecuciones/muestras; no muestra archivos ni tamaño en la consulta | Licencia no visible. El artículo asociado discrepa sobre 500 muestras frente a 500 combinaciones × 3 réplicas; provisional |

**Aviso de almacenamiento:** Zenodo supone aproximadamente **48,4 GB comprimidos**, por encima del umbral de 10 GB mencionado. Cada ZIP supera individualmente ese umbral; el espacio descomprimido sería adicional y no está verificado. Solo se consultó su catálogo, no se descargó ninguno.

### Qué enseña realmente CAXTON

El [artículo original](fuentes.md#e40) combina cuatro salidas bajo/bueno/alto. Su exactitud global publicada de **84,3%** corresponde a estimación de parámetros en su evaluación; no significa 84,3% de impresiones perfectas.

Los datos contienen etiquetas de parámetros, **no diagnósticos físicos inequívocos**. Z alto y caudal bajo pueden producir trazos separados similares. Una foto no permite concluir automáticamente cuál debe corregirse.

La selección de datos también cambia la tarea:

1. Se retiraron impresiones fallidas completas.
2. Se eliminaron 15 imágenes después de cambios de parámetros; a 2,5 imágenes/s son seis segundos de transición.
3. Hubo filtros adicionales de valores anómalos e imágenes oscuras.

El entrenamiento se hizo con PLA y cámaras próximas a boquilla. Las demostraciones con otras máquinas/materiales no validan por sí solas una cámara distinta en la KE.

La vista local puede perder desprendimientos globales, grietas, warping y otros fallos. El artículo reconoce correcciones innecesarias y oscilaciones. No se ha implementado control automático aquí.

### Condiciones mínimas antes de entrenar

- **Separar por impresión, máquina o periodo**, no repartir al azar fotogramas vecinos de una misma pieza. El artículo publica 70/20/10, pero la sección leída no explicita agrupación por impresión; verificarla, no presumir que hubo fuga de datos.
- Identificar originales, recortes y aumentos para que derivados de una imagen no acaben a ambos lados de la evaluación.
- Distinguir etiqueta de parámetro, defecto visible, causa confirmada y resultado funcional. Son objetivos distintos.
- Conservar ejemplos negativos y casos ambiguos; permitir que el sistema responda «no se puede determinar».
- Medir por clase y por máquina, además de una exactitud agregada; evaluar especialmente falsos avisos y fallos no detectados.
- Confirmar licencia y procedencia por dataset. Licencias de artículo, datos, código, diseño de hardware y pesos no son intercambiables.
- Mantener una evaluación propia separada de cualquier ajuste del modelo; sin fotografías etiquetadas de la KE no se puede afirmar rendimiento en ella.

El pequeño archivo de datos de gráficos enlazado desde el artículo CAXTON no debe confundirse con su dataset de casi un millón de imágenes. Tampoco se adopta la afirmación de «alta exactitud» del dataset Mendeley de defectos sin métrica ni protocolo comprobables. El Zenodo PETG es más manejable que el conjunto visual de 48,4 GB, pero tamaño y licencia no sustituyen la revisión de variables, documentación y estructura de grupos.

## Segunda pasada: dudas marcadas para verificar

Se releyó el [listado de pendientes](por-verificar.md) y se comprobó documentación actual de producto y firmware:

### Fiberlogy FiberFlex 40D

Las páginas SKU inglesas de [S1, M51](fuentes.md#m51) y [S2, M52](fuentes.md#m52) muestran **Airflow 50–75%**. La página polaca S2 dice *Nawiew* (ventilación). Sin embargo, la página general inglesa [M24](fuentes.md#m24) aún dice **Humidity** y la ficha técnica [M45](fuentes.md#m45) no contiene el intervalo.

Esto cambia la interpretación de la discrepancia: ya no parece únicamente una traducción polaca frente a inglesa; las páginas actuales específicas S1/S2 coinciden en la etiqueta de ventilación y difieren de la página general. Es plausible que esta última conserve una etiqueta antigua o errónea, pero no se conoce qué ventilador ni referencia define ese porcentaje. Sigue sin justificarse tratarlo como humedad ambiental de almacenamiento o como ajuste exacto de la KE.

### PolyFlex TPU95

La página actual de producto de [Polymaker, M23](fuentes.md#m23), y la tabla HTML de su TDS [M41](fuentes.md#m41), indican **70 C / 8 h** para PolyFlex TPU95 convencional. El canal mayorista europeo [M34](fuentes.md#m34) mantiene **65 C / 8 h** con la condición «solo si absorbió humedad». La documentación principal consultada inclina la lectura hacia 70 C, pero no desautoriza formalmente la página mayorista ni resuelve la instrucción para un lote determinado; la evidencia permanece contradicha.

Se localizó una TDS oficial identificada por su índice como V5.5, con 70 C / 8 h. La descarga produjo contenido PDF crudo no legible en la consulta, de modo que **no se atribuye lectura directa ni se incorpora como evidencia adicional**.

### Creality KE: piezas, pausa y mantenimiento

- La lista oficial [C26](fuentes.md#c26) confirma dos SKU de ventilador axial 2510 marcados 24 V y un 4010 de pieza cuyo texto continúa literalmente como **24VV**. No inferimos que la segunda V sea un error tipográfico: hacen falta revisión, etiqueta de pieza, conector y polaridad.
- El repositorio oficial histórico [C27](fuentes.md#c27) define M600. El archivo oficial actual de [macros de ejemplo K06](fuentes.md#k06) también publica un bloque `[gcode_macro M600]`, pero lo identifica como muestra que debe ajustarse. La página de descargas [C29](fuentes.md#c29) ofrece V1.1.0.15; ninguno de estos datos verifica qué macro/configuración tiene activa la impresora del usuario.
- La guía de mantenimiento [C28](fuentes.md#c28) enlaza un tutorial de limpieza de boquilla/heatbreak y vídeo de reemplazo de boquilla específico KE. No se reprodujeron esos vídeos. Se confirma que existe una referencia oficial, **no** el procedimiento audiovisual completo ni sus pasos para una fuga concreta.

### Dos resúmenes nuevos de ensayos mecánicos

- El resumen universitario de [vigas puente PLA, E44](fuentes.md#e44), informa un marco experimental/analítico, con luces de 60 a 140 mm y anchos críticos de viga modelados de 1,2 a 4,3 mm; reporta R² hasta 0,9433. Esto apunta a pandeo y tensiones térmicas además del simple «hilo caído». El PDF del artículo devolvió 403, así que los parámetros y el diseño de muestras no se conocen; la evidencia queda provisional. No es un perfil de puente para la KE.
- El resumen institucional de [fluencia PETG, E45](fuentes.md#e45), describe muestras con filamento alineado paralelo/perpendicular, una etapa de carga de 5 h seguida por recuperación y otra de 20 h sin fase adicional de recuperación. Confirma la importancia de anisotropía y tiempo, pero no se leyó el método completo ni los resultados por muestra. Los intervalos de 50% y 70% descritos como ajuste de modelos **no son cargas admisibles**.

La página de mantenimiento, los resúmenes y los catálogos aclaran dónde buscar, pero no eliminan la necesidad de leer los originales, confirmar el lote/revisión o validar el uso real. Las cuatro evidencias nuevas marcadas provisionales no respaldan fichas activas.

## Tercera pasada: datos multimaterial y registro de intentos

### Dataset experimental multimaterial: atractivo, pero no listo para entrenar

El catálogo oficial [Mendeley v2, M53](fuentes.md#m53) vincula el dataset con el artículo [HMQ-ES-Stack-GBR, E48](fuentes.md#e48). La descripción declara diez familias de polímero y resultados de resistencia a tracción, dureza Shore y rugosidad. La página del artículo devolvió 403; los resultados indexados sí permiten reconocer el diseño general, pero no sustituir la lectura del método.

Hay una discrepancia clave en el tamaño efectivo: el artículo indexado describe **500 configuraciones de proceso con tres réplicas cada una (1500 piezas)**, pero en otros pasajes habla de 500 muestras físicas; Mendeley también llama 500 al número de ejecuciones/muestras. La sección de archivos del catálogo no mostró contenido en la respuesta consultada. Por tanto, se desconocen número de filas, tratamiento de réplicas, licencia efectiva de los archivos y unidades completas; no descargué datos.

El artículo indexado informa una validación hold-out 80/20 y cinco pliegues, con R² internos altos para algunas respuestas. No se encontró una descripción verificable de partición agrupada por configuración, material o lote. Como hay réplicas, conviene comprobar si todas las muestras de una misma configuración quedan en un solo grupo antes de interpretar el rendimiento; **no afirmo que haya ocurrido fuga de datos**. Una división aleatoria de réplicas mediría interpolación dentro de diseños ya conocidos, no necesariamente predicción de un diseño, material o impresora nuevos. Las cifras publicadas no predicen calidad en Ender-3 V3 KE ni en perfiles OrcaSlicer.

### Lo que la interfaz ya registra y qué faltaría para aprender de los intentos

La [interfaz actual](../../pyrint3d/interfaz.py) permite asociar a un intento impresora y material en texto, fecha, resultado general, comentarios, siete ajustes numéricos (boquilla, altura de capa, temperaturas, velocidad, flow ratio y pressure advance) y adjuntos STL/3MF/G-code/fotografías. La propia pantalla indica un máximo de 20 MiB por archivo y 64 MiB por envío. El modelo [Attempt](../../pyrint3d/registro.py) valida esos campos; los adjuntos conservan tamaño y hash. Esto es una base útil para un historial personal, pero no proporciona todavía una tabla experimental comparable ni etiquetas separadas de síntoma, medición y causa confirmada.

La documentación oficial de OrcaSlicer [O20](fuentes.md#o20) ayuda a priorizar los adjuntos: un proyecto puede preservar objetos y ajustes; un **Gcode.3MF** exportado contiene G-code más datos de impresora/material/proceso; las estadísticas JSON opcionales incluyen estimaciones de tiempo, capas, volumen/peso y unidades declaradas. El G-code plano no lleva esos metadatos según la documentación. Esas estadísticas son **estimaciones del laminador**, no consumo medido ni evidencia de que la impresión salió bien. No se ha inspeccionado un archivo producido por la instalación local.

| Dato que interesa | Ya registrado | Qué convendría añadir o distinguir si se amplía la interfaz |
| --- | --- | --- |
| Reproducir condiciones | Siete ajustes básicos y texto de impresora/material | Modelo y revisión de impresora, firmware, laminador/versión, boquilla/material/lote y superficie; mantener cada campo opcional si no se conoce |
| Recuperar configuración | Acepta 3MF y G-code; hasta 20 MiB por adjunto | Preferir adjuntar proyecto o Gcode.3MF de Orca cuando exista; guardar el G-code plano no recupera todos los perfiles. Revisar límite de tamaño antes de diseñar una ampliación |
| Respuesta del intento | Pendiente/éxito/parcial/fallida y comentario libre | Categoría observable de defecto, etapa donde aparece y medición cuantitativa con unidad e instrumento; separar “causa sospechada” de “confirmada” |
| Comparar experimentos | Proyecto e intentos con IDs | ID común de experimento/configuración y réplica para agrupar repeticiones; anotar el cambio deliberado entre variantes |
| Evitar falsa precisión | Campos numéricos aceptan valores conocidos o vacíos | Mantener desconocido/no medido separado de cero; guardar estimaciones de slicer aparte de medidas reales |

No propongo cambiar la interfaz todavía: el archivo etiquetado se usa aquí para aterrizar qué información falta y qué puede capturarse ya. Un primer piloto podría limitarse a registrar por impresión el archivo de proyecto, versión de slicer, material/lote, resultado y una foto; mediciones de masa o dimensiones solo cuando se disponga del instrumento y método adecuados. No conviene hacer obligatorio un formulario largo ni inferir causas desde fotografías sin confirmación.

## Cuarta pasada: trazabilidad y escritura fiable

El README compartido de otro flujo de datos aporta patrones operativos que encajan con un futuro registro de impresiones: validar registros antes de escribir, versionar el esquema, reintentar operaciones tras refrescar la revisión y hacer los conflictos visibles. La adaptación requiere una diferencia importante: dos impresiones con material, perfil y hora parecidos pueden ser réplicas válidas. Por eso, la clave de idempotencia de una operación reintentada no debe confundirse con la identidad científica del intento; conservar el `attempt_id` único y añadir un identificador de experimento/configuración y réplica para agrupar sin deduplicar resultados reales.

Para datos que después se analizarán, conviene no sobrescribir silenciosamente una medición corregida por una importación o un perfil parseado. Mantener el original, registrar la corrección y su motivo, y guardar el origen del campo (entrada manual, archivo, extracción automática) permite auditar diferencias. El esquema versionado, los valores desconocidos explícitos y el rechazo de campos malformados evitan que `0`, vacío y no medido se mezclen.

La [recomendación W3C PROV-O, D01](fuentes.md#d01) ofrece un vocabulario general de procedencia: entidades, actividades y agentes; uso, generación y derivación. No hace falta adoptar RDF para aprovechar la idea:

- **Entidades:** proyecto 3MF, G-code, foto, perfil, medida o resultado.
- **Actividades:** preparar/laminar, imprimir, medir, importar o corregir.
- **Agentes:** persona o software que realiza/produce cada paso; impresora y versión se registran como contexto del proceso.

La norma [ISO/IEC 25422:2025, M54](fuentes.md#m54) define la suite de formato 3MF (Core y extensiones); no garantiza que cualquier archivo incluya las mismas extensiones o todos los ajustes. OrcaSlicer documenta sus datos de proyecto/Gcode.3MF y estadísticas propias en [O20](fuentes.md#o20). Para una futura extracción se deberían registrar formato, exportador y versión, huella del archivo, campos efectivamente presentes y valores originales; no inferir que el archivo contiene todos los valores de la pantalla.

La documentación de [Mendeley Data API, D02](fuentes.md#d02) indica que una versión pública agrupa metadatos y uno o más archivos, y que una publicación posterior genera una nueva versión en vez de editar la pública existente. Esto matiza el dataset anterior: que la sección “Files” no apareciera en la página extraída **no demuestra que no existan archivos**. La ficha de Mendeley sigue provisional hasta obtener una lista pública fiable de ficheros, licencia y conteo reconciliado para esa versión concreta.

Para el uso personal actual, una privacidad importante permanece: el [README de la aplicación](../../README.md) indica que el almacenamiento GitHub es privado pero no está cifrado por la aplicación; el módulo cifrado no está conectado y las copias actuales no lo incluyen. Antes de entrenar o exportar, definir explícitamente qué datos se comparten, excluir nombres/tokens e información no necesaria y probar una copia/restauración con los datos que realmente se usarían.

## Qué información merece recopilar a partir de ahora

Estas son **propuestas de recopilación**, no pruebas ya realizadas ni nuevas funciones implementadas:

| Objetivo | Datos que aportarían valor | Pregunta que permitirían abordar |
| --- | --- | --- |
| Consejos con fuentes | Afirmación, localizador, condiciones, límites, revisiones y contradicciones | ¿Este consejo se sostiene para mi material y máquina? |
| Comparar perfiles | Proyecto, versión, material/lote, geometría, masa y resultado por impresión | ¿Mejora el perfil completo o solo cambia el aspecto? |
| Medidas y encajes | Dimensión nominal y medida, orientación, instrumento y repeticiones | ¿Hay sesgo estable o dispersión que una compensación no arregla? |
| Secado y conservación | Estado inicial, aparato, posición, temperatura real, tara y tiempo | ¿El cambio observado es reproducible y atribuible al secado? |
| Diagnóstico asistido | Fotos contextualizadas, parámetros, comprobaciones y causa confirmada o desconocida | ¿Qué hipótesis merece comprobar primero sin confundir síntoma y causa? |
| Eficiencia real | Tiempo, masa útil, soportes, fallos y consumo medido si existe instrumento adecuado | ¿Qué configuración reduce coste por pieza válida, no solo por intento? |
| Piezas funcionales no críticas | Geometría, ambiente, orientación y deformación temporal | ¿La pieza mantiene su función con el tiempo? |

Para consejos de lectura, la primera utilidad razonable es **recuperar evidencias y citar sus límites**, no entrenar un modelo con todas las fichas como si fueran verdades universales. Un futuro modelo visual necesitaría otro conjunto de datos y otra evaluación.

También aparecen oportunidades para herramientas: comparador de ensayos con condiciones equivalentes, detector de contradicciones documentales, historial de bobinas y asistente de diagnóstico que pida evidencia antes de recomendar cambios. Son hipótesis de utilidad, **no demanda de mercado demostrada**.

## Lecturas incompletas, exclusiones y siguiente investigación

- Estudios localizados sobre humedad y acondicionamiento térmico devolvieron 403/406; no se usan sus fragmentos del buscador como resultados.
- Para CAXTON se leyó la copia original alojada en PMC. El catálogo Cambridge devolvió 503; no se atribuye lectura a sus archivos.
- El artículo asociado al catálogo Zenodo no fue accesible en esta sesión; solo se validaron metadatos del depósito.
- El artículo de puentes PLA, DOI `10.3390/polym18020261`, solo pudo leerse a nivel de resumen institucional; su evidencia sigue provisional.
- El artículo multimaterial HMQ-ES-Stack-GBR devolvió 403. El catálogo Mendeley se pudo leer, pero no mostró archivos/licencia en esta consulta; su conteo de muestras difiere de lo descrito por el artículo y se conserva como provisional.
- Un dataset de Kaggle anunciado como 500 ensayos no se incorporó: procedencia, licencia y naturaleza real o sintética no verificadas.
- Se consultó la guía de tolerancias de OrcaSlicer; no se añadió otra ficha para repetir cobertura existente.
- Los tres artículos CNC Kitchen pertenecen al mismo autor. Son experimentos distintos, no tres confirmaciones independientes de una afirmación.

Las siguientes lagunas más útiles son: aclaración del fabricante sobre el campo 50–75% de FiberFlex; resolución de la diferencia TPU95 para una versión/lote; cableado y macros de la revisión KE concreta; métodos/datos completos de puentes y fluencia; y licencia, archivos, conteo y partición agrupada del dataset FDM multimaterial. La lista marca prioridades, no promete ejecución desatendida.

## Integración en la biblioteca

La primera pasada añadió E35–E43. La segunda añadió E44–E47, M51–M52, C28–C29 y K06. La tercera añadió E48 y M53 y amplió O20. La cuarta añadió M54, D01–D02 y tres evidencias de alcance documental; no se añadieron fichas activas. Se añadieron las fichas CAL-040, EFI-011, TEC-012, DIS-017, QUA-053 y MAT-047; se reforzaron MAT-002 y VEL-007 sin importar límites numéricos de otras máquinas.

Las evidencias canónicas conservan localizadores, condiciones y límites. `EV-PRECISION-REPLICAS`, `EV-MENDELEY-DEFECTOS`, `EV-PUENTE-ABSTRACT`, `EV-PETG-FLUENCIA`, `EV-MENDELEY-PETG-DATASET`, `EV-KE-CLEANING-TUTORIAL` y `EV-MENDELEY-FDM-MULTIMATERIAL` permanecen provisionales y no respaldan fichas activas. `EV-ORCASLICER-EXPORT-STATS`, `EV-ISO-3MF-SCOPE`, `EV-W3C-PROV-O` y `EV-MENDELEY-DATA-VERSIONING` documentan formatos, modelos o APIs, no resultados impresos. Ninguna ficha nueva se presenta como ensayo propio o contraste independiente de grado C.

Tras cuatro pasadas: **199 fuentes, 195 evidencias, 363 fichas vigentes y una retirada**. Las 61 rutas de diagnóstico no cambian.
