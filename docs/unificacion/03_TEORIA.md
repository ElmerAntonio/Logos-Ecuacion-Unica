# Teoría de la huella (versión 6)

Versión corregida tras cinco rondas de críticos. Las anteriores se conservan en `historial_TEORIA_v1.md` a `_v5.md`; las objeciones y respuestas, en `04_CRITICOS.md`.

## 1. Idea central

Nadie ve el pasado directamente. Lo conocemos por huellas: la luz del universo joven, los genes, los manuscritos, los testimonios.
Tres cosas limitan lo que esas huellas enseñan. La primera es el **cuello**: lo que se perdió en una copia por la que pasaron todas
no vuelve por ese camino. La segunda es la **falta de copias**: lo que se estropeó después puede recuperarse con más copias, si son
bastantes, poco dañadas y de ramas distintas. La tercera es la **causa común**: copias separadas pueden equivocarse igual, y entonces
su acuerdo engaña. Proponemos estas tres preguntas para cualquier ciencia que reconstruye el pasado; que ayuden de verdad fuera de la vida está por demostrar. No deciden sobre una creencia que
prediga las mismas huellas que su rival.

**Qué clase de unión es.** Une las áreas por la manera de razonar sobre el pasado, no por un mecanismo físico común. Ningún número medido
en un área predice otro en otra. No une por sí misma las fuerzas de la física; la sección 12 dice hasta dónde llega esa unión y qué huella dejaría. Solo está calculada con datos reales en la vida; en el cosmos hay
un ejemplo de cálculo; en física, historia y fe no tiene todavía número propio.

## 2. Formas de unir el material que se compararon

| Enfoque | A favor | En contra | Decisión |
|---|---|---|---|
| Todo sale de Ĥ, y el Logos la envuelve: 𝔏[⟨Ω\|e^(−iĤT)\|α⟩] | Resume la física conocida | 𝔏 no cambia ningún resultado y no se puede medir | Símbolo de fe, fuera de la teoría |
| Orden que surge del caos | Matemática sólida en física y vida | No dice nada de textos ni testimonios; las leyes generales de complejidad tienen críticas serias (FC18) | Herramienta de física y vida |
| Deducir la fe de la física | Sería la unión más fuerte | El intento conocido, el de Tipler, fue rechazado (FE5); una ecuación no demuestra una creencia | Descartada |
| Huellas y pérdida de información | Tiene teoremas, da números y se puede poner a prueba | Sus piezas son conocidas. Craig ya lo intentó en 1699 y sus tasas eran supuestas, no medidas (MA10); en testimonios seguimos igual | **Elegida** |

## 3. Postulados

- **P1. Huella.** En registros macroscópicos, lo que hoy sabemos de un suceso pasado X llega por estados E causados por X, que comparten causa con X o que se conservaron por una selección que dependía de X. *Respaldada.* No se aplica a resultados cuánticos entrelazados. Es también un límite del método: la teoría solo trata huellas públicas. No evalúa una revelación personal ni la declara imposible.
- **P2. Corte limpio.** Para un estado intermedio S fijado de antemano, conocido S, las huellas E ya no dependen de X ni de la hipótesis: P(E|S,X,H) = P(E|S,X,N) = P(E|S). *Hipótesis en cada caso, y se puede medir si falla.* Falla si una huella llega por otra vía, si una causa común actúa antes y después del corte, si S es un resumen incompleto, si solo se conservaron ciertas copias por lo que decían, o si la hipótesis cambia la manera de copiar.

## 4. Formulación matemática

