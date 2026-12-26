# Graph Report - repo  (2026-12-26)

## Corpus Check
- 134 files · ~132,613 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 191 file(s) not represented in the graph (top: .dat 176, (none) 6, .lean 5)
- WARNING: 191 of 334 files seen (57%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 839 nodes · 1221 edges · 84 communities (54 shown, 30 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 16 edges (avg confidence: 0.78)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `74514db4`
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
- galaxias.py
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
- Cuerdas y dimensiones extra (sección BE del verificador)
- Lista de hallazgos ordenada por gravedad
- COSMOS.md
- ecuacion.py
- Mapa: qué explica la ecuación con matemática
- auditoria_paley.py
- _orbita
- daniel9_control.py
- _finita
- _log_estados
- _prod
- Auditoría de Paley (PR7): primera codificación
- PR7: auditar a Paley
- json
- Ronda 8 · La ecuación puesta a prueba (26 de diciembre de 2026)
- Paquete de revisión — La Ecuación del Logos
- numpy
- union_gravedad.py
- pathlib
- el_nino_datos.py
- Orden y número: una hipótesis para la gravedad cuántica (sección BF del verificador)
- energia_oscura_cmb.py
- galaxias_molestia.py
- energia_oscura.py
- Ronda 9 · Revisión simulada de «Orden y número» (26 de diciembre de 2026)
- _diamante

## God Nodes (most connected - your core abstractions)
1. `main()` - 13 edges
2. `claves()` - 10 edges
3. `latentes()` - 10 edges
4. `calcular()` - 9 edges
5. `resumen()` - 9 edges
6. `main()` - 9 edges
7. `chi2_bao()` - 8 edges
8. `testigo()` - 8 edges
9. `chi2_bao()` - 7 edges
10. `chi2_rar_Y()` - 7 edges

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

## Communities (84 total, 30 thin omitted)

### Community 1 - "verificar.yml"
Cohesion: 0.06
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
Cohesion: 0.05
Nodes (38): analizar(), clave(), claves(), evaluar(), exponenciar(), latentes(), lhs(), limites() (+30 more)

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
Cohesion: 0.14
Nodes (13): Cómo se amplía esta matriz, E1. El universo tiene leyes ordenadas y está «ajustado» para la vida (N2 → N4), E2a. Jesús de Nazaret existió y fue crucificado bajo Poncio Pilato (N3), E2b. Tumba vacía y apariciones (T₁, N3 → N4), E2c. Jesús es el Logos (T₂, N5), E3. Daniel 9:24-27 se escribió antes de los hechos que describe (N3), E4. (Adventista, se evalúa aparte) Las 2300 tardes y mañanas terminan en 1844 (N4), E5. (Adventista, se evalúa aparte) Elena G. de White y la ciencia (N3-N4) (+5 more)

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

### Community 46 - "galaxias.py"
Cohesion: 0.13
Nodes (12): 3. AQ · se debilita, analizar(), central(), cargar(), cargar_crudo(), chi2_nfw(), chi2_rar(), chi2_rar_Y() (+4 more)

### Community 47 - "Red estructurada de la resurrección"
Cohesion: 0.50
Nodes (3): Ejecución e interpretación, Red estructurada de la resurrección, Supuestos

### Community 49 - "Teoría T0 (aparte): Dios como fuente de todo"
Cohesion: 0.22
Nodes (8): A favor y en contra, Enunciado, Lo que las pruebas muestran, Límite honesto, Nota de fe: el tiempo y la muerte (N5), Refuerzo: fuera del tiempo (sección AR), Revisión de la ronda 7 (Gemini y Codex), Teoría T0 (aparte): Dios como fuente de todo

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
Cohesion: 0.29
Nodes (6): Aparte: la hipótesis «Orden y número», Cuatro teorías candidatas con datos reales y simulaciones, El Niño con datos reales (sección AZ, `el_nino_datos.py`), El Niño (sección AY, `el_nino.py`), Lo que falta para que alguna sea una teoría física de verdad, Reproducir

### Community 54 - "Red de dependencias de la resurrección"
Cohesion: 0.29
Nodes (7): Alcance, Archivo: `red/LEEME_estructurada.md`, Cálculo, Daniel 9, Parámetros y especialistas, Red de dependencias de la resurrección, Uso

### Community 56 - "Red estructurada de la resurrección"
Cohesion: 0.29
Nodes (7): Archivo: `docs/rondas/ronda-6-gemini.md`, Archivo: `red/daniel9_continuo.py`, Archivo: `red/daniel9_parametros.json`, Archivo: `red/red_resurreccion.py`, Ejecución e interpretación, Red estructurada de la resurrección, Supuestos

### Community 57 - "Expediente de fuentes primarias para E2b (tumba vacía y apariciones)"
Cohesion: 0.40
Nodes (5): Archivo: `red/LEEME.md`, Correcciones de la ronda 6 (Gemini), Dependencias que la red bayesiana debe respetar, Expediente de fuentes primarias para E2b (tumba vacía y apariciones), Lecturas obligatorias para el especialista que llene los parámetros

### Community 58 - "Cuerdas y dimensiones extra (sección BE del verificador)"
Cohesion: 0.17
Nodes (11): 1. Lo sencillo: qué es una dimensión, 2. Por qué no pueden ser grandes (N1), 3. La primera idea: Kaluza y Klein (N1 la matemática, N3 la historia), 4. Las cuerdas: por qué hablan de diez dimensiones (N1 la deducción, N4 la premisa), 5. Qué se ha medido (N2), 6. La propuesta que sí se puede poner a prueba: la dimensión oscura (N4), 7. Lo mejor y lo peor de las cuerdas, 8. Cómo entra en la ecuación (+3 more)

### Community 59 - "Lista de hallazgos ordenada por gravedad"
Cohesion: 0.12
Nodes (15): 1. [CRÍTICA] Prueba de Pike (`sE6`/`sE7`) y representación de Pike (1965) y Boecio — **Veredicto: CAE**, 1e) La mejor objeción filosófica viva contra T0 y la mejor respuesta, 1f) Dos pruebas/axiomas nuevos no circulares para T0 (Z3 listo para pegar), 2. [CRÍTICA] Premisa «todo lo material envejece» (`sE5`, segunda ley) — **Veredicto: CAE**, 3. [CRÍTICA] Corte `V_max < 60 km/s` y conclusión de L2 sin enanas (sección AQ) — **Veredicto: CAE («universalidad recuperada») / SE DEBILITA («vínculo cósmico refutado» y corte `60 km/s`)**, 3. Esquema de formalización de T0 en Lean 4 (para que Codex lo complete), 4. [ALTA] Resto de pruebas circulares/triviales en `AP` (`s1`, `s2`, `s3`/`s4`, `s5`/`s6`, `s7`) y `AR` (`sE2`, `sE3`, `sE4`, `sE8`) — **Veredicto: CAE (como pruebas no triviales)**, 5. [ALTA] Inferencia sobre relatividad especial (final de `AR`) — **Veredicto: SE SOSTIENE el cálculo Lorentz (N1) / CAE el apoyo a T0 (N4)** (+7 more)

