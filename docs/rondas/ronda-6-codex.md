# Ronda 6 · Codex

Base consultada en `main`. Las líneas se refieren al verificador anterior a esta ronda. Los resultados de pruebas son N1 y los juicios sobre su alcance son N4.

| Hallazgo | Línea | Gravedad | Corrección propuesta |
|---|---|---|---|
| N4 · AF1 permite varios creadores y no identifica por sí sola el individuo histórico con un nombre concreto. | 1191–1208 | Alta | Probar cardinalidad explícita. AH2 añade unicidad y R. Las nuevas pruebas distinguen ambos casos. |
| N4 · La conexión con el propósito depende de definir un predicado unario. No identifica el destinatario del propósito ni exige propósito del Creador. | 1191–1208 | Alta | La prueba nueva muestra un Creador sin Propósito2. Definir una relación con destinatario si se requiere esa tesis. |
| N4 · El núcleo insatisfacible depende de la codificación y puede no ser mínimo. | 1201–1208 | Media | Examinar las premisas y repetir consultas al retirar cada una. |
| N4 · Las 26 expansiones se construyen con Creadores=H y propósito universal. No son una búsqueda de todos los modelos posibles ni validan la interpretación. | 1223–1233 | Media | Separar demostración constructiva y comprobación finita. |
| N4 · La comparación espectral reutiliza estimadores y umbrales cercanos a los valores esperados. La concordancia no estima el sesgo sistemático. | 1235–1248 | Media | Justificar tolerancias antes del análisis y contrastar con una referencia independiente. |
| N4 · AF4 comprueba resultados guardados, incluidos umbrales de más de 100 órdenes y percentiles elegidos. No recalcula el modelo físico desde sus entradas. | 1250–1262 | Alta | Reproducir el cálculo generador y publicar truncamientos y sensibilidad. |
| N4 · AF5 comprueba cadenas y presencia de campos. No acredita que los criterios sean predictivos ni que estén registrados antes de observar los resultados. | 1265–1272 | Media | Evaluar fechas y contenido de cada registro por separado. |
| N4 · AG fija la neutralidad física y comprueba la construcción lógica. La igualdad de verosimilitudes requiere el supuesto físico compartido. | 1283–1290 | Alta | Conservar la condición explícita de AH4. |
| N4 · AG combina un prior ilustrativo con Daniel 9 y usa extremos y mediana como escenarios. El umbral de 20 corresponde al prior concreto 1/21. | 1291–1296 | Media | Distinguir prior global y prior de escenarios. Presentar sensibilidad. |
| N4 · La fórmula de Kish no da el BF conjunto. La prueba numérica solo verifica su ejemplo. | 1297–1301 | Alta | Usar la regla de la cadena. La red de esta ronda permite ambos órdenes entre BF conjunto e ingenuo. |
| N4 · AH1–AH2 excluyen los modelos consultados al añadir las guardas y unicidad. La contradicción con la guarda universal es directa. | 1306–1322 | Media | Distinguir supuestos añadidos de consecuencias. |
| N4 · AH3 verifica una construcción para tamaños finitos de 2 a 50. La prueba numérica no demuestra por sí sola el caso infinito. | 1323–1332 | Media | Conservar el argumento escrito con sus condiciones sobre H. |
| N4 · AH4 verifica dos cocientes numéricos ilustrativos. | 1333–1338 | Baja | Presentarlos como contraejemplos a la implicación probabilística, con las distribuciones declaradas. |
| N4 · AH5 fijaba P(E|T)=1 y pesos iguales. El rango y la mediana de la cuadrícula no establecen esas probabilidades. | 1340–1345 | Alta | Parametrizar P(E|T) y los pesos. La cuadrícula sigue siendo ilustrativa. |
| N4 · AH6 ofrece un caso donde el producto ingenuo excede al conjunto. No establece una desigualdad general. | 1346–1355 | Media | Añadir un caso inverso y pruebas de normalización. |
| N4 · AH7 calcula umbrales para priors elegidos. No estima un prior a partir de datos. | 1356–1359 | Baja | Declararlos ilustrativos. |
| N4 · AH8 reproduce la razón de truncamientos en una fila guardada. | 1360–1365 | Media | Comprobar los generadores y sensibilidad antes de generalizar. |
| N4 · IN1-A calcula la discrepancia con incertidumbres independientes y cifras fijadas. El intervalo 5,3–5,7 solo comprueba ese resultado esperado. | 1371–1378 | Media | Declarar el supuesto de independencia y contrastar las fuentes originales. |
| N4 · IN1-B transforma intervalos de paralaje y verifica su intersección. La intersección no constituye una prueba de compatibilidad estadística conjunta a 1σ. | 1379–1386 | Alta | Informar el solapamiento de intervalos y modelar errores sistemáticos y covarianzas. |

## Verificación

N1 · La copia inicial del verificador con los JSON de simulación produjo 217/217 pruebas y 73 datos citados. La copia propuesta produjo 223/223 y 73 datos. Se ejecutó la red con intervalos no informativos. No hay estimaciones históricas del BF.

La revisión de seguridad informática queda fuera del alcance de esta ejecución. La comprobación de codificación del repositorio completo queda pendiente. Los cambios se limitan a los archivos de esta rama.

