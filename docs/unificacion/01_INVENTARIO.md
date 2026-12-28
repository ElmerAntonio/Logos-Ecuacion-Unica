# Inventario del repositorio

Etapa 1 de la teoría unificadora. Lo genera `unificacion/construir_inventario.py`; no se edita a mano.
El verificador da 429 pruebas correctas, 0 fallos y 160 datos citados, en 60 secciones.

«Demostrada» se refiere siempre al cálculo o a la deducción, nunca a que las premisas sean ciertas.

## Correspondencia entre niveles y etiquetas

| Nivel del estudio | Etiqueta |
|---|---|
| N1 demostrado | demostrada |
| N2 medido | respaldada; en debate si las mediciones no coinciden |
| N3 histórico | respaldada o en debate, según el acuerdo entre especialistas |
| N4 interpretación | en debate, hipótesis (tiene prueba que la decidiría) o especulación (hoy no la tiene) |
| N5 fe | creencia |
| Retirado por una prueba o una objeción | descartada |

## Física

| Id | Investigación | Resultado | Nivel | Etiqueta | Secciones | Archivos |
|---|---|---|---|---|---|---|
| F01 | Datos físicos y escalas, de Planck al universo observable | Constantes de CODATA, PDG y Planck 2018; 62 órdenes de magnitud entre la longitud de Planck y el universo observable. | N1-N2 | respaldada | A, B | `verificacion_ecuacion_logos.py` |
| F02 | Acción de la teoría central: dimensiones, signos y normalización | Los seis términos tienen dimensión 4; se corrigió el factor del término de fuerzas (−½ Tr F F). | N1 | demostrada | C, D, E | `verificacion_ecuacion_logos.py` |
| F03 | Integral de caminos, red de gauge U(1), Ising cuántico y g−2 | Los cálculos coinciden con los resultados exactos; g/2 del electrón coincide con lo medido en 12 cifras (con el α del rubidio). | N1-N2 | respaldada | Y | `verificacion_ecuacion_logos.py`, `cuantico/integral_caminos.c`, `cuantico/gauge_u1.c`, `cuantico/lanczos_ising.c` |
| F04 | La frontera experimental entre gravedad y mecánica cuántica | Ninguna medición ha mostrado aún que la gravedad sea cuántica. | N2-N4 | en debate | Z | `verificacion_ecuacion_logos.py`, `docs/tesis/FRONTERA.md` |
| F05 | La teoría central frente a fenómenos observados | Sombras de M87* y Sagitario A*, perihelio de Mercurio, desigualdad de Bell y límite de Eddington. | N1-N2 | respaldada | AM | `verificacion_ecuacion_logos.py` |
| F06 | L3: colapso gravitatorio de superposiciones | Predice 12 ms para una masa de 10⁻¹⁴ kg separada 250 µm (PR9). Es el modelo de Diósi y Penrose, no una idea propia. | N4 | hipótesis | AN, AO | `teoria/decoherencia_gravitacional.py`, `teoria/resultados_decoherencia.json` |
| F07 | El mapa de cada ámbito de la naturaleza con su ley | Una ley y un cálculo comprobado para cada ámbito, de las partículas al clima. | N1-N2 | respaldada | AX | `verificacion_ecuacion_logos.py`, `docs/tesis/MAPA.md` |
| F08 | Lo que las matemáticas permiten y nadie ha comprobado | Hawking, Unruh, agujeros de gusano, viaje al pasado, protón, cuerdas, computación cuántica. | N4 | especulación | BB | `verificacion_ecuacion_logos.py`, `docs/tesis/MAPA.md` |
| F09 | Cuerdas y dimensiones extra | Matemática sólida y ninguna detección; si hay una dimensión extra, su radio es menor de 30 micras. | N1-N4 | hipótesis | BE | `verificacion_ecuacion_logos.py`, `docs/tesis/DIMENSIONES.md`, `docs/figuras/dimensiones_extra.png` |
| F10 | Orden y número: hipótesis de gravedad cuántica | No supera su propia prueba: una pieza pide un grano de 0,60 longitudes de Planck y otra al menos 5,7. | N4 | hipótesis | BF | `docs/tesis/ORDEN_Y_NUMERO.md`, `teoria/orden_y_numero.py`, `teoria/union_gravedad.py`, `teoria/lambda_fluctuante.py`, `docs/rondas/ronda-9-orden-y-numero.md` |
| F11 | ¿Se unen las fuerzas? Electrodébil, gran unificación y gravedad | La unión electrodébil está comprobada. La gran unificación falla con las partículas conocidas: exige una fuerza fuerte de 0,074 y se mide 0,118. Con la gravedad no hay teoría completa. | N2-N4 | en debate | BG | `docs/unificacion/05_FUERZAS.md`, `unificacion/fuerzas.py`, `unificacion/resultados_fuerzas.json` |

