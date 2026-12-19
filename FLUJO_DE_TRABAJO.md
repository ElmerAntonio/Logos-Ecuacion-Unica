# Flujo de trabajo

Una sola regla: **nada se sobrescribe; todo se edita y queda en el historial.**

```
Ronda de árbitros: Codex (dentro del repositorio); Gemini y ChatGPT (con docs/revision/PAQUETE_REVISION.md); la tarea diaria
        │
        ▼
1. Issue  ── una por objeción, con la plantilla «Objeción de árbitro»
        │
        ▼
2. Rama   ── ronda-N  (ej.: ronda-5)
        │
        ▼
3. Cambios ── código + prueba nueva en el verificador + nota en docs/rondas/ronda-N.md
        │
        ▼
4. Pull request ── GitHub ejecuta todas las pruebas; si una falla, no se une
        │
        ▼
5. Unir a main y etiquetar ── juicio-N  (un «nodo» fijo al que siempre se puede volver)
```

## Reglas sencillas

1. **Cada objeción aceptada produce una prueba.** Si no se puede calcular, se registra como `dato(...)` con su fuente.
2. **Los errores propios se dejan a la vista.** La prueba nueva dice «Error propio corregido» y la versión errónea queda en el historial.
3. **Las predicciones no se editan: se versionan.** Una versión nueva cita la huella SHA-256 de la anterior; GitHub comprueba la cadena.
4. **La fe se declara, no se esconde.** Todo axioma N5 lleva su nombre bíblico y pasa la prueba de Beth.
5. **Una etiqueta por juicio.** `git checkout juicio-7` devuelve el estudio exactamente como estaba.

## Quién hace qué

| Paso | Antonio | Claude | Tarea diaria (19:47 Panamá) |
|---|---|---|---|
| Traer respuestas de ChatGPT y Gemini | ✔ | | |
| Abrir issues y rama | | ✔ | propone |
| Programar y probar | | ✔ | |
| Revisar el pull request y aprobar | ✔ | | |
| Buscar artículos nuevos | | | ✔ |
