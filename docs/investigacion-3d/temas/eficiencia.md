# Eficiencia y desperdicio

[Índice](../README.md) · [Velocidad](velocidad.md)

Optimizar piezas válidas, no solo el tiempo mostrado. Opciones de exportación según versión Orca instalada.

| ID | Cuándo / ámbito | Acción + límite | Fuente |
| --- | --- | --- | --- |
| EFI-001 | Gramos estimados no cuadran | Revisar densidad del filamento: afecta estadísticas, no corrige extrusión. No cambiar diámetro real para maquillar peso calculado. | [O33](../fuentes.md#o33) |
| EFI-002 | Orca muestra coste muy bajo | Es coste de filamento, no coste completo: añadir preparación, acabado, electricidad, mantenimiento y fallos según necesidad. | [O20](../fuentes.md#o20), [M39](../fuentes.md#m39) |
| EFI-003 | Sumas consumo por objetos exportados | No equivale al total de placa: skirt, brim, torre y G-code personalizado no pertenecen a objetos. Usar resumen total para comparar desperdicio. | [O20](../fuentes.md#o20) |
| EFI-004 | Comparas estadísticas exportadas | Comprobar unidades: tiempo en segundos, peso en gramos, volumen en mm³. Son estimaciones; conservar versión/esquema al comparar archivos. | [O20](../fuentes.md#o20) |
| EFI-005 | Bobina parece suficiente para terminar | Restar tara de la bobina concreta al peso bruto; comparar filamento restante con total laminado y margen. No confundir tara con peso nominal comercial. | [M34](../fuentes.md#m34), [O20](../fuentes.md#o20) |
| EFI-006 | Calcular gasto eléctrico | Usar energía medida o potencia media real y duración; no copiar los vatios de una MK3S como consumo de KE. | [M39](../fuentes.md#m39) |
| EFI-007 | Perfil rápido provoca más fallos | Comparar coste de piezas válidas incluyendo repeticiones; no adoptar el porcentaje predeterminado de una calculadora como tasa real de fallos. | [M39](../fuentes.md#m39) |
| EFI-008 | Desechar restos de PLA | No ponerlos en compost doméstico por ser «biodegradable»; requiere tratamiento especializado. Confirmar aceptación local del residuo, no asumir reciclaje por nombre. | [M02](../fuentes.md#m02) |
| EFI-009 | Un estudio publica consumo eléctrico de impresión | Comprobar si lo midió: un ensayo de escuadras calculó energía con 200 W constantes y excluyó precalentamiento; no representa consumo medido de KE. | [E10](../fuentes.md#e10) |
| EFI-010 | Cambiar boquilla para reforzar una pieza | Comparar espesor de pared, masa y tiempo, no solo diámetro: un ensayo PLA halló cargas similares con pared equivalente. Validar geometría y caudal. | [E12](../fuentes.md#e12) |
| EFI-011 | Aumentas relleno buscando eficiencia | Comparar resistencia absoluta y por masa: más relleno puede aumentar la primera y reducir la segunda. Validar geometría y carga, no elegir un porcentaje universal. | [E35](../fuentes.md#e35) |

## Ensayar menos, aprender más

- Encaje/inserto: [probeta con orientación y material finales](diseno-funcional.md), DIS-002; no imprimir la carcasa entera para comprobar un agujero.
- Refuerzo: [modificador local](preparacion.md), PRE-003; comparar masa/tiempo además de porcentaje en SOP-029.
- Distribución: [objetos independientes y clearance](preparacion.md), PRE-002/005/006; no llenar la cama sacrificando seguridad de trayectoria.
- Superficies: [calidad](calidad.md); gastar tiempo extra solo donde el acabado lo requiera.
- Reproducibilidad: [perfiles y proyectos](perfiles-archivos.md); conservar el 3MF y anotar qué única variable cambió.
