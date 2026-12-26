# Lo esencial: qué se ha encontrado hasta ahora

Resumen al 26 de diciembre de 2026. Reúne en una página lo que está repartido en los demás documentos; cada apartado dice dónde
está el detalle. Los niveles son los del estudio: N1 demostrado, N2 medido, N3 histórico, N4 interpretación, N5 fe.

## En pocas palabras

- La física, por sí sola, no decide entre creer y no creer: un creyente y un no creyente usan las mismas ecuaciones
  (Λ_física = 1, una regla que el estudio declara y no un descubrimiento). Lo que distingue está en la historia (N3) y en los
  compromisos que cada uno declara (N4-N5).
- La ecuación sigue en pie, pero ahora promete menos. Al ponerla a prueba, varios resultados bajaron y uno se confirmó.
- La matemática del estudio no demuestra que Dios exista. T0 es una afirmación de fe (N5), y está escrita como tal.

## La ecuación

  O(H:N | E₁…E_k) = O₀ · Π P(E_i | H, E₁…E_{i−1}) / P(E_i | N, E₁…E_{i−1})

En palabras: lo que uno creía antes, multiplicado por cuánto mejor explica cada evidencia una hipótesis que su rival. Desde la
ronda 8 la acompaña un **intervalo**: la probabilidad final se da entre un mínimo y un máximo, según cuánto espacio se deje a
explicaciones que nadie ha considerado. Detalle: [TESIS.md](tesis/TESIS.md).

## Qué encontramos

| Tema | Resultado | Cómo queda | Nivel |
|---|---|---|---|
| Sumar evidencias | Cinco evidencias que valen 2 cada una no garantizan un 32. Si no se sabe cuánto dependen entre sí, solo aseguran entre 0 y 1,11 | Se debilita | N1 |
| Testimonios de la resurrección | Si todos pasan por la misma convicción temprana, añadir más testimonios tiene un techo | Se debilita la acumulación | N1 la cota, N4 el modelo |
| Explicaciones no consideradas | Dejarles una previa de 2/21 lleva un resultado casi seguro a un intervalo de 33 % a 99,998 % | Se debilita | N1 |
| Daniel 9, coincidencia con el azar | Se suponía un 27 %; tres controles dieron 31, 23 y 26 % | Se confirma | N1 |
| Daniel 9, factor a favor | De 8,7 a unos 5,0 al calibrarlo con los controles; según las previas, de 1,04 a 181 | Se debilita | N1 el cálculo, N4 las previas |
| Paley (predicción PR7) | De 4 a 9 de 22 inferencias dependen de un puente no declarado; se esperaba al menos la mitad | Apunta a que la predicción falla. Resultado provisional, de una sola IA. Un ensayo simulado con siete agentes de IA dio 6 de 22, pero con un acuerdo insuficiente ([detalle](../paley/simulacion/RESULTADO.md)) | N4 |
| Cuerdas y dimensiones extra | Su matemática es sólida, pero nadie ha visto una cuerda ni una dimensión extra. Si hay una, su radio es menor de 30 micras | Candidata; la ecuación no cambia | N1, N2 y N4 |
| Orden y número (gravedad cuántica) | Une propuestas de otros autores. Su versión simple no cuadra: una pieza pide un grano de 0,60 longitudes de Planck y otra, al menos 5,7 | Hipótesis abierta y rival de L3; la ecuación no cambia | N1 los cálculos, N4 la hipótesis |
| Gravedad cuántica | Sigue en debate si la gravedad clásica también puede entrelazar partículas | Abierto | N4 |
| Ajuste fino del universo | El artículo de Donahue (*Synthese*, 2026) estaba mal clasificado: responde a los críticos, sin demostrar que el argumento tenga éxito | Corregido | N4 |
| Zonas azules | Sus defensores sostienen que las validadas existen, aunque la ventaja puede ser pasajera. Loma Linda no se validó con ese método | No se usa como prueba | N3 y N4 |

Detalle: [ronda 8](rondas/ronda-8-resistencia.md), [PALEY.md](tesis/PALEY.md), [DIMENSIONES.md](tesis/DIMENSIONES.md), [ORDEN_Y_NUMERO.md](tesis/ORDEN_Y_NUMERO.md),
[FRONTERA.md](tesis/FRONTERA.md) y [EVIDENCIA.md](tesis/EVIDENCIA.md).

## Cuánto fiarse del verificador

Las 416 pruebas calculadas salen correctas, y hay 155 datos citados. Eso no quiere decir que todo esté comprobado. Se alteraron
a propósito 120 números de entrada en un 5 %: el verificador notó 76. Con seis pruebas nuevas nota 7 más; **37 de 120 todavía se
le escapan**. La lista está en `robustez/resultados_mutantes_tras_reforzar.json`.

## Qué falta

1. **Dos personas que codifiquen a Paley** por separado y sin leer antes el resultado ([instrucciones](../paley/LEEME.md)). Una
   codificación hecha por IA sirve de ensayo, pero no la sustituye.
2. **Saber con qué frecuencia surge una convicción como la de los primeros cristianos** sin que el hecho haya ocurrido. Es el
   dato que más pesa en el cálculo de la resurrección, y necesita especialistas y casos comparables.
3. **Comparar Daniel 9 con la lectura macabea**, no solo con el azar, usando la misma regla de acierto para las dos.
4. **Reducir los 37 errores** que el verificador aún no nota.
5. **Revisión de especialistas.** Ningún físico ni historiador ha revisado todavía este trabajo.

El resto de las tareas está en [PENDIENTES.md](../PENDIENTES.md).
