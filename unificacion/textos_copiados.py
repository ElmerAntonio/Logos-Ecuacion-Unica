"""Prueba PF2: ¿un modelo con lugares propensos y errores preferidos recupera mejor un texto que uno donde todo se equivoca igual?

Se escribió antes de mirar ninguna tradición real. Cada palabra del texto es un lugar; cada copia tiene ahí una lectura.
Al copiar, una palabra se vuelve a escribir con probabilidad e = 1 − exp(−ρ·r):
  modelo simple    r = 1 en todos los lugares; la palabra nueva es cualquiera de K lecturas, todas igual de probables.
  modelo propenso  r sigue una gamma de media 1 y forma α; con probabilidad w sale la lectura «fácil» de ese lugar, que no se
                   conoce: se promedia sobre las K posibles.
ρ, α y w se estiman solo con las copias finales. El árbol (quién copió de quién) se supone conocido.
Pérdida = −Σ log2 P(lectura original | copias finales), en bits. Se publica también cuántas palabras recupera mal cada modelo.
Los signos de puntuación no cuentan como lugares. Una omisión seguida de tres palabras o más se toma como dato que falta, no como errores.
La regla de PF2 está en veredicto(). El «fallo» exige que la prueba tuviera fuerza: con el efecto mínimo que se busca (MINIMO), y con ese
árbol, ese largo y esa tasa, una ventaja de 0 o menos tiene que ser rara (5 % o menos).

Uso:
  python unificacion/textos_copiados.py potencia                 (escribe resultados_potencia_textos.json; tarda unos minutos)
  python unificacion/textos_copiados.py analizar CARPETA         (CARPETA/arbol.csv con «copia,padre» y CARPETA/<copia>.txt; el original es «original»)
"""
import csv, difflib, json, pathlib, re, sys
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import gammainc
from scipy.stats import gamma

DIR = pathlib.Path(__file__).resolve().parent
K, CLASES = 20, 4                    # fijados de antemano
RHOS = np.geomspace(.002, 1, 16)
ALFAS = [.1, .2, .4, .8, 1.6, 4, None]
WS = [0, .2, .4, .6, .8, .95]
MINIMO = (.4, .6)                    # forma y preferencia del efecto mínimo que PF2 busca: un supuesto, no una medida


def ritmos(alfa):
    if alfa is None:
        return np.ones(1)
    c = gamma.ppf(np.arange(CLASES + 1) / CLASES, alfa, scale=1 / alfa)
    return np.diff(gammainc(alfa + 1, c * alfa)) * CLASES


def hojas_de(hijos):
    return sorted({h for v in hijos.values() for h in v} - set(hijos))


def estados(datos):
    """Las lecturas que nadie escribió se comportan igual: se agrupan en una sola. Devuelve cuántas lecturas reales vale cada estado."""
    m = max(int(d.max()) for d in datos.values()) + 1
    return np.r_[np.ones(m), K - m] if m < K else np.ones(K)


def probabilidad(hijos, datos, par, raiz="original", media=True):
    """P(copias finales | lectura en la raíz) por [lugar, lectura], promediada en ritmos y en la lectura fácil. datos[copia] = lecturas 0, 1, 2…; −1 si falta."""
    rho, alfa, w = par
    e, c = (1 - np.exp(-rho * ritmos(alfa)))[:, None, None, None], estados(datos)
    uno, F = np.eye(len(c)), np.arange(len(c))

    def L(n):
        if n not in hijos:
            d = datos[n]
            return np.where(d[:, None] < 0, 1., uno[d])[None, None]
        t = 1.
        for h in hijos[n]:
            l = L(h)                                                       # [ritmo, fácil, lugar, lectura]
            nueva = (1 - w) / K * (l @ c)[..., None]
            if w:                                                          # valor de l en la lectura fácil
                nueva = nueva + w * (np.moveaxis(l[:, 0], -1, 1) if l.shape[1] == 1 else np.moveaxis(l[:, F, :, F], 0, 1))[..., None]
            t = t * ((1 - e) * l + e * nueva)
        return t
    t = L(raiz)
    return promedio(t, c) if media else t


