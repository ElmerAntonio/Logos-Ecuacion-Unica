# Conectores y servicios

| Servicio | Para qué | Estado |
|---|---|---|
| **GitHub** (aplicación de Claude) | Que Claude suba cambios, abra issues y pull requests | **Falta autorizar**: instale la aplicación de Claude en el repositorio o reconecte GitHub en los ajustes de conectores de claude.ai |
| **GitHub Actions** | Ejecutar las 201 pruebas y la revisión de codificación en cada cambio | Listo (`.github/workflows/verificar.yml`) |
| **Zenodo** | DOI permanente y archivado de cada versión publicada (cita académica) | Opcional: conectar la cuenta de GitHub en zenodo.org y activar este repositorio; cada *release* recibe un DOI |
| **OSF** (Open Science Framework) | Preregistro formal de las predicciones | Opcional |
| **Tarea diaria de Claude** (19:47, Panamá) | Buscar artículos nuevos y proponer objeciones | Activa; propone, no edita |
| **ChatGPT y Gemini** | Árbitros externos por rondas | Manual: Antonio copia las respuestas; Claude las convierte en issues y pruebas |