## Cosmos

| Id | Investigación | Resultado | Nivel | Etiqueta | Secciones | Archivos |
|---|---|---|---|---|---|---|
| C01 | Energía oscura: datos de DESI y DES | DES Y6 con DESI DR2 y fondo cósmico da 3,0σ frente a Λ constante, por debajo de 5σ. | N2 | en debate | N, AU, AV | `verificacion_ecuacion_logos.py`, `docs/tesis/EVIDENCIA.md`, `teoria/datos/desi_gaussian_bao_ALL_GCcomb_mean.txt` |
| C02 | L1: energía oscura que despierta | Perdió su apoyo: la señal (α = 0,126) desaparece al añadir el fondo cósmico (α = 0,003 ± 0,04). PR8 decidirá con los datos finales de DESI. | N4 | hipótesis | AN, AO | `teoria/energia_oscura.py`, `teoria/energia_oscura_cmb.py`, `teoria/resultados_energia_oscura_cmb.json` |
| C03 | L2: la aceleración de las galaxias y cH₀/2π | Con 175 galaxias SPARC el valor coincide, pero no se demostró que sea universal. La coincidencia ya estaba publicada (Milgrom). | N4 | en debate | AN, AO, AQ, AS | `teoria/galaxias.py`, `teoria/galaxias_molestia.py`, `teoria/galaxias_pruebas.py`, `teoria/galaxias_sin_enanas.py`, `teoria/cortes_codex.py`, `teoria/datos/sparc` |
| C04 | Tensión de Hubble | 73,50 ± 0,81 frente a 67,4 ± 0,5: 6,4σ. | N2 | en debate | AU | `verificacion_ecuacion_logos.py`, `docs/tesis/COSMOS.md` |
| C05 | El cosmos calculado: Sol, planetas, cometas, estrellas y galaxias | Kepler, Stefan-Boltzmann, Wien, Chandrasekhar y zona habitable reproducen lo medido. | N1-N2 | respaldada | AW | `verificacion_ecuacion_logos.py`, `docs/tesis/COSMOS.md` |
| C06 | Simulación del sistema solar | Integración de hasta 2 millones de años; g₂ difiere un 1,9 % del valor publicado. | N1-N2 | respaldada | AD | `sim/sistema_solar.c`, `sim/validar_solar.py`, `sim/analisis_solar.json`, `sim/solar_2Ma.json` |
| C07 | Ajuste fino de Λ y dependencia de la medida | Cambiar la distribución previa cambia la fracción viable en 116 a 119 órdenes de magnitud: el número solo no prueba diseño. | N1-N4 | en debate | X, AD, AU | `sim/lambda_q.py`, `sim/lambda_q.json`, `docs/tesis/EVIDENCIA.md` |
| C08 | Entropía inicial y orden del universo | Entropía actual 10¹⁸ veces menor que la máxima; el número de Penrose depende de la medida elegida. | N2-N4 | en debate | X, AA | `verificacion_ecuacion_logos.py` |
| C09 | Vida fuera de la Tierra y ecuación de Drake | Ninguna detección confirmada; Drake va de 3 × 10⁻⁶ a 3 × 10⁵ civilizaciones según los supuestos. | N2-N4 | en debate | AW | `verificacion_ecuacion_logos.py`, `docs/tesis/COSMOS.md` |

