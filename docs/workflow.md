# Flujo de trabajo de la aplicación

El proceso forma un ciclo: **registrar → imprimir → evaluar → comparar →
decidir qué probar → volver a imprimir**.

```mermaid
flowchart TD
    A["Abrir proyecto"] --> B["Registrar intento"]
    B --> C["Imprimir"]
    C --> D["Evaluar y comparar"]
    D --> E{"¿Satisfactorio?"}
    E -- Sí --> F["Conservar resultado"]
    E -- No --> G["Diagnosticar y elegir prueba"]
    G -- "Nuevo intento" --> B
```

El diagrama resume el ciclo; estos pasos detallan qué ocurre en cada fase:

1. **Crear o abrir un proyecto.** Cada proyecto agrupa los intentos de una pieza.
2. **Registrar un intento.** Asociar la impresora, el material, los ajustes y
   los archivos disponibles.
3. **Realizar la impresión.** Preparar la impresión con el slicer habitual.
4. **Evaluar el resultado.** Guardar una valoración, notas, fotos y cualquier
   problema observado.
5. **Consultar y comparar.** Revisar el historial y comparar intentos para
   identificar cambios y resultados.
6. **Decidir cómo continuar:**
   - Si el resultado es satisfactorio, conservarlo en el historial y marcarlo
     como referencia si resulta útil.
   - Si hay problemas, completar los datos que falten y revisar las hipótesis
     y posibles causas propuestas por el asistente.
7. **Probar de nuevo si es necesario.** Elegir una prueba, anotar qué se
   cambiará y por qué, aplicar el cambio en el slicer y registrar un nuevo
   intento. Después, volver a evaluar y comparar.

La aplicación recomienda y registra; la persona decide qué cambiar. Las
recomendaciones deben explicar el motivo, la incertidumbre y cómo comprobar el
resultado. Conviene cambiar pocas variables cada vez para facilitar la
comparación.
