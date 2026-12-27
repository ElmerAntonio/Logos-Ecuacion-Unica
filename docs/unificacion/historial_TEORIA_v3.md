# Teoría de la huella (versión 3)

Versión corregida tras dos rondas de críticos. Las anteriores se conservan en `historial_TEORIA_v1.md` y `historial_TEORIA_v2.md`.

## 1. Idea central

Nadie ve el pasado directamente. Lo conocemos por huellas: la luz del universo joven, los genes, los manuscritos, los testimonios.
Tres cosas limitan lo que esas huellas enseñan. La primera es el **cuello**: lo que se perdió en una copia por la que pasaron todas
no vuelve por ese camino. La segunda es la **falta de copias**: lo que se estropeó después puede recuperarse con más copias, si son
bastantes, poco dañadas y de ramas distintas. La tercera es la **causa común**: copias separadas pueden equivocarse igual, y entonces
su acuerdo engaña. Estas tres preguntas sirven en toda ciencia que reconstruye el pasado. No deciden sobre una creencia que
prediga las mismas huellas que su rival.

**Qué clase de unión es.** Une las áreas por la manera de razonar sobre el pasado, no por un mecanismo físico común. Ningún número medido
en un área predice otro en otra. No une las fuerzas de la física. Solo está calculada con datos reales en la vida; en el cosmos hay
un ejemplo de cálculo; en física, historia y fe no tiene todavía número propio.

## 2. Formas de unir el material que se compararon

| Enfoque | A favor | En contra | Decisión |
|---|---|---|---|
| Todo sale de Ĥ, y el Logos la envuelve: 𝔏[⟨Ω\|e^(−iĤT)\|α⟩] | Resume la física conocida | 𝔏 no cambia ningún resultado y no se puede medir | Símbolo de fe, fuera de la teoría |
| Orden que surge del caos | Matemática sólida en física y vida | No dice nada de textos ni testimonios; las leyes generales de complejidad tienen críticas serias (FC18) | Herramienta de física y vida |
| Deducir la fe de la física | Sería la unión más fuerte | El intento conocido, el de Tipler, fue rechazado (FE5); una ecuación no demuestra una creencia | Descartada |
| Huellas y pérdida de información | Tiene teoremas, da números y se puede poner a prueba | Sus piezas son conocidas. Craig ya lo intentó en 1699 y falló por usar tasas supuestas (MA10); en testimonios seguimos sin tasas medidas | **Elegida** |

## 3. Postulados

- **P1. Huella.** En registros macroscópicos, lo que hoy sabemos de un suceso pasado X llega por estados E causados por X o que comparten causa con X. *Respaldada.* No se aplica a resultados cuánticos entrelazados.
- **P2. Corte limpio.** Para un estado intermedio S fijado de antemano, conocido S, las huellas E ya no dependen de X ni de la hipótesis: P(E|S,X,H) = P(E|S,X,N) = P(E|S). *Hipótesis en cada caso, y se puede medir si falla.* Falla si una huella llega por otra vía, si una causa común actúa antes y después del corte, si S es un resumen incompleto o si la hipótesis cambia la manera de copiar.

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

Es una identidad: vale siempre y por sí sola no prueba nada del mundo. Lo que dice algo del mundo es el valor de cada término.
Si P2 se cumple, el desvío es cero y I(X;E) ≤ I(X;S): ese es el techo. Si el desvío no es cero, el techo no vale para ese corte.
La incertidumbre inicial en bits exige que X tenga valores separados; con una magnitud continua solo se comparan informaciones.

### Teorema 2. Factor de Bayes con un corte

Si se cumple P2 y P(s|N) > 0 siempre que P(s|H) > 0:

  **BF(E) = Σ_s P(s|E,N)·r(s)**,  y por eso  mín r(s) ≤ BF(E) ≤ máx r(s)

Sale de P(E|H) = Σ_s P(E|s)·r(s)·P(s|N) dividido entre P(E|N). Es la desigualdad de procesamiento de datos de orden infinito (CO3).
Si r(s) no tiene máximo, no hay techo; si es enorme, el techo no informa.

### Teorema 3. Cuánto pesa un acuerdo

