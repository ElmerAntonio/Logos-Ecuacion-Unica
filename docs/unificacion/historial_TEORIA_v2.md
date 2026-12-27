# Teoría de la huella (versión 2)

La versión 1 tenía una ecuación central vacía y una frase falsa; los críticos lo mostraron (`04_CRITICOS.md`). Esta la sustituye.
La anterior se conserva en `historial_TEORIA_v1.md`.

## 1. Idea central

Nadie ve el pasado directamente. Lo conocemos por huellas que han llegado hasta hoy: la luz del universo joven, los genes, los
manuscritos, los testimonios. Tres cosas limitan lo que esas huellas enseñan. La primera es el **cuello**: si todas pasaron por una
misma copia, lo que esa copia perdió no vuelve, por muchas huellas que se reúnan. La segunda es la **falta de copias**: lo que se
estropeó después del cuello sí se recupera al comparar más copias. La tercera es el **error repetido**: copias independientes pueden
equivocarse igual cuando hay pocas maneras de equivocarse, y entonces su acuerdo engaña. Estas reglas valen en las ciencias que
reconstruyen el pasado. No dicen nada, a favor ni en contra, de una creencia que no deje huellas distintas de las de su rival.

Es una teoría sobre lo que se puede saber, no sobre de qué está hecho el mundo. No une las fuerzas de la física.

## 2. Tres formas de unir el material (y una cuarta que se descartó)

| Enfoque | A favor | En contra | Decisión |
|---|---|---|---|
| Todo sale de Ĥ, y el Logos la envuelve: 𝔏[⟨Ω\|e^(−iĤT)\|α⟩] | Resume la física conocida | 𝔏 no cambia ningún resultado y no se puede medir | Símbolo de fe, fuera de la teoría |
| Orden que surge del caos | Matemática sólida, con ejemplos en física y vida | No dice nada de textos ni testimonios; las leyes generales de complejidad tienen críticas serias (FC18) | Herramienta de física y vida |
| Coincidencias numéricas | Llaman la atención | Con bastantes intentos salen por azar. Fallaron Craig en 1699 (MA10) y Tipler (FE5) | Descartada |
| Huellas y pérdida de información | Tiene teoremas, da números en dos áreas y se puede poner a prueba | Sus piezas son conocidas; en historia y fe hoy no da números | **Elegida** |

## 3. Postulados

- **P1. Huella.** Lo que hoy sabemos de un suceso pasado X llega por estados E causados por X o que comparten causa con X. *Respaldada.*
- **P2. Corte.** Existe un estado intermedio S tal que, conocido S, las huellas E no dependen de X ni de la hipótesis: P(E|S,X,H) = P(E|S,X,N) = P(E|S). *Hipótesis en cada caso.* No se cumple si hay otra ruta, una causa común oculta, contaminación entre copias, un resumen incompleto de S o una hipótesis que cambie la manera de copiar. En física cuántica, S tiene que ser un registro ya decoherido: la doble rendija no lo cumple.

Que la evidencia se mida con el factor de Bayes es una convención de método, no un postulado sobre el mundo.

## 4. Formulación matemática

| Símbolo | Significado | Unidad |
|---|---|---|
| X | suceso o estado pasado | — |
| S | corte o cuello de botella elegido | — |
| E | huellas conservadas, juntas | — |
| H, N | dos hipótesis | — |
| H(X) | incertidumbre inicial sobre X | bits |
| I(X;E) | información que E da sobre X, en promedio | bits |
| I(X;S\|E) | información que pasó por S y que E todavía no muestra | bits |
| BF(E) | P(E\|H)/P(E\|N), factor de Bayes | sin unidad |
| r(s) | P(S=s\|H)/P(S=s\|N) | sin unidad |
| ε | probabilidad de error de una copia | sin unidad |
| k | maneras de equivocarse, si son igual de probables | sin unidad |

### Teorema 1. Ecuación del balance (central)

  **I(X;E) = I(X;S) − I(X;S|E)**

Derivación, con la regla de la cadena de la información:
1. I(X;S,E) = I(X;S) + I(X;E|S), y también I(X;S,E) = I(X;E) + I(X;S|E).
2. Por P2, conocido S las huellas no añaden nada sobre X: I(X;E|S) = 0.
3. Se igualan las dos expresiones: I(X;S) = I(X;E) + I(X;S|E). ∎

En palabras: lo que sabemos es lo que pasó por el cuello, menos lo que aún no hemos recuperado. La incertidumbre que queda es
H(X|E) = [H(X) − I(X;S)] + I(X;S|E). El primer sumando no baja con más huellas posteriores a S; el segundo sí puede bajar.
Vale para cualquier corte S que cumpla P2. Se elige el que interesa por una razón del caso, y cada uno reparte la pérdida de otra forma.

### Teorema 2. Factor de Bayes con un corte

  **BF(E) = Σ_s P(s|E,N)·r(s)**,  y por eso  mín r(s) ≤ BF(E) ≤ máx r(s)

