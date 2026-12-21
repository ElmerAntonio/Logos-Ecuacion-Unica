# Red de dependencias de la resurrección

## Alcance

N1 · El programa calcula verosimilitudes dentro de un modelo declarado. N4 · La elección de la estructura y de las hipótesis requiere justificación histórica. N5 · T₁ (resurrección) no implica T₂ (Jesús es el Logos) ni las tesis adventistas.

H distingue T₁ y tres explicaciones rivales ilustrativas, psicológica, sociológica e histórica. Pueden solaparse en la realidad. Para una mezcla de alternativas hacen falta pesos explícitos y una partición apropiada. El programa compara cada rival por separado.

C representa la existencia de convicción temprana. E1 representa el testimonio transmitido en 1 Corintios 15:3-7. E2 representa los testimonios transmitidos en Gálatas 1 y 1 Corintios 15:8. E3 representa la tradición transmitida de la tumba vacía. E4 representa los testimonios sobre el crecimiento del movimiento. Los textos conservados, los sucesos y su interpretación requieren evaluaciones distintas. C no equivale a la resurrección. E1 y E2 comparten autor y transmisión.

## Cálculo

N1 · Para la observación conjunta e = 1111 se calcula

P(e|H) = sum_c P(c|H) producto_i P(e_i|H,c,e_1,...,e_{i-1}).

Las filas del árbol permiten dependencias adicionales entre testimonios. Cada fila contiene la probabilidad de que el siguiente indicador sea 1. Su complemento corresponde a 0. La fila C contiene P(C=1|H). Las claves 0:- y 1:- indican el prefijo vacío para C=0 y C=1. Por ejemplo 1:01 indica C=1, E1=0 y E2=1 antes de E3.

N1 · El BF compara P(e|T₁)/P(e|N_j). El producto ingenuo compara los productos de las marginales P(E_i=1|H). Si las cuatro marginales son positivas, el cociente entre ambos BF es D_T/D_N, con D_H = P(e|H)/producto_i P(E_i=1|H). El BF conjunto supera al ingenuo cuando D_T > D_N, siempre que los cocientes estén definidos. Puede ocurrir también lo contrario. Las cifras sintéticas de las pruebas comprueban la mecánica y carecen de significado histórico.

N1 · Las cotas conjuntas son exactas para intervalos independientes por fila. Las cotas del producto de marginales son exteriores y pueden no alcanzarse simultáneamente. No se infiere un orden entre ambos BF a partir de cotas superpuestas. Si se comparten parámetros o se imponen restricciones históricas entre filas, se necesita una optimización conjunta diferente. Un denominador nulo puede producir un BF indefinido.

## Parámetros y especialistas

Todos los intervalos iniciales son [0,1], con fuente vacía y estado «pendiente de especialistas». Expresan ausencia de estimaciones. No son intervalos de confianza. Historiadores del cristianismo primitivo y especialistas en Pablo deben evaluar C, E1 y E2, sus dependencias y transmisión. Especialistas en judaísmo del Segundo Templo y crítica textual deben evaluar E3 y sus fuentes. Historiadores demográficos y especialistas en historia social deben evaluar E4. Un estadístico bayesiano debe revisar la partición de H, los supuestos de dependencia, la identificación y la propagación de incertidumbre. Cada fila requiere fuente y justificación antes de interpretarse.

## Uso

Ejecutar `python red/red_resurreccion.py`. Se pueden proporcionar otros parámetros con `--parametros ruta.json`. Los BF puntuales se muestran cuando todas las filas de ambas hipótesis son puntuales. Las cotas se calculan para los intervalos declarados.

## Daniel 9

N1 · `red/daniel9_parametros.json` declara P(E|T) y los pesos de los 81 escenarios. Un valor escalar se aplica a todos los escenarios. Se admite una lista de 81 probabilidades. `pesos: null` usa pesos iguales. La mezcla usa los mismos pesos bajo T y N como supuesto del modelo. El valor inicial P(E|T)=1 reproduce la ilustración anterior y requiere justificación histórica. Los escenarios siguen el orden de los bucles de `grid` en el verificador. El BF es la suma ponderada de P(E|T,escenario) dividida por la suma ponderada de P(E|N,escenario).

