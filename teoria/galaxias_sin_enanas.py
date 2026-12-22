"""AQ reproducible: L2 sin enanas con distancia y masa-luz libres por galaxia (método de galaxias_molestia).

Antes, AQ se calculó con un guion temporal que no quedó en el repositorio (error propio, señalado por Codex en
la ronda 7). Este programa lo reemplaza: perfiles de chi² por galaxia sobre una malla de log10(a0), barrido de
cortes de V_max (el corte de 60 km/s se eligió después de ver los datos, así que se informan todos) y 300
remuestreos bootstrap por grupo. N2: resultados condicionados al modelo de errores.
"""
import json
import pathlib

import numpy as np

import galaxias as gx
import galaxias_molestia as gm

MALLA = np.linspace(-10.6, -9.4, 241)


def minimo(curva):
    k = int(curva.argmin())
    dx = 0.0 if k in (0, len(MALLA) - 1) else 0.5 * (curva[k-1] - curva[k+1]) / (curva[k-1] - 2*curva[k] + curva[k+1])
    return 10 ** (MALLA[k] + np.clip(dx, -1, 1) * (MALLA[1] - MALLA[0])), float(curva.min())


def analizar(n_boot=300, semilla=7):
    gal = gx.cargar_crudo()
    vmax = np.array([g["vo"].max() for g in gal])
    perfiles = np.array([[gm.chi2_gal(10 ** x, g) for x in MALLA] for g in gal])
    rng = np.random.default_rng(semilla)
    a_l2 = {h: gx.C * h * 1e3 / gx.MPC / (2 * np.pi) for h in (67.4, 73.0)}
    k_l2 = {h: int(np.abs(MALLA - np.log10(a)).argmin()) for h, a in a_l2.items()}
    out = {}
    for corte in (0, 30, 40, 50, 60, 70, 80):
        sel = np.flatnonzero(vmax >= corte)
        med = float(np.median(vmax[sel]))
        grupos = {"grandes": sel[vmax[sel] > med], "medianas": sel[vmax[sel] <= med]}
        r = {"n": int(len(sel)), "mediana_kms": med}
        for nombre, idx in grupos.items():
            a, _ = minimo(perfiles[idx].sum(axis=0))
            bs = [minimo(perfiles[rng.choice(idx, len(idx))].sum(axis=0))[0] for _ in range(n_boot)]
            r[nombre] = {"n": int(len(idx)), "a0": a, "error_bootstrap": float(np.std(bs))}
        r["tension_sigma"] = abs(r["grandes"]["a0"] - r["medianas"]["a0"]) / np.hypot(
            r["grandes"]["error_bootstrap"], r["medianas"]["error_bootstrap"])
        todas = perfiles[sel].sum(axis=0)
        a_tot, chi_min = minimo(todas)
        bs_tot = [minimo(perfiles[rng.choice(sel, len(sel))].sum(axis=0))[0] for _ in range(n_boot)]
        r["todas"] = {"a0": a_tot, "error_bootstrap": float(np.std(bs_tot))}
        for h, a in a_l2.items():
            r[f"L2_H0_{h}"] = {"a0_L2": a, "sigmas_bootstrap": abs(a_tot - a) / r["todas"]["error_bootstrap"],
                               "delta_chi2_formal": float(todas[k_l2[h]] - chi_min)}
        out[str(corte)] = r
    return out


if __name__ == "__main__":
    res = analizar()
    texto = json.dumps(res, ensure_ascii=False, indent=1)
    print(texto)
    (pathlib.Path(__file__).parent / "resultados_galaxias_sin_enanas.json").write_text(texto + "\n", encoding="utf-8")
