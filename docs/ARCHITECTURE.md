# Arquitectura inicial

Los tres prototipos comparten convenciones de evidencia y pruebas, pero mantienen límites funcionales separados.

## Componentes

- `skills/`: catálogo de skills seleccionadas, adaptaciones, metadatos, licencias y pruebas de instrucciones.
- `auditor/`: análisis estático y ejecución controlada de verificaciones; salida estructurada con evidencias.
- `ai-comparator/`: normalización, comparación y detección de discrepancias entre respuestas.
- `tests/`: pruebas unitarias y de integración.
- `docs/`: decisiones, límites, metodología y evidencias.

## Flujo de evidencia

Cada resultado debe identificar:
- herramienta y versión;
- entrada o hash de entrada cuando corresponda;
- método aplicado;
- hallazgo;
- evidencia reproducible;
- nivel de confianza o limitaciones;
- fecha de ejecución.

## Restricciones

Los componentes no se otorgan permisos entre sí. El auditor no modifica el código auditado. El comparador no convierte consenso en verdad: las conclusiones deben apoyarse en evidencias. Las skills documentan flujos, pero no amplían permisos del entorno anfitrión.
