"""Cálculos sobre once propuestas de gravedad cuántica y qué parejas caben juntas (docs/tesis/ORDEN_Y_NUMERO.md).

Uso: python teoria/union_gravedad.py   (4 s; escribe teoria/resultados_union_gravedad.json)
"""
import json, math, itertools, numpy as np
from scipy.special import gamma, gammaln
from scipy.optimize import brentq
from scipy.integrate import quad
import scipy.constants as C
g = np.random.default_rng(2026); R = {}
lP = math.sqrt(C.hbar * C.G / C.c**3); EP = math.sqrt(C.hbar * C.c**5 / C.G) / C.e / 1e9; yr = 3.15576e7

# 1. Orden + número = geometría: puntos al azar en un diamante causal de d dimensiones; solo se conserva «quién va antes de quién»
def diamante(d, n):                       # entre (−1/2, 0) y (+1/2, 0), tiempo propio 1
    P = np.empty((0, d))
    while len(P) < n:
        x = g.uniform(-.5, .5, (40 * n, d)); r = np.sqrt((x[:, 1:]**2).sum(1)); P = np.vstack([P, x[abs(x[:, 0]) + r < .5]])
    return P[:n][np.argsort(P[:n, 0])]
def orden(P):
    dt = P[None, :, 0] - P[:, None, 0]; dx2 = ((P[None, :, 1:] - P[:, None, 1:])**2).sum(2)
    return (dt > 0) & (dt**2 > dx2)
f_mm = lambda d: gamma(d + 1) * gamma(d / 2) / (4 * gamma(1.5 * d))      # ⟨C2⟩/N² (Myrheim 1978, Meyer 1988)
R["dimension"] = {}
for d in (2, 3, 4):
    v = []
    for _ in range(20):
        n = 1000; A = orden(diamante(d, n)); v.append(brentq(lambda x: f_mm(x) - A.sum() / (n * (n - 1)), 1.01, 8))
    R["dimension"][d] = [float(np.mean(v)), float(np.std(v))]
# control: el mismo número de puntos con orden al azar (no viene de ningún espacio-tiempo)
A = np.triu(g.random((1000, 1000)) < 0.1, 1)
for k in range(1000):
    A[:, :] |= np.outer(A[:, k], A[k])
R["control_orden_al_azar"] = float(brentq(lambda x: f_mm(x) - min(A.sum() / (1000 * 999), .4999), 1.01, 30))

# 2. El tiempo sale del orden: la cadena más larga entre dos sucesos crece en proporción al tiempo propio (2 dimensiones, constante exacta 2)
def cadena(A):
    n = len(A); L = np.ones(n, int)
    for j in range(n):
        p = A[:j, j]
        if p.any(): L[j] = L[:j][p].max() + 1
    return L.max()
R["cadena_2d"] = {}
for n in (250, 1000, 4000):                 # n ∝ volumen ∝ (tiempo propio)²
    R["cadena_2d"][n] = float(np.mean([cadena(orden(diamante(2, n))) for _ in range(6)]) / math.sqrt(n))

# 3. Sin observador privilegiado: red cuadrada frente a puntos al azar, vistos por un observador a velocidad v (huecos vacíos)
def hueco(P, v):                            # fracción de celdas (de área 4) vacías en el sistema del observador en movimiento
    ga = 1 / math.sqrt(1 - v * v); t = ga * (P[:, 0] - v * P[:, 1]); x = ga * (P[:, 1] - v * P[:, 0])
    k = (abs(t) < 30) & (abs(x) < 30); H, _, _ = np.histogram2d(t[k], x[k], bins=30, range=[[-30, 30]] * 2); return float((H == 0).mean())
M = 420; red = np.stack(np.meshgrid(np.arange(-M, M) + .5, np.arange(-M, M) + .5), -1).reshape(-1, 2); azar = g.uniform(-M, M, (4 * M * M, 2))
R["huecos"] = {str(v): {"red": hueco(red, v), "azar": hueco(azar, v)} for v in (0, .6, .9, .99)}; R["huecos"]["esperado_azar"] = math.exp(-4)

# 4. Dimensión espectral: cuántas direcciones «siente» una partícula difundiendo a escala s
def Ds(F, dim, s):                          # P = ∫ k^(dim−1) e^(−sF); D = 2 s ⟨F⟩
    k = np.exp(np.linspace(-30, 30, 60001)); w = k**dim * np.exp(-s * F(k)); return float(2 * s * (w * F(k)).sum() / w.sum())
R["dimension_espectral"] = {}
for s in (1e6, 1, 1e-6, 1e-12):
    R["dimension_espectral"][str(s)] = {"seguridad_asintotica p²+p⁴": Ds(lambda p: p**2 + p**4, 4, s), "Horava z=3": 1 + Ds(lambda k: k**2 + k**6, 3, s)}

# 5. Lazos: valor de γ necesario para que el conteo dé S = A/4 (dos recuentos publicados)
def lado(gm, peso): return sum(peso(j / 2) * math.exp(-2 * math.pi * gm * math.sqrt(j / 2 * (j / 2 + 1))) for j in range(1, 400)) - 1
R["gamma_lazos"] = {"2j+1": brentq(lambda x: lado(x, lambda j: 2 * j + 1), .05, 1), "2": brentq(lambda x: lado(x, lambda j: 2), .05, 1)}
R["area_minima_m2"] = 8 * math.pi * R["gamma_lazos"]["2j+1"] * math.sqrt(3) / 2 * lP**2

