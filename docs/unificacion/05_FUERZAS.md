# ¿Se unen las fuerzas?

Respuesta corta: **dos uniones están comprobadas; la tercera falla con las partículas que conocemos; la cuarta, con la gravedad, no la tiene nadie.**
La teoría de la huella no une las fuerzas por sí misma. Sí dice qué huella dejaría esa unión y por qué cuesta tanto verla.
Los números salen de `unificacion/fuerzas.py`.

## 1. Los cuatro escalones

| Unión | Qué se une | Estado | Etiqueta |
|---|---|---|---|
| Electromagnetismo | electricidad, magnetismo y luz | Maxwell, siglo XIX | respaldada |
| Electrodébil | electromagnetismo y fuerza débil | Se comprueba con una precisión de 2 partes en 10 000 | respaldada |
| Gran unificación | la anterior y la fuerza fuerte | Con las partículas conocidas, las líneas no se encuentran | hipótesis; la versión más simple, descartada |
| Con la gravedad | todas | Sin teoría completa ni prueba | especulación |

**Electrodébil.** La teoría relaciona las masas de las partículas W y Z con el ángulo de mezcla θ. Con M_W = 80,3625 GeV, M_Z = 91,1879 GeV y sen²θ = 0,23122 (CO17):
ρ = M_W² / [M_Z²·(1 − sen²θ)] = 1,0103 ± 0,0002. La teoría, con sus correcciones, da 1,0102 ± 0,0001. Coinciden. Las dos cifras usan en parte las mismas medidas.
Es una unión por mezcla: quedan dos intensidades distintas, no una sola fuerza.

## 2. La gran unificación, puesta a prueba

La intensidad de cada fuerza cambia con la energía. Si α es la intensidad:

  dα_i⁻¹/d ln E = −b_i/2π − (correcciones de segundo orden)

Los números b dependen solo de qué partículas existen. El programa los deduce de la lista de partículas: 41/10, −19/6 y −7 para las conocidas;
33/5, 1 y −3 con supersimetría. Coinciden con los publicados (CO16). Aquí α₁ = (5/3)·α/cos²θ, α₂ = α/sen²θ y α₃ = α_s.

**La prueba.** Hay tres medidas y solo dos incógnitas: a qué energía se unen y con qué intensidad. Sobra un dato, y eso permite fallar.
La prueba supone dos cosas: el factor 5/3 que fija SU(5) y que no hay otra escala en medio. Con un factor de 1,34 las partículas conocidas sí se juntarían, en 10¹⁶·⁵ GeV, pero ese factor habría que justificarlo.
Se pregunta qué fuerza fuerte haría falta para que las tres líneas pasen por un mismo punto. La medida es 0,1180 ± 0,0009.

| Partículas | α_s que haría falta | Error teórico (CO23) | Dónde se cruzan α₁ y α₂ | Resultado |
|---|---|---|---|---|
| Solo las conocidas | 0,0739 | 0,001 | 10¹³·⁰ GeV | **Falla**, a unas 33 veces el error total |
| Con supersimetría a 1 TeV | 0,1207 | 0,008 a 0,010 | 10¹⁶·² GeV | compatible |
| Con supersimetría a 10 TeV | 0,1133 | 0,008 a 0,010 | 10¹⁵·⁸ GeV | compatible |

Con supersimetría el error teórico es tan grande que casi cualquier masa vale. Hay además una perilla, la masa de las partículas nuevas, y un solo dato sobrante: el acierto
no es una prueba independiente. La revisión oficial obtiene 0,126 con otro reparto de masas y considera que se desvía de lo medido (CO16). El gran acelerador de Ginebra no ha visto esas partículas.

**Una pista a favor.** En una familia de partículas, las cargas suman exactamente cero en las cuatro combinaciones que la teoría exige. Todas caben en dos piezas de un
grupo mayor, SU(5), y ese grupo fija sen²θ = 3/8 a la energía de unión. Es matemática demostrada y sugiere un origen común, pero no lo prueba.

**La huella esperada.** En la mayoría de las teorías de gran unificación, el protón se desintegra alguna vez. Por análisis de dimensiones, τ ≈ M_X⁴/(α²·m_p⁵).
Es un orden de magnitud: falta un factor nuclear que puede ser de 10 o más.

