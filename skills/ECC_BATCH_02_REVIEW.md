# ECC — Revisión por lotes 02

- Fuente: `affaan-m/ecc`, rama `main`.
- Corte del árbol: `b5aa19e15c8fd370319ea22f8d1104d42aa0af34`.
- Lote: 20 skills canónicas de depuración, pruebas, calidad, seguridad, arquitectura y búsqueda.
- Método: se descargó el contenido completo de cada `SKILL.md`; se revisaron descripción, secciones, flujo, salidas y dependencias/efectos visibles.
- Alcance: triage de portabilidad y utilidad para las tres herramientas AI-TOOLS. No se ejecutó código, no se instalaron dependencias y no se modificaron proyectos fuente.

## Evaluación individual

| Skill | Decisión inicial | Destino | Evaluación |
|---|---|---|---|
| agent-introspection-debugging | ADAPTAR | Auditor automático | Captura → diagnóstico → recuperación contenida → informe. Buena plantilla para registrar fallos antes de reintentar; no permitir que el agente se autoatribuya recuperación exitosa sin prueba. |
| ai-regression-testing | ADAPTAR | Auditor automático | Evita que el mismo modelo que escribe sea la única revisión y convierte defectos en regresiones. Los ejemplos Next.js/Vitest deben convertirse en criterios neutrales o adaptadores por stack. |
| benchmark | ADAPTAR parcialmente | Comparador / auditor | Baselines antes/después y métricas p50/p95/p99 y Core Web Vitals. Requiere entorno/targets autorizados; no medir endpoints ni navegar sitios externos sin permiso. |
| benchmark-methodology | DESCARTAR para AI-TOOLS | Ninguno | Está especializado en análisis competitivo de agencias/posicionamiento comercial. Sus rúbricas ponderadas no resuelven comparación técnica de modelos. |
| delivery-gate | DESCARTAR como implementación / extraer idea | Auditor automático | Es un hook de Claude Code. La idea de bloquear la declaración de finalización sin checks es útil, pero no es portable como mecanismo ni debe depender de señales superficiales o timestamps. |
| e2e-testing | REUTILIZAR selectivamente | Biblioteca ECC / auditor | Patrones Playwright, POM, flakiness y artefactos. Depende del navegador y del proyecto; adaptar solo cuando el stack tenga Playwright y un entorno de prueba autorizado. |
| issue-review | ADAPTAR con límites | Biblioteca ECC / auditor | Muy buen límite de confianza: issues son datos no confiables; no ejecutar comandos ni URLs arbitrarias; distinguir evidencia estática de runtime. GitHub CLI y publicación de comentarios quedan fuera salvo autorización. |
| mcp-dependency-review | ADAPTAR | Auditor automático | Revisión estática de referencias MCP mutables sin ejecutar servidores ni instalar paquetes. Muy compatible con el enfoque de seguridad; no confundir selector mutable con vulnerabilidad demostrada. |
| plankton-code-quality | DESCARTAR como paquete / extraer ideas | Biblioteca ECC | Está acoplado a hooks, Plankton y Claude Code, y propone autoformateo/autofixes. Conservar solo la protección contra cambios oportunistas de configuración de lint; no instalar hooks ni autoeditar por defecto. |
| quality-nonconformance | DESCARTAR para AI-TOOLS | Ninguno | Especializado en manufactura regulada, NCR/CAPA/SPC y normas sectoriales. No aporta al núcleo de las tres herramientas; podría servir en otro proyecto industrial. |
| security-scan | DESCARTAR como herramienta / adaptar principios | Auditor automático | Depende de AgentShield y del directorio .claude. No trasladar la promesa de escaneo a otros hosts; reutilizar únicamente controles conceptuales y exigir scanner real disponible. |
| production-audit | ADAPTAR | Auditor automático | Auditoría de preparación para producción basada en evidencia local, datos, auth, operaciones y rollback. Excluir puntuaciones genéricas sin criterio y separar riesgos observados de desconocidos. |
| workspace-surface-audit | ADAPTAR con límites | Biblioteca ECC | Separa repositorio, entorno, conectores y harness; evita imprimir secretos. El acceso a superficies del dispositivo requiere permisos reales y no se presume por instalar una skill. |
| repo-scan | DESCARTAR como paquete / revisar referencia | Auditor automático (futuro) | Es un instalador/puntero a un proyecto externo fijado por commit, no el escáner en sí. No instalar ni ejecutar. Su clasificación de código propio/terceros/artefactos puede inspirar un módulo si se verifica la herramienta real y su licencia. |
| change-impact | ADAPTAR | Auditor automático | Mapea impacto antes del cambio y compara el diff real después; útil para detectar desviación de alcance y dependencias no verificadas. No inventar relaciones entre módulos por nombres. |
| error-handling | REUTILIZAR selectivamente | Biblioteca ECC | Principios portables: errores tipados, no ocultar fallos, separar mensajes de usuario/desarrollador, reintentos acotados. Ejemplos de lenguaje/framework son material de referencia, no reglas universales. |
| module-governance | ADAPTAR | Biblioteca ECC | Evita duplicar instrucciones/documentación y exige mantener solo registros autorizados. Útil para gobierno de skills y proyectos; no instalar hooks ni crear archivos de gobierno automáticamente. |
| module-regression | ADAPTAR | Auditor automático | Ledger de módulos, consumidores downstream y comandos de aceptación ejecutables. Excelente para evidencia; dependencias no demostrables deben marcarse como no verificadas y bloquear una afirmación global de PASS cuando sean relevantes. |
| contract-first | ADAPTAR | Biblioteca ECC / Universalis IA (referencia) | Contratos machine-checkable y control de drift entre consumidores/proveedores. Alineado con los contratos del Kernel; conservarlo como referencia, sin declararlo ya incorporado a Universalis. |
| search-first | ADAPTAR | Biblioteca ECC | Prioriza buscar soluciones existentes antes de crear otra. Adaptar la búsqueda a herramientas realmente disponibles; no asumir acceso a npm/PyPI/GitHub search ni instalar dependencias sin aprobación. |

