# Creality Ender-3 V3 KE

[Índice](../README.md) · [Fuentes Creality](../fuentes.md#creality)

Solo **KE**. No asumir compatibilidad de piezas, firmware o procedimientos de SE, V3 o V3 Plus.

## Perfil y límites de serie

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| KE-001 | Crear o revisar perfil | Verificar volumen de serie: 220 x 220 x 240 mm. Reservar espacio adicional para brim/soportes al laminar. | [C01](../fuentes.md#c01), [O18](../fuentes.md#o18) |
| KE-002 | Comprobar consumibles del perfil | De serie: filamento 1.75 mm y boquilla 0.4 mm. Si cambiaste boquilla, el perfil debe reflejar la instalada. | [C01](../fuentes.md#c01) |
| KE-003 | Copiar temperaturas de una guía | No superar 300 C de boquilla ni 100 C de cama; son techos de la KE, no temperaturas recomendadas para todo material. | [C01](../fuentes.md#c01) |
| KE-004 | Intentar imprimir todo a 500 mm/s | Es el máximo anunciado, no una velocidad universal; mandar por debajo del caudal calibrado y comprobar calidad. | [C01](../fuentes.md#c01), [O03](../fuentes.md#o03) |
| KE-005 | Elegir TPU | Creality enumera TPU 95A; no extender esa compatibilidad a cualquier dureza o velocidad de flexible. | [C01](../fuentes.md#c01) |

## Primera capa

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| KE-006 | Nivelado automático da mala primera capa | Limpiar residuos de boquilla y placa antes de repetir el nivelado; pueden falsear la altura detectada. | [C04](../fuentes.md#c04) |
| KE-007 | Altura sigue ligeramente incorrecta | Afinar compensación Z observando una prueba de primera capa; no usar un offset copiado de otra KE. | [C04](../fuentes.md#c04) |
| KE-008 | Un lado adhiere y otro no | Investigar inclinación del eje X/estructura con la guía KE; aumentar flujo global no corrige una diferencia de altura. | [C04](../fuentes.md#c04) |
| KE-009 | Boquilla golpea o raya la placa | Detener la operación y consultar soporte; Creality relaciona golpes repetidos en la esquina inferior izquierda con anomalía del módulo de altura. | [C06](../fuentes.md#c06) |
| KE-010 | Antes de nivelar | Revisar suciedad y daños de placa; una superficie dañada o con restos puede invalidar la medición. | [C03](../fuentes.md#c03) |
| KE-048 | Primera capa cambió tras calibrar KE | Revisar si quedó un Z offset en el perfil Orca y qué compensación aplica la impresora. Un usuario olvidó uno; no copiar su cifra. | [E14](../fuentes.md#e14) |
| KE-049 | Primera capa falla siempre en el mismo sitio | Documentar ubicación y repetir con placa limpia; consultar soporte si persiste. Casos KE incluyeron cambios de cama o máquina, sin aislar el calentamiento. | [E15](../fuentes.md#e15), [C04](../fuentes.md#c04) |

## Mantenimiento y diagnóstico

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| KE-011 | Antes de imprimir | Retirar restos bajo la plataforma y junto a las guías; evitar que obstruyan el movimiento. Limpiar con la máquina apagada. | [C03](../fuentes.md#c03), [C02](../fuentes.md#c02) |
| KE-012 | Después de cambiar filamento | Comprobar extrusión uniforme antes de iniciar la pieza; si falla, investigar atasco en vez de aumentar flujo. | [C03](../fuentes.md#c03) |
| KE-013 | Cambiar entre materiales distintos | Purgar residuos siguiendo el procedimiento del fabricante; los ejemplos PLA/ABS no son temperaturas universales para otras mezclas. | [C03](../fuentes.md#c03) |
| KE-014 | Capas desplazadas lateralmente | Revisar correas, fijación del cabezal y choques con relleno/soportes; distinguir desplazamiento real de simples líneas superficiales. | [C05](../fuentes.md#c05) |
| KE-015 | Boquilla golpea relleno | Detener ante golpes; comparar zigzag o giroide. Un usuario KE también cambió Z, por lo que no aisló la causa. Revisar estabilidad. | [C05](../fuentes.md#c05), [E14](../fuentes.md#e14) |
| KE-016 | Planificar mantenimiento periódico | Creality indica autocomprobación a las 300 h; lubricación de husillos/ejes/guías y sustitución de boquilla a las 500 h acumuladas. Consultar procedimientos completos. | [C03](../fuentes.md#c03) |
| KE-017 | Vas a cambiar boquilla | Seguir el procedimiento KE completo enlazado por Creality; no trasladar montaje ni pares de apriete de otro hotend. | [C03](../fuentes.md#c03) |
| KE-018 | Se actualizó firmware | Repetir autodiagnóstico; repetir calibración de vibraciones si tienes el sensor correspondiente. | [C03](../fuentes.md#c03) |

## Vibraciones y entorno

| ID | Cuándo | Acción / límite | Fuente |
| --- | --- | --- | --- |
| KE-019 | Quieres calibrar con G-Sensor | Es un accesorio opcional; el procedimiento mide X en cabezal y después Y en cama, trasladando el sensor según la guía. | [C03](../fuentes.md#c03), [C07](../fuentes.md#c07) |
| KE-020 | Terminó la prueba del G-Sensor | Puede retirarse con la máquina apagada; no necesita quedarse instalado. | [C07](../fuentes.md#c07) |
| KE-021 | Impresiones muestran vibración | Instalar la máquina sobre una base estable; el manual desaconseja entornos que vibren o soportes inestables. | [C02](../fuentes.md#c02) |
| KE-022 | Colocar la impresora | Mantener ventilación, poco polvo y separación de materiales inflamables; no bloquear refrigeración ni tocar superficies calientes. | [C02](../fuentes.md#c02) |

## Cama y estructura: distinguir causas

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| KE-023 | Pórtico parece inclinado respecto a carcasa | Medir perpendicularidad respecto a plataforma, no acabado exterior de la base. Si persiste, seguir soporte KE antes de desmontar. | [C09](../fuentes.md#c09) |
| KE-024 | Cama oscila físicamente | Con equipo apagado y frío, revisar unión del carro con bloques de rodamientos; Creality identifica tornillos flojos como causa. No compensarlo con malla. | [C08](../fuentes.md#c08) |
| KE-025 | Malla parece buena pero primera capa falla | La compensación aproxima una superficie; no corrige holguras, ejes torcidos ni medición eléctrica defectuosa. Revisar causa física antes de multiplicar sondeos. | C: [K03](../fuentes.md#k03), [C04](../fuentes.md#c04) |

## Movimiento

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| KE-026 | Aparecen ecos repetidos tras una esquina | Investigar ringing y aceleración; no confundirlo con desplazamiento completo de capas ni ajustar flujo como primera solución. | [K04](../fuentes.md#k04), [C05](../fuentes.md#c05) |
| KE-027 | Bandas horizontales con avance Z irregular | Revisar ruedas V del eje Z: atasco o holgura figuran entre causas KE. No desmontar siguiendo un tutorial de otro modelo. | [C11](../fuentes.md#c11) |
| KE-028 | Cabezal oscila respecto al carro | Comprobar fijaciones de placa trasera del extrusor y conjunto de boquilla con máquina fría y apagada; no ocultarlo con compensaciones. | [C11](../fuentes.md#c11) |
| KE-029 | Ruido aparece al moverse Y | Distinguir roce con relleno, correa floja y conexión de motor; no atribuir todo ruido a tensión. Revisar cableado solo sin alimentación. | [C10](../fuentes.md#c10), [C02](../fuentes.md#c02) |
| KE-030 | Desplazamiento solo en modelo complicado | Comparar una probeta cilíndrica: ayuda a separar problema mecánico general de colisión o soporte inestable del modelo original. | [C05](../fuentes.md#c05) |
| KE-031 | Quieres corregir vibración solo con sensor | Corregir holguras, alineación y rigidez primero; Input Shaping reduce resonancias, no sustituye mantenimiento mecánico. | C: [K04](../fuentes.md#k04), [C11](../fuentes.md#c11) |

## Extrusión y ventiladores

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| KE-032 | No sale plástico | Separar boquilla/garganta obstruida, filamento atrapado en extrusor y motor inmóvil; no asumir que todos requieren cambiar boquilla. | [C12](../fuentes.md#c12) |
| KE-033 | No extruye ni permite retirar filamento | Considerar atasco dentro del extrusor; no arrancar el filamento a fuerza. Seguir procedimiento de desmontaje KE o soporte. | [C12](../fuentes.md#c12) |
| KE-034 | Motor extrusor no gira | Investigar conexión del cable plano y electrónica, no solo temperatura. Dejar mediciones eléctricas y reparación a personal competente. | [C13](../fuentes.md#c13) |
| KE-035 | Ventilador hace ruido o se detiene | Con equipo frío y apagado, buscar restos, aspas dañadas, tornillos flojos y cable rozando; no aumentar porcentajes para ocultar obstrucción. | [C14](../fuentes.md#c14) |
| KE-036 | Extrusión se corta tras funcionar bien | Heat creep es una posibilidad, no diagnóstico automático; distinguir obstrucción, arrastre y refrigeración antes de cambiar piezas. | [M14](../fuentes.md#m14), [C12](../fuentes.md#c12) |
| KE-037 | Hotend se atasca con disipador caliente | Revisar ventilador del disipador y polvo: subir ventilación de pieza no sustituye enfriar la zona fría del hotend. | [M14](../fuentes.md#m14), [C14](../fuentes.md#c14) |
| KE-047 | Atasco al cambiar filamento con GuppyScreen instalado | Anotar versión y cambio reciente de macros: un usuario KE observó recurrencia ligada a su configuración. Detener ante atasco; no copiar macros de internet. | [E13](../fuentes.md#e13) |

## Errores y escalado a soporte

No anular protecciones ni intervenir con alimentación. Fotografiar código, contexto y daños visibles para soporte.

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| KE-038 | Error 2022 o homing incoherente | Detener si golpea; revisar obstáculos de finales de carrera y conexiones con equipo apagado. Puede involucrar cableado, sensor o driver. | [C15](../fuentes.md#c15) |
| KE-039 | Error 2194 y CR-Touch no despliega | Comprobar cable plano y estado de sonda siguiendo soporte KE; no repetir homing si existe riesgo de choque. | [C20](../fuentes.md#c20) |
| KE-040 | Error 2092 y temperatura imposible | Considerar desconexión de termistor de cama/hotend; no insistir calentando ni desactivar límites. Registrar qué lectura es anómala. | [C22](../fuentes.md#c22) |
| KE-041 | Error 2509 al precalentar | Investigar circuito de boquilla, cable plano y termistor; no tratarlo como fallo de adhesión o perfil de filamento. | [C16](../fuentes.md#c16) |
| KE-042 | Error 2510 al precalentar | Investigar calentamiento/cableado de cama; dejar conexiones de potencia y reparación a soporte competente. | [C17](../fuentes.md#c17) |
| KE-043 | Error 2564: boquilla no alcanza objetivo | Comprobar daños visibles en conjunto calefactor/cableado, sin desmontaje caliente; escalar si persiste. No subir límites de protección. | [C18](../fuentes.md#c18) |
| KE-044 | Error 2565: cama no alcanza objetivo | Investigar calentador, cables y control de cama; no confundirlo con 2564 ni compensarlo aumentando temperatura solicitada. | [C19](../fuentes.md#c19) |
| KE-045 | Error 2171 al abrir un laminado | Comparar con archivo de referencia y perfil específico KE; revisar cambios de G-code antes de culpar a un fallo mecánico. | [C21](../fuentes.md#c21) |
| KE-046 | Adhesión empeora tras mucho uso | Inspeccionar desgaste de placa; Creality la considera consumible. No seguir bajando Z para compensar superficie deteriorada. | [C03](../fuentes.md#c03) |
