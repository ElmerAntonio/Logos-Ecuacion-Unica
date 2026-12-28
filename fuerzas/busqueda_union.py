"""Búsqueda sistemática: ¿qué partículas añadidas a las conocidas juntan la fuerza electromagnética, la débil y la fuerte?

Se recorren las 24 clases de partículas que salen de las piezas de SU(5) de hasta 50 componentes, como fermiones o como escalares,
solas (1 a 6 copias) y por parejas (1 a 4 copias de cada una), con masas entre 1 y 10 TeV, a dos lazos.
Uso: python busqueda_union.py   (escribe resultados_busqueda.json junto a este archivo)
"""
import json, math, pathlib
from fractions import Fraction as F
from itertools import combinations
import numpy as np

DIR = pathlib.Path(__file__).resolve().parent
# ---- Medidas en M_Z (Particle Data Group 2026) ----
MZ, AINV, S2, A3, DA3 = 91.1879, 127.930, .23122, .1180, .0009
YT_MZ = .934                       # misma convención que unificacion/fuerzas.py
# ---- Criterios, fijados antes de mirar los resultados ----
TOL = .003                               # margen en α_s: medida ± error teórico; se repite con .001 y .010
MU_MIN, MU_MAX = 15., 18.                # log10 de la energía de unión, GeV
AINV_MIN = 4.                            # el cálculo deja de valer si alguna intensidad pasa de 1/4
TAU_SK = 2.4e34                          # años, p→e⁺π⁰, Super-Kamiokande 2020
TAU_HK = 7.8e34                          # años, alcance de Hyper-Kamiokande (1,9 Mt·año)
G_CUERDA = 5.27e17                       # GeV; escala de cuerdas heterótica = 5,27e17·g (Kaplunovsky)

T3 = {1: (F(0), F(0)), 3: (F(1, 2), F(4, 3)), 6: (F(5, 2), F(10, 3)), 8: (F(3), F(3)), 10: (F(15, 2), F(6))}
CG = [F(0), F(2), F(3)]
SU5 = {"5": [(1, 2, F(1, 2)), (3, 1, F(-1, 3))], "10": [(1, 1, F(1)), (3, 1, F(2, 3)), (3, 2, F(1, 6))],
       "15": [(1, 3, F(1)), (3, 2, F(1, 6)), (6, 1, F(2, 3))], "24": [(8, 1, F(0)), (1, 3, F(0)), (3, 2, F(5, 6)), (3, 2, F(5, 6))],
       "35": [(1, 4, F(3, 2)), (3, 3, F(2, 3)), (6, 2, F(1, 6)), (10, 1, F(1))],
       "40": [(1, 2, F(3, 2)), (3, 2, F(1, 6)), (3, 1, F(2, 3)), (3, 3, F(2, 3)), (8, 1, F(1)), (6, 2, F(1, 6))],
       "45": [(1, 2, F(1, 2)), (3, 1, F(1, 3)), (3, 3, F(1, 3)), (3, 1, F(4, 3)), (3, 2, F(7, 6)), (6, 1, F(1, 3)), (8, 2, F(1, 2))],
       "50": [(1, 1, F(2)), (3, 1, F(1, 3)), (3, 2, F(7, 6)), (6, 3, F(1, 3)), (6, 1, F(4, 3)), (8, 2, F(1, 2))]}
INDICE = {"5": F(1, 2), "10": F(3, 2), "15": F(7, 2), "24": F(5), "35": F(14), "40": F(11), "45": F(12), "50": F(35, 2)}


def indices(r):
    d3, d2, y = r
    t2, c2 = F(d2 * (d2 * d2 - 1), 12), F(d2 * d2 - 1, 4)
    return [F(3, 5) * y * y * d3 * d2, t2 * d3, T3[d3][0] * d2], [F(3, 5) * y * y, c2, T3[d3][1]]


for k, piezas in SU5.items():            # control: cada pieza completa de SU(5) empuja por igual a las tres fuerzas
    assert [sum(indices(p)[0][i] for p in piezas) for i in range(3)] == [INDICE[k]] * 3, k

REPS = sorted({(a, b, abs(y)) for p in SU5.values() for a, b, y in p})
assert len(REPS) == 24
real = lambda r: r[2] == 0