def promedio(t, c):
    """Media sobre los ritmos (iguales) y sobre cuál es la lectura fácil (cada una pesa lo que vale)."""
    return (t.mean(0) * (c / K if t.shape[1] > 1 else np.ones(1))[:, None, None]).sum(0)


def patrones(datos, hojas):
    """Renombra las lecturas por orden de aparición y agrupa lugares iguales, para ir más rápido."""
    M = np.array([datos[h] for h in hojas]).T
    vistos, idx, nombres = {}, [], []
    for f in M:
        m = {}
        t = tuple(-1 if x < 0 else m.setdefault(int(x), len(m)) for x in f)
        idx.append(vistos.setdefault(t, len(vistos))); nombres.append(m)
    P = np.array(list(vistos)).T
    return {h: P[i] for i, h in enumerate(hojas)}, np.array(idx), nombres


def ajustar(hijos, pat, n, propenso):
    """Máxima verosimilitud por turnos: primero ρ, luego α y w, hasta que no mejora."""
    c = estados(pat); lnL = lambda p: float(n @ np.log(probabilidad(hijos, pat, p) @ c / K))
    par = max(((r, None, 0) for r in RHOS), key=lnL); mejor = lnL(par)
    while propenso:
        antes = mejor
        inicio = [(par[0], a, w) for a in ALFAS for w in WS] if par[1:] == (None, 0) else []
        for op in (inicio, [(r, *par[1:]) for r in RHOS], [(par[0], a, par[2]) for a in ALFAS], [(*par[:2], w) for w in WS]):
            for p in op:
                v = lnL(p)
                if v > mejor + 1e-9:
                    mejor, par = v, p
        if mejor <= antes + 1e-9:
            break
    paso = np.log(RHOS[1] / RHOS[0]); x = np.log(par[0])                   # la tasa se afina fuera de la rejilla
    o = minimize_scalar(lambda t: -lnL((np.exp(t), *par[1:])), bounds=(x - paso, x + paso), method="bounded", options=dict(xatol=1e-3))
    return ((float(np.exp(o.x)), *par[1:]), -float(o.fun)) if -o.fun > mejor else (par, mejor)


def comparar(hijos, datos, original):
    hojas = hojas_de(hijos); pat, idx, nombres = patrones(datos, hojas); n = np.bincount(idx)
    res = {}
    c = estados(pat); vista = np.array([nombres[i].get(int(x), -1) for i, x in enumerate(original)])    # −1: el original no quedó en ninguna copia
    for nombre in ("simple", "propenso"):
        par, ln = ajustar(hijos, pat, n, nombre == "propenso")
        post = probabilidad(hijos, pat, par); post = (post / (post @ c)[:, None])[idx]
        p = post[np.arange(len(vista)), vista]                             # la columna −1 es una lectura que nadie escribió
        malos = int(((post.argmax(1) != vista) | (vista < 0)).sum())
        res[nombre] = dict(rho=par[0], alfa=par[1], w=par[2], lnL=ln, perdida=float(-np.log2(p).sum()), errores=malos)
    res["ventaja"] = res["simple"]["perdida"] - res["propenso"]["perdida"]
    return res


def desvio_con_corte(hijos, datos, original, par, raiz="original"):
    """Bits que las copias finales añaden sobre el original cuando ya se tienen las primeras copias (el corte S): log2 P(X|S,E)/P(X|S)."""
    M = {**{h: datos[h] for h in hojas_de(hijos) + hijos[raiz]}, raiz: original}
    M, idx, _ = patrones(M, list(M)); idx = np.bincount(idx)
    rho, alfa, w = par
    e, c, i = (1 - np.exp(-rho * ritmos(alfa)))[:, None, None, None], estados(M), np.arange(len(idx))
    uno, ps, pe = np.eye(len(c)), 1., 1.
    for h in hijos[raiz]:
        s = M[h]                                                           # P(s | original, ritmo, fácil)
        ps = ps * ((1 - e) * uno[s][None, None] + e * ((1 - w) / K + (w * uno[:, s] if w else 0 * uno[:1, s]))[None, :, :, None])
        if h in hijos:
            pe = pe * probabilidad(hijos, M, par, h, media=False)[:, :, i, s][..., None]
    q = lambda t: (lambda u: u[i, M[raiz]] / (u @ c))(promedio(t, c))
    return float(idx @ np.log2(q(ps * pe) / q(ps)))