## Matemática

| Id | Investigación | Resultado | Nivel | Etiqueta | Secciones | Archivos |
|---|---|---|---|---|---|---|
| M01 | La ecuación de la evidencia (Bayes con dependencias) | Es la regla de la cadena de la probabilidad, comprobada en 200 mundos al azar. No es nueva. | N1 | demostrada | AG, AH, BD | `docs/tesis/TESIS.md`, `robustez/ecuacion.py`, `docs/rondas/ronda-8-resistencia.md` |
| M02 | Intervalo por hipótesis no consideradas | Dejar 2/21 de previa a lo no considerado abre el resultado de 33 % a 99,998 %. | N1 | demostrada | BD | `robustez/ecuacion.py`, `docs/tesis/TESIS.md` |
| M03 | Cotas de dependencia entre evidencias | Cinco evidencias de factor 2 solo garantizan entre 0 y 1,11, no 32. | N1 | demostrada | BD | `robustez/ecuacion.py`, `robustez/red_extremos.py` |
| M04 | Techo por causa común | Los testimonios que pasan por una misma convicción no superan P(C\|T₁)/P(C\|N). | N1 | demostrada | BD | `robustez/ecuacion.py` |
| M05 | Red bayesiana de los testimonios | El mecanismo es correcto con números sintéticos; no calcula la resurrección. | N1 | demostrada | AI, AK | `red/red_resurreccion.py`, `red/red_estructurada.py`, `red/parametros.json`, `red/parametros_estructurada.json` |
| M06 | Corrección de dependencia de Kish | Se retiró: la dependencia puede subir o bajar el factor. | N1 | descartada | AG, AH | `docs/rondas/ronda-5.md` |
| M07 | Orden desde el caos: Kuramoto, Feigenbaum y Gray-Scott | El umbral K_c = 2γ aparece en la simulación; L4 es matemática conocida. | N1 | demostrada | AA, AD, AN, AO | `teoria/orden_desde_el_caos.py`, `teoria/resultados_orden.json`, `sim/gray_scott.c`, `sim/orden_desde_el_caos.png` |
| M08 | Lógica formal con Z3 y Lean | Comprueba que las conclusiones salen de las premisas, no que las premisas sean ciertas. | N1 | demostrada | S, AF, AL, AT | `verificacion_ecuacion_logos.py`, `lean/T0.lean`, `lean/Fuente.lean`, `lean/Pike.lean`, `lean/Daniel9.lean` |
| M09 | Resistencia del verificador a errores | De 120 números alterados un 5 %, 37 todavía pasan sin ser notados. | N2 | respaldada | BD | `robustez/mutantes.py`, `robustez/resultados_mutantes.json`, `robustez/resultados_mutantes_tras_reforzar.json` |

## Vida

