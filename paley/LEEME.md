# PR7: auditar a Paley

| Archivo | Qué es |
|---|---|
| `plantilla_codificador.csv` | Hoja para cada codificador humano: 22 pasajes con cita y página, y las respuestas en blanco |
| `codificacion_ia.json` | Primera codificación, hecha por una IA. **No la abras si vas a codificar** |
| `simulacion/` | Ensayo con siete codificadores de IA. **No la abras si vas a codificar** |
| `auditoria_paley.py` | Pruebas con Z3, recuento, intervalos y kappa |

## Para codificar

1. Lee los capítulos I a VI en la [edición de 1809](https://name.umdl.umich.edu/PaleyNatur). No abras antes `codificacion_ia.json`, `docs/tesis/PALEY.md`, `predicciones_registradas.json`, la carpeta `simulacion/` ni la sección BC del verificador.
2. Haz una copia de la plantilla. En cada fila responde «si» o «no»: ¿el pasaje va de un hecho observado a una conclusión sobre el autor de la naturaleza?, ¿depende de un puente que Paley no declara? Un puente cuenta como **declarado** si está escrito en cualquier parte de los capítulos I a VI, aunque no sea en ese pasaje.
3. Si falta un puente, escríbelo. No comentes tus respuestas con la otra persona hasta que ambas terminen.
4. Ejecuta `python paley/auditoria_paley.py copia_a.csv copia_b.csv`.

La lista de pasajes la eligió la IA. Si echas en falta alguno, anótalo aparte con su página.

Sin argumentos, el programa analiza la codificación de la IA. El resultado se explica en `docs/tesis/PALEY.md`.
