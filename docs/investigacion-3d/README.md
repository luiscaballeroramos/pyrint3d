# Trucos de impresión 3D

OrcaSlicer + Creality Ender-3 V3 KE + filamentos FDM.
Biblioteca documental de Pyrint3D, todavía sin integración en la aplicación.
Base: **2026-12-01**; última campaña documental revisada: **2026-12-04**.

Esta carpeta del repositorio es ahora la ubicación de trabajo. La carpeta externa original queda como respaldo histórico, no como segunda copia editable.
[Plan de investigación profunda](plan-investigacion.md): aprobado; progreso en [cobertura profunda](cobertura-profunda.md).

**Actual: 363 fichas · 199 fuentes · 61 rutas de diagnóstico.**
Base inicial: 302 fichas · 115 fuentes · 40 rutas · 24 bloques revisados.
Primera campaña: 18 documentos, 13 temas. El nuevo plan se añade aparte.
Máximo de la base inicial: **29 palabras entre condición y acción** (límite: 35; la validación indica el máximo actual).
Cinco cuestiones siguen separadas en [por verificar](por-verificar.md); no cuentan como recomendaciones.

## Entrar por necesidad

| Quiero... | Abrir |
| --- | --- |
| Resolver un defecto | [Diagnóstico rápido](diagnostico.md) |
| Calibrar una bobina | [Calibración OrcaSlicer](temas/calibracion.md) |
| Practicar con pruebas y retos medibles | [Retos de calibración para la KE](retos-calibracion.md) |
| Guardar perfiles o intercambiar proyectos | [Perfiles y archivos](temas/perfiles-archivos.md) |
| Entender límites de velocidad | [Caudal y movimiento](temas/velocidad.md) |
| Modificadores, objetos y modo vaso | [Preparación avanzada](temas/preparacion.md) |
| Mejorar acabado, costuras o medidas | [Calidad](temas/calidad.md) |
| Ahorrar soportes o reforzar piezas | [Soportes y diseño](temas/soportes-diseno.md) |
| Cuidar o ajustar la KE | [Ender-3 V3 KE](temas/ender-3-v3-ke.md) |
| Elegir, secar o conservar filamento | [Materiales](temas/materiales.md) |
| Distinguir formulaciones comerciales | [Variantes de filamento](temas/variantes-filamento.md) |
| Evaluar PA, PC, PP, solubles y cargados | [Materiales técnicos](temas/materiales-tecnicos.md) |
| Elegir boquilla, placa o accesorio | [Accesorios](temas/accesorios.md) |
| Diseñar uniones, refuerzos o acabado | [Diseño funcional](temas/diseno-funcional.md) |
| Reducir desperdicio y estimar consumo | [Eficiencia](temas/eficiencia.md) |
| Consultar el detalle original | [Fuentes](fuentes.md) |
| Leer ensayos y evaluar datos para una futura IA | [Ensayos, materiales y datasets](ensayos-y-datos.md) |
| Saber qué se ha investigado y qué falta | [Cobertura profunda](cobertura-profunda.md) · [Primera campaña](cobertura.md) |
| Consultar límites todavía no resueltos | [Por verificar](por-verificar.md) |

## Cómo leerlo

- Una fila = una decisión: **cuándo -> acción + límite -> fuente**.
- IDs estables: `CAL` calibración, `QUA` calidad, `SOP` soportes, `KE` impresora, `MAT` materiales, `PER` perfiles, `VEL` velocidad, `PRE` preparación, `FIL` variantes, `TEC` técnicos, `ACC` accesorios, `DIS` diseño, `EFI` eficiencia. Buscar con Ctrl+F.
- `O`: OrcaSlicer; `C`: Creality; `M`: materiales/fabricantes; `E`: ensayos/comunidad/datasets; `K`: Klipper; `S`: seguridad ambiental. Cada enlace lleva a la fuente completa.
- Evidencia: **D** = documentación o caso publicado; **C** = contraste documental entre autores independientes; **P** = pendiente, fuera de las recomendaciones. D y C no significan prueba propia; un caso individual no demuestra una causa general. Si no se indica otra cosa, la ficha es D.
- Nombres de ajustes en inglés para encontrarlos aunque cambie la traducción.
- Unidades: `mm/s` = velocidad; `mm3/s` = caudal; `C` = grados Celsius.

