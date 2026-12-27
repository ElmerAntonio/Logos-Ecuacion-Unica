"""Ecuación del balance: I(X;E) = I(X;S) − I(X;S|E), calculada con números en dos áreas (vida y cosmos).

Vida: genealogía real de Randall y otros (2016), sin parámetros ajustados. Cosmos: una amplitud medida con N modos.
Uso: python unificacion/balance_bits.py   (escribe unificacion/resultados_bits.json)
"""
import json, math, pathlib, random
from huella import arbol_minimo, leer_fasta, RAMAS, DIR

AA = "ACDEFGHIKLMNPQRSTVWY"
IDX = {a: i for i, a in enumerate(AA)}
SITIOS = 225
# Mutaciones no sinónimas totales por rama (incluye reversiones), tabla suplementaria 1c.
MUT = {**RAMAS, 1: 12, 2: 13, 3: 17, 5: 13, 7: 14, 9: 16, 10: 14, 12: 13, 13: 14, 15: 13, 18: 17, 19: 14, 22: 20, 24: 8, 28: 5, 33: 9, 37: 18}


def p_igual(m):
    """Probabilidad de conservar el aminoácido tras m mutaciones repartidas al azar en 225 posiciones (modelo de tasas iguales)."""
    return 1 / 20 + 19 / 20 * math.exp(-20 / 19 * m / SITIOS)


def construir():
    sec = leer_fasta(DIR / "datos/randall2016.fasta")
    hijos = {}
    for u, v, _ in arbol_minimo(sec):
        hijos.setdefault(u, []).append(v)
    return sec, hijos


def hojas(hijos, n):
    return [n] if n <= 19 else [x for h in hijos.get(n, []) for x in hojas(hijos, h)]


def posterior(hijos, datos, raiz, elegidas):
    """P(aminoácido en la raíz | hojas elegidas) en una posición, por poda de Felsenstein. datos[n] = índice observado."""
    def verosimil(n):
        if n <= 19:
            return [1.0 if a == datos[n] else 0.0 for a in range(20)] if n in elegidas else None
        L, algo = [1.0] * 20, False
        for h in hijos.get(n, []):
            l = verosimil(h)
            if l is None:
                continue
            algo, q = True, p_igual(MUT[h])
            r, suma = (1 - q) / 19, sum(l)
            L = [x * (r * suma + (q - r) * l[a]) for a, x in enumerate(L)]
        return L if algo else None
    L = verosimil(raiz)
    s = sum(L)
    return [x / s for x in L]


def simular(hijos, raiz, rng):
    est, pila = {raiz: rng.randrange(20)}, [raiz]
    while pila:
        n = pila.pop()
        for h in hijos.get(n, []):
            est[h] = est[n] if rng.random() < p_igual(MUT[h]) else rng.choice([a for a in range(20) if a != est[n]])
            pila.append(h)
    return est


def perdida(hijos, sec, raiz, elegidas, muestras=4000, semilla=5):
    """Bits que faltan para conocer la raíz completa: (previstos, observados, desviación típica prevista)."""
    elegidas, rng = set(elegidas), random.Random(semilla)
    sim = []
    for _ in range(muestras):
        d = simular(hijos, raiz, rng)
        sim.append(-math.log2(posterior(hijos, d, raiz, elegidas)[d[raiz]]))
    media = sum(sim) / len(sim)
    var = sum((x - media) ** 2 for x in sim) / len(sim)
    obs = 0.0
    for i in range(SITIOS):
        d = {n: IDX[s[i]] for n, s in sec.items()}
        obs -= math.log2(posterior(hijos, d, raiz, elegidas)[d[raiz]])
    return media * SITIOS, obs, math.sqrt(var * SITIOS)


def info_canal(m):
    """Bits por posición que pasan por una rama con m mutaciones: I(X;S)."""
    q = p_igual(m)
    return math.log2(20) + q * math.log2(q) + (1 - q) * math.log2((1 - q) / 19)


def main():
    sec, hijos = construir()
    total = math.log2(20) * SITIOS
    ramas = {h: hojas(hijos, h) for h in hijos[21]}
    res = dict(total_bits=total, comun={}, ramas={}, antepasados={})
    casos = {"todas": [x for v in ramas.values() for x in v], **{str(h): v for h, v in ramas.items()}}
    for nombre, hs in casos.items():
        p, o, s = perdida(hijos, sec, 21, hs)
        fila = dict(copias=len(hs), prevista=p, observada=o, desviacion=s, cociente=o / p)
        if nombre != "todas":
            fila["antes_del_corte"] = total - SITIOS * info_canal(MUT[int(nombre)])   # H(X) − I(X;S): no vuelve
            fila["despues_del_corte"] = p - fila["antes_del_corte"]                   # I(X;S|E): se reduce con más copias
        res["comun"][nombre] = fila
    sp = so = 0
    for n in range(21, 38):
        p, o, s = perdida(hijos, sec, n, hojas(hijos, n), muestras=1500)
        res["antepasados"][n] = dict(prevista=p, observada=o); sp += p; so += o
    res["suma_antepasados"] = dict(prevista=sp, observada=so, cociente=so / sp)
    # Cosmos: X = amplitud (log natural, previa gaussiana de anchura 1), S = el cielo que nos tocó, E = el mapa medido.
    # Con N modos independientes la varianza de ln A es 2/N. Aproximación gaussiana.
    n_cielo, n_planck = 1601 ** 2 - 4, 1_430_000
    f = lambda n: 0.5 * math.log2(1 + n / 2)
    res["cosmos"] = dict(modos_cielo_l1600=n_cielo, modos_planck=n_planck, I_XS=f(n_cielo), I_XE=f(n_planck), falta=f(n_cielo) - f(n_planck),
                         error_corte=math.sqrt(2 / n_cielo), error_medido=math.sqrt(2 / n_planck))
    (DIR / "resultados_bits.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False))
