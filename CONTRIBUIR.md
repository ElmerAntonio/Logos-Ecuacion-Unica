# Cómo contribuir

El proyecto es de uso libre y acepta aportes. **Nada entra sin la aprobación del dueño.**

1. Abra un *issue* con la plantilla «Objeción de árbitro»: qué afirmación objeta y en qué nivel (N1-N5).
2. Para proponer un cambio, haga una copia (*fork*), trabaje en una rama y abra un *pull request*.
3. GitHub ejecuta automáticamente: revisión de seguridad, codificación, auditoría de dependencias, CodeQL y las 201 pruebas.
4. Toda afirmación calculable necesita una `prueba(...)`; toda afirmación citada, un `dato(...)` con su fuente (ISO 690).
5. No edite versiones anteriores de `predicciones_registradas.json`: cree una versión nueva que cite la huella de la anterior.
6. Escriba en español (UTF-8, NFC). Los resúmenes para revistas internacionales van en inglés.

## Qué se rechaza siempre

- Ejecutables, librerías compiladas, macros de Office o archivos de más de 5 MB.
- Código que use `eval`, `exec`, `pickle`, `os.system` o `shell=True` sin justificación revisada.
- Dependencias nuevas sin versión fijada o con licencia incompatible.
- Cambios en `.github/` o `herramientas/` sin explicación detallada.
- Claves, tokens o datos personales.

Las vulnerabilidades se reportan en privado (ver `SECURITY.md`). Las objeciones científicas se agradecen: varias correcciones vinieron de críticos.