def simular(rng, hijos, lugares, par):
    rho, alfa, w = par
    r = np.ones(lugares) if alfa is None else rng.gamma(alfa, 1 / alfa, lugares)
    e, facil, est, pila = 1 - np.exp(-rho * r), rng.integers(K, size=lugares), {"original": rng.integers(K, size=lugares)}, ["original"]
    while pila:
        u = pila.pop()
        for h in hijos.get(u, []):
            nuevo = np.where(rng.random(lugares) < w, facil, rng.integers(K, size=lugares))
            est[h] = np.where(rng.random(lugares) < e, nuevo, est[u]); pila.append(h)
    return est


def arbol(*ramas):
    """Árbol regular: arbol(3, 2, 2) = el original pasa a 3 personas, cada una a 2 y cada una a 2."""
    hijos, nivel = {}, ["original"]
    for b in ramas:
        sig = []
        for u in nivel:
            hijos[u] = [(u + "." if u != "original" else "") + str(i + 1) for i in range(b)]; sig += hijos[u]
        nivel = sig
    return hijos


def fuerza(hijos, lugares, rho, reps=200, semilla=2029):
    """P(ventaja ≤ 0) si el efecto mínimo es cierto. Si es mayor de 0,05, una ventaja nula no dice nada."""
    rng, v = np.random.default_rng(semilla), []
    for _ in range(reps):
        e = simular(rng, hijos, lugares, (rho, *MINIMO)); v.append(comparar(hijos, e, e["original"])["ventaja"] <= 1e-9)
    return float(np.mean(v))


ARBOLES = dict(aula_18=(2, 2, 3), aula_21=(3, 2, 2), dos_aulas_45=(3, 2, 2, 2))
CASOS = [(n, pal, rho, *v) for n in ARBOLES for pal in (150, 300) for rho in (.01, .02, .05) for v in (MINIMO, (None, 0))]
# Malla: ¿qué sale con efectos más débiles que el mínimo, o con uno solo de los dos ingredientes?
CASOS += [("aula_21", 150, rho, a, w) for rho in (.05, .1) for a in (.4, .8, 1.6, None) for w in (0, .3, .6) if (a, w) not in (MINIMO, (None, 0)) or rho == .1]


def un_caso(i, reps=200):
    """Reparto de resultados de PF2 si la verdad fuera un modelo con esa tasa, forma α y preferencia w (valores supuestos)."""
    nombre, lug, rho, alfa, w = CASOS[i]
    rng, h = np.random.default_rng([2030, i]), arbol(*ARBOLES[nombre])
    v, mal, des = [], [], []
    for _ in range(reps):
        e = simular(rng, h, lug, (rho, alfa, w)); r = comparar(h, e, e["original"]); p = r["propenso"]
        v.append(r["ventaja"]); mal.append([r[m]["errores"] for m in ("simple", "propenso")])
        des.append(desvio_con_corte(h, e, e["original"], (p["rho"], p["alfa"], p["w"])))
    v, des = np.array(v), np.array(des)
    return dict(diseno=nombre, copias=sum(map(len, h.values())), palabras=lug, rho=rho, alfa=alfa, w=w,
                apoyo=float((v >= 3).mean()), nula=float((v <= 1e-9).mean()), mediana=float(np.median(v)),
                palabras_mal=dict(zip(("simple", "propenso"), np.mean(mal, 0).tolist())), propenso_acierta_mas=float(np.mean([a > b for a, b in mal])),
                desvio_medio=float(des.mean()), desvio_positivo=float((des > 0).mean()))


