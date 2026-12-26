# Codificación simulada con IA: protocolo

Escrito y publicado **antes** de ejecutar a los codificadores. Lo pidió el dueño del estudio el 26-12-2026, porque por ahora no hay personas que codifiquen.

**Qué es y qué no es.** Es un ensayo (N4). Todos los codificadores son modelos de lenguaje de una misma empresa, comparten entrenamiento y se equivocan de forma parecida. Que coincidan no demuestra que acierten. **No sustituye a los dos codificadores humanos** ni cierra PR7, sea cual sea el resultado.

## Diseño

- **Siete codificadores** independientes responden sobre los mismos 22 pasajes. Cinco reciben un enfoque de trabajo, uno no recibe ninguno y otro, también sin enfoque, usa un modelo distinto (`perfiles.json`). Son enfoques, no personas reales: ninguno habla en nombre de un autor.
- **Dos buscadores** leen el texto sin la lista y hacen la suya. Sirven para saber si la lista de 22, elegida por una IA, sesga el recuento.
- **A ciegas.** Reciben el texto, las instrucciones y, en el caso de los codificadores, la lista. No se les dice qué predice PR7, cuál es el umbral ni qué dio la primera codificación.

## Análisis, fijado de antemano

1. **Medida principal:** un pasaje «depende de un puente no declarado» si lo dicen al menos 4 de los 7 codificadores. Se cuentan sobre los pasajes que al menos 4 aceptan como inferencias y se comparan con el 50 % de PR7.
2. **Acuerdo:** kappa de Fleiss entre los siete y kappa de Cohen por parejas. Por debajo de 0,70 el resultado se declara no fiable.
3. **Comprobación de citas:** se busca en el texto cada cita que alguien aporte como prueba de que un puente está declarado. Si no aparece, ese puente pasa a «no declarado» y se da también el recuento corregido.
4. **Sensibilidad:** el recuento de cada codificador por separado y el de los dos buscadores con sus propias listas.
5. Se publican todas las respuestas, también las que contradigan la primera codificación.

Texto usado: capítulos I a VI de la [edición de 1809](https://name.umdl.umich.edu/PaleyNatur). No se copia aquí por las condiciones de la Universidad de Míchigan; los capítulos I, II, IV y VI los transcribió una IA desde esa página. Huella SHA-256 del archivo que leyeron: `538d031f95eaad31b4139bdb786a90097f68294e5df5127b55b2921a97fc3e24`.
