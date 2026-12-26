"""Daniel 9: prueba de control («placebo»). ¿Con qué frecuencia el mismo procedimiento acierta donde no debería?

Se repite, sin cambiar nada, la libertad que ya declara el verificador (sección U4): 4 decretos × 2 tipos de año, y cuenta
como acierto que alguna de las 8 fechas caiga en una ventana de 8 años (26-33 d. C.). Se cambia solo una cosa cada vez:
  números : otra cantidad de semanas en vez de 69;
  blancos : otra ventana de 8 años en vez de 26-33 d. C.;
  inicios : 4 fechas al azar del período persa en vez de los decretos.
La tasa de aciertos es una probabilidad MEDIDA de coincidencia, que sustituye a la supuesta. N1 el cálculo; N4 la lectura.
"""
import math

import numpy as np
from scipy.special import ndtr

DECRETOS = (538, 520, 457, 444)                     # a. C.
FACTORES = (1.0, 360 / 365.2422)                    # año solar; año de 360 días
VENTANA = (26, 33)


def astro(a_ac):
    return 1 - a_ac                                 # no existe el año cero


def finales(anios, inicios=DECRETOS, factores=FACTORES):
    return [astro(a) + round(anios * f) for a in inicios for f in factores]


def acierta(anios, ventana=VENTANA, inicios=DECRETOS, factores=FACTORES):
    return any(ventana[0] <= x <= ventana[1] for x in finales(anios, inicios, factores))


def control_numeros(semanas=range(58, 87), **k):
    si = [w for w in semanas if acierta(7 * w, **k)]
    return len(si) / len(semanas), si


def control_blancos(desde=-100, hasta=150, **k):
    ini = range(desde, hasta + 1)
    si = [t for t in ini if acierta(483, ventana=(t, t + 7), **k)]
    return len(si) / len(ini), si


def control_inicios(n=200_000, semilla=9, factores=FACTORES):
    rng = np.random.default_rng(semilla)
    a = 1 - rng.integers(332, 540, size=(n, 4))
    ok = np.zeros(n, bool)
    for f in factores:
        x = a + round(483 * f)
        ok |= ((x >= VENTANA[0]) & (x <= VENTANA[1])).any(1)
    return float(ok.mean())


def bf_calibrado(d_obs, objetivo=27, n=200_000, semilla=11, sigma_T=(0.5, 5.0), sigma_hist=(1.0, 2.5)):
    """Como red/daniel9_continuo.py, pero la coincidencia bajo N se MIDE (4 inicios persas al azar × 2 tipos de año)
    en lugar de suponerse con τ_N y M_eff. Densidades del mejor desplazamiento |x|, en años."""
    rng = np.random.default_rng(semilla)
    a = 1 - rng.integers(332, 540, size=(n, 4))
    ruido = np.min([np.abs(a + round(483 * f) - objetivo + rng.uniform(-0.5, 0.5, a.shape)).min(1) for f in FACTORES], axis=0)
    ruido.sort()
    s_n = lambda x: 1 - np.searchsorted(ruido, x) / n
    f_n = lambda x: (np.searchsorted(ruido, x + 1) - np.searchsorted(ruido, np.maximum(x - 1, 0))) / n / (x + 1 - np.maximum(x - 1, 0))
    sT = np.exp(rng.uniform(math.log(sigma_T[0]), math.log(sigma_T[1]), n))
    x = np.abs(d_obs + rng.uniform(*sigma_hist, n) * rng.normal(size=n))
    f_t = math.sqrt(2 / math.pi) / sT * np.exp(-0.5 * (x / sT) ** 2)
    return float((f_t * s_n(x) + 2 * ndtr(-x / sT) * f_n(x)).mean() / f_n(x).mean())


if __name__ == "__main__":
    print("caso real:", acierta(483), finales(483))
    print("números:", control_numeros())
    print("blancos:", control_blancos()[0], control_blancos()[1])
    print("inicios:", control_inicios())
    s = {"factores": (1.0,)}
    print("solo año solar: números", control_numeros(**s), "blancos", control_blancos(**s)[0], "inicios", control_inicios(factores=(1.0,)))
    print("BF(T_lit:N) calibrado:", {d: round(bf_calibrado(d), 2) for d in (0, 1, 2, 3, 5, 10, 20)})
    print("ventana del bautismo 26-30:", control_numeros(ventana=(26, 30))[0])
    print("números, otros rangos:", {(a, b): round(control_numeros(range(a, b))[0], 3) for a, b in ((50, 95), (60, 80), (64, 75))})