| Símbolo | Significado | Unidad |
|---|---|---|
| X, S, E | suceso pasado, corte elegido, huellas conservadas | — |
| H, N | dos hipótesis | — |
| H(X) | incertidumbre inicial sobre X | bits |
| I(X;E) | información que E da sobre X, en promedio | bits |
| I(X;S\|E) | **pendiente**: pasó por S y E todavía no lo muestra | bits |
| I(X;E\|S) | **desvío**: E lo sabe de X sin que esté en S | bits |
| BF(E) | P(E\|H)/P(E\|N), factor de Bayes | sin unidad |
| r(s) | P(S=s\|H)/P(S=s\|N) | sin unidad |
| p, q | probabilidad de afirmar algo si es cierto y si es falso | sin unidad |
| ε, k | probabilidad de error y maneras igual de probables de equivocarse | sin unidad |

### Ecuación 1. Balance de la huella (central)

  **I(X;E) = I(X;S) − I(X;S|E) + I(X;E|S)**
  lo que sabemos = lo que pasó por el cuello − lo pendiente + lo que llegó por otra vía

Derivación, con la regla de la cadena de la información:
1. I(X;S,E) = I(X;S) + I(X;E|S).
2. I(X;S,E) = I(X;E) + I(X;S|E).
3. Se igualan y se despeja I(X;E). ∎

Es una identidad: vale siempre que los tres términos sean finitos, y por sí sola no prueba nada del mundo. Lo que dice algo del mundo es el valor de cada término.
Si P2 se cumple, el desvío es cero y I(X;E) ≤ I(X;S): ese es el techo. Si el desvío no es cero, el techo no vale para ese corte.
**Lo que se aprovecha de verdad.** La ecuación 1 supone que se razona con el modelo correcto. Casi nunca es así. Si la verdad es P y se usa Q:

  **aprovechado = I(X;S) − I(X;S|E) + I(X;E|S) − costo**,  con costo = E[log₂ P(X|E)/Q(X|E)] ≥ 0 bits

Derivación: aprovechado = H(X) − E[−log₂ Q(X|E)]. Sumando y restando log₂ P(X|E) queda H(X) − H(X|E) − costo, y H(X) − H(X|E) = I(X;E). ∎
Es la entropía cruzada, ya conocida; aquí se añade porque la versión 4 no contaba esa pérdida, que explica una parte de su propio fallo, no la mayor (sección 7). El costo no
lo paga la naturaleza sino quien razona, y se puede bajar sin conseguir ni una huella más. Solo se conoce del todo si se conoce P; con modelos, se compara uno con otro.

La incertidumbre inicial en bits exige que X tenga valores separados; con una magnitud continua solo se comparan informaciones.

### Teorema 2. Factor de Bayes con un corte

Si se cumple P2 y P(s|N) > 0 siempre que P(s|H) > 0:

  **BF(E) = Σ_s P(s|E,N)·r(s)**,  y por eso  mín r(s) ≤ BF(E) ≤ máx r(s)

Sale de P(E|H) = Σ_s P(E|s)·r(s)·P(s|N) dividido entre P(E|N). Es la desigualdad de procesamiento de datos de orden infinito (CO3).
Si r(s) no tiene máximo, no hay techo; si es enorme, el techo no informa.

**Si hay fuga.** Si la hipótesis también cambia la manera de copiar o de conservar, P2 falla. Cuando P(E|s,N) > 0 en todos los cortes donde P(E|s,H) > 0, queda

  **BF(E) = Σ_s P(s|E,N)·r(s)·c(s,E)**,  con c(s,E) = P(E|s,H)/P(E|s,N)

La derivación es la misma, sin cancelar P(E|s). Si en algún corte la huella es imposible bajo N y posible bajo H, hay que sumar aparte Σ P(E|s,H)·P(s|H)/P(E|N) de esos cortes.
Esto ya no es un techo: solo reescribe el factor de Bayes, y con un c libre cabe cualquier resultado. Sirve para una pregunta: si el corte da como mucho 10 y se
defiende un factor de 100, hace falta un c de al menos 10, y hay que decir de dónde sale con datos aparte. Con c = 1 vuelve el teorema 2.

### Teorema 3. Cuánto pesa un acuerdo

