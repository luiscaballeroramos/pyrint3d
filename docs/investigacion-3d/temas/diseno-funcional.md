# Diseño funcional y acabado

[Índice](../README.md) · [Soportes y geometría](soportes-diseno.md)

Para prototipos y usos no críticos. No certifica piezas para seguridad, presión, elevación ni cargas humanas.
D: documentación o ensayo publicado; no prueba propia. Diseñar la unión antes de imprimir la pieza completa.

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| DIS-001 | Tornillo se desmontará muchas veces | Considerar inserto roscado frente a roscar directamente plástico; necesita alojamiento y paredes adecuados, no solo el diámetro nominal de tornillo. | [E07](../fuentes.md#e07) |
| DIS-002 | Inserto no entra con agujero «correcto» | Diferenciar diámetro nominal final y CAD; imprimir probeta con material, orientación y paredes finales. No copiar una corrección universal. | [E06](../fuentes.md#e06), [E07](../fuentes.md#e07) |
| DIS-003 | Inserto térmico en agujero ciego | Reservar profundidad según fabricante; CNC Kitchen propone aproximadamente 1 mm adicional para sus insertos. Comprobar espacio de tornillo y material desplazado. | [E07](../fuentes.md#e07) |
| DIS-004 | Ensayo anuncia gran fuerza de extracción | No convertir carga de rotura en carga admisible: ensayo depende de polímero, paredes, agujero y dirección. Validar conjunto, no solo inserto. | [E06](../fuentes.md#e06) |
| DIS-005 | Escuadra flexiona pese a mucho relleno | Probar nervio/cartela alineado con carga; refuerza geometría local sin macizar todo. Revisar orientación y apoyos necesarios. | [M38](../fuentes.md#m38) |
| DIS-006 | Unión rompe en esquina interior aguda | Añadir radio de transición para reducir concentración de tensiones; distinguirlo del redondeo inferior que puede dificultar impresión. | [M38](../fuentes.md#m38), [M10](../fuentes.md#m10) |
| DIS-007 | Clip requiere demasiada fuerza al cerrar | Comparar brazo más largo o menor altura; reduce esfuerzo, pero puede disminuir retención. Probar apertura/cierre antes de imprimir carcasa completa. | [M37](../fuentes.md#m37) |
| DIS-008 | Lengüeta FDM se separa por capas | Reorientar para favorecer resistencia en XY y evitar abrir capas con la flexión; no trasladar porcentajes de resistencia de resina/SLS. | [M37](../fuentes.md#m37) |
| DIS-009 | Dos mitades pegadas quedan desalineadas | Diseñar tetones/guías y probar holgura; limpiar superficies y elegir adhesivo compatible. No asumir que cualquier unión supera al material base. | [M10](../fuentes.md#m10) |
| DIS-010 | Lijado de PLA ablanda la superficie | Considerar lijado manual húmedo para limitar calor; trabajar fuera de impresora/electrónica y gestionar residuos. No sustituirlo por disolventes peligrosos. | [M02](../fuentes.md#m02) |
| DIS-011 | Ensayo anuncia paredes escalonadas más resistentes | Una prueba pequeña mostró mejora y fisuras secundarias; no extrapolar a tus piezas ni asumir disponibilidad de esa técnica en Orca. | [E09](../fuentes.md#e09) |
| DIS-012 | Agujero horizontal se hunde arriba | Si el diseño lo permite, probar techo de gota con punta hacia arriba y medir el encaje; altera la sección, no garantiza un agujero cilíndrico. | [E16](../fuentes.md#e16), [E17](../fuentes.md#e17) |
| DIS-013 | Diseñas alojamiento para tuerca cautiva | Medir caras, esquinas y espesor de la tuerca real; comprobar entrada completa y paso del tornillo. Un ajuste final no garantiza montaje. | [E31](../fuentes.md#e31) |
| DIS-014 | Tuerca cautiva gira o se cae | Separar antirrotación y retención: alojarla entre caras no impide que caiga antes de colocar el tornillo. Probar ambas funciones en una muestra. | [E31](../fuentes.md#e31) |
| DIS-015 | Agujero vertical comienza sobre una cavidad | Si hay acceso, probar membrana sacrificable en una muestra; revisar luz y anclajes del puente en Preview y retirarla tras enfriar. | [E32](../fuentes.md#e32) |
| DIS-016 | Quieres recipiente que retenga agua | FDM no garantiza estanqueidad: comprobar con agua sin presión y vigilar fugas. Ser estanco no certifica uso alimentario ni soportar presión. | [M49](../fuentes.md#m49) |
| DIS-017 | Pieza sostiene carga durante días | No descartar fluencia con una rotura breve; registrar deformación, tiempo, ambiente y carga. Los resultados en tracción, flexión y compresión no son intercambiables. | [E36](../fuentes.md#e36), [E43](../fuentes.md#e43) |
