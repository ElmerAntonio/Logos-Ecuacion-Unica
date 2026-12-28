# ¿Qué partículas podrían unir las fuerzas?

Fecha: 2026-12-27. Nivel: N4 las hipótesis, N2 las medidas. Cálculo: `fuerzas/busqueda_union.py`; resultados: `fuerzas/resultados_busqueda.json`.

**Las fuerzas siguen sin estar unidas.** Probé 18 336 combinaciones de partículas nuevas y ocho podrían juntar la electromagnética, la débil y la fuerte sin chocar con los experimentos. Son hipótesis (N4), y el número de aciertos es el que se esperaría por azar. Por eso encajar no basta: hace falta encontrar esas partículas.

## Qué significa que se junten

La intensidad de cada fuerza cambia con la energía. Si tuvieran un origen común, las tres líneas pasarían por un mismo punto a una energía muy alta.

Cada partícula nueva dobla las líneas desde la energía en que aparece. Con las conocidas, las tres se cruzan de dos en dos, en puntos distintos.

## Las ocho que quedan

El examen fue quitando combinaciones paso a paso:

| Filtro | Quedan |
| --- | --- |
| Combinaciones probadas: una o dos clases de partículas, con masas de 1 a 10 TeV | 18 336 |
| Las tres líneas se juntan, con un margen de ±0,003 en la fuerza fuerte | 373 |
| Lo hacen a una energía útil, entre 10¹⁵ y 10¹⁸ GeV | 32 |
| El protón vive más de 2,4 × 10³⁴ años, como exige [Super-Kamiokande](https://indico.cern.ch/event/1493037/contributions/6610481/attachments/3124915/5542186/LeptonPhoton_2025.pdf) | 19 |
| Las partículas superan la masa mínima supuesta a partir de las búsquedas del LHC | 17 |
| No desintegran el protón por su cuenta | 11 |
| Pueden desintegrarse en partículas conocidas; si no, quedarían restos que nadie ha visto | **8** |

La masa se da en TeV; un protón pesa cerca de 0,001 TeV. Un «triplete débil» es un trío de partículas que solo siente la fuerza débil. Un «leptoquark» se transforma en un quark y un leptón, como el electrón.

| N.º | Partículas añadidas | Masas necesarias (TeV) | Vida del protón (años) | Situación |
| --- | --- | --- | --- | --- |
| 1 | 2 tripletes débiles + 4 quarks pesados de tipo d | 1,0–2,6 y 2,9–10 | 10³⁵·⁸ a 10³⁶·⁴ | Los tripletes están cerca del límite actual, 0,91 TeV |
| 2 | 2 quarks pesados de tipo u + 2 dobletes de quarks pesados | 6,2–10 y 1,6–2,4 | 10³⁶·⁸ a 10³⁷·³ | Los dobletes están en el borde de lo ya buscado, de 1,5 a 1,8 TeV |
| 3 | 1 quark pesado de tipo d + 4 leptoquarks | 1,6–10 y 1,2–2,6 | 10³⁶·² a 10³⁶·⁷ | Muy comprometida si los leptoquarks dan electrones o muones (límite de hasta 3,4 TeV) |
| 4 | 3 leptoquarks + 1 octeto de color doble | 1,2–3,2 y 1,2–10 | más de 10³⁹ | Igual que la 3 |
| 5 | 2 tripletes débiles + 3 sextetos de color | 3,5–10 y 1,2–5,1 | más de 10⁴⁰ | Solo se puede comprobar buscando los sextetos en un acelerador |
| 6 | 3 tripletes débiles + 4 sextetos de color | 1,2–10 y 1,2–10 | 10³⁴·⁴ a 10³⁵·¹ | La única al alcance de Hyper-Kamiokande según el valor central, y solo en parte de su rango |
| 7 | 1 doblete de quarks pesados + 1 octeto de color | 7,5–10 y 1,2–3,2 | cerca de 10³⁷ | Entra en el margen, pero no llega al valor central medido |
| 8 | 3 tripletes débiles sin giro (escalares) + 1 octeto de color doble | 10 y 1,2–1,5 | cerca de 10³⁵·¹ | Entra en el margen, pero no llega al valor central medido |

Los límites de masa salen del [resumen de ATLAS de mayo de 2026](https://inspirehep.net/files/d4412e5cd0752512ae756ba2b0c338bf). Los sextetos, los octetos y los leptoquarks son escalares, es decir, partículas sin giro propio, como el Higgs.

Una sola clase de partícula no basta. Probé 288 casos con masas de 1 TeV a 10¹⁵ GeV: 50 juntan las líneas, pero ninguno a una energía que respete al protón.

## Por qué encajar no prueba nada

Repetí el examen completo cambiando la fuerza fuerte medida (0,1180) por valores inventados. Si los aciertos fueran una señal de la naturaleza, el valor real debería destacar.

| Fuerza fuerte supuesta | 0,054 | 0,07 | 0,086 | 0,102 | **0,118** (medida) | 0,134 | 0,15 | 0,166 | 0,182 | 0,198 | 0,214 | 0,23 | 0,246 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Combinaciones que pasan todo | 3 | 9 | 4 | 9 | 8 | 6 | 4 | 7 | 9 | 11 | 11 | 11 | 9 |

En 51 valores entre 0,05 y 0,25 pasan entre 1 y 12, con una media de 7,9.

No destaca. Cuando se prueban miles de combinaciones, alguna acierta siempre.

## Y la gravedad

Ninguna propuesta la une de forma comprobada. Estas son las que se pueden comparar con números:

| Propuesta | Qué ofrece | Qué le falta |
| --- | --- | --- |
| [Cuerdas heteróticas](https://arxiv.org/pdf/hep-th/9602045) | Relaciona la gravedad con las otras tres y dice dónde deben juntarse: cerca de 5 × 10¹⁷ GeV, multiplicado por la intensidad común | Ninguna prueba. Las hipótesis 4 y 5 llegan a menos de un factor 2 de esa energía |
| [Gravedad segura a altas energías](https://arxiv.org/html/1909.07318) | Podría predecir la intensidad común de las tres | El efecto depende del método: con todas las partículas conocidas [no se halla un valor estable](https://arxiv.org/pdf/2508.03563) |
| Orden y número, la hipótesis de este estudio | Describe la gravedad y el espacio | No incluye las otras tres fuerzas y falla su propia prueba interna |

La coincidencia con las cuerdas tampoco es una señal. De las 18 336 combinaciones, 5 se juntan a esa energía; con valores inventados de la fuerza fuerte salen entre 1 y 6. Además, en esas dos hipótesis el protón viviría unos 10⁴⁰ años, demasiado para medirlo.

## Qué sí se puede hacer

- **Seguir las búsquedas de partículas.** Hallar tripletes débiles o quarks pesados por debajo de 2,6 TeV apoyaría las hipótesis 1 o 2. No hallarlos hasta esa masa las descartaría, dentro de las condiciones de este cálculo.
- **Esperar a Hyper-Kamiokande.** Empezaría en [2028](https://indico.cern.ch/event/1568942/contributions/6841210/attachments/3197177/5690984/NuPhys26_StatusOfHyperK.pdf) y llegaría a unos [7,8 × 10³⁴ años](https://arxiv.org/pdf/2604.08237). Ver un protón desintegrarse sería la mejor pista de una unión.
- **Registrar antes de mirar.** Las masas quedan escritas abajo como predicciones propuestas, para que nadie las ajuste después.
- **Pedir la revisión de un físico de partículas.** Este cálculo no la ha tenido.

Lo que no se puede hacer con cálculos es demostrar que las fuerzas están unidas. Eso lo decide un experimento.

## Predicciones propuestas (sin registrar)

Todavía **no** están en `predicciones_registradas.json`. Si Antonio las acepta, entrarán en una versión nueva del registro, que citará la huella de la anterior. No dicen que estas partículas existan: dicen qué tendría que aparecer si la hipótesis fuera cierta. Valen dentro del cálculo de arriba (±0,003 en la fuerza fuerte, dos clases de partículas y masas de hasta 10 TeV).

| Id. | Si la hipótesis es cierta, existen | Vida del protón en e⁺π⁰ (años) |
| --- | --- | --- |
| UF1 | 2 × (1,3,0)F de 1,0 a 2,61 TeV y 4 × (3,1,1/3)F de 2,87 a 10,0 TeV | 6,0 × 10^35 a 2,6 × 10^36 |
| UF2 | 2 × (3,1,2/3)F de 6,19 a 10,0 TeV y 2 × (3,2,1/6)F de 1,62 a 2,37 TeV | 6,8 × 10^36 a 2,1 × 10^37 |
| UF3 | 1 × (3,1,1/3)F de 1,62 a 10,0 TeV y 4 × (3,2,1/6)S de 1,21 a 2,61 TeV | 1,5 × 10^36 a 5,1 × 10^36 |
| UF4 | 3 × (3,2,1/6)S de 1,21 a 3,16 TeV y 1 × (8,2,1/2)S de 1,21 a 10,0 TeV | 4,1 × 10^39 a 5,3 × 10^40 |
| UF5 | 2 × (1,3,0)F de 3,48 a 10,0 TeV y 3 × (6,1,1/3)S de 1,21 a 5,11 TeV | 2,2 × 10^40 a 1,7 × 10^41 |
| UF6 | 3 × (1,3,0)F de 1,21 a 10,0 TeV y 4 × (6,1,2/3)S de 1,21 a 10,0 TeV | 2,4 × 10^34 a 1,3 × 10^35 |
| UF7 | 1 × (3,2,1/6)F de 7,5 a 10,0 TeV y 1 × (8,1,0)S de 1,21 a 3,16 TeV | 9,9 × 10^36 a 1,5 × 10^37 |
| UF8 | 3 × (1,3,0)S de 10,0 TeV y 1 × (8,2,1/2)S de 1,21 a 1,47 TeV | 1,3 × 10^35 a 1,5 × 10^35 |

Cada paréntesis da la carga de color, la débil y la hipercarga (en valor absoluto). F es un fermión y S, un escalar.

- **Falla si** una de las dos clases queda excluida, con al menos un 95 % de confianza y en todas sus formas de desintegrarse, en todo su intervalo de masas; o si el protón se desintegra en e⁺π⁰ más de 16 veces antes de lo indicado. Ese factor cubre que la partícula responsable pese la mitad.
- **Inconcluso si** las búsquedas cubren solo parte del intervalo, o solo algunas desintegraciones.
- **Apoyo si** se descubren las dos clases dentro de sus intervalos. Encontrar una sola no basta, porque varias hipótesis la comparten.

## Límites del cálculo

- Solo cubre una o dos clases de partículas, de una lista de 24 tipos en dos versiones. Con tres clases habría muchas más soluciones y aún menos valor de prueba.
- El margen importa: con ±0,001 quedan 6 hipótesis y con ±0,010 quedan 13.
- La vida del protón supone que la partícula que lo desintegra pesa lo mismo que la energía de unión. Si pesara la mitad, la vida sería 16 veces menor; caerían la 6 y la 8.
- Para las partículas de color sin búsqueda directa usé masas mínimas supuestas: 1,2 TeV los escalares y 2 TeV los fermiones.
- No incluye supersimetría.
- Los coeficientes se deducen de la lista de partículas y el programa comprueba que dan los conocidos. No se añadió una sección al verificador principal.

## Esto ya se había estudiado

La idea y el método no son nuevos. Un [trabajo de 2019](https://arxiv.org/pdf/1910.00847) revisó 276 parejas de fermiones pesados y halló 13 soluciones. [Otro de 2021](https://arxiv.org/pdf/2112.11742) añadió escalares y llegó a 145 modelos, con cerca del 40 % ya excluidos. La pareja de la hipótesis 1, tripletes débiles con quarks de tipo d, también está en el de 2019. Sus criterios son más amplios que los míos, así que las cuentas no se comparan una a una.

## Fuentes

- Medidas y estado de la gran unificación: [Particle Data Group, 2026](https://pdgweb.lbl.gov/2026/reviews/rpp2026-rev-guts.pdf).
- Cómo responde el protón, calculado en red: [Yoo y otros](https://arxiv.org/pdf/2111.01608).
- Leptoquarks que rompen el protón: [Physics of leptoquarks](https://arxiv.org/pdf/1603.04993v1).

Leí estas fuentes por partes, no completas.
