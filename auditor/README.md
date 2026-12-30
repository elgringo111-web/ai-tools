# Auditor automático de código

Estado: diseño inicial; todavía no hay motor de auditoría implementado.

## Primera versión prevista

Modo de solo lectura para:
- inventariar archivos de un proyecto seleccionado;
- detectar problemas reproducibles con herramientas disponibles;
- ejecutar pruebas solo bajo configuración explícita;
- producir informe estructurado con severidad, evidencia, ubicación y recomendación.

## Salvaguardas

- No reescribir, borrar ni formatear archivos.
- No instalar dependencias automáticamente.
- No ejecutar scripts arbitrarios descubiertos en el proyecto.
- Separar errores confirmados de sospechas heurísticas.
