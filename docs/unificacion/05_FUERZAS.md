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

## 2. La gran unificación, puesta a prueba

La intensidad de cada fuerza cambia con la energía. Si α es la intensidad:

  dα_i⁻¹/d ln E = −b_i/2π − (correcciones de segundo orden)

Los números b dependen solo de qué partículas existen. El programa los deduce de la lista de partículas: 41/10, −19/6 y −7 para las conocidas;
33/5, 1 y −3 con supersimetría. Coinciden con los publicados (CO16). Aquí α₁ = (5/3)·α/cos²θ, α₂ = α/sen²θ y α₃ = α_s.

**La prueba.** Hay tres medidas y solo dos incógnitas: a qué energía se unen y con qué intensidad. Sobra un dato, y eso permite fallar.
Se pregunta qué fuerza fuerte haría falta para que las tres líneas pasen por un mismo punto. La medida es 0,1180 ± 0,0009.

| Partículas | α_s que haría falta | Dónde se cruzan α₁ y α₂ | Resultado |
|---|---|---|---|
| Solo las conocidas | 0,0739 | 10¹³·⁰ GeV | **Falla**, a 49 errores de la medida |
| Con supersimetría a 1 TeV | 0,1207 | 10¹⁶·² GeV | cerca, a 3 errores |
| Con supersimetría a 3 TeV | 0,1170 | cerca de 10¹⁶ GeV | cerca, a 1 error |
| Con supersimetría a 10 TeV | 0,1133 | 10¹⁵·⁸ GeV | a 5 errores |

La supersimetría se acerca, pero con una perilla: la masa de las partículas nuevas. Con una perilla y un solo dato sobrante, el acierto ya no es una prueba
independiente. Además, el gran acelerador de Ginebra no ha visto esas partículas (CO16). El cálculo toma una sola masa para todas y no incluye las
partículas de la propia energía de unión.

**Una pista a favor.** En una familia de partículas, las cargas suman exactamente cero en las cuatro combinaciones que la teoría exige. Todas caben en dos piezas de un
grupo mayor, SU(5), y ese grupo fija sen²θ = 3/8 a la energía de unión. Es matemática demostrada y sugiere un origen común, pero no lo prueba.

**La huella esperada.** Si las fuerzas fueron una, el protón debería desintegrarse alguna vez. Por análisis de dimensiones, τ ≈ M_X⁴/(α²·m_p⁵).
Es un orden de magnitud: falta un factor nuclear que puede ser de 10 o más.

| Caso | Vida del protón estimada | Límite medido (CO18) |
|---|---|---|
| Partículas conocidas, cruce en 10¹³ GeV | unos 10²⁴ años | más de 2,4 × 10³⁴ años: **descartado** |
| Supersimetría a 1 TeV, 10¹⁶·² GeV | unos 10³⁶ años por esta vía | compatible; Hyper-Kamiokande aspira a 10³⁵ |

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
conserva y la de otros se encoge (Raju, Machta y Sethna, CO19; Bény y Osborne, CO20). Además, el universo joven estuvo muy caliente: mirar energías altas se parece a mirar su pasado, aunque nadie ha probado que llegara a la energía de unión.

| En la teoría | En las fuerzas |
|---|---|
| Suceso X | cómo eran las fuerzas a la energía de unión |
| Cuello S | la física de las energías intermedias |
| Huellas E que se conservan | las tres intensidades: cambian despacio, con el logaritmo de la energía |
| Huellas que casi se borran | la desintegración del protón: su amplitud se encoge como (E/M_X)², unas 5 × 10⁻³³ a 1 GeV |
| Lo que confunde | las partículas intermedias que no conocemos |

**Lo que limita no es la precisión de las medidas.** Si se conocieran todas las partículas intermedias, el error de sen²θ dejaría la energía de unión fijada con un 1,4 %.
Pero mover la supersimetría de 1 a 10 TeV la cambia a la mitad: 53 veces más que ese error.

**El patrón común en las tres áreas con números.** El cálculo simple parece muy preciso, y lo que manda es algo intermedio que no se conocía:

| Área | Cálculo simple | Con lo desconocido incluido | Lo que confundía |
|---|---|---|---|
| Vida | pérdida prevista de 5,8 bits | 64,3 bits reales | qué posiciones cambian más |
| Cosmos | error ideal de 0,12 % | 1,4 % | el velo de gas y otros parámetros |
| Fuerzas | error ideal de 1,4 % | un factor 2 | qué partículas hay en medio |

En estadística esto se conoce como parámetros de estorbo, así que la idea no es nueva. Los tres casos se eligieron después de calcular: es una observación, no una ley. *Hipótesis.*

## 5. Qué haría cambiar de opinión

- Ver un protón desintegrarse sería la huella más directa de la unión.
- Encontrar las partículas que hacen coincidir las tres líneas convertiría la perilla en una medida, y el dato sobrante volvería a ser una prueba.
- Si se conocen todas las partículas hasta la energía de cruce y las líneas no se juntan, la unión en un solo punto queda descartada.

**Lo que no afirmamos.** Que las fuerzas estén unidas, que tengamos la teoría que las une, o que una unión probaría o negaría a Dios.
