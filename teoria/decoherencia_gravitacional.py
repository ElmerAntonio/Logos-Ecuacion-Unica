"""Teoría candidata 3 — la gravedad destruye las superposiciones cuánticas grandes (modelo L3, de tipo Diósi-Penrose).

Hipótesis (N4): una masa en superposición de dos posiciones separadas por d pierde su coherencia en un tiempo
    τ = ħ / ΔE_G,   ΔE_G = W(0) − W(d),   W(d) = G ∫∫ ρ(x) ρ(y − d) / |x − y| d³x d³y
(energía gravitacional de la diferencia entre las dos configuraciones). Para una esfera uniforme de masa m y radio R:
    ΔE_G = (G m²/R)·(2λ² − 3λ³/2 + λ⁵/5),  λ = d/(2R) ≤ 1;      ΔE_G = G m² (6/(5R) − 1/d),  d ≥ 2R.
Límite experimental vigente: el parámetro de resolución R₀ debe ser ≳ 4 Å (Gran Sasso; Donadi y otros, Nature Physics 17,
74-78, 2021, descartó la versión sin parámetros). Aquí se usa la aproximación de densidad uniforme, válida si R₀ ≳ 4 Å.
Simulaciones: (1) Monte Carlo de la integral doble frente a la fórmula exacta; (2) ecuación maestra de Lindblad de un
sistema de dos posiciones frente a la solución analítica; (3) predicciones de τ para experimentos reales y propuestos.
"""
import json, pathlib, numpy as np

G, HBAR = 6.67430e-11, 1.054571817e-34

def dE_exacta(m, R, d):
    lam = d / (2 * R)
    return np.where(lam <= 1, G * m**2 / R * (2 * lam**2 - 1.5 * lam**3 + lam**5 / 5), G * m**2 * (6 / (5 * R) - 1 / d))

def W_mc(d_sobre_R, n=400_000, semilla=1):
    """W(d)·R/(G m²) por Monte Carlo para dos esferas uniformes de radio 1."""
    rng = np.random.default_rng(semilla)
    def punto():
        v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
        return v * rng.random(n)[:, None] ** (1 / 3)
    x, y = punto(), punto() + np.array([d_sobre_R, 0, 0])
    inv = 1 / np.linalg.norm(x - y, axis=1)
    return inv.mean(), inv.std() / np.sqrt(n)

def lindblad(tau, t_fin, pasos=20000):
    """Dos posiciones |L⟩,|R⟩; operador de colapso √(1/(2τ))·σ_z. Integra dρ/dt = L ρ L† − ½{L†L, ρ} (RK4)."""
    sz = np.diag([1.0, -1.0]); L = np.sqrt(1 / (2 * tau)) * sz
    rho = 0.5 * np.ones((2, 2), complex); dt = t_fin / pasos
    f = lambda r: L @ r @ L.conj().T - 0.5 * (L.conj().T @ L @ r + r @ L.conj().T @ L)
    for _ in range(pasos):
        k1 = f(rho); k2 = f(rho + dt / 2 * k1); k3 = f(rho + dt / 2 * k2); k4 = f(rho + dt * k3)
        rho = rho + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return abs(rho[0, 1]) / 0.5                       # coherencia relativa

if __name__ == "__main__":
    res = {"mc": []}
    for dR in (0.5, 1.0, 2.0, 4.0):                   # d/R
        w0, e0 = W_mc(0.0); wd, ed = W_mc(dR, semilla=2)
        mc = w0 - wd; ex = float(dE_exacta(1.0, 1.0, dR) / G)
        res["mc"].append({"d_sobre_R": dR, "mc": mc, "error_mc": float(np.hypot(e0, ed)), "exacta": ex})
    coh = lindblad(1.0, 2.0); res["lindblad"] = {"t_sobre_tau": 2.0, "simulada": coh, "analitica": float(np.exp(-2.0))}
    rho_si = 2200.0                                   # sílice, kg/m³
    casos = {
        "Esfera de sílice de 1 µm de radio, separación 1 µm": (4 / 3 * np.pi * (1e-6)**3 * rho_si, 1e-6, 1e-6),
        "Microdiamante BMV (1e-14 kg, separación 250 µm)": (1e-14, (1e-14 / (4 / 3 * np.pi * 3510))**(1 / 3), 250e-6),
        "Molécula grande (oligoporfirina, ≈ 4,6e-23 kg; récord de interferencia 2019), separación 0,3 µm": (4.6e-23, 1e-9, 0.3e-6),
        "Gato de Schrödinger de 1 kg de agua, separación 1 mm": (1.0, (1 / (4 / 3 * np.pi * 1000))**(1 / 3), 1e-3),
    }
    res["predicciones"] = {k: {"masa_kg": m, "radio_m": R, "separacion_m": d, "tau_s": float(HBAR / dE_exacta(m, R, d))}
                           for k, (m, R, d) in casos.items()}
    json.dump(res, open(pathlib.Path(__file__).parent / "resultados_decoherencia.json", "w"), ensure_ascii=False, indent=1)
    for r in res["mc"]: print(f"d/R = {r['d_sobre_R']}: MC {r['mc']:.4f} ± {r['error_mc']:.4f} · exacta {r['exacta']:.4f}")
    print("Lindblad:", res["lindblad"])
    for k, v in res["predicciones"].items(): print(f"{k}: τ = {v['tau_s']:.3e} s")