| Caso | Vida del protón estimada | Límite medido (CO18) |
|---|---|---|
| Partículas conocidas, cruce en 10¹³ GeV | unos 10²⁴ años | más de 2,4 × 10³⁴ años: **descartado** |
| Supersimetría a 1 TeV, 10¹⁶·² GeV | unos 10³⁶ años por esta vía | compatible en este canal; Hyper-Kamiokande aspira a 10³⁵ |
| Supersimetría a 1 TeV en el modelo mínimo, por otro canal (K⁺ y neutrino) | menos de unos 10³¹ años (CO16) | más de 6,6 × 10³³ años: **descartado** |

## 3. La gravedad

La gravedad crece con el cuadrado de la energía: α_G = (E/M_Planck)². A la energía del Z vale 6 × 10⁻³⁵. Extrapolando esa fórmula, igualaría a las otras en
10¹⁸·⁴ GeV, unas 170 veces por encima del cruce supersimétrico. Es una cuenta de dimensiones, no una unión: cerca de ahí la fórmula deja de ser fiable.
Hubo una propuesta para que la gravedad ayudara a juntar las líneas, pero el efecto depende de cómo se elija el cálculo (CO22).

Qué hay sobre la mesa:
- **Cuerdas:** incluyen la gravedad y pueden dar las otras fuerzas. Sin prueba (`docs/tesis/DIMENSIONES.md`).
- **Gravedad segura a altas energías:** en 2009 anunció un Higgs de unos 126 GeV antes de que se descubriera, con supuestos que siguen sin demostrar (CO21). *En debate.*
- **Orden y número**, la hipótesis de este repositorio: en su versión simple falla su propia prueba interna (`docs/tesis/ORDEN_Y_NUMERO.md`), y no incluye las otras tres fuerzas.

## 4. Qué relación tiene con la teoría de la huella

**La relación es matemática y ya estaba publicada.** Pasar de alta a baja energía es mirar el mundo con menos detalle. En ese paso, la información sobre unos parámetros se
conserva y la de otros se encoge (Raju, Machta y Sethna, CO19; Bény y Osborne, CO20). Llevar esa idea al protón y a las tres intensidades es una analogía nuestra. Además, el universo joven estuvo muy caliente: mirar energías altas se parece a mirar su pasado, aunque nadie ha probado que llegara a la energía de unión.

| En la teoría | En las fuerzas |
|---|---|
| Suceso X | cómo eran las fuerzas a la energía de unión |
| Huellas E que se conservan | las tres intensidades: cambian despacio, con el logaritmo de la energía |
| Huellas que casi se borran | la desintegración del protón: su amplitud se encoge como (E/M_X)², unas 5 × 10⁻³³ a 1 GeV |
| Lo que confunde | las partículas intermedias que no conocemos |

No hay aquí un cuello limpio en el sentido de la teoría, así que no se calcula ningún balance en bits. La relación es de forma, no una deducción. *Hipótesis.*

**Qué limita hoy.** Si se conocieran todas las partículas intermedias, el error de sen²θ dejaría la energía de unión fijada con un 1,4 %. Mover la supersimetría de 1 a 10 TeV
la cambia a la mitad. Si además se exige que las tres líneas se junten, la fuerza fuerte ajusta esa masa cerca de 2,3 TeV y la energía de unión queda con un 10 % de margen, siempre dentro de ese modelo.

**Algo que se repite en las tres áreas con números.** Un modelo simple declara más precisión de la que tiene, porque deja fuera algo que no se conoce:

| Área | Lo que promete el modelo simple | Lo que ocurre | Lo que dejaba fuera |
|---|---|---|---|
| Vida | perder 5,8 bits | pierde 64,3; al incluir lo que faltaba, 34,6 | el código genético y el ritmo de cada posición |
| Cosmos | error de 0,12 % | 1,4 % | el velo de gas y otros parámetros |
| Fuerzas | error de 1,4 % | hasta un factor 2 | qué partículas hay en medio |

Las tres filas no miden lo mismo. En cosmos y fuerzas, añadir una incógnita siempre aumenta el error: es matemática, no un hallazgo. En estadística se llaman parámetros de estorbo.
Los casos se eligieron después de calcular. Sirve como advertencia práctica, no como ley.

## 5. Qué haría cambiar de opinión

- Ver un protón desintegrarse sería la huella más directa de la unión.
- Encontrar las partículas que hacen coincidir las tres líneas convertiría la perilla en una medida, y el dato sobrante volvería a ser una prueba.
- Si se conocen todas las partículas hasta la energía de cruce y las líneas no se juntan, la unión en un solo punto queda descartada.

**Lo que no afirmamos.** Que las fuerzas estén unidas, que tengamos la teoría que las une, o que una unión probaría o negaría a Dios.
