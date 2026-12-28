"""Cuarto término del balance: lo que se pierde por usar un modelo equivocado.

Si la verdad es P y se razona con Q:   E[−log2 Q(X|E)] = H(X|E) + costo,   costo = E[log2 P(X|E)/Q(X|E)] ≥ 0  (divergencia de Kullback-Leibler).
Con H(X) la incertidumbre inicial:     lo aprovechado = H(X) − E[−log2 Q(X|E)] = paso − pendiente + desvío − costo.
Es una identidad conocida (entropía cruzada). Aquí se calcula para la genealogía de Randall y otros (2016), tomando como verdad el modelo
corriente ajustado a las 19 copias finales y como modelo equivocado el libre. Análisis posterior a ver los datos.
Uso: python unificacion/costo_modelo.py   (escribe unificacion/resultados_costo.json)
"""
import json
import numpy as np
from balance_bits import DIR, IDX, SITIOS, construir
from modelo_corriente import Modelo


def main(n=240000):
    sec, hijos = construir()
    real = {k: np.array([IDX[c] for c in s]) for k, s in sec.items()}
    aj = json.loads((DIR / "resultados_modelo.json").read_text(encoding="utf-8"))["modelos"]["corriente"]
    P, Q = Modelo(hijos, aj["alfa"], aj["kappa"]), Modelo(hijos, None, None)
    e = P.simular(np.random.default_rng(2028), n)
    H = float(-(P.pi * np.log2(P.pi)).sum() * SITIOS)
    res = dict(aviso="Supone que el modelo corriente es la verdad; el costo real puede ser mayor.", H=H)
    for nombre, ramas in {**{str(c): [c] for c in hijos[21]}, "todas": hijos[21]}.items():
        def bits(m, d):
            return -np.log2(m.posterior(d, ramas)[np.arange(len(d[21])), d[21]])
        p, q = bits(P, e), bits(Q, e)
        res[nombre] = dict(falta=float(p.mean() * SITIOS), costo=float((q - p).mean() * SITIOS), error_costo=float((q - p).std() / n ** .5 * SITIOS),
                           aprovechado=H - float(q.mean() * SITIOS), caso_real_con_libre=float(bits(Q, real).sum()), caso_real_con_corriente=float(bits(P, real).sum()))
    (DIR / "resultados_costo.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False, indent=1))
