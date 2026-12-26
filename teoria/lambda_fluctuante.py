"""Λ fluctuante («siempre presente», Modelo 1 de Das, Nasiri y Yazdi, arXiv:2304.03819) frente a DESI DR2 y al fondo cósmico.

Unidades: ħ = c = 1, longitudes en unidades de 1/H* con H*² = 8πG·ρ_m0/3 (así Ω_m h² no interviene en la forma de E(z)).
Λ_i = 8πα·Σ√ΔV·ξ / V, con V el volumen (4D) del cono de luz pasado; en estas unidades 8πα/√V se escribe con G = ℓ_P² ya incluido:
δΛ·√V = 8πα es adimensional, de modo que no aparece ninguna escala más.
Uso: python teoria/lambda_fluctuante.py CARPETA_DEL_REPOSITORIO [HISTORIAS_POR_ALFA] [SEMILLA]   (escribe lambda_SEMILLA.json donde se ejecuta)
resultados_lambda_fluctuante.json reúne tres corridas de 34 000 historias por α, con semillas 1, 10000001 y 20000001.
"""
import sys, json, numpy as np
rep = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
z_b, y_b, q_b = [], [], []
for l in open(rep + "/teoria/datos/desi_gaussian_bao_ALL_GCcomb_mean.txt"):
    if l[0] != "#":
        a, b, c = l.split(); z_b.append(float(a)); y_b.append(float(b)); q_b.append(c)
z_b, y_b, q_b = np.array(z_b), np.array(y_b), np.array(q_b)
Ci = np.linalg.inv(np.loadtxt(rep + "/teoria/datos/desi_gaussian_bao_ALL_GCcomb_cov.txt"))
DMS, SDMS = 94.32, 0.10          # D_M(z*)/r_d: 100θ* = 1,04110 (Planck 2018) y r_d/r* = 1,0184
r_eq = 1 / 3400.                 # ρ_r/ρ_m hoy
a = np.exp(np.linspace(np.log(1e-4), 0, 3001)); da = np.diff(a)
ib = np.array([np.argmin(abs(a - 1 / (1 + z))) for z in z_b]); ist = np.argmin(abs(a - 1 / 1090.))

def chi2(dist, H):
    """dist: distancia comóvil acumulada τ(a) [n, na]; H: H(a). Escala libre q = c/(H* r_d). Devuelve χ² BAO y χ² BAO + acústico."""
    dm = dist[:, -1:] - np.stack([np.array([np.interp(1 / (1 + z), a, d) for z in z_b]) for d in dist])
    dh = 1 / np.stack([np.array([np.interp(1 / (1 + z), a, h) for z in z_b]) for h in H])
    dv = (z_b * dm**2 * dh)**(1 / 3)
    p = np.where(q_b == "DM_over_rs", dm, np.where(q_b == "DH_over_rs", dh, dv))
    app = np.einsum("ni,ij,nj->n", p, Ci, p); apy = p @ Ci @ y_b; yy = y_b @ Ci @ y_b
    c1 = yy - apy**2 / app
    s = dist[:, -1] - dist[:, ist]
    app2 = app + s**2 / SDMS**2; apy2 = apy + s * DMS / SDMS**2
    return c1, yy + DMS**2 / SDMS**2 - apy2**2 / app2

