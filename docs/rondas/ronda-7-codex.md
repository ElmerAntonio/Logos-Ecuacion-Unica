# Ronda 7 · Revisión de Codex

## Alcance y reproducción

La rama parte de `main` en `864daee` («AR: T0 reforzada»). La ejecución inicial del verificador dio **276/276 y 86 datos citados**. Se instalaron las dependencias declaradas. Los datos Pantheon+ faltaban en el clon y se descargaron de la publicación indicada en `teoria/obtener_datos.sh`. Los resultados citados como datos no son pruebas calculadas.

Se ejecutaron con éxito los programas originales de `teoria/` y `red/`. Se usó Python 3.13 con salida UTF-8 y un hilo BLAS para la segunda ejecución. Los programas de la red imprimen resultados y no generan archivos `resultados_*.json` para comparación directa.

Con tolerancia relativa de 10⁻⁸ y absoluta de 10⁻¹⁴ coincidieron los JSON de decoherencia, galaxias, pruebas de galaxias, orden y pruebas extra. Los ajustes de energía oscura con y sin CMB mostraron diferencias numéricas en parámetros optimizados. En galaxias con parámetros de molestia apareció una clave adicional y la tensión cambió de 4,9185091 a 4,9185106. No se encontró un generador del JSON de AQ. Los resultados nuevos de los cortes se guardan en `teoria/resultados_cortes_codex.json`.

## Refutaciones, por gravedad

### 1. AR y Pike · se debilita

**Error encontrado por Codex.** En `sE6`, la premisa temporal convierte conocer en saber antes y los puentes siguientes convierten saber antes en fijación e incompatibilidad con libertad. Ya se exige `Libre(futuro)` y la omnisciencia implica conocimiento del hecho futuro. La contradicción se obtiene de estas premisas. No demuestra que toda concepción temporal implique el puente ni que la atemporalidad resuelva la objeción modal.

`sE7` prohíbe explícitamente `SabeAntes` para Dios. Su modelo admite libertad y conocimiento porque no formaliza alternativas posibles ni condiciones contrafácticas de libertad. **N1** se sostiene la satisfacibilidad del esquema. **N4** se debilita la conclusión filosófica. Sin el puente temporal hay un modelo con conocimiento y libertad.

### 2. AP y AR · se debilita

**Error encontrado por Codex.** La exclusión de un Dios físico ya está contenida en «Dios no sujeto a leyes» y «lo físico está sujeto a leyes». En AR la igualdad de edades se postula directamente. La segunda ley se refiere a entropía bajo condiciones físicas apropiadas y no implica que toda entidad física tenga una edad estrictamente creciente en los dos instantes elegidos. Retirar ese puente deja abierto un Dios físico en el vocabulario de AR. El verificador añade modelos de contraste.

La atemporalidad de AP y la presencia en todo instante de AR son predicados distintos sin un puente semántico. Un Dios temporal no envejeciente es admisible al retirar la atemporalidad. La pluralidad se excluye por unicidad. La identificación de lo físico y lo divino se admite al retirar la atemporalidad y la ausencia de leyes. Son variantes de las premisas, no modelos de T0 íntegra. **N1** consistencia de los esquemas examinados. **N5** existencia de Dios.

La transformación de Lorentz da −0,577 años para los sucesos del ejemplo. La relatividad de simultaneidad no selecciona por sí sola un conocedor atemporal. El argumento físico es compatible con T0 y con otras metafísicas. **N4**, sin prueba de superioridad explicativa.

### 3. AQ · se debilita

**Error encontrado por Codex.** Un corte escogido después de observar los datos puede reducir una discrepancia. No rechazar igualdad con 0,9σ no demuestra universalidad. El modelo de errores, las distancias y las razones masa-luz importan. El JSON original de AQ no identifica un programa generador reproducible en el árbol actual.

Se repitió el análisis exploratorio con `chi2_rar_Y`, masa-luz libre por galaxia, división por mediana tras cada corte y 40 remuestreos de galaxias con semilla 3. Para acelerar el remuestreo se interpolan perfiles de χ² en una malla de 241 puntos de log10(a0). El ajuste central usa el optimizador original. Esta variante no reproduce el método no documentado de AQ.

| Corte km/s | Galaxias | Diferencia en unidades del error bootstrap combinado |
|---:|---:|---:|
| 40 | 161 | 2,69 |
| 50 | 153 | 2,91 |
| 60 | 142 | 2,91 |
| 70 | 127 | 0,71 |
| 80 | 116 | 0,56 |

**N2** resultados condicionados al ajuste. El 0,9 original a 60 no se reproduce con esta variante. Se requiere recuperar el procedimiento original antes de atribuir la diferencia a un error numérico. El umbral físico para soporte por presión depende de cada galaxia y de sus dispersiones.

