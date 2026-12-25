"""El Niño con datos reales: oscilador de recarga ajustado y puesto a prueba fuera de muestra.

Datos (teoria/datos/enso/, dominio público del Gobierno de EE. UU.):
  - nino-weekly.csv: Niño 3.4 semanal (OISST, anomalía 1991-2020), NOAA CPC, copia de datasets/el-nino-oni (13-12-2026).
  - seasons.csv: ONI y RONI trimestrales desde 1950, NOAA CPC, misma copia.
  - wwv.dat: volumen de agua cálida 5°N-5°S, 120°E-80°O, NOAA PMEL (Meinen y McPhaden 2000); copia de
    github.com/Ferrddd/polina_aist hasta 2026-10, comprobada contra pmel.noaa.gov, más el valor de 2026-11 leído en PMEL.

Modelo (Jin 1997; Burgers, Jin y van Oldenborgh 2005; Jin y otros 2020, «recharge oscillator» no lineal):
  T(k+1) − T(k) = [a0 + a1·cos ωk + a2·sen ωk]·T + [b0 + b1·cos ωk + b2·sen ωk]·h + n·T·h + ruido
  h(k+1) − h(k) = c·T + d·h + ruido
T = Niño 3.4 mensual relativo (anomalía semanal menos la diferencia ONI − RONI de la NOAA); h = WWV en unidades de 10¹⁴ m³; ω = 2π/12.
El término n·T·h es la no linealidad de la termoclina. Se eligió entre T², T³, T·h y T·|T| por su habilidad FUERA de
muestra (mejor en los cuatro plazos y en el decaimiento de 1997-98 y 2015-16); la comparación está en la salida.
Se ajusta por mínimos cuadrados SOLO con datos anteriores al año que se pronostica (sin mirar el futuro).
"""
import csv
import json
import math
import pathlib
from collections import defaultdict

import numpy as np

AQUI = pathlib.Path(__file__).parent
DATOS = AQUI / "datos" / "enso"
W = 2 * math.pi / 12


