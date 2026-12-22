"""Pruebas adicionales que podrían tumbar a L3 y L4."""
import json, pathlib, numpy as np
import decoherencia_gravitacional as dg, orden_desde_el_caos as oc

out = {}
# L3 · ¿Hasta qué R₀ puede el experimento BMV poner a prueba el modelo? Radio efectivo = máx(R, R₀) (suavizado).
m, R, d = 1e-14, (1e-14 / (4 / 3 * np.pi * 3510))**(1 / 3), 250e-6
R0s = np.geomspace(4e-10, 1e-3, 400)
tau = np.array([dg.HBAR / float(dg.dE_exacta(m, max(R, r0), d)) for r0 in R0s])
T_BMV = 2.5                                              # coherencia que necesita el diseño BMV (s), Bose y otros 2017
prueba_hasta = R0s[tau < T_BMV].max() if (tau < T_BMV).any() else None
out["L3"] = {"R_diamante_m": R, "tau_en_R0_minimo_s": float(tau[0]), "R0_maximo_comprobable_m": float(prueba_hasta),
             "tau_si_R0_1mm_s": float(tau[-1])}
# L4a · Otra distribución: gaussiana de anchura σ. Teoría: K_c = 2/(π g(0)) = σ·√(8/π) ≈ 1,596σ.
def simular_gauss(K, N=3000, sigma=0.5, T=150.0, dt=0.02):
    from scipy.special import ndtri
    u = (np.arange(N) + 0.5) / N; w = sigma * ndtri(u)
    th = np.random.default_rng(5).uniform(0, 2 * np.pi, N); rs = []
    for k in range(int(T / dt)):
        z = np.exp(1j * th).mean(); th = th + dt * (w + K * abs(z) * np.sin(np.angle(z) - th))
        if k * dt > T / 2: rs.append(abs(z))
    return float(np.mean(rs))
Ks = np.linspace(0.5, 1.2, 15); rK = np.array([simular_gauss(K) for K in Ks])
Kc_teo = 0.5 * np.sqrt(8 / np.pi)
Kc_sim = float(Ks[np.argmax(rK > 0.2)])                 # primer K con orden claro
out["L4_gauss"] = {"Kc_teorico": Kc_teo, "Kc_simulado_aprox": Kc_sim, "K": Ks.tolist(), "r": rK.tolist()}
# L4b · Tamaño finito: por debajo del umbral el «orden» residual debe caer como 1/√N (ruido, no orden real).
Ns = [250, 1000, 4000]; rN = [float(np.mean([oc.simular(0.5, N=n, T=100, semilla=s) for s in (1, 2, 3)])) for n in Ns]
out["L4_tamano"] = {"N": Ns, "r": rN, "pendiente_loglog": float(np.polyfit(np.log(Ns), np.log(rN), 1)[0])}
json.dump(out, open(pathlib.Path(__file__).parent / "resultados_pruebas_extra.json", "w"), indent=1)
print(json.dumps(out, indent=1))
