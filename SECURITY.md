# Política de seguridad

## Cómo reportar una vulnerabilidad

**No abra un issue público.** Use el reporte privado de GitHub: pestaña *Security* → *Report a vulnerability*.
Se responde en un plazo de 7 días y se publica un aviso cuando la corrección esté lista
(proceso según ISO/IEC 29147:2018 y ISO/IEC 30111:2019).

## Versiones con soporte

Solo la rama `main` y la última versión etiquetada reciben correcciones.

## Qué protege este repositorio

| Riesgo | Protección | Dónde |
|---|---|---|
| Código malicioso en una contribución | Revisión obligatoria del dueño (`CODEOWNERS`); bloqueo de ejecutables, macros y binarios; aviso de `eval`, `exec`, `pickle`, `os.system` | `herramientas/revisar_seguridad.py` |
| Contribuciones que roban secretos | Las pruebas de PR de terceros corren con `pull_request` (sin secretos y solo lectura), nunca con `pull_request_target` | `.github/workflows/` |
| Acciones de GitHub comprometidas | Acciones fijadas por SHA de commit; credenciales no persistentes | `.github/workflows/` |
| Dependencias con vulnerabilidades | Versiones fijadas; `pip-audit` en cada cambio; Dependabot semanal; revisión de dependencias en cada PR | `requirements.txt`, `.github/dependabot.yml` |
| Fallos de programación | CodeQL para Python y C cada semana y en cada PR | `.github/workflows/codeql.yml` |
| Claves o tokens subidos por error | Búsqueda de formatos de clave en CI; escaneo de secretos de GitHub con bloqueo al subir | CI + ajustes del repositorio |
| Cambio silencioso de predicciones | Cadena de huellas SHA-256 comprobada en cada cambio | `herramientas/cadena_predicciones.py` |
| Origen del software | Inventario SPDX (ISO/IEC 5962) generado en cada ejecución | `herramientas/generar_sbom.py` |
