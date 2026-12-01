# Pyrint3D

Aplicación personal para registrar impresiones 3D, aprender de los resultados y
recibir ayuda para diagnosticar problemas. La idea es complementar Orca Slicer y
las demás herramientas, no sustituirlas.

## Objetivo

Centralizar el contexto de cada impresión —archivos, impresora, material,
ajustes, fotos y evaluación— para poder comparar intentos y decidir qué probar
después. El registro debe ser rápido y las recomendaciones deben explicar sus
motivos, su incertidumbre y cómo comprobar si han funcionado.

## Flujo principal

1. Crear un proyecto para una pieza o modelo.
2. Registrar cada intento con sus archivos, configuración y material.
3. Añadir fotos y una evaluación, tanto si salió bien como si hubo problemas.
4. Comparar intentos y cambios.
5. Si algo falla, recibir hipótesis y una prueba siguiente; registrar el resultado.

## Alcance inicial propuesto

- Fichas de proyectos e intentos de impresión.
- Registro de impresora, filamento, ajustes y archivos asociados.
- Evaluación mediante notas, fotos y etiquetas de problemas.
- Comparación entre intentos.
- Asistente de diagnóstico que use el contexto disponible y el historial.
- Registro de recomendaciones probadas y sus resultados.

Al principio, la personalización se basará en el historial y en reglas o
conocimiento de diagnóstico; no se presupone entrenar una IA propia.

## Principios

- Conservar los archivos originales y no modificar perfiles o G-code por cuenta
  propia.
- No presentar una hipótesis como una solución garantizada.
- Favorecer pruebas sencillas que permitan entender qué cambio produjo el
  resultado.
- Mantener bajo el esfuerzo necesario para registrar una impresión.
- Diseñar alrededor del flujo actual con Orca Slicer; importar automáticamente
  datos se investigará según los formatos disponibles.

## Fuera del primer alcance

- Controlar la impresora o cambiar sus ajustes automáticamente.
- Vigilancia mediante cámara.
- Integración profunda con Blender.
- Aprendizaje automático propio.

## Decisiones pendientes

- Aplicación de escritorio o web.
- Almacenamiento local o sincronizado.
- Tecnología y formato de base de datos.
- Qué metadatos pueden importarse de proyectos 3MF y G-code.
- Cómo adjuntar y respaldar modelos, fotos y otros archivos grandes.

Estas decisiones se tomarán después de concretar los casos de uso y los
requisitos de la primera versión.
