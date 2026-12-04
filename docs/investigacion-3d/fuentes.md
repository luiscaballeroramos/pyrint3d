# Fuentes

[Índice](README.md)

Base O01-O19, C01-C07 y M01-M10 consultada el **2026-12-01**. Son páginas oficiales, no ensayos propios.
Se leyó el contenido relevante de cada referencia; no se atribuyen conclusiones a vídeos enlazados que no se hayan revisado.
Las páginas pueden cambiar: la fecha indica consulta, no publicación ni versión instalada.
Ampliación: las nuevas fuentes indican fecha, formato, localizador y ámbito. Distinguir documentación, afirmación de fabricante y ensayo comunitario.
Auditoría del 2026-12-02: releídas O01/O07 (orden y versiones), C01 (límites KE) y tabla de secado M01; sin cambios de esos valores. Eliminada repetición de firmware en KE-020.

Formato principal: texto HTML, salvo indicación distinta. Si no consta fecha de publicación, no se identificó con certeza; no se sustituye por fecha de consulta.
El resumen de cada entrada localiza el tema/sección utilizado. Las fuentes base heredan la fecha de consulta indicada arriba.
Orca enlaza su wiki desde el [repositorio oficial](https://github.com/OrcaSlicer/OrcaSlicer); una función allí documentada no demuestra su disponibilidad en la versión instalada.
Los perfiles, procedimientos y resultados de Prusa/Bambu/Klipper no se trasladan automáticamente a KE. Los valores térmicos se limitan al producto citado.

Acceso: [Orca](#orcaslicer) · [Creality](#creality) · [Materiales](#materiales-y-principios-fdm) · [Ensayos](#ensayos-y-comunidad) · [Klipper](#klipper) · [Aire](#seguridad-ambiental).

## OrcaSlicer

### O01
[OrcaSlicer: Calibration Guide](https://www.orcaslicer.com/wiki/guides/calibration_guide) — orden, dependencias, salir del modo de prueba.

### O02
[OrcaSlicer: Temp Calibration](https://www.orcaslicer.com/wiki/calibration/temp_calib) — torre e interpretación según acabado y resistencia.

### O03
[OrcaSlicer: Max Volumetric Speed Calibration](https://www.orcaslicer.com/wiki/calibration/volumetric_speed_calib) — pérdida de calidad, lectura en Preview y margen.

### O04
[OrcaSlicer: Pressure Advance](https://www.orcaslicer.com/wiki/calibration/pressure_advance_calib) — métodos, extrusor directo/Bowden y cálculo.

### O05
[OrcaSlicer: Flow Ratio Calibration](https://www.orcaslicer.com/wiki/calibration/flow_ratio_calib) — fórmulas distintas de YOLO y Pass 1/2.

### O06
[OrcaSlicer: Retraction test](https://www.orcaslicer.com/wiki/calibration/retraction_calib) — mínima retracción limpia y lectura de la torre.

### O07
[OrcaSlicer: Material Volumetric Speed Limitation](https://www.orcaslicer.com/wiki/material_settings/filament/material_volumetric_speed_limitation) — límites de caudal; límite externo documentado para nightly o versiones posteriores a 2.5.1.

### O08
[OrcaSlicer: Precision](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_precision) — compensaciones XY, pie de elefante y compatibilidad de arcos.

### O09
[OrcaSlicer: Layer Height](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_layer_height) — relación boquilla/capa y voladizos.

### O10
[OrcaSlicer: Variable Layer Height](https://www.orcaslicer.com/wiki/print_prepare/prepare_variable_layer_height) — Adaptive, Smooth y límites del extrusor.

### O11
[OrcaSlicer: Seam](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_seam) — posición, seam gap y scarf.

### O12
[OrcaSlicer: Ironing](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_ironing) — ámbito, flujo, tiempo y heat creep.

### O13
[OrcaSlicer: Wall Generator](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_wall_generator) — Classic y Arachne.

### O14
[OrcaSlicer: Walls](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_walls) — paredes, resistencia y detalles finos.

### O15
[OrcaSlicer: Top and Bottom Shells](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_top_bottom_shells) — número de capas y espesor mínimo.

### O16
[OrcaSlicer: Support](https://www.orcaslicer.com/wiki/print_settings/support/support_settings_support) — tipos, colocación y sentido del umbral angular.

### O17
[OrcaSlicer: Support Advanced](https://www.orcaslicer.com/wiki/print_settings/support/support_settings_advanced) — distancias Z/XY e interfaz.

### O18
[OrcaSlicer: Brim](https://www.orcaslicer.com/wiki/print_settings/others/others_settings_brim) — exterior/interior, orejas y Brim-Object Gap; wiki releída el 2026-12-02.

### O19
[OrcaSlicer: Material Cooling](https://www.orcaslicer.com/wiki/material_settings/cooling/material_cooling) — ventilación de pieza y ralentización por tiempo de capa.

### O20
[OrcaSlicer: Import and Export](https://www.orcaslicer.com/wiki/general_settings/import_export) — consultado 2026-12-02 y 2026-12-04; documentación HTML, Project, Gcode.3MF y Export Statistics. El proyecto conserva objetos/ajustes; Gcode.3MF incluye G-code e información de impresora/material/proceso; las estadísticas JSON son estimaciones con unidades y versión. G-code plano no lleva esos datos. No prueba qué contiene un archivo concreto ni mediciones reales.

### O21
[OrcaSlicer: User Profiles](https://www.orcaslicer.com/wiki/user_profiles/user_profiles) — 2026-12-02; documentación HTML; Storage Location, User Profile Folders y migración. Cambios de nube descritos desde 2.4.

### O22
[OrcaSlicer: Transfer or Discard Changes](https://www.orcaslicer.com/wiki/general_settings/transfer_discard_changes) — 2026-12-02; documentación HTML completa; diferencias Save/Transfer/Discard y guardado separado de proyecto.

### O23
[OrcaSlicer: Material Setting Overrides](https://www.orcaslicer.com/wiki/material_settings/setting%20overrides/material_setting_overrides) — 2026-12-02; documentación HTML completa; sobrescritura de retracción e ironing por material.

### O24
[OrcaSlicer: Develop Profiles](https://www.orcaslicer.com/wiki/developer_reference/how_to_create_profiles) — 2026-12-02; documentación HTML; High-level Overview, herencia y compatibilidad. Solo conceptos de perfiles; no edición manual de JSON.

### O25
[OrcaSlicer: Acceleration](https://www.orcaslicer.com/wiki/print_settings/speed/speed_settings_acceleration) — 2026-12-02; HTML oficial; introducción, Normal printing, Outer wall, Bridge, Sparse infill. Unidades, cero y referencias porcentuales.

### O26
[OrcaSlicer: Other layers speed](https://www.orcaslicer.com/wiki/print_settings/speed/speed_settings_other_layers_speed) — 2026-12-02; HTML oficial; Speed limitations y Volumetric speeds. Función reciente: nightly o posterior a 2.5.1 según página.

### O27
[OrcaSlicer: Bridging](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_bridging) — 2026-12-02; HTML oficial; Flow ratio, Bridge density, Thick bridges. Distingue flujo, separación y altura de los hilos.

### O28
[OrcaSlicer: Fuzzy Skin](https://www.orcaslicer.com/wiki/print_settings/others/others_settings_fuzzy_skin) — 2026-12-02; HTML oficial; introducción y Fuzzy Skin Mode. Contorno, agujeros, pintura y efecto dimensional; funciones dependen de versión.

### O29
[OrcaSlicer: Tree Support](https://www.orcaslicer.com/wiki/print_settings/support/support_settings_tree) — 2026-12-02; HTML oficial; introducción, diámetro, densidad y ángulos. Distingue Organic de Slim/Strong/Hybrid.

### O30
[OrcaSlicer: Patterns](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_patterns) — 2026-12-02; HTML oficial; Analysis parameters, material/tiempo, Monotonic y Monotonic line. Comparativa de laminado Qidi Q2/PLA Rapido, no resistencia medida en KE.

### O31
[OrcaSlicer: Infill](https://www.orcaslicer.com/wiki/print_settings/strength/strength_settings_infill) — 2026-12-02; HTML oficial; Sparse infill density, Fill Multiline y Strategy. No convertir ejemplos de certificación ignífuga en certificación de piezas propias.

### O32
[OrcaSlicer: Filament Tolerance Calibration](https://www.orcaslicer.com/wiki/calibration/tolerance_calib) — 2026-12-02; HTML oficial completo; Handy Models, hexágonos y medición de hueco/macho. No establece una holgura universal.

### O33
[OrcaSlicer: Material Basic Information](https://www.orcaslicer.com/wiki/material_settings/filament/material_basic_information) — 2026-12-02; HTML oficial; Diameter, Density, Shrinkage XY/Z, Price. Porcentaje dimensional conservado, escalado y estadísticas.

### O34
[OrcaSlicer: Special Mode](https://www.orcaslicer.com/wiki/print_settings/others/others_settings_special_mode) — 2026-12-02; HTML oficial; modos de laminado, secuencia, orden, Spiral vase y Timelapse. No confirma capacidades de cámara/firmware KE.

### O35
[OrcaSlicer: Object Set](https://www.orcaslicer.com/wiki/print_prepare/prepare_object_set) — 2026-12-02; HTML oficial completo; Part, Instance y Splitting.

### O36
[OrcaSlicer: Extruder Clearance](https://www.orcaslicer.com/wiki/printer_settings/basic%20information/printer_basic_information_extruder_clearance) — 2026-12-02; HTML oficial completo; radios, alturas y propósito anticolisión. Ningún valor físico de KE inferido.

### O37
[OrcaSlicer: Modifiers, parts and per-object settings](https://raw.githubusercontent.com/OrcaSlicer/orcaslicer-mcp-skills/main/skills/orcaslicer-mcp-skills/references/modifiers.md) — 2026-12-02; referencia Markdown del proyecto, Recipes/Traps/Not possible. Solo conceptos de objetos/regiones; no se instaló, activó ni ejecutó integración MCP.

### O38
[OrcaSlicer: Machine G-code](https://www.orcaslicer.com/wiki/printer_settings/machine%20gcode/printer_machine_gcode) — 2026-12-02; HTML oficial; advertencias, inicio/fin, cambio de capa/filamento y Pause G-code. Ejemplos no ejecutados ni trasladados a KE.

### O39
[OrcaSlicer: versión 2.5.0](https://github.com/OrcaSlicer/OrcaSlicer/wiki/release_2_5_0) — 2026-12-02; notas oficiales HTML; introducción, permisos de plugins y correcciones de puentes y scarf. Alcance: versión 2.5.0; no verifica la versión instalada.

### O40
[OrcaSlicer: versión 2.4.0](https://github.com/OrcaSlicer/OrcaSlicer/wiki/release_2_4_0) — 2026-12-02; notas oficiales HTML; introducción, exportación 3MF y sesión offline. No demuestra compatibilidad de archivo con KE.

### O41
[OrcaSlicer: corrección de velocidad de puentes](https://github.com/OrcaSlicer/OrcaSlicer/pull/17144) — 2026-12-02; cambio de código, descripción y revisión. Relacionado con el caso O43; no es un ensayo físico independiente.

### O42
[OrcaSlicer: corrección de rampa scarf](https://github.com/OrcaSlicer/OrcaSlicer/pull/17030) — 2026-12-02; descripción y pruebas de laminado. Relacionado con el caso O44; el proyecto probado no es KE.

### O43
[OrcaSlicer: caso de regresión de puentes](https://github.com/OrcaSlicer/OrcaSlicer/issues/17123) — 2026-12-02; informe de usuario, pasos y comparación de G-code 2.4.2 frente a 2.5.0-rc, CoreXY Klipper. No es prueba en KE.

### O44
[OrcaSlicer: caso de scarf y Arachne](https://github.com/OrcaSlicer/OrcaSlicer/issues/16969) — 2026-12-02; informe de usuario, comparación de versiones y ajustes; A1 y Windows 11, no KE.

### O45
[OrcaSlicer: aviso de modelo de Pressure Advance adaptativo](https://github.com/OrcaSlicer/OrcaSlicer/issues/17031) — 2026-12-02; informe de usuario y explicación del desarrollador, caso de separador incorrecto en una línea. 2.5.0-alpha/beta, Voron Trident; no probado en KE.

### O46
[OrcaSlicer: calibración de Pressure Advance adaptativo](https://www.orcaslicer.com/wiki/calibration/adaptive_pressure_advance_calib) — 2026-12-02; documentación HTML, ajustes, requisitos, límites y métodos por versión. No verifica firmware ni perfiles instalados.

### O47
[OrcaSlicer: aviso de límites en calibración PA Line](https://github.com/OrcaSlicer/OrcaSlicer/issues/11965) — 2026-12-02; informe de versiones, comentario KE del 2026-03-07 y comentarios de prueba de corrección. Distintos equipos y resultados.

### O48
[OrcaSlicer: corrección de validación de límites por movimiento](https://github.com/OrcaSlicer/OrcaSlicer/pull/13179) — 2026-12-02; cambio fusionado en main el 2026-04-20 y prueba de un usuario; no identifica por sí mismo la primera versión estable que lo incorpora.

### O49
[OrcaSlicer: aceleración no establecida en PA Line](https://github.com/OrcaSlicer/OrcaSlicer/issues/13170) — 2026-12-02; informe reproducible en 2.3.2, MK4S; descripción corregida y reconocimiento de colaborador; cerrado por inactividad, no por corrección demostrada.

### O50
[OrcaSlicer: discusión sobre G-code de inicio de KE](https://github.com/OrcaSlicer/OrcaSlicer/pull/4675) — 2026-12-02; discusión de usuario y colaboradores, 2024-03-27 a 2024-03-29; propuesta Marlin cuestionada y cambios del perfil fusionados.

### O51
[OrcaSlicer: interacción entre Scarf y Seam gap en pared interior](https://github.com/OrcaSlicer/OrcaSlicer/issues/11198) — 2026-12-02; informe 2.3.1, K1 y respuestas de septiembre de 2026. Alternativa aceptada por autor; incidencia abierta en consulta.

### O52
[OrcaSlicer: separación de perímetros finos en 2.3.1](https://github.com/OrcaSlicer/OrcaSlicer/issues/11394) — 2026-12-02; informe de bbbenji y comentario del 3 de noviembre de 2026; PETG en Bambu X1 Carbon. Incidencia abierta; causa no confirmada.

### O53
[OrcaSlicer: huecos y fan speedup con extrusión absoluta](https://github.com/OrcaSlicer/OrcaSlicer/issues/8221) — 2026-12-02; informe inicial y comentarios de colaboradores del 28 de enero y 9 de febrero de 2025; caso en impresora DIY con Marlin.

### O54
[OrcaSlicer: corrección de fan mover con extrusión absoluta](https://github.com/OrcaSlicer/OrcaSlicer/pull/8359) — 2026-12-02; cambio integrado en main el 15 de febrero de 2025 para la incidencia O53; primera versión estable que lo contiene no identificada.

### O55
[OrcaSlicer: pared sin apoyo sobre agujero ciego](https://github.com/OrcaSlicer/OrcaSlicer/issues/11075) — 2026-12-02; informe de adiekwisch y comentario de liftbag del 18 de octubre de 2025; proyecto de ejemplo y vista previa en 2.3.1. Incidencia abierta.

### O56
[OrcaSlicer: wiki de voladizos y Unsupported wall last](https://github.com/OrcaSlicer/OrcaSlicer/wiki/quality_settings_overhangs) — 2026-12-02; secciones Detect overhang wall y Unsupported wall last; la opción retrasa bucles completamente sin apoyo y depende de la detección de voladizos.

### O57
[OrcaSlicer: bloqueo de soporte en canal interior](https://github.com/OrcaSlicer/OrcaSlicer/issues/15330) — 2026-12-02; informe de iz2rpn y respuestas del 22 de agosto al 6 de septiembre de 2026. El autor declaró resolverlo sin detallar el cambio; no se atribuye a una corrección del programa.

## Creality

### C01
[Creality: especificaciones Ender-3 V3 KE, ficha FR](https://www.creality.com/fr/support/creality-ender-3-v3-ke) — volumen, consumibles, extrusión directa, máximos térmicos y materiales enumerados. No se usa su descripción del sistema de motores para deducir hardware.

### C02
[Creality: manual Ender-3 V3 KE](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/quick-start-guide/user-manual) — entorno, limpieza y seguridad. Algunas instrucciones están en imágenes; no se han inferido detalles no legibles.

### C03
[Creality: mantenimiento KE](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/maintenance) — limpieza, horas de mantenimiento, cambios de material y recalibración. Los procedimientos de desmontaje remiten al original.

### C04
[Creality: el modelo no se pega a la plataforma](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/model-does-not-stick-to-the-platform) — residuos, Z y eje X inclinado.

### C05
[Creality: Layer Misalignment](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/layer-misalignment) — correas, fijación, relleno y soportes.

### C06
[Creality: plataforma dañada o rayada por boquilla](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/the-platform-is-damaged-or-scratched-by-the-nozzle) — anomalía del módulo de altura y derivación a soporte.

### C07
[Creality: instalación y uso del G-Sensor KE](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/quick-start-guide/g-sensor%EF%BC%88vibration-compensation-sensor%EF%BC%89installation-and-operate-guide) — pruebas X/Y y retirada del accesorio.

### C08
[Creality KE: Heated Bed / Slider Plate Shaking](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/heated-bed-slider-plate-shaking) — 2026-12-02; HTML público extraído sin scripts; texto completo, Cause analysis/Solution. Unión de carro y bloques de rodamientos; no establece par de apriete.

### C09
[Creality KE: Non-verticality between Gantry and Base](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/solution-for-the-non-verticality-between-gantry-and-base) — 2026-12-02; texto HTML completo; referencia de medición respecto a plataforma. No se recomienda desmontar basándose solo en este resumen.

### C10
[Creality KE: Y-Axis Motion Anomaly Sound](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/y-axis-motion-anomaly-sound) — 2026-12-02; texto HTML completo; causas y soluciones. No prescribe frecuencia de tensión ni par; intervención en cableado solo apagada.

### C11
[Creality KE: Print Layer Lines](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/print-layer-lines) — 2026-12-02; texto HTML completo; pórtico, ruedas Z, fijaciones, correas y cama. No se vio vídeo de montaje enlazado.

### C12
[Creality KE: Clogged Nozzle](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/nozzle-clog-or-no-extrusion) — consultado 2026-12-02 y 2026-12-04; texto de diagnóstico releído. La guía de mantenimiento C28 enlaza un tutorial de limpieza específico KE; el vídeo no se reprodujo ni se atribuyen sus pasos aquí.

### C13
[Creality KE: Extruder motor/gear not turning](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/extruder-motor-not-turning%E3%80%81extruder-gear-not-turning) — 2026-12-02; texto HTML completo; cable plano/placa. Vídeo no visto; no se dan instrucciones de medida con alimentación.

### C14
[Creality KE: Fan does not work / abnormal noise](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/fan-does-not-work-fan-abnormal-noise) — 2026-12-02; texto HTML completo. Se aceptan causas mecánicas; tensión y permuta de conectores requieren verificar hardware exacto, separadas en pendientes.

### C15
[Creality KE: 2022 Error](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/2022-error-trouble-shooting) — 2026-12-02; HTML completo; homing, conexiones, finales de carrera y obstáculos.

### C16
[Creality KE: 2509 Error](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/2509-error-trouble-shooting) — 2026-12-02; HTML completo; precalentamiento, boquilla/cable plano/termistor.

### C17
[Creality KE: 2510 Error](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/2510-error-trouble-shooting) — 2026-12-02; HTML completo; calentamiento y conexiones de cama.

### C18
[Creality KE: 2564 Error](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/2564-error-trouble-shooting) — 2026-12-02; HTML completo; boquilla no alcanza objetivo. Se omiten mediciones con tensión.

### C19
[Creality KE: 2565 Error](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/2565-error-trouble-shooting) — 2026-12-02; HTML completo; cama no alcanza objetivo. Se omiten mediciones con tensión.

### C20
[Creality KE: 2194 Error](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/2194-error-trouble-shooting) — 2026-12-02; HTML completo; homing Z, cable plano y CR-Touch.

### C21
[Creality KE: 2171 Error](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/2171-error-trouble-shooting) — 2026-12-02; HTML completo; laminado de referencia y selección de modelo KE.

### C22
[Creality KE: 2092 Error](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/troubleshooting/2092-error-trouble-shooting) — 2026-12-02; HTML completo; lectura fuera de límites y desconexión de termistor. No se adopta calentamiento de diagnóstico con sensor sospechoso.

### C23
[Creality: K1 Max High Flow Nozzle Kit](https://store.creality.com/ca/products/k1-max-high-flow-nozzle-kit) — 2026-12-02; HTML y descripción de producto: K1 Max 2023 / Ender-3 V3 KE. Advierte distinguir boquilla integrada. Compatibilidad comercial, no prueba de caudal.

### C24
[Creality: Unicorn Quick-Swap, K1/V3/V3 Plus](https://store.creality.com/au/products/unicorn-quick-swap-nozzle-kit-for-k1c-ender-3-v3-ender-3-v3-plus) — 2026-12-02; título y aviso de versiones K1 con boquilla integrada. La mención V3 no permite inferir KE; confirmar referencia exacta.

### C25
[Creality: Nebula Camera](https://store.creality.com/eu/products/nebula-camera) — 2026-12-02; HTML de producto, prestaciones y lista Work with, que incluye KE. Lente ajustable/detección anunciadas; no se verificó eficacia ni firmware instalado.

### C26
[Creality: lista de recambios Ender-3 V3 KE](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/parts-list) — consultado 2026-12-02 y 2026-12-04; confirma SKUs 3205010374/0403 para ventiladores axiales 2510 de 24 V y SKU 3205010377 para ventilador de pieza 4010, cuyo texto literal es 24VV. No determina el repuesto instalado, conector ni polaridad.

### C27
[Creality: macros F005 del código abierto KE](https://github.com/CrealityOfficial/Ender-3_V3_KE_Klipper/blob/a63fb1a71672b91b505e0bda68fae2ede49f1168/config/F005/gcode_macro.cfg) — consultado 2026-12-02 y 2026-12-04; configuración histórica KE con PAUSE, RESUME y M600. El repositorio también publica la macro en un archivo de ejemplo K06; ninguno demuestra que esté cargada en una unidad concreta.

### C28
[Creality: guía de mantenimiento diario Ender-3 V3 KE](https://wiki.creality.com/en/ender-series/ender-3-v3-ke/maintenance) — 2026-12-04; guía oficial enlazada como tutorial de limpieza de boquilla y heatbreak y como vídeo posventa de reemplazo de boquilla. Se verificó el título/referencia desde el índice de la página, no se reprodujo el vídeo ni se incorporan sus pasos.

### C29
[Creality: descargas y firmware Ender-3 V3 KE](https://www.creality.com/download/creality-ender-3-v3-ke) — 2026-12-04; página oficial de descargas consultada: enumera firmware V1.1.0.15 con fecha 2025-09-28. Es una versión ofrecida en la web, no identificación de lo instalado ni documento de macros activos.

## Materiales y principios FDM

### M01
[Prusa: Drying filament](https://help.prusa3d.com/article/drying-filament_332086) — humedad, almacenamiento, secado y límites de bobinas.

### M02
[Prusa: PLA](https://help.prusa3d.com/article/pla_2062) — uso, calor y limitaciones.

### M03
[Prusa: PETG](https://help.prusa3d.com/article/petg_2059) — tenacidad, ventilación, paredes y adhesión fuerte al PEI.

### M04
[Prusa: Flexible materials](https://help.prusa3d.com/article/flexible-materials_2057) — flexibles, lentitud, retracción, geometría y superficie.

### M05
[Prusa: ASA](https://help.prusa3d.com/article/asa_1809) — UV, contracción, entorno y emisiones; sus temperaturas de cama recomendadas superan el máximo de la KE.

### M06
[Prusa: composites con carbono, kevlar o vidrio](https://help.prusa3d.com/article/composite-materials-filled-with-carbon-kevlar-or-glass_167387) — abrasión y compromisos mecánicos.

### M07
[Prusa: Warping](https://help.prusa3d.com/article/warping_2011) — adhesión, ventilación y entorno según material.

### M08
[Prusa: Stringing and oozing](https://help.prusa3d.com/article/stringing-and-oozing_1805) — residuos, temperatura, humedad y Lift z; releída el 2026-12-02. No se trasladan longitudes de retracción específicas de máquinas Prusa.

### M09
[Prusa: First layer issues](https://help.prusa3d.com/article/first-layer-issues_1804) — cuidado de PEI y separadores; comprobar siempre la compatibilidad de la placa real.

### M10
[Prusa: Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) — orientación, chaflanes, holguras y geometría imprimible; tabla de paredes aproximada y dependiente de ajustes, releída el 2026-12-02.

### M11
[Prusa: Poor bridging](https://help.prusa3d.com/article/poor-bridging_1802) — 2026-12-02; soporte HTML; Bridging flow, velocidades, apoyo intermedio y orientación. Principios transferibles; menús PrusaSlicer no copiados como menús Orca.

### M12
[Prusa: Ironing](https://help.prusa3d.com/article/ironing_177488) — 2026-12-02; HTML de soporte; Downsides, When to use/not use. Solo principios, no rutas de menú ni versión PrusaSlicer como si fueran Orca.

### M13
[Prusa: Organic supports](https://help.prusa3d.com/article/organic-supports_480131) — 2026-12-02; HTML; Organic supports settings. Contraste de comportamiento de ramas; ambos programas comparten antecedentes algorítmicos, no se presenta como ensayo independiente.

### M14
[Prusa: Extrusion stopped mid-print / heat creep](https://help.prusa3d.com/article/extrusion-stopped-mid-print-heat-creep_1948) — 2026-12-02; HTML, What does it look like, causas y refrigeración. Solo mecanismo térmico transferible; holguras V6, RPM y tornillos Prusa no son ajustes KE.

### M15
[Polymaker: Panchroma Silk PLA](https://wiki.polymaker.com/polymaker-products/polymaker-filaments/panchroma-tm/panchroma-tm-silk-pla) — 2026-12-02; HTML/Markdown fabricante; Print Settings y FAQ. Nueva formulación, boquilla de referencia 0.4 mm; velocidades comerciales no verificadas en KE.

### M16
[Bambu Lab: PLA Silk / Silk+ Printing Guide](https://wiki.bambulab.com/en/x1/manual/printing-with-silk-filaments) — 2026-12-02; texto HTML completo extraído; preparación, compatibilidad y seis ajustes. Principios ópticos aplicables; límites de accesorios/AMS específicos de Bambu, no KE.

### M17
[Polymaker: Panchroma Matte PLA](https://wiki.polymaker.com/polymaker-products/polymaker-filaments/panchroma-tm/panchroma-tm-matte-pla) — 2026-12-02; HTML; Print Settings, Printing Tips y FAQ. Abrasión ligera, mismo material antes denominado PolyTerra; no generalizar a todos los mates.

### M18
[Protopasta: Iridescent Ice HTPLA v2.0](https://proto-pasta.com/products/high-temp-pla-v2-0) — 2026-12-02; página de producto, descripción y Heat Treat. Recocido/contracción declarados por fabricante; cifras térmicas promocionales no adoptadas como temperatura segura de servicio.

### M19
[Polymaker: PETG, nueva formulación](https://wiki.polymaker.com/polymaker-products/polymaker-filaments/prime-materials/petg/polymaker-tm-petg-new) — 2026-12-02; HTML/Markdown, tabla, Print Tips y FAQ. Caudales comerciales asociados a Bambu/E3D, no KE; secado y refrigeración específicos del producto.

### M20
[Fiberlogy: PCTG](https://fiberlogy.com/en/filaments/pctg-en/pctg-pctg-en/) — 2026-12-02; HTML, Description y Technical Data. Boquilla/cama, HDT con carga indicada y excepción Pure TR; no se consultó su PDF.

### M21
[Fiberlogy: rPETG](https://fiberlogy.com/en/filaments/petg-en/rpetg-en/) — 2026-12-02; HTML, descripción, Printing Parameters y Notes. Variación de material reciclado y adhesión; ficha técnica no equivale a garantía de cada pieza.

### M22
[Polymaker: PolyFlex TPU95-HF](https://wiki.polymaker.com/polymaker-products/polymaker-filaments/prime-materials/flexible-tpu/polyflex-tm-tpu95-hf) — 2026-12-02; HTML/Markdown, tabla, Print Tips y FAQ. Dureza declarada cercana a 98A; no convertir su retracción genérica en perfil KE.

### M23
[Polymaker: PolyFlex TPU95](https://wiki.polymaker.com/polymaker-products/polymaker-filaments/prime-materials/flexible-tpu/polyflex-tm-tpu95) — consultado 2026-12-02 y 2026-12-04; página actual HTML/Markdown, tabla y FAQ: TPU95 convencional 70 C/8 h. La página de mayorista M34 mantiene 65 C/8 h si absorbió humedad; sin aclaración que concilie ambas instrucciones.

### M24
[Fiberlogy: FiberFlex 40D](https://fiberlogy.com/en/filaments/flex-en/fiberflex-40d-en/) — consultado 2026-12-02 y 2026-12-04; página general inglesa consultada de nuevo, que llama Humidity al 50–75%. Las fichas de producto S1/S2 M51/M52 llaman Airflow al mismo intervalo; TDS M45 no contiene ese campo.

### M25
[Polymaker: PolyLite ABS](https://wiki.polymaker.com/polymaker-products/polymaker-filaments/prime-materials/abs-and-asa/polylite-tm-abs) — 2026-12-02; HTML/Markdown, tabla, Print Tips y FAQ. Dependencia de tamaño/entorno; no se adoptan recetas de cámara caliente ni alisado químico.

### M26
[Polymaker: ASA, documentación española](https://wiki.polymaker.com/polymaker-wiki/polymaker-wiki-es/productos-polymaker/filamentos-de-polymaker/materiales-prime/abs-y-asa/polymaker-tm-asa) — 2026-12-02; tabla, consejos y FAQ UV. Tabla de cama 75-95 C; consejo de precalentamiento 90-100 C tiene otro propósito. No promediar ni extrapolar a otras marcas.

### M27
[Prusa: Polyamide / Nylon](https://help.prusa3d.com/article/polyamide-nylon_167188) — 2026-12-02; HTML completo; Basic info y Tips. Cama recomendada 110 C incompatible con KE; diferencias entre PA puro y PA11-CF.

### M28
[Prusa: Polycarbonate](https://help.prusa3d.com/article/polycarbonate-pc_165812) — 2026-12-02; HTML, Basic info/Description/Tips. PC frente a mezclas, humedad y cama 110-115 C; no adoptado como perfil KE.

### M29
[Fiberlogy: PP](https://fiberlogy.com/en/filaments/pp-en/pp-pp-en/) — 2026-12-02; HTML, Printing Parameters y Technical Specifications. Cinta/superficie PP; diferenciar Vicat de HDT y carga de ensayo.

### M30
[Prusa: Water soluble BVOH/PVA](https://help.prusa3d.com/article/water-soluble-bvoh-pva_167012) — 2026-12-02; HTML completo; equipo multimaterial, humedad y Material solubility. No asumir que todas las combinaciones polímero/soluble funcionan.

### M31
[Polymaker: Panchroma Luminous PLA](https://wiki.polymaker.com/polymaker-products/polymaker-filaments/panchroma-tm/panchroma-tm-luminous-pla) — 2026-12-02; tabla, Printing Tips y FAQ abrasión. Exige boquilla endurecida; apariencia no certifica uso en señalización de seguridad.

### M32
[colorFabb: woodFill](https://colorfabb.com/woodfill) — 2026-12-02; HTML, Specification/Printing Advice/descripción. PLA/PHA + fibras, Tg y variación por lote. Su blog de consejos no fue accesible; no adoptadas recetas de blogs secundarios.

### M33
[Polymaker: Introducing PolyDryer](https://polymaker.com/introducing-polydryer) — 2026-12-02; HTML, FAQ niveles, capacidad y modo continuo. Temperaturas en salida de aire; pruebas de sellado internas a 20 C/60% HR, no independientes.

### M34
[Polymaker EU Wholesale: PolyFlex TPU95](https://eu-wholesale.polymaker.com/products/polyflex-tpu95) — consultado 2026-12-02 y 2026-12-04; página actual HTML, Printing and Drying Settings. Indica 65 C/8 h solo si el material ha absorbido humedad; M23/M41 indican 70 C/8 h sin esa condición. Mismo fabricante, sin resolver qué instrucción aplica al lote; no adoptar retracciones genéricas.

### M35
[Prusa: E3D V6 Nozzles](https://help.prusa3d.com/article/e3d-v6-nozzles_920168) — 2026-12-02; HTML, materiales/recubrimientos y Other nozzle diameters. Principios térmicos y geométricos; ni V6 ni sus procedimientos de montaje se recomiendan como recambio KE.

### M36
[Prusa / Ondřej Stříteský: dryboxes y portabobinas alternativos](https://blog.prusa3d.com/dryboxes-and-alternative-spool-holders-not-only-for-multimaterial-upgrade_30525/) — publicado 2019-07-26; consultado 2026-12-02; HTML, What is a drybox y Community solutions. Pruebas de humedad del aire; diseños Prusa/MMU no transferidos mecánicamente a KE.

### M37
[Formlabs: Designing 3D Printed Snap-Fit Enclosures](https://formlabs.com/global/blog/designing-3d-printed-snap-fit-enclosures/) — 2026-12-02; HTML, comparación FDM y Best Practices. Solo principios de diseño; no transferidos porcentajes, holguras ni resultados SLA/SLS a KE.

### M38
[Protolabs: 3D Printing Design Optimisation, Strength vs. Aesthetics](https://www.protolabs.com/en-gb/resources/blog/3d-printing-design-optimisation-strength-vs-aesthetics/) — consulta 2026-12-02; fecha mostrada «03/04/2026», conservada sin interpretar formato; HTML, Mechanical Performance. Nervios/radios y dirección de carga, no parámetros de fabricación KE ni cifras de moldeo por inyección.

### M39
[Prusa: 3D Printing Price Calculator](https://blog.prusa3d.com/3d-printing-price-calculator_38905/) — 2026-12-02; formulario público leído, sin cargar archivos ni introducir datos; campos de material/fallos, energía, trabajo y mantenimiento. Valores iniciales son ejemplos; potencia indicada corresponde a MK3S, no KE.

### M40
[Fiberlogy: FiberFlex 40D, página polaca](https://fiberlogy.com/filamenty/flex/fiberflex-40d/) — consultado 2026-12-02 y 2026-12-04; la ficha polaca de producto S2 M52 llama Nawiew (ventilación) al 50–75%, igual que la ficha inglesa S1/S2; la página general inglesa M24 difiere con Humidity. TDS M45 no incluye el campo.

### M41
[Polymaker: datos técnicos de PolyFlex TPU95](https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/tpu/polyflex-tm-tpu95) — consultado 2026-12-02 y 2026-12-04; TDS HTML, Recommended Printing Conditions y How to Make Specimens: 70 C/8 h. El PDF enlazado V5.4 no se extrajo; un PDF oficial V5.5 hallado por índice también muestra 70 C/8 h, pero no se considera leído directamente.

### M42
[Micro Swiss: FlowTech M3103 para Ender-3 V3 KE](https://store.micro-swiss.com/products/micro-swiss-flowtech-hotend-for-creality-ender-3-v3-ke) — 2026-12-02; ficha comercial HTML, SKU M3103, Fits, contenido y boquillas. Compatibilidad y prestaciones declaradas por fabricante, no prueba independiente.

### M43
[Prusa: materiales compuestos con fibras](https://help.prusa3d.com/article/composite-materials-filled-with-carbon-kevlar-or-glass_167387) — 2026-12-02; guía de fabricante, Description y Tips; PETG Carbon Fiber black se describe como estético; no trasladar sus recetas de cama a KE.

### M44
[Fiberlab: ficha técnica FiberFlex 40D](https://cdn-reichelt.de/documents/datenblatt/EB00/FIBERLOGY_F40-XX-175-085_DB-EN.pdf) — 2026-12-02; PDF del fabricante alojado por distribuidor, página 1, Hardness; última actualización indicada 9 de enero de 2025.

### M45
[Fiberlogy: ficha técnica FiberFlex 40D (TDS actual)](https://fiberlogy.com/app/uploads/2026/05/FIBERLOGY_FIBERFLEX40D_TDS.pdf) — 2026-12-02; PDF oficial enlazado desde las páginas inglesa y polaca; tabla de propiedades informa Shore A 91 y Shore D 40 bajo ASTM D2240. No proporciona el campo 50–75% de las páginas web.

### M46
[Prusa: combinación de materiales en XL multiherramienta](https://help.prusa3d.com/article/combining-materials-xl_498103) — 2026-12-02; secciones PLA + PETG, Prime tower y Considerations on support styles. Opciones y equipos Prusa, no perfil KE.

### M47
[Polymaker: humedad y PETG moderno](https://polymaker.com/why-modern-petg-handles-drying-and-moisture-better-than-the-petg-you-remember/) — 2026-12-02; secciones de humedad de entrega y embalaje; el fabricante declara secar sus bobinas antes de envasarlas. Artículo comercial, no análisis del lote del usuario.

### M48
[Prusa: skirt y brim](https://help.prusa3d.com/article/skirt-and-brim_133969) — 2026-12-02; secciones Skirt y Brim: cebado, primera capa y superficie de adhesión. Menús y perfiles Prusa no son ajustes universales.

### M49
[Prusa: impresiones estancas](https://help.prusa3d.com/article/watertight-prints_112324) — 2026-12-02; introducción y secciones Geometry y Perimeters. Una pieza FDM puede perder líquido y la estanqueidad no implica seguridad alimentaria; no se adoptan sus cifras de temperatura o flujo como receta.

### M50
[3MF Consortium: especificación Core 1.4.0](https://raw.githubusercontent.com/3MFConsortium/spec_core/master/3MF%20Core%20Specification.md) — 2026-12-02; capítulo 3.4, atributo unit del elemento model: unidad declarada o milímetro predeterminado. No demuestra que una conversión desde STL haya interpretado correctamente su escala.

### M51
[Fiberlogy: FiberFlex 40D, ficha de producto S1 en inglés](https://fiberlogy.com/en/product/fiberflex-40d-filament-s1/) — 2026-12-04; tabla técnica vigente de SKU 1S-FF40D: el campo dice Airflow 50–75%; secado 60 C/4 h. La página no explica cómo medir el porcentaje ni el equipo de ventilación al que aplica.

### M52
[Fiberlogy: FiberFlex 40D, ficha de producto S2 y traducción polaca](https://fiberlogy.com/en/product/fiberflex-40d-filament-s2/) — 2026-12-04; tabla técnica vigente de SKU 2S-FF40D en inglés: Airflow 50–75%; página polaca S2 enlazada https://fiberlogy.com/product/filament-fiberflex-40d-s2/ lo llama Nawiew. Ambas declaran secado 60 C/4 h; no definen unidad de ventilación.

### M53
[Aktepe y Ergün: dataset experimental FDM multimaterial](https://data.mendeley.com/datasets/zd6td6svd6/2) — 2026-12-04; catálogo oficial v2, DOI 10.17632/zd6td6svd6.2: describe 10 polímeros, impresoras de cámara abierta/cerrada, parámetros de proceso y resultados de tracción, dureza y rugosidad. La página afirma 500 ejecuciones/muestras; no muestra archivos en la respuesta consultada ni valor de licencia. No se descargó contenido.

### M54
[ISO/IEC 25422:2025: especificación 3MF](https://www.iso.org/standard/90283.html) — 2026-12-04; ficha oficial de la norma, edición 1 publicada 2025-06-06. Define la suite de especificación del formato 3MF Core y sus extensiones; la norma no prueba qué extensiones o metadatos están presentes en un archivo exportado concreto.

## Ensayos y comunidad

### E01
[Andrew Ellis: Extrusion Multiplier](https://ellis3dp.com/Print-Tuning-Guide/articles/extrusion_multiplier.html) — 2026-12-02; guía técnica comunitaria HTML; Method, Examples, Further Tips, Rationale. Consultado texto, no ensayo físico propio; método visual de tapas. Coincide con O05 en huecos/exceso; no confundirlo con medición de pared única.

### E02
[Andrew Ellis: Determining Maximum Volumetric Flow Rate](https://ellis3dp.com/Print-Tuning-Guide/articles/determining_max_volumetric_flow_rate.html) — 2026-12-02; guía técnica HTML; fórmulas, condiciones, final de Method y Flow Dropoff. Extrusión libre no equivale a pieza; no se adoptan comandos de configuración ni máximos de su tabla. Su apartado Flow Dropoff deriva de E03: no es contraste independiente.

### E03
[Stefan Hermann / CNC Kitchen: Flow Rate benchmarking of a Hotend](https://www.cnckitchen.com/blog/flow-rate-benchmarking-of-a-hotend) — publicado 2020-03-07; consultado 2026-12-02; artículo HTML asociado a vídeo, leído el texto del experimento. Prusa MK3s/E3D V6, RedLine PLA morado, pesaje a distintos caudales/temperaturas; no KE. Evidencia de deslizamiento antes de saltos audibles y límites al extrapolar acero/latón.

### E04
[Stefan Hermann / CNC Kitchen: Gradient Infill for 3D Prints](https://www.cnckitchen.com/blog/gradient-infill-for-3d-prints) — publicado 2020-01-10; consultado 2026-12-02; texto HTML, secciones Testing stiffness, bending y hook results. Ensayo con posprocesado, Prusa i3, vigas/ganchos; distinto beneficio según geometría. No se descargó ni ejecutó su script.

### E05
[Stefan Hermann / CNC Kitchen: Essentium PCTG Review](https://www.cnckitchen.com/blog/essentium-pctg-review) — publicado 2021-05-29; consultado 2026-12-02; texto del ensayo: ajustes, tracción, rigidez, impacto y temperatura. Bobinas suministradas por Essentium; muestras naturales, distintas orientaciones/refrigeración, entorno abierto. No extrapolado a Fiberlogy ni a KE.

### E06
[CNC Kitchen / Stefan Hermann: Are Our Heat-Set Insert Datasheets Wrong?](https://www.cnckitchen.com/blog/are-our-heat-set-insert-datasheets-wrong) — publicado 2026-03-28; consultado 2026-12-02; artículo, muestras impresas/taladradas y extracción. CORE One L, PolySonic PLA, insertos M3 propios, tres muestras por diámetro. Autor vende insertos: interés comercial; no ensayo KE ni carga admisible.

### E07
[CNC Kitchen: Tips & Tricks for Heat-Set Inserts](https://www.cnckitchen.com/blog/tips-and-tricks-for-heat-set-inserts) — fecha mostrada 2021-10-01, contenido actualizado sin fecha única indicada; consulta 2026-12-02; How to design for inserts y probetas. Mismo autor/proveedor que E06: no contraste independiente.

### E08
[Islam y colaboradores: degradación de piezas PLA, PETG y PLA-madera](https://www.accscience.com/journal/MSAM/articles/online_first/8345) — 2026-12-02; artículo científico, resumen, financiación y conflicto de intereses; texto completo no accesible en la página consultada. Inmersión de piezas, no humedad de bobinas.

### E09
[CNC Kitchen: Brick Layers](https://www.cnckitchen.com/blog/brick-layers-make-3d-prints-stronger) — 2026-12-02; artículo de ensayo original HTML, Testing the layer adhesion y It needs tall layers; Simplify3D, no Orca ni KE.

### E10
[Noor: relleno localizado según tensiones en escuadras](https://pmc.ncbi.nlm.nih.gov/articles/PMC13666661/) — 2026-12-02; artículo original, secciones 2 y 3.1–3.4, tablas 4–5 y límites; PLA en K1, Cura; energía estimada, no medida.

### E11
[CNC Kitchen: ensayo de armario deshumidificador FilaDC i10](https://www.cnckitchen.com/blog/sunlu-filadc-i10-review) — 2026-12-02; ensayo con pesadas y comparación de impresión, secciones Drying ten spools, Print quality y Heat drying afterwards. Vídeo patrocinado por SUNLU, sin enlaces afiliados según autor.

### E12
[CNC Kitchen: boquillas grandes y resistencia](https://www.cnckitchen.com/blog/big-nozzles-how-do-they-make-your-3d-prints-stronger) — 2026-12-02; ensayo original, The test matrix, Grouped by wall thickness y Strength per gram; enlaces afiliados declarados por autor.

### E13
[GuppyScreen: atascos en carga y descarga con KE](https://github.com/ballaswag/guppyscreen/issues/90) — 2026-12-02; informe inicial y comentarios del autor del 6 y 21 de mayo de 2024; incidencia abierta en consulta. GuppyScreen es una modificación opcional, no equipo de serie.

### E14
[Foro Creality: primera capa, offset y roce con relleno en KE](https://forum.creality.com/t/first-layer-and-possible-overextrusion-with-ender-3-v3-ke/13289) — 2026-12-02; mensajes 1, 2 y 7 de ACLTearr, 21-24 de junio de 2024. Cambió más de una variable y también usó Mainsail; no asumirlo instalado.

### E15
[Foro Creality: primera capa irregular en una zona de la KE](https://forum.creality.com/t/v3-ke-1st-layer-issue-solved/5523) — 2026-12-02; mensajes de Lensman y LaserAwesome de enero y agosto de 2024. Se sustituyeron conjuntos y se cambiaron calibraciones; no se aisló la causa térmica.

### E16
[Foro Prusa: pruebas de geometría en agujeros horizontales](https://forum.prusa3d.com/forum/original-prusa-i3-mk3s-mk3-general-discussion-announcements-and-releases/horizontal-holes/) — 2026-12-02; mensajes de Lichtjaeger del 2 y 3 de abril de 2019; muestra con agujeros y distintas puntas, Slic3r y máquina Prusa.

### E17
[Foro Prusa: techo en punta para agujeros horizontales](https://forum.prusa3d.com/forum/prusaslicer/horizontal-holes-2/) — 2026-12-02; respuesta de FoxRun3D del 23 de agosto de 2021; alternativa a soporte o mecanizado del agujero.

### E18
[Foro Prusa: pieza grande y chapa magnética levantada](https://forum.prusa3d.com/forum/original-prusa-i3-mk3s-mk3-print-tips-archive/spring-steel-sheet-wrapping-bending-wrapped-prints/) — 2026-12-02; mensajes de Neophyl y timo.m del 21 de abril de 2020; casos y sugerencia de enfriamiento, no ensayo controlado.

### E19
[Foro Prusa: deformación de piezas muy grandes](https://forum.prusa3d.com/forum/english-forum-original-prusa-i3-mk4s-how-do-i-print-this/persistent-warping-curling-on-large-flat-building-models-mk4s-need-advice/) — 2026-12-02; informe inicial de Sebastiaan del 4 de enero de 2026: MK4S, modelos arquitectónicos y varias formulaciones; sin solución concluyente.

### E20
[Foro Prusa: resultados mixtos con soportes PLA/PETG](https://forum.prusa3d.com/forum/original-prusa-xl-tool-changer-general-discussion-announcements-and-releases/how-feasible-is-printing-petg-for-pla-supports/paged/3/) — 2026-12-02; mensajes de Nikhil S., JoanTabb e IG, febrero-mayo de 2024; XL multiherramienta y MK3.9/MK4 con MMU3.

### E21
[Foro Prusa: acumulación de PETG y altura inicial](https://forum.prusa3d.com/forum/original-prusa-xl-tool-changer-how-do-i-print-this-printing-help/consistent-petg-buildup-causing-crash/) — 2026-12-02; mensajes de Fosstech AS del 6 y 26 de marzo de 2026; Prusa XL de dos herramientas y PETG add:north.

### E22
[Foro Prusa: bobinas y vueltas cruzadas](https://forum.prusa3d.com/forum/original-prusa-i3-mk3s-mk3-assembly-and-first-prints-troubleshooting/filament-spool-tangled/) — 2026-12-02; mensajes de patrickho138, RandyM9 e iftibashir, 27-28 de diciembre de 2022; obstrucción tardía y sujeción del extremo.

### E23
[Foro Prusa: humedad relativa y temperatura de una caja](https://forum.prusa3d.com/forum/english-forum-general-discussion-announcements-and-releases/humidity-control-for-filament-storage-how-tight-does-a-container-have-to-be/) — 2026-12-02; comentario de Robin_13 del 21 de febrero de 2026 sobre interpretar la humedad cuando cambia la temperatura.

### E24
[Foro Prusa: opiniones sobre bobinas nuevas y humedad](https://forum.prusa3d.com/forum/english-forum-general-discussion-announcements-and-releases/humidity-control-for-filament-storage-how-tight-does-a-container-have-to-be/paged/2/) — 2026-12-02; mensajes de UjinDesign e hyiger del 1 de marzo de 2026; experiencias distintas con filamento nuevo, sin medición directa de humedad del polímero.

### E25
[Foro Prusa: pintar soporte estrecho para un agujero](https://forum.prusa3d.com/forum/prusaslicer/support-is-too-wide-for-a-hole-in-a-thin-wall/) — 2026-12-02; respuesta de Neophyl y confirmación de Stone Age Sculptor del 28 de agosto de 2024; ejemplo en PrusaSlicer, no ensayo en Orca.

### E26
[Vaisala: humedad relativa y temperatura](https://www.reinraum.de/en/news/basics-of-moisture-part-1-fundamental-concepts-that-all-technical-professionals-should-know.html) — 2026-12-02; Vuokko Lantz, sección Relative humidity; artículo educativo de Vaisala publicado en Reinraum, traducción indicada por el sitio.

### E27
[Foro Prusa: letras pequeñas en una pieza](https://forum.prusa3d.com/forum/how-do-i-print-this-printing-help/how-to-print-very-small-letters-inside-part/?language=en) — 2026-12-02; respuestas de Hello y Diem del 15 de abril de 2023; Mini+ y versión de laminador no indicada. Consejos sobre fuente y anchura de trazos, no ensayo controlado.

### E28
[InspectMesh: trazos y altura de texto en laminado](https://www.inspectmesh.com/guides/embossed-text-not-printing) — 2026-12-02; pruebas digitales T1-T4 y perfiles enlazados. Compara trayectorias en PrusaSlicer 2.9.6; no acredita impresión física ni legibilidad.

### E29
[Andrew Ellis: ideas erróneas sobre paredes y flujo](https://ellis3dp.com/Print-Tuning-Guide/articles/misconceptions.html) — 2026-12-02; secciones de medición de cubos y dos perímetros. La fórmula comentada se limita a Slic3r y derivados identificados; el autor no la aplica a todos los laminadores.

### E30
[Slic3r: modelo de anchura y separación de líneas](https://manual.slic3r.org/advanced/flow-math) — 2026-12-02; secciones Understanding extrusion width y Spacing paths. Modelo de Slic3r, no medición física ni fórmula universal de Orca.

### E31
[InspectMesh: diseño de alojamiento para tuerca cautiva](https://www.inspectmesh.com/guides/captive-nut-pockets-3d-printing) — 2026-12-02; secciones de dimensiones, ruta de inserción y retención. Ejemplos analíticos sin piezas impresas ni ensayo de montaje o carga.

### E32
[Foro Prusa: agujero vertical sobre una cavidad](https://forum.prusa3d.com/forum/prusa-core-one-how-do-i-print-this-printing-help/bridge-with-circular-hole/) — 2026-12-02; respuestas de Scott del 7 de abril de 2025, incluida la alternativa de membrana sacrificable; el autor del diseño dijo que probaría otra geometría, sin resultado físico posterior en el hilo.

### E33
[InspectMesh: STL sin unidades y errores de escala](https://www.inspectmesh.com/guides/why-stl-files-have-no-units) — 2026-12-02; secciones Why STL files have no units y Confirm before you resize. Una relación 25,4 es indicio, no prueba de una conversión errónea.

### E34
[Foro Prusa: soportes en ranura inaccesible](https://forum.prusa3d.com/forum/prusaslicer/how-to-stop-prusa-slicer-from-extending-supports-into-parts-of-the-model-where-i-wont-be-able-to-remove-them/) — 2026-12-02; informe de Matthias Nagel y respuesta de Neophyl del 19 de mayo de 2026. Caso de PrusaSlicer sin versión indicada; se describe soporte conectado entre zonas cercanas.

### E35
[Bembenek y colaboradores: resistencia específica de PET-G y PLA](https://pmc.ncbi.nlm.nih.gov/articles/PMC9230522/) — 2026-12-04; artículo original en PMC, métodos, tablas 1-3, discusión y conclusiones. 114 probetas en Ender 3 v2; no KE. Separar datos tabulados, porcentajes del texto y cambios simultáneos de tapas; datos adicionales disponibles bajo solicitud, no descargados.

### E36
[CNC Kitchen: PA6-CF frente a PA12-CF, humedad y fluencia](https://www.cnckitchen.com/blog/carbon-fiber-nylon-in-3d-printing-pa6-vs-pa12-tested) — 2026-12-04; artículo leído: acondicionamiento, tracción/flexión/impacto y dos pruebas de fluencia. Productos SUNLU; número de réplicas no explicitado. Fecha mostrada por la página; no se atribuye visionado del vídeo ni se prescriben sus tratamientos térmicos.

### E37
[CNC Kitchen: comparación de métodos de secado de filamento](https://www.cnckitchen.com/blog/filament-drying-methods-dehydrator-vacuum-oven-desiccant) — 2026-12-04; secciones de vacío, reabsorción, deshidratador y secado desigual. Pesadas de bobinas, no medida directa de agua en el polímero. No se trasladan temperaturas ni uso de horno doméstico; lista inicial de materiales y serie PETG no son plenamente coherentes.

### E38
[CNC Kitchen: caudal, temperatura y condiciones del hotend](https://www.cnckitchen.com/blog/high-speed-printing-hot-end-temperatures-silicone-sock-and-materials) — 2026-12-04; Normal flow against high flow, entorno térmico y materiales. Mosquito/Voron 0 y pesadas de extrusión libre; no KE. No adoptar ensayos por encima del rango del fabricante ni interpretaciones de PID como reparación confirmada.

### E39
[Fales y colaboradores: precisión dimensional de réplicas PLA y PETG](https://mt.ujep.cz/artkey/mft-202602-0008_3d-printing-8211-dimensional-accuracy-and-stability-of-pla-and-petg-prints-using-the-fdm-technology.php) — 2026-12-04; resumen original, fechas editoriales, financiación y licencia CC BY-NC 4.0. Describe 480 réplicas medidas con CMM; PDF y datos individuales no examinados. La fecha de recepción 2025-12-10 no es la de publicación 2026-04-23.

### E40
[Brion y Pattinson: detección y corrección de extrusión con CAXTON](https://pmc.ncbi.nlm.nih.gov/articles/PMC9378646/) — 2026-12-04; artículo original en PMC: generación/filtrado, evaluación, discusión, métodos y disponibilidad de datos/código. Imágenes próximas a boquilla, no diagnóstico general ni certificación de piezas. No se descargó el dataset ni se ejecutó código o control de impresora.

### E41
[Bast y colaboradores: dataset de defectos FFF, Zenodo v2.0.0](https://zenodo.org/records/18628777) — 2026-12-04; descripción y listado del catálogo, más metadatos de https://zenodo.org/api/records/18628777: licencia cc-by-4.0 y 48391611384 bytes en tres ZIP. Archivos e imágenes no descargados ni inspeccionados; etiquetas y particiones internas pendientes.

### E42
[Mendeley Data: Fused Deposition Modeling Defects](https://data.mendeley.com/datasets/y74xtkk72z) — 2026-12-04; descripción de catálogo v1: warping, delaminación y huecos entre trazos; imágenes preprocesadas. Licencia, tamaños, clases por archivo y métricas no verificables en la respuesta leída; no se descargó contenido ni se acepta su afirmación de alta exactitud.

### E43
[Vaezzadeh y colaboradores: método de ensayo de fluencia a compresión](https://pmc.ncbi.nlm.nih.gov/articles/PMC12478480/) — 2026-12-04; Abstract, Specifications, Hardware in context y Hardware description. Método de carga y desplazamiento; no se evaluó la construcción completa ni se extrajeron propiedades de PLA/PETG. La tabla declara CERN-OHL-P-2.0 para el diseño del equipo, no para todos los datos externos.

### E44
[He y colaboradores: defectos de puente en vigas PLA FFF](https://researchers.westernsydney.edu.au/en/publications/investigation-on-bridging-defects-in-3d-printed-polylactic-acid-b/) — 2026-12-04; resumen y metadatos de repositorio universitario del artículo revisado por pares. PDF final listado con CC BY, pero el servidor devolvió 403; no se leyeron métodos completos ni tablas.

### E45
[Stankevičs y colaboradores: fluencia viscoelástica de PETG impreso](https://research.lu.lv/en/publications/viscoelastic-creep-of-3d-printed-polyethylene-terephthalate-glyco/) — 2026-12-04; resumen original y metadatos de la Universidad de Letonia. Página enlaza al editor; solo se leyó el resumen, no métodos completos, resultados por muestra ni datos.

### E46
[Desouky y colaboradores: datos de ensayo FDM PETG en impresora de escritorio](https://data.mendeley.com/datasets/zvt28hz3kf/1) — 2026-12-04; catálogo original v1: hojas de diseño factorial y resultados de tracción, variables de patrón, orientación, relleno, dimensiones y propiedades. Tamaño y número de filas no visibles; licencia CC BY 4.0 en resultado indexado oficial, pero campo vacío en página leída. Archivos no descargados.

### E47
[Korčušková y colaboradores: dataset de fatiga e infill PETG](https://zenodo.org/records/22852285) — 2026-12-04; catálogo y API originales v2: CC BY 4.0, nueve archivos que incluyen medidas dimensionales, tracción, compresión, fatiga, SEM, fotos y modelos. Total 1 409 290 513 bytes; ningún archivo descargado o inspeccionado.

### E48
[Aktepe y Ergün: HMQ-ES-Stack-GBR para propiedades FDM multimaterial](https://www.mdpi.com/2072-666X/17/7/859) — 2026-12-04; resultados indexados de la página del artículo, DOI 10.3390/mi17070859. El original devolvió 403 en esta consulta. Búsqueda indexada describe 500 combinaciones de parámetros y tres réplicas (1500 piezas), pero también menciona 500 muestras físicas; no se resuelve esta diferencia ni cómo se agruparon las réplicas al validar el modelo.

## Klipper

### K01
[Klipper: Pressure Advance](https://www.klipper3d.org/Pressure_Advance.html) — 2026-12-02; documentación oficial HTML completa; Tuning y Important Notes. Principios y lectura de torre; no autoriza copiar comandos o modificar firmware KE.

### K02
[Klipper: sample-macros.cfg](https://raw.githubusercontent.com/Klipper3d/klipper/master/config/sample-macros.cfg) — 2026-12-02; configuración de ejemplo oficial; sección Filament Change/M600. Es plantilla que requiere adaptación, no inventario del firmware Creality.

### K03
[Klipper: Bed Mesh](https://www.klipper3d.org/Bed_Mesh.html) — 2026-12-02; HTML oficial, introducción y Basic Configuration. Solo límites conceptuales de compensación; ejemplos de coordenadas no aplicables a KE.

### K04
[Klipper: Resonance Compensation](https://www.klipper3d.org/Resonance_Compensation.html) — 2026-12-02; HTML oficial, introducción y Tuning. Causas de ringing y prioridad mecánica; sus comandos de prueba no se trasladan a firmware KE.

### K05
[Klipper: cinemática, aceleración y trayectos cortos](https://www.klipper3d.org/Kinematics.html) — 2026-12-02; secciones Trapezoid generator, Look-ahead y Minimum cruise ratio. Describe planificación Klipper, no una medición de velocidad real de esta KE.

### K06
[CrealityOfficial: macros de ejemplo para Ender-3 V3 KE](https://github.com/CrealityOfficial/Ender-3_V3_KE_Klipper/blob/main/config/sample-macros.cfg) — 2026-12-04; repositorio oficial actual incluye un bloque [gcode_macro M600] comentado como ejemplo y ajustable al extrusor. El nombre sample-macros indica configuración de muestra, no activación por defecto.

## Seguridad ambiental

### S01
[NIOSH/CDC: Characterizing 3D Printing Emissions and Controls](https://www.cdc.gov/niosh/bulletin/2018/3d-printing.html) — publicado 2018-08-16; consultado 2026-12-02; autores K. Dunn, D. Hammond, J. Tyrawski y M. Duling; HTML, Findings/Recommendations. Estudio MakerBot/PLA/ABS y controles; no mide esta habitación ni esta KE.

### S02
[US EPA: Guide to Air Cleaners in the Home](https://www.epa.gov/indoor-air-quality-iaq/guide-air-cleaners-home) — 2026-12-02; HTML, Portable Air Cleaners y selección de filtros. Distingue gases/partículas, CADR y mantenimiento. Guía ambiental general, no certificación de un accesorio para impresora.

### S03
[NIOSH: reducción de exposición en impresión 3D](https://archive.cdc.gov/www_cdc_gov/niosh/newsroom/feature/2022print3D.html) — 2026-12-02; secciones de exposición y reducción: partículas y gases invisibles, algunos gases perceptibles por olor. No mide la vivienda ni la impresora del usuario.

## Datos y estándares

### D01
[W3C: PROV-O, ontología de procedencia](https://www.w3.org/TR/prov-o/) — 2026-12-04; recomendación W3C 2013-04-30. Modelo general para enlazar entidades, actividades y agentes, y describir uso, generación, atribución y derivación de datos. Se usa como vocabulario de diseño, no como estándar de ensayos FDM.

### D02
[Mendeley Data: recursos de la API de datasets](https://dev.mendeley.com/overview/datasets_resources.html) — 2026-12-04; documentación oficial: los datasets agrupan metadatos y uno o más ficheros; cada publicación pública crea versión nueva y las versiones públicas no se editan. Esto describe el sistema, no demuestra que los archivos o licencia de un registro específico sean visibles o correctos.

## Diferencias que no deben perderse al resumir

- **Orden de calibración:** O01 vigente prioriza temperatura/caudal/PA/flujo/retracción; tutoriales antiguos pueden ordenar flujo antes de PA. O01 admite intercambiarlos y repetir PA si cambia mucho el flujo.
- **Flow ratio:** YOLO suma; Pass 1/2 multiplica porcentualmente. No mezclar fórmulas.
- **Funciones recientes:** O07 marca el límite volumétrico externo como posterior a 2.5.1/nightly. Su presencia en la wiki no prueba que exista en tu instalación.
- **ASA:** M05 no es una receta KE. Una cama recomendada a 105-110 C no autoriza superar el máximo de C01.
- **Capa/boquilla:** O09 ofrece una guía geométrica, no un rango certificado para cualquier máquina; el perfil y las pruebas propias siguen mandando.
- **Retracción TPU:** M08 contiene recomendaciones generales; para flexible se conserva el enfoque específico y conservador de M04.
- **Placas:** PEI liso, texturizado y otras superficies no comparten necesariamente limpieza, adhesión ni necesidad de separador.
- **Intervalos:** C03 indica autocomprobación a 300 h y mantenimiento a 500 h; C07 habla de vibraciones a 500 h. Son operaciones distintas, no una única periodicidad.
- **Independencia:** CAL-016, QUA-027 y VEL-008 quedan D, no C. Coincidir en consejos o complementar un ensayo no demuestra replicación independiente del resultado específico.
- **Contraste C conservado:** KE-025/031 combinan límites del software Klipper con causas mecánicas documentadas específicamente por Creality; es contraste documental, no dos ensayos físicos.
- **Acero frente a latón:** M35 advierte diferencias térmicas; E03 encontró condiciones con poca diferencia. No hay incremento fijo universal. ACC-002 se consolidó en VEL-010.
- **Secado TPU95:** M23 publica 70 C/8 h y M34, 65 C/8 h. Discrepancia abierta, sin receta consolidada.
- **Ensayos comerciales:** E06/E07 pertenecen al vendedor del inserto. E05 usó material suministrado. Se conserva método/contexto, no se certifica resistencia de piezas propias.
- **Recambios:** K1 Max 2023/KE y Unicorn integrado no se intercambian por compartir parte del nombre.
- **Emisiones:** un resultado con PLA/ABS en una oficina no certifica esta vivienda; HEPA, carbón y extracción resuelven problemas distintos.
- **Paredes finas:** M10 da múltiplos de ancho aproximados; E29/E30 explican un modelo con solape para Slic3r. No aplicar su fórmula a Orca sin verificarla.
- **Canales bloqueados:** O57 recoge resultados distintos y el autor declaró resolver su caso; no identifica una corrección de Orca ni demuestra un fallo universal.
