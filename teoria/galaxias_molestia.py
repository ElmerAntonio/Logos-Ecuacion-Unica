"""Intento de RESOLVER la tensión de L2: añadir, galaxia por galaxia, los parámetros de molestia que la literatura usa
(Li y otros 2018): distancia con prior gaussiano (±20 %) y cociente masa-luz con prior lognormal (±0,1 dex alrededor de 0,5).
Con la distancia D → f·D: r ∝ f, V_bar² ∝ f, V_obs sin cambio. Si con esto a₀ sale igual en todos los grupos, la tensión
era un artefacto del análisis simple; si no, L2 sigue en problemas."""
import json, pathlib, numpy as np
from scipy.optimize import minimize, minimize_scalar
import galaxias as gx

def chi2_gal(a0, g):
    def f(p):
        fd, ly = p; ud = 0.5 * 10**ly
        r = g["r"] * fd
        vbar2 = fd * (g["vg"] * np.abs(g["vg"]) + ud * g["vd"] * np.abs(g["vd"]) + 1.4 * ud * g["vb"] * np.abs(g["vb"]))
        gbar = np.maximum(vbar2, 1e-6) * 1e6 / (r * gx.KPC)
        v = np.sqrt(gbar / (1 - np.exp(-np.sqrt(gbar / a0))) * r * gx.KPC) / 1e3
        return np.sum(((g["vo"] - v) / g["ev"])**2) + ((fd - 1) / 0.2)**2 + (ly / 0.1)**2
    return minimize(f, [1.0, 0.0], method="Nelder-Mead", bounds=[(0.5, 1.5), (-0.5, 0.5)]).fun

def chi2_tot(a0, gal): return sum(chi2_gal(a0, g) for g in gal)
def a0_de(gal): return 10**minimize_scalar(lambda la: chi2_tot(10**la, gal), bounds=(-10.6, -9.4), method="bounded", options={"xatol": 1e-3}).x

if __name__ == "__main__":
    crudo = gx.cargar_crudo(); vmax = np.array([g["vo"].max() for g in crudo]); mv = np.median(vmax)
    grandes = [g for g, v in zip(crudo, vmax) if v > mv]; peq = [g for g, v in zip(crudo, vmax) if v <= mv]
    rng = np.random.default_rng(4); res = {}
    for nombre, sub in (("grandes", grandes), ("pequeñas", peq)):
        a = a0_de(sub); bs = [a0_de([sub[i] for i in rng.integers(0, len(sub), len(sub))]) for _ in range(12)]
        res[nombre] = {"a0": a, "error_bootstrap": float(np.std(bs))}
    res["todas"] = {"a0": a0_de(crudo)}
    res["L2_chi2_extra"] = chi2_tot(gx.C * 67.4e3 / gx.MPC / (2 * np.pi), crudo) - chi2_tot(res["todas"]["a0"], crudo)
    res["tension_sigma"] = abs(res["grandes"]["a0"] - res["pequeñas"]["a0"]) / np.hypot(res["grandes"]["error_bootstrap"], res["pequeñas"]["error_bootstrap"])
    json.dump(res, open(pathlib.Path(__file__).parent / "resultados_galaxias_molestia.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))
