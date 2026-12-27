"""Construye el inventario del repositorio: unificacion/inventario.json y docs/unificacion/01_INVENTARIO.md.

Cada investigación lleva: id | área | título | secciones del verificador | rutas | nivel N | etiqueta | resultado.
El programa comprueba que toda ruta exista y que ninguna sección del verificador quede sin asignar.
Uso: python verificacion_ecuacion_logos.py > salida.txt && python unificacion/construir_inventario.py salida.txt
"""
import json, pathlib, re, subprocess, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
V = "verificacion_ecuacion_logos.py"
ETIQUETAS = ["demostrada", "respaldada", "en debate", "hipótesis", "especulación", "creencia", "descartada"]

I = """
F01|fisica|Datos físicos y escalas, de Planck al universo observable|A B|VER|N1-N2|respaldada|Constantes de CODATA, PDG y Planck 2018; 62 órdenes de magnitud entre la longitud de Planck y el universo observable.
F02|fisica|Acción de la teoría central: dimensiones, signos y normalización|C D E|VER|N1|demostrada|Los seis términos tienen dimensión 4; se corrigió el factor del término de fuerzas (−½ Tr F F).
F03|fisica|Integral de caminos, red de gauge U(1), Ising cuántico y g−2|Y|VER cuantico/integral_caminos.c cuantico/gauge_u1.c cuantico/lanczos_ising.c|N1-N2|respaldada|Los cálculos coinciden con los resultados exactos; g/2 del electrón coincide con lo medido en 12 cifras (con el α del rubidio).
F04|fisica|La frontera experimental entre gravedad y mecánica cuántica|Z|VER docs/tesis/FRONTERA.md|N2-N4|en debate|Ninguna medición ha mostrado aún que la gravedad sea cuántica.
F05|fisica|La teoría central frente a fenómenos observados|AM|VER|N1-N2|respaldada|Sombras de M87* y Sagitario A*, perihelio de Mercurio, desigualdad de Bell y límite de Eddington.
F06|fisica|L3: colapso gravitatorio de superposiciones|AN AO|teoria/decoherencia_gravitacional.py teoria/resultados_decoherencia.json|N4|hipótesis|Predice 12 ms para una masa de 10⁻¹⁴ kg separada 250 µm (PR9). Es el modelo de Diósi y Penrose, no una idea propia.
F07|fisica|El mapa de cada ámbito de la naturaleza con su ley|AX|VER docs/tesis/MAPA.md|N1-N2|respaldada|Una ley y un cálculo comprobado para cada ámbito, de las partículas al clima.
F08|fisica|Lo que las matemáticas permiten y nadie ha comprobado|BB|VER docs/tesis/MAPA.md|N4|especulación|Hawking, Unruh, agujeros de gusano, viaje al pasado, protón, cuerdas, computación cuántica.
F09|fisica|Cuerdas y dimensiones extra|BE|VER docs/tesis/DIMENSIONES.md docs/figuras/dimensiones_extra.png|N1-N4|hipótesis|Matemática sólida y ninguna detección; si hay una dimensión extra, su radio es menor de 30 micras.
F10|fisica|Orden y número: hipótesis de gravedad cuántica|BF|docs/tesis/ORDEN_Y_NUMERO.md teoria/orden_y_numero.py teoria/union_gravedad.py teoria/lambda_fluctuante.py docs/rondas/ronda-9-orden-y-numero.md|N4|hipótesis|No supera su propia prueba: una pieza pide un grano de 0,60 longitudes de Planck y otra al menos 5,7.
F11|fisica|¿Se unen las fuerzas? Electrodébil, gran unificación y gravedad|BG|docs/unificacion/05_FUERZAS.md unificacion/fuerzas.py unificacion/resultados_fuerzas.json|N2-N4|en debate|La unión electrodébil está comprobada. La gran unificación falla con las partículas conocidas: exige una fuerza fuerte de 0,074 y se mide 0,118. Con la gravedad no hay teoría completa.
C01|cosmos|Energía oscura: datos de DESI y DES|N AU AV|VER docs/tesis/EVIDENCIA.md teoria/datos/desi_gaussian_bao_ALL_GCcomb_mean.txt|N2|en debate|DES Y6 con DESI DR2 y fondo cósmico da 3,0σ frente a Λ constante, por debajo de 5σ.
C02|cosmos|L1: energía oscura que despierta|AN AO|teoria/energia_oscura.py teoria/energia_oscura_cmb.py teoria/resultados_energia_oscura_cmb.json|N4|hipótesis|Perdió su apoyo: la señal (α = 0,126) desaparece al añadir el fondo cósmico (α = 0,003 ± 0,04). PR8 decidirá con los datos finales de DESI.
C03|cosmos|L2: la aceleración de las galaxias y cH₀/2π|AN AO AQ AS|teoria/galaxias.py teoria/galaxias_molestia.py teoria/galaxias_pruebas.py teoria/galaxias_sin_enanas.py teoria/cortes_codex.py teoria/datos/sparc|N4|en debate|Con 175 galaxias SPARC el valor coincide, pero no se demostró que sea universal. La coincidencia ya estaba publicada (Milgrom).
C04|cosmos|Tensión de Hubble|AU|VER docs/tesis/COSMOS.md|N2|en debate|73,50 ± 0,81 frente a 67,4 ± 0,5: 6,4σ.
C05|cosmos|El cosmos calculado: Sol, planetas, cometas, estrellas y galaxias|AW|VER docs/tesis/COSMOS.md|N1-N2|respaldada|Kepler, Stefan-Boltzmann, Wien, Chandrasekhar y zona habitable reproducen lo medido.
C06|cosmos|Simulación del sistema solar|AD|sim/sistema_solar.c sim/validar_solar.py sim/analisis_solar.json sim/solar_2Ma.json|N1-N2|respaldada|Integración de hasta 2 millones de años; g₂ difiere un 1,9 % del valor publicado.
C07|cosmos|Ajuste fino de Λ y dependencia de la medida|X AD AU|sim/lambda_q.py sim/lambda_q.json docs/tesis/EVIDENCIA.md|N1-N4|en debate|Cambiar la distribución previa cambia la fracción viable en 116 a 119 órdenes de magnitud: el número solo no prueba diseño.
C08|cosmos|Entropía inicial y orden del universo|X AA|VER|N2-N4|en debate|Entropía actual 10¹⁸ veces menor que la máxima; el número de Penrose depende de la medida elegida.
C09|cosmos|Vida fuera de la Tierra y ecuación de Drake|AW|VER docs/tesis/COSMOS.md|N2-N4|en debate|Ninguna detección confirmada; Drake va de 3 × 10⁻⁶ a 3 × 10⁵ civilizaciones según los supuestos.
M01|matematica|La ecuación de la evidencia (Bayes con dependencias)|AG AH BD|docs/tesis/TESIS.md robustez/ecuacion.py docs/rondas/ronda-8-resistencia.md|N1|demostrada|Es la regla de la cadena de la probabilidad, comprobada en 200 mundos al azar. No es nueva.
M02|matematica|Intervalo por hipótesis no consideradas|BD|robustez/ecuacion.py docs/tesis/TESIS.md|N1|demostrada|Dejar 2/21 de previa a lo no considerado abre el resultado de 33 % a 99,998 %.
M03|matematica|Cotas de dependencia entre evidencias|BD|robustez/ecuacion.py robustez/red_extremos.py|N1|demostrada|Cinco evidencias de factor 2 solo garantizan entre 0 y 1,11, no 32.
M04|matematica|Techo por causa común|BD|robustez/ecuacion.py|N1|demostrada|Los testimonios que pasan por una misma convicción no superan P(C|T₁)/P(C|N).
M05|matematica|Red bayesiana de los testimonios|AI AK|red/red_resurreccion.py red/red_estructurada.py red/parametros.json red/parametros_estructurada.json|N1|demostrada|El mecanismo es correcto con números sintéticos; no calcula la resurrección.
M06|matematica|Corrección de dependencia de Kish|AG AH|docs/rondas/ronda-5.md|N1|descartada|Se retiró: la dependencia puede subir o bajar el factor.
M07|matematica|Orden desde el caos: Kuramoto, Feigenbaum y Gray-Scott|AA AD AN AO|teoria/orden_desde_el_caos.py teoria/resultados_orden.json sim/gray_scott.c sim/orden_desde_el_caos.png|N1|demostrada|El umbral K_c = 2γ aparece en la simulación; L4 es matemática conocida.
M08|matematica|Lógica formal con Z3 y Lean|S AF AL AT|VER lean/T0.lean lean/Fuente.lean lean/Pike.lean lean/Daniel9.lean|N1|demostrada|Comprueba que las conclusiones salen de las premisas, no que las premisas sean ciertas.
M09|matematica|Resistencia del verificador a errores|BD|robustez/mutantes.py robustez/resultados_mutantes.json robustez/resultados_mutantes_tras_reforzar.json|N2|respaldada|De 120 números alterados un 5 %, 37 todavía pasan sin ser notados.
V01|vida|Geometría de la vida y del sonido|BA|VER docs/figuras/geometria_vida_sonido.png docs/tesis/MAPA.md|N1-N2|respaldada|Bronquios, árboles, girasol, panal, cóclea e intervalos musicales. Las «frecuencias que curan» no tienen respaldo.
V02|vida|Energía, información y poblaciones|AX|VER docs/tesis/MAPA.md|N1-N2|respaldada|Kleiber, ADN como código y mapa logístico. El origen de la vida y la conciencia quedan sin explicar.
V03|vida|El Niño: mecanismo y pronóstico|AY AZ|teoria/el_nino.py teoria/el_nino_datos.py teoria/resultados_el_nino_datos.json teoria/datos/enso|N2-N4|respaldada|Correlación de 0,70 a seis meses con datos no usados en el ajuste. PR10: 54 % de La Niña en 2027.
V04|vida|Salud medida: adventistas y dieta vegetal|L U X AU AV IN1|VER docs/tesis/EVIDENCIA.md docs/tesis/E2b_expediente_fuentes.md|N2|respaldada|Riesgo de muerte 0,88 (0,80-0,97) en vegetarianos de AHS-2. Es asociación, no causa, ni prueba de inspiración.
V05|vida|Zonas azules|AU AV|docs/tesis/EVIDENCIA.md docs/tesis/E2b_expediente_fuentes.md|N3-N4|en debate|No se usa como prueba: la validación de edades se discute y la ventaja de Nicoya se pierde.
H01|historia|El ancla histórica: Jesús de Nazaret|I M U|VER docs/tesis/TESIS.md docs/tesis/EVIDENCIA.md|N3|respaldada|Seis hechos con al menos dos testimonios cada uno; un séptimo se retiró por ser interpretación.
H02|historia|Fechas de la crucifixión con dos efemérides|X AB|VER|N2-N3|en debate|30 y 33 d. C. permiten un viernes; también otros años según el calendario y la regla de visibilidad.
H03|historia|Manuscritos de Isaías y Daniel|J K V W|VER docs/tesis/EVIDENCIA.md|N2-N3|respaldada|Los textos existían antes del siglo I. Ningún fragmento de Qumrán conserva Daniel 9:24-27.
H04|historia|Daniel 9: cálculo de las semanas|J P T U V X AE AJ AL BD|red/daniel9_continuo.py red/daniel9_parametros.json robustez/daniel9_control.py lean/Daniel9.lean docs/tesis/EVIDENCIA.md|N3-N4|en debate|Factor calibrado de unos 5 frente al azar (de 1,04 a 181 según las previas). No está comparado con la lectura macabea.
H05|historia|1844, los 2300 días y los 1260 años|J P Q R V W X|VER|N4|creencia|La aritmética es exacta; los siete eslabones son interpretación. Aceptar Daniel 9 no obliga a aceptar 1844.
H06|historia|Resurrección: red de testimonios|AI AK BD|red/red_resurreccion.py red/red_estructurada.py red/LEEME.md docs/tesis/TESIS.md|N3-N5|en debate|Falta el dato que manda: con qué frecuencia surge esa convicción sin el hecho. No hay número.
H07|historia|Arqueología y cronología de Judá|X AU AV|VER docs/tesis/EVIDENCIA.md|N2-N3|respaldada|Represa de Siloé (805-795 a. C.), Belsasar en los cilindros de Nabonido y un aviso de hallazgo falso que no se usa.
T01|fe|Línea del Logos: 𝔏[⟨Ω|e^(−iĤT)|α⟩]|R Z AG|docs/tesis/TESIS.md docs/rondas/ronda-4.md docs/rondas/ronda-5.md|N5|creencia|Notación de fe: «lo que la física describe ocurre dentro de la obra del Logos». No es física nueva ni entra como dato.
T02|fe|T0: Dios como fuente de todo|AP AR AS AT|docs/tesis/T0_DIOS_FUENTE.md lean/T0.lean lean/Fuente.lean|N5|creencia|Es coherente en lógica formal; eso no prueba que sea verdadera.
T03|fe|Presciencia y libertad|AR AS AT AU|lean/Pike.lean docs/tesis/T0_DIOS_FUENTE.md|N1-N4|en debate|La atemporalidad sola no resuelve la objeción de Pike; hace falta otra premisa.
T04|fe|Redención: C(t) = P·[(1 − λ)Y + λK]|F AA|VER|N5|creencia|Expresa la gracia con notación matemática. λ no se mide.
T05|fe|La prueba de los frutos|G|VER|N1-N5|creencia|El contrapositivo de Mateo 7 es válido; el recíproco no.
T06|fe|Ω y el sábado|H|VER|N5|creencia|Notación del cumplimiento final y del ciclo de siete días.
T07|fe|Elena G. de White frente a la ciencia|L U AC|VER docs/tesis/E2b_expediente_fuentes.md docs/tesis/EVIDENCIA.md|N3-N5|en debate|Aciertos y fallos con fecha; varios consejos circulaban antes entre reformadores de la salud.
T08|fe|Argumentos clásicos: kalam, Leibniz, diseño y moral|S U V|VER docs/tesis/EVIDENCIA.md|N1-N4|en debate|Las deducciones son válidas; las premisas se discuten.
T09|fe|Concordancia bíblica y profecías|K O W|VER|N4|creencia|Los textos se citan por eslabón, con quién los defiende y quién objeta.
T10|fe|Propósito e imperfección|AA|VER|N1-N5|creencia|Del orden no se deduce propósito; quien lo afirme lo declara como axioma.
T11|fe|Auditoría de Paley|BC|docs/tesis/PALEY.md paley/auditoria_paley.py paley/codificacion_ia.json paley/simulacion/RESULTADO.md paley/simulacion/PROTOCOLO.md|N4|hipótesis|De 4 a 9 de 22 inferencias con puente oculto; PR7 apunta a fallar. Faltan dos personas que codifiquen.
X01|metodo|Niveles de evidencia N1 a N5|AB AS|README.md docs/tesis/TESIS.md docs/NORMAS.md|N1-N5|hipótesis|Clasificar cada afirmación. Su utilidad (H1) sigue por probar.
X02|metodo|Tribunales y rondas de crítica|T U V AB AC AE AF AH AI AL AT|docs/rondas/ronda-4.md docs/rondas/ronda-5.md docs/rondas/ronda-6-codex.md docs/rondas/ronda-6-gemini.md docs/rondas/ronda-6b-codex.md docs/rondas/ronda-7-codex.md docs/rondas/ronda-7-gemini.md docs/rondas/ronda-8-resistencia.md docs/rondas/ronda-9-orden-y-numero.md|N1-N4|en debate|Nueve rondas con modelos de IA. Ningún especialista humano ha revisado el estudio.
X03|metodo|Predicciones registradas PR1 a PR12b|AD AE AF|predicciones_registradas.json herramientas/cadena_predicciones.py|N2-N4|hipótesis|Catorce activas y una retirada, encadenadas con SHA-256. Un naturalista firmaría casi todas: no distinguen la fe.
X04|metodo|Prueba ciega P159|AC|P159/P159_especificacion.md P159/casos_ocultos_entradas.json P159/P159_respuestas_SELLADAS.json|N1|hipótesis|Casos ocultos con respuestas selladas para comprobar implementaciones independientes.
X05|metodo|Teoría de la huella: cómo se conoce el pasado|BG|docs/unificacion/03_TEORIA.md docs/unificacion/04_CRITICOS.md unificacion/huella.py unificacion/balance_bits.py unificacion/modelo_corriente.py unificacion/prueba_corte.py|N1-N4|hipótesis|Un balance de tres términos sobre lo que las huellas permiten saber. Una predicción propia falló; el modelo corriente de los biólogos explica la mayor parte.
""".strip().splitlines()

