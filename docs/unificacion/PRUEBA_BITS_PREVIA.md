# Segunda prueba, escrita antes de calcular

Fecha: 27-12-2026 (UTC). La ronda 1 de críticos mostró que la primera prueba casi no podía fallar y que no usaba la ecuación central.
Esta sí la usa, y no tiene ningún parámetro ajustable.

**Ecuación.** Si S separa el pasado X de las huellas E:  I(X;E) = I(X;S) − I(X;S|E).
Lo perdido antes del corte, H(X) − I(X;S), no vuelve. Lo perdido después, I(X;S|E), se reduce al reunir más copias.

**Cálculo.** Genealogía de Randall y otros (2016). X es el aminoácido de cada posición en un antepasado. Modelo: sustituciones iguales
entre los 20 aminoácidos, con la longitud de cada rama tomada de las mutaciones contadas por los autores. No se ajusta nada.
- Pérdida prevista: bits que faltan, en promedio, según el modelo.
- Pérdida observada: −log₂ de la probabilidad que el modelo da al aminoácido verdadero, sumada en las 225 posiciones.

**Predicción.** Para el antepasado común (nodo 21), con todas las copias y con cada una de las ramas por separado, y para la suma de los
17 antepasados reconstruidos solo con sus descendientes, la pérdida observada estará entre 0,5 y 2 veces la prevista.

**Falla si** alguno de esos cocientes sale del intervalo. Ya sé, por los críticos, que hubo más reversiones de las que da el azar, así que puede fallar.
