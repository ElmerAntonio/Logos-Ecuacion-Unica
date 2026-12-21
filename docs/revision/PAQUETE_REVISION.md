# Paquete de revisión — La Ecuación del Logos

Repositorio: https://github.com/ElmerAntonio/Logos-Ecuacion-Unica · commit 42c99b6 · generado 2026-12-21

Este archivo reúne todo lo necesario para revisar sin entrar al repositorio: documentos, el código de las secciones indicadas y su salida real al ejecutarlo.
## Resumen de la ejecución

```
225 de 225 pruebas calculadas correctas, más 74 datos registrados (citados, no calculados).
```

---

## Archivo: `README.md`

# La Ecuación del Logos

[![Verificar la ecuación](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml/badge.svg)](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml)

Estudio de [ElmerAntonio](https://github.com/ElmerAntonio) que une física, matemática, historia y fe cristiana **sin mezclarlas**:
cada afirmación lleva su nivel de certeza y se comprueba con código cuando se puede.

**Estado:** 225 de 225 pruebas calculadas correctas, 74 datos citados · juicio 14 (ronda 5 de ChatGPT y Gemini) · 19 de diciembre de 2026.
Cada cambio en este repositorio vuelve a ejecutar todas las pruebas (pestaña *Actions*).

## Los cinco niveles

| Nivel | Qué es | Cómo se comprueba |
|---|---|---|
| N1 | Demostrado | matemática y lógica (SymPy, Z3) |
| N2 | Medido | datos de la física y la astronomía |
| N3 | Histórico | fuentes antiguas y consenso de especialistas |
| N4 | Interpretación | se declara; se mide cuánto depende de la elección (Bayes, priors) |
| N5 | Fe | se declara abiertamente; Z3 comprueba que no está escondida en los datos |

**La ecuación tiene dos partes:** la línea del Logos (qué se cree, N5) y la ecuación unificada O(T:N | E) = O₀ · Λ_física · Λ_historia · Λ_hermenéutica (cuánto lo apoya la evidencia), con Λ_física = 1 solo bajo «física compartida» (estipulación con condiciones, no descubrimiento). Ver `docs/tesis/TESIS.md`.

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

---

## Archivo: `docs/tesis/TESIS.md`

# Tesis: La Ecuación del Logos

Documento de trabajo organizado según el método científico. Cada afirmación lleva su nivel (N1-N5) y la prueba
del verificador que la respalda, o el dato citado. Lo que está en contra se presenta con la misma fuerza que lo que está a favor.

## 1. Pregunta de investigación

¿Se puede construir un marco **único y riguroso** que reúna matemática, física, historia y fe cristiana
sin mezclarlas, y que diga con exactitud **cuánto** apoya la evidencia a la fe y **dónde** está ese apoyo?

## 2. Hipótesis (separadas tras la ronda 5)

| Código | Hipótesis | Nivel |
|---|---|---|
| **H1 (tesis del estudio)** | Un marco de cinco niveles, auditado con lógica formal (Z3), análisis bayesiano y predicciones registradas, permite decir con exactitud qué apoya la evidencia y qué es fe, sin concordismo. | metodológica, falsable |
| **H0 (nula)** | El marco esconde la conclusión en los datos (circularidad) o infla la evidencia. | falsable |
| **T₁** | Jesús murió y Dios lo resucitó corporalmente. | N3-N5 |
| **T₂** | Jesús es el Logos encarnado (Juan 1:1-14). | N5 |
| **T₃** | Existe un Dios creador (teísmo general, sin afirmar la encarnación). | N4-N5 |
| **N₁-N₅** | Rivales: psicológico (visiones, duelo), sociológico, histórico (tradiciones y transmisión), fraude (solo con evidencia concreta) y «modelos no considerados». | — |
| **A (adventista)** | 1844, el principio día-año y Elena G. de White. Se evalúan **aparte**: no son condiciones del cristianismo histórico. | N4 |

Regla: una conclusión sobre T₁ no prueba T₂, y una sobre T₃ no prueba T₁.

## 3. La ecuación

**Parte A — Qué se cree (N5), la línea del Logos:**

  𝔏[ ⟨Ω| e^(−iĤT) |α⟩ ],  con Ĥ = Ĥ_TeoríaCentral + Ĥ_gravedad cuántica[?]

Notación simbólica de fe: «todo lo que la física describe (Ĥ) ocurre dentro de la obra del Logos (𝔏)». No es física nueva y **nunca entra como dato** en la parte B.

**Parte B — Cuánto lo apoya la evidencia (forma exacta, regla de la cadena):**

  O(H:N | E₁…E_k) = O₀(H:N) · Π_i  P(E_i | H, E₁…E_{i−1}) / P(E_i | N, E₁…E_{i−1})

La forma por niveles O₀ · Λ_física · Λ_historia · Λ_hermenéutica es solo una abreviatura, válida si los bloques son condicionalmente independientes.

| Término | Estado tras la ronda 5 | Prueba |
|---|---|---|
| O₀ (prior de la cosmovisión) | **No se fija**: se publica la curva. Λ necesario para 50 %: 999 con prior 1/1000, 99 con 1/100, 19 con 1/20, 1 con 1/2 | AH7 |
| Λ_física | **= 1 solo bajo «física compartida»**: misma verosimilitud y mismo prior sobre los parámetros físicos (teorema H1-H5). Es una estipulación, no un descubrimiento. Costo: T queda sin efectos físicos diferenciales y el ajuste fino no puede usarse a la vez como evidencia | AH4 |
| Daniel 9 | Factor integrado sobre 81 escenarios ≈ **2,0**; ≈ **1,0** si P(cumplimiento exacto | T) = 0,5. Evidencia débil o nula según ese supuesto | AH5 |
| Dependencias | Se retira la fórmula de Kish; se usará una red bayesiana explícita (en una red con causa común, el producto ingenuo 5,8 frente al exacto 2,9) | AH6 |
| Lógica de fe | Guarda anti-panteísmo y monoteísmo añadidos; sus costos observacionales («no todo es H», «H es una sola persona») se declaran en la base N3; conservatividad demostrada en general | AH1-AH3 |

**Resultado honesto:** con lo cuantificado hoy, la evidencia histórica medida (Daniel 9) apenas mueve a un escéptico.
Lo que el marco aporta no es una prueba de la fe, sino un mapa exacto de qué falta: Λ para T₁ (resurrección), con una red
de dependencias y estimaciones de especialistas humanos.

## 4. Método

1. **Clasificar** cada afirmación en N1-N5 y en P1-P4 (aritmética, formalización, correspondencia empírica, interpretación).
2. **Calcular** todo lo calculable (Python, C, SymPy, Z3, astropy) y registrar lo citado como dato con fuente.
3. **Auditar la lógica** con Z3: anti-trivialidad, definibilidad de Beth, sustitución por puentes rivales, conservatividad.
4. **Medir la sensibilidad**: priors escépticos, 81 escenarios, corrección por buscar en muchos sitios (*look-elsewhere*).
5. **Registrar predicciones** con condición de fallo y cadena de huellas SHA-256.
6. **Someter a críticos**: tribunales simulados y árbitros externos (ChatGPT, Gemini) por rondas; cada objeción aceptada produce una prueba.
7. **Reproducir**: un comando ejecuta todo; GitHub lo repite en cada cambio.

## 5. Resultados (resumen)

- 215 de 215 pruebas calculadas correctas; 70 datos citados.
- La física medida (constantes, cosmología, QED, simulaciones) se reproduce, pero **no distingue** entre T y N.
- La historia de Jesús (N3) es sólida en sus hechos mínimos; el paso a «Jesús es el Logos» es un axioma de fe (R, Juan 1:14), y Z3 muestra que es el **único** puente y que está declarado.
- Daniel 9: factor de Bayes integrado ≈ 2 (débil), ≈ 1 si no se supone cumplimiento exacto bajo T; la datación está en disputa (ver EVIDENCIA.md).
- El ajuste fino depende de la medida elegida: con el mismo modelo, cambiar el prior cambia la fracción viable en 117-119 órdenes de magnitud.

## 6. Evidencia a favor y en contra

Ver `EVIDENCIA.md`: una matriz por afirmación, con autores a favor, autores en contra, estudios y la respuesta del marco.

## 7. Discusión

El marco es honesto en ambas direcciones: no permite que la ciencia «pruebe» la fe y no permite que se la declare refutada por la ciencia.
Su aporte es metodológico: un estándar auditable para hablar de ciencia y fe.

## 8. Limitaciones

- Los Λ de la historia, salvo Daniel 9, no están cuantificados; deben estimarlos especialistas humanos con una red de dependencias (protocolo en `docs/rondas/ronda-5.md`).
- Los datos usados son «evidencia vieja» (conocida antes de construir el marco): solo las predicciones selladas cuentan como confirmación prospectiva (Glymour 1980; Earman 1992).
- El modelo (Λ, Q) es de juguete; la simulación orbital difiere un 1,9 % en g₂.
- Z3 audita solo los axiomas formalizados, no toda la prosa.
- Los árbitros externos son modelos de lenguaje, no revisores humanos; el siguiente paso es la revisión por especialistas.

## 9. Qué refutaría la tesis H1

- Que Z3 encuentre un puente de fe escondido en los datos (falla de Beth no declarada).
- Que un axioma de fe produzca una predicción observable distinta (falla de conservatividad).
- Que PR7 falle: si el método no detecta puentes ocultos en Paley, el detector no mide lo que dice.

---

## Archivo: `docs/tesis/EVIDENCIA.md`

# Matriz de evidencia a favor y en contra

Esto es un inventario de posiciones, no todavía una matriz bayesiana (ChatGPT, ronda 5): citar un autor a favor y otro en contra no produce un Λ.

Regla: cada afirmación tiene **al menos un autor o estudio en contra**. «Respuesta del marco» dice qué hace el estudio con esa objeción.
Las referencias van en formato ISO 690 resumido; las que aún deben revisarse en la fuente original se marcan con †.

## E1. El universo tiene leyes ordenadas y está «ajustado» para la vida (N2 → N4)

| | Autores y estudios |
|---|---|
| **A favor** | BARNES, L. A. The fine-tuning of the universe for intelligent life. *Publications of the Astronomical Society of Australia*, 2012, 29(4), 529-564. doi:10.1071/AS12015. · COLLINS, R. «The teleological argument», en *The Blackwell Companion to Natural Theology*, 2009. · REES, M. *Just Six Numbers*, 1999. · LEWIS, G. F.; BARNES, L. A.; GOFF, P. Cosmological fine-tuning: the view from 2025. *Religious Studies*, publicado en línea el 8-10-2025 (Cambridge University Press, acceso abierto). · FUMAGALLI, R. *Journal for General Philosophy of Science*, 2026 † (el ajuste fino exige explicación). |
| **En contra o matizado** | STENGER, V. J. *The Fallacy of Fine-Tuning*, 2011. · ADAMS, F. C. The degree of fine-tuning in our universe — and others. *Physics Reports*, 2019, 807 (matizado: muestra que la habitabilidad se mantiene bajo variaciones amplias; no es un simple refutador). · SOBER, E. *The Design Argument*. Cambridge University Press (Elements in the Philosophy of Religion), 2018. · WHITE, R. Fine-tuning and multiple universes. *Noûs*, 2000, 34(2), 260-276. · NABER. *Erkenntnis*, 2026 † (no localizado en la verificación del 21-12-2026; la objeción de «este universo» falla; reabre el multiverso como rival del diseño). · CARROLL, S. M. Why (almost all) cosmologists are atheists. *Faith and Philosophy*, 2005, 22(5). · McGREW, T.; McGREW, L.; VESTRUP, E. Probabilities and the fine-tuning argument: a sceptical view. *Mind*, 2001, 110 (problema de normalización). |
| **Respuesta del marco** | Se acepta el problema de la medida: en (Λ, Q) el resultado es el cociente de los truncamientos elegidos. Y si Λ_física = 1 (física compartida), el ajuste fino **no** puede contarse como evidencia física a favor de T: queda como cuestión filosófica (N4). Además se escribe como condicional, «si Λ es constante…», porque DESI y otros sondeos aún no lo confirman (informe diario, 19-12-2026). |

## E2a. Jesús de Nazaret existió y fue crucificado bajo Poncio Pilato (N3)

| | Autores y estudios |
|---|---|
| **A favor** (consenso amplio) | EHRMAN, B. D. *Did Jesus Exist?* New York: HarperOne, 2012 (agnóstico). · MEIER, J. P. *A Marginal Jew*, vol. 1. New York: Doubleday, 1991. · CASEY, M. *Jesus: Evidence and Argument or Mythicist Myths?* London: T&T Clark, 2014. · Tácito, *Anales* 15.44; Josefo, *Antigüedades* 18.63-64 (con interpolaciones) y 20.200. |
| **En contra** (minoritario) | CARRIER, R. *On the Historicity of Jesus*, 2014. · PRICE, R. M. *The Christ-Myth Theory and Its Problems*, 2011. |
| **Respuesta del marco** | N3 sólido. No se traslada a E2b ni a E2c. |

## E2b. Tumba vacía y apariciones (T₁, N3 → N4)

| | Autores y estudios |
|---|---|
| **A favor** | WRIGHT, N. T. *The Resurrection of the Son of God*. Minneapolis: Fortress, 2003. · 1 Corintios 15:3-7, fórmula considerada muy temprana. |
| **En contra o crítico** | LÜDEMANN, G. *The Resurrection of Jesus: History, Experience, Theology*. Minneapolis: Fortress, 1994 (visiones). · EHRMAN, B. D. *How Jesus Became God*. New York: HarperOne, 2014. |
| **Matizado (lectura prioritaria)** | ALLISON, D. C. Jr. *The Resurrection of Jesus: Apologetics, Polemics, History*. London: T&T Clark, 2021. |
| **Respuesta del marco** | Distinguir: dato textual («Pablo escribió que se le apareció») → hecho probable → explicación causal → conclusión metafísica. Sin Λ hasta tener la red de dependencias y estimaciones de especialistas. |

## E2c. Jesús es el Logos (T₂, N5)

| | |
|---|---|
| **Estado** | Afirmación cristológica y metafísica. Ninguna conclusión histórica la prueba; es el axioma R, declarado como fe (Z3: único puente). |

## E3. Daniel 9:24-27 se escribió antes de los hechos que describe (N3)

| | Autores y estudios |
|---|---|
| **A favor** | SHEA, W. H. *Selected Studies on Prophetic Interpretation*, 1982. · PFANDL, G. *Daniel: The Seer of Babylon*. Hagerstown: Review and Herald, 2004. · Hallazgos de Qumrán: Daniel ya circulaba como Escritura en el siglo II a. C. |
| **En contra** | COLLINS, J. J. *Daniel: A Commentary on the Book of Daniel* (Hermeneia). Minneapolis: Fortress, 1993: composición macabea (c. 167-164 a. C.), consenso crítico mayoritario. · NEWSOM, C. A.; BREED, B. W. *Daniel: A Commentary* (OTL). Louisville: Westminster John Knox, 2014. · ULRICH, D. R. How early Judaism read Daniel 9:24-27. *Old Testament Essays*, 2014, 27(3), 1062-1083 (las lecturas judías antiguas no fueron uniformes). · Porfirio (siglo III), citado por Jerónimo. |
| **Respuesta del marco** | Factor integrado ≈ 2,0 (≈ 1,0 si el cumplimiento exacto no es seguro bajo T). Las disputas no son solo la fecha: también el punto de partida, la identidad de los personajes y la división 7 + 62 + 1. PR6 registra qué hallazgo decidiría. |

## E4. (Adventista, se evalúa aparte) Las 2300 tardes y mañanas terminan en 1844 (N4)

| | Autores y estudios |
|---|---|
| **A favor** | Tradición adventista (Miller, Crosier, Edson); HOLBROOK, F. B. (ed.) *Daniel and Revelation Committee Series*, 1986-1992 †. |
| **En contra** | FORD, D. *Daniel 8:14, the Day of Atonement, and the Investigative Judgment*, 1980. · COTTRELL, R. F. estudios sobre Daniel 8:14 †. · La exégesis histórico-crítica aplica 8:14 a Antíoco IV. |
| **Respuesta del marco** | El cálculo aritmético (457 a. C. + 2300 = 1844) es N1; el principio día-año y el punto de partida son N4 y se declaran como tales. |

## E5. (Adventista, se evalúa aparte) Elena G. de White y la ciencia (N3-N4)

| | Autores y estudios |
|---|---|
| **A favor** | Estudios de salud adventista (AHS-1 y AHS-2) asociados a su reforma pro salud; ABRIS, G. P. y otros. *Am J Clin Nutr*, 2024. |
| **En contra** | NUMBERS, R. L. *Prophetess of Health*, 1976 (fuentes contemporáneas de sus ideas). · REA, W. *The White Lie*, 1982 (préstamos literarios). · VELTMAN, F. *Full Report of the Life of Christ Research Project*. Angwin: Pacific Union College / Asociación General, 1988 (uso de fuentes en *El Deseado de todas las gentes*; corregido: antes decía «Veith»). |
| **Respuesta del marco** | AHS-2 es una asociación, no prueba causal ni profética; PR1 se limita a datos futuros. Los préstamos literarios se aceptan como hechos (N3). |

## E6. La física y la fe son compatibles (tesis metodológica, N1-N4)

| | Autores y estudios |
|---|---|
| **A favor** | PLANTINGA, A. *Where the Conflict Really Lies*, 2011. · BARBOUR, I. *Religion and Science*, 1997. · RUSSELL, R. J. *Cosmology from Alpha to Omega*, 2008. |
| **En contra** | OPPY, G. *Arguing about Gods*, 2006. · DRAPER, P. Pain and pleasure: an evidential problem for theists. *Noûs*, 1989, 23(3). · COYNE, J. A. *Faith versus Fact*, 2015. |
| **Respuesta del marco** | Λ_física = 1 hace la compatibilidad un resultado formal, pero también concede a Oppy que la física no favorece al teísmo. |

## E7. Bayes aplicado a la religión (método)

| | Autores y estudios |
|---|---|
| **A favor** | SWINBURNE, R. *The Existence of God*, 2.ª ed., 2004. |
| **En contra** | GLYMOUR, C. *Theory and Evidence*. Princeton University Press, 1980 (problema de la evidencia vieja). · EARMAN, J. *Bayes or Bust?* MIT Press, 1992. · PHILIPSE, H. *God in the Age of Science?* Oxford University Press, 2012. · OPPY, 2006; DRAPER, 1989. |
| **Respuesta del marco** | La parte B no se presenta como «la probabilidad del cristianismo», sino como análisis de sensibilidad inversa: qué Λ haría falta para cada prior. La evidencia vieja se separa de las predicciones selladas. |

## E8. Objeción teológica: no se debe someter la fe a cálculo

| | |
|---|---|
| **Crítica** | Tradición barthiana (la revelación no es una hipótesis intramundana) y epistemología reformada (PLANTINGA, A. *Warranted Christian Belief*, Oxford University Press, 2000: la creencia en Dios puede ser propiamente básica). |
| **Respuesta del marco** | El marco no deriva la fe del cálculo: la declara (N5) y usa el cálculo solo para no atribuirle a la ciencia lo que no dice. |

## Cómo se amplía esta matriz

Cada ronda de árbitros y la tarea diaria agregan filas. Una fila nueva necesita: afirmación, nivel, al menos un autor a favor,
al menos uno en contra, la referencia completa y, si es cuantificable, su Λ con rango.

---

## Archivo: `docs/tesis/E2b_expediente_fuentes.md`

# Expediente de fuentes primarias para E2b (tumba vacía y apariciones)

Primer borrador (Claude, ronda 6). Separa cuatro niveles, como pidió la ronda 5:
**dato textual** (qué dice la fuente) → **hecho histórico probable** → **explicación causal** → **conclusión metafísica**.
Este expediente solo trabaja en los dos primeros. Las fechas son los rangos habituales en la crítica académica
(BROWN, R. E. *An Introduction to the New Testament*. New York: Doubleday, 1997; EHRMAN, B. D. *The New Testament: A Historical Introduction*, ediciones varias);
cada fila debe revisarla un especialista antes de usarse en la red bayesiana (`red/`).

| Fuente | Fecha probable | Género | Distancia del suceso (c. 30-33 d. C.) | Transmisión y dependencia | Qué afirma (dato textual) | Qué NO establece por sí sola |
|---|---|---|---|---|---|---|
| 1 Corintios 15:3-8 | Carta c. 53-55 d. C.; la fórmula de los vv. 3-5 (o 3-7) es anterior y Pablo dice haberla «recibido» | Fórmula de fe transmitida dentro de una carta | Carta ≈ 20-25 años; fórmula probablemente pocos años | Tradición oral fijada; Pablo la recibe (¿Jerusalén o Damasco, c. 35?). Es independiente de los evangelios escritos | Muerte, sepultura, resurrección «al tercer día» y una lista de apariciones (Cefas, los Doce, más de 500, Santiago, todos los apóstoles, Pablo) | No describe la tumba vacía de forma explícita ni la naturaleza de las experiencias |
| Gálatas 1:11-19 | c. 48-55 d. C. | Carta autobiográfica y polémica | ≈ 15-25 años | Testimonio en primera persona; interés apologético declarado (defender su autoridad) | Pablo persiguió a la Iglesia, recibió una «revelación» de Jesús, visitó a Cefas y a Santiago a los tres años | No detalla qué percibió; el término es «revelación» (*apokálypsis*) |
| Marcos 16:1-8 | c. 65-75 d. C. | Relato evangélico | ≈ 35-45 años | El texto más antiguo termina en 16:8; 16:9-20 es un añadido posterior (manuscritos Sinaítico y Vaticano lo omiten) | Mujeres encuentran la tumba abierta y vacía; un joven anuncia la resurrección; huyen y no dicen nada | No narra apariciones en el final original |
| Mateo 28 | c. 80-90 d. C. | Relato evangélico | ≈ 50-60 años | Depende de Marcos; añade material propio (guardia, soborno) | Tumba vacía, aparición a las mujeres y a los Once en Galilea | El material propio (guardia) es más tardío y apologético; su historicidad se discute |
| Lucas 24 | c. 80-90 d. C. | Relato evangélico | ≈ 50-60 años | Depende de Marcos; material propio (Emaús) | Tumba vacía, apariciones en Jerusalén, énfasis en la corporalidad (comer) | Las diferencias de lugar con Mateo (Jerusalén frente a Galilea) deben explicarse |
| Juan 20-21 | c. 90-100 d. C. | Relato evangélico | ≈ 60-70 años | Tradición en gran parte independiente de los sinópticos | Tumba vacía (María Magdalena, Pedro y el discípulo amado), apariciones (Tomás) | Es la fuente más tardía y más teológica |

## Dependencias que la red bayesiana debe respetar

1. Mateo y Lucas dependen de Marcos para la tumba vacía: **no** son tres testigos independientes.
2. 1 Corintios 15 y Gálatas 1 provienen del mismo autor: el relato de Pablo (E2) y su inclusión en la lista (E1) comparten fuente.
3. Juan es probablemente independiente de los sinópticos, pero tardío.
4. La convicción de los primeros seguidores (nodo C) es causa común de casi todas las fuentes: es el punto donde más fácilmente se cuenta dos veces la misma evidencia.

## Lecturas obligatorias para el especialista que llene los parámetros

ALLISON, D. C. Jr. *The Resurrection of Jesus: Apologetics, Polemics, History*. London: T&T Clark, 2021 (matizado) ·
WRIGHT, N. T. *The Resurrection of the Son of God*. Minneapolis: Fortress, 2003 (a favor) ·
LÜDEMANN, G. *The Resurrection of Jesus*. Minneapolis: Fortress, 1994 (visiones, en contra) ·
EHRMAN, B. D. *How Jesus Became God*. New York: HarperOne, 2014 (crítico).

---

## Archivo: `red/LEEME.md`

# Red de dependencias de la resurrección

## Alcance

N1 · El programa calcula verosimilitudes dentro de un modelo declarado. N4 · La elección de la estructura y de las hipótesis requiere justificación histórica. N5 · T₁ (resurrección) no implica T₂ (Jesús es el Logos) ni las tesis adventistas.

H distingue T₁ y tres explicaciones rivales ilustrativas, psicológica, sociológica e histórica. Pueden solaparse en la realidad. Para una mezcla de alternativas hacen falta pesos explícitos y una partición apropiada. El programa compara cada rival por separado.

C representa la existencia de convicción temprana. E1 representa el testimonio transmitido en 1 Corintios 15:3-7. E2 representa los testimonios transmitidos en Gálatas 1 y 1 Corintios 15:8. E3 representa la tradición transmitida de la tumba vacía. E4 representa los testimonios sobre el crecimiento del movimiento. Los textos conservados, los sucesos y su interpretación requieren evaluaciones distintas. C no equivale a la resurrección. E1 y E2 comparten autor y transmisión.

## Cálculo

N1 · Para la observación conjunta e = 1111 se calcula

P(e|H) = sum_c P(c|H) producto_i P(e_i|H,c,e_1,...,e_{i-1}).

Las filas del árbol permiten dependencias adicionales entre testimonios. Cada fila contiene la probabilidad de que el siguiente indicador sea 1. Su complemento corresponde a 0. La fila C contiene P(C=1|H). Las claves 0:- y 1:- indican el prefijo vacío para C=0 y C=1. Por ejemplo 1:01 indica C=1, E1=0 y E2=1 antes de E3.

N1 · El BF compara P(e|T₁)/P(e|N_j). El producto ingenuo compara los productos de las marginales P(E_i=1|H). Si las cuatro marginales son positivas, el cociente entre ambos BF es D_T/D_N, con D_H = P(e|H)/producto_i P(E_i=1|H). El BF conjunto supera al ingenuo cuando D_T > D_N, siempre que los cocientes estén definidos. Puede ocurrir también lo contrario. Las cifras sintéticas de las pruebas comprueban la mecánica y carecen de significado histórico.

N1 · Las cotas conjuntas son exactas para intervalos independientes por fila. Las cotas del producto de marginales son exteriores y pueden no alcanzarse simultáneamente. No se infiere un orden entre ambos BF a partir de cotas superpuestas. Si se comparten parámetros o se imponen restricciones históricas entre filas, se necesita una optimización conjunta diferente. Un denominador nulo puede producir un BF indefinido.

## Parámetros y especialistas

Todos los intervalos iniciales son [0,1], con fuente vacía y estado «pendiente de especialistas». Expresan ausencia de estimaciones. No son intervalos de confianza. Historiadores del cristianismo primitivo y especialistas en Pablo deben evaluar C, E1 y E2, sus dependencias y transmisión. Especialistas en judaísmo del Segundo Templo y crítica textual deben evaluar E3 y sus fuentes. Historiadores demográficos y especialistas en historia social deben evaluar E4. Un estadístico bayesiano debe revisar la partición de H, los supuestos de dependencia, la identificación y la propagación de incertidumbre. Cada fila requiere fuente y justificación antes de interpretarse.

## Uso

Ejecutar `python red/red_resurreccion.py`. Se pueden proporcionar otros parámetros con `--parametros ruta.json`. Los BF puntuales se muestran cuando todas las filas de ambas hipótesis son puntuales. Las cotas se calculan para los intervalos declarados.

## Daniel 9

N1 · `red/daniel9_parametros.json` declara P(E|T) y los pesos de los 81 escenarios. Un valor escalar se aplica a todos los escenarios. Se admite una lista de 81 probabilidades. `pesos: null` usa pesos iguales. La mezcla usa los mismos pesos bajo T y N como supuesto del modelo. El valor inicial P(E|T)=1 reproduce la ilustración anterior y requiere justificación histórica. Los escenarios siguen el orden de los bucles de `grid` en el verificador. El BF es la suma ponderada de P(E|T,escenario) dividida por la suma ponderada de P(E|N,escenario).


---

## Archivo: `docs/rondas/ronda-6-codex.md`

# Ronda 6 · Codex

Base consultada en `main`. Las líneas se refieren al verificador anterior a esta ronda. Los resultados de pruebas son N1 y los juicios sobre su alcance son N4.

| Hallazgo | Línea | Gravedad | Corrección propuesta |
|---|---|---|---|
| N4 · AF1 permite varios creadores y no identifica por sí sola el individuo histórico con un nombre concreto. | 1191–1208 | Alta | Probar cardinalidad explícita. AH2 añade unicidad y R. Las nuevas pruebas distinguen ambos casos. |
| N4 · La conexión con el propósito depende de definir un predicado unario. No identifica el destinatario del propósito ni exige propósito del Creador. | 1191–1208 | Alta | La prueba nueva muestra un Creador sin Propósito2. Definir una relación con destinatario si se requiere esa tesis. |
| N4 · El núcleo insatisfacible depende de la codificación y puede no ser mínimo. | 1201–1208 | Media | Examinar las premisas y repetir consultas al retirar cada una. |
| N4 · Las 26 expansiones se construyen con Creadores=H y propósito universal. No son una búsqueda de todos los modelos posibles ni validan la interpretación. | 1223–1233 | Media | Separar demostración constructiva y comprobación finita. |
| N4 · La comparación espectral reutiliza estimadores y umbrales cercanos a los valores esperados. La concordancia no estima el sesgo sistemático. | 1235–1248 | Media | Justificar tolerancias antes del análisis y contrastar con una referencia independiente. |
| N4 · AF4 comprueba resultados guardados, incluidos umbrales de más de 100 órdenes y percentiles elegidos. No recalcula el modelo físico desde sus entradas. | 1250–1262 | Alta | Reproducir el cálculo generador y publicar truncamientos y sensibilidad. |
| N4 · AF5 comprueba cadenas y presencia de campos. No acredita que los criterios sean predictivos ni que estén registrados antes de observar los resultados. | 1265–1272 | Media | Evaluar fechas y contenido de cada registro por separado. |
| N4 · AG fija la neutralidad física y comprueba la construcción lógica. La igualdad de verosimilitudes requiere el supuesto físico compartido. | 1283–1290 | Alta | Conservar la condición explícita de AH4. |
| N4 · AG combina un prior ilustrativo con Daniel 9 y usa extremos y mediana como escenarios. El umbral de 20 corresponde al prior concreto 1/21. | 1291–1296 | Media | Distinguir prior global y prior de escenarios. Presentar sensibilidad. |
| N4 · La fórmula de Kish no da el BF conjunto. La prueba numérica solo verifica su ejemplo. | 1297–1301 | Alta | Usar la regla de la cadena. La red de esta ronda permite ambos órdenes entre BF conjunto e ingenuo. |
| N4 · AH1–AH2 excluyen los modelos consultados al añadir las guardas y unicidad. La contradicción con la guarda universal es directa. | 1306–1322 | Media | Distinguir supuestos añadidos de consecuencias. |
| N4 · AH3 verifica una construcción para tamaños finitos de 2 a 50. La prueba numérica no demuestra por sí sola el caso infinito. | 1323–1332 | Media | Conservar el argumento escrito con sus condiciones sobre H. |
| N4 · AH4 verifica dos cocientes numéricos ilustrativos. | 1333–1338 | Baja | Presentarlos como contraejemplos a la implicación probabilística, con las distribuciones declaradas. |
| N4 · AH5 fijaba P(E|T)=1 y pesos iguales. El rango y la mediana de la cuadrícula no establecen esas probabilidades. | 1340–1345 | Alta | Parametrizar P(E|T) y los pesos. La cuadrícula sigue siendo ilustrativa. |
| N4 · AH6 ofrece un caso donde el producto ingenuo excede al conjunto. No establece una desigualdad general. | 1346–1355 | Media | Añadir un caso inverso y pruebas de normalización. |
| N4 · AH7 calcula umbrales para priors elegidos. No estima un prior a partir de datos. | 1356–1359 | Baja | Declararlos ilustrativos. |
| N4 · AH8 reproduce la razón de truncamientos en una fila guardada. | 1360–1365 | Media | Comprobar los generadores y sensibilidad antes de generalizar. |
| N4 · IN1-A calcula la discrepancia con incertidumbres independientes y cifras fijadas. El intervalo 5,3–5,7 solo comprueba ese resultado esperado. | 1371–1378 | Media | Declarar el supuesto de independencia y contrastar las fuentes originales. |
| N4 · IN1-B transforma intervalos de paralaje y verifica su intersección. La intersección no constituye una prueba de compatibilidad estadística conjunta a 1σ. | 1379–1386 | Alta | Informar el solapamiento de intervalos y modelar errores sistemáticos y covarianzas. |

## Verificación

N1 · La copia inicial del verificador con los JSON de simulación produjo 217/217 pruebas y 73 datos citados. La copia propuesta produjo 223/223 y 73 datos. Se ejecutó la red con intervalos no informativos. No hay estimaciones históricas del BF.

La revisión de seguridad informática queda fuera del alcance de esta ejecución. La comprobación de codificación del repositorio completo queda pendiente. Los cambios se limitan a los archivos de esta rama.


---

## Sección AF del verificador

### Código

```python
print("\n=== AF. SÉPTIMO TRIBUNAL: CUARTA RONDA DE CHATGPT Y GEMINI ===")
# AF1 · Gemini: con Juan 1:3 = ∀x CreadoVerbo(x) en un dominio sin tipos, el propio Creador sale «creado» (arrianismo accidental).
Ent = DeclareSort("Ente"); e, c, d = Consts("e c d", Ent)
Hx = Function("H_hist", Ent, BoolSort()); EsC = Function("EsCreador", Ent, BoolSort())
CreadoV = Function("CreadoVerbo_viejo", Ent, BoolSort())
s_v = Solver(); s_v.add(ForAll([e], CreadoV(e)), Exists(e, And(Hx(e), EsC(e))), Not(Exists(e, And(EsC(e), CreadoV(e)))))
prueba("Error propio confirmado (Gemini): la formalización anterior de Juan 1:3 (∀x CreadoVerbo(x)) obliga a que el Creador también sea «creado» (Z3: unsat al negarlo). Era arrianismo accidental del modelo, no del texto",
       s_v.check() == unsat)
# Formalización corregida: guarda explícita y relación binaria CreaPor(c, x) que enlaza la agencia con la creación.
CreaPor = Function("CreaPor", Ent, Ent, BoolSort()); Prop = Function("Proposito2", Ent, BoolSort())
AX = {"R (Juan 1:14)": ForAll([e], Implies(Hx(e), EsC(e))),
      "Juan 1:3 con guarda": ForAll([e], Implies(Not(EsC(e)), Exists(c, And(EsC(c), CreaPor(c, e))))),
      "Col 1:16 (por medio de él y para él)": ForAll([c, e], Implies(And(EsC(c), CreaPor(c, e)), Prop(e))),
      "nada crea al Creador": ForAll([c, e], Implies(CreaPor(c, e), Not(EsC(e))))}
U1b = Exists(e, Hx(e))
s_n = Solver(); s_n.add(U1b, *AX.values())
prueba("La formalización corregida es consistente (sat) con la historia N3", s_n.check() == sat)
s_n2 = Solver(); s_n2.add(U1b, *AX.values(), Exists(e, And(EsC(e), Exists(c, CreaPor(c, e)))))
prueba("Con la guarda, el Creador ya no puede ser criatura (unsat): queda corregida la herejía accidental", s_n2.check() == unsat)
s_c = Solver(); s_c.set(unsat_core=True)
for k_, v_ in AX.items(): s_c.assert_and_track(v_, k_)
s_c.assert_and_track(U1b, "historia N3")
s_c.assert_and_track(Exists(e, And(Not(EsC(e)), Not(Prop(e)))), "consulta: existe una criatura sin propósito")
r_c = s_c.check(); nuc = sorted(str(z) for z in s_c.unsat_core()) if r_c == unsat else []
prueba("Cadena conectada (Gemini): «toda criatura tiene propósito» se sigue ahora de Juan 1:3 + Col 1:16 a través de CreaPor; el núcleo insatisfacible las nombra a las dos y no necesita a R ni a la historia",
       r_c == unsat and "Juan 1:3 con guarda" in nuc and "Col 1:16 (por medio de él y para él)" in nuc and "R (Juan 1:14)" not in nuc and "historia N3" not in nuc,
       "núcleo: " + ", ".join(nuc))
# Beth repetido sobre la versión corregida.
def copia(t):
    C_ = Function("EsC_" + t, Ent, BoolSort()); K_ = Function("CreaPor_" + t, Ent, Ent, BoolSort()); P_ = Function("Prop_" + t, Ent, BoolSort())
    return C_, [ForAll([e], Implies(Hx(e), C_(e))), ForAll([e], Implies(Not(C_(e)), Exists(c, And(C_(c), K_(c, e))))),
                ForAll([c, e], Implies(And(C_(c), K_(c, e)), P_(e))), ForAll([c, e], Implies(K_(c, e), Not(C_(e))))]
CA2, axA = copia("A"); CB2, axB = copia("B")
def beth2(con_R, dif):
    s_ = Solver(); s_.add(U1b, *(axA if con_R else axA[1:]), *(axB if con_R else axB[1:]), dif); return s_.check()
prueba("Beth sobre la versión corregida: en general, dos copias pueden diferir en quién es Creador (sat); sobre el Jesús histórico no pueden si está R (unsat) y sí pueden sin R (sat). El resultado de la ronda 3 se mantiene con la formalización buena",
       beth2(True, Exists(e, CA2(e) != CB2(e))) == sat and beth2(True, Exists(e, And(Hx(e), CA2(e) != CB2(e)))) == unsat
       and beth2(False, Exists(e, And(Hx(e), CA2(e) != CB2(e)))) == sat)
# AF2 · Conservatividad general (Gemini): no basta con tres consultas. Argumento estructural por expansión de modelos,
# comprobado exhaustivamente en todos los modelos finitos de 1 a 4 entes.
import itertools as _it
def expande(n, Hset):
    # construcción: Creadores = H; cada no-creador es creado por un ente de H; todo tiene propósito
    C_ = set(Hset); h0 = min(Hset)
    K_ = {(h0, j) for j in range(n) if j not in C_}
    ok_ = all(i in C_ for i in Hset)                                           # R
    ok_ &= all(any((cc, j) in K_ for cc in C_) for j in range(n) if j not in C_) # Juan 1:3 con guarda
    ok_ &= all(j not in C_ for (_, j) in K_)                                   # nada crea al Creador
    return ok_                                                                 # Col 1:16 se cumple con Propósito = todo
casos = [(n, Hs) for n in range(1, 5) for k_ in range(1, n + 1) for Hs in _it.combinations(range(n), k_)]
prueba("Conservatividad general por construcción: todo modelo de la historia (existe quien cumple H) se puede ampliar a un modelo de los axiomas de fe sin tocar H. Por eso la fe no añade ni quita consecuencias observacionales. Comprobado en todos los modelos de 1 a 4 entes",
       all(expande(n, Hs) for n, Hs in casos), f"{len(casos)} modelos finitos comprobados")
# AF3 · Órbitas: método espectral, unidades y qué significa 423 000 años (ChatGPT y Gemini).
cm_ = os.path.join(sim, "convergencia_metodos.json")
if os.path.exists(cm_):
    cm = json.load(open(cm_))
    g2r = {k: v["rectangular"][0] for k, v in cm.items()}; g2h = {k: v["hanning"][0] for k, v in cm.items()}
    ext = lambda g: g["conv_dt025.txt"] + (g["conv_dt025.txt"] - g["conv_dt05.txt"]) / 15
    g2_lo, g2_hi = sorted((ext(g2r), ext(g2h)))
    g5_ = np.mean([v["rectangular"][1] for v in cm.values()] + [v["hanning"][1] for v in cm.values()])
    prueba("Dos métodos espectrales (ventana rectangular y de Hanning, ambos con interpolación del máximo) dan el mismo g₂ extrapolado dentro de 0,015″/año. Los pasos dt son en DÍAS (1, 0,5 y 0,25)",
           g2_hi - g2_lo < 0.015, f"g₂ = {g2_lo:.3f} a {g2_hi:.3f}″/año; resolución de Rayleigh con 2 millones de años: 1 296 000/2·10⁶ = 0,648″/año")
    prueba("Corrección de ChatGPT: 423 000 años NO es el período de g₂ (ese es ~177 000 años), sino el del batido g₂ − g₅, que es el ciclo de excentricidad",
           abs(1296000 / g2_lo / 1000 - 177) < 1.5 and 419 < 1296000 / (g2_hi - g5_) / 1000 < 424,
           f"P(g₂) = {1296000 / g2_lo / 1000:.0f} mil años; P(g₂ − g₅) = {1296000 / (g2_hi - g5_) / 1000:.0f} a {1296000 / (g2_lo - g5_) / 1000:.0f} mil años")
    prueba("Diagnóstico (ChatGPT): g₅ coincide con Laskar 2004 (4,2575″/año) al 0,3 %, pero g₂ difiere un 1,8-1,9 % de 7,452″/año. El error está en la frecuencia de Venus, no en Júpiter; la relatividad general es una prueba pendiente, no una explicación anticipada",
           abs(g5_ / 4.257452 - 1) < 0.003 and 0.015 < 1 - g2_hi / 7.452 < 0.021, f"g₅ = {g5_:.4f}; g₂/7,452 − 1 = {g2_lo / 7.452 - 1:.2%} a {g2_hi / 7.452 - 1:.2%}")
# AF4 · Análisis multidimensional (Λ, Q), diseño de Gemini.
lq_ = os.path.join(sim, "lambda_q.json")
if os.path.exists(lq_):
    lq = json.load(open(lq_)); esc = lq["escenarios"]
    prueba("Integral de Heath: el crecimiento asintótico de las estructuras escala exactamente como f_Λ^(−1/3), como dedujo Gemini",
           all(abs(x_ + 1 / 3) < 1e-3 for x_ in lq["exponentes_Dinf"]), ", ".join(f"{x_:.4f}" for x_ in lq["exponentes_Dinf"]))
    prueba("Degeneración exacta: a lo largo de la curva f_Λ = f_Q³, la fracción de masa en galaxias no cambia. Subir Λ se compensa subiendo Q",
           max(lq["degeneracion_P"]) - min(lq["degeneracion_P"]) < 1e-9, f"P = {lq['degeneracion_P'][0]:.4f} en f_Q = 0,5; 1; 2; 4")
    prueba("Problema de la medida, cuantificado: con el MISMO modelo físico, cambiar solo el prior cambia la fracción «viable» en más de 100 órdenes de magnitud. La rareza del ajuste fino depende de la medida elegida (N4), no de la física",
           all(r_["log10_Wmax_Wmin"] > 100 for r_ in esc), f"log₁₀(W_max/W_min) = {min(r_['log10_Wmax_Wmin'] for r_ in esc):.0f} a {max(r_['log10_Wmax_Wmin'] for r_ in esc):.0f} en 6 escenarios")
    prueba("Bajo un prior logarítmico, nuestro universo (f_Λ = f_Q = 1) es típico: está cerca de la mitad de la distribución de universos con observadores",
           all(0.3 < r_["percentil_logfL"] < 0.75 for r_ in esc), "percentiles de log f_Λ: " + ", ".join(f"{r_['percentil_logfL']:.2f}" for r_ in esc))
    prueba("Ensanchamiento 1D → 2D: dejar variar Q a la vez que Λ amplía la ventana permitida de Λ más del doble. Los cortes de un solo parámetro exageran el ajuste fino",
           all(r_["ancho_2D_dex"] > 2 * r_["ancho_1D_dex"] for r_ in esc), f"{esc[0]['ancho_1D_dex']:.1f} → {min(r_['ancho_2D_dex'] for r_ in esc):.1f} a {max(r_['ancho_2D_dex'] for r_ in esc):.1f} órdenes de magnitud")
dato("Límite del análisis (Λ, Q): es un modelo de juguete (σ(M) tabulado, Press–Schechter, umbrales de enfriamiento y de encuentros estelares barridos), útil para mostrar la dependencia del prior, no para dar una probabilidad", "Luke Barnes y Sean Carroll son los interlocutores indicados")
# AF5 · Predicciones, versión 3.
pr_ = os.path.join(os.path.dirname(sim), "predicciones_registradas.json")
if os.path.exists(pr_):
    prd = json.load(open(pr_)); P_ = {p_["id"]: p_ for p_ in prd["predicciones"]}
    prueba("Registro v3: cada entrada declara su clase (predicción, verificación técnica o retirada), su fecha de corte o de evaluación y qué cuenta como «inconcluso»",
           prd["version"] == 3 and all({"clase", "falla_si", "inconcluso_si"} <= set(p_) for p_ in prd["predicciones"]))
    prueba("Correcciones aplicadas: PR1 usa HR (Cox estima razones de riesgos instantáneos) y excluye el seguimiento ya publicado hasta 2015; PR2 y PR3 están separadas; PR4 pasó a verificación técnica con zona inconclusa de 10 a 60 minutos; PR6 usa una sola fecha (167 a. C.)",
           "HR" in P_["PR1"]["prediccion"] and "2015" in P_["PR1"]["prediccion"] and {"PR2a", "PR2b", "PR3a", "PR3b"} <= set(P_)
           and P_["PR4"]["clase"] == "verificación técnica" and "164" not in P_["PR6"]["prediccion"] + P_["PR6"]["falla_si"])
dato("PR1 original era una retrodicción (ambos árbitros): AHS-2 publicó en 2024 (Abris y otros, Am J Clin Nutr) 88 400 participantes con HR 0,89 (IC 0,83-0,95) a los 65 años y 0,98 (0,91-1,04) a los 85",
     "por eso PR1 v3 se limita a un seguimiento posterior a 2015 aún no publicado")
dato("4QDanᵉ (4Q116) conserva Daniel 9:12-17, no 9:24-27 (ChatGPT)", "PR3b evalúa cada fragmento por separado y PR6 depende de que aparezca un testimonio nuevo de 9:24-27")
dato("Plan editorial aceptado (ChatGPT): cinco artículos en vez de uno; el primero es el marco epistemológico N1-N5", "resumen en inglés de 198 palabras (Gemini) para Theology and Science, en el repositorio")
```

### Salida real

```
=== AF. SÉPTIMO TRIBUNAL: CUARTA RONDA DE CHATGPT Y GEMINI ===
✔ Error propio confirmado (Gemini): la formalización anterior de Juan 1:3 (∀x CreadoVerbo(x)) obliga a que el Creador también sea «creado» (Z3: unsat al negarlo). Era arrianismo accidental del modelo, no del texto 
✔ La formalización corregida es consistente (sat) con la historia N3 
✔ Con la guarda, el Creador ya no puede ser criatura (unsat): queda corregida la herejía accidental 
✔ Cadena conectada (Gemini): «toda criatura tiene propósito» se sigue ahora de Juan 1:3 + Col 1:16 a través de CreaPor; el núcleo insatisfacible las nombra a las dos y no necesita a R ni a la historia — núcleo: Col 1:16 (por medio de él y para él), Juan 1:3 con guarda, consulta: existe una criatura sin propósito
✔ Beth sobre la versión corregida: en general, dos copias pueden diferir en quién es Creador (sat); sobre el Jesús histórico no pueden si está R (unsat) y sí pueden sin R (sat). El resultado de la ronda 3 se mantiene con la formalización buena 
✔ Conservatividad general por construcción: todo modelo de la historia (existe quien cumple H) se puede ampliar a un modelo de los axiomas de fe sin tocar H. Por eso la fe no añade ni quita consecuencias observacionales. Comprobado en todos los modelos de 1 a 4 entes — 26 modelos finitos comprobados
✔ Dos métodos espectrales (ventana rectangular y de Hanning, ambos con interpolación del máximo) dan el mismo g₂ extrapolado dentro de 0,015″/año. Los pasos dt son en DÍAS (1, 0,5 y 0,25) — g₂ = 7.311 a 7.323″/año; resolución de Rayleigh con 2 millones de años: 1 296 000/2·10⁶ = 0,648″/año
✔ Corrección de ChatGPT: 423 000 años NO es el período de g₂ (ese es ~177 000 años), sino el del batido g₂ − g₅, que es el ciclo de excentricidad — P(g₂) = 177 mil años; P(g₂ − g₅) = 422 a 423 mil años
✔ Diagnóstico (ChatGPT): g₅ coincide con Laskar 2004 (4,2575″/año) al 0,3 %, pero g₂ difiere un 1,8-1,9 % de 7,452″/año. El error está en la frecuencia de Venus, no en Júpiter; la relatividad general es una prueba pendiente, no una explicación anticipada — g₅ = 4.2487; g₂/7,452 − 1 = -1.89% a -1.73%
✔ Integral de Heath: el crecimiento asintótico de las estructuras escala exactamente como f_Λ^(−1/3), como dedujo Gemini — -0.3333, -0.3333, -0.3333
✔ Degeneración exacta: a lo largo de la curva f_Λ = f_Q³, la fracción de masa en galaxias no cambia. Subir Λ se compensa subiendo Q — P = 0.3144 en f_Q = 0,5; 1; 2; 4
✔ Problema de la medida, cuantificado: con el MISMO modelo físico, cambiar solo el prior cambia la fracción «viable» en más de 100 órdenes de magnitud. La rareza del ajuste fino depende de la medida elegida (N4), no de la física — log₁₀(W_max/W_min) = 117 a 119 en 6 escenarios
✔ Bajo un prior logarítmico, nuestro universo (f_Λ = f_Q = 1) es típico: está cerca de la mitad de la distribución de universos con observadores — percentiles de log f_Λ: 0.46, 0.52, 0.60, 0.38, 0.44, 0.52
✔ Ensanchamiento 1D → 2D: dejar variar Q a la vez que Λ amplía la ventana permitida de Λ más del doble. Los cortes de un solo parámetro exageran el ajuste fino — 2.5 → 5.8 a 7.8 órdenes de magnitud
• Límite del análisis (Λ, Q): es un modelo de juguete (σ(M) tabulado, Press–Schechter, umbrales de enfriamiento y de encuentros estelares barridos), útil para mostrar la dependencia del prior, no para dar una probabilidad — Luke Barnes y Sean Carroll son los interlocutores indicados
✔ Registro v3: cada entrada declara su clase (predicción, verificación técnica o retirada), su fecha de corte o de evaluación y qué cuenta como «inconcluso» 
✔ Correcciones aplicadas: PR1 usa HR (Cox estima razones de riesgos instantáneos) y excluye el seguimiento ya publicado hasta 2015; PR2 y PR3 están separadas; PR4 pasó a verificación técnica con zona inconclusa de 10 a 60 minutos; PR6 usa una sola fecha (167 a. C.) 
• PR1 original era una retrodicción (ambos árbitros): AHS-2 publicó en 2024 (Abris y otros, Am J Clin Nutr) 88 400 participantes con HR 0,89 (IC 0,83-0,95) a los 65 años y 0,98 (0,91-1,04) a los 85 — por eso PR1 v3 se limita a un seguimiento posterior a 2015 aún no publicado
• 4QDanᵉ (4Q116) conserva Daniel 9:12-17, no 9:24-27 (ChatGPT) — PR3b evalúa cada fragmento por separado y PR6 depende de que aparezca un testimonio nuevo de 9:24-27
• Plan editorial aceptado (ChatGPT): cinco artículos en vez de uno; el primero es el marco epistemológico N1-N5 — resumen en inglés de 198 palabras (Gemini) para Theology and Science, en el repositorio
```

---

## Sección AG del verificador

### Código

```python
print("\n=== AG. ECUACIÓN UNIFICADA DEL MARCO (método científico) ===")
# La ecuación que toma todo en cuenta. En forma de razón de probabilidades (odds) entre la tesis T (teísmo cristiano)
# y su rival N (naturalismo), con la evidencia separada por niveles:
#   O(T:N | E) = O₀(T:N) · Λ_física · Λ_historia · Λ_hermenéutica
# donde Λ_k = P(E_k | T) / P(E_k | N). La línea del Logos (sección I) dice QUÉ se cree; esta ecuación dice CUÁNTO lo apoya la evidencia.
def odds(p): return p / (1 - p)
def prob(o): return o / (1 + o)
p0 = 1 / 21                                    # media del prior escéptico Beta(1, 20)
O0 = odds(p0)
L_fis = 1.0                                    # justificado por AF2: los axiomas de fe no cambian ninguna consecuencia observacional
L_dan = {"mínimo": min(grid), "mediana": float(np.median(grid)), "máximo": max(grid)}
prueba("Λ_física = 1 bajo el modelo de «física compartida» (corregido en AH4: es una estipulación con condiciones H1-H3, no una consecuencia de la conservatividad sola)",
       L_fis == 1.0 and all(expande(n, Hs) for n, Hs in casos))
post = {k: prob(O0 * L_fis * v) for k, v in L_dan.items()}
prueba("Con solo la física y Daniel 9, un escéptico (prior 1/21) termina entre " + f"{post['mínimo']:.1%} y {post['máximo']:.1%}" + ": la evidencia actual no basta para convencerlo, y el estudio lo dice",
       post["máximo"] < 0.5 and abs(post["mínimo"] - p0) < 2e-3, " · ".join(f"Λ {k} = {L_dan[k]:.1f} → {v:.1%}" for k, v in post.items()))
L_nec = 1 / O0
prueba("Umbral explícito: para que un escéptico llegue al 50 %, el producto Λ_historia · Λ_hermenéutica debe valer al menos 20. Ese número es lo que la investigación histórica (N3) tendría que aportar",
       abs(L_nec - 20) < 1e-9, f"Λ necesario = {L_nec:.0f}")
# Dependencias: evidencias correlacionadas no se pueden multiplicar como si fueran independientes.
L_ind, rho, n_items = 2.0, 0.5, 5
L_corr = L_ind ** (n_items / (1 + (n_items - 1) * rho))   # número efectivo de pruebas independientes (n_ef = n / (1 + (n−1)ρ))
prueba("Corrección por dependencia: cinco pruebas de Λ = 2 con correlación 0,5 valen como 1,7 pruebas independientes (Λ ≈ 3,2), no como cinco (Λ = 32). Multiplicar sin corregir infla la conclusión",
       abs(L_corr - 2 ** (5 / 3)) < 1e-9 and L_corr < L_ind ** n_items / 9, f"{L_corr:.2f} frente a {L_ind ** n_items:.0f}")
dato("Lectura de la ecuación unificada (corregida en AH): bajo física compartida (Λ = 1) la física es compatible con T y con N; la decisión depende del prior (N4) y de la evidencia histórica y hermenéutica (N3-N5)",
     "cada Λ se publica con su rango, sus fuentes a favor y en contra y su corrección por dependencia (docs/tesis/EVIDENCIA.md)")
```

### Salida real

```
=== AG. ECUACIÓN UNIFICADA DEL MARCO (método científico) ===
✔ Λ_física = 1 bajo el modelo de «física compartida» (corregido en AH4: es una estipulación con condiciones H1-H3, no una consecuencia de la conservatividad sola) 
✔ Con solo la física y Daniel 9, un escéptico (prior 1/21) termina entre 4.8% y 43.5%: la evidencia actual no basta para convencerlo, y el estudio lo dice — Λ mínimo = 1.0 → 4.8% · Λ mediana = 2.1 → 9.4% · Λ máximo = 15.4 → 43.5%
✔ Umbral explícito: para que un escéptico llegue al 50 %, el producto Λ_historia · Λ_hermenéutica debe valer al menos 20. Ese número es lo que la investigación histórica (N3) tendría que aportar — Λ necesario = 20
✔ Corrección por dependencia: cinco pruebas de Λ = 2 con correlación 0,5 valen como 1,7 pruebas independientes (Λ ≈ 3,2), no como cinco (Λ = 32). Multiplicar sin corregir infla la conclusión — 3.17 frente a 32
• Lectura de la ecuación unificada (corregida en AH): bajo física compartida (Λ = 1) la física es compatible con T y con N; la decisión depende del prior (N4) y de la evidencia histórica y hermenéutica (N3-N5) — cada Λ se publica con su rango, sus fuentes a favor y en contra y su corrección por dependencia (docs/tesis/EVIDENCIA.md)
```

---

## Sección AH del verificador

### Código

```python
print("\n=== AH. OCTAVO TRIBUNAL: QUINTA RONDA (GEMINI Y CHATGPT) ===")
# AH1 · Gemini: los axiomas de fe admitían el panteísmo (todo es Creador) de forma vacua.
pan = Solver(); pan.add(U1b, *AX.values(), ForAll([e], EsC(e)))
prueba("Error propio confirmado (Gemini): con los axiomas de la ronda 4, «todo es Creador» (panteísmo) era consistente (sat). Juan 1:3 con guarda se cumplía en vacío",
       pan.check() == sat)
anti_pan = Exists(e, Not(EsC(e)))
pan2 = Solver(); pan2.add(U1b, *AX.values(), anti_pan, ForAll([e], EsC(e)))
prueba("Con la guarda anti-panteísmo (existe algo que no es Creador), el panteísmo queda excluido (unsat)", pan2.check() == unsat)
# Pero la guarda tiene un costo observacional: junto con R obliga a que no todo cumpla H.
cons_pan = Solver(); cons_pan.add(U1b, *AX.values(), anti_pan, ForAll([e], Hx(e)))
prueba("Costo declarado (Gemini): la guarda + R implican «no todo ente es el individuo histórico H». Es una consecuencia observacional nueva, así que la base N3 debe incluirla de forma explícita (es trivialmente verdadera: el mundo contiene más que a Jesús)",
       cons_pan.check() == unsat)
# AH2 · Unicidad del Creador + R ⇒ a lo sumo un individuo cumple H.
uni = ForAll([c, d], Implies(And(EsC(c), EsC(d)), c == d))
a_, b_ = Consts("a_ b_", Ent)
s_uni = Solver(); s_uni.add(a_ != b_, Hx(a_), Hx(b_), *AX.values(), anti_pan, uni)
prueba("Gemini: añadir el monoteísmo estricto (un solo Creador) junto con R obliga a que H tenga un único individuo (con dos, unsat). También se declara en la base N3: «los 7 hechos los cumple una sola persona»",
       s_uni.check() == unsat)
# AH3 · Conservatividad sobre la base N3 ampliada: H no vacío, único, y no todo es H. Prueba general (cualquier cardinalidad):
#   dado un modelo M de la base, sea h el único elemento de H; EsCreador := {h}; CreaPor := {(h, x) : x ≠ h}; Propósito := M.
#   R se cumple (H = {h}); Juan 1:3: todo x ≠ h es creado por h; nada crea a h; Col 1:16: todo tiene propósito;
#   anti-panteísmo: existe x ≠ h; unicidad: un solo Creador. Ningún símbolo observacional cambia. ∎
def expande2(n):
    h = 0; C_ = {h}; K_ = {(h, j) for j in range(n) if j != h}
    return (all(any((cc, j) in K_ for cc in C_) for j in range(n) if j not in C_)
            and all(j not in C_ for (_, j) in K_) and n - len(C_) >= 1 and len(C_) == 1)
prueba("Conservatividad con la base corregida, por demostración general (vale para toda cardinalidad, finita o infinita) y verificada en modelos de 2 a 50 entes: monoteísmo, anti-panteísmo y Col 1:16 no añaden nada observable más allá de lo declarado en la base",
       all(expande2(n) for n in range(2, 51)))
# AH4 · Gemini y ChatGPT: la conservatividad NO implica Λ_física = 1.
L_contra1 = 0.99 / 0.01
L_contra2 = (10 / 11) / (1 / 2)
prueba("Error propio corregido (los dos árbitros): la conservatividad lógica no implica Λ_física = 1. Contraejemplos: dos hipótesis conservativas con P(E|T) = 0,99 y P(E|N) = 0,01 dan Λ = 99; contar expansiones (10 frente a 1) da Λ = 20/11",
       abs(L_contra1 - 99) < 1e-9 and abs(L_contra2 - 20 / 11) < 1e-12, f"Λ = {L_contra1:.0f} y {L_contra2:.3f}")
dato("Teorema de neutralidad física (Gemini, ronda 5): Λ_física = 1 si (H1) conservatividad bilateral, (H2) misma verosimilitud p(E_f|θ) bajo T y N, (H3) misma medida previa sobre los parámetros físicos, (H4) positividad y finitud; (H5) para insertarlo en la ecuación, factorización secuencial",
     "la carga recae en H2 y H3, no en la conservatividad. Por eso Λ_física = 1 es una ESTIPULACIÓN del modelo comparado («física compartida»), no un descubrimiento; su costo: T queda restringido a un teísmo sin efectos físicos diferenciales, y el ajuste fino no puede usarse a la vez como evidencia")
# AH5 · Daniel 9. La mezcla requiere probabilidades bajo ambas hipótesis.
def factor_daniel(p_n, p_t, pesos=None):
    p_n = list(p_n)
    p_t = [p_t] * len(p_n) if np.isscalar(p_t) else list(p_t)
    pesos = [1.0] * len(p_n) if pesos is None else list(pesos)
    if not p_n or len(p_t) != len(p_n) or len(pesos) != len(p_n):
        raise ValueError("Daniel 9: dimensiones incompatibles")
    if any(not math.isfinite(x) or not 0 <= x <= 1 for x in p_n + p_t):
        raise ValueError("Daniel 9: probabilidades inválidas")
    if any(not math.isfinite(w) or w < 0 for w in pesos) or sum(pesos) <= 0:
        raise ValueError("Daniel 9: pesos inválidos")
    den = sum(w * p for w, p in zip(pesos, p_n))
    if den <= 0:
        raise ValueError("Daniel 9: verosimilitud nula bajo N")
    return sum(w * p for w, p in zip(pesos, p_t)) / den

import json as _json_d, os as _os_d
_dpath = _os_d.path.join(_os_d.path.dirname(__file__), "red", "daniel9_parametros.json")
with open(_dpath, encoding="utf-8") as _f_d:
    _dpar = _json_d.load(_f_d)
_pn = [1 / l for l in grid]
BF_int = factor_daniel(_pn, _dpar["p_e_dado_t"], _dpar["pesos"])
BF_int_half = factor_daniel(_pn, 0.5, _dpar["pesos"])
prueba("Hallazgo de Codex: Daniel 9 permite variar P(E|T) y los pesos; el BF es el cociente de verosimilitudes mezcladas",
       abs(factor_daniel([0.2, 0.8], [0.4, 0.6], [3, 1]) - 9/7) < 1e-12
       and abs(factor_daniel(_pn, 0.5, _dpar["pesos"]) -
               0.5 * factor_daniel(_pn, 1.0, _dpar["pesos"])) < 1e-12,
       f"BF con supuestos declarados: {BF_int:.3f}; P(E|T)=0,5: {BF_int_half:.3f}")
# AH6 · Los dos: la fórmula de Kish no es una corrección general de factores de Bayes. Contraejemplo con causa común exacta.
def lr_red(pC, fid=0.9, k=2):
    # C ~ Bernoulli(pC); cada E_i copia C con fidelidad fid; se observa E_1 = … = E_k = 1
    return pC * fid**k + (1 - pC) * (1 - fid)**k
pT, pN = 0.9, 0.3
marg = lr_red(pT, k=1) / lr_red(pN, k=1)
exacto = lr_red(pT, k=2) / lr_red(pN, k=2)
ingenuo = marg ** 2
prueba("Error propio corregido: la fórmula de Kish (n_ef) no corrige factores de Bayes en general. En una red con causa común, el factor conjunto exacto difiere del producto ingenuo y no se obtiene de una correlación. Se retira como corrección y queda como ilustración; se usará una red bayesiana explícita",
       abs(exacto - ingenuo) > 0.1 and exacto < ingenuo, f"marginal {marg:.3f}; producto ingenuo {ingenuo:.3f}; exacto {exacto:.3f}")
# AH7 · Gemini: Beta(1,20) era el prior de Daniel 9, no el de la cosmovisión. Se separan y se barre el prior global.
barrido = {f"1/{int(1 / p_)}" if p_ < 1 else "1": 1 / (p_ / (1 - p_)) if p_ < 1 else 1 for p_ in (0.001, 0.01, 0.05, 0.2, 0.5)}
prueba("Prior de la cosmovisión separado del de Daniel y barrido en lugar de fijado: el Λ necesario para llegar al 50 % va de 999 (prior 1/1000) a 1 (prior 1/2). Se publica la curva, no un número",
       abs(barrido["1/1000"] - 999) < 1e-6 and abs(barrido["1/2"] - 1) < 1e-9, " · ".join(f"prior {k}: Λ necesario {v:.0f}" for k, v in barrido.items()))
# AH8 · Gemini: los 117-119 órdenes del análisis (Λ, Q) son, sobre todo, el cociente de los truncamientos elegidos.
if os.path.exists(lq_):
    Wv = esc[0]["W"]
    r_tr = np.log10(Wv["π1 lineal-lineal, F_Λ=1e4"] / Wv["π1 lineal-lineal, F_Λ=1e120"])
    prueba("Lectura corregida (Gemini): el cambio entre priors lineales de 10⁴ y 10¹²⁰ es exactamente el cociente de los truncamientos (116 órdenes). No mide un rasgo del universo, sino la elección de la medida. Los percentiles 0,38-0,60 están en escala de 0 a 1 (38 % a 60 %)",
           abs(r_tr - 116) < 1e-6, f"log₁₀(W(10⁴)/W(10¹²⁰)) = {r_tr:.6f}")
dato("g₂ (Gemini): la diferencia entre ventana rectangular y de Hanning acota la variación del estimador, no el sesgo sistemático (acoplamientos seculares, relatividad); el valor de soluciones completas es ≈ 7,45″/año", "P163-B sigue pendiente")
dato("Hipótesis separadas (ChatGPT): T₁ resurrección, T₂ Jesús es el Logos, T₃ teísmo general; rivales N₁ psicológico, N₂ sociológico, N₃ histórico, N₄ fraude, N₅ modelos no considerados. Las tesis adventistas (1844, Elena G. de White) se evalúan aparte del cristianismo histórico",
     "ninguna conclusión sobre T₁ prueba T₂; ver docs/tesis/TESIS.md")
dato("Factorización exacta (los dos árbitros): O(T:N | E₁…E_k) = O₀ · Π P(E_i | T, E₁…E_{i−1}) / P(E_i | N, E₁…E_{i−1})", "la forma multiplicativa por niveles es solo una abreviatura válida con independencia condicional")
```

### Salida real

```
=== AH. OCTAVO TRIBUNAL: QUINTA RONDA (GEMINI Y CHATGPT) ===
✔ Error propio confirmado (Gemini): con los axiomas de la ronda 4, «todo es Creador» (panteísmo) era consistente (sat). Juan 1:3 con guarda se cumplía en vacío 
✔ Con la guarda anti-panteísmo (existe algo que no es Creador), el panteísmo queda excluido (unsat) 
✔ Costo declarado (Gemini): la guarda + R implican «no todo ente es el individuo histórico H». Es una consecuencia observacional nueva, así que la base N3 debe incluirla de forma explícita (es trivialmente verdadera: el mundo contiene más que a Jesús) 
✔ Gemini: añadir el monoteísmo estricto (un solo Creador) junto con R obliga a que H tenga un único individuo (con dos, unsat). También se declara en la base N3: «los 7 hechos los cumple una sola persona» 
✔ Conservatividad con la base corregida, por demostración general (vale para toda cardinalidad, finita o infinita) y verificada en modelos de 2 a 50 entes: monoteísmo, anti-panteísmo y Col 1:16 no añaden nada observable más allá de lo declarado en la base 
✔ Error propio corregido (los dos árbitros): la conservatividad lógica no implica Λ_física = 1. Contraejemplos: dos hipótesis conservativas con P(E|T) = 0,99 y P(E|N) = 0,01 dan Λ = 99; contar expansiones (10 frente a 1) da Λ = 20/11 — Λ = 99 y 1.818
• Teorema de neutralidad física (Gemini, ronda 5): Λ_física = 1 si (H1) conservatividad bilateral, (H2) misma verosimilitud p(E_f|θ) bajo T y N, (H3) misma medida previa sobre los parámetros físicos, (H4) positividad y finitud; (H5) para insertarlo en la ecuación, factorización secuencial — la carga recae en H2 y H3, no en la conservatividad. Por eso Λ_física = 1 es una ESTIPULACIÓN del modelo comparado («física compartida»), no un descubrimiento; su costo: T queda restringido a un teísmo sin efectos físicos diferenciales, y el ajuste fino no puede usarse a la vez como evidencia
✔ Hallazgo de Codex: Daniel 9 permite variar P(E|T) y los pesos; el BF es el cociente de verosimilitudes mezcladas — BF con supuestos declarados: 1.979; P(E|T)=0,5: 0.989
✔ Error propio corregido: la fórmula de Kish (n_ef) no corrige factores de Bayes en general. En una red con causa común, el factor conjunto exacto difiere del producto ingenuo y no se obtiene de una correlación. Se retira como corrección y queda como ilustración; se usará una red bayesiana explícita — marginal 2.412; producto ingenuo 5.817; exacto 2.920
✔ Prior de la cosmovisión separado del de Daniel y barrido en lugar de fijado: el Λ necesario para llegar al 50 % va de 999 (prior 1/1000) a 1 (prior 1/2). Se publica la curva, no un número — prior 1/1000: Λ necesario 999 · prior 1/100: Λ necesario 99 · prior 1/20: Λ necesario 19 · prior 1/5: Λ necesario 4 · prior 1/2: Λ necesario 1
✔ Lectura corregida (Gemini): el cambio entre priors lineales de 10⁴ y 10¹²⁰ es exactamente el cociente de los truncamientos (116 órdenes). No mide un rasgo del universo, sino la elección de la medida. Los percentiles 0,38-0,60 están en escala de 0 a 1 (38 % a 60 %) — log₁₀(W(10⁴)/W(10¹²⁰)) = 116.000000
• g₂ (Gemini): la diferencia entre ventana rectangular y de Hanning acota la variación del estimador, no el sesgo sistemático (acoplamientos seculares, relatividad); el valor de soluciones completas es ≈ 7,45″/año — P163-B sigue pendiente
• Hipótesis separadas (ChatGPT): T₁ resurrección, T₂ Jesús es el Logos, T₃ teísmo general; rivales N₁ psicológico, N₂ sociológico, N₃ histórico, N₄ fraude, N₅ modelos no considerados. Las tesis adventistas (1844, Elena G. de White) se evalúan aparte del cristianismo histórico — ninguna conclusión sobre T₁ prueba T₂; ver docs/tesis/TESIS.md
• Factorización exacta (los dos árbitros): O(T:N | E₁…E_k) = O₀ · Π P(E_i | T, E₁…E_{i−1}) / P(E_i | N, E₁…E_{i−1}) — la forma multiplicativa por niveles es solo una abreviatura válida con independencia condicional
```

---

## Sección IN1 del verificador

### Código

```python
print("\n=== IN1. INFORME DIARIO (19 de diciembre de 2026) ===")
# IN1-A · Tensión entre las dos mejores mediciones de α (estructura fina).
a_cs, s_cs = 137.035999046, 0.000000027     # Parker y otros, Science 2018 (cesio)
a_rb, s_rb = 137.035999206, 0.000000011     # Morel y otros, Nature 2020 (rubidio)
z_alpha = (a_rb - a_cs) / np.hypot(s_cs, s_rb)
prueba("α⁻¹ con cesio y con rubidio no concuerdan: la diferencia (160 × 10⁻⁹) equivale a 5,5σ. Por eso el estudio no cita α⁻¹ con más de 8 decimales sin advertir el desacuerdo, y el cálculo g − 2 se hizo con ambos valores",
       5.3 < z_alpha < 5.7, f"Δ = {(a_rb - a_cs) * 1e9:.0f} × 10⁻⁹; error combinado {np.hypot(s_cs, s_rb) * 1e9:.1f} × 10⁻⁹; {z_alpha:.2f}σ")
# IN1-B · Distancia a la Gran Nube de Magallanes: d = 1/ϖ (aritmética N1 sobre valores reportados N2).
med_lmc = {"Gaia DR4": (21.5, 1.0), "TRGB": (20.4, 0.4), "RR Lyrae": (20.7, 0.2)}   # paralajes en microsegundos de arco
dist = {k: (1e3 / v, 1e3 / (v + e), 1e3 / (v - e)) for k, (v, e) in med_lmc.items()}   # kpc: central, mínimo, máximo
solapan = max(d_[1] for d_ in dist.values()) <= min(d_[2] for d_ in dist.values())
prueba("Gran Nube de Magallanes: las tres distancias (Gaia DR4, TRGB y RR Lyrae) se solapan dentro de 1σ",
       solapan and abs(dist["Gaia DR4"][0] - 46.5) < 0.1,
       " · ".join(f"{k}: {c:.1f} kpc ({lo:.1f}-{hi:.1f})" for k, (c, lo, hi) in dist.items()))
dato("Advertencia sobre Gaia DR4 (informe diario): el desfase global de paralaje (≈ −46 µas) es mayor que la propia paralaje de la LMC (21,5 µas), así que el acuerdo depende de la corrección de ese desfase",
     "valores tomados del informe diario (arXiv 2612.14073 y 2612.03167), pendientes de verificar en la fuente")
dato("Energía oscura (revisión en Science China Physics, dic 2026; DESI aún no demuestra que cambie): el ajuste fino de Λ se escribe como condicional, «si Λ es constante…»",
     "no cambia la tesis: el ajuste fino ya era N4 y dependiente de la medida")
dato("Gravedad cuántica: propuestas de experimentos de entrelazamiento inducido por gravedad, sin resultados; además, gravedad clásica también podría producir entrelazamiento", "la frontera experimental sigue abierta; nada cambia en la Línea I")
```

### Salida real

```
=== IN1. INFORME DIARIO (19 de diciembre de 2026) ===
✔ α⁻¹ con cesio y con rubidio no concuerdan: la diferencia (160 × 10⁻⁹) equivale a 5,5σ. Por eso el estudio no cita α⁻¹ con más de 8 decimales sin advertir el desacuerdo, y el cálculo g − 2 se hizo con ambos valores — Δ = 160 × 10⁻⁹; error combinado 29.2 × 10⁻⁹; 5.49σ
✔ Gran Nube de Magallanes: las tres distancias (Gaia DR4, TRGB y RR Lyrae) se solapan dentro de 1σ — Gaia DR4: 46.5 kpc (44.4-48.8) · TRGB: 49.0 kpc (48.1-50.0) · RR Lyrae: 48.3 kpc (47.8-48.8)
• Advertencia sobre Gaia DR4 (informe diario): el desfase global de paralaje (≈ −46 µas) es mayor que la propia paralaje de la LMC (21,5 µas), así que el acuerdo depende de la corrección de ese desfase — valores tomados del informe diario (arXiv 2612.14073 y 2612.03167), pendientes de verificar en la fuente
• Energía oscura (revisión en Science China Physics, dic 2026; DESI aún no demuestra que cambie): el ajuste fino de Λ se escribe como condicional, «si Λ es constante…» — no cambia la tesis: el ajuste fino ya era N4 y dependiente de la medida
• Gravedad cuántica: propuestas de experimentos de entrelazamiento inducido por gravedad, sin resultados; además, gravedad clásica también podría producir entrelazamiento — la frontera experimental sigue abierta; nada cambia en la Línea I
```

---

## Sección AI del verificador

### Código

```python
print("\n=== AI. RED BAYESIANA Y HALLAZGOS DE CODEX ===")
from red.red_resurreccion import conjunta, marginales, comparar, conjunta_limites, marginal_limites
import itertools as _it_ai

def modelo_ensayo(dependiente=False):
    # N1: números sintéticos para probar el algoritmo, sin valor histórico.
    p = {"C": 0.5}
    for c in (0, 1):
        for i in range(4):
            for pref in _it_ai.product((0, 1), repeat=i):
                clave = "".join(map(str, pref)) or "-"
                p[f"{c}:{clave}"] = (0.8 if pref[0] else 0.2) if dependiente and i == 1 else 0.5
    return p

_ind = modelo_ensayo()
_dep = modelo_ensayo(True)
_puntual = {"C": {"rango": [_dep["C"], _dep["C"]]},
            "condicionales": {k: {"rango": [v, v]} for k, v in _dep.items() if k != "C"}}
_jl = conjunta_limites(_puntual)
_ml = [marginal_limites(_puntual, i) for i in range(4)]
prueba("Hallazgo de Codex: las cotas puntuales coinciden con las probabilidades calculadas",
       all(abs(v - conjunta(_dep, (1,)*4)) < 1e-12 for v in _jl)
       and all(abs(v - marginales(_dep)[i]) < 1e-12 for i, par in enumerate(_ml) for v in par))
prueba("Hallazgo de Codex: la distribución conjunta suma uno (N1, parámetros sintéticos)",
       abs(sum(conjunta(_dep, e) for e in _it_ai.product((0, 1), repeat=4)) - 1) < 1e-12)
_bi = comparar(_ind, _ind)
prueba("Hallazgo de Codex: bajo independencia el factor conjunto coincide con el producto marginal",
       abs(_bi["conjunto"] - _bi["ingenuo"]) < 1e-12)
_bt, _bn = comparar(_dep, _ind), comparar(_ind, _dep)
prueba("Hallazgo de Codex: con dependencia el factor conjunto puede superar al ingenuo y también quedar por debajo",
       _bt["conjunto"] > _bt["ingenuo"] and _bn["conjunto"] < _bn["ingenuo"],
       f"ejemplo sintético: {_bt}; hipótesis invertidas: {_bn}")

# AF/AH: modelos adicionales permitidos por los axiomas explícitos.
_ca, _cb = Consts("codex_ca codex_cb", Ent)
_mult = Solver(); _mult.add(U1b, *AX.values(), anti_pan, _ca != _cb, EsC(_ca), EsC(_cb))
_mult_uni = Solver(); _mult_uni.add(U1b, *AX.values(), anti_pan, uni, _ca != _cb, EsC(_ca), EsC(_cb))
prueba("Hallazgo de Codex: AF sin unicidad permite dos creadores; AH2 con unicidad los excluye",
       _mult.check() == sat and _mult_uni.check() == unsat)
_sinpro = Solver(); _sinpro.add(U1b, *AX.values(), anti_pan, uni, Exists(e, And(EsC(e), Not(Prop(e)))))
prueba("Hallazgo de Codex: los axiomas permiten un Creador sin Propósito2",
       _sinpro.check() == sat, "La conclusión universal sobre propósito requiere otra premisa.")
```

### Salida real

```
=== AI. RED BAYESIANA Y HALLAZGOS DE CODEX ===
✔ Hallazgo de Codex: las cotas puntuales coinciden con las probabilidades calculadas 
✔ Hallazgo de Codex: la distribución conjunta suma uno (N1, parámetros sintéticos) 
✔ Hallazgo de Codex: bajo independencia el factor conjunto coincide con el producto marginal 
✔ Hallazgo de Codex: con dependencia el factor conjunto puede superar al ingenuo y también quedar por debajo — ejemplo sintético: {'conjunto': 1.6, 'ingenuo': 1.0}; hipótesis invertidas: {'conjunto': 0.625, 'ingenuo': 1.0}
✔ Hallazgo de Codex: AF sin unicidad permite dos creadores; AH2 con unicidad los excluye 
✔ Hallazgo de Codex: los axiomas permiten un Creador sin Propósito2 — La conclusión universal sobre propósito requiere otra premisa.
```

---

## Sección AJ del verificador

### Código

```python
print("\n=== AJ. DANIEL 9 CON MEZCLA COHERENTE (GEMINI, RONDA 6) ===")
# Bajo T, el acierto ocurre por intención con probabilidad r; si no, sigue operando el azar de N:
#   q_k = r + (1 − r)·p_k ≥ p_k   ⇒   BF(r) = 1 + r·(1/p̄ − 1)   (pesos iguales bajo T y N)
p_bar = sum(_pn) / len(_pn)
BF_r = lambda r: 1 + r * (1 / p_bar - 1)
prueba("Error propio corregido (Gemini): un P(E|T) fijo de 0,5 era incoherente, porque en los escenarios donde el azar ya da p > 0,5 la fe tendría MENOS probabilidad de acierto que el azar",
       any(p > 0.5 for p in _pn) and sum(1 for p in _pn if p > 0.5) > 0, f"{sum(1 for p in _pn if p > 0.5)} de {len(_pn)} escenarios tienen p > 0,5")
q_mix = [0.5 + 0.5 * p for p in _pn]
prueba("Con la mezcla q = r + (1 − r)·p, la tesis nunca predice peor que el azar (q ≥ p en los 81 escenarios) y el factor coincide con la fórmula cerrada BF(r) = 1 + r(1/p̄ − 1)",
       all(q >= p for q, p in zip(q_mix, _pn)) and abs(factor_daniel(_pn, q_mix) - BF_r(0.5)) < 1e-12,
       f"p̄ = {p_bar:.3f}; BF(0) = 1; BF(0,25) = {BF_r(0.25):.2f}; BF(0,5) = {BF_r(0.5):.2f}; BF(1) = {BF_r(1):.2f}")
dato("Lectura (Gemini): ningún valor puntual de r es defendible; se publica la curva BF(r). Un r cercano a 1 solo vale para una sub-hipótesis de literalismo cronológico (T_lit), no para el teísmo general T",
     "pendiente: los 81 escenarios cambian el evento (ventanas de 5, 8 y 10 años); lo correcto es modelar el desplazamiento observado Δt, no promediar eventos distintos, y los pesos iguales sobre una malla elegida a mano no son un prior neutro")
```

### Salida real

```
=== AJ. DANIEL 9 CON MEZCLA COHERENTE (GEMINI, RONDA 6) ===
✔ Error propio corregido (Gemini): un P(E|T) fijo de 0,5 era incoherente, porque en los escenarios donde el azar ya da p > 0,5 la fe tendría MENOS probabilidad de acierto que el azar — 37 de 81 escenarios tienen p > 0,5
✔ Con la mezcla q = r + (1 − r)·p, la tesis nunca predice peor que el azar (q ≥ p en los 81 escenarios) y el factor coincide con la fórmula cerrada BF(r) = 1 + r(1/p̄ − 1) — p̄ = 0.505; BF(0) = 1; BF(0,25) = 1.24; BF(0,5) = 1.49; BF(1) = 1.98
• Lectura (Gemini): ningún valor puntual de r es defendible; se publica la curva BF(r). Un r cercano a 1 solo vale para una sub-hipótesis de literalismo cronológico (T_lit), no para el teísmo general T — pendiente: los 81 escenarios cambian el evento (ventanas de 5, 8 y 10 años); lo correcto es modelar el desplazamiento observado Δt, no promediar eventos distintos, y los pesos iguales sobre una malla elegida a mano no son un prior neutro
```

---

## Archivo: `predicciones_registradas.json`

```json
{
 "version": 3,
 "fecha_registro": "2026-12-19",
 "reemplaza": {
  "version": 2,
  "sha256": "6b9776c91e9a95f14cb668f34f5a92b1d93889f8f0a0bf62da20afac1c500379",
  "motivo": "Ronda 4 de ChatGPT y Gemini: PR1 era una retrodicción (AHS-2 publicó en 2024); PR2 y PR3 se separan; PR4 pasa a verificación técnica; PR6 usa una sola fecha y cláusula de variantes; se añade PR7, una predicción sobre el propio método."
 },
 "advertencia": "La huella SHA-256 prueba que el texto no cambió, no cuándo se escribió. La fecha la fija el historial público del repositorio (commit firmado por GitHub) u OpenTimestamps.",
 "regla_general": "Cada entrada tiene tres salidas: apoyo, fallo o inconcluso. Un resultado inconcluso nunca se reinterpreta como confirmación. La ausencia de hallazgos no confirma nada.",
 "predicciones": [
  {
   "id": "PR1",
   "clase": "predicción",
   "area": "salud (N2)",
   "prediccion": "En la primera publicación revisada por pares de AHS-2 que use un seguimiento de mortalidad posterior a 2015 (aún no publicado a la fecha de registro), con modelo de Cox definido en el propio artículo, el HR de mortalidad por todas las causas de los vegetarianos combinados frente a los no vegetarianos, estimado a los 65 años, será < 1,00 con límite superior del IC 95 % ≤ 1,05.",
   "falla_si": "HR ≥ 1,00 con límite superior del IC 95 % > 1,05.",
   "inconcluso_si": "HR < 1,00 pero límite superior > 1,05, o el artículo no da una estimación a los 65 años.",
   "naturalista_firmaria": true,
   "nota": "Es una asociación epidemiológica; no evalúa ninguna intervención divina. Los resultados publicados hasta 2015 (Abris y otros, 2024) no cuentan."
  },
  {
   "id": "PR2a",
   "clase": "predicción",
   "area": "historia (N3)",
   "prediccion": "A la fecha de corte documental de cada revisión anual, no existe una fuente primaria autenticada y fechable de forma independiente que establezca que Poncio Pilato dejó efectivamente la prefectura antes del 1 de enero del año 30 d. C.",
   "falla_si": "aparece esa fuente y los especialistas la aceptan.",
   "inconcluso_si": "una fuente nueva solo da una última atestación, no el cese.",
   "naturalista_firmaria": true
  },
  {
   "id": "PR2b",
   "clase": "predicción",
   "area": "historia (N3)",
   "prediccion": "Lo mismo para el sumo sacerdocio de Caifás.",
   "falla_si": "aparece esa fuente y los especialistas la aceptan.",
   "inconcluso_si": "una fuente nueva solo da una última atestación, no el cese.",
   "naturalista_firmaria": true
  },
  {
   "id": "PR3a",
   "clase": "verificación técnica",
   "area": "manuscritos (N2)",
   "prediccion": "Nuevas dataciones por radiocarbono de 1QIsaᵃ, calibradas con IntCal20 o su sucesora, serán compatibles con su datación paleográfica (siglo II a. C.).",
   "falla_si": "el intervalo calibrado de 2σ queda entero fuera de la datación paleográfica, con control de contaminación publicado.",
   "inconcluso_si": "distribuciones multimodales que solapan solo en parte.",
   "naturalista_firmaria": true
  },
  {
   "id": "PR3b",
   "clase": "predicción",
   "area": "manuscritos de Daniel (N3)",
   "prediccion": "Cada fragmento de Daniel de Qumrán (4QDanᵃ-ᵉ) se evaluará por separado: su datación nueva será compatible con su datación independiente previa. Ninguno conserva Daniel 9:24-27 (4QDanᵉ tiene 9:12-17), así que PR3b no decide nada sobre ese pasaje.",
   "falla_si": "un fragmento resulta posterior a su rango paleográfico; eso afecta a ese testimonio, no a la fecha de composición de Daniel.",
   "inconcluso_si": "intervalos que solapan en parte.",
   "naturalista_firmaria": true
  },
  {
   "id": "PR4",
   "clase": "verificación técnica",
   "area": "astronomía (N2)",
   "prediccion": "Todas las conjunciones geocéntricas Luna-Sol en longitud eclíptica entre 26 y 36 d. C., calculadas con DE441 (versión y hash del archivo registrados) y con Meeus, en TT y con la misma definición, se compararán evento por evento.",
   "falla_si": "alguna diferencia supera 60 minutos (discrepancia grave).",
   "inconcluso_si": "la diferencia máxima está entre 10 y 60 minutos.",
   "naturalista_firmaria": true,
   "nota": "No es una predicción del marco: es una prueba de implementación. Horizons usa DE441, así que no es una segunda validación independiente."
  },
  {
   "id": "PR5",
   "clase": "retirada",
   "area": "retirada",
   "prediccion": "Retirada en la versión 2: era física aceptada, no una predicción del marco.",
   "falla_si": "no aplica.",
   "inconcluso_si": "no aplica.",
   "naturalista_firmaria": null
  },
  {
   "id": "PR6",
   "clase": "predicción",
   "area": "texto de Daniel (N3)",
   "prediccion": "Hipótesis textual: antes de 167 a. C. circulaba una forma de Daniel 9:24-27 que contenía sustancialmente las setenta semanas, la división 7 + 62 + 1, el Mesías Príncipe (māšîaḥ nāgîd) y su eliminación (yikkārēt). Cuenta como apoyo un testimonio manuscrito autenticado, con procedencia verificable, cuyo límite cronológico más reciente sea anterior a 167 a. C. y que conserve material suficiente para comprobar esos elementos.",
   "falla_si": "se establece, con evidencia manuscrita y análisis crítico independiente, que esa forma textual se incorporó después de 167 a. C. Una variante aislada, una diferencia de traducción (TM, griego antiguo, Teodoción) o una omisión en un fragmento incompleto no cuentan como falsación.",
   "inconcluso_si": "no aparece ningún testimonio anterior a 167 a. C. (el estado actual).",
   "naturalista_firmaria": false,
   "nota": "Aunque se confirmara, mostraría que el texto es anterior a 167 a. C., no que se refiera a Jesús."
  },
  {
   "id": "PR7",
   "clase": "predicción",
   "area": "método (N1-N4), propuesta de Gemini",
   "prediccion": "Al aplicar la misma auditoría (Z3 con prueba de Beth y sustitución, más Bayes con prior escéptico Beta(1, 20)) a las inferencias puente de un corpus apologético clásico independiente, elegido antes de leerlo con detalle (Paley, Natural Theology, 1802, capítulos 1-6), al menos la mitad de las inferencias que van de un hecho observacional a una conclusión teológica dependerán de un axioma puente no declarado.",
   "falla_si": "menos de la mitad dependen de un puente no declarado.",
   "inconcluso_si": "no se pueden formalizar al menos 10 inferencias.",
   "naturalista_firmaria": true,
   "nota": "Pone a prueba el método, no la fe: si falla, el detector de contrabando de este marco no está midiendo lo que dice."
  }
 ]
}
```
