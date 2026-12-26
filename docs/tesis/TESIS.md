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

**Probabilidad final, con lo no considerado a la vista** (añadida el 26-12-2026 por decisión de Antonio; acompaña a la forma anterior, no la sustituye):

  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j + π_∅)  ≤  P(H | E₁…E_k)  ≤  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j)

π son las probabilidades previas de hipótesis excluyentes (π_H + Σ_j π_j + π_∅ = 1); ℓ = P(E₁…E_k | hipótesis), calculada con la regla de la cadena; j recorre los rivales nombrados y π_∅ es la previa de los «modelos no considerados», cuya verosimilitud se desconoce y puede estar entre 0 y 1. Con un solo rival y π_∅ = 0 los dos extremos coinciden y se recupera O = O₀ · Λ. Como O₀, π_∅ **no se fija**: se declara y se publica cómo cambia el resultado. Exige probabilidades, no densidades. Prueba: BD.

La forma por niveles O₀ · Λ_física · Λ_historia · Λ_hermenéutica es solo una abreviatura, válida si los bloques son condicionalmente independientes **dado H y dado N**. La hermenéutica no es un bloque de datos: es un parámetro interpretativo φ que se **marginaliza** sobre el mismo texto: Λ_texto = ∫ P(E_texto | H, …, φ) dπ_H(φ) / ∫ P(E_texto | N, …, φ) dπ_N(φ). La Parte A, además de no hacer predicciones, hereda la estructura de la mecánica cuántica estándar (tiempo externo T, evolución unitaria) solo como metáfora.

| Término | Estado tras la ronda 5 | Prueba |
|---|---|---|
| O₀ (prior de la cosmovisión) | **No se fija**: se publica la curva. Ojo a la notación: p₀ es probabilidad y O₀ = p₀/(1 − p₀) son *odds*. Λ necesario para 50 % = 1/O₀: 999 con p₀ = 1/1000, 99 con 1/100, 19 con 1/20, 1 con 1/2 (con p₀ = 1/21, O₀ = 1/20 y Λ = 20) | AH7 |
| Λ_física | **= 1 solo bajo «física compartida»** (teorema H1-H5): misma verosimilitud y mismo prior sobre los parámetros físicos. Es una estipulación, no un descubrimiento, y vale solo para **leyes y constantes nomológicas**: no excluye sucesos históricos singulares como la resurrección (T₁), que se evalúan en el bloque histórico. Costo: el ajuste fino no puede usarse a la vez como evidencia | AH4 |
| Daniel 9 | Malla de 81 escenarios con mezcla coherente: BF(r) = 1 + r(1/p̄ − 1), **≈ 1,49** con r = 0,5 (AJ). Modelo continuo del desplazamiento Δt (AL3), que sí puede dar BF < 1: BF(T_lit:N) ≈ 8,7 si Δt = 0 años, ≈ 0,1 si Δt = 10 años; BF(T:N) = 1 + r·[BF(T_lit:N) − 1]. **Ese 8,7 no debe citarse solo (BD):** depende de las previas (de 1,04 a 181 con los mismos datos); calibrado con la coincidencia medida en controles baja a ≈ 5,0 con Δt = 0 y ≈ 3,5 con Δt = 2 años. Y mide contra el azar, no contra la lectura macabea | AJ, AL3, BD |
| Dependencias | Se retira la fórmula de Kish. Red bayesiana explícita (AI, AK): la dependencia puede subir o bajar el factor respecto al producto ingenuo (5,8 frente a 2,9 en AH6; 0,625 frente a 1,0 en AI). Sin conocer la dependencia, cinco evidencias de Λ = 2 solo garantizan entre 0 y 1,11, no 32. Con una causa común C, el factor de cualquier número de testimonios se satura en P(C\|T₁)/P(C\|N) | AH6, AI, AK, BD |
| Hipótesis no consideradas (N₅) | Vencer a los rivales nombrados no basta: con 2/21 de probabilidad previa para lo no considerado, un factor de 10⁶ frente a los demás deja P(T₁\|E) entre 33 % y 99,998 % | BD |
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

- El dato que más pesa para T₁ sigue sin estimarse: la probabilidad de que la convicción temprana surgiera sin resurrección, P(C|N). Sin ella, más testimonios de la misma cadena no cambian el resultado (BD).
- Los Λ de la historia, salvo Daniel 9, no están cuantificados; deben estimarlos especialistas humanos con una red de dependencias (protocolo en `docs/rondas/ronda-5.md`).
- Los datos usados son «evidencia vieja» (conocida antes de construir el marco): solo las predicciones selladas cuentan como confirmación prospectiva (Glymour 1980; Earman 1992).
- El modelo (Λ, Q) es de juguete; la simulación orbital difiere un 1,9 % en g₂.
- Z3 audita solo los axiomas formalizados, no toda la prosa.
- Los árbitros externos son modelos de lenguaje, no revisores humanos; el siguiente paso es la revisión por especialistas.

## 9. Qué refutaría la tesis H1

- Que Z3 encuentre un puente de fe escondido en los datos (falla de Beth no declarada).
- Que un axioma de fe produzca una predicción observable distinta (falla de conservatividad).
- Que PR7 falle: si el método no detecta puentes ocultos en Paley, el detector no mide lo que dice. **Aviso (26-12-2026):** la primera codificación, hecha por una IA, da 4 a 9 de 22 en la lectura literal, por debajo del 50 %. El detector halla el puente en las 22 inferencias, pero Paley declara el principal. Ver `PALEY.md`; falta la codificación de dos personas.