def aporte(r, tipo):
    """(Δb, ΔB) de una copia: fermión de tipo vector (o Majorana si es real) o escalar complejo (o real)."""
    s, c = indices(r)
    m = (F(1) if real(r) else F(2)) if tipo == "f" else (F(1, 2) if real(r) else F(1))
    b = [m * (F(2, 3) if tipo == "f" else F(1, 3)) * x for x in s]
    B = [[m * (2 if tipo == "f" else 4) * s[i] * c[j] for j in range(3)] for i in range(3)]
    for i in range(3):
        B[i][i] += m * (F(10, 3) if tipo == "f" else F(2, 3)) * CG[i] * s[i]
    return np.array([float(x) for x in b]), np.array([[float(x) for x in f] for f in B])


b_SM = np.array([41 / 10, -19 / 6, -7.])
B_SM = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
_b, _B = np.array([0, -22 / 3, -11.]), np.diag([0, -34 / 3 * 4, -34 / 3 * 9])      # solo los portadores de las fuerzas
for _r, _t, _n in [((3, 2, F(1, 6)), "f", 1.5), ((3, 1, F(2, 3)), "f", 1.5), ((3, 1, F(1, 3)), "f", 1.5), ((1, 2, F(1, 2)), "f", 1.5), ((1, 1, F(1)), "f", 1.5), ((1, 2, F(1, 2)), "s", 1)]:
    _x = aporte(_r, _t); _b = _b + _n * _x[0]; _B = _B + _n * _x[1]          # tres familias (media partícula vectorial cada una) y el Higgs
assert np.allclose(_b, b_SM) and np.allclose(_B, B_SM), (_b, _B)
TOP = np.array([17 / 10, 3 / 2, 2])


def deriv(y, b, B):
    a = 1 / np.maximum(y[:, :3], .5); yt = y[:, 3]
    d = np.empty_like(y)
    d[:, :3] = -(b + np.einsum("nij,nj->ni", B, a) / (4 * math.pi) - TOP * (yt * yt)[:, None] / (16 * math.pi ** 2)) / (2 * math.pi)
    g = 4 * math.pi * a
    d[:, 3] = yt / (16 * math.pi ** 2) * (4.5 * yt * yt - .85 * g[:, 0] - 2.25 * g[:, 1] - 8 * g[:, 2])
    return d


def tramo(y, x0, x1, b, B, n, guarda):
    h = ((x1 - x0) / n)[:, None]; x = x0.copy()
    for _ in range(n):
        k1 = deriv(y, b, B); k2 = deriv(y + h / 2 * k1, b, B); k3 = deriv(y + h / 2 * k2, b, B); k4 = deriv(y + h * k3, b, B)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); x = x + h[:, 0]
        if guarda is not None: guarda.append((x, y[:, :3]))
    return y


def correr(d1, D1, m1, d2, D2, m2, ini=None, lnE0=None, n=50):
    """Devuelve (α_s exigida, log10 M_U, α_U⁻¹, vale) donde se cruzan α1 y α2. Masas en GeV; un vector por modelo."""
    N = len(m1); ini = ini or [.6 * (1 - S2) * AINV, S2 * AINV, 1 / A3, YT_MZ]
    lo = m1 <= m2
    pick = lambda a, b: np.where(lo.reshape((-1,) + (1,) * (a.ndim - 1)), a, b)
    da, Da, ma, mb = pick(d1, d2), pick(D1, D2), np.log(np.minimum(m1, m2)), np.log(np.maximum(m1, m2))
    y = np.tile(np.array(ini, float), (N, 1)); b0 = np.tile(b_SM, (N, 1)); B0 = np.tile(B_SM, (N, 1, 1))
    y = tramo(y, np.full(N, lnE0 or math.log(MZ)), ma, b0, B0, 4, None)
    y = tramo(y, ma, mb, b0 + da, B0 + Da, 3, None)
    g = [(mb, y[:, :3])]
    tramo(y, mb, np.full(N, 19 * math.log(10)), b0 + d1 + d2, B0 + D1 + D2, n, g)
    X, Y = np.array([q[0] for q in g]), np.array([q[1] for q in g])       # (paso, modelo[, 3])
    z = Y[:, :, 0] - Y[:, :, 1]
    baja = (z[:-1] > 0) & (z[1:] <= 0); hay = baja.any(0); k = baja.argmax(0); i = np.arange(N)
    f = z[k, i] / np.where(hay, z[k, i] - z[k + 1, i], 1)
    xu = X[k, i] + f * (X[k + 1, i] - X[k, i]); yu = Y[k, i] + f[:, None] * (Y[k + 1, i] - Y[k, i])
    minimo = np.minimum.accumulate(Y.min(2), 0)[k + 1, i]
    vale = hay & (minimo > AINV_MIN)
    a3inv = 1 / A3 - (yu[:, 2] - yu[:, 0])                                 # α_s⁻¹(M_Z) que cerraría el triángulo
    return np.where(vale & (a3inv > 1), 1 / np.where(a3inv > 1, a3inv, 1), np.nan), np.where(vale, xu / math.log(10), np.nan), np.where(vale, yu[:, 0], np.nan)