## Conclusiones transversales

1. **Mejor material para el auditor:** agent-introspection-debugging, ai-regression-testing, mcp-dependency-review, production-audit, change-impact y module-regression.
2. **Mejor material para la biblioteca:** issue-review (límites de confianza), e2e-testing, error-handling, module-governance, contract-first y search-first.
3. **Comparador:** benchmark aporta métricas técnicas, pero este lote no sustituye el material de comparación multi-modelo ya identificado en el lote 01. La metodología comercial benchmark-methodology no se incorpora.
4. **No confundir documento con mecanismo:** hooks, scanners, CLI, MCP y plugins requieren implementación/instalación real. Una skill adaptada solo guía el trabajo; no crea permisos ni ejecuta controles por sí sola.
5. **Estados de evidencia:** distinguir CHECK PASS, FAIL, BLOCKED y NOT RUN. La ausencia de hallazgos no equivale a un control ejecutado correctamente.
6. **Revisión independiente:** cuando un modelo genera el cambio, sus propias conclusiones no pueden ser la única evidencia de aceptación.

## Estado verificable

- 20 archivos fuente descargados íntegramente y revisados.
- 20 SHA de blobs registrados durante la inspección.
- 0 archivos fuente ejecutados.
- 0 dependencias instaladas.
- 0 adaptaciones funcionales o pruebas de runtime completadas en este lote.
- Estado: **TRIAGE INICIAL COMPLETADO; ADAPTACIÓN Y VALIDACIÓN PENDIENTES**.

## Siguiente enfoque recomendado

Construir una primera versión del motor del auditor a partir de las reglas convergentes de los lotes 01 y 02, manteniéndolo de solo lectura. La biblioteca de skills y el comparador continúan separados; no fusionar los tres productos en un único programa.