El peso de una fuente a favor de «ocurrió» es **p/q**. Los pesos se multiplican solo si las fuentes son independientes dado el valor verdadero.
Caso particular: si las fuentes comparan dos valores y los errores se reparten por igual entre k opciones, el peso de cada una es k·(1 − ε)/ε,
fórmula ya conocida (CO13). Con ε = 0,05 da 361 si k = 19 y 57 si k = 3.

Ese caso no sirve tal cual para personas ni copistas. El copista suele cambiar la lectura difícil por la fácil, y no al revés; el testigo tiende
a contar lo que espera. Entonces p y q son distintos en cada dirección, y dos copias fáciles pueden pesar menos que una difícil.

### Teorema 4. Lo que las huellas no deciden

Si P(E|H) = P(E|N) para toda huella posible, el cociente entre las probabilidades de H y N no cambia con ningún dato. Vale igual para las dos
posturas. Se aplica a la creencia tal como está formulada: si se le añade un supuesto para igualar las predicciones, el teorema protege a la versión con ese supuesto, no a la original. Se siguen pudiendo comparar por sus previas. No hallar una huella esperada también es un dato: ahí el teorema no se aplica.

### Probabilidad final, con lo no considerado

  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j + π_∅)  ≤  P(H|E)  ≤  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j)

π son previas y ℓ probabilidades de datos discretos (no densidades). Se declaran siempre.

## 5. Qué pasa con la ecuación anterior del estudio

1. **Regla de la cadena de la evidencia:** se conserva.
2. **Techo por causa común P(C|T₁)/P(C|N):** corregido. Solo es techo si C es más probable con T₁ que con N. El general es el teorema 2.
3. **Ejemplo «de 33 % a 99,998 %»:** corregido. Suponía ℓ_H = 1 sin decirlo. Con ℓ_H = 0,5 el mínimo es 20 %; con 0,1, 4,8 %; con 0,01, 0,5 %.
4. **Λ_física = 1:** deja de ser regla general. Vale solo si las dos hipótesis predicen la misma física, incluidos el ajuste fino y las leyes.
5. **𝔏[⟨Ω|e^(−iĤT)|α⟩]:** descartada como ecuación científica. Se conserva como expresión de fe.

## 6. Cómo se conecta cada área

| Área | X, S y E | Qué da la teoría hoy | Conexión | Etiqueta |
|---|---|---|---|---|
| Matemática | — | Las identidades y los teoremas 2 a 4 | matemática | demostrada |
| Vida | antepasado; primer nodo de una rama; copias finales | Los tres términos, calculados con un modelo ajustado a datos reales. El modelo simple falló; el corriente se acerca (sección 7) | matemática y causal | hipótesis |
| Cosmos | amplitud de las ondas iniciales; el cielo que nos tocó; el mapa medido | Ejemplo de cálculo, ya conocido (CO11) | matemática y causal | respaldada la idea, simplificado el cálculo |
| Física | estado inicial; registros; lo que hoy se lee | En modelos sencillos se forman registros si la entropía inicial es baja, los sistemas están separados y tardan en igualarse (FC1). Si es necesaria se discute (FC2, FC3) | causal | en debate |
| Historia, textos | original; arquetipo; manuscritos | El arquetipo es un corte limpio si el original fue único, ninguna lectura llegó de fuera y se sabe qué pasajes son propensos al error. Si eso último se ignora, aparece un desvío. Que los descendientes se mezclen entre sí no rompe el corte | matemática, si se cumple P2 | hipótesis |
| Historia, testimonios | suceso; primera comunidad; relatos | Hoy no hay techo útil: con S completo r(s) puede ser enorme, y con S resumido falla P2 | matemática la forma, histórico el valor | en debate |
| Fe o ateísmo, cuando predicen huellas | — | Se evalúan como cualquier hipótesis. El mal y el ocultamiento de Dios se usan contra el teísmo, y el ajuste fino a favor; los tres se discuten (FE1, FE2, FE9, FE10) | filosófica | en debate |
| Fe o ateísmo, sin acuerdo sobre qué huellas esperar | — | Se calcula con un intervalo de P(E\|H), no con un número. El intervalo puede señalar una dirección o no señalar ninguna. Disentir no libra del examen | filosófica | en debate |
| Posturas que predicen las mismas huellas | — | Teorema 4: las huellas no deciden entre ellas. Creer, no creer o suspender el juicio depende de otras razones | filosófica | las huellas no deciden |
| Logos | «En el principio era el Verbo» (Juan 1:1) | Comparación nuestra entre palabra y mensaje. No es el sentido de Juan ni una prueba | simbólica | creencia |

