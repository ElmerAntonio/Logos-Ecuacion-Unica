# Teoría de la huella (versión 1, antes de la crítica)

## 1. Idea central

Nadie ve el pasado directamente. Lo conocemos por huellas que han llegado hasta hoy: la luz del universo joven, los genes, los
huesos, los manuscritos y los testimonios. Cada huella ha pasado por una cadena de copias, y en cada paso se puede perder algo que
los pasos siguientes ya no recuperan. Por eso, lo que podemos saber de un suceso no depende de cuántas huellas tengamos, sino del
paso más estrecho por el que pasaron todas. La misma regla vale para el cosmos, la vida y la historia, y también dice dónde deja de
servir: cuando dos ideas predicen exactamente las mismas huellas, ninguna medición puede elegir entre ellas. Ahí empiezan las
creencias, que esta teoría respeta sin demostrarlas ni refutarlas.

No es una teoría del todo: no une la gravedad con la mecánica cuántica ni deduce las leyes de la naturaleza.

## 2. Tres formas de unir el material

| Enfoque | A favor | En contra | Decisión |
|---|---|---|---|
| 1. Todo sale de Ĥ, y el Logos la envuelve: 𝔏[⟨Ω\|e^(−iĤT)\|α⟩] | Resume la física conocida | 𝔏 no cambia ningún resultado y no se puede medir. La historia no se deduce de Ĥ en la práctica | Se conserva como símbolo de fe, fuera de la teoría |
| 2. Orden que surge del caos (Kuramoto, Feigenbaum, autoorganización) | Matemática sólida, con ejemplos en física y vida | No dice nada de fechas, textos ni testimonios. Los intentos de una ley general de complejidad tienen críticas serias (FC17, FC18) | Queda como herramienta de física y vida |
| 3. Coincidencias numéricas (a₀ = cH₀/2π, 1844, 490 años) | Llaman la atención | Con bastantes intentos aparecen por azar. Precedentes que fallaron: Craig 1699 (MA10) y Tipler (FE5) | Descartada como forma de unir |
| 4. Huellas: qué información del pasado sobrevive a sus copias | Tiene teoremas, vale en las cuatro áreas con datos, se puede someter a prueba e incluye la ecuación anterior como caso particular | Sus piezas ya son conocidas. Trata de lo que se puede saber, no de lo que existe | **Elegida** |

## 3. Postulados

- **P1. Huella.** Lo que hoy sabemos de un suceso pasado X llega por estados físicos E causados por X, o por causas comunes con X, a través de estados intermedios. *Respaldada.*
- **P2. Copia.** Dado el estado de un paso, el paso siguiente no depende de nada anterior (condición de Markov), y la probabilidad de cada copia es la misma bajo las hipótesis que se comparan. *Hipótesis en cada caso: hay que justificarla y puede fallar.*
- **P3. Evidencia.** El apoyo de E a H frente a N se mide con el factor de Bayes BF = P(E|H)/P(E|N). *Convención, defendible y discutida.*

**Regla de honestidad, que no es un postulado:** una creencia puede entrar en la previa, nunca en los datos.

## 4. Formulación matemática

Variables, todas sin unidades salvo que se indique:

| Símbolo | Significado |
|---|---|
| X | suceso o estado pasado |
| H, N | dos hipótesis sobre X |
| E | todas las huellas conservadas, juntas |
| S | corte: conjunto de estados intermedios que separa X de E (toda ruta de X a E pasa por S) |
| r(s) | P(S = s\|H) / P(S = s\|N) |
| η | parte máxima de información que deja pasar una copia, de 0 a 1 |
| I | información mutua, en bits |
| b | copias que se hacen de cada ejemplar |
| ε | probabilidad de error por signo y por copia |
| π, ℓ | probabilidad previa y verosimilitud de una hipótesis |

### Teorema 1. Ley del corte

Si S separa X de E y P(E|S) es igual bajo H y bajo N, entonces

  mín_s r(s) ≤ BF(E) ≤ máx_s r(s)

