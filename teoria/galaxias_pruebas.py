"""Pruebas que podrían tumbar a L2: si a₀ es una constante universal fijada por la cosmología, debe salir IGUAL en
galaxias grandes y pequeñas, y en galaxias ricas y pobres en gas. Si cambia con el tipo de galaxia, L2 (y MOND con a₀
universal) cae. También: la relación bariónica de Tully-Fisher debe tener pendiente 4 (V⁴ ∝ M_bariónica)."""
import json, pathlib, numpy as np
from scipy.optimize import minimize_scalar
import galaxias as gx

crudo = gx.cargar_crudo()
vmax = np.array([g["vo"].max() for g in crudo])
fgas = np.array([np.mean(g["vg"]**2 / np.maximum(g["vg"]**2 + 0.5 * g["vd"]**2 + 0.7 * g["vb"]**2, 1e-9)) for g in crudo])
def a0_de(sub):
    r = minimize_scalar(lambda la: gx.chi2_rar_Y(10**la, sub), bounds=(-10.6, -9.4), method="bounded"); return 10**r.x
def boot(sub, n=40, semilla=3):
    rng = np.random.default_rng(semilla)
    return np.std([a0_de([sub[i] for i in rng.integers(0, len(sub), len(sub))]) for _ in range(n)])
med_v, med_g = np.median(vmax), np.median(fgas)
grupos = {"grandes (V_max > mediana)": [g for g, v in zip(crudo, vmax) if v > med_v],
          "pequeñas (V_max ≤ mediana)": [g for g, v in zip(crudo, vmax) if v <= med_v],
          "pobres en gas": [g for g, f in zip(crudo, fgas) if f <= med_g],
          "ricas en gas": [g for g, f in zip(crudo, fgas) if f > med_g]}
res = {k: {"n": len(v), "a0": a0_de(v), "error_bootstrap": boot(v)} for k, v in grupos.items()}
def z_dif(a, b): return abs(res[a]["a0"] - res[b]["a0"]) / np.hypot(res[a]["error_bootstrap"], res[b]["error_bootstrap"])
res["tension_tamano_sigma"] = z_dif("grandes (V_max > mediana)", "pequeñas (V_max ≤ mediana)")
res["tension_gas_sigma"] = z_dif("pobres en gas", "ricas en gas")
# Tully-Fisher bariónica: V_plana (media de los 3 últimos puntos) frente a M_b = V_bar² r / G en el último punto
vf, mb = [], []
for g in crudo:
    if len(g["r"]) < 6: continue
    vbar2 = g["vg"] * np.abs(g["vg"]) + 0.5 * g["vd"] * np.abs(g["vd"]) + 0.7 * g["vb"] * np.abs(g["vb"])
    if vbar2[-1] <= 0: continue
    vf.append(np.mean(g["vo"][-3:])); mb.append(vbar2[-1] * g["r"][-1] / gx.G_KPC)
pend, ord_ = np.polyfit(np.log10(vf), np.log10(mb), 1)
res["tully_fisher"] = {"n": len(vf), "pendiente": float(pend)}
json.dump(res, open(pathlib.Path(__file__).parent / "resultados_galaxias_pruebas.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
