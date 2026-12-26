"""Análisis de la codificación simulada con IA (ver PROTOCOLO.md).

Uso: python paley/simulacion/analizar.py [texto_de_paley.txt]
Con el texto de los capítulos I a VI comprueba además cada cita. Sin él usa el
resultado de esa comprobación, guardado en citas_no_halladas.json.
"""
import json, os, re, sys
from itertools import combinations

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
from auditoria_paley import kappa, resumen

MAYORIA = 4


def leer(nombre):
    with open(os.path.join(AQUI, nombre), encoding="utf-8") as f:
        return json.load(f)


def cargar():
    cod = {n: {x["id"]: x for x in leer(f"respuestas/{n}.json")} for n in leer("perfiles.json")}
    busc = {n: leer(f"respuestas/{n}.json") for n in ("buscador_1", "buscador_2")}
    return cod, busc


def respuesta(x, malas=frozenset()):
    """«excluida», «si» o «no». Un puente cuya cita no aparece en el texto cuenta como no declarado."""
    if x.get("es_inferencia", "si") != "si":
        return "excluida"
    falta = x["falta_puente"] == "si" or any(p.get("cita") in malas for p in x["puentes"] if p["declarado"] == "si")
    return "si" if falta else "no"


def fleiss(filas):
    """Kappa de Fleiss; cada fila contiene las respuestas de todos los codificadores a un pasaje."""
    n, m = len(filas), len(filas[0])
    cats = {r for f in filas for r in f}
    po = sum(sum(f.count(c) ** 2 for c in cats) - m for f in filas) / (n * m * (m - 1))
    pe = sum((sum(f.count(c) for f in filas) / (n * m)) ** 2 for c in cats)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def mayoria(cod, malas=frozenset()):
    ids = sorted(next(iter(cod.values())))
    filas = {i: [respuesta(c[i], malas) for c in cod.values()] for i in ids}
    validos = [i for i in ids if len(cod) - filas[i].count("excluida") >= MAYORIA]
    return filas, validos, [i for i in validos if filas[i].count("si") >= MAYORIA]


def robustez(cod):
    """¿Cambia el veredicto con otra regla de votación o sin alguno de los codificadores?"""
    filas = mayoria(cod)[0]
    votos = [f.count("si") for f in filas.values()]
    por_umbral = {u: sum(v >= u for v in votos) for u in range(1, len(cod) + 1)}
    sin_uno = {n: sum((f[:j] + f[j + 1:]).count("si") >= MAYORIA for f in filas.values()) for j, n in enumerate(cod)}
    return por_umbral, sin_uno


def normal(s):
    return " ".join(re.sub(r"\W+", " ", s).lower().split())


def citas_no_halladas(texto, cod, busc):
    t = normal(re.sub(r"### Page \d+", "", texto))
    todas = [x for c in cod.values() for x in c.values()] + [x for b in busc.values() for x in b]
    malas = set()
    for x in todas:
        for p in x["puentes"]:
            if p["declarado"] == "si":
                trozos = [normal(z) for z in re.split(r"\.\.\.|…", p.get("cita") or "")]
                if not any(trozos) or any(z not in t for z in trozos):
                    malas.add(p.get("cita"))
    return sorted(malas, key=str)


def analizar():
    cod, busc = cargar()
    malas = frozenset(leer("citas_no_halladas.json"))
    filas, validos, faltan = mayoria(cod)
    _, val2, falt2 = mayoria(cod, malas)
    por = {}
    for n, c in cod.items():
        r = [respuesta(x) for x in c.values()]
        por[n] = (r.count("si"), len(r) - r.count("excluida"))
    listas = {n: (sum(respuesta(x) == "si" for x in b), len(b)) for n, b in busc.items()}
    pares = {(a, b): kappa([f[i] for f in filas.values()], [f[j] for f in filas.values()])
             for (i, a), (j, b) in combinations(enumerate(cod), 2)}
    return {"filas": filas, "validos": validos, "faltan": faltan, "principal": resumen(len(faltan), len(validos)),
            "corregido": resumen(len(falt2), len(val2)), "fleiss": fleiss(list(filas.values())), "pares": pares,
            "por_codificador": por, "buscadores": listas, "citas_malas": len(malas), "robustez": robustez(cod)}


if __name__ == "__main__":
    if len(sys.argv) == 2:
        cod, busc = cargar()
        with open(sys.argv[1], encoding="utf-8") as f:
            malas = citas_no_halladas(f.read(), cod, busc)
        with open(os.path.join(AQUI, "citas_no_halladas.json"), "w", encoding="utf-8") as f:
            json.dump(malas, f, ensure_ascii=False, indent=1)
            f.write("\n")
    r = analizar()
    print("Mayoría:", r["principal"])
    print("Con citas corregidas:", r["corregido"], "· citas no halladas:", r["citas_malas"])
    print(f"Kappa de Fleiss = {r['fleiss']:.2f}; por parejas, de {min(r['pares'].values()):.2f} a {max(r['pares'].values()):.2f}")
    print("Por codificador (faltan, aceptadas):", r["por_codificador"])
    print("Buscadores (faltan, total):", r["buscadores"])
    print("Según cuántos votos se exijan:", r["robustez"][0], "· quitando a uno:", r["robustez"][1])
    print("Pasajes con puente no declarado:", r["faltan"])
    for i, f in r["filas"].items():
        print(i, " ".join(f"{x[:2]:>2}" for x in f))
