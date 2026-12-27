"""¿Se unen las fuerzas? Cálculo de cómo cambian sus intensidades con la energía, con las partículas conocidas y con supersimetría.

Los coeficientes no se copian de una tabla: se deducen de la lista de partículas y se comprueban contra los publicados.
Medidas en M_Z (esquema MS-barra), Particle Data Group: α⁻¹ = 127,930 ± 0,008; sen²θ = 0,23122 ± 0,00006; α_s = 0,1180 ± 0,0009.
Uso: python unificacion/fuerzas.py   (escribe unificacion/resultados_fuerzas.json)
"""
import json, math, pathlib
from fractions import Fraction as F

DIR = pathlib.Path(__file__).resolve().parent
MZ, AINV, S2, A3 = 91.1879, 127.930, .23122, .1180
ERR = (.008, .00006, .0009)
MW, MT, V, YT_MT = 80.3625, 172.6, 246.22, .934      # GeV; yt(mt) aproximado en MS-barra
MPL, MP = 1.220890e19, .938272                        # masa de Planck y del protón, GeV
SEG_ANIO = 3.15576e7; HBAR = 6.582120e-25             # GeV·s

# Una familia: (nombre, dimensión SU(3), dimensión SU(2), hipercarga Y con Q = T3 + Y), todo en campos de mano izquierda
FAMILIA = [("Q", 3, 2, F(1, 6)), ("u^c", 3, 1, F(-2, 3)), ("d^c", 3, 1, F(1, 3)), ("L", 1, 2, F(-1, 2)), ("e^c", 1, 1, F(1))]
HIGGS = ("H", 1, 2, F(1, 2))
C_G = [F(0), F(2), F(3)]


def indices(c):
    """(S_i, C2_i): índice de Dynkin total y Casimir de un campo para U(1) normalizada, SU(2) y SU(3)."""
    _, d3, d2, y = c
    s = [F(3, 5) * y * y * d3 * d2, F(1, 2) * d3 if d2 == 2 else F(0), F(1, 2) * d2 if d3 == 3 else F(0)]
    return s, [F(3, 5) * y * y, F(3, 4) if d2 == 2 else F(0), F(4, 3) if d3 == 3 else F(0)]


def coeficientes(susy):
    """(b_i, b_ij) a uno y dos lazos (Machacek y Vaughn)."""
    b, B = [], [[F(0)] * 3 for _ in range(3)]
    fer = [indices(c) for c in FAMILIA for _ in range(3)]
    if susy:
        quir = fer + [indices(HIGGS)] * 2
        b = [-3 * C_G[i] + sum(s[i] for s, _ in quir) for i in range(3)]
        for i in range(3):
            for j in range(3):
                B[i][j] = sum(4 * s[i] * c[j] for s, c in quir)
            B[i][i] += -6 * C_G[i] ** 2 + 2 * C_G[i] * sum(s[i] for s, _ in quir)
    else:
        esc = [indices(HIGGS)]
        b = [-F(11, 3) * C_G[i] + F(2, 3) * sum(s[i] for s, _ in fer) + F(1, 3) * sum(s[i] for s, _ in esc) for i in range(3)]
        for i in range(3):
            for j in range(3):
                B[i][j] = sum(2 * s[i] * c[j] for s, c in fer) + sum(4 * s[i] * c[j] for s, c in esc)
            B[i][i] += -F(34, 3) * C_G[i] ** 2 + F(10, 3) * C_G[i] * sum(s[i] for s, _ in fer) + F(2, 3) * C_G[i] * sum(s[i] for s, _ in esc)
    return b, B


SM, MSSM = coeficientes(False), coeficientes(True)
TOP = {False: (17 / 10, 3 / 2, 2), True: (26 / 5, 6, 4)}
NUM = {k: ([float(x) for x in b], [[float(x) for x in f] for f in B]) for k, (b, B) in ((False, SM), (True, MSSM))}


def deriv(y, susy, lazos):
    """d/dlnE de (α1⁻¹, α2⁻¹, α3⁻¹, y_t)."""
    b, B = NUM[susy]; a = [1 / x for x in y[:3]]; yt = y[3]
    d = [-(b[i] + (lazos == 2) * (sum(B[i][j] * a[j] for j in range(3)) / (4 * math.pi) - TOP[susy][i] * yt * yt / (16 * math.pi ** 2))) / (2 * math.pi) for i in range(3)]
    g = [4 * math.pi * x for x in a]
    dy = yt / (16 * math.pi ** 2) * ((6 * yt * yt - 13 / 15 * g[0] - 3 * g[1] - 16 / 3 * g[2]) if susy else (4.5 * yt * yt - .85 * g[0] - 2.25 * g[1] - 8 * g[2]))
    return d + [dy]