Advertencia: casi cualquier afirmación puede librarse de las pruebas añadiéndole un supuesto. Eso tiene un costo: cada supuesto añadido baja su previa.

**Ejemplo del cosmos.** Contando solo temperatura y con previa de anchura 1 en ln A, I = ½·log₂(1 + N/2). Hasta ℓ = 1600 hay 2 563 197 modos: 10,14 bits y
0,09 % de error en la potencia. Hasta ℓ = 2500, 10,79 bits y 0,06 %. Son límites del corte elegido, no del cielo. Un experimento ideal con los
1 430 000 modos de Planck daría 9,72 bits, pero Planck obtuvo en realidad ln(10¹⁰A) = 3,044 ± 0,014, unos 6,2 bits: sobre todo porque
la amplitud se confunde con el velo de gas que la luz atravesó (τ) y con otros parámetros. Por eso 10,14 vale solo si todo lo demás ya se conoce: es un
techo flojo, no lo que el cielo entrega. Además, Planck usó polarización, que es otra vía.

## 7. Pruebas con datos reales

Datos: genealogía de laboratorio de proteínas, con antepasados guardados (VI10). Longitud de las ramas tomada de los autores.

**Prueba 1, escrita antes de calcular: se cumplió, pero era fácil.** Copias de tres ramas reconstruyen mejor que copias de una (4 repartidas: 12,4 errores
de 225; 8 de una rama: 14,0 y 19,1). Un crítico comprobó que pasaría incluso con mucha contaminación. Solo ilustra.

**Prueba 2, escrita antes de calcular: falló.** Se pedía que la pérdida observada estuviera entre 0,5 y 2 veces la prevista por un modelo de cambios libres.

| Copias usadas | Prevista (bits) | Antes del corte | Pendiente | Observada (bits) | Cociente |
|---|---|---|---|---|---|
| 8 de la rama 30 | 84,0 | 73,7 | 10,3 | 81,3 | 0,97 |
| 2 de la rama 37 | 185,9 | 161,2 | 24,7 | 156,9 | 0,84 |
| 9 de la rama 22 | 184,5 | 175,4 | 9,1 | 146,0 | 0,79 |
| **las 19 juntas** | **5,8** | — | — | **64,3** | **11,1** |

«Observada» es lo que pierde quien usa el modelo libre: suma lo que falta de verdad y el costo de usar un modelo equivocado. «Prevista» y «antes del
corte» son promedios, y un caso real puede quedar por debajo; por eso 146,0 es menor que 175,4 sin contradicción.
La versión 2 daba previstas con hasta 11 bits de error de simulación; aquí se repiten con 60 000 muestras y error menor de 0,3. El fallo no cambia.
Tres posiciones de 225 aportan el 71 % de los 64 bits; al remuestrear posiciones el intervalo va de 17 a 121.

**Qué lo explica: el modelo corriente de los biólogos.** Los críticos pidieron probarlo antes de proponer nada especial. Supone dos cosas: que una mutación
cambia una sola letra del ADN y que unas posiciones cambian más que otras. Sus dos parámetros se estimaron solo con las 19 copias finales, sin mirar los
antepasados guardados; el árbol y el largo de las ramas sí vienen de los autores (`modelo_corriente.py`).