## Límites importantes

- **Contrastado con documentación, no probado en tu impresora.** No se han leído ni cambiado tus perfiles, firmware o hardware.
- Equipo confirmado: KE de serie. Versión de OrcaSlicer, marcas de bobina e inventario de accesorios sin confirmar; las opciones de accesorios no implican que los tengas.
- La wiki de OrcaSlicer puede adelantarse a la versión instalada. Una opción ausente no obliga a instalar una versión experimental.
- Prusa aporta principios generales; sus perfiles, menús y placas no se trasladan automáticamente a la KE. Mandan el fabricante del filamento, la placa concreta y los límites de la máquina.
- Cambia una variable por prueba; conserva el perfil anterior. Una cifra de ejemplo no es un perfil universal.
- Parar ante golpes contra la cama, daño eléctrico, humo anormal o errores térmicos. No anular protecciones ni improvisar reparaciones.
- Sin instrucciones de root, cableado, alisado químico ni cambios de firmware: no son necesarios para aprovechar esta biblioteca.

## Ampliar sin desorden

1. Buscar el síntoma/ajuste antes de añadir: mejorar una ficha existente antes que duplicarla.
2. Conservar su ID aunque cambie de archivo; nunca reutilizar IDs retirados.
3. Añadir solo información accionable. Objetivo: **máximo 35 palabras entre cuándo y acción**.
4. Mantener condición, unidad y precaución; si no cabe, dividir decisiones, no eliminar límites.
5. Registrar URL, autor, fecha de consulta y alcance en los datos de [fuentes](contrato-datos.md). Vídeo: añadir minuto; PDF: página; foro: mensaje concreto.
6. Fuente nueva: priorizar originales; mantener aportes comunitarios **por verificar** hasta revisar método, contexto y posibles conflictos. Dos páginas derivadas no son contraste independiente. No llamar «probado» a algo solo leído.
7. Si las fuentes discrepan, explicar la diferencia y su ámbito; no promediar valores. Dividir un tema cuando deje de ser cómodo de recorrer.

Formato de ficha:

```text
| ID estable | Síntoma o condición | Acción breve; límite relevante | Fuente |
```

Para registrar pruebas propias, añadir una evidencia con `fecha; versión Orca/firmware; material/marca/color; boquilla/placa; cambio; resultado`.
No hay pruebas propias registradas todavía.

## Conservación

Las vistas documentales son Markdown UTF-8: legibles sin aplicaciones especiales, copiables y buscables.
Los JSONL son canónicos para fichas y fuentes; consulta el [contrato y flujo de regeneración](contrato-datos.md).
Para una copia independiente, conservar esta carpeta en otro destino; no necesita servidor, base de datos ni ejecutar la aplicación.
No se han incorporado la CLI descargada anteriormente ni archivos temporales de sesión.

Validación local desde la raíz del repositorio, sin dependencias adicionales:

```powershell
& '.\docs\investigacion-3d\herramientas\validar-biblioteca.ps1'
```

El contrato incluye las órdenes de regeneración, comprobación estructural y pruebas de migración.

Los textos son resúmenes propios; no se han copiado artículos, imágenes ni vídeos completos. Las fuentes permanecen enlazadas.
Las campañas se realizaron desde el chat y guardaron sus avances. La investigación profunda y sus límites constan en su [seguimiento](cobertura-profunda.md).
No hay CLI, tarea nocturna ni actualización automática ejecutándose. Esto no es una búsqueda exhaustiva de todo internet.
