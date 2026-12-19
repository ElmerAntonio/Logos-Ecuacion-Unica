"""Análisis multidimensional (Λ, Q) — diseño de Gemini, ronda 4.

Modelo de juguete, declarado como tal: física temprana fija (Ωm h², f_b, T(k)),
universo plano materia + Λ con Λ > 0. Se barren f_Λ = ρ_Λ/ρ_Λ0 y f_Q = Q/Q0.
Salidas: degeneración exacta f_Λ ∝ f_Q³, envolvente Γ-minimax de la fracción
viable bajo cuatro familias de priors, tipicidad de (1, 1) y ensanchamiento 1D→2D.
"""
import json, numpy as np
from scipy.integrate import quad
from scipy.special import erfc

OM0, OL0 = 0.31, 0.69
DELTA_C = 1.686

def D_inf(fL):
    """Factor de crecimiento asintótico (a → ∞) normalizado a D ≈ a en a → 0 (integral de Heath)."""
    L = fL * OL0
    E = lambda a: np.sqrt(OM0 / a**3 + L)
    # D(a) = 2.5 Ωm E(a) ∫0^a da'/(a' E)^3 ; cuando a → ∞, E → √L
    I, _ = quad(lambda a: 1 / (a * E(a))**3, 0, np.inf, limit=400)
    return 2.5 * OM0 * np.sqrt(L) * I

def D_hoy():
    E = lambda a: np.sqrt(OM0 / a**3 + OL0)
    I, _ = quad(lambda a: 1 / (a * E(a))**3, 0, 1)
    return 2.5 * OM0 * E(1) * I

# σ(M) a z = 0 en nuestro universo (valores aproximados de un espectro ΛCDM con σ8 ≈ 0,81; M en M☉)
M_tab = np.array([1e9, 1e10, 1e11, 1e12, 1e13, 1e14, 1e15])
s_tab = np.array([4.6, 3.9, 3.1, 2.4, 1.7, 1.1, 0.6])
sigma0 = lambda M: np.exp(np.interp(np.log(M), np.log(M_tab), np.log(s_tab)))

d1 = D_inf(1.0); crec_futuro = d1 / D_hoy()
exps = [np.log(D_inf(f) / d1) / np.log(f) for f in (10.0, 1e3, 1e6)]

def P_obs(fL, fQ, fQmin=0.03, G0t=1e-3):
    amp = crec_futuro * fQ * (fL / 1.0) ** (-1 / 3)        # σ∞ ∝ f_Q · f_Λ^(−1/3)
    F = lambda M: erfc(DELTA_C / (np.sqrt(2) * sigma0(M) * amp))
    F_col = F(1e9) - F(1e13)                              # masa en halos que pueden formar discos (Press–Schechter)
    enfria = 1 / (1 + (fQmin / fQ) ** 4)                  # piso de enfriamiento radiativo (Tegmark–Rees, umbral variable)
    S = np.exp(-G0t * fQ ** 3.5)                          # supervivencia planetaria: Γ ∝ n* v ∝ f_Q³ · f_Q^½
    return F_col * enfria * S

lL = np.linspace(-3, 6, 361); lQ = np.linspace(-3, 3, 241)
LL, QQ = np.meshgrid(lL, lQ, indexing="ij"); fL, fQ = 10**LL, 10**QQ
dlL, dlQ = lL[1] - lL[0], lQ[1] - lQ[0]

resultados = []
for fQmin in (1e-2, 1e-1):
    for G0t in (1e-4, 1e-3, 1e-2):
        P = P_obs(fL, fQ, fQmin, G0t)
        jac = np.log(10)**2 * fL * fQ                     # d f_Λ d f_Q = ln10² f_Λ f_Q dlog dlog
        W = {}
        for FL in (1e4, 1e120):                           # π1: lineal-lineal (fuera de la malla P_obs ≈ 0)
            W[f"π1 lineal-lineal, F_Λ=1e{int(np.log10(FL))}"] = (P * jac).sum() * dlL * dlQ / (FL * 1e3)
        W["π2 log-log (Jeffreys)"] = P.mean()             # uniforme en la malla logarítmica
        for FL in (1e4, 1e120):                           # π3: Weinberg mixto
            W[f"π3 Weinberg, F_Λ=1e{int(np.log10(FL))}"] = (P * np.log(10) * fL).sum() * dlL * dlQ / (FL * (lQ[-1] - lQ[0]))
        for mu in (0, 120):                               # π4: gaussiano ancho en log f_Λ × log-uniforme en f_Q
            for sg in (5, 15):
                g = np.exp(-0.5 * ((LL - mu) / sg) ** 2) / (sg * np.sqrt(2 * np.pi))
                W[f"π4 gauss μ={mu}, σ={sg}"] = (P * g).sum() * dlL * dlQ / (lQ[-1] - lQ[0])
        # tipicidad de (1,1) bajo π2: percentil marginal en log f_Λ y en log f_Q
        post = P / P.sum()
        pct_L = post[lL < 0].sum(); pct_Q = post[:, lQ < 0].sum()
        # ensanchamiento 1D → 2D
        iq0 = np.argmin(abs(lQ))
        corte = P[:, iq0] >= 0.5 * P[:, iq0].max()
        libre = (P >= 0.5 * P.max()).any(axis=1)
        resultados.append({"fQmin": fQmin, "G0t": G0t, "W": W,
                           "log10_Wmax_Wmin": float(np.log10(max(W.values()) / max(min(W.values()), 1e-300))),
                           "percentil_logfL": float(pct_L), "percentil_logfQ": float(pct_Q),
                           "ancho_1D_dex": float(corte.sum() * dlL), "ancho_2D_dex": float(libre.sum() * dlL)})

# comprobación numérica de la degeneración: P_obs constante a lo largo de f_Λ = f_Q³
deg = [float(P_obs(q**3, q, 1e-9, 0.0)) for q in (0.5, 1, 2, 4)]

out = {"exponentes_Dinf": exps, "crec_futuro_D_inf_sobre_D_hoy": crec_futuro, "degeneracion_P": deg, "escenarios": resultados}
json.dump(out, open("lambda_q.json", "w"), ensure_ascii=False, indent=1)
print("exponentes D∞:", [round(e, 4) for e in exps], " D∞/D0 =", round(crec_futuro, 3))
print("degeneración:", [round(d, 6) for d in deg])
for r in resultados:
    print(f"fQmin={r['fQmin']:.0e} Γt={r['G0t']:.0e}  log10(Wmax/Wmin)={r['log10_Wmax_Wmin']:.0f}  pct(fΛ)={r['percentil_logfL']:.2f} pct(fQ)={r['percentil_logfQ']:.2f}  1D={r['ancho_1D_dex']:.1f} dex 2D={r['ancho_2D_dex']:.1f} dex")