| Id | Investigación | Resultado | Nivel | Etiqueta | Secciones | Archivos |
|---|---|---|---|---|---|---|
| V01 | Geometría de la vida y del sonido | Bronquios, árboles, girasol, panal, cóclea e intervalos musicales. Las «frecuencias que curan» no tienen respaldo. | N1-N2 | respaldada | BA | `verificacion_ecuacion_logos.py`, `docs/figuras/geometria_vida_sonido.png`, `docs/tesis/MAPA.md` |
| V02 | Energía, información y poblaciones | Kleiber, ADN como código y mapa logístico. El origen de la vida y la conciencia quedan sin explicar. | N1-N2 | respaldada | AX | `verificacion_ecuacion_logos.py`, `docs/tesis/MAPA.md` |
| V03 | El Niño: mecanismo y pronóstico | Correlación de 0,70 a seis meses con datos no usados en el ajuste. PR10: 54 % de La Niña en 2027. | N2-N4 | respaldada | AY, AZ | `teoria/el_nino.py`, `teoria/el_nino_datos.py`, `teoria/resultados_el_nino_datos.json`, `teoria/datos/enso` |
| V04 | Salud medida: adventistas y dieta vegetal | Riesgo de muerte 0,88 (0,80-0,97) en vegetarianos de AHS-2. Es asociación, no causa, ni prueba de inspiración. | N2 | respaldada | L, U, X, AU, AV, IN1 | `verificacion_ecuacion_logos.py`, `docs/tesis/EVIDENCIA.md`, `docs/tesis/E2b_expediente_fuentes.md` |
| V05 | Zonas azules | No se usa como prueba: la validación de edades se discute y la ventaja de Nicoya se pierde. | N3-N4 | en debate | AU, AV | `docs/tesis/EVIDENCIA.md`, `docs/tesis/E2b_expediente_fuentes.md` |

## Historia

| Id | Investigación | Resultado | Nivel | Etiqueta | Secciones | Archivos |
|---|---|---|---|---|---|---|
| H01 | El ancla histórica: Jesús de Nazaret | Seis hechos con al menos dos testimonios cada uno; un séptimo se retiró por ser interpretación. | N3 | respaldada | I, M, U | `verificacion_ecuacion_logos.py`, `docs/tesis/TESIS.md`, `docs/tesis/EVIDENCIA.md` |
| H02 | Fechas de la crucifixión con dos efemérides | 30 y 33 d. C. permiten un viernes; también otros años según el calendario y la regla de visibilidad. | N2-N3 | en debate | X, AB | `verificacion_ecuacion_logos.py` |
| H03 | Manuscritos de Isaías y Daniel | Los textos existían antes del siglo I. Ningún fragmento de Qumrán conserva Daniel 9:24-27. | N2-N3 | respaldada | J, K, V, W | `verificacion_ecuacion_logos.py`, `docs/tesis/EVIDENCIA.md` |
| H04 | Daniel 9: cálculo de las semanas | Factor calibrado de unos 5 frente al azar (de 1,04 a 181 según las previas). No está comparado con la lectura macabea. | N3-N4 | en debate | J, P, T, U, V, X, AE, AJ, AL, BD | `red/daniel9_continuo.py`, `red/daniel9_parametros.json`, `robustez/daniel9_control.py`, `lean/Daniel9.lean`, `docs/tesis/EVIDENCIA.md` |
| H05 | 1844, los 2300 días y los 1260 años | La aritmética es exacta; los siete eslabones son interpretación. Aceptar Daniel 9 no obliga a aceptar 1844. | N4 | creencia | J, P, Q, R, V, W, X | `verificacion_ecuacion_logos.py` |
| H06 | Resurrección: red de testimonios | Falta el dato que manda: con qué frecuencia surge esa convicción sin el hecho. No hay número. | N3-N5 | en debate | AI, AK, BD | `red/red_resurreccion.py`, `red/red_estructurada.py`, `red/LEEME.md`, `docs/tesis/TESIS.md` |
| H07 | Arqueología y cronología de Judá | Represa de Siloé (805-795 a. C.), Belsasar en los cilindros de Nabonido y un aviso de hallazgo falso que no se usa. | N2-N3 | respaldada | X, AU, AV | `verificacion_ecuacion_logos.py`, `docs/tesis/EVIDENCIA.md` |

## Fe y filosofía

