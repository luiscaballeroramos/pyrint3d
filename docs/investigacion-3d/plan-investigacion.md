# Investigación profunda: datos útiles sin relleno

[Índice](README.md) · [Cobertura anterior](cobertura.md) · [Dudas actuales](por-verificar.md)

**Estado: campaña documental finalizada con límites y dudas pendientes.** El detalle y las condiciones para continuar están en [cobertura profunda](cobertura-profunda.md).

## Objetivo y alcance

Investigar OrcaSlicer, Ender-3 V3 KE, filamentos, accesorios y modificaciones en profundidad: calibraciones, ejemplos, problemas, soluciones, recomendaciones, usos y funcionalidades.
Mantener consejos breves y convertir su respaldo en datos trazables que pueda reutilizar la aplicación.

- No perseguir un número de fichas ni horas de actividad: buscar decisiones nuevas y evidencia mejor que la actual.
- Cubrir equipo de serie, accesorios y modificaciones, siempre separados. Investigar una modificación no implica recomendarla ni ejecutarla.
- Trabajar desde este chat, sin procesos nocturnos, CLI ni agentes adicionales.
- No tocar perfiles reales, impresora, firmware, energía o código funcional de la aplicación.
- No asumir versión instalada de Orca, firmware, accesorios ni marcas de bobina. Documentar la aplicabilidad y las incógnitas.

## Punto de partida y huecos concretos

- 302 fichas, 115 fuentes, 40 rutas, 13 temas; máximo 29 palabras por ficha.
- Predomina documentación: solo dos fichas tienen contraste documental independiente. Eso no equivale a dos ensayos físicos.
- Falta separar sistemáticamente afirmaciones, medidas, condiciones de ensayo, resultados y límites de transferencia.
- Las funciones de Orca necesitan versión identificada, no solo referencia a una wiki cambiante.
- Los accesorios necesitan revisión/modelo concreto, requisitos y resultados comparables, no solo compatibilidad comercial.
- Hay cinco dudas abiertas: ventiladores KE, M600, procedimiento audiovisual del hotend, etiquetas FiberFlex y secado TPU95.
- Las fichas actuales no se descartan ni se vuelven a redactar para inflar recuentos. Se conservarán IDs, incluido ACC-002 retirado.

## Almacenamiento y reutilización

Ubicación: esta carpeta `docs/investigacion-3d`.
La copia externa se conserva como respaldo de la primera campaña, sin sincronización manual.

### Durante la preparación

Los Markdown incorporados siguen siendo el contenido canónico y utilizable. Se conserva el validador portátil.
No se crean datos ficticios, resultados vacíos ni estructuras de aplicación antes de aprobar.

### Tras aprobar: datos canónicos y vistas de lectura

Propuesta: tres archivos JSONL UTF-8, sin base de datos ni servicio:

| Archivo futuro | Contenido mínimo |
| --- | --- |
| `datos/fuentes.jsonl` | ID, entidad/título, URL, fechas conocidas, formato, versión/revisión cuando exista, relación con fuentes derivadas e interés comercial relevante. |
| `datos/evidencias.jsonl` | ID, fuentes con localizador, afirmación o resultado, tipo de evidencia, condiciones, medidas/unidades si existen, límites y discrepancias. |
| `datos/fichas.jsonl` | ID estable, tema, condición, acción, aplicabilidad, evidencias enlazadas, estado y sucesor si se retira. |

- Una entrada JSON por línea; referencias por ID, sin repetir la misma evidencia en varias fichas.
- Esquema versionado y documentado. Campos desconocidos explícitos, no valores inventados ni ceros usados como «sin dato».
- Valores medidos separados de los recomendados. Rangos y unidades explícitos; conservar carga, orientación, método y número de muestras cuando consten.
- Aplicabilidad: máquina/revisión, firmware, versión de slicer, material/producto, boquilla/placa y accesorio/modificación requerida; solo datos pertinentes.
- Tipo de evidencia separado de estado: documentación, dato de fabricante, ensayo publicado, caso reportado o hipótesis; aceptada, provisional, contradicha o retirada.
- D/C/P existentes se preservan durante la migración y se explicita su equivalencia; no se promociona evidencia automáticamente.
- Las recomendaciones siguen limitadas a 35 palabras entre condición y acción. El respaldo técnico puede ocupar más, pero solo con información útil.
- Los Markdown de fichas y fuentes pasarán a generarse de estos datos. No editar a mano dos versiones de la misma recomendación.
- Índice, metodología, cobertura y rutas diagnósticas podrán seguir siendo documentos editoriales, enlazando fichas sin duplicarlas.
- No se sustituirá la base Markdown hasta demostrar equivalencia de IDs, contenido, fuentes y enlaces. El historial Git permite revisar la transición; no hacer commits sin petición.
- La integración con la app queda fuera: entregar datos importables y su contrato, no nuevos módulos de UI ni almacenamiento de intentos.