### Community 61 - "ecuacion.py"
Cohesion: 0.11
Nodes (11): cadena_con_mezcla(), comprobar_intervalo(), distribucion_azar(), factor_causa_comun(), factor_entre(), factor_fisica(), frechet(), frechet_lp() (+3 more)

### Community 62 - "Mapa: qué explica la ecuación con matemática"
Cohesion: 0.50
Nodes (3): Lo que la matemática todavía no explica, Mapa: qué explica la ecuación con matemática, Posible según la matemática, pero sin demostrar (sección BB)

### Community 63 - "auditoria_paley.py"
Cohesion: 0.11
Nodes (15): auditar(), axiomas(), beth(), cargar(), clopper_pearson(), comparar_codificadores(), conclusion(), estado() (+7 more)

### Community 65 - "daniel9_control.py"
Cohesion: 0.29
Nodes (7): acierta(), astro(), bf_calibrado(), control_blancos(), control_inicios(), control_numeros(), finales()

### Community 69 - "Auditoría de Paley (PR7): primera codificación"
Cohesion: 0.20
Nodes (9): A favor de Paley, Auditoría de Paley (PR7): primera codificación, Bayes, con el prior escéptico Beta(1, 20), En contra de Paley, Las 22 inferencias, Qué falta para cerrar PR7, Qué muestra la lógica (Z3), Referencias (+1 more)

