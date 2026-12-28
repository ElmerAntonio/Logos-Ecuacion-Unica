# Prueba de la huella: qué espero, escrito antes de calcular

Fecha: 27-12-2026 (UTC). Este archivo se guarda en git antes de ejecutar el cálculo, para que no se pueda ajustar después.

**Datos.** Genealogía de laboratorio de Randall y otros (2016): 19 copias finales y sus 17 antepasados reales, 225 posiciones.
Lo que ya vi antes de escribir esto: las secuencias, la tabla de mutaciones por rama y que los métodos publicados aciertan el 98 %.
No he calculado ninguna reconstrucción.

**Pregunta.** Se intenta recuperar el antepasado común (nodo 21) usando k copias finales:
- grupo «una sola rama»: las k copias descienden todas de un mismo hijo del nodo 21;
- grupo «ramas distintas»: las k copias se reparten entre los hijos del nodo 21.

**Lo que predice la teoría.** Todo lo que llega por una sola rama pasa por un cuello de botella, el primer nodo de esa rama.
1. Con una sola rama, el error no baja del número de posiciones en que ese cuello de botella difiere del nodo 21, por muchas copias que se añadan. Se admite un 20 % de margen, porque en los datos hay reversiones.
2. Con el mismo número de copias (k ≥ 4), repartirlas entre ramas da menos error que tomarlas de una sola.

**Qué la haría fallar.** Que el error medio con todas las copias de una rama baje de 0,8 veces ese mínimo, o que repartir las copias
no reduzca el error medio para k = 4 o más.

**Límite.** El teorema es matemática conocida (desigualdad de procesamiento de datos). Lo que se prueba aquí es si su supuesto,
que las copias dependen del original solo a través del cuello de botella, se cumple en una genealogía real.
Método: parsimonia de Fitch con el árbol verdadero; los empates cuentan como fracción de acierto.