Derivación:
1. Por P2, P(E|H) = Σ_s P(E|s)·P(s|H), y lo mismo con N.
2. Como P(s|H) = r(s)·P(s|N), queda P(E|H) = Σ_s r(s)·P(E|s)·P(s|N).
3. Luego BF(E) = Σ_s w(s)·r(s), con w(s) = P(E|s)·P(s|N) / Σ_t P(E|t)·P(t|N).
4. Los pesos w(s) son positivos o nulos y suman 1. Un promedio está siempre entre el mínimo y el máximo. ∎

Como vale para cualquier corte, se puede usar el más estrecho:

  **|ln BF(E)| ≤ mín_S máx_s |ln r(s)|**

Es la ecuación central. Estado: demostrada; es la desigualdad de procesamiento de datos aplicada al cociente máximo de probabilidades.

### Teorema 2. Desgaste

En una cadena X → Y₁ → … → Yₙ, I(X;Yₙ) ≤ I(X;Y₁)·η₂·…·ηₙ (MA1). Para copias de dos signos con error ε, η = (1 − 2ε)².
El decaimiento exponencial exige errores independientes y tasas constantes. Donde hay selección, mezcla o tasas variables, la curva
puede ser otra, pero la información nunca aumenta al alejarse en la cadena.

### Teorema 3. Copiar compensa el desgaste

En un árbol con b copias por ejemplar y dos signos, el origen se puede reconstruir por lejos que esté si, y solo si, b·(1 − 2ε)² > 1
(Kesten y Stigum; Evans y otros; MA2). En otros canales ese umbral no siempre es exacto. La vida y los textos han sobrevivido porque
se copian más deprisa de lo que se estropean; un hueso o una piedra solo se desgasta.

### Teorema 4. Lo que ninguna huella decide

Si P(E|H) = P(E|N) para toda huella posible, entonces BF = 1 siempre y la probabilidad final es igual a la previa. Sale del
teorema 1 con r(s) = 1. *Demostrada.* Que dos creencias concretas cumplan esa condición es otra cuestión, y se discute caso por caso.

### Probabilidad final, con lo no considerado

  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j + π_∅)  ≤  P(H|E)  ≤  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j)

## 5. Qué pasa con la ecuación anterior

1. **Parte B, regla de la cadena:** se conserva. Es P3 escrito para varias evidencias.
2. **Techo por causa común, corregido.** El estudio usaba P(C|T₁)/P(C|N) como techo. Solo es cierto si C es más probable con T₁ que con N. El techo general es el mayor de los cocientes de todos los estados, y también hay un suelo.
3. **Intervalo, corregido.** El ejemplo «de 33 % a 99,998 %» suponía sin decirlo ℓ_H = 1. Con ℓ_H = 0,5 el mínimo es 20 %; con 0,1, 4,8 %; con 0,01, 0,5 %. Hay que declarar ℓ_H siempre.
4. **Λ_física = 1:** deja de ser una regla general y pasa a ser el teorema 4, que solo vale si las dos hipótesis predicen las mismas huellas físicas.
5. **Parte A, 𝔏[⟨Ω|e^(−iĤT)|α⟩]:** descartada como ecuación científica, porque no se puede medir ni cambia ningún resultado. Se conserva como expresión de fe.

## 6. Cómo se conecta cada área

| Área | Suceso | Copias | Corte más estrecho | Tipo de conexión | Etiqueta |
|---|---|---|---|---|---|
| Física | estado inicial | procesos que dejan registros; exigen baja entropía en el pasado (FC1 a FC3) | el estado presente | causal | en debate |
| Cosmos | universo de 380 000 años | luz del fondo cósmico | 1 430 000 modos medidos: con ellos una amplitud no se conoce mejor que √(2/N) = 0,12 % (FC9) | matemática y causal | respaldada |
| Vida | antepasados | copia de ADN: 1,3 × 10⁻⁸ cambios por base y generación (VI3) | el antepasado común del grupo estudiado | matemática y causal | respaldada |
| Historia: textos | original | copistas; sobrevive el 1,4-4,4 % de los manuscritos franceses de caballería (HI4) | el arquetipo, la copia de la que salen todas las conservadas | matemática y causal | respaldada |
| Historia: testimonios | suceso | recuerdo, relato, escrito | la convicción o la comunidad por la que pasó todo | matemática; el valor de r(s) es histórico | en debate |
| Fe | acción de Dios | la que deje huellas se evalúa como historia; la que no, queda fuera de la medición | — | filosófica | creencia |
| Logos | «En el principio era el Verbo» (Juan 1:1) | — | — | simbólica: una palabra que se transmite. No es una prueba | creencia |