def potencia():
    from multiprocessing import Pool
    with Pool() as p:
        salida = p.map(un_caso, range(len(CASOS)), chunksize=1)
    fuerte = {(d["diseno"], d["palabras"], d["rho"]): d["nula"] <= .05 for d in salida if (d["alfa"], d["w"]) == MINIMO}
    for d in salida:
        d["fallo"] = d["nula"] if fuerte[d["diseno"], d["palabras"], d["rho"]] else 0.
        d["inconcluso"] = round(1 - d["apoyo"] - d["fallo"], 6)
    (DIR / "resultados_potencia_textos.json").write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return salida


def palabras(t):
    """Solo palabras y números: los signos se omiten más que las palabras y darían el apoyo por sí solos."""
    return re.findall(r"[^\W_]+(?:['’\-][^\W_]+)*", t.lower())


def alinear(base, copia):
    """Lectura de la copia en cada lugar de la base. Lo añadido se une al lugar anterior; lo omitido queda vacío, o None si faltan tres o más seguidas."""
    r = [[] for _ in base]
    for op, a, b, c, d in difflib.SequenceMatcher(None, base, copia, autojunk=False).get_opcodes():
        if op == "insert":
            r[max(a - 1, 0)] += copia[c:d]
            continue
        for k in range(a, b):
            r[k] = r[k] + (copia[c + k - a:c + k - a + 1] if k < b - 1 else copia[c + k - a:d])
    r, a = [" ".join(x) for x in r], 0
    while a < len(r):
        b = a
        while b < len(r) and not r[b]:
            b += 1
        if b - a >= 3:
            r[a:b] = [None] * (b - a)
        a = b + 1
    return r


def veredicto(ventaja, sin_fuerza):
    """Regla de PF2 tal como quedó en predicciones_registradas.json, versión 11. sin_fuerza: resultado de fuerza()."""
    if ventaja >= 3:
        return "apoyo"
    return "fallo" if ventaja <= 1e-9 and sin_fuerza <= .05 else "inconcluso"


def analizar(carpeta):
    c = pathlib.Path(carpeta); hijos = {}
    with open(c / "arbol.csv", encoding="utf-8-sig", newline="") as f:
        for fila in csv.DictReader(f):
            hijos.setdefault(fila["padre"].strip(), []).append(fila["copia"].strip())
    base = palabras((c / "original.txt").read_text(encoding="utf-8-sig"))
    primeras = [h for h in hijos["original"] if (c / f"{h}.txt").exists()]
    nodos = ["original"] + hojas_de(hijos)
    corte = [h for h in primeras if h not in nodos] if len(primeras) == len(hijos["original"]) else []
    nodos += corte
    lect = {n: base if n == "original" else alinear(base, palabras((c / f"{n}.txt").read_text(encoding="utf-8-sig"))) for n in nodos}
    datos = {n: np.zeros(len(base), int) for n in nodos}
    for i in range(len(base)):
        cod = {}
        for n in nodos[::-1]:
            datos[n][i] = -1 if lect[n][i] is None else cod.setdefault(lect[n][i], len(cod))
        if len(cod) > K:
            sys.exit(f"El lugar {i + 1} tiene más de {K} lecturas distintas; revisa las transcripciones.")
    res = comparar(hijos, datos, datos["original"])
    sin = fuerza(hijos, len(base), res["simple"]["rho"])
    res.update(lugares=len(base), copias_finales=len(hojas_de(hijos)), ventaja_nula_si_hay_efecto=sin, PF2=veredicto(res["ventaja"], sin))
    if corte:                                                              # PF4, solo donde las primeras copias están completas
        i = np.flatnonzero(np.all([datos[h] >= 0 for h in corte], axis=0)); p = res["propenso"]
        res["PF4_desvio"] = desvio_con_corte(hijos, {n: d[i] for n, d in datos.items()}, datos["original"][i], (p["rho"], p["alfa"], p["w"]))
    return res


if __name__ == "__main__":
    if sys.argv[1:2] == ["potencia"]:
        print(json.dumps(potencia(), ensure_ascii=False, indent=1))
    elif len(sys.argv) == 3 and sys.argv[1] == "analizar":
        print(json.dumps(analizar(sys.argv[2]), ensure_ascii=False, indent=1))
    else:
        sys.exit(__doc__)
