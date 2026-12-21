# Agentes que trabajan en el repositorio

| Agente | Qué hace | Costo con GitHub gratis | Estado |
|---|---|---|---|
| **Pruebas automáticas** (Actions) | Ejecuta las 205 pruebas, seguridad y codificación en cada cambio | Gratis en repositorio público | Activo |
| **CodeQL** | Busca fallos de seguridad en Python y C | Gratis en repositorio público | Activo |
| **Dependabot** | Propone actualizar dependencias y acciones cada semana | Gratis | Activo |
| **Agente Claude** (`.github/workflows/claude.yml`) | Al escribir `@claude` en un issue o PR, lee el repositorio, programa, ejecuta las pruebas y propone un pull request | Usa tu suscripción de Claude (Pro o superior), sin costo extra de GitHub | Falta el secreto |
| **Codex (OpenAI)** | Programador y auditor dentro del repositorio: ejecuta las pruebas y propone pull requests | Según el plan de ChatGPT | Conectado por el dueño; sigue `AGENTS.md` |
| **Gemini y ChatGPT (chat)** | Árbitros que no entran al repositorio: reciben `docs/revision/PAQUETE_REVISION.md` | Plan gratuito o el que tenga el dueño | Se genera con `python herramientas/paquete_revision.py` |
| **Copilot cloud agent** | Se le asigna un issue y propone un pull request | Requiere Copilot Pro; los docentes verificados pueden tenerlo gratis con GitHub Education | Opcional |
| **graphify** (`requirements-dev.txt`) | Mapa del código en nodos: funciones, secciones y enlaces; se consulta en vez de leer carpetas | Gratis, local (el código no sale de la máquina) | Activo: `graphify-out/` |
| **Tarea diaria de Claude** (19:47, Panamá) | Busca artículos nuevos y propone objeciones | Incluida en tu cuenta de Claude | Activa |

## Activar el agente Claude (una sola vez)

1. En una computadora con Claude Code instalado, ejecuta `claude setup-token` y copia el token.
2. En GitHub: *Settings → Secrets and variables → Actions → New repository secret*. Nombre: `CLAUDE_CODE_OAUTH_TOKEN`; valor: el token.
3. Prueba: abre un issue que diga «@claude revisa la sección AG del verificador y explica cada prueba».

## Reglas de seguridad del agente

- Solo responde al dueño (`author_association == OWNER`); los comentarios de otras personas no lo activan.
- Sigue `CLAUDE.md`: trabaja en rama, ejecuta las pruebas y nunca toca ajustes de seguridad sin orden expresa.
- La regla de rama de `main` exige pull request y pruebas en verde, así que el agente no puede saltarse la revisión.