| | Datos reales | Modelo libre | Modelo corriente |
|---|---|---|---|
| Pérdida que sufre quien lo usa (bits) | — | 64,3 (previstos 0,2 a 18,0) | 34,6 (previstos 3,6 a 30,2) |
| Aminoácidos del original mal reconstruidos | — | 9 de 225 | 6 de 225 |
| Posiciones que cambian | 108 | 169 a 194 | 103 a 132 |
| Cambios repetidos en ramas distintas | 85 | 5 a 18 | 40 a 80 |
| Posiciones cambiadas antes del corte que vuelven a variar | 17 | 8 a 23 | 14 a 32 |
| Vueltas al valor original, ramas 30, 37 y 22 | 2, 0, 8 | hasta 1, 1, 3 | hasta 5, 2, 9 |
| Ajuste a las copias finales (AIC, menor es mejor) | — | 5387 | 4702 |

Los intervalos son el 95 % de 400 simulaciones. El modelo corriente rebaja la pérdida casi a la mitad y acierta en casi todo. La pérdida y los cambios repetidos
quedan un poco fuera. El código genético solo la baja a 40,8 bits; los ritmos desiguales solos, a 55,1: la mayor parte de la mejora viene del código genético. Los autores introdujeron a propósito algunas mutaciones repetidas, que no sabemos separar; puede ser la causa de lo que falta.

**El tercer término, calculado.** Si no se sabe qué posiciones son propensas, las copias finales dicen algo del original que la secuencia del cuello no contiene.

| Rama | Pasó por el cuello | − Pendiente | + Desvío | = Lo que se sabe (bits) |
|---|---|---|---|---|
| 30 | 868,4 | 12,0 | 3,0 | 859,4 |
| 37 | 801,7 | 19,8 | 2,0 | 783,9 |
| 22 | 790,4 | 8,3 | 8,6 | 790,7 |

Son promedios del modelo corriente, ajustado a las copias reales; no son una medida directa. El desvío es pequeño, cerca del 1 % de lo que pasó por el cuello. En la rama 22, sin
embargo, compensa todo lo pendiente. En el único caso real, con las secuencias verdaderas, el desvío fue 6,3, 1,9 y 0,4 bits: del mismo orden, pero un solo caso
varía mucho y no confirma el promedio. Con el modelo libre es cero por construcción.

**El cuarto término, calculado.** Se toma como verdad el modelo corriente ajustado y se razona con el libre (`costo_modelo.py`, 240 000 posiciones).

| Copias usadas | Falta de verdad (bits) | Costo de usar el modelo libre (bits) | Parte de la pérdida que es costo |
|---|---|---|---|
| Rama 30 | 71,2 | 16,1 | 18 % |
| Rama 37 | 149,3 | 23,1 | 13 % |
| Rama 22 | 142,2 | 31,8 | 18 % |
| Las 19 juntas | 13,3 | 8,9 | 40 % |

Al juntar copias bajan los dos, pero lo que falta baja más. El costo en bits es menor con las 19 juntas; lo que crece es su proporción.

**Cuánto explica.** Poco más de la cuarta parte. Si el modelo corriente fuera la verdad, quien usa el libre perdería en promedio 13,3 + 8,9 = 22,2 bits. Eso cubre el 28 % de la distancia entre los 5,8
previstos y los 64,3 observados; una pérdida así saldría en 1 de cada 100 casos. En el único caso real, cambiar de modelo ahorra 29,6 bits, con un intervalo de 1,5 a 67 al remuestrear posiciones: dos posiciones de 225
aportan el 73 %. Unos 42 bits quedan sin explicar. Puede ser que la verdad se aparte también del modelo corriente, o mala suerte; un solo caso no lo decide.

**Conclusión retirada.** La versión 3 decía que el corte «no es limpio» por una causa propia. Las rondas lo tumbaron: basta con que unas posiciones cambien más
que otras, algo que los autores de los datos ya habían visto (VI10). También se descartó un modelo restringido que la versión 2 daba por bueno.