PAGINAS = [
    ("pagina/plantilla.html + construir_pagina.py", "Página «La ecuación en marcha». Atrasada: muestra 185 pruebas y es del 14 de diciembre. La sección de pruebas se genera desde el verificador."),
    ("https://claude.ai/artifact/PKt3QNNuxDsURBKYcWRqmv", "Página privada del 19 de diciembre. Tiene redención, frutos, sábado, Isaías 53, Daniel 2 y 7 y los 1260 años, que no están en docs/."),
    ("docs/ESENCIAL.md", "Resumen de hallazgos del 26 de diciembre; es el más al día."),
    ("docs/revision/PAQUETE_REVISION.md", "Copia generada de otros documentos; no se edita a mano."),
]

PROBLEMAS = {
"Repetido": [
    "`docs/revision/PAQUETE_REVISION.md` reúne copias de otros documentos. Se genera con `herramientas/paquete_revision.py`.",
    "Las carpetas compartidas `union/`, `cuerdas/` y `Moved chats/` del proyecto son copias anteriores; vale la versión del repositorio.",
    "Daniel 9 se calcula en diez secciones del verificador (J, P, T, U, V, X, AE, AJ, AL, BD). La vigente es BD.",
    "La lista de lo que la física no explica aparece en `MAPA.md` y `FRONTERA.md`.",
],
"Contradictorio": [
    "Daniel 9 se llama «sustancial» (3,7) en la sección X, ≈ 2 en `TESIS.md` §5, 1,49 en AJ y ≈ 5,0 en BD. Vigente: ≈ 5,0 frente al azar, de 1,04 a 181 según las previas.",
    "La sección AR dice que la eternidad resuelve la objeción de Pike. `lean/Pike.lean` y `T0_DIOS_FUENTE.md` demuestran que la atemporalidad sola no basta.",
    "La sección AR usa «todo lo material envejece», premisa que la sección AT declara falsa.",
    "La sección P dice que rechazar 1844 «obliga a usar dos reglas distintas». La sección V muestra que hay dos pasos más que se pueden rechazar sin incoherencia.",
    "La sección X llama a Λ «el valor más ajustado de la física». La simulación (Λ, Q) muestra que esa frase depende de la distribución previa.",
    "L2 «falla» en AN y AO, pero es «no concluyente» en AQ. Vigente: no concluyente.",
    "PR9 (L3) y PR12a (orden y número) predicen lo contrario. Es deliberado: son hipótesis rivales.",
    "La sección M trabaja con siete hechos y la U retira el séptimo. Vigentes: seis.",
    "La corrección de Kish aparece como correcta en AG y como retirada en AH.",
],
"Incompleto o atrasado": [
    "`TESIS.md` §5 dice 240 pruebas y 80 datos, y `docs/NORMAS.md` 201 de 201. Lo medido hoy es 416 de 416 y 155 datos.",
    "La condición de fallo de PR9 solo cubre R₀ menor de unos 3 µm; el texto de L3 habla de 0,1 mm.",
    "Falta P(convicción temprana | sin resurrección): sin ese dato no hay resultado numérico para la resurrección.",
    "Daniel 9 no está comparado con la lectura macabea usando la misma regla.",
    "PR7 (Paley) espera la codificación de dos personas.",
    "Redención, frutos, sábado, Isaías 53, Daniel 2 y 7 y los 1260 años están en el verificador, pero no en `docs/`.",
    "Casi sin tocar: origen de la vida, conciencia, evolución y Génesis, mal y sufrimiento, ocultamiento de Dios, Trinidad y segunda venida.",
    "Muchas pruebas de AP y AR son consecuencia directa de las definiciones: muestran coherencia, no hallazgos.",
],
"Sin fuente leída": [
    "Marcadas con † o citadas a través de otro autor: Carroll 2005, Gough 2026, Halvorson, Licon, Ikeda y Jefferys, Casey 1991, Ulrich, Holbrook, Cottrell, Schupbach, Earman §18, Athas y las páginas exactas de Collins.",
    "Basadas en prensa: energía oscura como efecto de la QCD, y parte de los datos de las cohortes de Harvard.",
    "Ningún físico, historiador ni teólogo ha revisado el trabajo.",
],
}

