"""Sensibilidad exploratoria de AQ con Y libre por galaxia. N1 condicional al ajuste."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

import galaxias as gx


def analizar(n_boot=40):
    gal = gx.cargar_crudo()
    if not gal or any(not len(g['vo']) for g in gal):
        raise ValueError('Faltan curvas válidas')
    vmax = np.array([g['vo'].max() for g in gal])
    # Precalcula perfiles por galaxia sobre una malla fina para acelerar el bootstrap.
    # El ajuste central se obtiene con el optimizador original.
    grid = np.linspace(-10.6, -9.4, 241)
    perfiles = np.array([[gx.chi2_rar_Y(10**x, [g]) for x in grid] for g in gal])
    def central(indices):
        return float(10**minimize_scalar(lambda x: gx.chi2_rar_Y(10**x, [gal[i] for i in indices]),
                                         bounds=(-10.6, -9.4), method='bounded').x)
    def bootstrap(indices):
        rng = np.random.default_rng(3)
        valores = []
        for _ in range(n_boot):
            muestra = rng.choice(indices, len(indices), replace=True)
            curva = perfiles[muestra].sum(axis=0)
            k = int(curva.argmin())
            # Interpolación parabólica local en log10(a0).
            dx = 0.0 if k in (0, len(grid)-1) else 0.5*(curva[k-1]-curva[k+1])/(curva[k-1]-2*curva[k]+curva[k+1])
            valores.append(10**(grid[k]+np.clip(dx, -1, 1)*(grid[1]-grid[0])))
        return float(np.std(valores))
    out = {}
    for corte in (40, 50, 60, 70, 80):
        elegidos = np.flatnonzero(vmax >= corte)
        mediana = float(np.median(vmax[elegidos]))
        grupos = [elegidos[vmax[elegidos] > mediana], elegidos[vmax[elegidos] <= mediana]]
        a, b = [central(g) for g in grupos]
        ea, eb = [bootstrap(g) for g in grupos]
        out[str(corte)] = dict(n=len(elegidos), mediana=mediana, n_grupos=list(map(len, grupos)),
                               a0=[a, b], error_bootstrap=[ea, eb], sigma=abs(a-b)/np.hypot(ea, eb))
    return out


if __name__ == '__main__':
    resultado = analizar()
    texto = json.dumps(resultado, indent=2, ensure_ascii=False)
    print(texto)
    Path(__file__).with_name('resultados_cortes_codex.json').write_text(texto+'\n', encoding='utf-8')
