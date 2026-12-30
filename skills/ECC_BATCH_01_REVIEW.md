# ECC — Revisión por lotes 01

- Fuente: `affaan-m/ecc`, rama `main`.
- Corte del árbol: `b5aa19e15c8fd370319ea22f8d1104d42aa0af34`.
- Lote: 20 skills canónicas de la categoría de agentes/orquestación, más contexto.
- Método: descarga íntegra de cada `SKILL.md`; extracción de frontmatter, descripción, herramientas declaradas, estructura y señales de dependencias/efectos. Esta es una **clasificación técnica inicial**, no una ejecución ni una certificación de seguridad.
- Ningún archivo de ECC fue ejecutado. Ninguna skill se instaló. Ningún proyecto externo fue modificado.

## Resultados

| Skill | Decisión inicial | Destino probable | Motivo / cautela |
|---|---|---|---|
| agent-architecture-audit | ADAPTAR | Auditor automático | Diagnóstico por capas, fallos de memoria/herramientas/transporte y formato de informe. Depende de lectura de código/logs; eliminar comandos específicos del host y convertir hallazgos en reglas verificables. |
| agent-eval | COMBINAR | Comparador de IAs | Métricas reproducibles de pass rate, coste, tiempo y consistencia. Su CLI/ejecución de agentes no se debe importar sin aislamiento; reutilizar el esquema de evaluación. |
| agent-harness-construction | ADAPTAR | Biblioteca ECC / arquitectura | Buenas reglas para herramientas tipadas, observaciones y recuperación. Las referencias recientes a work-items ECC requieren separar lo portable de lo propio del harness. |
| agent-security-hardening | COMBINAR | Auditor automático + skill Security Review | Controles concretos en límites de confianza, filesystem, credenciales y validación en el punto de acción. Revisar ejemplos de comandos antes de adaptar; nunca ejecutar automáticamente. |
| agent-self-evaluation | ADAPTAR | Comparador / verificador | Rúbrica de cinco ejes y exigencia de evidencia. No usar autoevaluación del mismo agente como prueba independiente. |
| agentic-engineering | ADAPTAR | Biblioteca ECC | Descomposición, eval-first y disciplina de coste. Mantener decisiones de enrutamiento bajo política explícita; evitar acoplamiento a proveedores. |
| autonomous-agent-harness | DESCARTAR como paquete / EXTRAER ideas | Ninguno como instalación | Está diseñado explícitamente alrededor de Claude Code, cron, dispatch, MCP y memoria. Sus capacidades no se trasladan a ChatGPT por copiar el texto y pueden implicar autonomía/efectos remotos. |
| autonomous-loops | DESCARTAR como skill activa / conservar referencia | Ninguno | El propio documento indica que se conserva por compatibilidad y que la guía actual es continuous-agent-loop. Contiene ejemplos shell específicos. |
| benchmark-optimization-loop | REVISAR después | Comparador / auditor | Puede aportar método de baseline y promoción, pero requiere inspección adicional de requisitos y control de efectos antes de adaptar. |
| continuous-agent-loop | REUTILIZAR como referencia breve | Biblioteca ECC | Es pequeño y portable en apariencia; gates de calidad y recuperación. Verificar que las reglas se concreten en pruebas antes de adoptarlo. |
| council | ADAPTAR | Comparador de IAs | Estructura desacuerdo y síntesis entre voces. La cantidad fija de voces no debe convertirse en voto mayoritario; preservar evaluación por evidencia. |
| council-multi-model | ADAPTAR con restricciones | Comparador de IAs | Exige consentimiento antes de enviar síntesis a un proveedor externo y declara ausencias. Adaptar para consentimiento por proyecto, minimización de datos y no asumir que el adaptador existe. |
| eval-harness | COMBINAR | Comparador + auditor | Evals de capacidad/regresión y jueces deterministas/modelados/humanos. Preferir pruebas deterministas; el juez LLM nunca basta por sí solo. |
| git-workflow | REUTILIZAR selectivamente | Biblioteca ECC | Buenas prácticas de ramas e historial. No ejecutar comandos Git ni reescribir historial sin autorización y evidencia del estado actual. |
| loop-design-check | ADAPTAR | Auditor automático | Objetivos decidibles, límites contra bucles infinitos y etapas de automatización gradual. Útil como regla de revisión; no autoriza ejecución autónoma. |
| operator-approval-loop | ADAPTAR con cautela | Biblioteca / Kernel Universalis (referencia) | Modelo de aprobación humana y hash de borrador útil. Su dominio de mensajería saliente no es general; no importar autoaprobación temporal. |
| plan-orchestrate | ADAPTAR | Biblioteca ECC | Decomposición y propagación de alcance. Es generativa y declara no ejecutar comandos; mantener esa separación. |
| team-agent-orchestration | ADAPTAR | Biblioteca ECC / PORTING AI Network | Work items, propietarios, aislamiento de ramas y gates de merge. No asumir que la skill proporciona un backend Kanban o control real de agentes. |
| verification-loop | COMBINAR y REDISEÑAR | Auditor automático | Buenas fases build/types/lint/tests/security/diff y reporte por estado. Contiene un bloque shell extenso y específico; no copiar/ejecutar sin revisión. |
| context-budget | REUTILIZAR parcialmente | Biblioteca ECC | Buena separación entre medición nativa y estimación estática; no afirmar que una skill puede leer el contexto interno de otro proveedor. |

## Hallazgos transversales

1. **Dependencia de host:** varias skills nombran comandos, herramientas o capacidades concretas de Claude Code/Codex. El texto de una skill no concede esas capacidades a ChatGPT ni a otro agente.
2. **Riesgo de ejecución:** declarar `Bash`, `Write`, `Edit`, cron, MCP o comandos Git en un documento no es una autorización. Cualquier adaptación debe separar recomendaciones de acciones y conservar aprobación explícita.
3. **Solapamientos útiles:** `agent-eval` + `eval-harness` convergen en evaluación reproducible; `agent-architecture-audit` + `agent-security-hardening` + `verification-loop` aportan material al auditor; `council` + `council-multi-model` aportan al comparador.
4. **Evidencia:** resultados del mismo agente no constituyen validación independiente. Deben priorizarse pruebas reproducibles, hashes/commits, salidas de herramientas y revisiones separadas.
5. **No adoptar autonomía por defecto:** los patrones de loops se traducirán a controles y gates, no a ejecución continua o remota automática.

## Propuesta de prioridad del siguiente lote

- Profundizar las skills de evaluación/comparación y auditoría que ya muestran alto valor.
- Revisar luego skills de pruebas, seguridad y búsqueda de repositorios.
- Mantener fuera de la biblioteca activa las skills específicas de harness o proveedor, salvo que se cree un adaptador real y probado.

## Estado verificable

- 20 archivos fuente descargados íntegramente desde el repositorio ECC.
- 20 SHA de blobs registrados durante la inspección en el registro de trabajo.
- 0 skills instaladas o ejecutadas.
- 0 pruebas funcionales de estas adaptaciones realizadas.
- Estado del lote: **TRIAGE INICIAL COMPLETADO; ADAPTACIONES Y PRUEBAS PENDIENTES**.
