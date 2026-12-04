# Contrato de datos v1

[Índice](README.md) · [Plan](plan-investigacion.md)

Los tres archivos de `datos` son JSONL UTF-8: un objeto por línea, `version_esquema: 1` e IDs únicos por archivo. `null` significa dato desconocido o no extraído; no equivale a cero ni prueba que el dato no exista. Las listas vacías son listas conocidas sin elementos.

| Archivo | Campos principales |
| --- | --- |
| `fuentes.jsonl` | `id`, `titulo`, `url`, `nota`, `fechas_consulta`, `fecha_publicacion`, `revision`, `formato`, `derivadas_de`, `intereses`. La nota conserva el contexto heredado; consultar el original antes de atribuir un dato no estructurado. |
| `evidencias.jsonl` | `id`, `fuentes` (IDs), `tipo`, `estado`, `localizador`, `afirmacion`, `condiciones`, `mediciones`, `limites`, `discrepancias`. Cada medición nueva debe contener valor, unidad, método y condiciones disponibles; identificar si es observación, especificación o recomendación. |
| `fichas.jsonl` | `id`, `documento`, `condicion`, `accion`, `grado_heredado`, `estado`, `evidencias` (IDs), `aplicabilidad`, `sucesor`. Aplicabilidad nueva: concretar máquina, revisión, versión, producto y componentes pertinentes cuando se conozcan. |

Las 115 evidencias de tipo `referencia_heredada` representan **enlaces bibliográficos**, no afirmaciones extraídas ni ensayos nuevos: sus datos de resultado son `null`. Comparten la misma referencia si varias fichas citan la misma fuente; para un hallazgo concreto se añadirá otra evidencia con su localizador y condiciones. `aceptada` en una referencia heredada solo significa que se conservó la cita, no que se haya vuelto a verificar la afirmación.

Estados de evidencia: `aceptada`, `provisional`, `contradicha`, `retirada`; conservar las discrepancias sin promediar ni convertir una hipótesis en un hecho. Una ficha vigente solo enlaza evidencias aceptadas; los conflictos y pendientes pueden conservarse en datos y enlazarse desde los documentos editoriales. La ficha vigente usa `aceptada`; una ficha `retirada` mantiene su ID y su sucesor vigente. `ACC-002` no se reutiliza. `grado_heredado` conserva D/C del Markdown original; C es contraste documental, no una prueba física, y el generador no lo asigna automáticamente. Los pendientes P siguen en el documento editorial.

## Edición y vistas

Las filas y entradas bibliográficas **no se editan en los Markdown generados**: se editan los JSONL. `plantillas` conserva el texto editorial, las secciones y el orden mediante marcadores `{{FICHA:ID}}` y `{{FUENTE:ID}}`, uno por registro vigente. Al añadir o mover una ficha/fuente, colocar su marcador en la plantilla correspondiente; el campo `documento` de la ficha debe coincidir. Las fichas retiradas no llevan marcador.

Tras editar, desde la raíz:

```powershell
python .\docs\investigacion-3d\herramientas\biblioteca.py generar
python .\docs\investigacion-3d\herramientas\biblioteca.py verificar
& '.\docs\investigacion-3d\herramientas\validar-biblioteca.ps1'
python -m unittest discover -s tests -p test_investigacion.py -v
```

`generar` comprueba IDs, relaciones y marcadores antes de escribir; `verificar` detecta vistas que no corresponden a los datos. El validador PowerShell comprueba también enlaces locales y límite de palabras. Estas comprobaciones no sustituyen la revisión humana de veracidad, contradicciones, unidades o independencia de fuentes.

El comando `inicializar` solo sirve para migrar la base histórica y se niega a sobrescribir datos o plantillas existentes. La migración comprobó la igualdad de las 14 vistas normalizando finales de línea; no se reescribieron los Markdown originales.
