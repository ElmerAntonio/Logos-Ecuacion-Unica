# Graph Report - repo  (2026-12-26)

## Corpus Check
- 121 files · ~111,276 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 190 file(s) not represented in the graph (top: .dat 176, (none) 6, .lean 5)
- WARNING: 190 of 319 files seen (60%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 710 nodes · 1020 edges · 74 communities (49 shown, 25 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 13 edges (avg confidence: 0.76)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3d399af8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- verificar.yml
- claude
- lanczos_ising.c
- analizar
- Matriz de evidencia a favor y en contra
- red_estructurada.py
- Ronda 6b · Red estructurada
- revision-dependencias.yml
- with
- Tesis: La Ecuación del Logos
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
- Teoría T0 (aparte): Dios como fuente de todo
- lean
- PAQUETE_REVISION.md
- Refutaciones, por gravedad
- Cuatro teorías candidatas con datos reales y simulaciones
- Red de dependencias de la resurrección
- obtener_datos.sh
- Red estructurada de la resurrección
- Expediente de fuentes primarias para E2b (tumba vacía y apariciones)
- galaxias.py
- Lista de hallazgos ordenada por gravedad
- COSMOS.md
- ecuacion.py
- Mapa: qué explica la ecuación con matemática
- el_nino.py
- red_resurreccion.py
- daniel9_control.py
- Ronda 8 · La ecuación puesta a prueba (26 de diciembre de 2026)
- el_nino_datos.py
- Paquete de revisión — La Ecuación del Logos
- decoherencia_gravitacional.py
- galaxias_pruebas.py
- energia_oscura_cmb.py
- energia_oscura.py
- validar_solar.py

## God Nodes (most connected - your core abstractions)
1. `main()` - 13 edges
2. `claves()` - 10 edges
3. `latentes()` - 10 edges
4. `resumen()` - 9 edges
5. `main()` - 9 edges
6. `chi2_bao()` - 8 edges
7. `testigo()` - 8 edges
8. `analizar()` - 7 edges
9. `decaimiento()` - 7 edges
10. `pronosticar()` - 7 edges

## Surprising Connections (you probably didn't know these)
- `3. AQ · se debilita` --references--> `chi2_rar_Y()`  [INFERRED]
  docs/rondas/ronda-7-codex.md → teoria/galaxias.py
- `Ronda 6 — Gemini (sobre el texto real del paquete) — secciones AL y correcciones` --references--> `factor_daniel()`  [INFERRED]
  docs/revision/PAQUETE_REVISION.md → verificacion_ecuacion_logos.py
- `Ronda 6 — Gemini (sobre el texto real del paquete) — secciones AL y correcciones` --references--> `factor_daniel()`  [INFERRED]
  docs/rondas/ronda-6-gemini.md → verificacion_ecuacion_logos.py
- `escalada()` --calls--> `claves()`  [EXTRACTED]
  robustez/red_extremos.py → red/red_estructurada.py
- `muestreo()` --calls--> `claves()`  [EXTRACTED]
  robustez/red_extremos.py → red/red_estructurada.py

## Import Cycles
- None detected.

## Communities (74 total, 25 thin omitted)

### Community 1 - "verificar.yml"
Cohesion: 0.07
Nodes (22): concurrency, cancel-in-progress, group, name, on, pull_request, push, workflow_dispatch (+14 more)

### Community 2 - "claude"
Cohesion: 0.07
Nodes (28): if, permissions, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group (+20 more)

### Community 3 - "lanczos_ising.c"
Cohesion: 0.13
Nodes (17): main(), nx(), plaq(), u01(), main(), nx(), u01(), dot() (+9 more)

### Community 4 - "analizar"
Cohesion: 0.08
Nodes (24): permissions, runs-on, steps, strategy, timeout-minutes, jobs, analizar, lenguaje (+16 more)

### Community 5 - "Matriz de evidencia a favor y en contra"
Cohesion: 0.15
Nodes (13): Archivo: `docs/tesis/E2b_expediente_fuentes.md`, Cómo se amplía esta matriz, E1. El universo tiene leyes ordenadas y está «ajustado» para la vida (N2 → N4), E2a. Jesús de Nazaret existió y fue crucificado bajo Poncio Pilato (N3), E2b. Tumba vacía y apariciones (T₁, N3 → N4), E2c. Jesús es el Logos (T₂, N5), E3. Daniel 9:24-27 se escribió antes de los hechos que describe (N3), E4. (Adventista, se evalúa aparte) Las 2300 tardes y mañanas terminan en 1844 (N4) (+5 more)

### Community 6 - "red_estructurada.py"
Cohesion: 0.10
Nodes (25): analizar(), clave(), claves(), evaluar(), exponenciar(), latentes(), lhs(), limites() (+17 more)

### Community 7 - "Ronda 6b · Red estructurada"
Cohesion: 0.22
Nodes (9): Archivo: `predicciones_registradas.json`, Código, Código, Grafo, Ronda 6b · Red estructurada, Salida real, Salida real, Sección AN del verificador (+1 more)

### Community 8 - "revision-dependencias.yml"
Cohesion: 0.13
Nodes (14): jobs, revisar, name, on, permissions, contents, runs-on, steps (+6 more)

### Community 9 - "with"
Cohesion: 0.13
Nodes (15): jobs, verificar, name, run, uses, with, runs-on, steps (+7 more)

### Community 10 - "Tesis: La Ecuación del Logos"
Cohesion: 0.18
Nodes (11): 1. Pregunta de investigación, 2. Hipótesis (separadas tras la ronda 5), 3. La ecuación, 4. Método, 5. Resultados (resumen), 6. Evidencia a favor y en contra, 7. Discusión, 8. Limitaciones (+3 more)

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
Cohesion: 0.25
Nodes (8): bf_continuo(), log_min_N(), log_min_Tlit(), log_pdf_plegada(), log_sup_plegada(), D_hoy(), D_inf(), P_obs()

### Community 47 - "Red estructurada de la resurrección"
Cohesion: 0.50
Nodes (3): Ejecución e interpretación, Red estructurada de la resurrección, Supuestos

### Community 49 - "Teoría T0 (aparte): Dios como fuente de todo"
Cohesion: 0.25
Nodes (7): A favor y en contra, Enunciado, Lo que las pruebas muestran, Límite honesto, Refuerzo: fuera del tiempo (sección AR), Revisión de la ronda 7 (Gemini y Codex), Teoría T0 (aparte): Dios como fuente de todo

### Community 50 - "lean"
Cohesion: 0.09
Nodes (22): LEAN_SHA256, LEAN_URL, jobs, lean, env, runs-on, steps, timeout-minutes (+14 more)

### Community 51 - "PAQUETE_REVISION.md"
Cohesion: 0.18
Nodes (9): Archivo: `docs/rondas/ronda-6b-codex.md`, Archivo: `docs/tesis/TESIS.md`, Ejecutar, La Ecuación del Logos, Los cinco niveles, Mapa, Ronda 6 — Gemini (sobre el texto real del paquete) — secciones AL y correcciones, Ronda 6 — Gemini (sobre el texto real del paquete) — secciones AL y correcciones (+1 more)

### Community 52 - "Refutaciones, por gravedad"
Cohesion: 0.18
Nodes (10): 1. AR y Pike · se debilita, 2. AP y AR · se debilita, 4. L1 y L3 · se debilitan las conclusiones fuertes, 5. Daniel 9 y red estructurada · se sostiene la mecánica, se debilita la inferencia, Alcance y reproducción, Fuentes consultadas, Lean 4, Mejoras (+2 more)

### Community 53 - "Cuatro teorías candidatas con datos reales y simulaciones"
Cohesion: 0.33
Nodes (5): Cuatro teorías candidatas con datos reales y simulaciones, El Niño con datos reales (sección AZ, `el_nino_datos.py`), El Niño (sección AY, `el_nino.py`), Lo que falta para que alguna sea una teoría física de verdad, Reproducir

### Community 54 - "Red de dependencias de la resurrección"
Cohesion: 0.29
Nodes (7): Alcance, Archivo: `red/LEEME_estructurada.md`, Cálculo, Daniel 9, Parámetros y especialistas, Red de dependencias de la resurrección, Uso

### Community 56 - "Red estructurada de la resurrección"
Cohesion: 0.29
Nodes (7): Archivo: `docs/rondas/ronda-6-gemini.md`, Archivo: `red/daniel9_continuo.py`, Archivo: `red/daniel9_parametros.json`, Archivo: `red/red_resurreccion.py`, Ejecución e interpretación, Red estructurada de la resurrección, Supuestos

### Community 57 - "Expediente de fuentes primarias para E2b (tumba vacía y apariciones)"
Cohesion: 0.40
Nodes (5): Archivo: `red/LEEME.md`, Correcciones de la ronda 6 (Gemini), Dependencias que la red bayesiana debe respetar, Expediente de fuentes primarias para E2b (tumba vacía y apariciones), Lecturas obligatorias para el especialista que llene los parámetros

### Community 58 - "galaxias.py"
Cohesion: 0.15
Nodes (10): cargar(), cargar_crudo(), chi2_nfw(), chi2_rar(), a0_de(), chi2_gal(), chi2_tot(), analizar() (+2 more)

### Community 59 - "Lista de hallazgos ordenada por gravedad"
Cohesion: 0.12
Nodes (15): 1. [CRÍTICA] Prueba de Pike (`sE6`/`sE7`) y representación de Pike (1965) y Boecio — **Veredicto: CAE**, 1e) La mejor objeción filosófica viva contra T0 y la mejor respuesta, 1f) Dos pruebas/axiomas nuevos no circulares para T0 (Z3 listo para pegar), 2. [CRÍTICA] Premisa «todo lo material envejece» (`sE5`, segunda ley) — **Veredicto: CAE**, 3. [CRÍTICA] Corte `V_max < 60 km/s` y conclusión de L2 sin enanas (sección AQ) — **Veredicto: CAE («universalidad recuperada») / SE DEBILITA («vínculo cósmico refutado» y corte `60 km/s`)**, 3. Esquema de formalización de T0 en Lean 4 (para que Codex lo complete), 4. [ALTA] Resto de pruebas circulares/triviales en `AP` (`s1`, `s2`, `s3`/`s4`, `s5`/`s6`, `s7`) y `AR` (`sE2`, `sE3`, `sE4`, `sE8`) — **Veredicto: CAE (como pruebas no triviales)**, 5. [ALTA] Inferencia sobre relatividad especial (final de `AR`) — **Veredicto: SE SOSTIENE el cálculo Lorentz (N1) / CAE el apoyo a T0 (N4)** (+7 more)

