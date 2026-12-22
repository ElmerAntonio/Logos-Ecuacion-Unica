"""Teoría candidata 1 — energía oscura que «despierta» (modelo L1).

Hipótesis (N4): la energía oscura fue exactamente una constante (w = −1) en el universo temprano y empieza a
desviarse cuando la materia se diluye. Forma matemática, con UN parámetro nuevo α:
    w(a) = −1 + α·a³          (a = 1/(1+z); hoy w₀ = −1 + α)
Densidad, integrando la ecuación de continuidad ρ' = −3(1+w)ρ/a:
    ρ_DE(a)/ρ_DE,0 = exp[α(1 − a³)]
Se compara con ΛCDM (α = 0) y con la parametrización empírica CPL (w = w₀ + w_a(1 − a), dos parámetros).
Datos: supernovas Pantheon+ (1701 curvas, covarianza estadística + sistemática) y BAO de DESI DR2 (13 medidas).
"""
import json, pathlib, numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize

D = pathlib.Path(__file__).parent / "datos"
C_KMS = 299792.458
OMR = 9.0e-5                                          # radiación (fotones + neutrinos), fija

# --- supernovas ---------------------------------------------------------------------------------------
tab = np.genfromtxt(D / "Pantheon+SH0ES.dat", names=True, dtype=None, encoding="utf-8")
cov_full = np.loadtxt(D / "Pantheon+SH0ES_STAT+SYS.cov", skiprows=1)
n = int(np.sqrt(cov_full.size)); cov_full = cov_full.reshape(n, n)
sel = (tab["zHD"] > 0.01) & (tab["IS_CALIBRATOR"] == 0)
z_sn, zhel, mb = tab["zHD"][sel], tab["zHEL"][sel], tab["m_b_corr"][sel]
Cinv = np.linalg.inv(cov_full[np.ix_(sel, sel)])
sum_Ci = Cinv.sum()

# --- BAO DESI DR2 --------------------------------------------------------------------------------------
bao = [l.split() for l in open(D / "desi_gaussian_bao_ALL_GCcomb_mean.txt") if not l.startswith("#")]
z_b = np.array([float(r[0]) for r in bao]); y_b = np.array([float(r[1]) for r in bao]); q_b = [r[2] for r in bao]
Cb_inv = np.linalg.inv(np.loadtxt(D / "desi_gaussian_bao_ALL_GCcomb_cov.txt"))

ZG = np.concatenate([[0.0], np.geomspace(1e-4, 2.5, 4000)])

def rho_de(a, modelo, p):
    if modelo == "LCDM": return np.ones_like(a)
    if modelo == "L1":   return np.exp(p[0] * (1 - a**3))
    if modelo == "CPL":  w0, wa = p; return a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a))

def E(z, om, modelo, p):
    a = 1 / (1 + z)
    return np.sqrt(om * (1 + z)**3 + OMR * (1 + z)**4 + (1 - om - OMR) * rho_de(a, modelo, p))

def comovil(z, om, modelo, p):           # ∫ dz/E, en unidades de c/H0
    I = cumulative_trapezoid(1 / E(ZG, om, modelo, p), ZG, initial=0)
    return np.interp(z, ZG, I)

def chi2_sn(om, modelo, p):
    dl = (1 + zhel) * comovil(z_sn, om, modelo, p)
    r = mb - 5 * np.log10(dl)
    s = Cinv @ r
    return float(r @ s - s.sum()**2 / sum_Ci)          # M (y H0) marginalizados analíticamente

def chi2_bao(om, h_rd, modelo, p):         # h_rd = c/(H0·r_d)
    dm = h_rd * comovil(z_b, om, modelo, p); dh = h_rd / E(z_b, om, modelo, p)
    dv = (z_b * dm**2 * dh) ** (1 / 3)
    pred = np.where(np.array(q_b) == "DM_over_rs", dm, np.where(np.array(q_b) == "DH_over_rs", dh, dv))
    r = y_b - pred
    return float(r @ Cb_inv @ r)

NPAR = {"LCDM": 0, "L1": 1, "CPL": 2}
def ajustar(modelo):
    k = NPAR[modelo]
    f = lambda x: chi2_sn(x[0], modelo, x[2:2 + k]) + chi2_bao(x[0], x[1], modelo, x[2:2 + k])
    x0 = [0.31, 29.0] + {"LCDM": [], "L1": [0.1], "CPL": [-0.9, -0.3]}[modelo]
    best = min((minimize(f, np.array(x0) + d, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 20000})
                for d in (0, 0.02, -0.02)), key=lambda r: r.fun)
    return best

def perfil_alfa(alfas):
    out = []
    for al in alfas:
        f = lambda x: chi2_sn(x[0], "L1", [al]) + chi2_bao(x[0], x[1], "L1", [al])
        out.append(minimize(f, [0.31, 29.0], method="Nelder-Mead").fun)
    return np.array(out)

if __name__ == "__main__":
    N = len(z_sn) + len(z_b) + 1                      # +1 por M marginalizado
    res = {}
    for m in ("LCDM", "L1", "CPL"):
        r = ajustar(m); k = 2 + NPAR[m] + 1
        res[m] = {"chi2": r.fun, "param": r.x.tolist(), "k": k, "BIC": r.fun + k * np.log(N), "AIC": r.fun + 2 * k}
        print(m, f"χ² = {r.fun:.2f}", "parámetros:", np.round(r.x, 4))
    al = np.linspace(-0.4, 0.6, 41); pf = perfil_alfa(al)
    pf -= pf.min(); dentro = al[pf <= 1]
    res["L1"]["alfa_1sigma"] = [float(dentro.min()), float(dentro.max())]
    res["perfil"] = {"alfa": al.tolist(), "dchi2": pf.tolist()}
    res["N"] = N
    json.dump(res, open(pathlib.Path(__file__).parent / "resultados_energia_oscura.json", "w"), indent=1)
    print("α (1σ):", res["L1"]["alfa_1sigma"])
    print("Δχ² L1−ΛCDM =", round(res["L1"]["chi2"] - res["LCDM"]["chi2"], 2), " ΔBIC =", round(res["L1"]["BIC"] - res["LCDM"]["BIC"], 2))
    print("Δχ² CPL−ΛCDM =", round(res["CPL"]["chi2"] - res["LCDM"]["chi2"], 2), " ΔBIC =", round(res["CPL"]["BIC"] - res["LCDM"]["BIC"], 2))
