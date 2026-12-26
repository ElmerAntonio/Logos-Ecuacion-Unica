"""PR7: auditoría de Paley, Natural Theology, capítulos I a VI.

Lee la codificación de las inferencias y calcula:
  1. con Z3, si cada conclusión se sigue de la observación, con y sin los puentes que Paley declara;
  2. la fracción de inferencias con un puente no declarado, según cómo se entienda «no declarado»;
  3. el acuerdo entre dos codificadores (kappa de Cohen), cuando existan sus archivos.
La lectura del texto (qué puente usa cada pasaje) es humana o de una IA: Z3 no la comprueba.

Uso: python paley/auditoria_paley.py [codificador_a.csv codificador_b.csv]
"""
import csv
import json
import sys
from pathlib import Path

from scipy import stats
from z3 import And, BoolSort, Const, Consts, DeclareSort, Exists, ForAll, Function, Implies, Not, Solver, sat, unsat

AQUI = Path(__file__).resolve().parent
UMBRAL = 0.5      # registrado en PR7
MINIMO = 10       # registrado en PR7: con menos inferencias, inconcluso

Cosa, Agente = DeclareSort("CosaPaley"), DeclareSort("AgentePaley")
Adaptada, Natural = (Function(n, Cosa, BoolSort()) for n in ("Adaptada", "Natural"))
Semejantes = Function("Semejantes", Cosa, Cosa, BoolSort())
Mente, Sabe, Cuida, Bueno, Dios = (Function(n, Agente, BoolSort()) for n in ("Mente", "Sabe", "Cuida", "Bueno", "Dios"))
c, d = Consts("c d", Cosa)
a = Const("a", Agente)
ojo, oido = Consts("ojo oido", Cosa)


def relacion(nombre="Hizo"):
    return Function(nombre, Agente, Cosa, BoolSort())


HIZO = relacion()


def axiomas(hizo=HIZO):
    """Un axioma por puente. MENTE da el autor; los demás dicen algo más sobre él."""
    atributo = lambda P: ForAll([a, c], Implies(And(hizo(a, c), Mente(a), Adaptada(c), Natural(c)), P(a)))
    return {
        "MENTE": ForAll([c], Implies(Adaptada(c), Exists([a], And(hizo(a, c), Mente(a))))),
        "SABER": atributo(Sabe), "CUIDADO": atributo(Cuida), "BONDAD": atributo(Bueno), "DIOS": atributo(Dios),
        "PLAN": ForAll([a, c, d], Implies(And(hizo(a, c), Mente(a), Adaptada(c), Adaptada(d), Semejantes(c, d)), hizo(a, d))),
    }


OBSERVACION = [Adaptada(ojo), Natural(ojo), Adaptada(oido), Natural(oido), Semejantes(ojo, oido)]


def conclusion(puentes, hizo=HIZO):
    """La conclusión del pasaje según el atributo que afirma del autor."""
    extra = [p for p in puentes if p != "MENTE"]
    if "PLAN" in extra:
        return Exists([a], And(hizo(a, ojo), hizo(a, oido), Mente(a)))
    atributos = {"SABER": Sabe, "CUIDADO": Cuida, "BONDAD": Bueno, "DIOS": Dios}
    return Exists([a], And(hizo(a, ojo), Mente(a), *(atributos[p](a) for p in extra)))


def se_sigue(puentes_usados, puentes_del_pasaje):
    """True si observación + puentes_usados obligan a la conclusión; False si hay un contraejemplo."""
    s = Solver()
    ax = axiomas()
    s.add(*OBSERVACION, *(ax[p] for p in puentes_usados), Not(conclusion(puentes_del_pasaje)))
    r = s.check()
    if r not in (sat, unsat):
        raise RuntimeError("Z3 no decide el caso")
    return r == unsat


def cargar(ruta=AQUI / "codificacion_ia.json"):
    return json.loads(Path(ruta).read_text(encoding="utf-8"))


def estado(inferencia, puentes, dudosos_cuentan):
    """¿Falta un puente no declarado? Se le dan a Z3 solo los puentes que el texto declara."""
    declarados = []
    for p in inferencia["puentes"]:
        e = puentes[p]["declarado"]
        if p != "MENTE" and "declarado_forzado" in inferencia:
            e = inferencia["declarado_forzado"]
        if e == "si" or (e == "dudoso" and not dudosos_cuentan):
            declarados.append(p)
    return not se_sigue(declarados, inferencia["puentes"])


def clopper_pearson(k, n, nivel=0.95):
    alfa = 1 - nivel
    bajo = 0.0 if k == 0 else float(stats.beta.ppf(alfa / 2, k, n - k + 1))
    alto = 1.0 if k == n else float(stats.beta.ppf(1 - alfa / 2, k + 1, n - k))
    return bajo, alto


def resumen(k, n):
    bajo, alto = clopper_pearson(k, n)
    return {"k": k, "n": n, "fraccion": k / n, "ic95": (bajo, alto),
            "p_supera_umbral": float(stats.beta.sf(UMBRAL, 1 + k, 20 + n - k)),        # prior escéptico Beta(1, 20)
            "p_supera_umbral_uniforme": float(stats.beta.sf(UMBRAL, 1 + k, 1 + n - k)),
            "veredicto": "inconcluso" if n < MINIMO else "apoyo" if k / n >= UMBRAL else "fallo"}


