"""Extremos exactos del factor de Bayes de la red estructurada (red/red_estructurada.py, opciones por defecto).

La red solo daba envolventes por muestreo y avisaba que no calculaba los extremos globales para rangos restringidos.
Aquí se calculan. Con las opciones por defecto,
    P(e | H) = Σ_{b,c,f} w_H(b,c,f) · A(c,f) · B(b,c),
donde w_H depende de los 7 parámetros propios de H, y A y B de parámetros compartidos. El cociente es una función
lineal-fraccionaria (monótona) de cada parámetro por separado, así que sus extremos están en los vértices. Para vértices
fijos de SP, M_soc y E2, cada A(c,f) recorre su intervalo de forma independiente, y cada B(b,c) también: basta enumerar
64 · 2⁴ · 2⁶ = 65 536 vectores compartidos y 2⁷ vértices por hipótesis. N1; los rangos no son estimaciones históricas.
"""
import itertools
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from red import red_estructurada as re_

ESTADOS = [(b, c, f) for b in range(3) for c in (0, 1) for f in (0, 1)]


def pesos_h(rango):
    """Vértices de los 7 parámetros propios de una hipótesis → pesos de los 12 estados (b, c, f)."""
    filas = []
    for fb, fb2, co, brecha, cs, fp0, fp1 in itertools.product(rango, repeat=7):
        pb = (fb, (1 - fb) * fb2, (1 - fb) * (1 - fb2))
        pc = (co + (1 - co) * brecha, co, cs)
        filas.append([pb[b] * (pc[b] if c else 1 - pc[b]) * ((fp0, fp1)[c] if f else 1 - (fp0, fp1)[c])
                      for b, c, f in ESTADOS])
    return np.array(filas)


def compartidos(rango):
    """Vectores L(b, c, f) = A(c, f) · B(b, c) en los vértices de los parámetros compartidos."""
    lo, hi = rango
    B = np.array(list(itertools.product(rango, repeat=6))).reshape(-1, 3, 2)      # P(tumba «fuerte» | b, c)
    Ls = []
    for sp, m, e00, e01, e10, e11 in itertools.product(rango, repeat=6):
        e2 = ((e00, e01), (e10, e11))
        g = lambda f, v: (sp * e2[f][1] + (1 - sp) * e2[f][0]) * v * (1 - (1 - m) * (1 - v))   # E1 y E4 en el mismo extremo
        cotas = [(g(f, lo), g(f, hi)) for f in (0, 1)]
        for a00, a01, a10, a11 in itertools.product((0, 1), repeat=4):
            A = ((cotas[0][a00], cotas[1][a01]), (cotas[0][a10], cotas[1][a11]))
            Ls.append(np.stack([B[:, b, c] * A[c][f] for b, c, f in ESTADOS], axis=1))
    return np.concatenate(Ls)


def extremos(rango_t, rango_n=None, rango_comp=None):
    """Mínimo y máximo globales de BF(T₁ : rival) cuando cada parámetro puede tomar cualquier valor de su rango."""
    rango_n = rango_n or rango_t
    L = compartidos(rango_comp or rango_t)
    pt, pn = L @ pesos_h(rango_t).T, L @ pesos_h(rango_n).T
    return float((pt.min(1) / pn.max(1)).min()), float((pt.max(1) / pn.min(1)).max())


def testigo(rango):
    """Parámetros concretos que alcanzan el máximo, para evaluarlos con el código original de la red."""
    L = compartidos(rango)
    pt, pn = L @ pesos_h(rango).T, L @ pesos_h(rango).T
    i = int((pt.max(1) / pn.min(1)).argmax())
    vt = list(itertools.product(rango, repeat=7))[int(pt[i].argmax())]
    vn = list(itertools.product(rango, repeat=7))[int(pn[i].argmin())]
    p = {k: rango[1] for k in re_.claves(re_.opciones())}
    for h, v in (("T1", vt), ("N1_psicologico", vn)):
        nombres = ("FB_vacia|%s", "FB_ocupada_resto|%s", "C_ocupada|%s", "C_brecha_vacia|%s", "C_sin_tumba|%s", "FP|%s|0", "FP|%s|1")
        p.update({n % h: x for n, x in zip(nombres, v)})
    # Los índices siguen el orden de compartidos(): 64 vértices de (SP, M, E2) × 16 de A × 64 de B.
    ext, resto = divmod(i, 16 * 64)
    ia, ib = divmod(resto, 64)
    sp, m, e00, e01, e10, e11 = list(itertools.product(rango, repeat=6))[ext]
    A = np.reshape(list(itertools.product((0, 1), repeat=4))[ia], (2, 2))
    B = np.reshape(list(itertools.product(rango, repeat=6))[ib], (3, 2))
    p.update({"SP_fiel": sp, "M_soc": m, "E2|0|0": e00, "E2|0|1": e01, "E2|1|0": e10, "E2|1|1": e11})
    for c, f in itertools.product((0, 1), repeat=2):
        p[f"E4_extra|{c}|{f}"] = p[f"E1|{c}|{f}|0"] = p[f"E1|{c}|{f}|1"] = rango[A[c, f]]
    for (b, nb), c, d in itertools.product(enumerate(re_.TUMBAS), (0, 1), (0, 1)):
        p[f"E3_fuerte|{nb}|{c}|{d}"] = B[b, c]
    return p


def bf_original(p):
    opt = re_.opciones()
    return (re_.resumen(p.__getitem__, "T1", opt)["conjunto"]
            / re_.resumen(p.__getitem__, "N1_psicologico", opt)["conjunto"])


def muestreo(rango, n=256, semilla=62026):
    """La envolvente que daba la red hasta ahora (hipercubo latino), para el primer rival."""
    opt = re_.opciones()
    r = {k: rango for k in re_.claves(opt)}
    v = [np.exp(re_.evaluar(p.__getitem__, opt, "fuerte")["N1_psicologico"][0]) for p in re_.lhs(r, n, semilla)]
    return float(min(v)), float(max(v))


def escalada(rango, semillas=6):
    """Comprobación independiente: ascenso por coordenadas entre vértices usando el código original de la red."""
    opt = re_.opciones()
    ks = [k for k in re_.claves(opt) if "N2_" not in k and "N3_" not in k]
    mejor = 0.0
    for s in range(semillas):
        rng = np.random.default_rng(s)
        p = {k: rango[int(rng.integers(2))] for k in ks}
        v, sube = bf_original(p), True
        while sube:
            sube = False
            for k in ks:
                q = dict(p); q[k] = rango[0] if p[k] == rango[1] else rango[1]
                w = bf_original(q)
                if w > v * (1 + 1e-12):
                    p, v, sube = q, w, True
        mejor = max(mejor, v)
    return mejor


def cota_por_estado(p, opt):
    """max P(l | T₁)/P(l | rival) sobre los estados latentes: ningún conjunto de testimonios puede superarlo."""
    t = {e: w for e, w in re_.latentes(p.__getitem__, "T1", opt)}
    n = {e: w for e, w in re_.latentes(p.__getitem__, "N1_psicologico", opt)}
    return max(t[e] / n[e] for e in t)


if __name__ == "__main__":
    for h in (0.4, 0.3, 0.2, 0.1, 0.05, 0.02):
        r = (0.5 - h, 0.5 + h)
        print(f"rango {r[0]:.2f}-{r[1]:.2f}: exacto {extremos(r)} · muestreo {muestreo(r)} · escalada {escalada(r, 3):.4g} · testigo {bf_original(testigo(r)):.6g}")
