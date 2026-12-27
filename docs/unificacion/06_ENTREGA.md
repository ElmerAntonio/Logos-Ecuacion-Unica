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
| Cálculos | `unificacion/*.py` y sección BG de `verificacion_ecuacion_logos.py` |

## Incluido

- Las 57 investigaciones del repositorio, cada una con su nivel de evidencia y su enlace a los cálculos.
- La teoría de la huella: un balance de información demostrado y tres preguntas comunes para todas las áreas.
- Una prueba con datos reales, hecha con una genealogía de proteínas (Randall y otros, 2016). La predicción registrada falló y se cuenta así.
- El cálculo de la unión de las fuerzas, con sus límites.
- Las 118 objeciones de cuatro rondas, con respuesta. Tres fueron fatales y obligaron a rehacer la teoría.

## Descartado o reducido

- El techo por causa común de la versión anterior: solo valía en un caso. Ahora hay uno general.
- La regla Λ_física = 1 como regla general.
- El ejemplo «de 33 % a 99,998 %»: suponía una probabilidad de 1 sin decirlo.
- La línea del Logos como ecuación científica. Se conserva como expresión de fe.
- La unión de todas las fuerzas como resultado. Con las partículas conocidas no se juntan, y la gravedad sigue aparte.
- La frase «el corte no es limpio» como prueba de una vía oculta: bastan ritmos de cambio distintos para explicarlo.

## Pendiente

1. Repetir la prueba con otra genealogía conocida (predicción PF1).
2. Probar las tres preguntas en textos copiados a mano con original conocido (PF2). Hace falta permiso de los dueños de los datos.
3. Registrar PF1, PF2 y PF3 en una versión nueva de `predicciones_registradas.json`. No se hizo para no cambiar el registro sin decisión del dueño.
4. Revisión por especialistas humanos. Todos los críticos fueron agentes de IA. Las correcciones de la cuarta ronda no se volvieron a atacar.
5. Leer más fuentes completas: solo 5 de 111 se leyeron enteras.
6. Corregir en el verificador, sección de manuscritos: el límite «48 a. C.» del Gran Rollo de Isaías no tiene apoyo en la fuente leída, el intervalo del estudio Enoch termina en 160 y no en 100 a. C., y «copia de Daniel 9:25» debe decir «copia del libro».
7. Codificación de Paley por dos personas.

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

- Verificador: 425 de 425 pruebas y 159 datos.
- Página: sin errores de consola en 21 vistas, en computadora, celular (375 px) y modo oscuro; buscador, filtros, simulaciones y teclado probados.
- Los cálculos en JavaScript coinciden con los de Python.
- Las direcciones de las 111 fuentes están bien escritas, pero la red de este entorno no permitió probarlas una por una al final. Un agente verificó las citas en la segunda etapa; dos quedaron sin verificar y su ficha lo dice.