Sale de P(E|H) = Σ_s P(E|s)·r(s)·P(s|N) dividido entre P(E|N). Es un promedio de los r(s), así que no puede salirse de sus extremos.
La cota es la desigualdad de procesamiento de datos de orden infinito (CO3). Si r(s) no tiene máximo, no hay cota.

### Teorema 3. Cuánto pesa un acuerdo

Dos o más fuentes, independientes dado el valor verdadero, coinciden en el valor x. Se compara «el verdadero es x» con «el verdadero es y».
Si cada una acierta con probabilidad 1 − ε y, cuando falla, elige por igual entre k opciones, cada fuente multiplica el factor por

  (1 − ε) / (ε/k) = k·(1 − ε)/ε

Con ε = 0,05, una coincidencia pesa 361 si hay 19 maneras de fallar y solo 57 si hay 3. Con pocas maneras de equivocarse, coincidir
vale menos. Es el mismo cálculo para genes, copistas y testigos; lo que cambia es k, y hay que estimarlo en cada caso.

### Teorema 4. Lo que las huellas no deciden

Si P(E|H) = P(E|N) para toda huella posible, el cociente entre las probabilidades de H y N no cambia con ningún dato. Se siguen
pudiendo comparar por sus previas (sencillez, coherencia). No haber encontrado una huella esperada también es un dato: entonces
P(E|H) y P(E|N) son distintas y el teorema no se aplica.

### Probabilidad final, con lo no considerado

  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j + π_∅)  ≤  P(H|E)  ≤  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j)

π son previas y ℓ probabilidades de datos discretos (no densidades), que se declaran siempre.

## 5. Qué pasa con la ecuación anterior del estudio

1. **Regla de la cadena de la evidencia:** se conserva.
2. **Techo por causa común P(C|T₁)/P(C|N):** corregido. Solo es techo si C es más probable con T₁ que con N. El general es el teorema 2.
3. **Ejemplo «de 33 % a 99,998 %»:** corregido. Suponía ℓ_H = 1 sin decirlo. Con ℓ_H = 0,5 el mínimo es 20 %; con 0,1, 4,8 %; con 0,01, 0,5 %.
4. **Λ_física = 1:** ya no es una regla general. Vale solo si las dos hipótesis predicen la misma física, incluidos el ajuste fino y las leyes. Quien crea que Dios hace más probable un universo con vida, o menos probable tanto sufrimiento, no está en ese caso.
5. **𝔏[⟨Ω|e^(−iĤT)|α⟩]:** descartada como ecuación científica. Se conserva como expresión de fe.

## 6. Cómo se conecta cada área

| Área | X, S y E | Resultado con la ecuación | Conexión | Etiqueta |
|---|---|---|---|---|
| Vida | antepasado; primer nodo de una rama; copias finales | Con datos reales, sección 7 | matemática y causal | respaldada, un conjunto de datos |
| Cosmos | amplitud de las ondas iniciales; el cielo concreto que nos tocó; el mapa medido | El cielo da como mucho 10,14 bits; Planck obtuvo 9,72; faltan 0,42. El error de la potencia no baja de 0,09 % aunque se mida perfecto | matemática y causal | hipótesis: modelo simplificado |
| Física | estado inicial; registros estables; lo que hoy se lee | Los registros exigen baja entropía en el pasado (FC1 a FC3). Sin número propio | causal | en debate |
| Historia, textos | original; arquetipo; manuscritos | El arquetipo es un corte solo si no hubo contaminación ni citas independientes (CO7). Sin número propio | matemática, si se cumple P2 | hipótesis |
| Historia, testimonios | suceso; estado completo de la primera comunidad; relatos | Hay techo solo si ninguna fuente rodea a esa comunidad. r(s) no está estimado | matemática la forma, histórico el valor | en debate |
| Fe | creencias que predicen huellas | Se evalúan como cualquier hipótesis. También cuentan el mal, el ocultamiento de Dios y el ajuste fino, en ambos sentidos (FE1, FE2, FE9, FE10) | filosófica | en debate |
| Fe | creencias que no predicen huellas distintas | Teorema 4: ni prueba ni refutación por medición | filosófica | creencia |
| Logos | «En el principio era el Verbo» (Juan 1:1) | La semejanza entre palabra y mensaje es una comparación nuestra, no el sentido de Juan ni una prueba | simbólica | creencia |

Cálculo del cosmos: ln A tiene previa gaussiana de anchura 1; con N modos independientes, I = ½·log₂(1 + N/2). El cielo tiene
2 563 197 modos hasta ℓ = 1600; Planck equivale a 1 430 000 en temperatura (FC9). No incluye polarización ni la confusión con otros parámetros.

## 7. Pruebas con datos reales

Datos: genealogía de laboratorio de proteínas, con antepasados guardados (VI10). Longitud de las ramas tomada de los autores; nada ajustado.

**Prueba 1, escrita antes de calcular: se cumplió, pero era fácil.** Repartir las copias entre las tres ramas reconstruye mejor el
original que tomarlas de una (4 repartidas: 12,4 errores de 225; 8 de una rama: 14,0 y 19,1). Un crítico simuló el experimento y vio
que pasaba incluso con mucha contaminación. Ilustra la teoría; no la confirma.

