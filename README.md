# La Ecuación del Logos

[![Verificar la ecuación](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml/badge.svg)](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml)

Estudio de [ElmerAntonio](https://github.com/ElmerAntonio) que une física, matemática, historia y fe cristiana **sin mezclarlas**:
cada afirmación lleva su nivel de certeza y se comprueba con código cuando se puede.

**Estado:** 429 de 429 pruebas calculadas correctas, 160 datos citados · juicio 14 (ronda 5 de ChatGPT y Gemini) · 27 de diciembre de 2026.
Cada cambio en este repositorio vuelve a ejecutar todas las pruebas (pestaña *Actions*).

## Los cinco niveles

| Nivel | Qué es | Cómo se comprueba |
|---|---|---|
| N1 | Demostrado | matemática y lógica (SymPy, Z3) |
| N2 | Medido | datos de la física y la astronomía |
| N3 | Histórico | fuentes antiguas y consenso de especialistas |
| N4 | Interpretación | se declara; se mide cuánto depende de la elección (Bayes, priors) |
| N5 | Fe | se declara abiertamente; Z3 comprueba que no está escondida en los datos |

**La ecuación tiene dos partes:** la línea del Logos (qué se cree, N5) y la ecuación unificada O(H:N | E₁…E_k) = O₀ · Π P(E_i | H, E₁…E_{i−1}) / P(E_i | N, E₁…E_{i−1}) (cuánto lo apoya la evidencia; la forma por niveles es solo una abreviatura), con Λ_física = 1 solo bajo «física compartida» (estipulación con condiciones, no descubrimiento). La acompaña un intervalo para la probabilidad final, que deja a la vista cuánto pesan las explicaciones no consideradas (π_∅). Ver `docs/tesis/TESIS.md`.

Tesis del primer artículo: la física (N1-N2) no distingue entre teísmo y naturalismo; lo que distingue está en la historia (N3) y en compromisos declarados (N4-N5).

## Mapa

| Carpeta o archivo | Para qué sirve |
|---|---|
| `docs/ESENCIAL.md` | **Empieza aquí:** lo encontrado hasta ahora, en una página, y lo que falta |
| `docs/unificacion/` | Teoría de la huella: inventario, teoría final, fuerzas, informe de los críticos y entrega (empieza por `06_ENTREGA.md`) |
| `web/index.html` | Página interactiva del estudio; se abre con doble clic y sin internet |
| `verificacion_ecuacion_logos.py` | El verificador: todas las pruebas, secciones A a BG |
| `predicciones_registradas.json` | Predicciones con condición de fallo; cada versión cita la huella de la anterior |
| `sim/` | Simulaciones: sistema solar (C), Gray-Scott (C), crecimiento con Λ, análisis (Λ, Q) |
| `cuantico/` | Integral de caminos, red de gauge U(1), Ising con Lanczos (C) y sus resultados |
| `robustez/` | Pruebas de resistencia de la ecuación: dependencia, extremos exactos de la red, controles de Daniel 9 y auditoría del verificador con errores introducidos a propósito |
| `P159/` | Paquete de reproducibilidad con casos ocultos sellados |
| `pagina/` + `construir_pagina.py` | La página «La ecuación en marcha» |
| `teoria/` | Cuatro teorías candidatas (energía oscura, galaxias, gravedad cuántica, orden desde el caos) con datos reales y simulaciones |
| `docs/tesis/FRONTERA.md` · `docs/tesis/T0_DIOS_FUENTE.md` · `docs/tesis/COSMOS.md` · `docs/tesis/MAPA.md` · `docs/tesis/DIMENSIONES.md` · `docs/tesis/ORDEN_Y_NUMERO.md` | Lo que la física aún no explica (materia oscura, energía oscura, gravedad cuántica…) y qué experimento decidiría cada candidata |
| `paley/` | Auditoría de Paley (PR7): hoja para codificadores humanos, primera codificación por IA y pruebas con Z3 |
| `docs/tesis/` | Tesis según el método científico, la ecuación unificada y la matriz de evidencia a favor y en contra |
| `docs/articulos/` | Plan de cinco artículos; el primero, con resumen en inglés y bibliografía |
| `docs/rondas/` | Qué pidió cada ronda de árbitros y qué se cambió |
| `PENDIENTES.md` | Lo que falta, en orden de prioridad |
| `FLUJO_DE_TRABAJO.md` | Cómo se trabaja: una ronda, una rama, una revisión, una etiqueta |
| `CHANGELOG.md` | Historia de los juicios |
| `docs/NORMAS.md` | Normas ISO y buenas prácticas, con cómo se comprueba cada una |
| `docs/CONECTORES.md` | GitHub, Actions, Zenodo, OSF y la tarea diaria |
| `CONTRIBUIR.md`, `CITATION.cff`, `LICENSE` | Cómo contribuir, cómo citar, licencias (MIT para código, CC BY 4.0 para textos) |
| `SECURITY.md`, `docs/SEGURIDAD.md` | Cómo reportar vulnerabilidades; normas ISO de seguridad y ajustes de GitHub |
| `CLAUDE.md`, `docs/AGENTES.md` | Reglas para agentes y cómo activar el agente Claude en GitHub |
| `graphify-out/` | Grafo de conocimiento del código (411 nodos): `graph.html` para verlo, `graph.json` para consultas con `graphify query` |
| `herramientas/` | Revisión de seguridad, codificación, cadena de predicciones e inventario SBOM |

## Ejecutar

```bash
pip install -r requirements.txt
python verificacion_ecuacion_logos.py          # unos 15 segundos
python verificacion_ecuacion_logos.py --exportar   # además escribe pruebas_exportadas.json
```

Las series largas del sistema solar (~200 MB) no se guardan aquí; se regeneran con `sim/sistema_solar.c` (ver `sim/LEEME.md`).
