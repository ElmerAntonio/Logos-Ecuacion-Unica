"""Prueba PF2: ¿un modelo con lugares propensos y errores preferidos recupera mejor un texto que uno donde todo se equivoca igual?

Se escribió antes de mirar ninguna tradición real. Cada palabra del texto es un lugar; cada copia tiene ahí una lectura.
Al copiar, una palabra se vuelve a escribir con probabilidad e = 1 − exp(−ρ·r):
  modelo simple    r = 1 en todos los lugares; la palabra nueva es cualquiera de K lecturas, todas igual de probables.
  modelo propenso  r sigue una gamma de media 1 y forma α; con probabilidad w sale la lectura «fácil» de ese lugar, que no se
                   conoce: se promedia sobre las K posibles.
ρ, α y w se estiman solo con las copias finales. El árbol (quién copió de quién) se supone conocido.
Pérdida = −Σ log2 P(lectura original | copias finales), en bits. PF2 tiene apoyo si el modelo propenso pierde al menos 3 bits menos.

Uso:
  python unificacion/textos_copiados.py potencia                 (escribe resultados_potencia_textos.json)
  python unificacion/textos_copiados.py analizar CARPETA         (CARPETA/arbol.csv con «copia,padre» y CARPETA/<copia>.txt; el original es «original»)
"""
import csv, difflib, json, pathlib, re, sys
import numpy as np
from scipy.special import gammainc
from scipy.stats import gamma

DIR = pathlib.Path(__file__).resolve().parent
K, CLASES = 20, 4                    # fijados de antemano
RHOS = np.geomspace(.002, 1, 16)
ALFAS = [.1, .2, .4, .8, 1.6, 4, None]
WS = [0, .2, .4, .6, .8, .95]


def ritmos(alfa):
    if alfa is None:
        return np.ones(1)
    c = gamma.ppf(np.arange(CLASES + 1) / CLASES, alfa, scale=1 / alfa)
    return np.diff(gammainc(alfa + 1, c * alfa)) * CLASES


def hojas_de(hijos):
    return sorted({h for v in hijos.values() for h in v} - set(hijos))


def probabilidad(hijos, datos, par, raiz="original"):
    """P(copias finales | lectura original) por [lugar, lectura], ya promediada en ritmos y en la lectura fácil. datos[copia] = lecturas 0..K−1, −1 si falta."""
    rho, alfa, w = par
    e = (1 - np.exp(-rho * ritmos(alfa)))[:, None, None, None]
    g = np.full((K, K), (1 - w) / K) + w * np.eye(K) if w else np.full((1, K), 1 / K)     # g[fácil, lectura]

    def L(n):
        if n not in hijos:
            d = datos[n]
            return np.where(d[:, None] < 0, 1., np.eye(K)[d])[None, None]
        t = 1.
        for h in hijos[n]:
            l = L(h)                                                       # [ritmo, fácil, lugar, lectura]
            t = t * ((1 - e) * l + e * (l * g[None, :, None, :]).sum(-1, keepdims=True))
        return t
    return L(raiz).mean((0, 1))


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
    lnL = lambda p: float(n @ np.log(probabilidad(hijos, pat, p).mean(1)))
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
    return par, mejor


def comparar(hijos, datos, original):
    hojas = hojas_de(hijos); pat, idx, nombres = patrones(datos, hojas); n = np.bincount(idx)
    res = {}
    for nombre in ("simple", "propenso"):
        par, ln = ajustar(hijos, pat, n, nombre == "propenso")
        post = probabilidad(hijos, pat, par); post = post / post.sum(1, keepdims=True)
        # si la lectura original no está en ninguna copia, le toca una de las lecturas no vistas
        p = np.array([post[idx[i], nombres[i].get(int(original[i]), len(nombres[i]))] for i in range(len(original))])
        malos = sum(int(post[idx[i]].argmax() != nombres[i].get(int(original[i]), len(nombres[i]))) for i in range(len(original)))
        res[nombre] = dict(rho=par[0], alfa=par[1], w=par[2], lnL=ln, perdida=float(-np.log2(p).sum()), errores=malos)
    res["ventaja"] = res["simple"]["perdida"] - res["propenso"]["perdida"]
    return res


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