def auditar(cod=None):
    cod = cod or cargar()
    P, I = cod["puentes"], cod["inferencias"]
    estricta = [i["id"] for i in I if estado(i, P, dudosos_cuentan=False)]
    amplia = [i["id"] for i in I if estado(i, P, dudosos_cuentan=True)]
    # Lectura local: el puente cuenta como declarado solo si está escrito en el mismo pasaje.
    local = [i["id"] for i in I if not i["puente_en_el_pasaje"]]
    # Población reducida: solo pasajes que concluyen algo sobre Dios o su bondad.
    de_dios = [i for i in I if {"DIOS", "BONDAD"} & set(i["puentes"])]
    n = len(I)
    return {
        "n": n,
        "sin_puentes": sum(not se_sigue([], i["puentes"]) for i in I),
        "sin_MENTE": sum(not se_sigue([p for p in i["puentes"] if p != "MENTE"], i["puentes"]) for i in I),
        "con_todos": sum(se_sigue(i["puentes"], i["puentes"]) for i in I),
        "lecturas": {"literal, dudosos a favor de Paley": resumen(len(estricta), n),
                     "literal, dudosos en contra de Paley": resumen(len(amplia), n),
                     "puente ausente del mismo pasaje": resumen(len(local), n),
                     "solo conclusiones sobre Dios": resumen(sum(i["id"] in amplia for i in de_dios), len(de_dios))},
        "ids": {"estricta": estricta, "amplia": amplia, "local": local, "dios": [i["id"] for i in de_dios]},
    }


def beth(con_mente):
    """Dos copias de «Hizo» con las mismas observaciones: ¿pueden diferir en si el ojo tiene autor?"""
    s = Solver()
    A, B = relacion("Hizo_A"), relacion("Hizo_B")
    s.add(*OBSERVACION)
    if con_mente:
        s.add(axiomas(A)["MENTE"], axiomas(B)["MENTE"])
    autor = lambda H: Exists([a], And(H(a, ojo), Mente(a)))
    s.add(autor(A) != autor(B))
    return s.check()


def sustitucion():
    """Puente rival: lo natural y adaptado procede de un proceso sin mente."""
    s = Solver()
    proceso = Function("ProcesoSinMente", Cosa, BoolSort())
    s.add(*OBSERVACION, ForAll([c], Implies(And(Adaptada(c), Natural(c)), proceso(c))),
          ForAll([c, a], Implies(proceso(c), Not(And(HIZO(a, c), Mente(a))))))
    return s.check()


def varios_autores():
    """Con el puente declarado (MENTE), ¿pueden el ojo y el oído tener autores distintos y ninguno en común?"""
    s = Solver()
    s.add(*OBSERVACION, axiomas()["MENTE"], Not(Exists([a], And(HIZO(a, ojo), HIZO(a, oido)))))
    return s.check()


def kappa(x, y):
    """Kappa de Cohen para dos listas de respuestas del mismo largo."""
    if len(x) != len(y) or not x:
        raise ValueError("Las dos listas deben tener el mismo largo y no estar vacías")
    n, etiquetas = len(x), set(x) | set(y)
    po = sum(i == j for i, j in zip(x, y)) / n
    pe = sum(x.count(e) * y.count(e) for e in etiquetas) / n**2
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def leer_codificador(ruta):
    """Devuelve {id: respuesta} con los pasajes que el codificador acepta como inferencias."""
    r = {}
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        for fila in csv.DictReader(f):
            acepta, falta = (fila[k].strip().lower().replace("í", "i") for k in
                             ("es_inferencia_teologica (si/no)", "puente_no_declarado (si/no)"))
            if acepta not in ("si", "no") or (acepta == "si" and falta not in ("si", "no")):
                raise ValueError(f"{ruta}: falta una respuesta «si» o «no» en {fila['id']}")
            r[fila["id"]] = "excluida" if acepta == "no" else falta
    return r


def comparar_codificadores(ruta_a, ruta_b):
    A, B = leer_codificador(ruta_a), leer_codificador(ruta_b)
    if set(A) != set(B):
        raise ValueError("Los dos archivos no contienen los mismos pasajes")
    ids = sorted(A)
    k = kappa([A[i] for i in ids], [B[i] for i in ids])
    print(f"Kappa de Cohen = {k:.2f} ({'suficiente' if k >= 0.70 else 'insuficiente'}; el protocolo pide 0,70 o más)")
    for nombre, X in (("A", A), ("B", B)):
        validas = [v for v in X.values() if v != "excluida"]
        if validas:
            print(f"Codificador {nombre}:", resumen(validas.count("si"), len(validas)))


if __name__ == "__main__":
    if len(sys.argv) == 3:
        comparar_codificadores(*sys.argv[1:])
    else:
        r = auditar()
        print(f"{r['n']} inferencias; sin puentes fallan {r['sin_puentes']}; sin MENTE fallan {r['sin_MENTE']}; con todos se siguen {r['con_todos']}")
        for nombre, x in r["lecturas"].items():
            print(f"{nombre}: {x['k']}/{x['n']} = {x['fraccion']:.0%}, IC 95 % {x['ic95'][0]:.0%} a {x['ic95'][1]:.0%}; "
                  f"P(≥ 50 %) = {x['p_supera_umbral']:.4f} con Beta(1, 20) y {x['p_supera_umbral_uniforme']:.4f} con prior uniforme → {x['veredicto']}")
        print("Beth sin puente:", beth(False), "· con puente:", beth(True), "· sustitución:", sustitucion(), "· varios autores:", varios_autores())
        print(r["ids"])
