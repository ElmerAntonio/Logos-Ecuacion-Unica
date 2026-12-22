"""Teoría candidata 2 — la aceleración de las galaxias fijada por la expansión del universo (modelo L2).

Hipótesis (N4): en las galaxias, la gravedad observada g_obs se aparta de la que produce la materia visible g_bar
siguiendo la relación radial de aceleración (McGaugh, Lelli y Schombert 2016),
    g_obs = g_bar / (1 − exp(−√(g_bar/a₀))),
pero a₀ NO es un parámetro libre: queda fijado por la cosmología, a₀ = c·H₀/(2π). Cero parámetros galácticos.
Se compara con:
  • RAR con a₀ libre (1 parámetro global),
  • halo de materia oscura NFW ajustado galaxia por galaxia (2 parámetros por galaxia: 350 en total).
Datos: 175 curvas de rotación SPARC (Lelli, McGaugh y Schombert 2016), Υ_disco = 0,5 y Υ_bulbo = 0,7 en 3,6 µm.
"""
import glob, json, pathlib, numpy as np
from scipy.optimize import minimize, minimize_scalar

D = pathlib.Path(__file__).parent / "datos" / "sparc"
KPC = 3.0856775814913673e19; C = 299792458.0; MPC = 3.0856775814913673e22
G_KPC = 4.30091e-6                                     # G en kpc·(km/s)²/M☉

def cargar(ud=0.5, ub=0.7):
    gal = []
    for f in sorted(glob.glob(str(D / "*_rotmod.dat"))):
        r, vo, ev, vg, vd, vb = np.loadtxt(f, usecols=range(6), unpack=True, ndmin=2)
        vbar2 = vg * np.abs(vg) + ud * vd * np.abs(vd) + ub * vb * np.abs(vb)
        ok = (r > 0) & (vo > 0) & (ev > 0) & (vbar2 > 0)
        gal.append(dict(nombre=pathlib.Path(f).stem.replace("_rotmod", ""), r=r[ok], vo=vo[ok],
                        ev=np.hypot(ev[ok], 0.05 * vo[ok]), vbar2=vbar2[ok]))   # 5 % de sistemático en velocidad
    return gal

def chi2_rar(a0, gal):
    tot = 0.0
    for g in gal:
        gbar = g["vbar2"] * 1e6 / (g["r"] * KPC)        # m/s²
        gobs = gbar / (1 - np.exp(-np.sqrt(gbar / a0)))
        v = np.sqrt(gobs * g["r"] * KPC) / 1e3
        tot += np.sum(((g["vo"] - v) / g["ev"])**2)
    return tot

def cargar_crudo():
    gal = []
    for f in sorted(glob.glob(str(D / "*_rotmod.dat"))):
        r, vo, ev, vg, vd, vb = np.loadtxt(f, usecols=range(6), unpack=True, ndmin=2)
        ok = (r > 0) & (vo > 0) & (ev > 0)
        gal.append(dict(r=r[ok], vo=vo[ok], ev=np.hypot(ev[ok], 0.05 * vo[ok]), vg=vg[ok], vd=vd[ok], vb=vb[ok]))
    return gal

def chi2_rar_Y(a0, crudo):
    """RAR con a₀ global y Υ_disco libre por galaxia (Υ_bulbo = 1,4·Υ_disco), entre 0,1 y 1,2."""
    tot = 0.0
    for g in crudo:
        def f(ud):
            vbar2 = g["vg"] * np.abs(g["vg"]) + ud * g["vd"] * np.abs(g["vd"]) + 1.4 * ud * g["vb"] * np.abs(g["vb"])
            vbar2 = np.maximum(vbar2, 1e-6)
            gbar = vbar2 * 1e6 / (g["r"] * KPC)
            v = np.sqrt(gbar / (1 - np.exp(-np.sqrt(gbar / a0))) * g["r"] * KPC) / 1e3
            return np.sum(((g["vo"] - v) / g["ev"])**2)
        tot += minimize_scalar(f, bounds=(0.1, 1.2), method="bounded").fun
    return tot

def v_nfw(r, lv200, c):                                # halo NFW con V200 y concentración
    v200 = 10**lv200; r200 = v200 / (10 * 0.07)       # r200 [kpc] con H0 = 70 km/s/Mpc
    x = r / r200
    return v200 * np.sqrt((np.log(1 + c * x) - c * x / (1 + c * x)) / (x * (np.log(1 + c) - c / (1 + c))))

def chi2_nfw(gal):
    tot = 0.0
    for g in gal:
        f = lambda p: np.sum(((g["vo"] - np.sqrt(g["vbar2"] + v_nfw(g["r"], p[0], np.clip(p[1], 1, 50))**2)) / g["ev"])**2)
        tot += min((minimize(f, [lv, c0], method="Nelder-Mead") for lv in (1.7, 2.1, 2.5) for c0 in (5, 15)), key=lambda q: q.fun).fun
    return tot

if __name__ == "__main__":
    gal = cargar(); npts = sum(len(g["r"]) for g in gal)
    a0_cosmo = {h: C * h * 1e3 / MPC / (2 * np.pi) for h in (67.4, 73.0)}
    best = minimize_scalar(lambda la: chi2_rar(10**la, gal), bounds=(-10.6, -9.4), method="bounded")
    a0_fit = 10**best.x
    # incertidumbre sistemática: repetir con Υ_disco = 0,4 y 0,6
    a0_sys = [10**minimize_scalar(lambda la: chi2_rar(10**la, cargar(ud)), bounds=(-10.6, -9.4), method="bounded").x for ud in (0.4, 0.6)]
    res = {"galaxias": len(gal), "puntos": npts,
           "a0_libre": a0_fit, "a0_rango_Ydisco_0.4_0.6": a0_sys,
           "a0_cosmo": a0_cosmo,
           "chi2": {"RAR_a0_libre": best.fun, "L2_H0_67.4": chi2_rar(a0_cosmo[67.4], gal), "L2_H0_73": chi2_rar(a0_cosmo[73.0], gal),
                    "NFW_por_galaxia": chi2_nfw(gal)},
           "k": {"RAR_a0_libre": 1, "L2_H0_67.4": 0, "L2_H0_73": 0, "NFW_por_galaxia": 2 * len(gal)}}
    crudo = cargar_crudo()
    bY = minimize_scalar(lambda la: chi2_rar_Y(10**la, crudo), bounds=(-10.6, -9.4), method="bounded")
    res["a0_libre_con_Y_por_galaxia"] = 10**bY.x
    res["chi2"]["RAR_a0_libre_Y_por_galaxia"] = bY.fun; res["k"]["RAR_a0_libre_Y_por_galaxia"] = 1 + len(gal)
    res["chi2"]["L2_H0_67.4_Y_por_galaxia"] = chi2_rar_Y(a0_cosmo[67.4], crudo); res["k"]["L2_H0_67.4_Y_por_galaxia"] = len(gal)
    res["chi2"]["L2_H0_73_Y_por_galaxia"] = chi2_rar_Y(a0_cosmo[73.0], crudo); res["k"]["L2_H0_73_Y_por_galaxia"] = len(gal)
    res["BIC"] = {m: res["chi2"][m] + res["k"][m] * np.log(npts) for m in res["chi2"]}
    json.dump(res, open(pathlib.Path(__file__).parent / "resultados_galaxias.json", "w"), indent=1)
    print(json.dumps(res, indent=1))
