# Comparador de respuestas entre IAs — prototipo 0.1.0

Motor determinista para comparar afirmaciones que ya fueron estructuradas por una persona o por un proceso externo.

## Qué hace
- Agrupa temas por coincidencia textual normalizada.
- Compara posturas explícitas: `supports`, `opposes`, `uncertain`, `neutral`.
- Distingue desacuerdo directo de diferencia de postura.
- Registra si cada afirmación aporta evidencia.
- No declara qué IA tiene razón ni valida fuentes.

## Límites
No contacta modelos, no usa Internet y no interpreta semánticamente respuestas libres. La coincidencia de tema es textual. Una diferencia no demuestra por sí sola una contradicción factual.

## Pruebas
Desde la raíz del repositorio: `python -m unittest discover -s tests -v`.