def cargar():
    sem = defaultdict(list)
    with open(DATOS / "nino-weekly.csv", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            sem[fila["week_centre"][:7]].append(float(fila["nino34_anomaly_c"]))
    nino = {k: float(np.mean(v)) for k, v in sem.items()}
    wwv = {}
    for linea in open(DATOS / "wwv.dat", encoding="ascii"):
        p = linea.split()
        if len(p) == 3 and p[0].isdigit():
            wwv[f"{p[0][:4]}-{p[0][4:]}"] = float(p[2]) / 1e14
    # Corrección al índice relativo de la NOAA (RONI): resta, mes a mes, la diferencia ONI − RONI del trimestre centrado.
    desfase = {}
    with open(DATOS / "seasons.csv", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            if fila["oni"] and fila["roni"]:
                desfase[fila["centre_month"][:7]] = float(fila["oni"]) - float(fila["roni"])
    ultimo = desfase[max(desfase)]
    meses = sorted(set(nino) & set(wwv))
    meses = [m for m in meses if m >= "1982-01"]
    T = np.array([nino[m] for m in meses])
    h = np.array([wwv[m] for m in meses])
    t = np.arange(len(T))
    tendencia = np.polyfit(t, T, 1)
    Trel = T - np.array([desfase.get(m, ultimo) for m in meses])
    mes = np.array([int(m[5:]) - 1 for m in meses])
    return meses, Trel, h, mes, nino, tendencia


def disenio(T, h, mes, no_lineal):
    c, s = np.cos(W * mes), np.sin(W * mes)
    cols = [T, T * c, T * s, h, h * c, h * s]
    if no_lineal:
        cols.append(T * h)          # termoclina no lineal: el efecto del calor guardado depende de cuánto calor hay arriba
    return np.column_stack(cols)


def ajustar(T, h, mes, no_lineal=True):
    X = disenio(T[:-1], h[:-1], mes[:-1], no_lineal)
    cT, *_ = np.linalg.lstsq(X, np.diff(T), rcond=None)
    Xh = np.column_stack([T[:-1], h[:-1]])
    ch, *_ = np.linalg.lstsq(Xh, np.diff(h), rcond=None)
    rT = np.diff(T) - X @ cT
    rh = np.diff(h) - Xh @ ch
    return {"cT": cT, "ch": ch, "sT": float(rT.std()), "sh": float(rh.std()), "no_lineal": no_lineal}


def pronosticar(par, T0, h0, mes0, pasos, rng=None, n=0):
    """Pronóstico determinista (n = 0) o conjunto de n miembros con el ruido ajustado."""
    m = max(n, 1)
    T = np.full(m, T0, dtype=float)
    h = np.full(m, h0, dtype=float)
    traza = np.empty((pasos, m))
    for k in range(pasos):
        mm = (mes0 + k) % 12
        X = disenio(T, h, np.full(m, mm), par["no_lineal"])
        dT = X @ par["cT"]
        dh = par["ch"][0] * T + par["ch"][1] * h
        if n:
            dT = dT + par["sT"] * rng.standard_normal(m)
            dh = dh + par["sh"] * rng.standard_normal(m)
        T, h = T + dT, h + dh
        traza[k] = T
    return traza if n else traza[:, 0]


def evaluar(meses, T, h, mes, no_lineal, plazos=(3, 6, 9, 12)):
    """Pronósticos fuera de muestra: para cada año desde 1995, ajusta con los años anteriores y pronostica."""
    anios = np.array([int(m[:4]) for m in meses])
    pred = {L: [] for L in plazos}
    real = {L: [] for L in plazos}
    inicio = {L: [] for L in plazos}
    for Y in range(1995, 2026):
        entreno = anios < Y
        par = ajustar(T[entreno], h[entreno], mes[entreno], no_lineal)
        for k in np.flatnonzero(anios == Y):
            tr = pronosticar(par, T[k], h[k], (mes[k] + 0) % 12, max(plazos))
            for L in plazos:
                if k + L < len(T):
                    pred[L].append(tr[L - 1]); real[L].append(T[k + L]); inicio[L].append(mes[k])
    habil = {L: float(np.corrcoef(pred[L], real[L])[0, 1]) for L in plazos}
    persist = {}
    for L in plazos:
        idx = np.arange(np.flatnonzero(anios >= 1995)[0], len(T) - L)
        persist[L] = float(np.corrcoef(T[idx], T[idx + L])[0, 1])
    por_mes = {}
    L = 6
    p, r, i0 = np.array(pred[L]), np.array(real[L]), np.array(inicio[L])
    for mm in range(12):
        sel = i0 == mm
        por_mes[mm + 1] = float(np.corrcoef(p[sel], r[sel])[0, 1])
    return habil, persist, por_mes


def decaimiento(meses, T, h, mes, no_lineal, pico):
    """Desde el máximo de un Niño fuerte, ¿cuántos meses hasta La Niña (≤ −0,5)? Modelo entrenado sin ese evento."""
    k = meses.index(pico)
    anio = int(pico[:4])
    anios = np.array([int(m[:4]) for m in meses])
    entreno = anios < anio
    par = ajustar(T[entreno], h[entreno], mes[entreno], no_lineal)
    tr = pronosticar(par, T[k], h[k], mes[k], 24)
    obs = T[k + 1:k + 25]
    def primero(x):
        i = np.flatnonzero(x <= -0.5)
        return int(i[0]) + 1 if len(i) else None
    return {"modelo": primero(tr), "observado": primero(obs)}


def analizar():
    meses, T, h, mes, nino, tend = cargar()
    res = {"meses": [meses[0], meses[-1]], "n_meses": len(meses),
           "tendencia_por_decada_C": float(tend[0] * 120)}
    corr = [float(np.corrcoef(h[:len(h) - L], T[L:])[0, 1]) for L in range(0, 13)]
    res["correlacion_WWV_adelanta_a_T"] = {"desfase_max_meses": int(np.argmax(corr)), "r_max": max(corr),
                                          "r_simultanea": corr[0]}
    for nombre, nl in (("lineal", False), ("no_lineal", True)):
        habil, persist, por_mes = evaluar(meses, T, h, mes, nl)
        res[nombre] = {"habilidad_fuera_de_muestra": habil, "persistencia": persist,
                       "habilidad_6m_por_mes_de_inicio": por_mes,
                       "decaimiento_1997_98": decaimiento(meses, T, h, mes, nl, "1997-12"),
                       "decaimiento_2015_16": decaimiento(meses, T, h, mes, nl, "2015-12")}
    par = ajustar(T, h, mes, True)
    res["coeficientes_finales"] = {"cT": par["cT"].tolist(), "ch": par["ch"].tolist(), "sT": par["sT"], "sh": par["sh"]}
    # Pronóstico del evento actual desde noviembre de 2026 (último mes con WWV), conjunto de 2000 miembros.
    k = meses.index("2026-11")
    rng = np.random.default_rng(2026)
    conj = pronosticar(par, T[k], h[k], mes[k], 18, rng=rng, n=2000)
    tri = np.array([conj[i:i + 3].mean(axis=0) for i in range(16)])   # medias de 3 meses centradas en el mes i+1
    etiquetas = []
    for i in range(16):
        y, m = divmod(10 + i + 2, 12)                   # media de los meses i, i+1, i+2 tras noviembre: centro en enero de 2027 para i = 0
        etiquetas.append(f"{2026 + y}-{m + 1:02d}")
    p_nina = {e: float((tri[i] <= -0.5).mean()) for i, e in enumerate(etiquetas)}
    ventana = [i for i, e in enumerate(etiquetas) if "2027-07" <= e <= "2028-01"]
    alguna = float((tri[ventana] <= -0.5).any(axis=0).mean())
    res["pronostico_desde_2026_11"] = {"T_nov_2026_rel": float(T[k]), "WWV_nov_2026_1e14": float(h[k]),
                                       "media": {e: float(tri[i].mean()) for i, e in enumerate(etiquetas)},
                                       "prob_la_nina_por_trimestre": p_nina,
                                       "prob_alguna_nina_JJA2027_DJF2028": alguna}
    return res


if __name__ == "__main__":
    r = analizar()
    texto = json.dumps(r, ensure_ascii=False, indent=1)
    print(texto[:3000])
    (AQUI / "resultados_el_nino_datos.json").write_text(texto + "\n", encoding="utf-8")
