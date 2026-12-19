# Conectores y servicios

| Servicio | Para qué | Estado |
|---|---|---|
| **GitHub** (cuenta gratuita, repositorio público) | Alojamiento, historial, Actions, CodeQL, Dependabot y escaneo de secretos, todo sin costo | Conectado; Claude sube cambios a `main` |
| **GitHub Actions** | Ejecutar las 201 pruebas y la revisión de codificación en cada cambio | Listo (`.github/workflows/verificar.yml`) |
| **Zenodo** | DOI permanente y archivado de cada versión publicada (cita académica) | Opcional: conectar la cuenta de GitHub en zenodo.org y activar este repositorio; cada *release* recibe un DOI |
| **OSF** (Open Science Framework) | Preregistro formal de las predicciones | Opcional |
| **Tarea diaria de Claude** (19:47, Panamá) | Buscar artículos nuevos y proponer objeciones | Activa; propone, no edita |
| **ChatGPT y Gemini** | Árbitros externos por rondas | Manual: Antonio copia las respuestas; Claude las convierte en issues y pruebas |