## Qué profundidad aporta cada registro

| Tipo de hallazgo | Información que justifica conservarlo |
| --- | --- |
| Calibración | Objetivo, prerrequisitos, variable, rango justificado, lectura del resultado, criterio de aceptación/parada y qué recalibrar después. |
| Caso de fallo | Síntoma y contexto, causas alternativas, comprobación discriminante, cambio aplicado, resultado observado y límites de causalidad. |
| Comparativa | Configuración y muestras comparables, unidades, método, resultado favorable/desfavorable y costes o compromisos. |
| Funcionalidad | Versión documentada, ubicación/nombre del ajuste, cuándo ayuda, interacción con otros ajustes y cuándo no usarla. |
| Material o componente | Referencia exacta, propiedades o requisitos verificables, compatibilidad física/térmica y límites del ensayo. |
| Uso/diseño | Necesidad real, carga/entorno, elección de geometría/material y ejemplo no crítico que permita comprobar la decisión. |

Si una fuente no permite completar estos puntos, registrar lo que realmente aporta y su límite; no completar por intuición.
Los protocolos de prueba son propuestas documentadas, no impresiones realizadas por el asistente.

## Bloques de investigación

Cada bloque parte de una pregunta sin resolver y contrasta documentación con evidencia práctica cuando exista.

| Bloque | Preguntas y entregable |
| --- | --- |
| Versiones de Orca | Qué funciones llegaron en qué versión, cambios de comportamiento, regresiones y limitaciones; contrastar versiones publicadas, documentación e incidencias reproducibles. |
| KE de serie | Primera capa repetible, mecánica, extrusión, ventilación, errores y mantenimiento; distinguir sensor, geometría, flujo y archivo mediante casos específicos KE. |
| Calibraciones | Temperatura, caudal, PA, Flow ratio, retracción, puentes, dimensiones y resonancias: protocolos comparables y ejemplos de interpretación correcta/incorrecta. |
| Funciones avanzadas | Scarf, Arachne, ironing, capas variables, modificadores, soportes, secuencia y pausas: interacciones, compromisos y casos donde empeoran el resultado. |
| Materiales | PLA/silk/mate/rápidos, PETG/PCTG, TPU, ASA/ABS, PA/PC/PP, solubles y cargados: TDS/SDS pertinentes, secado, humedad, anisotropía y uso real. |
| Componentes y modificaciones | Hotends, boquillas, placas, ventiladores, sensores, portabobinas, cerramientos y firmware alternativo: matriz de revisión/requisitos/beneficio/evidencia/riesgo, sin instrucciones eléctricas peligrosas. |
| Casos de diagnóstico | Fallos parecidos con causas distintas, solución fallida frente a confirmada, persistencia/reaparición y cuándo detener o escalar a soporte. |
| Diseño y usos | Encajes, insertos, clips, nervios, orientación, piezas exteriores y acabados; comparar alternativas para usos no críticos. |
| Eficiencia | Tiempo real frente a estimado, masa útil y desperdicio, energía y repetición de fallos; comparar calidad equivalente, no solo velocidad nominal. |
| Contradicciones | Resolver las cinco dudas actuales y las que aparezcan; registrar por qué no puede resolverse alguna y qué evidencia faltaría. |

No limitarse a fabricantes ya citados. Buscar ensayos originales y casos verificables de comunidades distintas.
Una recomendación de otra máquina puede aportar un mecanismo, pero no se convierte automáticamente en ajuste KE.

## Método de búsqueda y contraste por bloque

