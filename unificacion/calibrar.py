"""Calibra una fecha de carbono 14 con la curva IntCal20 (tramo en datos/intcal20_tramo.csv).

Uso: python unificacion/calibrar.py 2141 32
Años a. C. = edad calibrada BP − 1949. El intervalo reúne los años más probables hasta sumar el 95,4 %.
"""
import pathlib, sys
import numpy as np

BP, MU, SG = np.loadtxt(pathlib.Path(__file__).resolve().parent / "datos/intcal20_tramo.csv", delimiter=",", skiprows=1).T


def calibrar(edad, error, nivel=.954):
    """[(año a. C. más antiguo, más tardío, probabilidad)], de más antiguo a más tardío, y la función P(posterior al año a. C. dado)."""
    if not MU.min() + 4 * (error + SG.max()) < edad < MU.max() - 4 * (error + SG.max()):
        raise ValueError(f"El tramo guardado de la curva no basta para {edad:g} ± {error:g}: descarga la curva completa.")
    v = error ** 2 + SG ** 2
    p = np.exp(-.5 * (edad - MU) ** 2 / v) / np.sqrt(v); p /= p.sum()
    orden = np.argsort(-p); dentro = np.zeros(len(p), bool)
    dentro[orden[:np.searchsorted(p[orden].cumsum(), nivel) + 1]] = True
    b = np.flatnonzero(np.diff(np.r_[0, dentro.astype(int), 0]))
    tramos = [(int(BP[j - 1] - 1949), int(BP[i] - 1949), float(p[i:j].sum())) for i, j in zip(b[::2], b[1::2])]
    return tramos[::-1], lambda ac: float(p[BP - 1949 < ac].sum())


if __name__ == "__main__":
    print(calibrar(float(sys.argv[1]), float(sys.argv[2]))[0])
