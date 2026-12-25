"""El Niño con matemática: oscilador de recarga (Jin 1997; Burgers, Jin y van Oldenborgh 2005).

T = anomalía de la temperatura del mar en el Pacífico ecuatorial central-este (índice Niño 3.4, en K).
h = anomalía de la profundidad de la termoclina en el Pacífico oeste, en unidades de 10 m (el «calor guardado»).

    dT/dt = R(mes)·T + γ·h + ruido      (retroalimentación de Bjerknes: viento ↔ temperatura)
    dh/dt = −r·h − α·T                   (El Niño descarga el calor del Pacífico oeste; La Niña lo recarga)

Los parámetros están CALIBRADOS para dar un periodo de unos 4 años y un amortiguamiento de unos 2 años, como en los ajustes
publicados; no se ajustaron aquí a una serie de datos (la red de esta sesión no alcanza los servidores de la NOAA). N4 el modelo,
N1 su matemática. El acoplamiento R cambia con el mes: es máximo en otoño boreal y mínimo en primavera (barrera de primavera).
"""
import json
import math
import pathlib

import numpy as np

R0, R_AMPL, MES_MAX = -0.03, 0.06, 10      # por mes; el acoplamiento es mayor en octubre
r = 0.05
PERIODO, AMORT = 48.0, 25.0                # meses
omega, sigma = 2 * math.pi / PERIODO, -1 / AMORT
gamma = 0.15
alpha = (omega**2 + sigma**2 + R0 * r) / gamma   # para que los autovalores medios sean σ ± iω
RUIDO = 0.22


def R(mes):
    return R0 + R_AMPL * math.cos(2 * math.pi * (mes - MES_MAX) / 12)


def paso(T, h, mes, dt=1 / 30, ruido=0.0, rng=None):
    """Integra un mes con pasos de un día (Euler-Maruyama)."""
    for _ in range(30):
        m = mes + _ * dt
        dT = (R(m) * T + gamma * h) * dt
        if ruido:
            dT += ruido * math.sqrt(dt) * rng.standard_normal()
        h += (-r * h - alpha * T) * dt
        T += dT
    return T, h


def simular(meses=24000, semilla=11):
    rng = np.random.default_rng(semilla)
    T, h = 0.0, 0.0
    serie = np.empty((meses, 2))
    for k in range(meses):
        T, h = paso(T, h, k % 12, ruido=RUIDO, rng=rng)
        serie[k] = T, h
    return serie


def analizar():
    serie = simular()
    T = serie[1200:, 0]                     # descarta el arranque
    meses_inicio = np.arange(1200, len(serie)) % 12
    # Periodo dominante (espectro)
    f = np.fft.rfftfreq(len(T), d=1.0)
    P = np.abs(np.fft.rfft(T - T.mean()))**2
    banda = (f > 1 / 240) & (f < 1 / 12)
    suav = np.convolve(P, np.ones(41) / 41, mode="same")
    periodo_pico = 1 / f[banda][np.argmax(suav[banda])] / 12
    # Barrera de primavera: persistencia a 6 meses según el mes de inicio
    def persistencia(mes0, lag=6):
        idx = np.flatnonzero(meses_inicio[:-lag] == mes0)
        return float(np.corrcoef(T[idx], T[idx + lag])[0, 1])
    pers = {m: persistencia(m) for m in range(12)}
    # Predictibilidad: pronóstico determinista desde el estado verdadero
    habil = {}
    estados = serie[1200:]
    for lag in (3, 6, 9, 12, 18):
        pred, real = [], []
        for k in range(0, len(estados) - lag, 7):
            Tp, hp = estados[k]
            for j in range(lag):
                Tp, hp = paso(Tp, hp, (1200 + k + j) % 12)
            pred.append(Tp); real.append(estados[k + lag, 0])
        habil[lag] = float(np.corrcoef(pred, real)[0, 1])
    # Proyección del evento actual: diciembre de 2026, T ≈ +2,8 K cerca del máximo (dT/dt ≈ 0 ⇒ h = −R·T/γ)
    T0 = 2.8
    h0 = -R(11) * T0 / gamma
    Tp, hp, traza = T0, h0, []
    for k in range(36):
        Tp, hp = paso(Tp, hp, (11 + k) % 12)
        traza.append(Tp)
    traza = np.array(traza)
    mes_neutral = int(np.argmax(traza < 0.5)) + 1
    mes_nina = int(np.argmax(traza <= -0.5)) + 1
    mes_min = int(np.argmin(traza)) + 1
    return {"parametros": {"R0": R0, "R_amplitud": R_AMPL, "mes_max_acoplamiento": MES_MAX, "r": r, "gamma": gamma,
                           "alpha": alpha, "ruido": RUIDO},
            "desviacion_T": float(T.std()), "periodo_pico_anios": float(periodo_pico),
            "persistencia_6_meses_por_mes_de_inicio": pers, "habilidad_por_plazo_meses": habil,
            "proyeccion_desde_dic_2026": {"T_inicial": T0, "h_inicial_10m": h0, "traza_36_meses": traza.round(3).tolist(),
                                          "meses_hasta_neutral": mes_neutral, "meses_hasta_la_nina": mes_nina,
                                          "meses_hasta_minimo": mes_min, "T_minimo": float(traza.min())}}


if __name__ == "__main__":
    res = analizar()
    texto = json.dumps(res, ensure_ascii=False, indent=1)
    print(texto[:1500])
    (pathlib.Path(__file__).parent / "resultados_el_nino.json").write_text(texto + "\n", encoding="utf-8")