### 4. L1 y L3 · se debilitan las conclusiones fuertes

**N2** L1 con CMB comprimido aproxima el resultado LCDM para α próximo a cero. Los priors de distancia no sustituyen un ajuste de espectros para cada cosmología. La tensión entre sondas depende del modelo, la covarianza y los datos adoptados. Se sostiene la comparación numérica dentro de ese procedimiento.

**N1** en L3, la integración de Lindblad confirma el decaimiento de la ecuación programada. **N4** la predicción de ≈12 ms depende de la distribución de masa y de la dinámica de colapso postulada. La simulación no observa un colapso. Una medición de coherencia puede excluir parámetros específicos con un modelo del ruido y del protocolo. PR9 sigue siendo condicional al experimento y al modelo.

### 5. Daniel 9 y red estructurada · se sostiene la mecánica, se debilita la inferencia

**N1** bajo la mezcla `q = r + (1-r)p` y pesos comunes se obtiene `BF(r) = 1 + r(1/p̄ - 1)`. Para `0 < p̄ ≤ 1` y `r ≥ 0` el resultado nunca es menor que 1 por construcción. La selección del decreto, el acontecimiento final, la convención cronológica y los priors requieren justificación histórica independiente. La versión continua añade supuestos sobre precisión, número de lecturas y escala del azar.

**N1** la red suma 48 estados latentes. **N4** rangos [0,1] sin calibración no identifican un BF histórico. La independencia condicional dado el estado latente no implica independencia marginal. Las envolventes LHS son muestrales. Los modelos alternativos necesitan parámetros y fuentes antes de interpretar una cifra como evidencia.

## Lean 4

`lean/T0.lean` contiene un modelo explícito para una formulación de AP y las restricciones de edad y presencia de AR. Se comprueban las implicaciones sobre fisicalidad, edad y conocimiento del futuro. Pike se demuestra con los puentes declarados y se construye un modelo sin el puente temporal. `lean/Daniel9.lean` verifica únicamente la aritmética de 457 a. C. a 27 d. C. sin año cero.

**N1** cubre esas formulaciones y la aritmética. Lean no verifica el contenido de las premisas, la libertad contrafáctica, la interpretación de textos, la existencia de Dios ni las conclusiones históricas. El modelo usa tipos finitos y predicados simplificados. No se ha formalizado el argumento general de regresión.

## Mejoras

Se añadieron contraejemplos de satisfacibilidad al verificador y un análisis reproducible de sensibilidad para AQ. Se fijó la versión de Lean y Mathlib en los archivos de proyecto. Las pruebas Lean se compilaron directamente con Lean 4.19.0. El número de pruebas Python aumenta a **284/284**, con 86 datos citados. La comprobación de codificación pasó. Se comprobó la sintaxis del archivo de Lake sin compilar Mathlib. No se añadió un trabajo de CI.

## Fuentes consultadas

- Pike, Nelson (1965). «Divine Omniscience and Voluntary Action». *The Philosophical Review*, 74(1), pp. 27–46. [Ficha bibliográfica](https://philpapers.org/versions/PIKDOA). El puente implementado es una simplificación del argumento.
- Wolterstorff, Nicholas (1982). «God Everlasting». En Cahn y Shatz, *Contemporary Philosophy of Religion*, Oxford University Press, pp. 181–203. [Ficha](https://philpapers.org/rec/WOLGE). La edición original de 1975 no se cotejó íntegramente.
- Lelli, Federico, Stacy S. McGaugh y James M. Schombert (2016). «SPARC: Mass Models for 175 Disk Galaxies». *The Astronomical Journal*, 152, artículo 157, 14 pp. [Artículo](https://doi.org/10.3847/0004-6256/152/6/157).
- Chen, Lu, Qing-Guo Huang y Ke Wang (2019). «Distance Priors from Planck Final Release». *JCAP*, 02, artículo 028. [Artículo](https://doi.org/10.1088/1475-7516/2019/02/028). Identificador de artículo en lugar de páginas.
- Diósi, Lajos (1989). «Models for Universal Reduction of Macroscopic Quantum Fluctuations». *Physical Review A*, 40, p. 1165 y siguientes. [Artículo](https://doi.org/10.1103/PhysRevA.40.1165). Página final no verificada.
- Donadi, Sandro y colaboradores (2021). «Underground Test of Gravity-Related Wave Function Collapse». *Nature Physics*, 17, pp. 74–78. [Artículo](https://doi.org/10.1038/s41567-020-1008-4).
- Collins, John J. (1993). *Daniel*. Fortress Press. [Ficha](https://books.google.com/books/about/Daniel.html?id=H9XYAAAAMAAJ). Páginas de la discusión de Daniel 9 no verificadas directamente.