def correr(inicio, lnE0, lnE1, susy, lazos, pasos=400):
    """Runge-Kutta de orden 4; devuelve la lista de (lnE, valores)."""
    y, h, sal = list(inicio), (lnE1 - lnE0) / pasos, [(lnE0, tuple(inicio))]
    for n in range(pasos):
        k1 = deriv(y, susy, lazos); k2 = deriv([a + h / 2 * b for a, b in zip(y, k1)], susy, lazos)
        k3 = deriv([a + h / 2 * b for a, b in zip(y, k2)], susy, lazos); k4 = deriv([a + h * b for a, b in zip(y, k3)], susy, lazos)
        y = [a + h / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(y, k1, k2, k3, k4)]
        sal.append((lnE0 + (n + 1) * h, tuple(y)))
    return sal


def en_mz(ainv=AINV, s2=S2, a3=A3):
    return [.6 * (1 - s2) * ainv, s2 * ainv, 1 / a3]


def trayectoria(ini=None, msusy=None, lazos=2, hasta=18):
    ini, lz, lf = ini or en_mz(), math.log(MZ), hasta * math.log(10)
    if msusy is None:
        return correr(ini + [YT_MT], lz, lf, False, lazos)
    t = correr(ini + [YT_MT], lz, math.log(msusy), False, lazos, 60) if msusy > MZ else [(lz, tuple(ini + [YT_MT]))]
    return t[:-1] + correr(t[-1][1], t[-1][0], lf, True, lazos)


def cruce(t, i, j):
    """(log10 E, α⁻¹) donde se cruzan las fuerzas i y j."""
    for (x0, y0), (x1, y1) in zip(t, t[1:]):
        a, b = y0[i] - y0[j], y1[i] - y1[j]
        if a * b <= 0:
            f = a / (a - b); return ((x0 + f * (x1 - x0)) / math.log(10), y0[i] + f * (y1[i] - y0[i]))


def alfa_s_exigida(msusy=None, lazos=2, ainv=AINV, s2=S2):
    """α_s(M_Z) que haría pasar las tres líneas por un punto."""
    lo, hi = .05, .2
    for _ in range(40):
        m = (lo + hi) / 2; t = trayectoria(en_mz(ainv, s2, m), msusy, lazos); x, a = cruce(t, 0, 1)
        k = min(range(len(t)), key=lambda q: abs(t[q][0] - x * math.log(10)))
        lo, hi = (m, hi) if t[k][1][2] > a else (lo, m)
    return m


def vida_proton(log10mx, ainv):
    """Orden de magnitud: τ ≈ M_X⁴/(α² m_p⁵), en años. Falta un factor nuclear que puede ser de 10 o más."""
    return (10 ** log10mx) ** 4 * ainv ** 2 / MP ** 5 * HBAR / SEG_ANIO