### Community 61 - "ecuacion.py"
Cohesion: 0.12
Nodes (10): cadena_con_mezcla(), distribucion_azar(), factor_causa_comun(), factor_entre(), factor_fisica(), frechet(), frechet_lp(), posterior_entre() (+2 more)

### Community 62 - "Mapa: qué explica la ecuación con matemática"
Cohesion: 0.50
Nodes (3): Lo que la matemática todavía no explica, Mapa: qué explica la ecuación con matemática, Posible según la matemática, pero sin demostrar (sección BB)

### Community 63 - "el_nino.py"
Cohesion: 0.43
Nodes (4): analizar(), paso(), R(), simular()

### Community 64 - "red_resurreccion.py"
Cohesion: 0.15
Nodes (11): cociente_limites(), comparar(), conjunta(), conjunta_limites(), main(), marginal_limites(), recorrer(), marginales() (+3 more)

### Community 65 - "daniel9_control.py"
Cohesion: 0.29
Nodes (7): acierta(), astro(), bf_calibrado(), control_blancos(), control_inicios(), control_numeros(), finales()

### Community 66 - "Ronda 8 · La ecuación puesta a prueba (26 de diciembre de 2026)"
Cohesion: 0.33
Nodes (5): Límites, Propuesta para la ecuación (pendiente de la decisión de Antonio; TESIS.md no cambia la fórmula), Qué queda abierto, Qué se debilita, qué se confirma y qué se refuerza, Ronda 8 · La ecuación puesta a prueba (26 de diciembre de 2026)