**Prueba 2, escrita antes de calcular: falló.** Se pedía que la pérdida observada estuviera entre 0,5 y 2 veces la prevista.

| Copias usadas | Pérdida prevista (bits) | De ella, antes del corte | Observada (bits) | Cociente |
|---|---|---|---|---|
| 8 de la rama 30 | 86,4 | 73,7 | 81,3 | 0,94 |
| 2 de la rama 37 | 174,6 | 161,2 | 156,9 | 0,90 |
| 9 de la rama 22 | 193,7 | 175,4 | 146,0 | 0,75 |
| 17 antepasados, sumados | 421,9 | — | 656,9 | 1,56 |
| **las 19 juntas** | **5,4** | — | **64,3** | **11,9** |

El cuello se comportó como se esperaba. Lo que falló fue suponer que las tres ramas se equivocan por separado.

**Por qué falló (análisis posterior al resultado).** En ramas distintas aparece 85 veces un cambio idéntico; con errores libres se
esperan unas 11, y 20 como máximo en 300 simulaciones. Solo cambian 108 posiciones, cuando se esperaban 181. Una proteína que
debe seguir brillando admite pocos cambios. Con un modelo en que cambia el 40 % de las posiciones y cada una admite 3 alternativas,
calibrado solo con la rama 22, el resto del árbol encaja: 30 repeticiones observadas, 25 a 40 previstas; 78 posiciones, 74 a 84 previstas.
La pérdida total queda justo fuera: 64,3 bits frente a un intervalo del 95 % de 9,9 a 60,5. Falta algo por explicar; los autores
introdujeron a propósito algunas mutaciones repetidas.

De aquí salió el tercer límite de la teoría. No es un descubrimiento: en genes lo mostraron Zou y Zhang (CO5) y en manuscritos se llama
poligénesis (CO6).

## 8. Teorías conocidas que recupera

| Condición | Se recupera |
|---|---|
| Fuentes independientes dado el suceso, sin corte común | acumulación de testigos (Babbage y Earman, FE15) |
| Todas pasan por un mismo intermediario | saturación por causa común (Tucker, CO1: los testigos dependientes no añaden información) |
| Cadena de Markov con tasa constante | decaimiento exponencial (MA4) |
| Markov con distribución estacionaria uniforme | crecimiento de la entropía (FC7) |
| Árbol infinito, dos signos, error ε, b copias | se recupera algo mejor que al azar solo si b·(1−2ε)² > 1 (MA2) |
| Recensión cerrada, sin contaminación | arquetipo de la estemática (CO7) |

## 9. Qué aporta y qué no es nuevo

**No es nuevo:** los teoremas; unir historia, filogenia y crítica textual por la información (Tucker, CO1 y CO2; Cleland, FE16); la pérdida de información en general (Sober y Steel, MA4); los errores repetidos (CO5, CO6).

**No lo encontramos publicado, sin que eso pruebe que no exista:**
1. Un mismo balance en bits, calculado con números en una genealogía real y en el fondo cósmico, que separa lo irrecuperable de lo recuperable. *Hipótesis: es una forma de presentar, útil si otros la usan.*
2. La medida, en una genealogía conocida, de cuánto engaña suponer independientes unas copias que repiten errores: 64 bits perdidos en vez de 5. *Respaldada en un solo conjunto de datos.*

**Correcciones propias:** las de la sección 5.

## 10. Predicciones y qué la refutaría

- **PH1. El cuello.** En otra genealogía conocida sin contaminación, con las longitudes de rama medidas y sin ajustar nada, la pérdida observada con copias de una sola rama estará entre 0,5 y 2 veces la prevista, cuando la prevista sea de 50 bits o más. *Falla si* queda fuera en más de una de cada cuatro ramas.
- **PH2. Errores repetidos.** En otra genealogía conocida de proteínas funcionales, los cambios idénticos en ramas distintas serán al menos el doble de los que da un modelo de cambios libres. *Falla si* son menos.
- **PH3. Textos.** En una tradición de textos con genealogía conocida, el modelo calibrado con una rama preverá las coincidencias de error del resto con un intervalo del 95 %. *Falla si* no lo hace. Es la prueba decisiva para extender la teoría a la historia; hacen falta datos con permiso de uso.
- **Qué la haría caer.** Si PH1 falla en dos genealogías independientes, P2 no describe bien la copia real y la teoría pierde su base en la vida. Si falla PH3, debe retirarse de la historia. Los teoremas son matemática y no se refutan con datos; lo que se refuta es su uso.

## 11. Lo que no explica

El origen del universo y de sus leyes, el origen de la vida, la conciencia, la materia y la energía oscuras, la gravedad cuántica, y si
Dios existe. No calcula la probabilidad de la resurrección: falta saber con qué frecuencia nace una convicción así sin el suceso, y la
literatura no da ese número (HI16 a HI18). En testimonios y en fe la teoría no tiene todavía ninguna prueba propia.