| Id | Investigación | Resultado | Nivel | Etiqueta | Secciones | Archivos |
|---|---|---|---|---|---|---|
| T01 | Línea del Logos: 𝔏[⟨Ω\|e^(−iĤT)\|α⟩] | Notación de fe: «lo que la física describe ocurre dentro de la obra del Logos». No es física nueva ni entra como dato. | N5 | creencia | R, Z, AG | `docs/tesis/TESIS.md`, `docs/rondas/ronda-4.md`, `docs/rondas/ronda-5.md` |
| T02 | T0: Dios como fuente de todo | Es coherente en lógica formal; eso no prueba que sea verdadera. | N5 | creencia | AP, AR, AS, AT | `docs/tesis/T0_DIOS_FUENTE.md`, `lean/T0.lean`, `lean/Fuente.lean` |
| T03 | Presciencia y libertad | La atemporalidad sola no resuelve la objeción de Pike; hace falta otra premisa. | N1-N4 | en debate | AR, AS, AT, AU | `lean/Pike.lean`, `docs/tesis/T0_DIOS_FUENTE.md` |
| T04 | Redención: C(t) = P·[(1 − λ)Y + λK] | Expresa la gracia con notación matemática. λ no se mide. | N5 | creencia | F, AA | `verificacion_ecuacion_logos.py` |
| T05 | La prueba de los frutos | El contrapositivo de Mateo 7 es válido; el recíproco no. | N1-N5 | creencia | G | `verificacion_ecuacion_logos.py` |
| T06 | Ω y el sábado | Notación del cumplimiento final y del ciclo de siete días. | N5 | creencia | H | `verificacion_ecuacion_logos.py` |
| T07 | Elena G. de White frente a la ciencia | Aciertos y fallos con fecha; varios consejos circulaban antes entre reformadores de la salud. | N3-N5 | en debate | L, U, AC | `verificacion_ecuacion_logos.py`, `docs/tesis/E2b_expediente_fuentes.md`, `docs/tesis/EVIDENCIA.md` |
| T08 | Argumentos clásicos: kalam, Leibniz, diseño y moral | Las deducciones son válidas; las premisas se discuten. | N1-N4 | en debate | S, U, V | `verificacion_ecuacion_logos.py`, `docs/tesis/EVIDENCIA.md` |
| T09 | Concordancia bíblica y profecías | Los textos se citan por eslabón, con quién los defiende y quién objeta. | N4 | creencia | K, O, W | `verificacion_ecuacion_logos.py` |
| T10 | Propósito e imperfección | Del orden no se deduce propósito; quien lo afirme lo declara como axioma. | N1-N5 | creencia | AA | `verificacion_ecuacion_logos.py` |
| T11 | Auditoría de Paley | De 4 a 9 de 22 inferencias con puente oculto; PR7 apunta a fallar. Faltan dos personas que codifiquen. | N4 | hipótesis | BC | `docs/tesis/PALEY.md`, `paley/auditoria_paley.py`, `paley/codificacion_ia.json`, `paley/simulacion/RESULTADO.md`, `paley/simulacion/PROTOCOLO.md` |

## Método

| Id | Investigación | Resultado | Nivel | Etiqueta | Secciones | Archivos |
|---|---|---|---|---|---|---|
| X01 | Niveles de evidencia N1 a N5 | Clasificar cada afirmación. Su utilidad (H1) sigue por probar. | N1-N5 | hipótesis | AB, AS | `README.md`, `docs/tesis/TESIS.md`, `docs/NORMAS.md` |
| X02 | Tribunales y rondas de crítica | Nueve rondas con modelos de IA. Ningún especialista humano ha revisado el estudio. | N1-N4 | en debate | T, U, V, AB, AC, AE, AF, AH, AI, AL, AT | `docs/rondas/ronda-4.md`, `docs/rondas/ronda-5.md`, `docs/rondas/ronda-6-codex.md`, `docs/rondas/ronda-6-gemini.md`, `docs/rondas/ronda-6b-codex.md`, `docs/rondas/ronda-7-codex.md`, `docs/rondas/ronda-7-gemini.md`, `docs/rondas/ronda-8-resistencia.md`, `docs/rondas/ronda-9-orden-y-numero.md` |
| X03 | Predicciones registradas PR1 a PR12b | Catorce activas y una retirada, encadenadas con SHA-256. Un naturalista firmaría casi todas: no distinguen la fe. | N2-N4 | hipótesis | AD, AE, AF | `predicciones_registradas.json`, `herramientas/cadena_predicciones.py` |
| X04 | Prueba ciega P159 | Casos ocultos con respuestas selladas para comprobar implementaciones independientes. | N1 | hipótesis | AC | `P159/P159_especificacion.md`, `P159/casos_ocultos_entradas.json`, `P159/P159_respuestas_SELLADAS.json` |
| X05 | Teoría de la huella: cómo se conoce el pasado | Un balance de tres términos sobre lo que las huellas permiten saber. Una predicción propia falló; el modelo corriente de los biólogos explica la mayor parte. | N1-N4 | hipótesis | BG | `docs/unificacion/03_TEORIA.md`, `docs/unificacion/04_CRITICOS.md`, `unificacion/huella.py`, `unificacion/balance_bits.py`, `unificacion/modelo_corriente.py`, `unificacion/prueba_corte.py` |

