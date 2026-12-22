"""L1 bajo la prueba más exigente: supernovas + BAO + fondo cósmico de microondas (Planck 2018, priors comprimidos).

Priors de distancia del CMB (Chen, Huang y Wang 2019, JCAP 02, 028; arXiv 1808.05724, Planck 2018 TT,TE,EE+lowE):
    R = 1,7502 ± 0,0046 · l_A = 301,471 ± 0,090 · ω_b = 0,02236 ± 0,00015, con correlaciones 0,46 / −0,66 / −0,33.
Parámetros libres: Ω_m, h, ω_b (+ α en L1; + w₀, w_a en CPL). El horizonte de sonido se integra (z* de Hu-Sugiyama,
z_d de Eisenstein-Hu). Pruebas que podrían tumbar a L1: (1) que el CMB empuje α a 0; (2) que la señal dependa de un solo
dato (jackknife de BAO); (3) que supernovas y BAO por separado pidan α incompatibles.
"""
import json, pathlib, numpy as np
from scipy.integrate import quad, cumulative_trapezoid
from scipy.optimize import minimize
import energia_oscura as eo

C = 299792.458; OG = 2.469e-5; ONU = 0.2271 * 3.046 * OG
CMB_MU = np.array([1.7502, 301.471, 0.02236]); CMB_SD = np.array([0.0046, 0.090, 0.00015])
CMB_COR = np.array([[1, 0.46, -0.66], [0.46, 1, -0.33], [-0.66, -0.33, 1]])
CMB_INV = np.linalg.inv(CMB_COR * np.outer(CMB_SD, CMB_SD))

def Ez(z, om, h, modelo, p):
    orad = (OG + ONU) / h**2
    a = 1 / (1 + z)
    return np.sqrt(om * (1 + z)**3 + orad * (1 + z)**4 + (1 - om - orad) * eo.rho_de(a, modelo, p))

def r_sonido(zx, om, h, wb, modelo, p):            # en Mpc
    f = lambda z: C / (100 * h * Ez(z, om, h, modelo, p)) / np.sqrt(3 * (1 + 3 * wb / (4 * OG) / (1 + z)))
    return quad(f, zx, 1e7, limit=400)[0]

def z_star(wb, wm):
    g1 = 0.0783 * wb**-0.238 / (1 + 39.5 * wb**0.763); g2 = 0.560 / (1 + 21.1 * wb**1.81)
    return 1048 * (1 + 0.00124 * wb**-0.738) * (1 + g1 * wm**g2)

def z_drag(wb, wm):
    b1 = 0.313 * wm**-0.419 * (1 + 0.607 * wm**0.674); b2 = 0.238 * wm**0.223
    return 1291 * wm**0.251 / (1 + 0.659 * wm**0.828) * (1 + b1 * wb**b2)

def DM(z, om, h, modelo, p):                        # Mpc
    return C / (100 * h) * quad(lambda x: 1 / Ez(x, om, h, modelo, p), 0, z, limit=400)[0]

def chi2_cmb(om, h, wb, modelo, p):
    zs = z_star(wb, om * h**2); dm = DM(zs, om, h, modelo, p)
    R = np.sqrt(om) * 100 * h * dm / C; lA = np.pi * dm / r_sonido(zs, om, h, wb, modelo, p)
    d = np.array([R, lA, wb]) - CMB_MU
    return float(d @ CMB_INV @ d)

def chi2_bao(om, h, wb, modelo, p, quitar=None):
    rd = r_sonido(z_drag(wb, om * h**2), om, h, wb, modelo, p)
    hrd = C / (100 * h) / rd
    if quitar is None:
        return eo.chi2_bao(om, hrd, modelo, p)
    keep = np.ones(len(eo.z_b), bool); keep[quitar] = False
    dm = hrd * eo.comovil(eo.z_b, om, modelo, p); dh = hrd / eo.E(eo.z_b, om, modelo, p); dv = (eo.z_b * dm**2 * dh)**(1 / 3)
    q = np.array(eo.q_b); pred = np.where(q == "DM_over_rs", dm, np.where(q == "DH_over_rs", dh, dv))
    Ci = np.linalg.inv(np.linalg.inv(eo.Cb_inv)[np.ix_(keep, keep)]); r = (eo.y_b - pred)[keep]
    return float(r @ Ci @ r)

NP = {"LCDM": 0, "L1": 1, "CPL": 2}
X0 = {"LCDM": [], "L1": [0.1], "CPL": [-0.8, -0.6]}
def ajuste(modelo, sn=True, bao=True, cmb=True, quitar=None, fijo=None):
    def f(x):
        om, h, wb = x[:3]; p = x[3:] if fijo is None else fijo
        if not (0.1 < om < 0.6 and 0.5 < h < 0.9 and 0.018 < wb < 0.027): return 1e12
        s = 0.0
        if sn: s += eo.chi2_sn(om, modelo, p)
        if bao: s += chi2_bao(om, h, wb, modelo, p, quitar)
        if cmb: s += chi2_cmb(om, h, wb, modelo, p)
        return s
    x0 = [0.31, 0.68, 0.0224] + ([] if fijo is not None else X0[modelo])
    r = minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-4, "maxiter": 8000, "maxfev": 8000})
    r = minimize(f, r.x, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-4, "maxiter": 8000, "maxfev": 8000})
    return r

if __name__ == "__main__":
    out = {}
    for m in ("LCDM", "L1", "CPL"):
        r = ajuste(m); out[m] = {"chi2": r.fun, "x": r.x.tolist()}; print(m, round(r.fun, 2), np.round(r.x, 4))
    N = len(eo.z_sn) + len(eo.z_b) + 3 + 1
    for m in out: out[m]["BIC"] = out[m]["chi2"] + (3 + NP[m] + 1) * np.log(N)
    # perfil de α con las tres sondas
    al = np.linspace(-0.2, 0.5, 29); pf = np.array([ajuste("L1", fijo=[a]).fun for a in al]); pf -= pf.min()
    dentro = al[pf <= 1]; out["L1"]["alfa_1sigma"] = [float(dentro.min()), float(dentro.max())]
    out["L1"]["dchi2_alfa0"] = float(np.interp(0.0, al, pf)); out["perfil"] = {"alfa": al.tolist(), "dchi2": pf.tolist()}
    # sondas por separado
    out["solo_SN"] = float(ajuste("L1", bao=False, cmb=False).x[3]); out["solo_BAO_CMB"] = float(ajuste("L1", sn=False).x[3])
    # jackknife: quitar cada dato BAO
    out["jackknife"] = [float(ajuste("L1", quitar=i).x[3]) for i in range(len(eo.z_b))]
    json.dump(out, open(pathlib.Path(__file__).parent / "resultados_energia_oscura_cmb.json", "w"), indent=1)
    print("α 1σ:", out["L1"]["alfa_1sigma"], " Δχ² en α=0:", round(out["L1"]["dchi2_alfa0"], 2))
    print("solo SN:", round(out["solo_SN"], 3), " BAO+CMB:", round(out["solo_BAO_CMB"], 3), " jackknife:", np.round(out["jackknife"], 3))