El peso de una fuente a favor de «ocurrió» es **p/q**. Los pesos se multiplican solo si las fuentes son independientes dado el valor verdadero.
Caso particular: si las fuentes comparan dos valores y los errores se reparten por igual entre k opciones, el peso de cada una es k·(1 − ε)/ε,
fórmula ya conocida (CO13). Con ε = 0,05 da 361 si k = 19 y 57 si k = 3.

Ese caso no sirve tal cual para personas ni copistas. El copista suele cambiar la lectura difícil por la fácil, y no al revés; el testigo tiende
a contar lo que espera. Entonces p y q son distintos en cada dirección, y dos copias fáciles pueden pesar menos que una difícil.

### Teorema 4. Lo que las huellas no deciden

Si P(E|H) = P(E|N) para toda huella posible, el cociente entre las probabilidades de H y N no cambia con ningún dato. Vale igual para las dos
posturas. Se siguen pudiendo comparar por sus previas. No hallar una huella esperada también es un dato: ahí el teorema no se aplica.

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
| Vida | antepasado; primer nodo de una rama; copias finales | Números con datos reales. El modelo simple falló y el corte no es limpio (sección 7) | matemática y causal | hipótesis |
| Cosmos | amplitud de las ondas iniciales; el cielo que nos tocó; el mapa medido | Ejemplo de cálculo, ya conocido (CO11) | matemática y causal | respaldada la idea, simplificado el cálculo |
| Física | estado inicial; registros; lo que hoy se lee | Una entropía inicial baja basta para que se formen registros en modelos sencillos (FC1). Si es necesaria se discute (FC2, FC3) | causal | en debate |
| Historia, textos | original; arquetipo; manuscritos | El arquetipo es un corte limpio si el original fue único y ninguna lectura llegó de fuera de él. Que los descendientes se mezclen entre sí no lo rompe | matemática, si se cumple P2 | hipótesis |
| Historia, testimonios | suceso; primera comunidad; relatos | Hoy no hay techo útil: con S completo r(s) puede ser enorme, y con S resumido falla P2 | matemática la forma, histórico el valor | en debate |
| Fe: creencias que predicen huellas | — | Se evalúan como cualquier hipótesis. Cuentan en ambos sentidos el mal, el ocultamiento de Dios y el ajuste fino (FE1, FE2, FE9, FE10) | filosófica | en debate |
| Fe: no hay acuerdo sobre qué huellas esperar | — | P(E\|H) no está definida: ni teorema 4 ni cálculo | filosófica | en debate |
| Fe y ateísmo cuando predicen las mismas huellas | — | Teorema 4: las huellas no deciden por ninguna de las dos | filosófica | creencia, de los dos lados |
| Logos | «En el principio era el Verbo» (Juan 1:1) | Comparación nuestra entre palabra y mensaje. No es el sentido de Juan ni una prueba | simbólica | creencia |

Advertencia: casi cualquier afirmación puede librarse de las pruebas añadiéndole un supuesto. Eso tiene un costo: cada supuesto añadido baja su previa.

**Ejemplo del cosmos.** Contando solo temperatura y con previa de anchura 1 en ln A, I = ½·log₂(1 + N/2). Hasta ℓ = 1600 hay 2 563 197 modos: 10,14 bits y
0,09 % de error en la potencia. Hasta ℓ = 2500, 10,79 bits y 0,06 %. Son límites del corte elegido, no del cielo. Un experimento ideal con los
1 430 000 modos de Planck daría 9,72 bits, pero Planck obtuvo en realidad ln(10¹⁰A) = 3,044 ± 0,014, unos 6,2 bits: la diferencia se debe sobre todo a que
la amplitud se confunde con el velo de gas que la luz atravesó. Hay además otras vías (polarización, galaxias) que no pasan por ese corte.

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

«Observada» es lo que pierde quien usa el modelo libre: suma lo que falta de verdad y el costo de usar un modelo equivocado.
La versión 2 daba previstas con hasta 13 bits de error de simulación; aquí se repiten con 60 000 muestras y error menor de 0,3. El fallo no cambia.
Tres posiciones de 225 aportan el 71 % de los 64 bits; al remuestrear posiciones el intervalo va de 17 a 127.

