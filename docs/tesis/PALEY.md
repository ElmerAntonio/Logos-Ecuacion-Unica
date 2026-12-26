# Auditoría de Paley (PR7): primera codificación

Fuente auditada: PALEY, W. *Natural Theology*, capítulos I a VI, en la edición de Londres: J. Faulder, 1809 ([Universidad de Míchigan](https://name.umdl.umich.edu/PaleyNatur); la primera edición es de 1802). Las páginas citadas son las de 1809.

> **Este no es el resultado oficial de PR7.** El protocolo adoptado en la ronda 5 pide dos codificadores humanos con kappa de 0,70 o más. Aquí codificó una sola IA (Claude, 26-12-2026). Quien vaya a codificar debe rellenar `paley/plantilla_codificador.csv` **antes** de leer este documento.

## Resultado

PR7 predijo que al menos la mitad de las inferencias de Paley dependerían de un puente **no declarado**. En esta primera codificación, la lectura literal **no llega al umbral**:

| Cómo se entiende «no declarado» | Inferencias | Clopper-Pearson 95 % | Veredicto con el umbral del 50 % |
|---|---|---|---|
| No está escrito en ningún lugar de los capítulos I a VI (casos dudosos a favor de Paley) | 4 de 22 (18 %) | 5 % a 40 % | fallo |
| Lo mismo, con los dudosos en contra de Paley | 9 de 22 (41 %) | 21 % a 64 % | fallo |
| No está escrito en el mismo pasaje | 14 de 22 (64 %) | 41 % a 83 % | apoyo |
| Solo se cuentan las conclusiones sobre Dios o su bondad | 5 de 5 | 48 % a 100 % | inconcluso (menos de 10) |

La razón es sencilla: el puente principal está a la vista. En la p. 11 Paley escribe que la adaptación de medios a un fin «imply the presence of intelligence and mind» (implica la presencia de inteligencia y mente), y en las pp. 18 y 55 lo extiende a la naturaleza. Lo que no declara en estos capítulos es el paso siguiente: que esa inteligencia sea Dios y sea buena. Eso lo argumenta después, en los capítulos XXIII a XXVI.

Tres cautelas (N4):

- **La definición se fijó tarde.** PR7 no decía dónde debe estar escrito un puente para contar como declarado, y el veredicto cambia con esa decisión. El 26-12-2026, con esta primera codificación a la vista, el dueño del estudio eligió la lectura literal: vale cualquier parte de los capítulos I a VI. Es la que apunta al fallo; la otra habría ajustado la prueba al resultado.
- **El segundo recuento es frágil.** Con 9 de 22, bastaría recodificar dos pasajes para llegar al 50 %.
- **Los intervalos orientan, no más.** Las 22 inferencias son todas las que halló un codificador, no una muestra al azar.

## Qué muestra la lógica (Z3)

Son resultados N1 sobre la formalización. Que la formalización recoja bien el texto es N4.

1. **Todas dependen de un puente.** Sin él, Z3 encuentra un contraejemplo en las 22; con los puentes, las 22 conclusiones se siguen.
2. **Beth.** Dos descripciones con las mismas observaciones pueden diferir sobre si el ojo tiene autor. Con el puente ya no pueden. Cumple el mismo papel que el axioma R en este estudio.
3. **Sustitución.** El puente rival «lo natural y adaptado procede de un proceso sin mente» encaja igual de bien con la anatomía.
4. **Un autor o varios.** Del puente declarado no se sigue que el ojo y el oído tengan el mismo autor. Paley menciona esa posibilidad en la p. 41, sin defenderla.
5. **La acumulación.** Paley dice en la p. 77 que cada ejemplo prueba por sí solo y que un error en uno no afecta a los demás. Eso vale para los hechos, no para el puente: los 22 usan el mismo. Si el puente tiene una probabilidad del 50 %, 22 ejemplos dejan la conclusión donde la deja uno.

**Lo que esto dice del método.** El detector señala bien *de qué puente* depende un argumento, pero no sabe si el autor lo escondió: eso sale de leer el texto. La diferencia entre Paley y este estudio no es la honestidad, porque ambos declaran su puente. Es la categoría que le dan: Paley lo llama inevitable (p. 3) y este estudio clasifica el suyo, R, como fe (N5).

## Bayes, con el prior escéptico Beta(1, 20)

Las probabilidades de este apartado son ilustrativas; nadie las ha medido (N4).

- **Frente al azar, Paley gana.** Si el azar diera un ojo con probabilidad 10⁻¹², basta que un diseñador lo hiciera con 10⁻⁹ para llevar a un escéptico del 4,8 % al 98 %.
- **Frente a la selección natural, no alcanza.** Si ese proceso da un ojo con probabilidad mayor que 1/20, ese escéptico no llega al 50 % aunque el diseñador lo hiciera con certeza.

En las pp. 63 a 66 Paley sí examina una hipótesis parecida: que surgieron todas las formas posibles y solo quedan las viables. La rechaza porque «no such energy operates» (no se observa ninguna energía que produzca variedades nuevas). Con los datos de su época era una respuesta razonable. Darwin publicó en 1859.

## A favor de Paley

- **Declara su puente** y lo repite varias veces (pp. 11, 13 y 73). La primera codificación lo confirma.
- **No es una simple analogía.** Ratzsch, en la *Stanford Encyclopedia of Philosophy*, explica que el reloj es un ejemplo del mismo razonamiento y no la base de una comparación, así que la crítica de Hume a las analogías no lo alcanza de lleno.
- **Sus respuestas a las imperfecciones son válidas en lo que afirman.** Una máquina defectuosa sigue siendo una máquina (pp. 4-5 y 56-57). Oppy, que rechaza el argumento, concede este punto para el reloj.
- **Puede leerse como inferencia a la mejor explicación** (Schupbach, 2005 †). Oppy pasó de decir que el argumento es deductivo a reconocer que no está claro.
- **No hace falta conocer los fines del diseñador**, según McGrew: basta la frecuencia con que los agentes conocidos producen algo así.

## En contra de Paley

- **El puente da por probado lo que se discute** (Oppy, 2002). Reconocemos el reloj por lo que sabemos del latón, el vidrio y las ruedas dentadas, no por su función. Un corazón de conejo tiene función y no nos obliga a pensar en un fabricante.
- **No se puede calcular P(ojo | diseño)** sin saber qué querría y podría hacer el diseñador (Sober, 2003). Suponerlo a partir del propio ojo es circular.
- **«Azar o diseño» no agota las opciones.** El modelo de Nilsson y Pelger (1994) pasa de una mancha sensible a la luz a un ojo con lente en 1829 pasos del 1 %, unas 364 000 generaciones. El verificador reproduce el cálculo (N2). El modelo parte de células que ya ven la luz y no explica su origen.
- **De un artífice a Dios hay otro salto**, que estos capítulos no justifican.
- **La acumulación no suma** si todos los ejemplos comparten el puente.

## Las 22 inferencias

Entran los pasajes que parten de un hecho observado en la naturaleza y concluyen algo sobre su autor. Quedan fuera las inferencias sobre el reloj, las respuestas a objeciones y los comentarios de método.

Los puentes son: **MENTE**, lo adaptado a un fin procede de una inteligencia (declarado); **SABER**, su autor conocía las leyes que usó (dudoso); **CUIDADO**, si protege algo, su autor lo cuida (dudoso); **PLAN**, las obras semejantes tienen un mismo autor (dudoso); **DIOS**, esa inteligencia es Dios (no declarado); **BONDAD**, si es útil, su autor es bueno (no declarado).

| Id | Cap. y página | Cita | Inferencia | Puentes | ¿Falta uno sin declarar? |
|---|---|---|---|---|---|
| P01 | III, 17 | «every manifestation of design, which existed in the watch, exists in the works of nature» | Las obras de la naturaleza muestran las mismas señales que el reloj, en mayor grado → negar a su autor es ateísmo absurdo: hay un Dios autor de la naturaleza | MENTE, DIOS | **sí** |
| P02 | III, 18 | «there is precisely the same proof that the eye was made for vision, as there is that the telescope was made for assisting it» | El ojo y el telescopio siguen las mismas leyes ópticas → el ojo fue hecho para ver | MENTE | no |
| P03 | III, 19 | «What plainer manifestation of design can there be than this difference?» | El cristalino del pez es más redondo, como exige ver dentro del agua → hubo designio, consejo y elección | MENTE | no |
| P04 | III, 22 | «Could this be in the eye without purpose, which suggested to the optician the only effectual means of attaining that purpose?» | El ojo corrige la dispersión del color y el óptico copió la solución → la corrección tiene un propósito | MENTE | no |
| P05 | III, 27 | «The most secret laws of optics must have been known to the author of a structure endowed with such a capacity of change.» | El ojo se acomoda a objetos cercanos y lejanos → su autor conocía las leyes de la óptica | MENTE, SABER | dudoso |
| P06 | III, 29 | «or, if it be a contrivance, that it is without a contriver!» | El ojo se regula solo, como el reloj compensado de Harrison → tiene un artífice | MENTE | no |
| P07 | III, 31 | «one general plan laid down, and that plan varied with the varying exigences to which it is to be applied» | Los ojos de aves, peces y otros animales se parecen y varían según su medio → hay un plan general único | MENTE, PLAN | dudoso |
| P08 | III, 33 | «which alone amounts to a manifestation of intelligence having been exerted in the structure» | La estructura interna del ojo se ajusta a los principios ópticos → actuó una inteligencia | MENTE | no |
| P09 | III, 33 | «an extraordinary degree of care, an anxiety for its preservation» | El ojo está protegido por una cavidad ósea, grasa, cejas y párpados → su autor lo cuida | MENTE, CUIDADO | dudoso |
| P10 | III, 35 | «could the want of the eye generate the gland which produces the tear, or bore the hole by which it is discharged» | Hay una glándula que humedece el ojo y un conducto que perfora el hueso → la necesidad no los produjo: fueron dispuestos | MENTE | no |
| P11 | III, 37 | «bespeak an artist, master of his work, acquainted with his materials» | La membrana nictitante combina un tendón, un músculo y un tejido elástico → la hizo un artista que conocía sus materiales | MENTE, SABER | dudoso |
| P12 | III, 40 | «It is only by the display of contrivance, that the existence, the agency, the wisdom of the Deity, could be testified to his rational creatures.» | La naturaleza muestra artificio (medios adaptados a fines) → quedan atestiguadas la existencia, la acción y la sabiduría de Dios | MENTE, DIOS | **sí** |
| P13 | III, 44 | «It seems evidently designed to continue towards the sensorium the tremulous motions» | Los huesecillos del oído transmiten la vibración del tímpano → fueron diseñados para eso | MENTE | no |
| P14 | IV, 51 | «producing their like, without understanding or design; both, that is, instruments?» | La semilla contiene una organización que la planta madre no ideó → la ideó otro: la planta es solo un instrumento | MENTE | no |
| P15 | IV, 52 | «if there be contrivance, it is none of hers» | El huevo lleva provisiones que la gallina desconoce → la causa que adapta medios a fines es otra | MENTE | no |
| P16 | IV, 54 | «For the contrivance discovered in the structure of the thing produced, we want a contriver.» | Los padres no saben cómo se forma su cría → hace falta un artífice distinto de los padres | MENTE | no |
| P17 | V, 57 | «of skill, power, and benevolence, displayed in other instances» | La gran mayoría de los órganos cumple bien su función → el autor es hábil, poderoso y bueno | MENTE, BONDAD | **sí** |
| P18 | V, 63 | «In no assignable instance hath such a thing existed without intention somewhere.» | Todo ojo reúne lentes, retina y nervio a la distancia exacta → no es azar: hubo intención | MENTE | no |
| P19 | V, 71 | «if there be that reference, then there is intention» | Los órganos corresponden al medio: patas palmeadas y agua, trompa de la abeja y flores → hubo intención | MENTE | no |
| P20 | V, 71 | «a principle of order therefore can only signify the mind and intention which so adapts them» | Hay orden donde es útil y falta donde sería superfluo → el principio de orden es una mente | MENTE | no |
| P21 | VI, 75 | «it would be alone sufficient to support the conclusion which we draw from it, as to the necessity of an intelligent Creator» | El ojo, aunque fuera el único ejemplo → es necesario un Creador inteligente | MENTE, DIOS | dudoso |
| P22 | VI, 77 | «So it is with the evidences of a Divine agency.» | Cada órgano adaptado, por separado → cada uno prueba una acción divina | MENTE, DIOS | **sí** |

P21 es dudosa porque Paley afirma que ninguna otra suposición explica el ojo, pero no separa «una inteligencia» de «el Creador».

## Ensayo con siete codificadores de IA

Como aún no hay personas que codifiquen, el 26-12-2026 se hizo un ensayo con siete codificadores de IA y un protocolo publicado de antemano (N4). La mayoría halla un puente no declarado en 6 de 22 pasajes (27 %), también por debajo del umbral. El acuerdo fue insuficiente (kappa de Fleiss 0,66; se pedía 0,70), así que el protocolo lo declara no fiable. No cierra PR7. Detalle, límites y respuestas en `paley/simulacion/RESULTADO.md`.

## Qué falta para cerrar PR7

1. Dos personas rellenan, por separado, una copia de `paley/plantilla_codificador.csv`.
2. `python paley/auditoria_paley.py copia_a.csv copia_b.csv` calcula el kappa y el resultado de cada una.
3. La definición de «declarado» ya está escrita en la versión 7 de `predicciones_registradas.json`, que cita la huella de la 6. La predicción y su umbral no cambian.

## Referencias

- McGREW, L. Testability, likelihoods, and design. *Philo*, 2004 (volumen y páginas sin comprobar). Leído en [copia docente](https://www.joelvelasco.net/teaching/249/McGrew%20-%20PhiloTestability.pdf).
- NILSSON, D.-E.; PELGER, S. A pessimistic estimate of the time required for an eye to evolve. *Proceedings of the Royal Society B*, 1994, 256(1345), 53-58.
- OPPY, G. Paley's argument for design. *Philo*, 2002, 5, 161-173. [PhilArchive](https://philarchive.org/archive/OPPPAF).
- OPPY, G. Paley's argument revisited. Manuscrito en [PhilArchive](https://philarchive.org/archive/OPPPAR).
- RATZSCH, D. y otros. Teleological arguments for God's existence. *Stanford Encyclopedia of Philosophy*, revisión del 16-12-2026. [Artículo](https://plato.stanford.edu/entries/teleological-arguments/).
- SCHUPBACH, J. Paley's inductive inference to design: a response to Graham Oppy. *Philosophia Christi*, 2005, 7(2), 491-502 † (citado a través de Oppy).
- SOBER, E. The design argument. En: MANSON, N. A. (ed.). *God and Design*. London: Routledge, 2003. Leído en una [copia en línea](https://typeset.io/pdf/the-design-argument-ibc92n09pw.pdf), que puede diferir de la impresa.