# 6. Tamaño de Λ por fluctuación de Poisson: δΛ ~ 8πα/√V
om, h, H0 = .3153, .6736, 67.36e3 / 3.0856775814913673e22
a = np.linspace(1e-6, 1, 400001); am = (a[1:] + a[:-1]) / 2; da = a[1] - a[0]
H = H0 * np.sqrt(om * am**-3 + 9.2e-5 * am**-4 + 1 - om); deta = C.c * da / (am**2 * H); eta = np.cumsum(deta)
V = float((4 * math.pi / 3 * (eta[-1] - eta)**3 * am**4 * deta).sum()); Lam = 3 * (1 - om) * H0**2 / C.c**2
R["Lambda"] = {"V_en_Planck": V / lP**4, "1/raizV": lP**2 / math.sqrt(V), "Lambda_medida_lP2": Lam * lP**2, "alfa_para_igualar": Lam * math.sqrt(V) / (8 * math.pi)}

# 7. Retraso de la luz si la violación de Lorentz fuera lineal en la escala de Planck: GRB 221009A (z = 0,151), 1 TeV
I = quad(lambda z: (1 + z) / math.sqrt(om * (1 + z)**3 + 1 - om), 0, .151)[0]
R["retraso_s"] = {"E_QG=E_P": 1e3 / EP * I / H0, "E_QG=10E_P": 1e2 / EP * I / H0}

# 8. Corrección cuántica a Newton (Donoghue; 41/10π, Bjerrum-Bohr y otros 2003)
R["correccion_newton"] = {f"{r} m": 41 / (10 * math.pi) * (lP / r)**2 for r in (52e-6, 1e-15)}

# 9. Einstein desde la entropía: δQ = T dS con η = k/4ℓ_P² da 2πk/(ħcη) = 8πG/c⁴
eta_ = C.k / (4 * lP**2); R["jacobson"] = (2 * math.pi * C.k / (C.hbar * C.c * eta_)) / (8 * math.pi * C.G / C.c**4)

# 10. Page y Wootters: estado global quieto, evolución vista desde dentro
n = 16; E = np.array([0, 1, 3]); psi = np.array([1, 1j, .5]); psi = psi / np.linalg.norm(psi)
Hs = np.diag(E); k = np.arange(n); Fq = np.exp(2j * np.pi * np.outer(k, k) / n) / math.sqrt(n); Hc = Fq @ np.diag(np.where(k == 0, 0, k - n).astype(float)) @ Fq.conj().T
t = 2 * np.pi * k / n; Psi = sum(np.kron(np.eye(n)[i], np.exp(-1j * E * t[i]) * psi) for i in range(n)) / math.sqrt(n)
Ht = np.kron(Hc, np.eye(3)) + np.kron(np.eye(n), Hs)
fid = [abs(np.vdot(np.exp(-1j * E * t[i]) * psi, Psi.reshape(n, 3)[i] * math.sqrt(n))) for i in range(n)]
R["page_wootters"] = {"norma_H_Psi": float(np.linalg.norm(Ht @ Psi)), "fidelidad_minima": float(min(fid)), "solape_inicial_en_t4": float(abs(np.vdot(psi, Psi.reshape(n, 3)[4] * math.sqrt(n))))}

# 11. «Gato»: cociente entre decoherencia y relajación (Zurek 2003, ec. 5.38), separación 1 cm
R["decoherencia"] = {f"{m} kg, {T} K": (1e-2 / (C.hbar / math.sqrt(2 * m * C.k * T)))**2 for m, T in ((1e-3, 300), (70, 300))}

# 12. ¿Cuáles caben juntas? Compromisos de cada propuesta (lectura estricta). None = no se pronuncia.
prop = ["geometría cuántica", "Lorentz exacta", "continuo fundamental", "solo 4 dimensiones", "Λ fluctúa", "estado global sin tiempo"]
T = {"Cuerdas": (1, 1, 1, 0, 0, None), "Lazos": (1, None, 0, 1, None, 1), "Seguridad asintótica": (1, 1, 1, 1, 0, None), "Triangulaciones causales": (1, None, 1, 1, 0, None),
     "Conjuntos causales": (1, 1, 0, None, 1, 0), "Hořava-Lifshitz": (1, 0, 1, 1, 0, 0), "Termodinámica (Jacobson)": (None, 1, None, None, None, None),
     "Holografía / Verlinde": (None, None, None, None, 0, None), "Gravedad clásica (Oppenheim)": (0, 1, 1, 1, None, 0), "Colapso gravitatorio (L3)": (0, None, None, None, None, None), "Page-Wootters": (None, None, None, None, None, 1)}
def maximos(T):
    N = list(T); ok = lambda s: all(len({T[x][i] for x in s} - {None}) < 2 for i in range(len(prop)))
    S = [set(s) for r in range(1, len(N) + 1) for s in itertools.combinations(N, r) if ok(s)]
    return sorted([sorted(s) for s in S if not any(s < u for u in S)], key=len, reverse=True)
R["maximos_estricta"] = maximos(T)
W = dict(T); W["Conjuntos causales"] = (1, 1, None, None, None, None); W["Lazos"] = (1, None, None, 1, None, None)   # lo discreto como herramienta, Λ sin decidir
R["maximos_amplia"] = maximos(W); R["n_parejas_incompatibles"] = sum(any(None not in (T[x][i], T[y][i]) and T[x][i] != T[y][i] for i in range(6)) for x, y in itertools.combinations(T, 2)); R["n_parejas"] = math.comb(len(T), 2)
from pathlib import Path
with open(Path(__file__).parent / "resultados_union_gravedad.json", "w", encoding="utf-8") as f: json.dump(R, f, ensure_ascii=False, indent=1, default=float)
print(json.dumps(R, ensure_ascii=False, indent=1, default=float))