def vida_proton(logM, ainv):
    """p→e⁺π⁰ por los bosones de SU(5), en años, con el elemento de matriz de cálculo en red (W0) y A_L·A_S estimados."""
    mp, mpi, W0, A_L, A_S, Vud = .938272, .1349768, .110, 1.25, 2.4, .9737
    g2 = 4 * math.pi / ainv; M = 10 ** logM
    G = mp / (32 * math.pi) * (1 - (mpi / mp) ** 2) ** 2 * (g2 / M ** 2) ** 2 * (A_L * A_S * W0) ** 2 * (1 + (1 + Vud ** 2) ** 2)
    return 6.582120e-25 / G / 3.15576e7


# ---- ¿Puede desintegrarse? ¿Rompe el protón? ----
SMF = {"Q": (3, 2, F(1, 6)), "u^c": (-3, 1, F(-2, 3)), "d^c": (-3, 1, F(1, 3)), "L": (1, 2, F(-1, 2)), "e^c": (1, 1, F(1))}
PROD3 = {(1, 1): {1}, (1, 3): {3}, (1, -3): {-3}, (3, 3): {-3, 6}, (-3, -3): {3, -6}, (3, -3): {1, 8}}
p3 = lambda a, b: PROD3.get((a, b)) or PROD3.get((b, a))
p2 = lambda a, b: set(range(abs(a - b) + 1, a + b, 2))


# signo de la hipercarga cuando el color se escribe como 3 o 6 (el catálogo guarda |Y|)
SIGNO = {(3, 1, F(1, 3)): -1, (3, 1, F(4, 3)): -1, (3, 2, F(5, 6)): -1, (3, 3, F(1, 3)): -1, (6, 1, F(2, 3)): -1, (6, 2, F(1, 6)): -1, (10, 1, F(1)): -1}


def propiedades(r, tipo):
    """(puede desintegrarse en partículas conocidas, rompe el protón) contando solo acoplamientos sencillos (renormalizables)."""
    canales = set()
    for s in (1, -1):
        d3 = r[0] if real(r) or r[0] in (1, 8) else r[0] * s
        y = r[2] * s * SIGNO.get(r, 1); conj = lambda c: -c if c not in (1, 8) else c
        if tipo == "f":
            for n, (a, b, yf) in SMF.items():
                if (conj(a), b, -yf) == (d3, r[1], y): canales.add(n)
                for yh in (F(1, 2), F(-1, 2)):
                    if conj(d3) == a and r[1] in p2(b, 2) and y + yf + yh == 0: canales.add(n + "H")
        else:
            for (n, f), (m, g) in combinations(list(SMF.items()) + [(k + "'", v) for k, v in SMF.items()], 2):
                if conj(d3) in p3(f[0], g[0]) and r[1] in p2(f[1], g[1]) and y + f[2] + g[2] == 0:
                    canales.add("qq" if abs(f[0]) == abs(g[0]) == 3 else "ql" if 3 in (abs(f[0]), abs(g[0])) else "ll")
            if d3 == 1 and ((r[1] == 3 and y in (0, 1)) or (r[1] == 4 and y in (F(1, 2), F(3, 2)))): canales.add("HH")
            if r == (8, 1, F(0)): canales.add("gg")          # dos gluones, por un lazo con su acoplamiento cúbico
    return bool(canales), tipo == "s" and {"qq", "ql"} <= canales, sorted(canales)


def nombre(e):
    r, t = e
    return f"({r[0]},{r[1]},{r[2]}){'F' if t == 'f' else 'S'}"


ESP = [(r, t) for t in "fs" for r in REPS]
AP = {e: aporte(*e) for e in ESP}
PROP = {nombre(e): propiedades(*e) for e in ESP}
MALLA = np.logspace(3, 4, 4)
FINA = np.linspace(0, 1, 25)             # posición logarítmica entre 1 y 10 TeV


def interp(Z):
    """Interpola de la malla 4×4 (log M) a 25×25; las magnitudes son casi lineales en log M."""
    W = np.array([np.interp(FINA, np.linspace(0, 1, 4), np.eye(4)[k]) for k in range(4)]).T
    return np.einsum("ai,nij,bj->nab", W, Z, W)


