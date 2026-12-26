# Codificación simulada con IA: resultado

> **Es un ensayo (N4), no el resultado de PR7.** Siete codificadores que son modelos de lenguaje no equivalen a dos personas. PR7 sigue abierta.

## Qué dio

Seis de los 22 pasajes (27 %; Clopper-Pearson 95 %: 10,7 % a 50,2 %) dependen de un puente no declarado, según la mayoría de los codificadores. Queda **por debajo del 50 %** que predijo PR7, igual que la primera codificación (4 a 9 de 22).

Pero el acuerdo no alcanza: el **kappa de Fleiss es 0,66** y el protocolo pedía 0,70. Según la regla fijada antes de empezar, el resultado se declara **no fiable**.

| Codificador | Puente no declarado |
|---|---|
| Escepticismo | 10 de 22 |
| Lógica | 8 de 22 |
| Historia | 8 de 22 |
| Biología | 8 de 22 |
| Teología natural | 6 de 22 |
| Control, mismo modelo | 6 de 22 |
| Control, otro modelo | 2 de 22 |

Ninguno llegó a 11 de 22, la mitad. Los siete aceptaron los 22 pasajes como inferencias y todas las citas que aportaron aparecen en el texto, en la página indicada o en una contigua.

## Dónde coinciden y dónde no

- **Unánimes:** en 12 pasajes nadie echa en falta un puente, y en dos lo hacen los siete: P07 (de las semejanzas a un plan único) y P17 (de lo útil a un autor bueno).
- **Seis de siete:** P01, P12 y P22, que pasan de «una inteligencia» a «Dios», y P09, de la protección del ojo al cuidado de su autor. En los cuatro discrepa el otro modelo.
- **Divididos:** P05, P10, P11 y P21. Tres de ellos ya figuraban como dudosos en la primera codificación.

La discrepancia viene sobre todo del cambio de modelo. Los seis codificadores del mismo modelo tienen entre sí un kappa de 0,77; con el otro, los valores por parejas bajan a entre 0,21 y 0,42. Este desglose no estaba en el protocolo: se calculó después y solo orienta.

## Los dos buscadores

Leyeron el texto sin la lista de 22 e hicieron la suya:

| Buscador | Inferencias halladas | Con puente no declarado |
|---|---|---|
| 1, mismo modelo que la mayoría | 25 | 12 (48 %) |
| 2, otro modelo | 15 | 0 |

Es la señal más seria en contra del recuento: según quién elija y lea los pasajes, la proporción va del 0 % casi hasta el umbral. La lista importa, y las personas que codifiquen deberían poder corregirla.

## Intento de tumbarlo

Después de publicarlo se buscaron fallos a propósito. Estos análisis no estaban en el protocolo.

**Aguanta:**

- Cambiar la regla de votación no cambia el lado del umbral. Con un solo voto son 10 de 22; con tres, 8; con seis, 6; con unanimidad, 2.
- Quitar a cualquiera de los siete codificadores deja el recuento en 6.
- Las cuatro dudas (P05, P10, P11 y P21) resueltas todas en contra de Paley dan también 10 de 22. Vienen de preguntas concretas: si una pregunta retórica cuenta como afirmación, si basta enunciar la regla para el reloj y si «Creador» significa ya «Dios».
- El kappa, calculado con otra fórmula, da lo mismo: 0,657.

**No aguanta como prueba firme:**

- El margen es de un pasaje: con 11 se alcanzaría la mitad. El intervalo del recuento principal también la incluye por poco (50,2 %).
- Que los siete aceptaran los 22 pasajes como inferencias es sospechoso. La lista ya les daba escritas la observación y la conclusión, y eso empuja a aceptarlas.
- Los seis pasajes señalados están todos entre los nueve de la primera codificación. Puede ser que ambos acierten o que compartan el mismo sesgo; este ensayo no permite distinguirlo.
- El verificador comprueba los recuentos, pero no las citas, porque el texto de Paley no se incluye en el repositorio. Para repetir esa comprobación hay que pasarle el texto a `analizar.py`.

## Límites

- **El ciego no fue completo.** El sistema entregó a los agentes, sin que la abrieran, información de contexto del proyecto. Dos lo avisaron, y uno vio en ella la definición de «declarado» que eligió el dueño, que también está en las instrucciones. No se puede descartar que alguno viera el resultado de la primera codificación.
- **El texto tiene una transcripción sin cotejar letra a letra:** la de los capítulos I, II, IV y VI, hecha por una IA. En el protocolo se corrigió después del ensayo la frase que lo explicaba; no se tocó nada más.
- **Comparten entrenamiento.** Un acuerdo alto entre ellos puede ser un error compartido.
- **Los enfoques son instrucciones de una frase**, no la formación de un especialista ni la opinión de un autor real.
- **Los pasajes ya venían interpretados:** la lista incluye la observación y la conclusión redactadas en la primera codificación.

## Qué se concluye

Nada definitivo sobre PR7. El ensayo refuerza el indicio de que Paley declara su puente principal y deja sin declarar el que va del artífice a Dios. También muestra que las instrucciones aún permiten lecturas distintas, sobre todo en P05, P10, P11 y P21. Conviene aclararlas antes de dárselas a dos personas.

Para repetir el análisis: `python paley/simulacion/analizar.py`. Las respuestas completas están en `respuestas/`.
