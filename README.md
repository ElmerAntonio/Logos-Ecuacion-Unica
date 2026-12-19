# La Ecuación del Logos

[![Verificar la ecuación](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml/badge.svg)](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml)

Estudio de [ElmerAntonio](https://github.com/ElmerAntonio) que une física, matemática, historia y fe cristiana **sin mezclarlas**:
cada afirmación lleva su nivel de certeza y se comprueba con código cuando se puede.

**Estado:** 201 de 201 pruebas calculadas correctas, 65 datos citados · decimotercer juicio (ronda 4 de ChatGPT y Gemini) · 19 de diciembre de 2026.
Cada cambio en este repositorio vuelve a ejecutar todas las pruebas (pestaña *Actions*).

## Los cinco niveles

| Nivel | Qué es | Cómo se comprueba |
|---|---|---|
| N1 | Demostrado | matemática y lógica (SymPy, Z3) |
| N2 | Medido | datos de la física y la astronomía |
| N3 | Histórico | fuentes antiguas y consenso de especialistas |
| N4 | Interpretación | se declara; se mide cuánto depende de la elección (Bayes, priors) |
| N5 | Fe | se declara abiertamente; Z3 comprueba que no está escondida en los datos |

Tesis del primer artículo: la física (N1-N2) no distingue entre teísmo y naturalismo; lo que distingue está en la historia (N3) y en compromisos declarados (N4-N5).

## Mapa

| Carpeta o archivo | Para qué sirve |
|---|---|
| `verificacion_ecuacion_logos.py` | El verificador: todas las pruebas, secciones A a AF |
| `predicciones_registradas.json` | Predicciones con condición de fallo; cada versión cita la huella de la anterior |
| `sim/` | Simulaciones: sistema solar (C), Gray-Scott (C), crecimiento con Λ, análisis (Λ, Q) |
| `cuantico/` | Integral de caminos, red de gauge U(1), Ising con Lanczos (C) y sus resultados |
| `P159/` | Paquete de reproducibilidad con casos ocultos sellados |
| `pagina/` + `construir_pagina.py` | La página «La ecuación en marcha» |
| `docs/articulos/` | Plan de cinco artículos; el primero, con resumen en inglés y bibliografía |
| `docs/rondas/` | Qué pidió cada ronda de árbitros y qué se cambió |
| `PENDIENTES.md` | Lo que falta, en orden de prioridad |
| `FLUJO_DE_TRABAJO.md` | Cómo se trabaja: una ronda, una rama, una revisión, una etiqueta |
| `CHANGELOG.md` | Historia de los juicios |
| `docs/NORMAS.md` | Normas ISO y buenas prácticas, con cómo se comprueba cada una |
| `docs/CONECTORES.md` | GitHub, Actions, Zenodo, OSF y la tarea diaria |
| `CONTRIBUIR.md`, `CITATION.cff`, `LICENSE` | Cómo contribuir, cómo citar, licencias (MIT para código, CC BY 4.0 para textos) |
| `SECURITY.md`, `docs/SEGURIDAD.md` | Cómo reportar vulnerabilidades; normas ISO de seguridad y ajustes de GitHub |
| `herramientas/` | Revisión de seguridad, codificación, cadena de predicciones e inventario SBOM |

## Ejecutar

```bash
pip install -r requirements.txt
python verificacion_ecuacion_logos.py          # unos 15 segundos
python verificacion_ecuacion_logos.py --exportar   # además escribe pruebas_exportadas.json
```

Las series largas del sistema solar (~200 MB) no se guardan aquí; se regeneran con `sim/sistema_solar.c` (ver `sim/LEEME.md`).
