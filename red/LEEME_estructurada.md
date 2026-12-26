# Red estructurada de la resurrección

N1 · La red enumera los 48 estados de F_B, C, F_P, S_P y D_3 para cada H. E1, E2 y E4 son indicadores binarios de testimonios observados. E3 tiene categorías fuerte, débil y ausente. El cálculo predeterminado condiciona en E1=E2=E4=1 y E3=fuerte. Las otras categorías de E3 se seleccionan con `--tumba`.

N4 · H distingue T₁ y tres alternativas ilustrativas que pueden solaparse históricamente. F_B distingue tumba vacía, ocupada y ausencia de tumba. C representa convicción temprana. F_P representa conversión de Pablo. S_P representa transmisión paulina fiel o distorsionada. D_3 representa independencia o contaminación literaria de la tradición de la tumba. Marcos es la única fuente base para E3. Mateo y Lucas no añaden observaciones independientes.

## Supuestos

N1 · Se suman las probabilidades de los estados latentes multiplicadas por las probabilidades condicionales de los observables. E1 y E2 pueden depender marginalmente al compartir F_P y S_P. La independencia de los observables condicionada a los latentes es un supuesto del modelo. No se garantiza desigualdad para todos los parámetros. La sección AK incluye un ejemplo sintético con dependencia.

N4 · La restricción P(C|vacía,H) ≥ P(C|ocupada,H) se implementa mediante una coordenada de brecha. No se ordena P(C|sin tumba,H). Las probabilidades ternarias usan dos coordenadas que generan un simplex. M_soc es la probabilidad basal de crecimiento en una ventana fija, equivalente a una tasa basal mediante m=1−exp(−λt). E4 añade una tasa no negativa mediante una probabilidad adicional. Estas son decisiones de modelado que necesitan revisión especializada.

Los enlaces opcionales F_B→E1, H→S_P y H→E4 se activan respectivamente con `--fb-e1`, `--h-sp` y `--h-e4`. Cuando están desactivados se comparten los parámetros correspondientes. Los rangos de `parametros_estructurada.json` son de coordenadas libres en [0,1], con fuente vacía y estado pendiente de especialistas.

## Ejecución e interpretación

Ejecutar `python red/red_estructurada.py --n 256 --semilla 62026`. La salida contiene los BF por rival, la diferencia logarítmica natural entre el producto ingenuo y la red y un análisis de sensibilidad. Un delta positivo indica inflación por el producto ingenuo. Un delta negativo indica el orden contrario.

N1 · El muestreo de hipercubo latino cubre las coordenadas declaradas. La envolvente muestral depende de la semilla y del tamaño. Con todos los rangos [0,1], el ínfimo y supremo globales del BF son 0 e infinito. Los denominadores nulos pueden dejar el cociente indefinido. Por ejemplo, fijar F_P=1 bajo T₁ y F_P=0 bajo un rival permite hacer P(E2|F_P=0) tan pequeña como se quiera mientras P(E2|F_P=1)=1. Invertir esas probabilidades acerca el BF a cero. Para rangos restringidos este programa no calcula extremos globales; con las opciones por defecto los calcula `robustez/red_extremos.py` (sección BD), y son mucho más anchos que la envolvente muestral: con todos los rangos en 0,3-0,7, de 0,24 a 4,24 frente a 0,84-1,25.

N4 · El tornado varía cada coordenada del 5 al 95% de su rango y ordena la mayor variación absoluta de log BF entre ocho fondos LHS comunes. También muestra los extremos del rango en el fondo seleccionado. La clasificación depende del fondo, la parametrización y la semilla. Las coordenadas de la muestra no son probabilidades históricas estimadas.

Especialistas en Pablo y crítica textual deben justificar F_P, S_P y E1–E2. Historiadores del cristianismo antiguo deben evaluar F_B, C, D_3 y E3. Historiadores sociales deben estimar M_soc y E4. Un estadístico debe revisar la estructura y las restricciones. T₁ no implica T₂, la identidad de Jesús con el Logos.