## Páginas y resúmenes

- pagina/plantilla.html + construir_pagina.py: Página «La ecuación en marcha». Atrasada: muestra 185 pruebas y es del 14 de diciembre. La sección de pruebas se genera desde el verificador.
- https://claude.ai/artifact/PKt3QNNuxDsURBKYcWRqmv: Página privada del 19 de diciembre. Tiene redención, frutos, sábado, Isaías 53, Daniel 2 y 7 y los 1260 años, que no están en docs/.
- docs/ESENCIAL.md: Resumen de hallazgos del 26 de diciembre; es el más al día.
- docs/revision/PAQUETE_REVISION.md: Copia generada de otros documentos; no se edita a mano.

## Repetido

1. `docs/revision/PAQUETE_REVISION.md` reúne copias de otros documentos. Se genera con `herramientas/paquete_revision.py`.
2. Las carpetas compartidas `union/`, `cuerdas/` y `Moved chats/` del proyecto son copias anteriores; vale la versión del repositorio.
3. Daniel 9 se calcula en diez secciones del verificador (J, P, T, U, V, X, AE, AJ, AL, BD). La vigente es BD.
4. La lista de lo que la física no explica aparece en `MAPA.md` y `FRONTERA.md`.

## Contradictorio

1. Daniel 9 se llama «sustancial» (3,7) en la sección X, ≈ 2 en `TESIS.md` §5, 1,49 en AJ y ≈ 5,0 en BD. Vigente: ≈ 5,0 frente al azar, de 1,04 a 181 según las previas.
2. La sección AR dice que la eternidad resuelve la objeción de Pike. `lean/Pike.lean` y `T0_DIOS_FUENTE.md` demuestran que la atemporalidad sola no basta.
3. La sección AR usa «todo lo material envejece», premisa que la sección AT declara falsa.
4. La sección P dice que rechazar 1844 «obliga a usar dos reglas distintas». La sección V muestra que hay dos pasos más que se pueden rechazar sin incoherencia.
5. La sección X llama a Λ «el valor más ajustado de la física». La simulación (Λ, Q) muestra que esa frase depende de la distribución previa.
6. L2 «falla» en AN y AO, pero es «no concluyente» en AQ. Vigente: no concluyente.
7. PR9 (L3) y PR12a (orden y número) predicen lo contrario. Es deliberado: son hipótesis rivales.
8. La sección M trabaja con siete hechos y la U retira el séptimo. Vigentes: seis.
9. La corrección de Kish aparece como correcta en AG y como retirada en AH.

## Incompleto o atrasado