def calcular(modelos, lote=20000):
    """modelos: lista de (e1, n1, e2, n2). Devuelve α_s, log M_U y α_U⁻¹ en la malla fina."""
    M1, M2 = (q.ravel() for q in np.meshgrid(MALLA, MALLA, indexing="ij"))
    sal = [[], [], []]
    paso = lote // 16
    for q in range(0, len(modelos), paso):
        g = modelos[q:q + paso]; n = len(g)
        d1 = np.repeat(np.array([AP[m[0]][0] * m[1] for m in g]), 16, 0); D1 = np.repeat(np.array([AP[m[0]][1] * m[1] for m in g]), 16, 0)
        d2 = np.repeat(np.array([AP[m[2]][0] * m[3] for m in g]), 16, 0); D2 = np.repeat(np.array([AP[m[2]][1] * m[3] for m in g]), 16, 0)
        for s, Z in zip(sal, correr(d1, D1, np.tile(M1, n), d2, D2, np.tile(M2, n))):
            s.append(interp(Z.reshape(n, 4, 4)))
    return [np.concatenate(s) for s in sal]


def suelo(e):
    """Masa mínima en TeV que dejan los experimentos o, donde no hay búsqueda directa, un valor prudente (ver documento)."""
    r, t = e
    if r[0] == 1: return 1.0
    return (1.5 if r[0] == 3 else 2.0) if t == "f" else 1.2


def preparar(modelos, R):
    """Máscaras que no dependen de α_s."""
    aS, mu, ai = R
    M = 10 ** FINA                                                        # TeV
    s1 = np.array([suelo(m[0]) for m in modelos]); s2 = np.array([suelo(m[2]) if m[3] else 1. for m in modelos])
    solo1 = np.array([m[3] == 0 for m in modelos])
    diag = np.zeros((25, 25), bool); diag[:, 0] = True
    nombres = [[nombre(m[0])] + ([nombre(m[2])] if m[3] else []) for m in modelos]
    col = lambda f: np.array([f(n) for n in nombres])[:, None, None]
    with np.errstate(invalid="ignore"):
        return dict(junta=~solo1[:, None, None] | diag, energia_util=(mu > MU_MIN) & (mu < MU_MAX), proton=vida_proton(mu, ai) > TAU_SK,
                    lhc=(M[None, :, None] >= s1[:, None, None]) & (M[None, None, :] >= s2[:, None, None]),
                    sin_romper_proton=col(lambda n: not any(PROP[x][1] for x in n)), se_desintegran=col(lambda n: all(PROP[x][0] for x in n)))


def embudo(aS, P, tol=TOL, centro=A3):
    """Aplica los criterios en cadena."""
    q = np.abs(aS - centro) < tol; sal = {}
    for k, v in P.items():
        q = q & v; sal[k] = q
    return sal


def ficha(m, k, R, mask):
    aS, mu, ai = R; q = mask[k]; t = vida_proton(mu[k][q], ai[k][q]); c = G_CUERDA * np.sqrt(4 * math.pi / ai[k][q])
    a, b = np.where(q); M = 10 ** FINA; f = lambda x, d: [round(float(x.min()), d), round(float(x.max()), d)]
    return dict(modelo=" + ".join(f"{n}x{nombre(e)}" for e, n in ((m[0], m[1]), (m[2], m[3])) if n), clave=[[list(map(str, m[0][0])), m[0][1], m[1]], [list(map(str, m[2][0])), m[2][1], m[3]]],
                masas1_TeV=f(M[a], 2), masas2_TeV=f(M[b], 2), log10MU=f(mu[k][q], 2), alfaU_inv=f(ai[k][q], 1),
                vida=[float(f"{t.min():.2g}"), float(f"{t.max():.2g}")], MU_entre_cuerda=f((10 ** mu[k][q] / c), 3))


hay = lambda x: x.any((1, 2))


def exacto(m, M1, M2):
    """α_s exigida, iterada hasta que la propia α_s de partida cierra el triángulo; con integración más fina."""
    d = [np.array([x]) for x in (AP[m[0]][0] * m[1], AP[m[0]][1] * m[1], M1, AP[m[2]][0] * m[3], AP[m[2]][1] * m[3], M2)]
    a = A3
    for _ in range(12):
        ini = [.6 * (1 - S2) * AINV, S2 * AINV, 1 / a, YT_MZ]
        r = correr(*d, ini=ini, n=400); a = 1 / (1 / a + 1 / r[0][0] - 1 / A3)
    return a, float(r[1][0]), float(r[2][0])


