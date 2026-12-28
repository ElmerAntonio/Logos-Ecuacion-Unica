# Entrega: qué se incluyó, qué se descartó y qué queda pendiente

## Archivos

| Qué | Dónde |
|---|---|
| Página web | `web/index.html` |
| Teoría final | `docs/unificacion/03_TEORIA.md` |
| Unión de las fuerzas | `docs/unificacion/05_FUERZAS.md` |
| Informe de los críticos | `docs/unificacion/04_CRITICOS.md` |
| Inventario del repositorio | `docs/unificacion/01_INVENTARIO.md` |
| Fuentes | `unificacion/fuentes.json` |
| Experimento para el aula | `experimento/hojas.pdf` |
| Cálculos | `unificacion/*.py` y sección BG de `verificacion_ecuacion_logos.py` |

## Incluido

- Las 57 investigaciones del repositorio, cada una con su nivel de evidencia y su enlace a los cálculos.
- La teoría de la huella: un balance de información demostrado y tres preguntas comunes para todas las áreas.
- Una prueba con datos reales, hecha con una genealogía de proteínas (Randall y otros, 2016). La predicción registrada falló y se cuenta así.
- El cálculo de la unión de las fuerzas, con sus límites.
- El cuarto término de la ecuación, el costo de usar un modelo equivocado, calculado para la misma genealogía.
- Cuatro predicciones registradas (PF1 a PF4) y una guía con hojas para probar la teoría con textos copiados a mano.
- Las 142 objeciones de cinco rondas, con respuesta. Tres fueron fatales y obligaron a rehacer la teoría.

## Descartado o reducido

- El techo por causa común de la versión anterior: solo valía en un caso. Ahora hay uno general.
- La regla Λ_física = 1 como regla general.
- El ejemplo «de 33 % a 99,998 %»: suponía una probabilidad de 1 sin decirlo.
- La línea del Logos como ecuación científica. Se conserva como expresión de fe.
- La unión de todas las fuerzas como resultado. Con las partículas conocidas no se juntan, y la gravedad sigue aparte.
- La frase «el corte no es limpio» como prueba de una vía oculta: bastan ritmos de cambio distintos para explicarlo.

## Pendiente

1. Repetir la prueba con otra genealogía conocida (PF1). No se hizo.
2. Hacer el experimento de las copias (PF2 y PF4). Hacen falta 21 personas y un ensayo previo; la guía está en `experimento/`. Las tres tradiciones artificiales publicadas exigen permiso de sus autores y no se abrieron.
3. Reunir veinte genealogías conocidas para PF3. Hoy hay una.
4. Revisión por especialistas humanos. Todos los críticos fueron agentes de IA. Las correcciones de la quinta ronda no se volvieron a atacar.
5. Leer más fuentes completas: solo 6 de 111 se leyeron enteras.
6. Explicar los 42 bits que ni el modelo corriente ni el costo cubren.
7. Codificación de Paley por dos personas.

Una nota anterior de esta lista decía que el límite «48 a. C.» del Gran Rollo de Isaías no tenía apoyo. Era un error: viene de Doudna (1998), con la calibración de 1997. Con la curva actual es 45 a. C.

## Abrir

Descarga la carpeta `web` completa y abre `index.html` con doble clic. Funciona sin internet, salvo los enlaces a las fuentes.

## Actualizar

1. Cambia la teoría, el inventario o `web/contenido.json` (textos, ecuaciones y fechas de la página).
2. `python verificacion_ecuacion_logos.py > salida.txt`
3. `python web/construir.py salida.txt`
4. `node web/probar.js`: compara la página con los cálculos de Python y con el inventario. Todo debe salir con ✔.

No subas `salida.txt`; bórralo al terminar.

## Publicar en GitHub Pages

Requiere la decisión del dueño, porque cualquiera podría verla.

1. Une la rama a `main`.
2. En GitHub, abre Settings, luego Pages, y elige «Deploy from a branch», rama `main`, carpeta `/ (root)`.
3. La página quedaría en `https://elmerantonio.github.io/Logos-Ecuacion-Unica/web/`.
4. Cambia `claude/teoria-unificadora` por `main` en la línea `REPO` de `web/construir.py` y vuelve a construir, para que los enlaces apunten a la rama definitiva.

## Comprobaciones hechas

- Verificador: 429 de 429 pruebas y 160 datos.
- Página: sin errores de consola en 21 vistas, en computadora, celular (375 px) y modo oscuro; buscador, filtros, simulaciones y teclado probados.
- Los cálculos en JavaScript coinciden con los de Python.
- Las direcciones de las 111 fuentes están bien escritas, pero la red de este entorno no permitió probarlas una por una al final. Un agente verificó las citas en la segunda etapa; dos quedaron sin verificar y su ficha lo dice.