**¿Es limpio el corte? No.** Análisis hecho después de ver los datos (`prueba_corte.py`):
- Las posiciones que ya habían cambiado antes del corte vuelven a variar más de lo debido: 17 de 36, cuando se esperaban 7,9 (p ≈ 0,0004).
- En las copias finales reaparece el valor original más de lo que da el modelo libre en dos de las tres ramas: 7 veces (límite 2) y 15 (límite 4). En la tercera, 0.
  Esta prueba detecta entre el 82 % y el 100 % de los desvíos fabricados del 10 %, así que puede fallar de verdad.

En el laboratorio nadie copió el original saltándose el cuello. La explicación más natural es una causa común: unas posiciones cambian más y hacia pocos
aminoácidos, antes y después del corte. Por eso el cuello de esta genealogía no es solo la secuencia; habría que incluir en S esas restricciones.

**Errores repetidos en ramas distintas, árbol completo.**

| | Cambios repetidos | Posiciones que cambian |
|---|---|---|
| Datos reales | 85 | 108 |
| Cambios libres | 11 (5 a 17) | 182 (172 a 190) |
| Solo el código genético, sin selección | 36 (26 a 46) | 181 (172 a 190) |
| Restringido: 40 % de posiciones, 3 alternativas | 106 (93 a 117) | 89 (86 a 90) |

Entre paréntesis, el 95 % de las simulaciones. El código genético explica parte del exceso, no todo. El modelo restringido, que la versión 2 daba por bueno
porque encajaba en una parte del árbol, **falla en el árbol completo** y queda descartado. No tenemos un modelo que explique los datos. Los autores
introdujeron además algunas mutaciones repetidas a propósito, que no hemos podido separar.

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

**No es nuevo:** los teoremas; unir historia, filogenia y crítica textual por la información (Tucker, CO1 y CO2; Cleland, FE16); medir en bits la copia de
manuscritos (Cisne, MA6); una ley de pérdida del testimonio (Craig, MA10); contar los modos del cielo y medir experimentos en bits (CO11, CO12);
los errores repetidos en historias conocidas (Bull, CO8; CO5, CO6); el fallo que queda aunque se añadan copias (CO9); comparar lo previsto con lo real (CO10).

**No lo encontramos publicado, sin que eso pruebe que no exista:**
1. El balance de tres términos (cuello, pendiente y desvío) usado como la misma lista de preguntas en genes, cosmos, textos y testimonios. *Hipótesis: es una herramienta para ordenar el razonamiento; su utilidad está por demostrar.*
2. Este cálculo en bits, y la prueba de que el corte no es limpio, sobre los datos de Randall y otros. *Hipótesis: un solo conjunto de datos, analizado después de verlo.*

**Correcciones propias:** las de la sección 5.

## 10. Predicciones y qué la refutaría

Todas se fijaron después de ver los datos de la sección 7, así que solo cuentan si se prueban en datos distintos.

- **PH1. Todas las copias.** En otra genealogía conocida de una proteína funcional, con todas las copias juntas, la pérdida observada superará el 97,5 % de las simulaciones del modelo libre. *Falla si* queda dentro.
- **PH2. Causa común.** En esa genealogía, los cambios repetidos superarán el 97,5 % de las simulaciones del código genético sin selección. *Falla si* quedan dentro.
- **PH3. Corte no limpio.** Con al menos 30 posiciones cambiadas antes del corte, estas volverán a variar más que las demás (p < 0,05 por permutación). *Falla si* no.
- **PH4. Textos.** En una tradición de textos con genealogía conocida, los errores compartidos entre ramas superarán lo que da un modelo en que cada palabra se equivoca por separado con su frecuencia. *Falla si* no. Hacen falta datos con permiso de uso, y solo valdría para obras con original único.
- **Qué la haría caer.** Si fallan PH2 y PH3, el tercer límite se retira y la teoría queda en resultados ya conocidos. Si falla PH4, se retira de los textos. La ecuación 1 es una identidad y no se refuta con datos: lo que se refuta es que sirva para algo.

## 11. Lo que no explica

El origen del universo y de sus leyes, el origen de la vida, la conciencia, la materia y la energía oscuras, la gravedad cuántica, y si Dios existe.

No calcula la probabilidad de la resurrección. Faltan al menos cuatro cosas: la previa, que es un desacuerdo filosófico y no un dato; la probabilidad
de esa convicción si el suceso ocurrió; con qué frecuencia nace una convicción así si no ocurrió, que la literatura no da (HI16 a HI18); y el peso de
lo no considerado. En testimonios y en fe la teoría no tiene ninguna prueba propia.