### Community 67 - "el_nino_datos.py"
Cohesion: 0.25
Nodes (7): ajustar(), analizar(), cargar(), decaimiento(), disenio(), evaluar(), pronosticar()

### Community 68 - "Paquete de revisión — La Ecuación del Logos"
Cohesion: 0.67
Nodes (3): Archivo: `README.md`, Paquete de revisión — La Ecuación del Logos, Resumen de la ejecución

### Community 69 - "decoherencia_gravitacional.py"
Cohesion: 0.14
Nodes (5): dE_exacta(), lindblad(), W_mc(), simular(), simular_gauss()

### Community 70 - "galaxias_pruebas.py"
Cohesion: 0.20
Nodes (7): 3. AQ · se debilita, analizar(), central(), chi2_rar_Y(), a0_de(), boot(), z_dif()

### Community 71 - "energia_oscura_cmb.py"
Cohesion: 0.35
Nodes (9): ajuste(), f(), chi2_bao(), chi2_cmb(), DM(), Ez(), r_sonido(), z_drag() (+1 more)

### Community 72 - "energia_oscura.py"
Cohesion: 0.47
Nodes (7): ajustar(), chi2_bao(), chi2_sn(), comovil(), E(), perfil_alfa(), rho_de()

## Knowledge Gaps
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `factor_daniel()` connect `PAQUETE_REVISION.md` to `verificacion_ecuacion_logos.py`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Should `verificacion_ecuacion_logos.py` be split into smaller, more focused modules?**
  _Cohesion score 0.03278688524590164 - nodes in this community are weakly interconnected._
- **Why does `chi2_rar_Y()` connect `galaxias_pruebas.py` to `galaxias.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `verificar.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.06560283687943262 - nodes in this community are weakly interconnected._
- **Should `claude` be split into smaller, more focused modules?**
  _Cohesion score 0.07142857142857142 - nodes in this community are weakly interconnected._
- **Should `lanczos_ising.c` be split into smaller, more focused modules?**
  _Cohesion score 0.13230769230769232 - nodes in this community are weakly interconnected._
- **Should `analizar` be split into smaller, more focused modules?**
  _Cohesion score 0.08333333333333333 - nodes in this community are weakly interconnected._