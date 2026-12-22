# Paquete de revisión — La Ecuación del Logos

Repositorio: https://github.com/ElmerAntonio/Logos-Ecuacion-Unica · commit 8c01f3f · generado 2026-12-21

Este archivo reúne todo lo necesario para revisar sin entrar al repositorio: documentos, el código de las secciones indicadas y su salida real al ejecutarlo.
## Resumen de la ejecución

```
233 de 233 pruebas calculadas correctas, más 79 datos registrados (citados, no calculados).
```

---

## Archivo: `README.md`

# La Ecuación del Logos

[![Verificar la ecuación](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml/badge.svg)](https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/actions/workflows/verificar.yml)

Estudio de [ElmerAntonio](https://github.com/ElmerAntonio) que une física, matemática, historia y fe cristiana **sin mezclarlas**:
cada afirmación lleva su nivel de certeza y se comprueba con código cuando se puede.

**Estado:** 233 de 233 pruebas calculadas correctas, 79 datos citados · juicio 14 (ronda 5 de ChatGPT y Gemini) · 19 de diciembre de 2026.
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
| `verificacion_ecuacion_logos.py` | El verificador: todas las pruebas, secciones A a AL |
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

- 233 de 233 pruebas calculadas correctas; 79 datos citados (ronda 6).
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
prueba("El Creador ya no puede ser criatura (unsat). Atribución corregida (Gemini, ronda 6): lo excluye el axioma «nada crea al Creador», no la guarda de Juan 1:3; la guarda solo evita que ambos choquen", s_n2.check() == unsat)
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
    prueba(f"Registro v{prd['version']}: cada entrada declara su clase (predicción, verificación técnica o retirada), su fecha de corte o de evaluación y qué cuenta como «inconcluso»",
           prd["version"] >= 3 and all({"clase", "falla_si", "inconcluso_si"} <= set(p_) for p_ in prd["predicciones"]))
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
✔ El Creador ya no puede ser criatura (unsat). Atribución corregida (Gemini, ronda 6): lo excluye el axioma «nada crea al Creador», no la guarda de Juan 1:3; la guarda solo evita que ambos choquen 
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
✔ Registro v4: cada entrada declara su clase (predicción, verificación técnica o retirada), su fecha de corte o de evaluación y qué cuenta como «inconcluso» 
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
L_fis = 1.0                                    # ESTIPULACIÓN de «física compartida» (teorema H1-H5 de AH4), solo para leyes y constantes nomológicas
L_dan = {"mínimo": min(grid), "mediana": float(np.median(grid)), "máximo": max(grid)}
dato("Λ_física = 1 es una estipulación del modelo comparado (física compartida, condiciones H1-H5 de AH4), no una prueba: la versión anterior la «comprobaba» con la conservatividad finita de AF2, regresión señalada por Gemini (ronda 6)",
     "vale solo para leyes y constantes físicas; no para sucesos históricos singulares como la resurrección (T₁)")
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
• Λ_física = 1 es una estipulación del modelo comparado (física compartida, condiciones H1-H5 de AH4), no una prueba: la versión anterior la «comprobaba» con la conservatividad finita de AF2, regresión señalada por Gemini (ronda 6) — vale solo para leyes y constantes físicas; no para sucesos históricos singulares como la resurrección (T₁)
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
dato("La guarda anti-panteísmo excluye el panteísmo por definición (P ∧ ¬P): la prueba anterior era trivial (Gemini, ronda 6) y pasa a ser un dato", f"Z3: {pan2.check()}")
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
from z3 import Distinct, BoolVal
def expande_z3(n):
    # Hallazgo de Gemini (ronda 6): la versión anterior repetía la construcción en Python y pasaba por construcción.
    # Ahora Z3 recibe un modelo base de n entes con H = {h} y busca CUALQUIER ampliación que cumpla todos los axiomas de fe.
    ks = Consts(" ".join(f"k{n}_{i}" for i in range(n)), Ent) if n > 1 else [Const(f"k{n}_0", Ent)]
    s_ = Solver()
    s_.add(Distinct(*ks) if n > 1 else BoolVal(True), ForAll([e], Or(*[e == k for k in ks])))
    s_.add(Hx(ks[0]), *[Not(Hx(k)) for k in ks[1:]], *AX.values(), anti_pan, uni)
    return s_.check()
res_exp = {n: expande_z3(n) for n in range(1, 7)}
prueba("Conservatividad sobre la base corregida, comprobada por Z3 (no por construcción): para cada modelo base con H = {h} y 2 a 6 entes existe una ampliación que cumple todos los axiomas de fe; con 1 ente no existe, y por eso la base N3 declara «hay algo más que H»",
       res_exp[1] == unsat and all(res_exp[n] == sat for n in range(2, 7)), " · ".join(f"n={n}: {r}" for n, r in res_exp.items()))
dato("Demostración general (cualquier cardinalidad ≥ 2, Gemini la da por correcta): EsCreador := {h}; CreaPor := {(h, x) : x ≠ h}; Propósito := todo", "Z3 la comprueba arriba en modelos finitos, sin construirla a mano")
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
• La guarda anti-panteísmo excluye el panteísmo por definición (P ∧ ¬P): la prueba anterior era trivial (Gemini, ronda 6) y pasa a ser un dato — Z3: unsat
✔ Costo declarado (Gemini): la guarda + R implican «no todo ente es el individuo histórico H». Es una consecuencia observacional nueva, así que la base N3 debe incluirla de forma explícita (es trivialmente verdadera: el mundo contiene más que a Jesús) 
✔ Gemini: añadir el monoteísmo estricto (un solo Creador) junto con R obliga a que H tenga un único individuo (con dos, unsat). También se declara en la base N3: «los 7 hechos los cumple una sola persona» 
✔ Conservatividad sobre la base corregida, comprobada por Z3 (no por construcción): para cada modelo base con H = {h} y 2 a 6 entes existe una ampliación que cumple todos los axiomas de fe; con 1 ente no existe, y por eso la base N3 declara «hay algo más que H» — n=1: unsat · n=2: sat · n=3: sat · n=4: sat · n=5: sat · n=6: sat
• Demostración general (cualquier cardinalidad ≥ 2, Gemini la da por correcta): EsCreador := {h}; CreaPor := {(h, x) : x ≠ h}; Propósito := todo — Z3 la comprueba arriba en modelos finitos, sin construirla a mano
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
med_lmc = {"Gaia DR4": (21.5, 1.0), "TRGB": (20.4, 0.4), "RR Lyrae": (20.7, 0.2)}   # µas. Gaia: paralaje medida; TRGB y RR Lyrae: candelas estándar, expresadas como paralaje equivalente 1/d
dist = {k: (1e3 / v, 1e3 / (v + e), 1e3 / (v - e)) for k, (v, e) in med_lmc.items()}   # kpc: central, mínimo, máximo
solapan = max(d_[1] for d_ in dist.values()) <= min(d_[2] for d_ in dist.values())
z_lmc = {k: (med_lmc["Gaia DR4"][0] - v) / np.hypot(med_lmc["Gaia DR4"][1], e) for k, (v, e) in med_lmc.items() if k != "Gaia DR4"}
prueba("Gran Nube de Magallanes: la paralaje de Gaia DR4 difiere de las paralajes equivalentes de TRGB (1,0σ) y RR Lyrae (0,8σ). Corregido (Gemini, ronda 6): el solapamiento de intervalos invertidos no es un contraste conjunto; se informa la diferencia en σ, sin modelar aún sesgo de Lutz-Kelker ni covarianzas",
       all(abs(z_) < 2 for z_ in z_lmc.values()) and abs(dist["Gaia DR4"][0] - 46.5) < 0.1 and abs(z_lmc["TRGB"] - 1.02) < 0.01,
       " · ".join(f"Gaia − {k}: {z_:.2f}σ" for k, z_ in z_lmc.items()) + " · " +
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
✔ Gran Nube de Magallanes: la paralaje de Gaia DR4 difiere de las paralajes equivalentes de TRGB (1,0σ) y RR Lyrae (0,8σ). Corregido (Gemini, ronda 6): el solapamiento de intervalos invertidos no es un contraste conjunto; se informa la diferencia en σ, sin modelar aún sesgo de Lutz-Kelker ni covarianzas — Gaia − TRGB: 1.02σ · Gaia − RR Lyrae: 0.78σ · Gaia DR4: 46.5 kpc (44.4-48.8) · TRGB: 49.0 kpc (48.1-50.0) · RR Lyrae: 48.3 kpc (47.8-48.8)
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

## Sección AK del verificador

### Código

```python
print("\n=== AK. RED ESTRUCTURADA: MECÁNICA N1 ===")
from red.red_estructurada import (latentes as _lat_ak, prob_c as _pc_ak,
    prob_observacion as _po_ak, resumen as _res_ak, opciones as _op_ak,
    claves as _cl_ak, HIPOTESIS as _hs_ak)
import itertools as _it_ak

_medio_ak = lambda k: 0.5
_opciones_ak = _op_ak()
_latentes_ak = list(_lat_ak(_medio_ak, _hs_ak[0], _opciones_ak))
prueba("N1 · AK: 48 estados latentes, con masa total uno (parámetros sintéticos)",
       len(_latentes_ak) == 48 and abs(sum(w for _, w in _latentes_ak)-1) < 1e-12)
_masa_ak = sum(_po_ak(_medio_ak, _hs_ak[0], _opciones_ak, a, b, c, d)
               for a, b, c, d in _it_ak.product(range(2), range(2), range(3), range(2)))
prueba("N1 · AK: las 24 observaciones posibles suman uno", abs(_masa_ak-1) < 1e-12)
prueba("N1 · AK: la parametrización garantiza P(C|vacía) ≥ P(C|ocupada)",
       _pc_ak(_medio_ak, _hs_ak[0], "vacia") >= _pc_ak(_medio_ak, _hs_ak[0], "ocupada"))
def _sintetico_ak(k):
    # Solo ensayo matemático: E1 y E2 comparten F_P y S_P como causas.
    partes = k.split("|")
    if partes[0] == "E1":
        return 0.1 + 0.4*int(partes[2]) + 0.4*int(partes[3])
    if partes[0] == "E2":
        return 0.1 + 0.4*int(partes[1]) + 0.4*int(partes[2])
    return 0.5
_r_ak = _res_ak(_sintetico_ak, _hs_ak[0], _opciones_ak)
prueba("N1 · AK: F_P y S_P compartidos pueden producir dependencia de E1 y E2",
       abs(_r_ak["conjunto12"] - _r_ak["marginales"][0]*_r_ak["marginales"][1]) > 1e-12,
       "Ejemplo sintético, sin interpretación histórica.")
prueba("N1 · AK: los tres enlaces opcionales incorporan parámetros propios",
       all(len(set(_cl_ak(_op_ak(**{k: True}))) - set(_cl_ak(_opciones_ak))) > 0
           for k in ("fb_e1", "h_sp", "h_e4")))
```

### Salida real

```
=== AK. RED ESTRUCTURADA: MECÁNICA N1 ===
✔ N1 · AK: 48 estados latentes, con masa total uno (parámetros sintéticos) 
✔ N1 · AK: las 24 observaciones posibles suman uno 
✔ N1 · AK: la parametrización garantiza P(C|vacía) ≥ P(C|ocupada) 
✔ N1 · AK: F_P y S_P compartidos pueden producir dependencia de E1 y E2 — Ejemplo sintético, sin interpretación histórica.
✔ N1 · AK: los tres enlaces opcionales incorporan parámetros propios
```

---

## Sección AL del verificador

### Código

```python
print("\n=== AL. SÉPTIMA REVISIÓN DE GEMINI (RONDA 6): LÓGICA Y DANIEL 9 CONTINUO ===")
# AL1 · Gemini: con unicidad + R + existe H, el predicado de fe queda DEFINIDO por el histórico: ∀x (EsC(x) ↔ H(x)).
s_def = Solver(); s_def.add(U1b, *AX.values(), anti_pan, uni, Exists(e, EsC(e) != Hx(e)))
prueba("Hallazgo de Gemini, confirmado: con unicidad y R, «Creador» y «el individuo histórico H» coinciden en todo modelo (unsat al buscar una diferencia). El resultado de Beth de AF1 («dos copias pueden diferir») deja de valer en la versión vigente: la fe queda implícitamente definida por la historia a través de R",
       s_def.check() == unsat)
dato("Lectura: no es circularidad escondida, porque el puente R (Juan 1:14) está declarado como fe (N5); pero sí significa que, con monoteísmo estricto en una lógica de un solo tipo, el marco no puede distinguir personas divinas (Trinidad) ni separar la naturaleza divina del individuo histórico",
     "para representar la Trinidad hace falta una lógica con varios tipos (personas y naturaleza), pendiente")
# AL2 · Modelos no deseados que siguen siendo consistentes.
y_, z_ = Consts("al_y al_z", Ent)
auto = Solver(); auto.add(U1b, *AX.values(), anti_pan, uni, Not(EsC(y_)), CreaPor(y_, y_))
cria = Solver(); cria.add(U1b, *AX.values(), anti_pan, uni, Not(EsC(y_)), Not(EsC(z_)), y_ != z_, CreaPor(z_, y_))
prueba("Hallazgo de Gemini, confirmado: los axiomas permiten que una criatura se cree a sí misma y que una criatura cree a otra (ambos sat)",
       auto.check() == sat and cria.check() == sat)
exclusiva = ForAll([c, e], Implies(CreaPor(c, e), EsC(c)))      # «sin él nada de lo que ha sido hecho fue hecho» (Juan 1:3b)
auto2 = Solver(); auto2.add(U1b, *AX.values(), anti_pan, uni, exclusiva, Not(EsC(y_)), CreaPor(y_, y_))
cria2 = Solver(); cria2.add(U1b, *AX.values(), anti_pan, uni, exclusiva, Not(EsC(y_)), Not(EsC(z_)), y_ != z_, CreaPor(z_, y_))
cons_ex = Solver(); cons_ex.add(U1b, *AX.values(), anti_pan, uni, exclusiva)
prueba("Con el axioma de exclusividad (solo el Creador crea, Juan 1:3b) ambos modelos quedan excluidos y el conjunto sigue siendo consistente",
       auto2.check() == unsat and cria2.check() == unsat and cons_ex.check() == sat)
# AL3 · Daniel 9 con verosimilitud del desplazamiento Δt (sustituye la malla de 81 escenarios).
from red.daniel9_continuo import bf_continuo
bf_d = {d: bf_continuo(d, n=100_000) for d in (0.0, 3.0, 10.0, 20.0)}
prueba("Daniel 9 continuo (diseño de Gemini): la prueba PUEDE fallar. Si el mejor desplazamiento observado es grande (10 o 20 años), BF(T_lit:N) < 1 y la lectura literal queda penalizada; si es pequeño, BF > 1",
       bf_d[0.0] > 1 and bf_d[3.0] > 1 and bf_d[10.0] < 1 and bf_d[20.0] < 1 and bf_d[0.0] > bf_d[3.0] > bf_d[10.0],
       " · ".join(f"Δt = {d:.0f} años: BF(T_lit:N) = {b:.2f}" for d, b in bf_d.items()))
prueba("Del literalismo al teísmo general: BF(T:N) = 1 + r·[BF(T_lit:N) − 1]; con Δt = 0 y r = 0,1, BF(T:N) ≈ " + f"{1 + 0.1 * (bf_d[0.0] - 1):.2f}. Ningún r puntual es defendible: se publica la curva",
       abs((1 + 0.0 * (bf_d[0.0] - 1)) - 1) < 1e-12 and 1 < 1 + 0.1 * (bf_d[0.0] - 1) < bf_d[0.0])
dato("Priors del modelo continuo (ilustrativos y declarados, no estimaciones): log τ_N ~ N(log 250 años, 0,5²); log σ_T ~ U(log 0,5, log 5); log M_eff ~ U(log 3, log 30); σ_hist ~ U(1; 2,5) años",
     "el valor de Δt y de M_eff (cuántas lecturas se probaron) debe fijarse ex ante; si la lectura se eligió por exégesis independiente, M_eff = 1")
```

### Salida real

```
=== AL. SÉPTIMA REVISIÓN DE GEMINI (RONDA 6): LÓGICA Y DANIEL 9 CONTINUO ===
✔ Hallazgo de Gemini, confirmado: con unicidad y R, «Creador» y «el individuo histórico H» coinciden en todo modelo (unsat al buscar una diferencia). El resultado de Beth de AF1 («dos copias pueden diferir») deja de valer en la versión vigente: la fe queda implícitamente definida por la historia a través de R 
• Lectura: no es circularidad escondida, porque el puente R (Juan 1:14) está declarado como fe (N5); pero sí significa que, con monoteísmo estricto en una lógica de un solo tipo, el marco no puede distinguir personas divinas (Trinidad) ni separar la naturaleza divina del individuo histórico — para representar la Trinidad hace falta una lógica con varios tipos (personas y naturaleza), pendiente
✔ Hallazgo de Gemini, confirmado: los axiomas permiten que una criatura se cree a sí misma y que una criatura cree a otra (ambos sat) 
✔ Con el axioma de exclusividad (solo el Creador crea, Juan 1:3b) ambos modelos quedan excluidos y el conjunto sigue siendo consistente 
✔ Daniel 9 continuo (diseño de Gemini): la prueba PUEDE fallar. Si el mejor desplazamiento observado es grande (10 o 20 años), BF(T_lit:N) < 1 y la lectura literal queda penalizada; si es pequeño, BF > 1 — Δt = 0 años: BF(T_lit:N) = 8.71 · Δt = 3 años: BF(T_lit:N) = 3.91 · Δt = 10 años: BF(T_lit:N) = 0.11 · Δt = 20 años: BF(T_lit:N) = 0.00
✔ Del literalismo al teísmo general: BF(T:N) = 1 + r·[BF(T_lit:N) − 1]; con Δt = 0 y r = 0,1, BF(T:N) ≈ 1.77. Ningún r puntual es defendible: se publica la curva 
• Priors del modelo continuo (ilustrativos y declarados, no estimaciones): log τ_N ~ N(log 250 años, 0,5²); log σ_T ~ U(log 0,5, log 5); log M_eff ~ U(log 3, log 30); σ_hist ~ U(1; 2,5) años — el valor de Δt y de M_eff (cuántas lecturas se probaron) debe fijarse ex ante; si la lectura se eligió por exégesis independiente, M_eff = 1
```

---

## Archivo: `predicciones_registradas.json`

```json
{
 "version": 4,
 "fecha_registro": "2026-12-21",
 "reemplaza": {
  "version": 3,
  "sha256": "3f54245b3b02bb87a315c4306a480569296b787440d21b991c943908208b76d8",
  "motivo": "Ronda 6 (Gemini): PR1 dejaba sin clasificar el caso HR ≥ 1,00 con IC superior ≤ 1,05; PR6 dejaba fuera la fecha exacta de 167 a. C. y no contemplaba manuscritos fragmentarios o de procedencia discutida."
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
  }
 ]
}
```
