# Auditor automático de código — prototipo 0.1.0

Primer motor funcional de análisis estático, de solo lectura y sin dependencias externas. Utiliza únicamente la biblioteca estándar de Python.

## Ejecutar

```bash
python -m auditor.code_auditor RUTA_DEL_PROYECTO
```

Guardar el informe JSON fuera del proyecto auditado:

```bash
python -m auditor.code_auditor RUTA_DEL_PROYECTO --output ./reports/audit.json
```

Códigos de salida: `0` = ninguna regla activada; `1` = se encontraron señales; `2` = error de uso/lectura. `0` no significa que el proyecto sea seguro.

## Controles incluidos

- Material de clave privada (SEC001).
- Patrón común de identificador de clave cloud (SEC002).
- Asignación que parece contener credenciales (SEC003).
- `eval` / `exec` (CODE001).
- `subprocess` con `shell=True` (CODE002).
- `os.system` (CODE003).
- Desactivación de verificación TLS (SEC004).

Los hallazgos son heurísticos y no prueban explotabilidad. Los valores coincidentes nunca se incluyen en el informe. El escáner no ejecuta código, pruebas, comandos del proyecto ni solicitudes de red; tampoco instala paquetes ni modifica archivos de entrada.

## Límites conocidos

- Solo extensiones de texto enumeradas en el código.
- Omite enlaces simbólicos, directorios excluidos y archivos mayores de 1 MB.
- El análisis de `subprocess(..., shell=True)` es aproximado y puede no detectar construcciones complejas.
- No sustituye análisis de dependencias, análisis dinámico, revisión humana ni pruebas de seguridad.

## Pruebas

Desde la raíz del repositorio:

```bash
python -m unittest discover -s tests -v
```
