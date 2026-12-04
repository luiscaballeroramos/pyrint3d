# Perfiles y archivos

[Índice](../README.md) · [Fuentes](../fuentes.md)

OrcaSlicer y formatos generales; documentación, no inspección de tu instalación. Evidencia D salvo indicación.

## Perfiles

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| PER-001 | No sabes dónde guardar un cambio | Hardware/G-code en impresora; temperatura/flujo en filamento; capas/soportes/relleno en proceso. Evitar mezclar ajustes de material con geometría. | [O24](../fuentes.md#o24) |
| PER-002 | Un perfil heredado cambia inesperadamente | Revisar su perfil padre: los valores no sobrescritos se heredan. La herencia no significa compatibilidad con cualquier impresora. | [O24](../fuentes.md#o24) |
| PER-003 | Retracción no coincide con impresora | Comprobar `Setting Overrides` del filamento; puede sustituir retracción del extrusor y, según versión, ironing del proceso. | [O23](../fuentes.md#o23) |
| PER-004 | Guardaste ajustes y perdiste colocación | Guardar también el proyecto 3MF: `Save` del diálogo de presets no guarda el proyecto. Son operaciones distintas. | [O22](../fuentes.md#o22) |
| PER-005 | Cambias de preset con modificaciones | `Transfer` aplica cambios al nuevo preset sin guardarlos; `Save` guarda en el anterior. Revisar antes de aceptar. | [O22](../fuentes.md#o22) |
| PER-006 | Perfiles desaparecen al iniciar/cerrar sesión | Comprobar carpeta activa: `default` sin nube, UUID con OrcaCloud desde 2.4. No borrar configuraciones pensando que los perfiles se perdieron. | [O21](../fuentes.md#o21) |
| PER-007 | Preparar copia de configuración | Abrir `Help > Show Configuration Folder`; guardar copia antes de migrar o sustituir perfiles. La ubicación típica Windows es `%APPDATA%\OrcaSlicer`. | [O21](../fuentes.md#o21) |
| PER-008 | Reinstalas para recuperar valores de fábrica | En Windows la configuración suele sobrevivir a la desinstalación; reinstalar no equivale a resetear. No eliminar la carpeta sin copia. | [O21](../fuentes.md#o21) |

## Intercambio

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| PER-009 | Abres un 3MF ajeno | Puede cargar impresora, material y proceso del autor; revisar KE, boquilla y temperaturas antes de laminar para tu equipo. | [O20](../fuentes.md#o20) |
| PER-010 | Compartir geometría sin tus ajustes | Exportar `Generic 3MF` o modelo; `Save Project` conserva configuración y distribución. No confundir ambos archivos aunque terminen en 3MF. | [O20](../fuentes.md#o20) |

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| PER-011 | Guardar familia completa de perfiles | Exportar `Printer config bundle` para impresora y presets asociados; conservar también proyectos importantes. El bundle no reemplaza geometrías y colocación. | [O20](../fuentes.md#o20) |
| PER-012 | Archivo laminado no aparece en impresora | Comprobar formato aceptado antes de usar `.gcode.3mf`; que Orca lo exporte no demuestra compatibilidad del lector KE. | [O20](../fuentes.md#o20), [C02](../fuentes.md#c02) |
| PER-013 | Insertar pausa para cambio manual | Revisar `Pause G-code` del perfil y soporte del firmware; comprobar pausa/reanudación en probeta atendida antes de una pieza larga. | [O38](../fuentes.md#o38) |
| PER-014 | Tutorial Klipper indica M600 | Una configuración histórica oficial de KE define M600; confirmar su disponibilidad y comportamiento en tu firmware. No copiar macros ni asumir compatibilidad de todas las versiones. | [K02](../fuentes.md#k02), [C27](../fuentes.md#c27) |
| PER-015 | Copias Start G-code de internet | No sustituir el de KE sin entender homing, modos de extrusión y movimientos; los ejemplos genéricos no son perfiles seguros universales. | [O38](../fuentes.md#o38) |
| PER-016 | Buscas envío por red para KE de serie | El manual documenta LAN con Creality Print y USB; no extrapolar puertos/instrucciones de Ender-3 V3 sin KE. | [C02](../fuentes.md#c02) |
| PER-017 | Esperas timelapse al marcar una opción | La opción descrita por Orca es específica de Bambu; otras máquinas requieren integración propia de cámara/G-code. No implica soporte automático KE. | [O34](../fuentes.md#o34) |
| PER-018 | STEP importado muestra caras planas | Reducir deflexión lineal/angular al importar para malla más fina; aumenta tamaño y procesamiento. El slicer convierte geometría CAD en malla. | [O20](../fuentes.md#o20) |
| PER-019 | Instalar plugins de Orca 2.5.0 | Elegir solo plugins confiables y revisar permisos: el control de permisos no los aísla completamente de archivos y red. | [O39](../fuentes.md#o39) |
| PER-020 | Orca 2.4.0 ofrece enviar 3MF laminado | La opción está desactivada por defecto y depende del perfil de impresora; comprobar aceptación en KE antes de utilizarla. | [O40](../fuentes.md#o40) |
| PER-021 | Tutorial manda M420 para activar malla en KE | No copiar comandos Marlin por similitud: en un caso KE se indicó una macro de homing que ya cargaba malla. Verificar firmware y perfil concretos. | [O50](../fuentes.md#o50) |
| PER-022 | STL aparece 25,4 veces mayor o menor | Puede ser conversión pulgadas/mm: STL no declara unidades. Confirmar una medida conocida antes de escalar; convertir a 3MF no corrige automáticamente el tamaño. | [E33](../fuentes.md#e33), [M50](../fuentes.md#m50) |

## Referencia rápida de versiones

| Versión o contexto | Qué documentan las fuentes | Límite |
| --- | --- | --- |
| 2.3.1 | Caso de scarf parcial y Seam gap: [QUA-047](calidad.md#costura) | Informe en K1, no verificado en KE. |
| 2.3.2 beta/RC | Aviso de límites de PA Line: [CAL-036](calibracion.md#leer-pruebas-sin-falsearlas) | Cambio fusionado después; primera versión estable que lo incluye no identificada. |
| 2.3.2 | Aceleración PA Line distinta a la esperada: [CAL-037](calibracion.md#leer-pruebas-sin-falsearlas) | Informe en Prusa MK4S; cierre por inactividad, no por corrección demostrada. |
| 2.4.0 | Envío opcional de 3MF laminado: PER-020 y [O40](../fuentes.md#o40) | Desactivado por defecto; no prueba que la KE lo acepte. |
| 2.5.0 | Permisos de plugins y correcciones documentadas: PER-019, [O39](../fuentes.md#o39) | Informes previos y correcciones no demuestran prueba en KE. |

La wiki puede describir funciones posteriores a la versión instalada. Esta tabla no certifica compatibilidad ni obliga a actualizar.
