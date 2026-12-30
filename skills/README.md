# Biblioteca de Skills ECC adaptada

Estado: inventario inicial completado; adaptación y validación progresivas por lotes.

## Fuente e inventario

- Fuente: [Everything Claude Code (ECC)](https://github.com/affaan-m/ecc).
- Corte inventariado: `b5aa19e15c8f`.
- Skills canónicas encontradas en `skills/<nombre>/SKILL.md`: **329**.
- Las copias por host y traducciones no se contarán como skills adicionales.
- Inventario y clasificación preliminar: [ECC_INVENTORY.md](ECC_INVENTORY.md).

## Estrategia por lotes

1. Inventariar y clasificar por función y dependencias.
2. Reutilizar sin cambios las skills portables y seguras cuando proceda.
3. Adaptar por lotes las que dependan de Claude Code, herramientas concretas, hooks o permisos especiales.
4. Combinar duplicados y separar variantes específicas de plataforma.
5. Excluir contenido innecesario, redundante, inseguro o ajeno a los objetivos.
6. Ejecutar validaciones automáticas y pruebas representativas con agentes antes de declarar compatibilidad.

## Decisiones por skill

Cada elemento se marcará como: `reuse`, `adapt`, `merge` o `exclude`, con fuente, licencia, host, dependencias, riesgos y evidencia de validación.

## Skills ya adaptadas (aún sin pruebas con agentes reales)

- TDD Workflow 0.1.0 — `skills/development/tdd-workflow/SKILL.md`.
- Security Review 0.1.0 — `skills/security/security-review/SKILL.md`.
- Code Review 0.1.0 — `skills/development/code-review/SKILL.md`.

No se copiarán hooks, comandos ejecutables ni configuraciones de agentes sin auditoría específica. La adaptación no concede permisos de ejecución.
