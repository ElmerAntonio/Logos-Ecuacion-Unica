"""Pruebas de resistencia de la parte B de la ecuación, O(H:N | E) = O₀ · Π P(E_i | H, E_<i) / P(E_i | N, E_<i).

Todo aquí es N1 (matemática sobre probabilidades declaradas). Ningún número es una estimación histórica.
"""
import itertools
import math
import random
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog


# 1. Regla de la cadena cuando N es una mezcla de rivales -------------------------------------------------------------
def distribucion_azar(rng, k):
    """Distribución conjunta exacta (fracciones) de k indicios binarios, con dependencias arbitrarias."""
    v = [rng.randint(1, 60) for _ in range(2 ** k)]
    t = sum(v)
    return {e: F(x, t) for e, x in zip(itertools.product((0, 1), repeat=k), v)}


def prefijo(d, e):
    return sum(p for x, p in d.items() if x[:len(e)] == tuple(e))


def cadena_con_mezcla(h, rivales, pesos, e):
    """Devuelve (directo, cadena con pesos actualizados, cadena con pesos fijos) para el factor H : mezcla."""
    directo = h[e] / sum(w * r[e] for w, r in zip(pesos, rivales))
    act = fijo = F(1)
    w_act = list(pesos)
    for i in range(len(e)):
        num = prefijo(h, e[:i + 1]) / prefijo(h, e[:i])
        cond = [prefijo(r, e[:i + 1]) / prefijo(r, e[:i]) for r in rivales]
        den = sum(w * c for w, c in zip(w_act, cond))
        act *= num / den
        fijo *= num / sum(w * c for w, c in zip(pesos, cond))
        w_act = [w * c / den for w, c in zip(w_act, cond)]
    return directo, act, fijo


# 2. Qué se sabe del factor conjunto si solo se conocen los factores sueltos (cotas de Fréchet) -----------------------
def frechet(p):
    """Mínimo y máximo de P(todos los indicios) dadas solo sus probabilidades sueltas."""
    return max(0.0, sum(p) - (len(p) - 1)), min(p)


def frechet_lp(p):
    """Lo mismo por programación lineal sobre todas las distribuciones conjuntas posibles."""
    k = len(p)
    est = list(itertools.product((0, 1), repeat=k))
    A = [[1.0] * len(est)] + [[float(e[i]) for e in est] for i in range(k)]
    obj = [float(all(e)) for e in est]
    return tuple(s * linprog([s * x for x in obj], A_eq=A, b_eq=[1.0, *p], bounds=(0, 1)).fun for s in (1, -1))


def factor_entre(p_h, p_n):
    (a, b), (c, d) = frechet(p_h), frechet(p_n)
    return a / d, (math.inf if c == 0 else b / c)


# 3. Causa común: el factor se satura ---------------------------------------------------------------------------------
def factor_causa_comun(c_h, c_n, fiel, falso, k):
    """k testimonios que dependen de H solo a través de la convicción temprana C."""
    f = lambda c: c * fiel ** k + (1 - c) * falso ** k
    return f(c_h) / f(c_n)


# 4. Hipótesis no consideradas ----------------------------------------------------------------------------------------
def posterior_entre(prior_h, vero_h, rivales, prior_resto):
    """P(H | E) mínima y máxima si la verosimilitud del «resto no considerado» puede ser cualquiera entre 0 y 1."""
    a = prior_h * vero_h
    b = sum(p * v for p, v in rivales)
    return a / (a + b + prior_resto), a / (a + b)


def comprobar_intervalo(semilla=8, casos=300):
    """Con fracciones exactas: (contiene siempre a la probabilidad real, alcanza sus extremos, se reduce a O = O₀·Λ)."""
    rng = random.Random(semilla)
    dentro = extremos = reduce = True
    for _ in range(casos):
        w = [F(rng.randint(1, 50)) for _ in range(5)]
        ph, *pr, resto = [x / sum(w) for x in w]
        lh, *lr = [F(rng.randint(1, 99), 100) for _ in range(4)]
        lo, hi = posterior_entre(ph, lh, list(zip(pr, lr)), resto)
        real = lambda l0: ph * lh / (ph * lh + sum(p * v for p, v in zip(pr, lr)) + resto * l0)
        dentro &= lo <= real(F(rng.randint(0, 100), 100)) <= hi
        extremos &= lo == real(F(1)) and hi == real(F(0))
        a, b = posterior_entre(ph, lh, [(1 - ph, lr[0])], F(0))
        reduce &= a == b and a / (1 - a) == ph / (1 - ph) * lh / lr[0]
    return dentro, extremos, reduce


# 5. Física casi compartida -------------------------------------------------------------------------------------------
def factor_fisica(delta, semilla=5, n=400):
    """Λ_física al deformar previa y verosimilitud de N dentro de un margen total e^±δ. Devuelve mínimo y máximo hallados."""
    rng = np.random.default_rng(semilla)
    x = np.linspace(-5, 5, 2001)
    base = np.exp(-x ** 2 / 2)
    base /= base.sum()
    ver = np.exp(-(x - 0.7) ** 2 / 0.5)
    out = [float((base * ver).sum() / (base * ver * np.exp(s * delta)).sum()) for s in (-1, 1)]
    for _ in range(n):
        g = np.interp(x, np.linspace(-5, 5, 9), rng.uniform(-delta, delta, 9))
        out.append(float((base * ver).sum() / (base * ver * np.exp(g)).sum()))
    return min(out), max(out)


def resumen(semilla=20261226, casos=200):
    rng = random.Random(semilla)
    iguales, desvio = True, 1.0
    for _ in range(casos):
        k = rng.choice((2, 3, 4))
        h, r1, r2, r3 = (distribucion_azar(rng, k) for _ in range(4))
        w = [F(x) for x in (rng.randint(1, 9), rng.randint(1, 9), rng.randint(1, 9))]
        w = [x / sum(w) for x in w]
        d, a, f = cadena_con_mezcla(h, [r1, r2, r3], w, (1,) * k)
        iguales &= d == a
        desvio = max(desvio, float(f / d), float(d / f))
    return {"cadena_exacta": iguales, "peor_desvio_pesos_fijos": desvio}


if __name__ == "__main__":
    print(resumen())
    print("cinco indicios de Λ = 2 (0,9 frente a 0,45):", factor_entre([0.9] * 5, [0.45] * 5), "producto", 2 ** 5)
    print("cinco indicios de Λ = 2 (0,8 frente a 0,4):", factor_entre([0.8] * 5, [0.4] * 5))
    for k in (1, 2, 4, 8, 20):
        print("causa común, k =", k, factor_causa_comun(0.95, 0.10, 0.9, 0.2, k), "producto", factor_causa_comun(0.95, 0.10, 0.9, 0.2, 1) ** k)
    print("no consideradas:", posterior_entre(1 / 21, 1.0, [(18 / 21, 1e-6)], 2 / 21))
    print("física casi compartida:", {d: factor_fisica(d) for d in (0.1, 1.0)})
