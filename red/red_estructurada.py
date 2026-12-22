"""Red estructurada de hechos y transmisión. N1: cálculo exacto condicionado a parámetros."""
import argparse
import itertools
import json
import math
import random
from pathlib import Path

HIPOTESIS = ("T1", "N1_psicologico", "N2_sociologico", "N3_historico")
TUMBAS = ("vacia", "ocupada", "sin_tumba")
BIN = (0, 1)
OPCIONES = ("fb_e1", "h_sp", "h_e4")


def clave(nombre, *args):
    return "|".join(map(str, (nombre, *args)))


def opciones(fb_e1=False, h_sp=False, h_e4=False):
    return dict(fb_e1=fb_e1, h_sp=h_sp, h_e4=h_e4)


def ternaria(a, b):
    """Coordenadas libres sobre el simplex, en orden declarado."""
    return a, (1-a)*b, (1-a)*(1-b)


def prob_c(p, h, b):
    ocupada = p(clave("C_ocupada", h))
    if b == "ocupada":
        return ocupada
    if b == "vacia":
        return ocupada + (1-ocupada)*p(clave("C_brecha_vacia", h))
    return p(clave("C_sin_tumba", h))


def latentes(p, h, opt):
    """Enumera 3 × 2 × 2 × 2 × 2 = 48 estados."""
    pb = ternaria(p(clave("FB_vacia", h)), p(clave("FB_ocupada_resto", h)))
    ps = p(clave("SP_fiel", h)) if opt["h_sp"] else p("SP_fiel")
    for b, c, f, s, d in itertools.product(TUMBAS, BIN, BIN, BIN, BIN):
        pc = prob_c(p, h, b)
        pf = p(clave("FP", h, c))
        pd = p(clave("D3_contaminado", c))
        w = (pb[TUMBAS.index(b)] * (pc if c else 1-pc) *
             (pf if f else 1-pf) * (ps if s else 1-ps) *
             (pd if d else 1-pd))
        yield (b, c, f, s, d), w


def observables(p, h, estado, opt):
    b, c, f, s, d = estado
    q1 = p(clave("E1", c, f, s, b)) if opt["fb_e1"] else p(clave("E1", c, f, s))
    q2 = p(clave("E2", f, s))
    q3 = ternaria(p(clave("E3_fuerte", b, c, d)),
                  p(clave("E3_debil_resto", b, c, d)))
    extra = p(clave("E4_extra", h, c, f)) if opt["h_e4"] else p(clave("E4_extra", c, f))
    # M_soc es la probabilidad basal en una ventana fija, derivada de una tasa.
    # La tasa adicional no negativa es un supuesto explícito del modelo.
    q4 = 1 - (1-p("M_soc"))*(1-extra)
    return q1, q2, q3, q4


def resumen(p, h, opt, tumba="fuerte"):
    """Marginaliza los 48 estados; E1,E2,E4 observados presentes."""
    indice = ("fuerte", "debil", "ausente").index(tumba)
    total = joint = j12 = 0.0
    marg = [0.0]*4
    for estado, w in latentes(p, h, opt):
        q1, q2, q3, q4 = observables(p, h, estado, opt)
        total += w
        joint += w*q1*q2*q3[indice]*q4
        j12 += w*q1*q2
        for i, q in enumerate((q1, q2, q3[indice], q4)):
            marg[i] += w*q
    return dict(conjunto=joint, ingenuo=math.prod(marg),
                marginales=marg, conjunto12=j12, masa=total)


def prob_observacion(p, h, opt, e1, e2, e3, e4):
    total = 0.0
    for estado, w in latentes(p, h, opt):
        a, b, c, d = observables(p, h, estado, opt)
        total += w*(a if e1 else 1-a)*(b if e2 else 1-b)*c[e3]*(d if e4 else 1-d)
    return total


def claves(opt):
    """Registra coordenadas activas sin asignar valores históricos."""
    nombres = set()
    def registrar(k):
        nombres.add(k)
        return 0.5
    for h in HIPOTESIS:
        resumen(registrar, h, opt)
    return sorted(nombres)


def plantilla():
    nombres = set()
    for flags in itertools.product((False, True), repeat=3):
        nombres.update(claves(dict(zip(OPCIONES, flags))))
    return {"nota": "Coordenadas libres en [0,1], sin estimaciones históricas.",
            "parametros": {k: {"rango": [0, 1], "fuente": "",
                               "estado": "pendiente de especialistas"} for k in sorted(nombres)}}


def limites(datos, nombres):
    out = {}
    for k in nombres:
        a, b = datos[k]["rango"]
        if not (0 <= a <= b <= 1):
            raise ValueError(f"Rango inválido: {k}")
        out[k] = (a, b)
    return out


