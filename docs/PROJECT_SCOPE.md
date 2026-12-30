# AI-TOOLS — Alcance experimental

## Objetivo

Desarrollar tres herramientas independientes y reutilizables, con prototipos verificables:

1. Biblioteca de Skills ECC adaptada.
2. Auditor automático de código.
3. Comparador de respuestas entre IAs.

## Reglas obligatorias

- Preservar los repositorios y archivos originales.
- Trabajar en este repositorio y en ramas experimentales.
- No ejecutar cambios sobre proyectos externos sin autorización explícita.
- Cada hallazgo debe distinguir evidencia, hipótesis y recomendación.
- Registrar versiones, entradas, salidas y resultados de pruebas.
- Reutilizar componentes existentes cuando sea razonable.
- No copiar todas las skills ECC indiscriminadamente: seleccionar y adaptar según utilidad, licencia, dependencias y compatibilidad.
- Ningún prototipo se considera listo para uso general hasta superar pruebas reproducibles.

## Límites iniciales de seguridad

- El auditor comienza en modo de solo lectura.
- El comparador analiza respuestas proporcionadas; no contacta modelos por su cuenta en esta primera fase.
- La biblioteca de skills contiene documentación e instrucciones revisadas; no instala hooks, comandos ni herramientas ejecutables automáticamente.
- No se permiten escrituras, ejecuciones ni conexiones externas implícitas.

## Criterio de progreso

Un avance solo se registra como completado cuando existe un artefacto verificable y, cuando corresponda, pruebas ejecutadas con resultados guardados.
