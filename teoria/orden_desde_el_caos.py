"""Teoría candidata 4 (matemática, N1) — el orden surge de golpe al pasar un umbral (modelo de Kuramoto).

N osciladores con frecuencias naturales al azar (distribución de Lorentz de anchura γ) se acoplan con fuerza K:
    dθ_i/dt = ω_i + (K/N) Σ_j sin(θ_j − θ_i)
Teoría exacta (Kuramoto, 1975; N → ∞): por debajo de K_c = 2γ reina el desorden (r = 0); por encima aparece el orden,
    r = √(1 − K_c/K).
La simulación comprueba la fórmula. Lectura (N4, declarada): el orden colectivo no exige que cada parte esté ordenada,
sino una ley de interacción y un umbral. Esto es matemática; no prueba ni refuta un Diseñador.
"""
import json, pathlib, numpy as np

def simular(K, N=4000, gamma=0.5, T=200.0, dt=0.02, semilla=7):
    rng = np.random.default_rng(semilla)
    u = (np.arange(N) + 0.5) / N                      # cuantiles deterministas: menos ruido de muestreo
    w = gamma * np.tan(np.pi * (u - 0.5)); th = rng.uniform(0, 2 * np.pi, N)
    rs = []
    for k in range(int(T / dt)):
        z = np.exp(1j * th).mean()
        th = th + dt * (w + K * np.abs(z) * np.sin(np.angle(z) - th))
        if k * dt > T / 2: rs.append(abs(z))
    return float(np.mean(rs))

if __name__ == "__main__":
    gamma = 0.5; Kc = 2 * gamma; out = []
    for K in (0.5, 0.9, 1.2, 1.5, 2.0, 3.0):
        r_teo = float(np.sqrt(max(0.0, 1 - Kc / K)))
        out.append({"K": K, "r_simulado": simular(K, gamma=gamma), "r_teorico": r_teo})
        print(out[-1])
    json.dump({"gamma": gamma, "Kc": Kc, "barrido": out}, open(pathlib.Path(__file__).parent / "resultados_orden.json", "w"), indent=1)