NOMBRES = {"fisica": "Física", "cosmos": "Cosmos", "matematica": "Matemática", "vida": "Vida", "historia": "Historia",
           "fe": "Fe y filosofía", "metodo": "Método"}


def leer_salida(ruta):
    """Devuelve las secciones del verificador: [{id, titulo, pruebas, datos, fallos}]."""
    secciones = []
    for linea in pathlib.Path(ruta).read_text(encoding="utf-8").splitlines():
        cab = re.match(r"=== (\w+)\. (.*) ===", linea)
        if cab:
            secciones.append({"id": cab[1], "titulo": cab[2], "pruebas": 0, "datos": 0, "fallos": 0})
        elif secciones and linea[:1] in "✔•✘":
            clave = {"✔": "pruebas", "•": "datos", "✘": "fallos"}.get(linea[:1])
            if clave:
                secciones[-1][clave] += 1
    return secciones


def main():
    secciones = leer_salida(sys.argv[1])
    ids = {s["id"] for s in secciones}
    inv, errores = [], []
    for fila in I:
        # El título de T01 y el resultado de M04 llevan «|» dentro: se separa por posición conocida.
        fila = fila.replace("⟨Ω|e^(−iĤT)|α⟩", "⟨Ω¦e^(−iĤT)¦α⟩").replace("P(C|T₁)/P(C|N)", "P(C¦T₁)/P(C¦N)")
        c = [x.replace("¦", "|") for x in fila.split("|")]
        if len(c) != 8:
            errores.append(f"fila mal formada: {fila[:60]}")
            continue
        rutas = [V if r == "VER" else r for r in c[4].split()]
        errores += [f"{c[0]}: no existe {r}" for r in rutas if not (RAIZ / r).exists()]
        errores += [f"{c[0]}: sección {s} inexistente" for s in c[3].split() if s not in ids]
        if c[6] not in ETIQUETAS:
            errores.append(f"{c[0]}: etiqueta {c[6]}")
        inv.append(dict(id=c[0], area=c[1], titulo=c[2], secciones=c[3].split(), rutas=rutas, nivel=c[5], etiqueta=c[6], resultado=c[7]))
    sin_asignar = ids - {s for x in inv for s in x["secciones"]}
    if sin_asignar:
        errores.append(f"secciones sin asignar: {sorted(sin_asignar)}")
    if errores:
        sys.exit("\n".join(errores))
    total = {k: sum(s[k] for s in secciones) for k in ("pruebas", "datos", "fallos")}
    (RAIZ / "unificacion/inventario.json").write_text(json.dumps(
        dict(total=total, areas=NOMBRES, etiquetas=ETIQUETAS, investigaciones=inv, secciones=secciones, problemas=PROBLEMAS),
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    archivos = subprocess.run(["git", "ls-files"], cwd=RAIZ, capture_output=True, text=True).stdout.split()
    archivos = [a for a in archivos if not a.startswith(("unificacion/", "docs/unificacion/"))]
    m = ["# Inventario del repositorio", "",
         "Etapa 1 de la teoría unificadora. Lo genera `unificacion/construir_inventario.py`; no se edita a mano.",
         f"El verificador da {total['pruebas']} pruebas correctas, {total['fallos']} fallos y {total['datos']} datos citados, en {len(secciones)} secciones.", "",
         "«Demostrada» se refiere siempre al cálculo o a la deducción, nunca a que las premisas sean ciertas.", ""]
    m += ["## Correspondencia entre niveles y etiquetas", "", "| Nivel del estudio | Etiqueta |", "|---|---|",
          "| N1 demostrado | demostrada |", "| N2 medido | respaldada; en debate si las mediciones no coinciden |",
          "| N3 histórico | respaldada o en debate, según el acuerdo entre especialistas |",
          "| N4 interpretación | en debate, hipótesis (tiene prueba que la decidiría) o especulación (hoy no la tiene) |",
          "| N5 fe | creencia |", "| Retirado por una prueba o una objeción | descartada |", ""]
    for a, nombre in NOMBRES.items():
        m += [f"## {nombre}", "", "| Id | Investigación | Resultado | Nivel | Etiqueta | Secciones | Archivos |", "|---|---|---|---|---|---|---|"]
        for x in inv:
            if x["area"] == a:
                esc = lambda t: t.replace("|", "\\|")
                m.append(f"| {x['id']} | {esc(x['titulo'])} | {esc(x['resultado'])} | {x['nivel']} | {x['etiqueta']} | {', '.join(x['secciones'])} | {', '.join(f'`{r}`' for r in x['rutas'])} |")
        m.append("")
    m += ["## Páginas y resúmenes", ""] + [f"- {p}: {d}" for p, d in PAGINAS] + [""]
    for k, lista in PROBLEMAS.items():
        m += [f"## {k}", ""] + [f"{i}. {t}" for i, t in enumerate(lista, 1)] + [""]
    m += ["## Lista de archivos", "", f"{len(archivos)} archivos en git al hacer el inventario, por carpeta.", ""]
    grupos = {}
    for a in archivos:
        grupos.setdefault(str(pathlib.PurePath(a).parent), []).append(pathlib.PurePath(a).name)
    for g, ns in sorted(grupos.items()):
        if len(ns) > 40:
            m.append(f"- `{g}/` ({len(ns)}): {ns[0]} … {ns[-1]}")
        else:
            m.append(f"- `{g}/` ({len(ns)}): {', '.join(ns)}")
    (RAIZ / "docs/unificacion/01_INVENTARIO.md").write_text("\n".join(m) + "\n", encoding="utf-8")
    print(f"{len(inv)} investigaciones, {len(secciones)} secciones, {len(archivos)} archivos")


if __name__ == "__main__":
    main()