1. Auditar fichas existentes y formular preguntas concretas, no búsquedas genéricas de «trucos».
2. Leer originales: documentación/versiones, fabricantes y después ensayos/casos. Usar buscadores como descubrimiento, no como evidencia.
3. Capturar únicamente datos necesarios, con sección, página PDF, mensaje o minuto. Resumir en redacción propia, sin copiar obras completas.
4. Para vídeo, distinguir transcripción de observación visual. Si no puede verse la prueba, no afirmar que se verificó visualmente.
5. Evaluar condiciones, muestra, método, financiación/afiliación y fuentes de las que deriva. Dos republicaciones no son dos comprobaciones.
6. Contrastar afirmaciones cuantitativas y de compatibilidad; buscar también fallos, resultados negativos y contraejemplos.
7. Normalizar unidades sin borrar el valor/contexto original. No promediar recetas de productos o ensayos incompatibles.
8. Aceptar, ampliar ficha existente, consolidar duplicado, mantener provisional o descartar con motivo.
9. Guardar lote, validar y actualizar cobertura antes de continuar.
10. Si dos ampliaciones con enfoques o familias de fuentes distintas no aportan evidencia útil, cerrar ese hueco como limitado/saturado, indicando consultas y qué falta. No declarar agotado internet.

La cobertura de la nueva campaña incluirá preguntas, consultas realizadas, fuentes revisadas, decisiones, bloqueos y próxima acción, sin volcar páginas completas.
No superar accesos restringidos, iniciar autenticaciones ni instalar herramientas solo para mantener actividad.

## Secuencia de ejecución y todos

| ID | Trabajo | Prerrequisito / salida |
| --- | --- | --- |
| deep-audit | Auditar las 302 fichas y priorizar huecos | Plan aprobado; inventario y preguntas sin duplicar la campaña anterior. |
| deep-schema | Definir contrato de datos y migración piloto | Auditoría; probar fichas simples, numéricas, contradictorias y retiradas antes de convertir todo. |
| deep-corpus | Convertir la base y generar vistas | Piloto validado; conservar 302 fichas vigentes, 115 fuentes e IDs retirados, sin inventar evidencia ausente. |
| deep-versions | Investigar versiones y funciones de Orca | Base estructurada; matriz de disponibilidad y casos. |
| deep-ke | Investigar KE y casos de diagnóstico | Base estructurada; evidencias específicas de equipo/revisión. |
| deep-calibration | Profundizar protocolos y ejemplos | Base estructurada; pruebas documentadas y criterios de interpretación. |
| deep-materials | Investigar materiales y datos de producto | Base estructurada; propiedades, secado y contradicciones contextualizadas. |
| deep-components | Investigar accesorios y modificaciones | Base estructurada; matriz de compatibilidad y resultados, sin ejecutar cambios. |
| deep-uses | Investigar diseño, usos y eficiencia | Base estructurada; ejemplos y comparativas pertinentes. |
| deep-reconcile | Contrastar evidencias y resolver discrepancias | Todos los bloques anteriores; independencia y duplicados revisados. |
| deep-diagnostics | Mejorar rutas diferenciales | Contraste; cada ruta enlaza evidencia/fichas y criterios de parada. |
| deep-validate | Validar corpus, generación y navegación | Rutas finalizadas; comprobaciones estructurales y semánticas. |
| deep-deliver | Cerrar cobertura y entregar datos | Validación satisfactoria; recuentos reales, novedades, límites y cómo reutilizar. |

Los bloques temáticos son independientes después de preparar la base, pero se ejecutarán secuencialmente desde este chat.
El estado operativo se mantiene en SQL de sesión; la cobertura del repositorio permite reanudar sin depender de esa sesión.

## Criterios de aceptación

- Migración sin pérdida de IDs, fuentes o significado; ninguna ficha retirada se reutiliza.
- JSONL válido, contrato versionado, referencias existentes, unidades/estados/aplicabilidad coherentes y sin registros huérfanos injustificados.
- Vistas generadas reproducibles; regenerar no produce cambios si los datos no cambian.
- Cada bloque entrega evidencia adicional útil, mejora demostrable de registros existentes o límite explícito; no se exige una cuota de filas.
- Calibraciones y casos diferencian resultado observado, recomendación y propuesta todavía no probada.
- Cifras asociadas a producto, versión y condiciones; no confundir parámetros de ensayo con valores seguros de servicio.
- Enlaces locales, anclas, fuentes y máximo de 35 palabras comprobados; revisar duplicados semánticos, no solo coincidencias de texto.
- Fichas y datos reutilizables sin ejecutar la aplicación; explicar contrato y flujo de regeneración.
- Ninguna prueba física propia fingida, ningún cambio en impresora/perfiles ni dependencia nueva innecesaria.
- Entrega con recuentos reales de evidencia nueva/reforzada/descartada y dudas pendientes, sin afirmar exhaustividad ni ejecución hasta una hora.