def una_clase_masa_libre():
    """Una sola clase, 1 a 6 copias, con masa libre entre 1 TeV y 10^15 GeV."""
    m = [(e, n) for e in ESP for n in range(1, 7)]; Ms = np.logspace(3, 15, 145); q = len(Ms); sal = []; juntan = 0
    for i in range(0, len(m), 72):
        g = m[i:i + 72]; k = len(g)
        d = np.repeat(np.array([AP[e][0] * n for e, n in g]), q, 0); D = np.repeat(np.array([AP[e][1] * n for e, n in g]), q, 0)
        r = [x.reshape(k, q) for x in correr(d, D, np.tile(Ms, k), 0 * d, 0 * D, np.tile(Ms, k))]
        for j, (e, n) in enumerate(g):
            ok = np.abs(r[0][j] - A3) < TOL
            if not ok.any(): continue
            juntan += 1
            bien = ok & (r[1][j] > MU_MIN) & (r[1][j] < MU_MAX); bien &= vida_proton(np.where(bien, r[1][j], 16), np.where(bien, r[2][j], 30)) > TAU_SK
            if bien.any(): sal.append(dict(modelo=f"{n}x{nombre(e)}", log10M=[round(float(np.log10(Ms[bien]).min()), 1), round(float(np.log10(Ms[bien]).max()), 1)], log10MU=[round(float(r[1][j][bien].min()), 2), round(float(r[1][j][bien].max()), 2)],
                                           vida=[float(f"{x:.2g}") for x in (lambda t: (t.min(), t.max()))(vida_proton(r[1][j][bien], r[2][j][bien]))], decae=PROP[nombre(e)][0], rompe_proton=PROP[nombre(e)][1]))
    return dict(probados=len(m), juntan=juntan, pasan=sal)


def main():
    solos = [(e, n, e, 0) for e in ESP for n in range(1, 7)]
    pares = [(a, n, b, m) for a, b in combinations(ESP, 2) for n in range(1, 5) for m in range(1, 5)]
    todos = solos + pares; R = [np.concatenate(z) for z in zip(calcular(solos), calcular(pares))]
    vale = np.isfinite(R[0]).any((1, 2)); res = dict(probados=dict(clases=len(ESP), solos=len(solos), pares=len(pares), total=len(todos), calculables=int(vale.sum())))
    todos = [t for t, v in zip(todos, vale) if v]; R = [x[vale] for x in R]; P = preparar(todos, R)
    ns = np.array([m[3] == 0 for m in todos])
    for tol in (.001, .003, .010):
        res[f"embudo_{tol}"] = {k: dict(total=int(hay(v).sum()), solos=int(hay(v)[ns].sum())) for k, v in embudo(R[0], P, tol).items()}
    E = embudo(R[0], P); fin = E["se_desintegran"]; idx = np.where(hay(fin))[0]
    res["supervivientes"] = []
    for k in idx:
        f = ficha(todos[k], k, R, fin); a, b = np.where(fin[k]); j = np.abs(R[0][k][a, b] - A3).argmin(); M = 1e3 * 10 ** FINA
        e = exacto(todos[k], M[a[j]], M[b[j]]); f["comprobacion"] = dict(M1=float(M[a[j]]), M2=float(M[b[j]]), alfa_s_exacta=e[0], log10MU=e[1], alfaU_inv=e[2]); res["supervivientes"].append(f)
    # Azar: el mismo examen con valores inventados de α_s
    cu = G_CUERDA * np.sqrt(4 * math.pi / R[2]); g = np.abs(R[1] - np.log10(cu)) < math.log10(2)
    def cuenta(c):
        x = embudo(R[0], P, TOL, c); return [int(hay(x["energia_util"]).sum()), int(hay(x["se_desintegran"]).sum()), int(hay(x["junta"] & g).sum())]
    cen = [round(.05 + .004 * i, 3) for i in range(51)]
    res["azar"] = [[c] + cuenta(c) for c in cen]; res["azar_medido"] = cuenta(A3)
    # Gravedad: que las tres se junten a menos de un factor 2 de la escala de las cuerdas
    f2 = fin & g; res["cuerdas"] = dict(junta=res["azar_medido"][2], finales=[ficha(todos[k], k, R, f2) for k in np.where(hay(f2))[0]])
    res["una_clase_masa_libre"] = una_clase_masa_libre()
    res["propiedades"] = PROP
    (DIR / "resultados_busqueda.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    r = main(); r.pop("propiedades"); print(json.dumps(r, ensure_ascii=False))