## 8. Teorías conocidas con las que encaja

| Condición | Resultado conocido |
|---|---|
| Fuentes independientes dado el suceso, sin corte común | acumulación de testigos (Babbage y Earman, FE15) |
| Todas pasan por un mismo intermediario | saturación por causa común (Tucker, CO1) |
| Cadena de Markov con tasa constante | decaimiento exponencial (MA4) |
| Árbol infinito, dos signos, error ε, b copias | se recupera algo mejor que al azar solo si b·(1−2ε)² > 1 (MA2) |
| Original único y recensión cerrada | arquetipo de la estemática (CO7) |

El crecimiento de la entropía (FC7) es compatible con la teoría, pero no sale de ella: necesita supuestos propios.

## 9. Qué aporta y qué no es nuevo

**No es nuevo:** los teoremas; que la información sobre el pasado se pierde con el tiempo y se conserva mejor al ramificarse, en cualquier proceso (Sober y Steel, MA4);
detectar causas comunes con información (CO14); unir historia, filología y biología como ciencias que infieren orígenes (Tucker, CO1, y CO2 solo por su reseña);
las huellas como base de las ciencias históricas (Cleland, FE16); medir en bits la copia de manuscritos (Cisne, MA6); una ley de pérdida del testimonio (Craig, MA10);
contar los modos del cielo y medir experimentos en bits (CO11, CO12); los errores repetidos en historias conocidas (CO5, CO6, CO8); el fallo que queda aunque se añadan
copias (CO9); comparar lo previsto con lo real (CO10); los ritmos desiguales en estos mismos datos (VI10, CO15).

**No lo encontramos publicado, sin que eso pruebe que no exista.** Se buscó el 27-12-2026 en la web y en índices de artículos, con términos de filogenia, estemática, causa común, cuello de botella de información y fondo cósmico.
1. El balance de tres términos (cuello, pendiente y desvío) usado como la misma lista de preguntas en genes, cosmos, textos y testimonios. *Hipótesis: es una herramienta para ordenar el razonamiento; su utilidad está por demostrar.*
2. Esos tres términos calculados en bits para una genealogía con antepasados conocidos. *Hipótesis: un solo conjunto de datos, analizado después de verlo y dependiente del modelo.*

**Correcciones propias:** las de la sección 5 y el cuarto término de la sección 4, que faltaba. Ni el cuarto término ni la fórmula con fuga son matemáticas nuevas.

## 10. Predicciones y qué la refutaría

Están en `predicciones_registradas.json`, versión 11. Se fijaron después de ver los datos de la sección 7, así que solo cuentan en datos distintos. La receta es siempre la misma: estimar solo con las copias finales
un modelo simple (todo se equivoca igual) y otro con lugares propensos y errores preferidos, y comparar los dos con el original conocido.

- **PF1. Genes.** En otra genealogía conocida de una proteína, el segundo modelo, ajustado solo con las copias finales, perderá menos bits que el simple. *Falla si* pierde los mismos o más. En esta genealogía, la prueba saldría bien 90 de cada 100 veces si el segundo modelo es cierto, y 2 de cada 100 si lo es el simple. Acertar no distinguiría esta teoría de la biología corriente: solo la confirma en su terreno.
- **PF2. Textos.** En un texto copiado a mano, con original y árbol de copias conocidos, el segundo modelo perderá al menos 3 bits menos. Solo cuentan las palabras. *Falla si* la ventaja es de 0 bits o menos y la prueba tenía fuerza para ver el efecto mínimo que buscamos. Lo demás queda inconcluso. Acertar tampoco distinguiría esta teoría de la crítica textual corriente, que ya sabe que unas palabras se copian peor que otras.
- **PF3. Utilidad.** El desvío estimado sin ver el original, por cambio, será mayor en las tradiciones donde el modelo simple más se equivoca frente a lo que él mismo prevé, y lo señalará mejor que la simple desigualdad de ritmos. *Falla si* no ocurre con veinte genealogías o más; con menos queda inconclusa. Aun así es una prueba floja: las dos cantidades comparten causa.
- **PF4. Lo que llega por otra vía.** En textos donde PF2 dé apoyo, las copias finales dirán algo del original que las primeras copias no contienen: al menos 3 bits sumando cinco textos. *Falla si* la suma es de 0 o menos. Es la única sobre textos que mide un término propio del balance.
- **Qué la haría caer.** Si falla PF2, se retira la idea de un efecto así de grande en textos copiados de ese modo. Si falla PF3 o PF4, se retira el tercer término como herramienta y queda lo ya conocido. La ecuación 1 es una identidad y no se refuta con datos: lo que se refuta es que sirva para algo.