1. `TESIS.md` §5 dice 240 pruebas y 80 datos, y `docs/NORMAS.md` 201 de 201. Lo medido hoy es 416 de 416 y 155 datos.
2. La condición de fallo de PR9 solo cubre R₀ menor de unos 3 µm; el texto de L3 habla de 0,1 mm.
3. Falta P(convicción temprana | sin resurrección): sin ese dato no hay resultado numérico para la resurrección.
4. Daniel 9 no está comparado con la lectura macabea usando la misma regla.
5. PR7 (Paley) espera la codificación de dos personas.
6. Redención, frutos, sábado, Isaías 53, Daniel 2 y 7 y los 1260 años están en el verificador, pero no en `docs/`.
7. Casi sin tocar: origen de la vida, conciencia, evolución y Génesis, mal y sufrimiento, ocultamiento de Dios, Trinidad y segunda venida.
8. Muchas pruebas de AP y AR son consecuencia directa de las definiciones: muestran coherencia, no hallazgos.

## Sin fuente leída

1. Marcadas con † o citadas a través de otro autor: Carroll 2005, Gough 2026, Halvorson, Licon, Ikeda y Jefferys, Casey 1991, Ulrich, Holbrook, Cottrell, Schupbach, Earman §18, Athas y las páginas exactas de Collins.
2. Basadas en prensa: energía oscura como efecto de la QCD, y parte de los datos de las cohortes de Harvard.
3. Ningún físico, historiador ni teólogo ha revisado el trabajo.

## Lista de archivos

399 archivos en git al hacer el inventario, por carpeta.

