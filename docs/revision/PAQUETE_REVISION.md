# Paquete de revisión — La Ecuación del Logos

Repositorio: https://github.com/ElmerAntonio/Logos-Ecuacion-Unica · commit 38260dc · generado 2026-12-21

Este archivo reúne todo lo necesario para revisar sin entrar al repositorio: documentos, el código de las secciones indicadas y su salida real al ejecutarlo.
## Resumen de la ejecución

```
259 de 259 pruebas calculadas correctas, más 83 datos registrados (citados, no calculados).
```

---

## Archivo: `README.md`

# La Ecuación del Logos

[![Verificar la ecuación](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml/badge.svg)](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml)

Estudio de [ElmerAntonio](https://github.com/ElmerAntonio) que une física, matemática, historia y fe cristiana **sin mezclarlas**:
cada afirmación lleva su nivel de certeza y se comprueba con código cuando se puede.

**Estado:** 259 de 259 pruebas calculadas correctas, 83 datos citados · juicio 14 (ronda 5 de ChatGPT y Gemini) · 19 de diciembre de 2026.
Cada cambio en este repositorio vuelve a ejecutar todas las pruebas (pestaña *Actions*).

## Los cinco niveles

| Nivel | Qué es | Cómo se comprueba |
|---|---|---|
| N1 | Demostrado | matemática y lógica (SymPy, Z3) |
| N2 | Medido | datos de la física y la astronomía |
| N3 | Histórico | fuentes antiguas y consenso de especialistas |
| N4 | Interpretación | se declara; se mide cuánto depende de la elección (Bayes, priors) |
| N5 | Fe | se declara abiertamente; Z3 comprueba que no está escondida en los datos |

**La ecuación tiene dos partes:** la línea del Logos (qué se cree, N5) y la ecuación unificada O(H:N | E₁…E_k) = O₀ · Π P(E_i | H, E₁…E_{i−1}) / P(E_i | N, E₁…E_{i−1}) (cuánto lo apoya la evidencia; la forma por niveles es solo una abreviatura), con Λ_física = 1 solo bajo «física compartida» (estipulación con condiciones, no descubrimiento). Ver `docs/tesis/TESIS.md`.

Tesis del primer artículo: la física (N1-N2) no distingue entre teísmo y naturalismo; lo que distingue está en la historia (N3) y en compromisos declarados (N4-N5).

## Mapa

| Carpeta o archivo | Para qué sirve |
|---|---|
| `verificacion_ecuacion_logos.py` | El verificador: todas las pruebas, secciones A a AO |
| `predicciones_registradas.json` | Predicciones con condición de fallo; cada versión cita la huella de la anterior |
| `sim/` | Simulaciones: sistema solar (C), Gray-Scott (C), crecimiento con Λ, análisis (Λ, Q) |
| `cuantico/` | Integral de caminos, red de gauge U(1), Ising con Lanczos (C) y sus resultados |
| `P159/` | Paquete de reproducibilidad con casos ocultos sellados |
| `pagina/` + `construir_pagina.py` | La página «La ecuación en marcha» |
| `teoria/` | Cuatro teorías candidatas (energía oscura, galaxias, gravedad cuántica, orden desde el caos) con datos reales y simulaciones |
| `docs/tesis/FRONTERA.md` | Lo que la física aún no explica (materia oscura, energía oscura, gravedad cuántica…) y qué experimento decidiría cada candidata |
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

Aquí H es una hipótesis concreta (T₁, T₂ o T₃) y N una rival concreta (N₁…N₅); si N es la unión de rivales, cada término es una mezcla con pesos previos que se actualizan en cada paso. Caso base: i = 1 sin condicionamiento; se exige P(E_i | N, …) > 0.

La forma por niveles O₀ · Λ_física · Λ_historia · Λ_hermenéutica es solo una abreviatura, válida si los bloques son condicionalmente independientes **dado H y dado N**. La hermenéutica no es un bloque de datos: es un parámetro interpretativo φ que se **marginaliza** sobre el mismo texto: Λ_texto = ∫ P(E_texto | H, …, φ) dπ_H(φ) / ∫ P(E_texto | N, …, φ) dπ_N(φ). La Parte A, además de no hacer predicciones, hereda la estructura de la mecánica cuántica estándar (tiempo externo T, evolución unitaria) solo como metáfora.

| Término | Estado tras la ronda 5 | Prueba |
|---|---|---|
| O₀ (prior de la cosmovisión) | **No se fija**: se publica la curva. Ojo a la notación: p₀ es probabilidad y O₀ = p₀/(1 − p₀) son *odds*. Λ necesario para 50 % = 1/O₀: 999 con p₀ = 1/1000, 99 con 1/100, 19 con 1/20, 1 con 1/2 (con p₀ = 1/21, O₀ = 1/20 y Λ = 20) | AH7 |
| Λ_física | **= 1 solo bajo «física compartida»** (teorema H1-H5): misma verosimilitud y mismo prior sobre los parámetros físicos. Es una estipulación, no un descubrimiento, y vale solo para **leyes y constantes nomológicas**: no excluye sucesos históricos singulares como la resurrección (T₁), que se evalúan en el bloque histórico. Costo: el ajuste fino no puede usarse a la vez como evidencia | AH4 |
| Daniel 9 | Malla de 81 escenarios con mezcla coherente: BF(r) = 1 + r(1/p̄ − 1), **≈ 1,49** con r = 0,5 (AJ). Modelo continuo del desplazamiento Δt (AL3), que sí puede dar BF < 1: BF(T_lit:N) ≈ 8,7 si Δt = 0 años, ≈ 0,1 si Δt = 10 años; BF(T:N) = 1 + r·[BF(T_lit:N) − 1] | AJ, AL3 |
| Dependencias | Se retira la fórmula de Kish. Red bayesiana explícita (AI, AK): la dependencia puede subir o bajar el factor respecto al producto ingenuo (5,8 frente a 2,9 en AH6; 0,625 frente a 1,0 en AI) | AH6, AI, AK |
| Lógica de fe | Guarda anti-panteísmo, monoteísmo y exclusividad (solo el Creador crea) añadidos; costos declarados en la base N3 («no todo es H», «H es una sola persona»); conservatividad comprobada por Z3. Limitaciones halladas: con unicidad, «Creador» = H en todo modelo (AL1), y los axiomas permiten un Creador sin propósito (AI); la Trinidad requiere una lógica con varios tipos | AH, AI, AL |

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

- 240 de 240 pruebas calculadas correctas; 80 datos citados.
- La parte física reproduce fenómenos medidos (sección AM): sombras de M87* y Sagitario A*, eficiencia de los cuásares, precesión de Mercurio y violación de la desigualdad de Bell. Lo no resuelto está en `FRONTERA.md`.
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
| **En contra o matizado** | STENGER, V. J. *The Fallacy of Fine-Tuning*, 2011. · ADAMS, F. C. The degree of fine-tuning in our universe — and others. *Physics Reports*, 2019, 807 (matizado: muestra que la habitabilidad se mantiene bajo variaciones amplias; no es un simple refutador). · SOBER, E. *The Design Argument*. Cambridge University Press (Elements in the Philosophy of Religion), 2018. · WHITE, R. Fine-tuning and multiple universes. *Noûs*, 2000, 34(2), 260-276. · CARROLL, S. M. Why (almost all) cosmologists are atheists. *Faith and Philosophy*, 2005, 22(5), 622-635 †. · McGREW, T.; McGREW, L.; VESTRUP, E. Probabilities and the fine-tuning argument: a sceptical view. *Mind*, 2001, 110(440), 1027-1038 (problema de normalización). |
| **Respuesta del marco** | Se acepta el problema de la medida: en (Λ, Q) el resultado es el cociente de los truncamientos elegidos. Y si Λ_física = 1 (física compartida), el ajuste fino **no** puede contarse como evidencia física a favor de T: queda como cuestión filosófica (N4). Además se escribe como condicional, «si Λ es constante…», porque DESI y otros sondeos aún no lo confirman (informe diario, 19-12-2026). |

## E2a. Jesús de Nazaret existió y fue crucificado bajo Poncio Pilato (N3)

| | Autores y estudios |
|---|---|
| **A favor** (consenso amplio) | EHRMAN, B. D. *Did Jesus Exist?* New York: HarperOne, 2012 (agnóstico). · MEIER, J. P. *A Marginal Jew*, vol. 1. New York: Doubleday, 1991. · CASEY, M. *Jesus: Evidence and Argument or Mythicist Myths?* London: T&T Clark, 2014. · Tácito, *Anales* 15.44 (c. 115-117 d. C.; llama «procurador» a Pilato, cuyo título era prefecto según la inscripción de Cesarea). · Josefo, *Antigüedades* 20.200 (autenticidad ampliamente aceptada) y 18.63-64 (*Testimonium Flavianum*, con interpolación cristiana ampliamente aceptada). |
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
| **Estado** | Afirmación cristológica y metafísica. Ninguna conclusión histórica la prueba; es el axioma R, declarado como fe (Z3: único puente). Con unicidad, R hace que «Creador» y «el individuo histórico» coincidan en todo modelo (AL1). |
| **En contra** | EHRMAN, B. D. *How Jesus Became God*. New York: HarperOne, 2014 (la cristología alta como desarrollo posterior). · CASEY, M. *From Jewish Prophet to Gentile God*. Cambridge: James Clarke, 1991 †. |

## E3. Daniel 9:24-27 se escribió antes de los hechos que describe (N3)

| | Autores y estudios |
|---|---|
| **A favor** | SHEA, W. H. *Selected Studies on Prophetic Interpretation*, 1982. · PFANDL, G. *Daniel: The Seer of Babylon*. Hagerstown: Review and Herald, 2004 (obra confesional adventista, no revisada por pares). · Corregido (Gemini, ronda 6): se retiró Qumrán de esta fila, porque sus fragmentos de Daniel son posteriores a 167 a. C. y compatibles con la datación macabea. |
| **En contra** | COLLINS, J. J. *Daniel: A Commentary on the Book of Daniel* (Hermeneia). Minneapolis: Fortress, 1993: composición macabea (c. 167-164 a. C.), consenso crítico mayoritario. · NEWSOM, C. A.; BREED, B. W. *Daniel: A Commentary* (OTL). Louisville: Westminster John Knox, 2014. · Porfirio (siglo III), conocido por JERÓNIMO, *Comentario a Daniel* (*In Danielem*), c. 407. |
| **Matizado** | ULRICH, D. R. How early Judaism read Daniel 9:24-27. *Old Testament Essays*, 2014, 27(3), 1062-1083 † (Dean R. Ulrich, no Eugene Ulrich: describe lecturas antiguas diversas; no defiende por sí mismo la datación macabea). |
| **Respuesta del marco** | Malla de 81 escenarios: BF(r) = 1 + r(1/p̄ − 1), ≈ 1,49 con r = 0,5 (AJ). Modelo continuo del desplazamiento Δt (AL3): BF(T_lit:N) ≈ 8,7 si Δt = 0 años y < 1 si Δt ≥ 10 años; para el teísmo general BF(T:N) = 1 + r·[BF(T_lit:N) − 1]. Las disputas no son solo la fecha: también el punto de partida, la identidad de los personajes y la división 7 + 62 + 1. PR6 registra qué hallazgo decidiría. |

## E4. (Adventista, se evalúa aparte) Las 2300 tardes y mañanas terminan en 1844 (N4)

| | Autores y estudios |
|---|---|
| **A favor** | Tradición adventista (Miller, Crosier, Edson); HOLBROOK, F. B. (ed.) *Daniel and Revelation Committee Series*, 1986-1992 †. |
| **En contra** | FORD, D. *Daniel 8:14, the Day of Atonement, and the Investigative Judgment*, 1980. · COTTRELL, R. F. estudios sobre Daniel 8:14 †. · La exégesis histórico-crítica aplica 8:14 a Antíoco IV. |
| **Respuesta del marco** | El cálculo aritmético es N1, pero corregido (Gemini, ronda 6): como no existe el año cero, 457 a. C. es el año astronómico −456 y −456 + 2300 = 1844 (escribir «457 + 2300 = 1844» era un error: daría 1843); el principio día-año y el punto de partida son N4 y se declaran como tales. |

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
| **Respuesta del marco** | La compatibilidad lógica la da la conservatividad (H1); Λ_física = 1 es una estipulación probabilística (H1-H5) que concede a Oppy que la física no favorece al teísmo. |

## E7. Bayes aplicado a la religión (método)

| | Autores y estudios |
|---|---|
| **A favor** | SWINBURNE, R. *The Existence of God*, 2.ª ed., 2004. |
| **En contra** | GLYMOUR, C. *Theory and Evidence*. Princeton University Press, 1980 (problema de la evidencia vieja). · EARMAN, J. *Bayes or Bust?* MIT Press, 1992. · PHILIPSE, H. *God in the Age of Science?* Oxford University Press, 2012. · OPPY, 2006; DRAPER, 1989. |
| **Respuesta del marco** | La parte B no se presenta como «la probabilidad del cristianismo», sino como análisis de sensibilidad inversa: qué Λ haría falta para cada prior. La evidencia vieja se separa de las predicciones selladas. |

## E8. Objeción teológica: no se debe someter la fe a cálculo

| | |
|---|---|
| **Crítica** | Tradición barthiana (BARTH, K. *Nein! Antwort an Emil Brunner*. München: Kaiser, 1934; *Church Dogmatics* II/1. Edinburgh: T&T Clark, 1957: la revelación no es una hipótesis intramundana) y epistemología reformada (PLANTINGA, A. *Warranted Christian Belief*, Oxford University Press, 2000: la creencia en Dios puede ser propiamente básica). |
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
(BROWN, R. E. *An Introduction to the New Testament*. New York: Doubleday, 1997; EHRMAN, B. D. *The New Testament: A Historical Introduction to the Early Christian Writings*. New York: Oxford University Press, edición vigente †);
cada fila debe revisarla un especialista antes de usarse en la red bayesiana (`red/`).

| Fuente | Fecha probable | Género | Distancia del suceso (c. 30-33 d. C.) | Transmisión y dependencia | Qué afirma (dato textual) | Qué NO establece por sí sola |
|---|---|---|---|---|---|---|
| 1 Corintios 15:3-8 | Carta c. 53-55 d. C.; la fórmula de los vv. 3-5 (o 3-7) es anterior y Pablo dice haberla «recibido» | Fórmula de fe transmitida dentro de una carta | Carta ≈ 20-25 años; fórmula probablemente pocos años | Tradición oral fijada; Pablo la recibe (¿Jerusalén o Damasco, c. 35?). Es independiente de los evangelios escritos | Muerte, sepultura, resurrección «al tercer día» y una lista de apariciones (Cefas, los Doce, más de 500, Santiago, todos los apóstoles, Pablo) | No describe la tumba vacía de forma explícita ni la naturaleza de las experiencias |
| Gálatas 1:11-19 | c. 48-55 d. C. | Carta autobiográfica y polémica | ≈ 15-25 años | Testimonio en primera persona; interés apologético declarado (defender su autoridad) | Pablo persiguió a la Iglesia, recibió una «revelación» de Jesús, visitó a Cefas y a Santiago a los tres años | No detalla qué percibió; el término es «revelación» (*apokálypsis*) |
| Marcos 16:1-8 | c. 65-75 d. C. | Relato evangélico | ≈ 35-45 años | El texto más antiguo termina en 16:8; 16:9-20 es un añadido posterior (manuscritos Sinaítico y Vaticano lo omiten) | Mujeres encuentran la tumba abierta y vacía; un joven anuncia la resurrección; huyen y no dicen nada | No narra apariciones en el final original |
| Mateo 28 | c. 80-90 d. C. | Relato evangélico | ≈ 50-60 años | Depende de Marcos; añade material propio (guardia, soborno) | Tumba vacía, aparición a las mujeres y a los Once en Galilea | El material propio (guardia) es más tardío y apologético; su historicidad se discute |
| Lucas 24 | c. 80-90 d. C. | Relato evangélico | ≈ 50-60 años | Depende de Marcos; material propio (Emaús) | Tumba vacía, apariciones en Jerusalén, énfasis en la corporalidad (comer) | Las diferencias de lugar con Mateo (Jerusalén frente a Galilea) deben explicarse |
| Juan 20-21 | c. 90-100 d. C. | Relato evangélico | ≈ 60-70 años | Tradición en gran parte independiente de los sinópticos | Tumba vacía (María Magdalena, Pedro y el discípulo amado), apariciones (Tomás) | Es la fuente más tardía y más teológica |

## Correcciones de la ronda 6 (Gemini)

| Fuente | Corrección |
|---|---|
| 1 Corintios 15 | El núcleo prepaulino suele acotarse a los vv. 3b-5 (quizá 6a y 7); el v. 6b («la mayoría vive todavía») es comentario de Pablo. Pablo usa el mismo verbo, ὤφθη (*ōphthē*, «se apareció / fue visto»), para sí mismo (v. 8) y para Cefas, los Doce y los 500, sin precisar si fueron apariciones corporales o visionarias, y no menciona a las mujeres. La recepción de la fórmula pudo ser en Damasco (c. 32-35) o en Jerusalén (c. 35-38). En la red, E1 = 1 Cor 15:3-7 y E2 = Gálatas 1 + 1 Cor 15:8. |
| Gálatas | Ampliar a 1:11-20 (el juramento de veracidad está en el v. 20) y 1:23. «A los tres años» se cuenta desde su llamada, no desde la crucifixión. La datación c. 48-55 depende de la hipótesis de Galacia del sur o del norte. Dato clave para la hipótesis visionaria (N₁): 1:16, «revelar a su Hijo **en mí**» (*en emoi*). |
| Marcos | Incluir 15:42-47 (sepultura por José de Arimatea), de la que depende 16:1-8. El Sinaítico (א) termina en 16:8; el Vaticano (B) también, pero deja una columna en blanco atípica; existen además el «final corto» y el *Logion de Freer* (W). Tensión a registrar: 16:8 («no dijeron nada a nadie») frente a la transmisión posterior. |
| Mateo | La guardia empieza en 27:62-66. Mateo corrige a Marcos (las mujeres sí corren a avisar), añade terremoto y la piedra removida a la vista, registra la duda (28:17, *edistasan*) y la acusación de robo del cuerpo (28:13-15), usada tanto a favor como en contra de la tumba vacía. |
| Lucas | 24:12 (carrera de Pedro, ausente en el Códice de Beza D: «no-interpolación occidental») tiene paralelo con Juan 20:3-10; 24:34 (aparición a Simón) converge con 1 Cor 15:5. Lucas reescribe la orden de Galilea de Marcos 16:7 (Lc 24:6-7). Tocar y comer pescado (24:39-43) suele leerse como respuesta anti-docética. |
| Juan | Juan 21 es, según el consenso mayoritario, un epílogo añadido tras 20:30-31: no es un bloque con el cap. 20. Su independencia de los sinópticos no es consenso cerrado; en la red entra con un parámetro de dependencia δ, no como testigo independiente fijo. |
| Fuentes que faltaban | Hechos 1-2, 9, 22 y 26; 1 Cor 9:1 y Filipenses 3:4-11 (para E2); *Evangelio de Pedro* (siglo II); JUSTINO MÁRTIR, *Diálogo con Trifón* 108 (acusación de robo); para E4, PLINIO EL JOVEN, *Epístolas* 10.96, y el debate sobre STARK, R. *The Rise of Christianity*. Princeton University Press, 1996. Pendiente: literatura sobre prácticas funerarias de crucificados en Judea (nodo F_B). |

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

## Archivo: `red/LEEME_estructurada.md`

# Red estructurada de la resurrección

N1 · La red enumera los 48 estados de F_B, C, F_P, S_P y D_3 para cada H. E1, E2 y E4 son indicadores binarios de testimonios observados. E3 tiene categorías fuerte, débil y ausente. El cálculo predeterminado condiciona en E1=E2=E4=1 y E3=fuerte. Las otras categorías de E3 se seleccionan con `--tumba`.

N4 · H distingue T₁ y tres alternativas ilustrativas que pueden solaparse históricamente. F_B distingue tumba vacía, ocupada y ausencia de tumba. C representa convicción temprana. F_P representa conversión de Pablo. S_P representa transmisión paulina fiel o distorsionada. D_3 representa independencia o contaminación literaria de la tradición de la tumba. Marcos es la única fuente base para E3. Mateo y Lucas no añaden observaciones independientes.

## Supuestos

N1 · Se suman las probabilidades de los estados latentes multiplicadas por las probabilidades condicionales de los observables. E1 y E2 pueden depender marginalmente al compartir F_P y S_P. La independencia de los observables condicionada a los latentes es un supuesto del modelo. No se garantiza desigualdad para todos los parámetros. La sección AK incluye un ejemplo sintético con dependencia.

N4 · La restricción P(C|vacía,H) ≥ P(C|ocupada,H) se implementa mediante una coordenada de brecha. No se ordena P(C|sin tumba,H). Las probabilidades ternarias usan dos coordenadas que generan un simplex. M_soc es la probabilidad basal de crecimiento en una ventana fija, equivalente a una tasa basal mediante m=1−exp(−λt). E4 añade una tasa no negativa mediante una probabilidad adicional. Estas son decisiones de modelado que necesitan revisión especializada.

Los enlaces opcionales F_B→E1, H→S_P y H→E4 se activan respectivamente con `--fb-e1`, `--h-sp` y `--h-e4`. Cuando están desactivados se comparten los parámetros correspondientes. Los rangos de `parametros_estructurada.json` son de coordenadas libres en [0,1], con fuente vacía y estado pendiente de especialistas.

## Ejecución e interpretación

Ejecutar `python red/red_estructurada.py --n 256 --semilla 62026`. La salida contiene los BF por rival, la diferencia logarítmica natural entre el producto ingenuo y la red y un análisis de sensibilidad. Un delta positivo indica inflación por el producto ingenuo. Un delta negativo indica el orden contrario.

N1 · El muestreo de hipercubo latino cubre las coordenadas declaradas. La envolvente muestral depende de la semilla y del tamaño. Con todos los rangos [0,1], el ínfimo y supremo globales del BF son 0 e infinito. Los denominadores nulos pueden dejar el cociente indefinido. Por ejemplo, fijar F_P=1 bajo T₁ y F_P=0 bajo un rival permite hacer P(E2|F_P=0) tan pequeña como se quiera mientras P(E2|F_P=1)=1. Invertir esas probabilidades acerca el BF a cero. Para rangos restringidos el programa no calcula extremos globales.

N4 · El tornado varía cada coordenada del 5 al 95% de su rango y ordena la mayor variación absoluta de log BF entre ocho fondos LHS comunes. También muestra los extremos del rango en el fondo seleccionado. La clasificación depende del fondo, la parametrización y la semilla. Las coordenadas de la muestra no son probabilidades históricas estimadas.

Especialistas en Pablo y crítica textual deben justificar F_P, S_P y E1–E2. Historiadores del cristianismo antiguo deben evaluar F_B, C, D_3 y E3. Historiadores sociales deben estimar M_soc y E4. Un estadístico debe revisar la estructura y las restricciones. T₁ no implica T₂, la identidad de Jesús con el Logos.

---

## Archivo: `red/red_resurreccion.py`

"""Red de sensibilidad para la resurrección. No contiene estimaciones históricas."""
import argparse
import itertools
import json
import math
from pathlib import Path

HIPOTESIS = ("T1", "N1_psicologico", "N2_sociologico", "N3_historico")
N = 4


def validar(red):
    if set(red) != set(HIPOTESIS):
        raise ValueError("Se requieren las cuatro hipótesis declaradas")
    for h, modelo in red.items():
        filas = {"C": modelo["C"], **modelo["condicionales"]}
        esperadas = {"C"} | {
            f"{c}:{''.join(map(str, pref)) or '-'}"
            for c in (0, 1) for n in range(N)
            for pref in itertools.product((0, 1), repeat=n)
        }
        if set(filas) != esperadas:
            raise ValueError(f"Filas incompletas en {h}")
        for clave, fila in filas.items():
            a, b = fila["rango"]
            if not (0 <= a <= b <= 1):
                raise ValueError(f"Rango inválido en {h}/{clave}")


def punto(modelo):
    """Devuelve parámetros puntuales solo si todos los rangos son puntuales."""
    filas = {"C": modelo["C"], **modelo["condicionales"]}
    if any(a != b for a, b in (f["rango"] for f in filas.values())):
        return None
    return {k: f["rango"][0] for k, f in filas.items()}


def conjunta(param, evidencia):
    """P(E=e|H), marginalizando C y usando la regla de la cadena."""
    if len(evidencia) != N or any(e not in (0, 1) for e in evidencia):
        raise ValueError("Se requieren cuatro observaciones binarias")
    total = 0.0
    for c in (0, 1):
        p = param["C"] if c else 1 - param["C"]
        for i, e in enumerate(evidencia):
            pref = "".join(map(str, evidencia[:i])) or "-"
            q = param[f"{c}:{pref}"]
            p *= q if e else 1 - q
        total += p
    return total


def marginales(param):
    return [sum(conjunta(param, e) for e in itertools.product((0, 1), repeat=N)
                if e[i] == 1) for i in range(N)]


def conjunta_limites(modelo):
    """Extremos exactos de P(1111|H) para intervalos independientes por fila."""
    filas = modelo["condicionales"]
    ramas = []
    for c in (0, 1):
        claves = [f"{c}:{'1' * i or '-'}" for i in range(N)]
        ramas.append(tuple(math.prod(filas[k]["rango"][j] for k in claves)
                           for j in (0, 1)))
    extremos = modelo["C"]["rango"]
    return (min((1-p)*ramas[0][0]+p*ramas[1][0] for p in extremos),
            max((1-p)*ramas[0][1]+p*ramas[1][1] for p in extremos))


def cociente_limites(a, b):
    """Cotas extendidas. Si el denominador es cero, el BF puede ser indefinido."""
    if b[1] == 0:
        return None
    return a[0] / b[1], (a[1] / b[0] if b[0] else (math.inf if a[1] else 0.0))


def marginal_limites(modelo, indice):
    """Extremos de una marginal por programación hacia atrás del árbol."""
    if not 0 <= indice < N:
        raise ValueError("Índice inválido")
    def recorrer(c, pref):
        clave = f"{c}:{''.join(map(str, pref)) or '-'}"
        qs = modelo["condicionales"][clave]["rango"]
        if len(pref) == indice:
            return tuple(qs)
        a = recorrer(c, pref + (0,))
        b = recorrer(c, pref + (1,))
        return (min((1-q)*a[0]+q*b[0] for q in qs),
                max((1-q)*a[1]+q*b[1] for q in qs))
    a, b = recorrer(0, ()), recorrer(1, ())
    ps = modelo["C"]["rango"]
    return (min((1-p)*a[0]+p*b[0] for p in ps),
            max((1-p)*a[1]+p*b[1] for p in ps))


def producto_marginal_limites(modelo):
    """Cota conservadora. Los extremos de distintas marginales pueden discrepar."""
    cotas = [marginal_limites(modelo, i) for i in range(N)]
    return tuple(math.prod(c[j] for c in cotas) for j in (0, 1))


def comparar(t, n):
    jt, jn = conjunta(t, (1,)*N), conjunta(n, (1,)*N)
    mt, mn = math.prod(marginales(t)), math.prod(marginales(n))
    return {"conjunto": jt/jn if jn else None,
            "ingenuo": mt/mn if mn else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parametros", type=Path,
                        default=Path(__file__).with_name("parametros.json"))
    args = parser.parse_args()
    red = json.loads(args.parametros.read_text(encoding="utf-8"))["hipotesis"]
    validar(red)
    t = conjunta_limites(red["T1"])
    for h in HIPOTESIS[1:]:
        n = conjunta_limites(red[h])
        print(f"T1 frente a {h}: cotas de verosimilitud {t} / {n}; "
              f"cotas BF {cociente_limites(t, n)}")
        mt = producto_marginal_limites(red["T1"])
        mn = producto_marginal_limites(red[h])
        print(f"  BF ingenuo, cotas exteriores: {cociente_limites(mt, mn)}")
        pt, pn = punto(red["T1"]), punto(red[h])
        if pt is not None and pn is not None:
            print("Comparación puntual:", comparar(pt, pn))
    print("Sin estimaciones especializadas, las cotas no cuantifican evidencia histórica.")


if __name__ == "__main__":
    main()


---

## Archivo: `red/daniel9_parametros.json`

{
  "estado": "supuestos ilustrativos sin estimación histórica",
  "p_e_dado_t": 1,
  "pesos": null,
  "nota": "null asigna pesos iguales a los 81 escenarios en el orden de grid. p_e_dado_t admite un escalar o una lista por escenario."
}


---

## Archivo: `red/daniel9_continuo.py`

"""Daniel 9 con verosimilitud del desplazamiento observado Δt (diseño de Gemini, ronda 6).

Sustituye la malla de 81 escenarios (que promediaba eventos distintos) por la densidad del mejor
desplazamiento |X| entre M_eff lecturas candidatas:
  N     : las M_eff lecturas son ruido normal de escala τ_N  → densidad del mínimo de |X|.
  T_lit : una lectura apunta al suceso con precisión σ_T; las demás son ruido.
Se marginaliza la incertidumbre de datación σ_hist y se integran priors continuos (no una malla a mano).
BF(T:N) = 1 + r·[BF(T_lit:N) − 1], con r = probabilidad de que T produzca una cronología literal.
Los priors son ilustrativos y declarados: no son estimaciones históricas.
"""
import numpy as np
from scipy.special import log_ndtr, logsumexp


def log_pdf_plegada(x, sigma):
    return 0.5 * np.log(2.0 / np.pi) - np.log(sigma) - 0.5 * (x / sigma) ** 2


def log_sup_plegada(x, sigma):
    return np.log(2.0) + log_ndtr(-x / sigma)


def log_min_N(x, tau_N, M):
    return np.log(M) + log_pdf_plegada(x, tau_N) + (M - 1.0) * log_sup_plegada(x, tau_N)


def log_min_Tlit(x, sigma_T, tau_N, M):
    t1 = log_pdf_plegada(x, sigma_T) + (M - 1.0) * log_sup_plegada(x, tau_N)
    t2 = (np.log(np.maximum(M - 1.0, 1e-300)) + log_sup_plegada(x, sigma_T)
          + log_pdf_plegada(x, tau_N) + (M - 2.0) * log_sup_plegada(x, tau_N))
    return np.where(M <= 1.0, log_pdf_plegada(x, sigma_T), np.logaddexp(t1, t2))


def bf_continuo(d_obs, n=200_000, semilla=42, mediana_tau=250.0, log_M=(np.log(3.0), np.log(30.0)),
                sigma_T=(0.5, 5.0), sigma_hist=(1.0, 2.5)):
    rng = np.random.default_rng(semilla)
    tau = np.exp(rng.normal(np.log(mediana_tau), 0.5, n))
    M = np.exp(rng.uniform(*log_M, n))
    sT = np.exp(rng.uniform(np.log(sigma_T[0]), np.log(sigma_T[1]), n))
    sh = rng.uniform(*sigma_hist, n)
    x = np.abs(d_obs + sh * rng.normal(0.0, 1.0, n))     # muestreo exacto del núcleo de datación plegado
    lT, lN = log_min_Tlit(x, sT, tau, M), log_min_N(x, tau, M)
    return float(np.exp(logsumexp(lT) - logsumexp(lN)))


if __name__ == "__main__":
    for d in (0.0, 1.0, 3.0, 10.0, 20.0):
        b = bf_continuo(d)
        print(f"d_obs = {d:5.1f} años · BF(T_lit:N) = {b:8.3f} · BF(T:N) con r = 0,1: {1 + 0.1 * (b - 1):.3f}")

---

## Archivo: `docs/rondas/ronda-6-gemini.md`

# Ronda 6 — Gemini (sobre el texto real del paquete) — secciones AL y correcciones

| Hallazgo de Gemini | Gravedad | Respuesta |
|---|---|---|
| TESIS §5 y README desincronizados (215 frente a 225; «A a AF») | Media | Corregido: 233/233, secciones A a AL |
| AG «comprobaba» Λ_física = 1 con la conservatividad finita de AF2 | Alta | Pasa a dato: es una estipulación (H1-H5), solo para leyes nomológicas |
| PR1 dejaba sin clasificar HR ≥ 1 con IC ≤ 1,05; PR6 dejaba fuera 167 a. C. exacto | Alta | Predicciones v4 (cita la huella de v3) |
| IN1-B llamaba «paralajes» a TRGB y RR Lyrae y usaba solapamiento como contraste | Media | Paralaje equivalente 1/d; se informa la diferencia en σ (1,02 y 0,78) |
| s_n2 atribuía el resultado a la guarda de Juan 1:3 | Media | Atribución corregida: lo excluye «nada crea al Creador» |
| Con unicidad + R, EsC ↔ H en todo modelo; el Beth de AF1 deja de valer | Alta | Confirmado en Z3 (AL1); declarado; la Trinidad requiere lógica con varios tipos |
| pan2 trivial | Baja | Pasa a dato |
| expande2 pasaba por construcción | Alta | Sustituido por búsqueda en Z3 sobre modelos de 1 a 6 entes (n = 1 unsat, 2-6 sat) |
| Autocreación y creación entre criaturas consistentes | Media | Confirmado (AL2); el axioma de exclusividad (Juan 1:3b) los excluye |
| AJ pasaba por construcción | Alta | Modelo continuo del desplazamiento Δt (red/daniel9_continuo.py, AL3), que puede dar BF < 1 |
| TESIS §3: H/N ambiguos, independencia «dado qué», hermenéutica como dato, Daniel ≈ 1,0 obsoleto, p₀ frente a O₀, Λ_física frente a T₁ | Alta | Corregido en §3 |
| E4: «457 a. C. + 2300 = 1844» ignora que no existe el año cero | Alta | Corregido: −456 + 2300 = 1844 |
| EVIDENCIA: Naber no localizado; Qumrán mal clasificado; Pfandl confesional; Porfirio sin fuente; Barth sin cita; E2c sin «en contra»; páginas faltantes | Media | Corregido (Naber eliminado; Qumrán retirado de «a favor»; Jerónimo; Barth 1934 y 1957; Ehrman 2014 y Casey 1991 †) |
| Expediente E2b: vv. 3b-5, ὤφθη, Gál 1:16 *en emoi*, Mc 15:42-47, final de Marcos, Mt 27:62-66, Lc 24:12/34, Jn 21 epílogo, fuentes faltantes | Media | Tabla de correcciones añadida al expediente |

Pendiente: código de `red/red_resurreccion.py` y `daniel9_parametros.json` no iban en el paquete (ya se incluyen); guarda de coherencia q ≥ p en `factor_daniel`; parámetros compartidos entre T₁ y N_j en las cotas de la red; literatura sobre enterramiento de crucificados (F_B).

---

## Archivo: `docs/rondas/ronda-6b-codex.md`

# Ronda 6b · Red estructurada

N1 · El verificador pasó 230/230 pruebas, con 74 datos citados. Las cinco pruebas nuevas de AK comprueban mecánica matemática con parámetros sintéticos.

N1 · Con 256 muestras LHS, semilla 62026, enlaces opcionales desactivados y E3=fuerte, las envolventes muestrales de BF fueron 0,162–4,847 frente a N1, 0,149–5,323 frente a N2 y 0,157–18,467 frente a N3. Los intervalos globales con rangos libres [0,1] tienen ínfimo 0 y supremo infinito. Los valores muestrales carecen de estimación histórica.

N1 · El delta es log BF ingenuo menos log BF de la red. En las muestras fue de −0,974 a 0,649 para N1, −0,466 a 0,976 para N2 y −0,668 a 0,959 para N3. Ambos signos son posibles.

N1 · En el tornado de ocho fondos LHS, las mayores variaciones 5–95% de log BF fueron FP|T1|1 (1,949 frente a N3), FB_vacia|N2_sociologico (1,708 frente a N2) y E1|0|0|0 (1,700 frente a N1). Se trata de sensibilidad al diseño de muestreo.

N4 · Las restricciones, la representación de la tasa basal y las independencias condicionales requieren revisión. Las hipótesis rivales pueden solaparse. Los rangos siguen pendientes de especialistas. Véase `red/LEEME_estructurada.md` para las definiciones y los enlaces opcionales.

## Grafo

N1 · La actualización inicial de Graphify se detuvo al producir 339 nodos frente a 411 anteriores. Se conservó el grafo anterior, se incorporó la extracción nueva y se regeneraron los grupos y la visualización. El resultado contiene 456 nodos y conserva los 411 identificadores anteriores. La unión por identificador puede conservar nodos históricos que requieran depuración futura.

---

## Sección AN del verificador

### Código

```python
print("\n=== AN. CUATRO TEORÍAS CANDIDATAS CON DATOS REALES Y SIMULACIONES (N4 la hipótesis; N1-N2 las pruebas) ===")
_T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "teoria")
# AN1 · Energía oscura que despierta (L1): w(a) = −1 + α·a³, un parámetro nuevo.
_eo = json.load(open(os.path.join(_T, "resultados_energia_oscura.json")))
d_chi_L1 = _eo["L1"]["chi2"] - _eo["LCDM"]["chi2"]; d_bic_L1 = _eo["L1"]["BIC"] - _eo["LCDM"]["BIC"]
d_bic_CPL = _eo["CPL"]["BIC"] - _eo["LCDM"]["BIC"]
prueba("Teoría L1 (energía oscura que despierta), primera prueba con 1701 supernovas Pantheon+ y 13 medidas BAO de DESI DR2, SIN fondo cósmico: con UN parámetro mejora el ajuste de ΛCDM en Δχ² ≈ −5 (≈ 2,2σ), casi igual que la parametrización CPL con dos",
       d_chi_L1 < -4 and abs(d_chi_L1 - (_eo["CPL"]["chi2"] - _eo["LCDM"]["chi2"])) < 1,
       f"Δχ²(L1 − ΛCDM) = {d_chi_L1:.2f}; Δχ²(CPL − ΛCDM) = {_eo['CPL']['chi2'] - _eo['LCDM']['chi2']:.2f}; α = {_eo['L1']['param'][2]:.3f} (1σ: {_eo['L1']['alfa_1sigma'][0]:.3f} a {_eo['L1']['alfa_1sigma'][1]:.3f}); w₀ = {-1 + _eo['L1']['param'][2]:.3f}")
prueba("Resultado honesto de L1: por el criterio BIC (que penaliza cada parámetro) ΛCDM sigue ligeramente preferido (ΔBIC = +2,4), aunque L1 supera a CPL por 7 puntos. La evidencia es sugerente, no decisiva; falta el fondo cósmico de microondas",
       0 < d_bic_L1 < 6 and d_bic_CPL - d_bic_L1 > 5, f"ΔBIC(L1) = {d_bic_L1:.2f} · ΔBIC(CPL) = {d_bic_CPL:.2f}")
# Recomprobación independiente con los datos BAO del repositorio (no depende del archivo de resultados).
import importlib.util as _ilu
_bao = [l.split() for l in open(os.path.join(_T, "datos", "desi_gaussian_bao_ALL_GCcomb_mean.txt")) if not l.startswith("#")]
_zb = np.array([float(r[0]) for r in _bao]); _yb = np.array([float(r[1]) for r in _bao]); _qb = np.array([r[2] for r in _bao])
_Cbi = np.linalg.inv(np.loadtxt(os.path.join(_T, "datos", "desi_gaussian_bao_ALL_GCcomb_cov.txt")))
def _chi2_bao(om, hrd, al):
    zg = np.concatenate([[0.0], np.geomspace(1e-4, 2.5, 4000)])
    Eg = lambda z: np.sqrt(om * (1 + z)**3 + 9e-5 * (1 + z)**4 + (1 - om - 9e-5) * np.exp(al * (1 - (1 + z)**-3)))
    from scipy.integrate import cumulative_trapezoid as _ct
    I = np.interp(_zb, zg, _ct(1 / Eg(zg), zg, initial=0))
    dm, dh = hrd * I, hrd / Eg(_zb); dv = (_zb * dm**2 * dh)**(1 / 3)
    r = _yb - np.where(_qb == "DM_over_rs", dm, np.where(_qb == "DH_over_rs", dh, dv)); return float(r @ _Cbi @ r)
_cL = _chi2_bao(*_eo["L1"]["param"]); _cA = _chi2_bao(_eo["LCDM"]["param"][0], _eo["LCDM"]["param"][1], 0.0)
prueba("Recomprobación independiente con los 13 datos de DESI guardados en el repositorio: en sus parámetros de mejor ajuste, L1 también reduce el χ² de BAO frente a ΛCDM",
       _cL < _cA, f"χ²_BAO: L1 = {_cL:.2f} · ΛCDM = {_cA:.2f}")
# AN2 · Galaxias (L2): a₀ = c·H₀/(2π), sin parámetros galácticos.
_ga = json.load(open(os.path.join(_T, "resultados_galaxias.json")))
a0f = _ga["a0_libre_con_Y_por_galaxia"]; a0c = _ga["a0_cosmo"]["67.4"]; lo_, hi_ = sorted(_ga["a0_rango_Ydisco_0.4_0.6"])
prueba("Teoría L2 (la aceleración de las galaxias la fija la expansión del universo, a₀ = cH₀/2π): con H₀ = 67,4 predice a₀ = 1,04 × 10⁻¹⁰ m/s², dentro del rango que dan las 175 galaxias SPARC según el cociente masa-luz (0,75 a 1,14 × 10⁻¹⁰)",
       lo_ < a0c < hi_, f"a₀ ajustado = {a0f:.3e} · predicho = {a0c:.3e} · rango sistemático {lo_:.2e} a {hi_:.2e}")
dchi_L2 = _ga["chi2"]["L2_H0_67.4_Y_por_galaxia"] - _ga["chi2"]["RAR_a0_libre_Y_por_galaxia"]
prueba("Resultado honesto de L2: fijar a₀ por la cosmología empeora el ajuste frente a dejarlo libre (Δχ² ≈ +215 en 3389 puntos), y el halo de materia oscura NFW ajustado galaxia por galaxia sigue siendo el mejor por BIC. L2 queda en tensión: no se confirma",
       dchi_L2 > 100 and _ga["BIC"]["NFW_por_galaxia"] < _ga["BIC"]["L2_H0_67.4_Y_por_galaxia"],
       f"Δχ²(L2 − a₀ libre) = {dchi_L2:.0f} · BIC: NFW {_ga['BIC']['NFW_por_galaxia']:.0f}, RAR libre {_ga['BIC']['RAR_a0_libre_Y_por_galaxia']:.0f}, L2 {_ga['BIC']['L2_H0_67.4_Y_por_galaxia']:.0f}")
# AN3 · Decoherencia gravitacional (L3).
_spec = _ilu.spec_from_file_location("dg", os.path.join(_T, "decoherencia_gravitacional.py")); _dg = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_dg)
_w0, _ = _dg.W_mc(0.0, n=150_000); _w2, _ = _dg.W_mc(2.0, n=150_000, semilla=3)
prueba("Simulación Monte Carlo de la energía gravitacional de dos esferas superpuestas: coincide con la fórmula exacta (0,700 G m²/R para d = 2R)",
       abs((_w0 - _w2) - 0.7) < 0.01, f"MC = {_w0 - _w2:.4f} · exacta = 0,7000")
prueba("Simulación de la ecuación maestra de Lindblad: la coherencia decae exactamente como e^(−t/τ)",
       abs(_dg.lindblad(1.0, 1.0, pasos=4000) - np.exp(-1)) < 1e-6)
_dc = json.load(open(os.path.join(_T, "resultados_decoherencia.json")))["predicciones"]
_bmv = [v for k, v in _dc.items() if "BMV" in k][0]["tau_s"]; _mol = [v for k, v in _dc.items() if "Molécula" in k][0]["tau_s"]
prueba("Teoría L3 coherente con lo observado: para las moléculas más grandes que ya mostraron interferencia, predice un colapso en ≈ 10¹¹ s, mucho más que la duración del experimento (milisegundos); no la refuta",
       _mol > 1e3, f"τ(molécula) = {_mol:.1e} s")
prueba("Predicción decisiva de L3: en el experimento propuesto BMV (microdiamante de 10⁻¹⁴ kg separado 250 µm) la superposición colapsaría en ≈ 12 ms, mucho antes de los segundos que necesita BMV. Si BMV mantiene la coherencia, L3 queda refutada",
       0.001 < _bmv < 0.1, f"τ(BMV) = {_bmv * 1e3:.1f} ms")
# AN4 · Orden desde el caos (Kuramoto).
_spec = _ilu.spec_from_file_location("oc", os.path.join(_T, "orden_desde_el_caos.py")); _oc = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_oc)
_r_bajo = _oc.simular(0.5, N=2000, T=100); _r_alto = _oc.simular(2.0, N=2000, T=100)
prueba("Orden desde el caos (Kuramoto, N1): por debajo del umbral K_c = 2γ los osciladores siguen desordenados; por encima surge el orden con r = √(1 − K_c/K). La simulación reproduce la fórmula",
       _r_bajo < 0.1 and abs(_r_alto - np.sqrt(0.5)) < 0.02, f"K = 0,5: r = {_r_bajo:.3f} (teoría 0) · K = 2: r = {_r_alto:.3f} (teoría {np.sqrt(0.5):.3f})")
dato("Balance de las cuatro teorías candidatas: L1 (energía oscura) mejora el ajuste pero no gana por BIC; L2 (galaxias) queda en tensión con los datos; L3 (gravedad cuántica) es coherente y tiene una prueba decisiva pendiente (BMV); L4 es matemática y reproduce su fórmula",
     "ninguna se presenta como verdadera: son hipótesis N4 con su prueba registrada")
```

### Salida real

```
=== AN. CUATRO TEORÍAS CANDIDATAS CON DATOS REALES Y SIMULACIONES (N4 la hipótesis; N1-N2 las pruebas) ===
✔ Teoría L1 (energía oscura que despierta), primera prueba con 1701 supernovas Pantheon+ y 13 medidas BAO de DESI DR2, SIN fondo cósmico: con UN parámetro mejora el ajuste de ΛCDM en Δχ² ≈ −5 (≈ 2,2σ), casi igual que la parametrización CPL con dos — Δχ²(L1 − ΛCDM) = -4.96; Δχ²(CPL − ΛCDM) = -5.11; α = 0.126 (1σ: 0.075 a 0.175); w₀ = -0.874
✔ Resultado honesto de L1: por el criterio BIC (que penaliza cada parámetro) ΛCDM sigue ligeramente preferido (ΔBIC = +2,4), aunque L1 supera a CPL por 7 puntos. La evidencia es sugerente, no decisiva; falta el fondo cósmico de microondas — ΔBIC(L1) = 2.42 · ΔBIC(CPL) = 9.64
✔ Recomprobación independiente con los 13 datos de DESI guardados en el repositorio: en sus parámetros de mejor ajuste, L1 también reduce el χ² de BAO frente a ΛCDM — χ²_BAO: L1 = 8.80 · ΛCDM = 10.92
✔ Teoría L2 (la aceleración de las galaxias la fija la expansión del universo, a₀ = cH₀/2π): con H₀ = 67,4 predice a₀ = 1,04 × 10⁻¹⁰ m/s², dentro del rango que dan las 175 galaxias SPARC según el cociente masa-luz (0,75 a 1,14 × 10⁻¹⁰) — a₀ ajustado = 8.926e-11 · predicho = 1.042e-10 · rango sistemático 7.47e-11 a 1.14e-10
✔ Resultado honesto de L2: fijar a₀ por la cosmología empeora el ajuste frente a dejarlo libre (Δχ² ≈ +215 en 3389 puntos), y el halo de materia oscura NFW ajustado galaxia por galaxia sigue siendo el mejor por BIC. L2 queda en tensión: no se confirma — Δχ²(L2 − a₀ libre) = 215 · BIC: NFW 7921, RAR libre 9697, L2 9904
✔ Simulación Monte Carlo de la energía gravitacional de dos esferas superpuestas: coincide con la fórmula exacta (0,700 G m²/R para d = 2R) — MC = 0.7010 · exacta = 0,7000
✔ Simulación de la ecuación maestra de Lindblad: la coherencia decae exactamente como e^(−t/τ) 
✔ Teoría L3 coherente con lo observado: para las moléculas más grandes que ya mostraron interferencia, predice un colapso en ≈ 10¹¹ s, mucho más que la duración del experimento (milisegundos); no la refuta — τ(molécula) = 6.2e+11 s
✔ Predicción decisiva de L3: en el experimento propuesto BMV (microdiamante de 10⁻¹⁴ kg separado 250 µm) la superposición colapsaría en ≈ 12 ms, mucho antes de los segundos que necesita BMV. Si BMV mantiene la coherencia, L3 queda refutada — τ(BMV) = 11.6 ms
✔ Orden desde el caos (Kuramoto, N1): por debajo del umbral K_c = 2γ los osciladores siguen desordenados; por encima surge el orden con r = √(1 − K_c/K). La simulación reproduce la fórmula — K = 0,5: r = 0.031 (teoría 0) · K = 2: r = 0.705 (teoría 0.707)
• Balance de las cuatro teorías candidatas: L1 (energía oscura) mejora el ajuste pero no gana por BIC; L2 (galaxias) queda en tensión con los datos; L3 (gravedad cuántica) es coherente y tiene una prueba decisiva pendiente (BMV); L4 es matemática y reproduce su fórmula — ninguna se presenta como verdadera: son hipótesis N4 con su prueba registrada
```

---

## Sección AO del verificador

### Código

```python
print("\n=== AO. PRUEBAS PARA TUMBAR LAS TEORÍAS CANDIDATAS (lo que podría hacerlas caer) ===")
_cm = json.load(open(os.path.join(_T, "resultados_energia_oscura_cmb.json")))
prueba("L1 frente a la prueba más exigente (supernovas + BAO + fondo cósmico de Planck 2018): la señal DESAPARECE. α = 0,003, compatible con cero (1σ: −0,025 a 0,05); L1 y ΛCDM empatan (Δχ² ≈ 0). L1 ya no mejora nada: queda sin apoyo",
       abs(_cm["L1"]["x"][3]) < 0.03 and _cm["L1"]["alfa_1sigma"][0] < 0 < _cm["L1"]["alfa_1sigma"][1] and abs(_cm["L1"]["chi2"] - _cm["LCDM"]["chi2"]) < 1,
       f"α = {_cm['L1']['x'][3]:.4f}; Δχ²(L1 − ΛCDM) = {_cm['L1']['chi2'] - _cm['LCDM']['chi2']:.2f}; Δχ²(CPL − ΛCDM) = {_cm['CPL']['chi2'] - _cm['LCDM']['chi2']:.2f}")
prueba("Por qué cae L1: las sondas no están de acuerdo. Las supernovas piden α > 0 y BAO + CMB piden α < 0, que L1 no puede dar sin cruzar w = −1; los datos que insinúan energía oscura dinámica parecen pedir un cruce que L1 no tiene",
       _cm["solo_SN"] > 0.03 and _cm["solo_BAO_CMB"] < -0.03, f"solo supernovas α = {_cm['solo_SN']:.3f} · BAO + CMB α = {_cm['solo_BAO_CMB']:.3f}")
prueba("Jackknife (quitar cada uno de los 13 datos de DESI, uno a la vez): con el CMB incluido, ningún dato aislado vuelve a dar a L1 una señal de α > 0,05",
       max(_cm["jackknife"]) < 0.05, "α al quitar cada dato: " + ", ".join(f"{x:.3f}" for x in _cm["jackknife"]))
dato("Limitación de la prueba con CMB: los priors comprimidos de Planck (Chen, Huang y Wang 2019) se derivaron suponiendo ΛCDM; un análisis completo con los espectros del CMB podría mover algo el resultado",
     "aun así, la tensión entre supernovas y BAO + CMB es el criterio de fallo que se buscaba")
_gp = json.load(open(os.path.join(_T, "resultados_galaxias_pruebas.json")))
prueba("Prueba de universalidad para L2: si a₀ es una constante cósmica, debe salir igual en galaxias grandes y pequeñas. En este análisis sale distinta a 4,3σ (1,31 frente a 0,67 × 10⁻¹⁰) y también entre galaxias pobres y ricas en gas (3,5σ). L2, en su forma simple, falla esta prueba",
       _gp["tension_tamano_sigma"] > 3 and _gp["tension_gas_sigma"] > 3,
       f"grandes {_gp['grandes (V_max > mediana)']['a0']:.2e} · pequeñas {_gp['pequeñas (V_max ≤ mediana)']['a0']:.2e} · tensión {_gp['tension_tamano_sigma']:.1f}σ y {_gp['tension_gas_sigma']:.1f}σ")
dato("Advertencia sobre la prueba de L2: el análisis no trata la distancia, la inclinación ni el soporte por presión de las galaxias enanas; con esos parámetros de molestia la literatura (Li y otros, A&A 615, A3, 2018) encuentra un a₀ compatible con universal",
     f"pendiente de repetir así; Tully-Fisher bariónica aproximada: pendiente {_gp['tully_fisher']['pendiente']:.2f} (se esperaba 4; el estimador de masa usado aquí es tosco)")
_gm = json.load(open(os.path.join(_T, "resultados_galaxias_molestia.json")))
prueba("Intento de resolver L2 (distancia ±20 % y masa-luz ±0,1 dex por galaxia, como Li y otros 2018): el a₀ global sube a 1,14 × 10⁻¹⁰ y queda muy cerca de cH₀/2π; el castigo por fijarlo baja de Δχ² ≈ 215 a ≈ 28 (H₀ = 67,4) y ≈ 8 (H₀ = 73). L2 mejora mucho",
       1.0e-10 < _gm["todas"]["a0"] < 1.25e-10 and _gm["L2_chi2_extra"] < 60 and _gm["L2_chi2_extra_H0_73"] < _gm["L2_chi2_extra"],
       f"a₀ = {_gm['todas']['a0']:.3e} · Δχ²(L2, H₀ = 67,4) = {_gm['L2_chi2_extra']:.1f} · Δχ²(L2, H₀ = 73) = {_gm['L2_chi2_extra_H0_73']:.1f}")
prueba("Pero la prueba de universalidad sigue fallando con esos parámetros: grandes 1,64 frente a pequeñas 0,70 × 10⁻¹⁰ (≈ 4,9σ). Falta modelar el soporte por presión de las enanas y las inclinaciones; mientras tanto, L2 queda en tensión",
       _gm["tension_sigma"] > 3, f"tensión {_gm['tension_sigma']:.1f}σ")
_pe = json.load(open(os.path.join(_T, "resultados_pruebas_extra.json")))
prueba("L3 se puede poner a prueba en casi todo su rango: el experimento BMV la refutaría para cualquier resolución R₀ entre el mínimo permitido (4 Å) y ≈ 0,1 mm; solo si R₀ fuera mayor que eso escaparía",
       4e-10 < 1e-6 < _pe["L3"]["R0_maximo_comprobable_m"] < 1e-3, f"R₀ máximo comprobable ≈ {_pe['L3']['R0_maximo_comprobable_m'] * 1e3:.2f} mm; τ con R₀ = 1 mm: {_pe['L3']['tau_si_R0_1mm_s']:.0f} s")
prueba("L4 con otra distribución (gaussiana): la teoría predice el umbral K_c = σ√(8/π) ≈ 0,80; la simulación lo encuentra entre 0,80 y 0,85. Pasa una prueba que podía fallar",
       0.75 <= _pe["L4_gauss"]["Kc_simulado_aprox"] <= 0.85 + 1e-9 and abs(_pe["L4_gauss"]["Kc_teorico"] - 0.7979) < 1e-3,
       f"teoría {_pe['L4_gauss']['Kc_teorico']:.3f} · simulación ≈ {_pe['L4_gauss']['Kc_simulado_aprox']:.2f}")
prueba("L4, tamaño finito: por debajo del umbral, el «orden» que queda es ruido y cae como 1/√N (pendiente −0,5); la simulación da −0,47",
       abs(_pe["L4_tamano"]["pendiente_loglog"] + 0.5) < 0.1, f"pendiente = {_pe['L4_tamano']['pendiente_loglog']:.2f}")
```

### Salida real

```
=== AO. PRUEBAS PARA TUMBAR LAS TEORÍAS CANDIDATAS (lo que podría hacerlas caer) ===
✔ L1 frente a la prueba más exigente (supernovas + BAO + fondo cósmico de Planck 2018): la señal DESAPARECE. α = 0,003, compatible con cero (1σ: −0,025 a 0,05); L1 y ΛCDM empatan (Δχ² ≈ 0). L1 ya no mejora nada: queda sin apoyo — α = 0.0032; Δχ²(L1 − ΛCDM) = -0.00; Δχ²(CPL − ΛCDM) = -2.15
✔ Por qué cae L1: las sondas no están de acuerdo. Las supernovas piden α > 0 y BAO + CMB piden α < 0, que L1 no puede dar sin cruzar w = −1; los datos que insinúan energía oscura dinámica parecen pedir un cruce que L1 no tiene — solo supernovas α = 0.092 · BAO + CMB α = -0.126
✔ Jackknife (quitar cada uno de los 13 datos de DESI, uno a la vez): con el CMB incluido, ningún dato aislado vuelve a dar a L1 una señal de α > 0,05 — α al quitar cada dato: 0.004, 0.003, 0.001, 0.000, -0.005, 0.007, 0.027, 0.008, 0.015, 0.006, 0.006, 0.008, 0.010
• Limitación de la prueba con CMB: los priors comprimidos de Planck (Chen, Huang y Wang 2019) se derivaron suponiendo ΛCDM; un análisis completo con los espectros del CMB podría mover algo el resultado — aun así, la tensión entre supernovas y BAO + CMB es el criterio de fallo que se buscaba
✔ Prueba de universalidad para L2: si a₀ es una constante cósmica, debe salir igual en galaxias grandes y pequeñas. En este análisis sale distinta a 4,3σ (1,31 frente a 0,67 × 10⁻¹⁰) y también entre galaxias pobres y ricas en gas (3,5σ). L2, en su forma simple, falla esta prueba — grandes 1.31e-10 · pequeñas 6.65e-11 · tensión 4.3σ y 3.5σ
• Advertencia sobre la prueba de L2: el análisis no trata la distancia, la inclinación ni el soporte por presión de las galaxias enanas; con esos parámetros de molestia la literatura (Li y otros, A&A 615, A3, 2018) encuentra un a₀ compatible con universal — pendiente de repetir así; Tully-Fisher bariónica aproximada: pendiente 3.16 (se esperaba 4; el estimador de masa usado aquí es tosco)
✔ Intento de resolver L2 (distancia ±20 % y masa-luz ±0,1 dex por galaxia, como Li y otros 2018): el a₀ global sube a 1,14 × 10⁻¹⁰ y queda muy cerca de cH₀/2π; el castigo por fijarlo baja de Δχ² ≈ 215 a ≈ 28 (H₀ = 67,4) y ≈ 8 (H₀ = 73). L2 mejora mucho — a₀ = 1.136e-10 · Δχ²(L2, H₀ = 67,4) = 27.7 · Δχ²(L2, H₀ = 73) = 7.6
✔ Pero la prueba de universalidad sigue fallando con esos parámetros: grandes 1,64 frente a pequeñas 0,70 × 10⁻¹⁰ (≈ 4,9σ). Falta modelar el soporte por presión de las enanas y las inclinaciones; mientras tanto, L2 queda en tensión — tensión 4.9σ
✔ L3 se puede poner a prueba en casi todo su rango: el experimento BMV la refutaría para cualquier resolución R₀ entre el mínimo permitido (4 Å) y ≈ 0,1 mm; solo si R₀ fuera mayor que eso escaparía — R₀ máximo comprobable ≈ 0.11 mm; τ con R₀ = 1 mm: 558 s
✔ L4 con otra distribución (gaussiana): la teoría predice el umbral K_c = σ√(8/π) ≈ 0,80; la simulación lo encuentra entre 0,80 y 0,85. Pasa una prueba que podía fallar — teoría 0.798 · simulación ≈ 0.85
✔ L4, tamaño finito: por debajo del umbral, el «orden» que queda es ruido y cae como 1/√N (pendiente −0,5); la simulación da −0,47 — pendiente = -0.47
```

---

## Archivo: `predicciones_registradas.json`

```json
{
 "version": 5,
 "fecha_registro": "2026-12-21",
 "reemplaza": {
  "version": 4,
  "sha256": "c762c75e90861681d2802538bb0653290dde9d741ec1fd7a5de4a319cbacbe6a",
  "motivo": "Se añaden las predicciones de las teorías candidatas L1 (energía oscura) y L3 (decoherencia gravitacional)."
 },
 "advertencia": "La huella SHA-256 prueba que el texto no cambió, no cuándo se escribió. La fecha la fija el historial público del repositorio (commit firmado por GitHub) u OpenTimestamps.",
 "regla_general": "Cada entrada tiene tres salidas: apoyo, fallo o inconcluso. Un resultado inconcluso nunca se reinterpreta como confirmación. La ausencia de hallazgos no confirma nada.",
 "predicciones": [
  {
   "id": "PR1",
   "clase": "predicción",
   "area": "salud (N2)",
   "prediccion": "En la primera publicación revisada por pares de AHS-2 que use un seguimiento de mortalidad posterior a 2015 (aún no publicado a la fecha de registro), con modelo de Cox definido en el propio artículo, el HR de mortalidad por todas las causas de los vegetarianos combinados frente a los no vegetarianos, estimado a los 65 años, será < 1,00 con límite superior del IC 95 % ≤ 1,05.",
   "falla_si": "HR ≥ 1,00, cualquiera que sea el intervalo de confianza.",
   "inconcluso_si": "HR < 1,00 pero límite superior del IC 95 % > 1,05, o el artículo no da una estimación a los 65 años.",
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
   "prediccion": "Hipótesis textual: antes de 167 a. C. circulaba una forma de Daniel 9:24-27 que contenía sustancialmente las setenta semanas, la división 7 + 62 + 1, el Mesías Príncipe (māšîaḥ nāgîd) y su eliminación (yikkārēt). Cuenta como apoyo un testimonio manuscrito autenticado, con procedencia verificable, cuyo límite cronológico más reciente sea estrictamente anterior a 167 a. C. (el año 167 a. C. ya cuenta como «no anterior») y que conserve material suficiente para comprobar esos elementos.",
   "falla_si": "se establece, con evidencia manuscrita y análisis crítico independiente, que esa forma textual se incorporó en 167 a. C. o después Una variante aislada, una diferencia de traducción (TM, griego antiguo, Teodoción) o una omisión en un fragmento incompleto no cuentan como falsación.",
   "inconcluso_si": "no aparece ningún testimonio estrictamente anterior a 167 a. C. (el estado actual), o el que aparece es demasiado fragmentario para comprobar los elementos, o su procedencia o datación están en disputa entre especialistas.",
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
  },
  {
   "id": "PR8",
   "clase": "predicción",
   "area": "cosmología (N4), teoría L1",
   "prediccion": "Con los datos BAO finales de DESI combinados con supernovas y fondo cósmico de microondas, el parámetro α del modelo L1 (w = −1 + α·a³) será positivo con al menos 3σ.",
   "falla_si": "α es compatible con 0 a 2σ y su error es ≤ 0,03, o α < 0 con 2σ.",
   "inconcluso_si": "α > 0 con menos de 3σ, o el error de α es > 0,03.",
   "naturalista_firmaria": true,
   "nota": "Ajuste actual (Pantheon+ y DESI DR2, sin fondo cósmico): α = 0,126, intervalo 1σ 0,075 a 0,175. Es física, no teología."
  },
  {
   "id": "PR9",
   "clase": "predicción",
   "area": "gravedad cuántica (N4), teoría L3",
   "prediccion": "Una masa de al menos 10⁻¹⁴ kg en superposición de posiciones separadas al menos 100 µm perderá la coherencia en un tiempo del orden de τ = ħ/ΔE_G (≈ 12 ms para el diseño BMV), aunque el entorno esté aislado.",
   "falla_si": "un experimento así mantiene la coherencia durante 0,1 s o más.",
   "inconcluso_si": "el experimento no alcanza esas masas o separaciones, o no puede separar la decoherencia ambiental.",
   "naturalista_firmaria": true,
   "nota": "Aproximación de densidad uniforme, válida si el parámetro R₀ del modelo Diósi-Penrose es ≳ 4 Å."
  }
 ]
}
```