## 7. Prueba con datos reales

La predicción se guardó en git antes del cálculo (`PRUEBA_HUELLA_PREVIA.md`). Datos: una genealogía de laboratorio con 19 copias
finales y sus antepasados conocidos (VI10).

| Copias usadas | Errores al reconstruir el original, de 225 posiciones |
|---|---|
| 4 de una sola rama | 17,9 y 23,8, según la rama |
| 8 de una sola rama | 14,0 y 19,1 |
| 4 repartidas entre las tres ramas | 12,4 |
| 8 repartidas | 9,9 |
| las 19 | 8,7 |

Cuatro copias de ramas distintas valen más que ocho de la misma. Las dos predicciones se cumplieron.
Prueba directa, añadida después de ver ese resultado: los tres cuellos de botella habían cambiado 36 posiciones, y sus
descendientes solo recuperaron 1,3 de ellas. Al azar entre 20 aminoácidos se esperarían 1,8.

## 8. Teorías conocidas que recupera, y en qué límite

| Límite | Se recupera |
|---|---|
| Un solo paso, sin pérdidas | teorema de Bayes |
| Copias independientes dado el suceso | acumulación de testigos de Babbage y Earman (FE15): el factor crece sin techo |
| Todas las copias por un intermediario | saturación por causa común |
| Muchos pasos con tasa constante | decaimiento exponencial de la información (MA4) |
| Procesos físicos de Markov | monotonía de la segunda ley (FC7) |
| Copia con ramas | umbral de Kesten y Stigum (MA2) |
| Hipótesis con las mismas huellas | subdeterminación |

## 9. Qué aporta de nuevo

Los teoremas no son nuevos. Sober y Steel ya dijeron que la pérdida de información vale más allá de la física (MA4), Cleland unió
las ciencias históricas por la idea de huella (FE16) y Cisne aplicó la entropía a los manuscritos (MA6). Lo que no encontramos
publicado, sin que eso pruebe que no exista:
1. usar una misma regla, la del corte más estrecho, en cosmos, genes, textos y testimonios, con el límite de la fe como consecuencia; *hipótesis*
2. medir con una genealogía real cuánto recuperan las copias de lo que su cuello de botella perdió (1,3 de 36); *respaldada, un solo conjunto de datos*
3. la corrección de las dos fórmulas del estudio. *Demostrada.*

## 10. Predicciones y qué la refutaría

- **PH1.** En cualquier otra genealogía conocida, biológica o de textos, las copias de una sola rama recuperarán menos del 15 % de las posiciones que su cuello de botella había cambiado. **Falla si** recuperan el 25 % o más, sin contaminación entre ramas.
- **PH2.** A igual número de copias (4 o más), repartirlas entre ramas dará menos error que tomarlas de una. **Falla si** no ocurre en dos genealogías conocidas independientes.
- **Refutación general:** una huella que dé un factor de Bayes fuera del intervalo del corte, con el corte bien identificado. Como el teorema 1 es matemático, eso mostraría que P2 no describe el mundo en ese caso, y la teoría perdería esa área.

## 11. Lo que no explica

El origen del universo y de sus leyes, el origen de la vida, la conciencia, la materia y la energía oscuras, la gravedad cuántica, y
si Dios existe. Tampoco calcula la probabilidad de la resurrección: falta saber con qué frecuencia nace una convicción así sin el
suceso, y la literatura no da ese número (HI16 a HI18).