CASOS = [(n, r, pal, rho, v) for n, r in dict(aula_18=(2, 2, 3), aula_21=(3, 2, 2), dos_aulas_45=(3, 2, 2, 2)).items()
         for pal in (150, 300) for rho in (.02, .05) for v in ("propenso", "simple")]


def un_caso(i, reps=300):
    """Cuántas veces acertaría PF2 si la verdad fuera uno u otro modelo. Los valores α = 0,4 y w = 0,6 son supuestos, no medidos."""
    nombre, ramas, pal, rho, verdad = CASOS[i]
    rng, h = np.random.default_rng([2027, i]), arbol(*ramas)
    v = []
    for _ in range(reps):
        e = simular(rng, h, pal, (rho, .4, .6) if verdad == "propenso" else (rho, None, 0))
        v.append(comparar(h, e, e["original"])["ventaja"])
    v = np.array(v)
    return dict(diseno=nombre, copias=sum(map(len, h.values())), palabras=pal, rho=rho, verdad=verdad,
                acierta=float((v > 0).mean()), mas_de_3_bits=float((v > 3).mean()), mediana=float(np.median(v)))


def potencia():
    from multiprocessing import Pool
    with Pool() as p:
        salida = p.map(un_caso, range(len(CASOS)), chunksize=1)
    (DIR / "resultados_potencia_textos.json").write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return salida


def palabras(t):
    return re.findall(r"[^\W_]+(?:['’\-][^\W_]+)*|[^\w\s]", t.lower())


def alinear(base, copia):
    """Lectura de la copia en cada lugar de la base. Lo añadido se une al lugar anterior; lo omitido queda vacío."""
    r = [[] for _ in base]
    for op, a, b, c, d in difflib.SequenceMatcher(None, base, copia, autojunk=False).get_opcodes():
        if op == "insert":
            r[max(a - 1, 0)] += copia[c:d]
            continue
        for k in range(a, b):
            r[k] = r[k] + (copia[c + k - a:c + k - a + 1] if k < b - 1 else copia[c + k - a:d])
    return [" ".join(x) for x in r]


def veredicto(res):
    """Regla de PF2 tal como quedó en predicciones_registradas.json, versión 10."""
    if res["ventaja"] >= 3:
        return "apoyo"
    return "fallo" if res["ventaja"] <= 1e-9 and res["simple"]["rho"] >= .04 else "inconcluso"


def analizar(carpeta):
    c = pathlib.Path(carpeta); hijos = {}
    with open(c / "arbol.csv", encoding="utf-8-sig", newline="") as f:
        for fila in csv.DictReader(f):
            hijos.setdefault(fila["padre"].strip(), []).append(fila["copia"].strip())
    base = palabras((c / "original.txt").read_text(encoding="utf-8-sig"))
    nodos = ["original"] + hojas_de(hijos)
    lect = {n: base if n == "original" else alinear(base, palabras((c / f"{n}.txt").read_text(encoding="utf-8-sig"))) for n in nodos}
    datos = {n: np.zeros(len(base), int) for n in nodos}
    for i in range(len(base)):
        cod = {}
        for n in nodos[::-1]:
            datos[n][i] = cod.setdefault(lect[n][i], len(cod))
        if len(cod) > K:
            sys.exit(f"El lugar {i + 1} tiene más de {K} lecturas distintas; revisa las transcripciones.")
    res = comparar(hijos, datos, datos["original"])
    res.update(lugares=len(base), copias_finales=len(nodos) - 1, PF2=veredicto(res))
    return res


if __name__ == "__main__":
    if sys.argv[1:2] == ["potencia"]:
        print(json.dumps(potencia(), ensure_ascii=False, indent=1))
    elif len(sys.argv) == 3 and sys.argv[1] == "analizar":
        print(json.dumps(analizar(sys.argv[2]), ensure_ascii=False, indent=1))
    else:
        sys.exit(__doc__)