def lhs(rangos, n, semilla):
    if n < 1:
        raise ValueError("n debe ser positivo")
    rng = random.Random(semilla)
    columnas = {}
    for k, (a, b) in rangos.items():
        orden = list(range(n))
        rng.shuffle(orden)
        columnas[k] = [a+(b-a)*(i+rng.random())/n for i in orden]
    for i in range(n):
        yield {k: v[i] for k, v in columnas.items()}


def log_cociente(a, b):
    if a == b == 0:
        return math.nan
    if b == 0:
        return math.inf
    if a == 0:
        return -math.inf
    return math.log(a) - math.log(b)


def evaluar(p, opt, tumba):
    r = {h: resumen(p, h, opt, tumba) for h in HIPOTESIS}
    out = {}
    for h in HIPOTESIS[1:]:
        lr = log_cociente(r["T1"]["conjunto"], r[h]["conjunto"])
        ln = log_cociente(r["T1"]["ingenuo"], r[h]["ingenuo"])
        out[h] = (lr, ln-lr)
    return out


def exponenciar(x):
    if math.isnan(x):
        return "indefinido"
    if x == math.inf:
        return "infinito"
    if x == -math.inf:
        return 0.0
    try:
        return math.exp(x)
    except OverflowError:
        return "infinito"


def analizar(rangos, opt, tumba, n, semilla):
    muestras = {h: [] for h in HIPOTESIS[1:]}
    for p in lhs(rangos, n, semilla):
        for h, par in evaluar(p.__getitem__, opt, tumba).items():
            muestras[h].append(par)
    resultado = {}
    for h, pares in muestras.items():
        logs = [x for x, _ in pares if math.isfinite(x)]
        deltas = [d for _, d in pares if math.isfinite(d)]
        resultado[h] = {
            "BF_envolvente_muestral_finita": [exponenciar(min(logs)), exponenciar(max(logs))] if logs else None,
            "BF_limites_globales": [0, "infinito"] if all(a == 0 and b == 1 for a, b in rangos.values()) else None,
            "delta_logBF_ingenuo_menos_red": [min(deltas), max(deltas)] if deltas else None,
            "muestras_no_finitas": len(pares)-len(logs)}
    # El punto medio único hace indistinguibles las hipótesis en una red simétrica.
    # Se conservan otros parámetros en fondos LHS comunes a todas las perturbaciones.
    fondos = list(lhs(rangos, 8, semilla + 1))
    tornado = []
    for k, (a, b) in rangos.items():
        for fondo in fondos:
            vals = []
            for t in (0.05, 0.95):
                p = dict(fondo)
                p[k] = a+(b-a)*t
                vals.append(evaluar(p.__getitem__, opt, tumba))
            for h in HIPOTESIS[1:]:
                lo, hi = vals[0][h][0], vals[1][h][0]
                if math.isfinite(lo) and math.isfinite(hi):
                    tornado.append((abs(hi-lo), k, h, lo, hi, fondo))
    tornado.sort(reverse=True)
    top = []
    for amplitud, k, h, lo, hi, fondo in tornado:
        if k in {x["parametro"] for x in top}:
            continue
        extremos = []
        for v in rangos[k]:
            p = dict(fondo)
            p[k] = v
            extremos.append(exponenciar(evaluar(p.__getitem__, opt, tumba)[h][0]))
        top.append({"parametro": k, "rival": h, "amplitud_logBF_5_95": amplitud,
                    "logBF_5_95": [lo, hi], "BF_extremos": extremos})
        if len(top) == 3:
            break
    return {"n": n, "semilla": semilla, "resultados": resultado, "tornado": top,
            "nota": "Envolventes muestrales, sin garantía de extremos globales. Los límites globales se dan para el hipercubo completo. Tornado 5–95%: máxima variación absoluta en 8 fondos LHS comunes."}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--plantilla", type=Path)
    ap.add_argument("--parametros", type=Path, default=Path(__file__).with_name("parametros_estructurada.json"))
    ap.add_argument("--n", type=int, default=256)
    ap.add_argument("--semilla", type=int, default=62026)
    ap.add_argument("--tumba", choices=("fuerte", "debil", "ausente"), default="fuerte")
    for op in OPCIONES:
        ap.add_argument("--"+op.replace("_", "-"), action="store_true")
    args = ap.parse_args()
    if args.plantilla:
        args.plantilla.write_text(json.dumps(plantilla(), ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
        return
    opt = {k: getattr(args, k) for k in OPCIONES}
    datos = json.loads(args.parametros.read_text(encoding="utf-8"))["parametros"]
    r = limites(datos, claves(opt))
    print(json.dumps(analizar(r, opt, args.tumba, args.n, args.semilla),
                     ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