def historias(alfa, n, semilla):
    g = np.random.default_rng(semilla)
    rho = lambda x: x**-3 + r_eq * x**-4
    vivo = np.ones(n, bool); S = np.zeros(n); L = np.zeros(n); tau = np.full(n, 2 * np.sqrt(a[0] + r_eq) - 2 * np.sqrt(r_eq))
    # integrales V_j = ∫ dτ a⁴ τ^(3-j), arrancan con radiación + materia
    x = np.linspace(1e-9, a[0], 4001); tx = 2 * np.sqrt(x + r_eq) - 2 * np.sqrt(r_eq); w = x**4 / np.sqrt(x + r_eq)
    I = [np.full(n, np.trapezoid(w * tx**k, x)) for k in range(4)]
    V = 4 * np.pi / 3 * (tau**3 * I[0] - 3 * tau**2 * I[1] + 3 * tau * I[2] - I[3])
    T = np.empty((n, len(a)), np.float32); H = np.empty_like(T); O = np.empty_like(T)
    T[:, 0] = tau; H[:, 0] = np.sqrt(rho(a[0])); O[:, 0] = 0
    for i in range(1, len(a)):
        am = np.sqrt(a[i] * a[i - 1]); h2 = rho(am) + L / 3; vivo &= h2 > 0
        dt = da[i - 1] / (am**2 * np.sqrt(np.where(vivo, h2, 1)))
        tm = tau + dt / 2; tau = tau + dt
        for k in range(4): I[k] += dt * am**4 * tm**k
        Vn = 4 * np.pi / 3 * (tau**3 * I[0] - 3 * tau**2 * I[1] + 3 * tau * I[2] - I[3])
        S += 8 * np.pi * alfa * np.sqrt(np.maximum(Vn - V, 0)) * g.standard_normal(n); V = Vn; L = S / V
        h2 = rho(a[i]) + L / 3; vivo &= h2 > 0
        T[:, i] = tau; H[:, i] = np.sqrt(np.where(vivo, h2, 1)); O[:, i] = L / 3 / np.where(vivo, h2, 1)
    return vivo, T, H, O

def lcdm(ol_sobre_om):
    H = np.sqrt(a**-3 + r_eq * a**-4 + ol_sobre_om); f = 1 / (a**2 * H)
    # integración fina en log a
    la = np.log(a); g_ = f * a; T = np.concatenate([[0], np.cumsum((g_[1:] + g_[:-1]) / 2 * np.diff(la))])
    return T[None], H[None]
om = np.linspace(0.2, 0.45, 501); X = [chi2(*lcdm((1 - o * (1 + r_eq)) / o)) for o in om]
c1 = np.array([x[0][0] for x in X]); c2 = np.array([x[1][0] for x in X])
out = {"LCDM": {"chi2_BAO": c1.min(), "Om_BAO": om[c1.argmin()], "chi2_BAO+acustico": c2.min(), "Om": om[c2.argmin()]}}
t0, h0 = lcdm(1e-12); s = chi2(t0, h0); out["sin Λ"] = {"chi2_BAO": s[0][0], "chi2_BAO+acustico": s[1][0]}
print(out)
for al in (0.003, 0.005, 0.0075, 0.01, 0.012, 0.015):
    viv = 0; C1, C2, OL, cam = [], [], [], []
    for b in range(N // 2000):
        v, T, H, O = historias(al, 2000, 1000 * b + int(sys.argv[3] if len(sys.argv) > 3 else 7)); viv += v.sum()
        if v.any():
            x, y = chi2(T[v].astype(float), H[v].astype(float)); C1.append(x); C2.append(y); OL.append(O[v][:, -1])
            j = a > 0.25; sg = np.sign(O[v][:, j]); cam.append((np.diff(sg, axis=1) != 0).any(1))
    C1, C2, OL, cam = map(np.concatenate, (C1, C2, OL, cam))
    out[str(al)] = d = {"N": N, "completas": int(viv), "OL_media": float(OL.mean()), "OL_sd": float(OL.std()), "frac_0,65<OL<0,72": float(((OL > .65) & (OL < .72)).sum() / N),
        "mejor_BAO": float(C1.min()), "mejor_BAO+ac": float(C2.min()), "mejor_que_LCDM_BAO": int((C1 < out["LCDM"]["chi2_BAO"]).sum()),
        "mejor_que_LCDM_BAO+ac": int((C2 < out["LCDM"]["chi2_BAO+acustico"]).sum()), "chi2<30_BAO": int((C1 < 30).sum()), "chi2<30_BAO+ac": int((C2 < 30).sum()),
        "mediana_BAO": float(np.median(C1)), "cambia_signo_z<3": float(cam.mean()), "vero_media_BAO": float(np.exp(-(C1 - out["LCDM"]["chi2_BAO"]) / 2).sum() / N)}
    print(al, d, flush=True)
json.dump(out, open(f"lambda_{sys.argv[3] if len(sys.argv) > 3 else 7}.json", "w"), indent=1, ensure_ascii=False, default=float)