def main():
    pub = dict(b_SM=["41/10", "-19/6", "-7"], b_MSSM=["33/5", "1", "-3"], B_SM=[["199/50", "27/10", "44/5"], ["9/10", "35/6", "12"], ["11/10", "9/2", "-26"]],
               B_MSSM=[["199/25", "27/5", "88/5"], ["9/5", "25", "24"], ["11/5", "9", "14"]])
    calc = dict(b_SM=[str(x) for x in SM[0]], b_MSSM=[str(x) for x in MSSM[0]], B_SM=[[str(x) for x in f] for f in SM[1]], B_MSSM=[[str(x) for x in f] for f in MSSM[1]])
    assert calc == pub, calc
    n = lambda c: c[1] * c[2]
    anomalias = dict(gravedad_Y=sum(n(c) * c[3] for c in FAMILIA), Y3=sum(n(c) * c[3] ** 3 for c in FAMILIA), SU2_Y=sum(c[1] * c[3] for c in FAMILIA if c[2] == 2), SU3_Y=sum(c[2] * c[3] for c in FAMILIA if c[1] == 3))
    t3 = sum(F(1, 2) * c[1] for c in FAMILIA if c[2] == 2); q2 = t3 + sum(n(c) * c[3] ** 2 for c in FAMILIA)
    res = dict(entradas=dict(MZ=MZ, alfa_inv=AINV, sen2=S2, alfa_s=A3), coeficientes=calc, anomalias={k: str(v) for k, v in anomalias.items()}, sen2_en_la_union=str(t3 / q2),
               electrodebil=dict(rho_medido=MW ** 2 / (MZ ** 2 * (1 - S2)), error=2 * .0077 / MW * MW ** 2 / (MZ ** 2 * (1 - S2)), rho_teorico=1.01016, error_teorico=.00009))
    curvas = {}
    for nombre, ms in (("conocidas", None), ("susy_1TeV", 1e3), ("susy_10TeV", 1e4)):
        t = trayectoria(None, ms); c = {f"{i+1}{j+1}": cruce(t, i, j) for i, j in ((0, 1), (0, 2), (1, 2))}
        a = alfa_s_exigida(ms); da = max(abs(alfa_s_exigida(ms, 2, AINV, S2 + ERR[1]) - a), 1e-6)
        x, ai = c["12"]
        res[nombre] = dict(cruces=c, alfa_s_exigida=a, alfa_s_un_lazo=alfa_s_exigida(ms, 1), error_por_sen2=da, desacuerdo_sigmas=(a - A3) / math.hypot(ERR[2], da), distancia_en_el_cruce=min(t, key=lambda p: abs(p[0] - x * math.log(10)))[1][2] - ai,
                           vida_proton_anios=vida_proton(x, ai))
        curvas[nombre] = [[round(x / math.log(10), 3)] + [round(v, 3) for v in y[:3]] for x, y in t[::10]]
    res["pdg_un_lazo_sin_umbral"] = alfa_s_exigida(MZ, 1); res["pdg_dos_lazos_sin_umbral"] = alfa_s_exigida(MZ, 2)
    res["barrido_susy"] = [[ms, round(alfa_s_exigida(ms), 4)] for ms in (300, 1e3, 3e3, 1e4, 3e4, 1e5)]
    x, ai = res["susy_1TeV"]["cruces"]["12"]
    ig = math.log10(MPL / math.sqrt(ai))
    res["gravedad"] = dict(alfa_G_en_MZ=(MZ / MPL) ** 2, log10E_igual_a_la_union=ig, veces_mas_que_la_union=10 ** (ig - x))
    res["limite_MX"] = dict(vida_minima=2.4e34, log10MX=(math.log10(2.4e34 / vida_proton(0, 25)) / 4), log10MX_hyperK=(math.log10(1e35 / vida_proton(0, 25)) / 4))
    # Memoria de la huella: cuánto ajustan las medidas ln M_U si se conocieran todas las partículas intermedias (caso ideal)
    d = lambda s: cruce(trayectoria(en_mz(AINV, s), 1e3), 0, 1)[0] * math.log(10)
    sig = abs(d(S2 + ERR[1]) - d(S2 - ERR[1])) / 2
    res["memoria"] = dict(error_lnMU=sig, corrimiento_por_umbral=abs(cruce(trayectoria(None, 1e4), 0, 1)[0] - x) * math.log(10),
                          atenuacion_amplitud={str(E): 10 ** (2 * (math.log10(E) - x)) for E in (1, 1e4)})
    # Otra normalización de la hipercarga: ¿con qué factor k (5/3 en SU(5)) se juntan las tres con las partículas conocidas?
    x23, a23 = res["conocidas"]["cruces"]["23"]
    t = trayectoria(); a1 = min(t, key=lambda p: abs(p[0] - x23 * math.log(10)))[1][0]
    res["normalizacion"] = dict(k_su5=5 / 3, k_que_las_junta=5 / 3 * a1 / a23, log10E=x23)
    # Si se exige la unión en un punto, α_s fija la masa de las partículas nuevas, y con ella M_U
    lo, hi = math.log(500), math.log(2e4)
    def masa(obj):
        a, b = lo, hi
        for _ in range(30):
            m = (a + b) / 2; a, b = (m, b) if alfa_s_exigida(math.exp(m)) > obj else (a, m)
        return math.exp(m)
    res["union_exigida"] = {k: dict(masa_GeV=masa(A3 + d), log10MU=cruce(trayectoria(None, masa(A3 + d)), 0, 1)[0]) for k, d in (("menos", -ERR[2]), ("central", 0), ("mas", ERR[2]))}
    res["curvas"] = curvas
    (DIR / "resultados_fuerzas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    r = main(); r.pop("curvas"); print(json.dumps(r, ensure_ascii=False, indent=1))