**Cuánto puede decir un aula.** Simulaciones con 21 copias de 150 palabras (`textos_copiados.py`, 200 por caso). «Forma» mide lo desiguales que son las palabras (menor es más desigual) y «preferencia», cuántas veces el error cae en la misma lectura fácil. Son valores supuestos, no medidos.

| Cambios por palabra y copia | Forma | Preferencia | Apoyo | Fallo | Inconcluso |
|---|---|---|---|---|---|
| 0,05 | 0,4 | 0,6 (efecto mínimo) | 96 % | 3 % | 1 % |
| 0,02 | 0,4 | 0,6 | 40 % | 0 % | 60 % |
| 0,01 | 0,4 | 0,6 | 6 % | 0 % | 94 % |
| 0,05 | 0,8 | 0,3 | 36 % | 33 % | 31 % |
| 0,05 | iguales | 0 (todo se equivoca igual) | 0 % | 95 % | 5 % |

Dos avisos. Con pocos errores no se aprende casi nada, y una tradición artificial publicada tiene cerca de 1 cambio por cada 100 palabras y copia, según el cálculo aproximado de un crítico; por eso la guía empieza con un ensayo. Y ganar bits no es recuperar más palabras: con el efecto mínimo,
las mal reconstruidas bajan solo de 5,9 a 5,7. Lo que mejora es saber de cuáles dudar. Un resultado con 21 personas de hoy vale para ese texto y ese grupo, no para los escribas antiguos.
En `experimento/` están la guía y las hojas.

## 11. Lo que no explica

El origen del universo y de sus leyes, el origen de la vida, la conciencia, la materia y la energía oscuras, la gravedad cuántica, y si Dios existe.

No calcula la probabilidad de la resurrección. Faltan al menos cuatro cosas: la previa, que es un desacuerdo filosófico y no un dato; la probabilidad
de esa convicción si el suceso ocurrió; con qué frecuencia nace una convicción así si no ocurrió, que la literatura no da (HI16 a HI18); y el peso de
lo no considerado. En testimonios y en fe la teoría no tiene ninguna prueba propia.

## 12. Las fuerzas

El cálculo completo está en `05_FUERZAS.md`. En resumen:

1. La unión electrodébil está comprobada. *Respaldada.*
2. La gran unificación **falla con las partículas conocidas**: haría falta una fuerza fuerte de 0,0739 y se mide 0,1180 ± 0,0009. Con supersimetría encaja, pero ajustando una masa que nadie ha medido y con un error teórico grande. *Hipótesis.*
3. La unión con la gravedad no tiene teoría completa ni prueba. *Especulación.*
4. La conexión con esta teoría es de forma: se sabe que al bajar la energía se pierde información (CO19, CO20). Aplicarlo a la unión es una analogía nuestra: las tres intensidades la recuerdan y la desintegración del protón casi se borra. *Hipótesis.*
5. En vida, cosmos y fuerzas, un modelo simple promete más precisión de la que tiene porque deja fuera algo desconocido. *Advertencia práctica, ya conocida en estadística; no es una ley.*