- `./` (21): .editorconfig, .gitattributes, .gitignore, AGENTS.md, CHANGELOG.md, CITATION.cff, CLAUDE.md, CONTRIBUIR.md, FLUJO_DE_TRABAJO.md, LICENCIA_DOCUMENTOS.md, LICENSE, PENDIENTES.md, README.md, SECURITY.md, construir_pagina.py, lakefile.lean, lean-toolchain, predicciones_registradas.json, requirements-dev.txt, requirements.txt, verificacion_ecuacion_logos.py
- `.github/` (3): CODEOWNERS, dependabot.yml, pull_request_template.md
- `.github/ISSUE_TEMPLATE/` (1): objecion.md
- `.github/workflows/` (5): claude.yml, codeql.yml, lean.yml, revision-dependencias.yml, verificar.yml
- `P159/` (3): P159_especificacion.md, P159_respuestas_SELLADAS.json, casos_ocultos_entradas.json
- `cuantico/` (11): ed.json, gauge_u1.c, ho_0125.json, ho_025.json, ho_05.json, integral_caminos.c, lanczos_ising.c, u1_1.json, u1_2.json, u1_4.json, u1_8.json
- `docs/` (5): AGENTES.md, CONECTORES.md, ESENCIAL.md, NORMAS.md, SEGURIDAD.md
- `docs/articulos/` (1): README.md
- `docs/articulos/01-marco/` (2): abstract_en.md, bibliografia.md
- `docs/figuras/` (2): dimensiones_extra.png, geometria_vida_sonido.png
- `docs/revision/` (1): PAQUETE_REVISION.md
- `docs/rondas/` (9): ronda-4.md, ronda-5.md, ronda-6-codex.md, ronda-6-gemini.md, ronda-6b-codex.md, ronda-7-codex.md, ronda-7-gemini.md, ronda-8-resistencia.md, ronda-9-orden-y-numero.md
- `docs/tesis/` (10): COSMOS.md, DIMENSIONES.md, E2b_expediente_fuentes.md, EVIDENCIA.md, FRONTERA.md, MAPA.md, ORDEN_Y_NUMERO.md, PALEY.md, T0_DIOS_FUENTE.md, TESIS.md
- `experimento/` (4): arbol.csv, hojas.html, hojas.pdf, original.txt
- `graphify-out/` (10): .graphify_build_state.json, .graphify_labels.json, .graphify_labels.json.sig, .graphify_labels.pending.json, .graphify_partition_cache.json, .graphify_root, GRAPH_REPORT.md, graph.html, graph.json, manifest.json
- `graphify-out/2026-12-21/` (4): .graphify_labels.json, GRAPH_REPORT.md, graph.json, manifest.json
- `graphify-out/2026-12-22/` (4): .graphify_labels.json, GRAPH_REPORT.md, graph.json, manifest.json
- `graphify-out/2026-12-25/` (4): .graphify_labels.json, GRAPH_REPORT.md, graph.json, manifest.json
- `graphify-out/2026-12-26/` (4): .graphify_labels.json, GRAPH_REPORT.md, graph.json, manifest.json
- `herramientas/` (5): cadena_predicciones.py, comprobar_codificacion.py, generar_sbom.py, paquete_revision.py, revisar_seguridad.py
- `lean/` (4): Daniel9.lean, Fuente.lean, Pike.lean, T0.lean
- `pagina/` (1): plantilla.html
- `paley/` (4): LEEME.md, auditoria_paley.py, codificacion_ia.json, plantilla_codificador.csv
- `paley/simulacion/` (7): PROTOCOLO.md, RESULTADO.md, analizar.py, citas_no_halladas.json, instrucciones.md, instrucciones_busqueda.md, perfiles.json
- `paley/simulacion/respuestas/` (9): biologia.json, buscador_1.json, buscador_2.json, control.json, control_otro_modelo.json, escepticismo.json, historia.json, logica.json, teologia_natural.json
- `red/` (8): LEEME.md, LEEME_estructurada.md, daniel9_continuo.py, daniel9_parametros.json, parametros.json, parametros_estructurada.json, red_estructurada.py, red_resurreccion.py
- `robustez/` (6): daniel9_control.py, ecuacion.py, mutantes.py, red_extremos.py, resultados_mutantes.json, resultados_mutantes_tras_reforzar.json
- `sim/` (21): LEEME.md, analisis_solar.json, conv_dt025.json, conv_dt05.json, conv_dt10.json, conv_pert.json, convergencia.json, convergencia_metodos.json, gray_scott.c, gray_scott.json, ini.txt, lambda_crecimiento.json, lambda_q.json, lambda_q.py, orden_desde_el_caos.png, sistema_solar.c, solar_100.json, solar_1Ma.json, solar_2Ma.json, solar_2ka.json, validar_solar.py
- `teoria/` (32): LEEME.md, cortes_codex.py, decoherencia_gravitacional.py, el_nino.py, el_nino_datos.py, energia_oscura.py, energia_oscura_cmb.py, galaxias.py, galaxias_molestia.py, galaxias_pruebas.py, galaxias_sin_enanas.py, lambda_fluctuante.py, obtener_datos.sh, orden_desde_el_caos.py, orden_y_numero.py, pruebas_extra.py, resultados_cortes_codex.json, resultados_decoherencia.json, resultados_el_nino.json, resultados_el_nino_datos.json, resultados_energia_oscura.json, resultados_energia_oscura_cmb.json, resultados_galaxias.json, resultados_galaxias_molestia.json, resultados_galaxias_pruebas.json, resultados_galaxias_sin_enanas.json, resultados_lambda_fluctuante.json, resultados_orden.json, resultados_orden_y_numero.json, resultados_pruebas_extra.json, resultados_union_gravedad.json, union_gravedad.py
- `teoria/datos/` (2): desi_gaussian_bao_ALL_GCcomb_cov.txt, desi_gaussian_bao_ALL_GCcomb_mean.txt
- `teoria/datos/enso/` (3): nino-weekly.csv, seasons.csv, wwv.dat
- `teoria/datos/sparc/` (175): CamB_rotmod.dat … UGCA444_rotmod.dat
- `web/` (7): app.js, calculos.js, construir.py, contenido.json, estilo.css, index.html, probar.js
- `web/datos/` (6): base.js, criticas.js, documentos.js, fuentes.js, nucleo.js, registro.js
- `web/fuentes/` (3): alegreya-sans-cursiva.woff2, alegreya-sans-negra.woff2, alegreya-sans-normal.woff2
- `web/img/` (2): hubble-xdf-franja.webp, icono.svg