### Community 71 - "json"
Cohesion: 0.15
Nodes (11): cociente_limites(), comparar(), conjunta(), conjunta_limites(), main(), marginal_limites(), recorrer(), marginales() (+3 more)

### Community 72 - "Ronda 8 · La ecuación puesta a prueba (26 de diciembre de 2026)"
Cohesion: 0.33
Nodes (5): Adición a la ecuación (aprobada por Antonio el 26-12-2026; ya está en TESIS.md), Límites, Qué queda abierto, Qué se debilita, qué se confirma y qué se refuerza, Ronda 8 · La ecuación puesta a prueba (26 de diciembre de 2026)

### Community 73 - "Paquete de revisión — La Ecuación del Logos"
Cohesion: 0.67
Nodes (3): Archivo: `README.md`, Paquete de revisión — La Ecuación del Logos, Resumen de la ejecución

### Community 74 - "numpy"
Cohesion: 0.24
Nodes (9): bf_continuo(), log_min_N(), log_min_Tlit(), log_pdf_plegada(), log_sup_plegada(), st(), chi2(), historias() (+1 more)

### Community 75 - "union_gravedad.py"
Cohesion: 0.12
Nodes (9): D_hoy(), D_inf(), P_obs(), cadena(), diamante(), Ds(), hueco(), lado() (+1 more)

### Community 76 - "pathlib"
Cohesion: 0.15
Nodes (5): dE_exacta(), lindblad(), W_mc(), simular(), simular_gauss()

### Community 77 - "el_nino_datos.py"
Cohesion: 0.26
Nodes (7): ajustar(), analizar(), cargar(), decaimiento(), disenio(), evaluar(), pronosticar()

### Community 78 - "Orden y número: una hipótesis para la gravedad cuántica (sección BF del verificador)"
Cohesion: 0.15
Nodes (12): 1. La idea en palabras sencillas, 2. El núcleo, en cuatro afirmaciones, 3. La prueba más dura: ¿todas las piezas piden el mismo ℓ?, 4. La salida que se intentó y no bastó, 5. Qué predice y qué la haría caer, 6. Evidencia en contra y huecos, 7. Otras hipótesis revisadas, 8. Cómo se conecta con T0, sin mezclarlas (+4 more)

### Community 79 - "energia_oscura_cmb.py"
Cohesion: 0.35
Nodes (9): ajuste(), f(), chi2_bao(), chi2_cmb(), DM(), Ez(), r_sonido(), z_drag() (+1 more)

### Community 80 - "galaxias_molestia.py"
Cohesion: 0.29
Nodes (5): a0_de(), chi2_gal(), chi2_tot(), analizar(), minimo()

### Community 81 - "energia_oscura.py"
Cohesion: 0.47
Nodes (7): ajustar(), chi2_bao(), chi2_sn(), comovil(), E(), perfil_alfa(), rho_de()

### Community 82 - "Ronda 9 · Revisión simulada de «Orden y número» (26 de diciembre de 2026)"
Cohesion: 0.40
Nodes (4): Qué confirmaron con cálculos propios, Qué objetaron y qué se cambió, Qué queda pendiente, Ronda 9 · Revisión simulada de «Orden y número» (26 de diciembre de 2026)

## Knowledge Gaps
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `factor_daniel()` connect `PAQUETE_REVISION.md` to `verificacion_ecuacion_logos.py`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Should `verificacion_ecuacion_logos.py` be split into smaller, more focused modules?**
  _Cohesion score 0.031746031746031744 - nodes in this community are weakly interconnected._
- **Should `verificar.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.06377551020408163 - nodes in this community are weakly interconnected._
- **Should `claude` be split into smaller, more focused modules?**
  _Cohesion score 0.07142857142857142 - nodes in this community are weakly interconnected._
- **Should `lanczos_ising.c` be split into smaller, more focused modules?**
  _Cohesion score 0.13230769230769232 - nodes in this community are weakly interconnected._
- **Should `analizar` be split into smaller, more focused modules?**
  _Cohesion score 0.08333333333333333 - nodes in this community are weakly interconnected._
- **Should `red_estructurada.py` be split into smaller, more focused modules?**
  _Cohesion score 0.054773082942097026 - nodes in this community are weakly interconnected._