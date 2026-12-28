"""Construye los datos de la página web a partir de los archivos del estudio.

Uso:
  python verificacion_ecuacion_logos.py > salida.txt
  python web/construir.py salida.txt            (escribe web/datos/*.js)
La página se abre con doble clic en web/index.html; no necesita servidor ni internet.
"""
import html, json, pathlib, re, sys
RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "unificacion"))
from balance_bits import MUT, construir, hojas   # noqa: E402

U, DATOS = RAIZ / "unificacion", RAIZ / "web/datos"
REPO = "https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/blob/claude/teoria-unificadora/"
leer = lambda p: json.loads(pathlib.Path(p).read_text(encoding="utf-8"))


def registro(ruta):
    """Pruebas y datos del verificador: [sección, tipo, nombre, detalle]."""
    filas, sec = [], None
    for linea in pathlib.Path(ruta).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^=== (.+) ===$", linea)
        if m:
            sec = None if m[1] == "RESUMEN" else m[1].split(". ", 1)[0]
        elif sec and linea[:1] in ("✔", "•", "✘"):
            nombre, _, det = linea[1:].strip().partition(" — ")
            filas.append([sec, {"✔": "prueba", "•": "dato", "✘": "fallo"}[linea[0]], nombre, det])
        elif sec and linea.strip() and filas:
            filas[-1][3] += " " + linea.strip()
    return filas


def en_linea(t):
    t = html.escape(t, quote=False).replace("\\|", "|")
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"(?<!\*)\*([^*\s][^*]*?)\*(?!\*)", r"<em>\1</em>", t)


def md(ruta):
    """Conversor mínimo de Markdown a HTML: títulos, tablas, listas y párrafos. Todo el texto se escapa."""
    sal, parrafo, lista, tabla = [], [], [], []

    def cerrar():
        if parrafo: sal.append("<p>" + en_linea(" ".join(parrafo)) + "</p>")
        if lista: sal.append("<{0}>{1}</{0}>".format(lista[0], "".join(f"<li>{en_linea(x)}</li>" for x in lista[1:])))
        if tabla:
            f = [[en_linea(c.strip()) for c in re.split(r"(?<!\\)\|", x.strip().strip("|"))] for x in tabla if not re.fullmatch(r"\|[-| :]+\|", x)]
            sal.append('<div class="desliza"><table><thead><tr>' + "".join(f"<th>{c}</th>" for c in f[0]) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in f[1:]) + "</tbody></table></div>")
        parrafo.clear(); lista.clear(); tabla.clear()

    for l in pathlib.Path(ruta).read_text(encoding="utf-8").splitlines():
        t = re.match(r"^(#+) (.+)", l); i = re.match(r"^(- |\d+\. )(.+)", l)
        if t: cerrar(); n = min(len(t[1]) + 1, 4); sal.append(f"<h{n}>{en_linea(t[2])}</h{n}>")
        elif l.startswith("|"):
            if not tabla: cerrar()
            tabla.append(l)
        elif i:
            tipo = "ul" if i[1] == "- " else "ol"
            if not lista or lista[0] != tipo: cerrar(); lista.append(tipo)
            lista.append(i[2])
        elif not l.strip(): cerrar()
        elif lista: lista[-1] += " " + l.strip()
        else: parrafo.append(l.strip())
    cerrar()
    return "\n".join(sal)


def guardar(nombre, obj):
    t = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    (DATOS / f"{nombre}.js").write_text(f"DATOS.{nombre}={t};\n", encoding="utf-8")
    print(nombre, round(len(t.encode()) / 1024), "KB")


def main(salida):
    DATOS.mkdir(exist_ok=True)
    inv, cont, reg = leer(U / "inventario.json"), leer(RAIZ / "web/contenido.json"), registro(salida)
    n = {t: sum(r[1] == t for r in reg) for t in ("prueba", "dato", "fallo")}
    assert (n["prueba"], n["dato"], n["fallo"]) == (inv["total"]["pruebas"], inv["total"]["datos"], 0), n
    sec, hijos = construir()
    f, m = leer(U / "resultados_fuerzas.json"), leer(U / "resultados_modelo.json")
    import fuerzas as fz
    curvas = []
    for nombre, ms in [("conocidas", None)] + [(str(x), x) for x in (300, 1000, 2000, 3000, 5000, 10000, 30000, 100000)]:
        t = fz.trayectoria(None, ms); x, ai = fz.cruce(t, 0, 1)
        curvas.append(dict(masa=ms, exige=round(fz.alfa_s_exigida(ms), 4), cruce=round(x, 2), vida=round(fz.math.log10(fz.vida_proton(x, ai)), 1),
                           puntos=[[round(e / fz.math.log(10), 2)] + [round(v, 2) for v in y[:3]] for e, y in t[::12]]))
    fuentes, crit = leer(U / "fuentes.json"), leer(U / "criticas.json")
    guardar("nucleo", dict(repo=REPO, total=inv["total"], areas=inv["areas"], etiquetas=inv["etiquetas"], investigaciones=inv["investigaciones"], secciones=inv["secciones"], contenido=cont,
                           copias=dict(sec={str(k): v for k, v in sec.items()}, hijos={str(k): v for k, v in hijos.items()}, mut=MUT, ramas=[[c, hojas(hijos, c)] for c in hijos[21]]),
                           fuerzas=curvas, modelo={k: dict(perdida=v["perdida_real"], previsto=v["perdida_prevista"], errores=v["errores_reales"]) for k, v in m["modelos"].items()},
                           balance=m["modelos"]["corriente"]["balance"],
                           cuentas=dict(fuentes=len(fuentes), completas=sum(x["leida"] == "completa" for x in fuentes), objeciones=len(crit), fatales=sum(o["gravedad"] == "fatal" for o in crit), abiertas=sum(o["estado"] == "sigue abierta" for o in crit))))
    guardar("registro", reg)
    guardar("fuentes", [{k: x[k] for k in ("id", "tema", "titulo", "autores", "anio", "donde", "enlace", "aporta", "postura", "leida", "etiqueta", "nota", "area", "verificada")} for x in fuentes])
    guardar("criticas", crit)
    guardar("documentos", {k: md(RAIZ / "docs/unificacion" / v) for k, v in dict(teoria="03_TEORIA.md", fuerzas="05_FUERZAS.md").items()} | dict(problemas=inv["problemas"]))


if __name__ == "__main__":
    main(sys.argv[1])
