# Diagnóstico rápido

[Índice](README.md)

Rutas de consulta, **no diagnósticos concluyentes**. Los enlaces llevan a la sección; buscar el ID para la ficha concreta.
Probar un cambio cada vez. Si hay choque, daño o error térmico, detener antes de investigar.

**Antes de probar:** registrar síntoma, momento, material y último cambio. Una prueba con material seco, menor caudal o modelo simple separa causas; no garantiza diagnóstico único.
Inspecciones mecánicas/cables: máquina fría y apagada. No hacer mediciones eléctricas energizadas ni puentear protecciones.

## Rutas básicas

| Veo... | Consultar primero | Después, si persiste |
| --- | --- | --- |
| Primera capa no se pega | [KE-006: residuos/nivelado](temas/ender-3-v3-ke.md#primera-capa) | [MAT-027: placa](temas/materiales.md#cargas-limpieza-y-defectos); [KE-007: altura](temas/ender-3-v3-ke.md#primera-capa) |
| Solo falla un lado de la cama | [KE-008: inclinación/estructura](temas/ender-3-v3-ke.md#primera-capa) | No compensarlo con flujo global |
| Primera capa falla siempre en la misma zona | [KE-049: ubicación y placa](temas/ender-3-v3-ke.md#primera-capa) | Registrar pruebas y consultar soporte; no atribuirlo sin más al calentador |
| Primera capa cambia tras calibrar | [KE-048: offsets en perfil e impresora](temas/ender-3-v3-ke.md#primera-capa) | [KE-007: altura inicial](temas/ender-3-v3-ke.md#primera-capa); no copiar cifras de otra máquina |
| Boquilla raya o golpea cama | [KE-009: detener y soporte](temas/ender-3-v3-ke.md#primera-capa) | No insistir con autonivelados |
| Esquinas levantadas | [MAT-025: adhesión/entorno](temas/materiales.md#cargas-limpieza-y-defectos) | [SOP-012: orejas](temas/soportes-diseno.md#sujeción-a-la-cama); [SOP-038: chapa](temas/soportes-diseno.md#sujeción-a-la-cama) |
| Skirt no evita despegue | [SOP-040: falda frente a brim](temas/soportes-diseno.md#sujeción-a-la-cama) | Revisar cama y primera capa |
| Brim muy difícil de retirar | [SOP-041: separación del brim](temas/soportes-diseno.md#sujeción-a-la-cama) | Una holgura excesiva pierde anclaje |
| Muchos hilos entre piezas | [MAT-003: humedad](temas/materiales.md#humedad-y-almacenamiento) | [MAT-024: boquilla/temperatura](temas/materiales.md#cargas-limpieza-y-defectos); [CAL-018/039: retracción y Z-hop](temas/calibracion.md#retracción-y-cierre) |
| Solo falla al aumentar velocidad | [CAL-008: caudal útil](temas/calibracion.md#temperatura-y-velocidad-real) | [CAL-005: temperatura](temas/calibracion.md#temperatura-y-velocidad-real) |
| Huecos entre líneas superiores | [CAL-016: flujo](temas/calibracion.md#pressure-advance-y-cantidad-extruida) | [QUA-015: espesor de tapa](temas/calidad.md#tapas-y-refrigeración) |
| Superficie superior abultada | [CAL-016: flujo](temas/calibracion.md#pressure-advance-y-cantidad-extruida) | Si solo ocurre con ironing: [QUA-018](temas/calidad.md#tapas-y-refrigeración) |
| Bulto/hueco en cada costura | [CAL-011: PA](temas/calibracion.md#pressure-advance-y-cantidad-extruida) | [QUA-009: seam gap](temas/calidad.md#costura) |
| Base más ancha que el resto | [QUA-012: pie de elefante](temas/calidad.md#medidas) | No escalar toda la pieza |
| Agujeros pequeños, exterior bien | [QUA-010: agujeros XY](temas/calidad.md#medidas) | [SOP-017: holgura de diseño](temas/soportes-diseno.md#resistencia-y-geometría) |
| Agujero horizontal se hunde arriba | [DIS-012: techo en punta](temas/diseno-funcional.md) | Solo si permite cambiar la sección; comprobar encaje |
| Soportes imposibles de retirar | [SOP-006: separación Z](temas/soportes-diseno.md#soportes) | [SOP-009: separación lateral](temas/soportes-diseno.md#soportes) |
| Cara sobre soporte muy mala | [SOP-001: orientación](temas/soportes-diseno.md#soportes) | [SOP-008: interfaz](temas/soportes-diseno.md#soportes) |
| Capas desplazadas de golpe | [KE-014: correas/fijación/choques](temas/ender-3-v3-ke.md#mantenimiento-y-diagnóstico) | [KE-015: roce con relleno](temas/ender-3-v3-ke.md#mantenimiento-y-diagnóstico) |
| Puntas pequeñas se deforman | [QUA-020: tiempo de capa](temas/calidad.md#tapas-y-refrigeración) | [MAT-026: entorno demasiado caliente](temas/materiales.md#cargas-limpieza-y-defectos) |
| TPU se atasca | [MAT-018: velocidad/recorrido](temas/materiales.md#petg-y-tpu) | [MAT-019: retracción](temas/materiales.md#petg-y-tpu) |
| Pieza funcional se rompe fácil | [SOP-015: orientación de carga](temas/soportes-diseno.md#resistencia-y-geometría) | [SOP-014: paredes](temas/soportes-diseno.md#resistencia-y-geometría); [CAL-005: unión térmica](temas/calibracion.md#temperatura-y-velocidad-real) |
| Preview nunca alcanza los mm/s pedidos | [QUA-021: límites automáticos](temas/calidad.md#tapas-y-refrigeración) | No elevar límites sin calibrarlos |
| Texto o relieve desaparece al laminar | [QUA-051/052: trazos XY y altura Z](temas/calidad.md#capas-y-detalles) | Comprobar Preview y probar una muestra |
| Recipiente pierde agua | [DIS-016: estanqueidad](temas/diseno-funcional.md) | No confundir prueba sin presión con seguridad alimentaria o resistencia a presión |

## Diferenciar causas parecidas

| Veo... | Separar primero | Después / límite |
| --- | --- | --- |
| Cama oscila físicamente | [KE-024: fijaciones del carro](temas/ender-3-v3-ke.md#cama-y-estructura-distinguir-causas) | No es una corrección de malla ni flujo |
| Malla parece buena pero adhesión desigual | [KE-025: límites de compensación](temas/ender-3-v3-ke.md#cama-y-estructura-distinguir-causas) | [KE-023: referencia geométrica](temas/ender-3-v3-ke.md#cama-y-estructura-distinguir-causas); no medir contra carcasa |
| Ecos tras esquinas, sin desplazamiento global | [KE-026/031: resonancias y holguras](temas/ender-3-v3-ke.md#movimiento) | [VEL-004: aceleración exterior](temas/velocidad.md); sensor no repara mecánica |
| Bandas horizontales con avance irregular | [KE-027/028: Z y fijación de cabezal](temas/ender-3-v3-ke.md#movimiento) | No tratar toda banda como humedad o ringing |
| Extrusor no mueve engranajes | [KE-034: motor/conexión](temas/ender-3-v3-ke.md#extrusión-y-ventiladores) | Si sí giran pero no sale plástico: [KE-032/033](temas/ender-3-v3-ke.md#extrusión-y-ventiladores); no tirar a fuerza |
| Extruía bien y se corta a mitad | [KE-036: atasco, arrastre o heat creep](temas/ender-3-v3-ke.md#extrusión-y-ventiladores) | [MAT-045: bobina](temas/materiales.md#bobinas-y-alimentación); [ACC-012: recorrido añadido](temas/accesorios.md#alimentación-vigilancia-y-aire) |
| PETG se acumula en la boquilla | [MAT-046: primera capa y altura](temas/materiales.md#petg-y-tpu) | Caso individual en Prusa XL; no copiar su offset ni descartar otras causas |
| Atasco coincide con carga/descarga en GuppyScreen | [KE-047: modificación y cambio reciente](temas/ender-3-v3-ke.md#extrusión-y-ventiladores) | Caso individual con software opcional; no copiar macros ni atribuirle todos los atascos |
| Aumentar ventilación no evita atasco caliente | [KE-037: ventilador del disipador](temas/ender-3-v3-ke.md#extrusión-y-ventiladores) | Ventilador de pieza y de hotend cumplen funciones distintas |
| Temperatura imposible / error 2092 | [KE-040: posible sensor desconectado](temas/ender-3-v3-ke.md#errores-y-escalado-a-soporte) | Detener; no insistir calentando para «comprobar» |
| Error térmico 2509 o 2564 | [KE-041/043: circuito de boquilla](temas/ender-3-v3-ke.md#errores-y-escalado-a-soporte) | Registrar código/contexto y acudir a soporte; no subir protecciones |
| Error térmico 2510 o 2565 | [KE-042/044: circuito de cama](temas/ender-3-v3-ke.md#errores-y-escalado-a-soporte) | No confundir con boquilla ni corregir con adhesivo |
| Homing anómalo / 2022 o 2194 | [KE-038/039: movimiento y sonda](temas/ender-3-v3-ke.md#errores-y-escalado-a-soporte) | Parar ante riesgo de choque; no repetir homing indefinidamente |
| Falla archivo con código 2171 | [KE-045: perfil y laminado](temas/ender-3-v3-ke.md#errores-y-escalado-a-soporte) | [PER-009/012: 3MF y formato aceptado](temas/perfiles-archivos.md#intercambio); no culpar primero a mecánica |
| Hueco de soporte cambia pero resultado no | [SOP-007: redondeo por capa](temas/soportes-diseno.md#soportes) | [SOP-026/027: Organic e ironing](temas/soportes-diseno.md#soportes); mirar Preview |
| Canal inaccesible contiene soporte | [SOP-042: bloqueo y Preview](temas/soportes-diseno.md#soportes) | Comprobar también el apoyo del resto de la pieza |
| Ramas de soporte caen antes de sostener | [SOP-021/022: ángulo y diámetro](temas/soportes-diseno.md#soportes) | Separar estabilidad de ramas de calidad de interfaz |
| Puente se hunde sin fallar el resto | [QUA-027/028: flujo frente a densidad](temas/calidad.md#puentes-y-tiempo-de-enfriamiento) | [QUA-030: reducir luz/apoyo](temas/calidad.md#puentes-y-tiempo-de-enfriamiento); no bajar flujo global |
| Silk alterna brillo o colores | [FIL-004/006: orientación y giro](temas/variantes-filamento.md#pla-decorativo-y-especial) | [QUA-025: ralentización exterior](temas/calidad.md#puentes-y-tiempo-de-enfriamiento); no asumir humedad |
| Retracción aplicada no coincide con impresora | [PER-003: sobrescritura del filamento](temas/perfiles-archivos.md#perfiles) | Revisar valor efectivo antes de recalibrar o editar firmware |
| Agujeros desaparecen en Preview | [PRE-009: Close Holes](temas/preparacion.md) | [SOP-019: geometría no sólida](temas/soportes-diseno.md#resistencia-y-geometría); no corregir pasos XY |
| Preview muestra huecos en paredes | [QUA-048: fan speedup y extrusión](temas/calidad.md#capas-y-detalles) | Caso de Orca 2.2.0 con Marlin; revisar versión y refrigeración |
| Pared PETG se separa entre perímetros | [QUA-049: comparar laminados](temas/calidad.md#capas-y-detalles) | Caso de X1C; no presumir el mismo fallo en KE |
| Pared cubre agujero ciego en el aire | [QUA-050: orden de pared y puente](temas/calidad.md#puentes-y-tiempo-de-enfriamiento) | Comprobar disponibilidad de la opción y revisar Preview; no garantiza solución |
| Agujero vertical empieza sobre cavidad | [DIS-015: membrana sacrificable](temas/diseno-funcional.md) | Solo si puede retirarse; verificar el puente |
| Consumo estimado no coincide con peso disponible | [EFI-001/005: densidad y tara](temas/eficiencia.md) | [EFI-003: total de placa](temas/eficiencia.md); masa de objetos no incluye todo |
| Inserto arranca o atasca el tornillo | [DIS-002/003: diámetro real y profundidad](temas/diseno-funcional.md) | [DIS-004: límite de ensayo](temas/diseno-funcional.md); no confiar en carga de otra probeta |
| Tuerca cautiva no entra, gira o cae | [DIS-013/014: entrada y retención](temas/diseno-funcional.md) | Probar tuerca y tornillo reales antes de imprimir la pieza completa |
| STL aparece 25,4 veces mayor o menor | [PER-022: unidades y escala](temas/perfiles-archivos.md#intercambio) | Confirmar una medida conocida; el factor no demuestra la causa |
| Tramos cortos no alcanzan velocidad solicitada | [VEL-011: aceleración y esquinas](temas/velocidad.md) | Preview no mide la velocidad física; mantener límites seguros |
| Flujo calculado con dos paredes resulta dudoso | [CAL-038: ancho y separación](temas/calibracion.md#leer-pruebas-sin-falsearlas) | Comparar con [CAL-016: superficie](temas/calibracion.md#pressure-advance-y-cantidad-extruida) |
| ASA se deforma aunque temperaturas caben en KE | [FIL-023/025: entorno y límites](temas/variantes-filamento.md#asa-y-abs-compatibilidad-condicionada) | [MAT-015: corrientes/emisiones](temas/materiales.md#elegir-material); no exceder cama ni improvisar calefacción |
| Bobina sigue mal tras guardar en caja seca | [MAT-002: revisar secado necesario](temas/materiales.md#humedad-y-almacenamiento) | [ACC-013: higrómetro mide aire](temas/accesorios.md#alimentación-vigilancia-y-aire); revisar receta específica, no secar más por defecto |
| PA Line avisa de trayectoria fuera de placa | [CAL-036: perfil, límites y versión](temas/calibracion.md#leer-pruebas-sin-falsearlas) | Hay un caso KE reportado, pero otros archivos abortaron: no ignorar el aviso |
| PA Line parece usar otra aceleración | [CAL-037: aceleración heredada en caso 2.3.2](temas/calibracion.md#leer-pruebas-sin-falsearlas) | Comparar ajuste y G-code; el informe fue en otra máquina, no confirma un fallo KE |
| Hueco en pared interior con scarf parcial | [QUA-047: interacción con Seam gap](temas/calidad.md#costura) | Comparar versión y prueba; caso en K1, no diagnóstico automático para KE |
