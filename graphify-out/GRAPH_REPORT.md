# Graph Report - repo  (2026-12-21)

## Corpus Check
- 100 files · ~72,493 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 181 file(s) not represented in the graph (top: .dat 175, (none) 5, .cff 1)
- WARNING: 181 of 288 files seen (63%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 533 nodes · 718 edges · 52 communities (29 shown, 23 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 11 edges (avg confidence: 0.73)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `38260dc5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- verificar.yml
- claude
- lanczos_ising.c
- analizar
- Tesis: La Ecuación del Logos
- red_estructurada.py
- Ronda 6b · Red estructurada
- revision-dependencias.yml
- with
- Matriz de evidencia a favor y en contra
- Matriz de evidencia a favor y en contra
- La frontera: lo que la física todavía no explica y sus teorías candidatas
- Tesis: La Ecuación del Logos
- updates
- P159 · Paquete de reproducibilidad independiente de «La Ecuación del Logos»
- Red de dependencias de la resurrección
- Normas que sigue este repositorio
- Seguridad: normas y estado (revisado el 2026-12-19)
- La Ecuación del Logos
- Política de seguridad
- Agentes que trabajan en el repositorio
- Ronda 4 (19 de diciembre de 2026) — sección AF del verificador
- Ronda 5 (19 de diciembre de 2026) — sección AH del verificador
- Expediente de fuentes primarias para E2b (tumba vacía y apariciones)
- Flujo de trabajo
- Cómo contribuir
- Ronda 6 · Codex
- pull_request_template.md
- AGENTS.md
- CHANGELOG.md
- CLAUDE.md
- abstract_en.md
- bibliografia.md
- articulos/README.md
- CONECTORES.md
- LICENCIA_DOCUMENTOS.md
- PENDIENTES.md
- sim/LEEME.md
- a_astro
- beth
- conj_astropy
- conjuncion_local
- dato
- equinoccio
- numpy
- Red estructurada de la resurrección
- ronda-6b-codex.md
- galaxias.py
- Cuatro teorías candidatas con datos reales y simulaciones
- obtener_datos.sh

## God Nodes (most connected - your core abstractions)
1. `latentes()` - 9 edges
2. `main()` - 9 edges
3. `chi2_bao()` - 8 edges
4. `resumen()` - 8 edges
5. `chi2_bao()` - 7 edges
6. `claves()` - 7 edges
7. `main()` - 7 edges
8. `with` - 7 edges
9. `chi2_cmb()` - 6 edges
10. `chi2_sn()` - 6 edges

## Surprising Connections (you probably didn't know these)
- `Ronda 6 — Gemini (sobre el texto real del paquete) — secciones AL y correcciones` --references--> `factor_daniel()`  [INFERRED]
  docs/revision/PAQUETE_REVISION.md → verificacion_ecuacion_logos.py
- `Ronda 6 — Gemini (sobre el texto real del paquete) — secciones AL y correcciones` --references--> `factor_daniel()`  [INFERRED]
  docs/rondas/ronda-6-gemini.md → verificacion_ecuacion_logos.py
- `Ez()` --calls--> `rho_de()`  [EXTRACTED]
  teoria/energia_oscura_cmb.py → teoria/energia_oscura.py
- `chi2_bao()` --calls--> `chi2_bao()`  [EXTRACTED]
  teoria/energia_oscura_cmb.py → teoria/energia_oscura.py
- `chi2_bao()` --calls--> `comovil()`  [EXTRACTED]
  teoria/energia_oscura_cmb.py → teoria/energia_oscura.py

## Import Cycles
- None detected.

## Communities (52 total, 23 thin omitted)

### Community 1 - "verificar.yml"
Cohesion: 0.09
Nodes (13): concurrency, cancel-in-progress, group, name, on, pull_request, push, workflow_dispatch (+5 more)

### Community 2 - "claude"
Cohesion: 0.07
Nodes (28): if, permissions, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group (+20 more)

### Community 3 - "lanczos_ising.c"
Cohesion: 0.13
Nodes (17): main(), nx(), plaq(), u01(), main(), nx(), u01(), dot() (+9 more)

### Community 4 - "analizar"
Cohesion: 0.08
Nodes (24): permissions, runs-on, steps, strategy, timeout-minutes, jobs, analizar, lenguaje (+16 more)

### Community 5 - "Tesis: La Ecuación del Logos"
Cohesion: 0.05
Nodes (42): 1. Pregunta de investigación, 2. Hipótesis (separadas tras la ronda 5), 3. La ecuación, 4. Método, 5. Resultados (resumen), 6. Evidencia a favor y en contra, 7. Discusión, 8. Limitaciones (+34 more)

### Community 6 - "red_estructurada.py"
Cohesion: 0.09
Nodes (28): analizar(), clave(), claves(), evaluar(), exponenciar(), latentes(), lhs(), limites() (+20 more)

### Community 7 - "Ronda 6b · Red estructurada"
Cohesion: 0.22
Nodes (9): Archivo: `predicciones_registradas.json`, Código, Código, Grafo, Ronda 6b · Red estructurada, Salida real, Salida real, Sección AM del verificador (+1 more)

### Community 8 - "revision-dependencias.yml"
Cohesion: 0.13
Nodes (14): jobs, revisar, name, on, permissions, contents, runs-on, steps (+6 more)

### Community 9 - "with"
Cohesion: 0.13
Nodes (15): jobs, verificar, name, run, uses, with, runs-on, steps (+7 more)

### Community 10 - "Matriz de evidencia a favor y en contra"
Cohesion: 0.15
Nodes (13): Archivo: `docs/tesis/E2b_expediente_fuentes.md`, Cómo se amplía esta matriz, E1. El universo tiene leyes ordenadas y está «ajustado» para la vida (N2 → N4), E2a. Jesús de Nazaret existió y fue crucificado bajo Poncio Pilato (N3), E2b. Tumba vacía y apariciones (T₁, N3 → N4), E2c. Jesús es el Logos (T₂, N5), E3. Daniel 9:24-27 se escribió antes de los hechos que describe (N3), E4. (Adventista, se evalúa aparte) Las 2300 tardes y mañanas terminan en 1844 (N4) (+5 more)

### Community 11 - "Matriz de evidencia a favor y en contra"
Cohesion: 0.15
Nodes (12): Cómo se amplía esta matriz, E1. El universo tiene leyes ordenadas y está «ajustado» para la vida (N2 → N4), E2a. Jesús de Nazaret existió y fue crucificado bajo Poncio Pilato (N3), E2b. Tumba vacía y apariciones (T₁, N3 → N4), E2c. Jesús es el Logos (T₂, N5), E3. Daniel 9:24-27 se escribió antes de los hechos que describe (N3), E4. (Adventista, se evalúa aparte) Las 2300 tardes y mañanas terminan en 1844 (N4), E5. (Adventista, se evalúa aparte) Elena G. de White y la ciencia (N3-N4) (+4 more)

### Community 12 - "La frontera: lo que la física todavía no explica y sus teorías candidatas"
Cohesion: 0.50
Nodes (3): La frontera: lo que la física todavía no explica y sus teorías candidatas, Qué puede y qué no puede hacer la ecuación aquí, Siguiente paso posible

### Community 13 - "Tesis: La Ecuación del Logos"
Cohesion: 0.18
Nodes (10): 1. Pregunta de investigación, 2. Hipótesis (separadas tras la ronda 5), 3. La ecuación, 4. Método, 5. Resultados (resumen), 6. Evidencia a favor y en contra, 7. Discusión, 8. Limitaciones (+2 more)

### Community 14 - "updates"
Cohesion: 0.25
Nodes (7): interval, updates, directory, open-pull-requests-limit, package-ecosystem, schedule, version

### Community 15 - "P159 · Paquete de reproducibilidad independiente de «La Ecuación del Logos»"
Cohesion: 0.29
Nodes (6): Fase 1 · Convenciones obligatorias, Fase 2 · Tolerancias, Fase 3 · Casos ocultos, Fase 4 · Lista de las pruebas, Fase 5 · Informe, P159 · Paquete de reproducibilidad independiente de «La Ecuación del Logos»

### Community 16 - "Red de dependencias de la resurrección"
Cohesion: 0.29
Nodes (6): Alcance, Cálculo, Daniel 9, Parámetros y especialistas, Red de dependencias de la resurrección, Uso

### Community 17 - "Normas que sigue este repositorio"
Cohesion: 0.33
Nodes (5): Buenas prácticas científicas, Buenas prácticas de informática, ISO/IEC 25010 aplicada, Normas ISO, Normas que sigue este repositorio

### Community 18 - "Seguridad: normas y estado (revisado el 2026-12-19)"
Cohesion: 0.40
Nodes (4): Ajustes que debe activar el dueño en GitHub (una sola vez, gratis), Niveles de confianza, Normas de seguridad aplicadas, Seguridad: normas y estado (revisado el 2026-12-19)

### Community 19 - "La Ecuación del Logos"
Cohesion: 0.40
Nodes (4): Ejecutar, La Ecuación del Logos, Los cinco niveles, Mapa

### Community 20 - "Política de seguridad"
Cohesion: 0.40
Nodes (4): Cómo reportar una vulnerabilidad, Política de seguridad, Qué protege este repositorio, Versiones con soporte

### Community 21 - "Agentes que trabajan en el repositorio"
Cohesion: 0.50
Nodes (3): Activar el agente Claude (una sola vez), Agentes que trabajan en el repositorio, Reglas de seguridad del agente

### Community 22 - "Ronda 4 (19 de diciembre de 2026) — sección AF del verificador"
Cohesion: 0.50
Nodes (3): ChatGPT, Gemini, Ronda 4 (19 de diciembre de 2026) — sección AF del verificador

### Community 23 - "Ronda 5 (19 de diciembre de 2026) — sección AH del verificador"
Cohesion: 0.50
Nodes (3): ChatGPT, Gemini, Ronda 5 (19 de diciembre de 2026) — sección AH del verificador

### Community 24 - "Expediente de fuentes primarias para E2b (tumba vacía y apariciones)"
Cohesion: 0.40
Nodes (4): Correcciones de la ronda 6 (Gemini), Dependencias que la red bayesiana debe respetar, Expediente de fuentes primarias para E2b (tumba vacía y apariciones), Lecturas obligatorias para el especialista que llene los parámetros

### Community 25 - "Flujo de trabajo"
Cohesion: 0.50
Nodes (3): Flujo de trabajo, Quién hace qué, Reglas sencillas

### Community 46 - "numpy"
Cohesion: 0.08
Nodes (30): bf_continuo(), log_min_N(), log_min_Tlit(), log_pdf_plegada(), log_sup_plegada(), D_hoy(), D_inf(), P_obs() (+22 more)

### Community 47 - "Red estructurada de la resurrección"
Cohesion: 0.50
Nodes (3): Ejecución e interpretación, Red estructurada de la resurrección, Supuestos

### Community 49 - "galaxias.py"
Cohesion: 0.12
Nodes (12): cargar(), cargar_crudo(), chi2_nfw(), chi2_rar(), chi2_rar_Y(), a0_de(), chi2_gal(), chi2_tot() (+4 more)

### Community 53 - "Cuatro teorías candidatas con datos reales y simulaciones"
Cohesion: 0.50
Nodes (3): Cuatro teorías candidatas con datos reales y simulaciones, Lo que falta para que alguna sea una teoría física de verdad, Reproducir

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `factor_daniel()` connect `Tesis: La Ecuación del Logos` to `verificacion_ecuacion_logos.py`?**
  _High betweenness centrality (0.122) - this node is a cross-community bridge._
- **Should `verificacion_ecuacion_logos.py` be split into smaller, more focused modules?**
  _Cohesion score 0.037037037037037035 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `with` to `verificar.yml`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Should `verificar.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.09247311827956989 - nodes in this community are weakly interconnected._
- **Should `claude` be split into smaller, more focused modules?**
  _Cohesion score 0.07142857142857142 - nodes in this community are weakly interconnected._
- **Should `lanczos_ising.c` be split into smaller, more focused modules?**
  _Cohesion score 0.13230769230769232 - nodes in this community are weakly interconnected._
- **Should `analizar` be split into smaller, more focused modules?**
  _Cohesion score 0.08333333333333333 - nodes in this community are weakly interconnected._