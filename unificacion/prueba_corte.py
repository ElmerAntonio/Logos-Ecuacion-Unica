"""Comprobaciones pedidas por la ronda 2 de críticos. Todas son posteriores a ver los datos: diagnostican, no confirman.

1. Control del código: I(X;S|E) calculada de forma directa frente a la resta I(X;S) − I(X;E).
2. ¿Se cumple el corte? Dos pruebas: vueltas al valor original (ruta que rodea el cuello) y posiciones propensas (causa común).
   Con la potencia de la primera: cuántas veces detecta un desvío fabricado.
3. Cambios repetidos en todo el árbol con tres modelos: libre, código genético y restringido.
4. Cuántas posiciones sostienen la pérdida de 64 bits.
5. Fondo cósmico: cuánto cambia el número según el corte en ℓ, y lo que Planck midió de verdad.
Uso: python unificacion/prueba_corte.py   (escribe unificacion/resultados_corte.json)
"""
import json, math, random
from balance_bits import AA, DIR, IDX, MUT, SITIOS, construir, hojas, info_canal, p_igual, posterior
from balance_bits import simular as simular_sitio
from errores_repetidos import contar, nodos, simular

BASES = "TCAG"
CODIGO = dict(zip([a + b + c for a in BASES for b in BASES for c in BASES],
                  "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"))
CODONES = {a: [c for c, x in CODIGO.items() if x == a] for a in AA}


def balance(hijos, corte, muestras=60000, semilla=3):
    """Pérdidas en bits con el modelo libre: (total H(X|E), I(X;S|E) directa, error estándar de cada una)."""
    rng, hs, m = random.Random(semilla), set(hojas(hijos, corte)), MUT[corte]
    q = p_igual(m); r = (1 - q) / 19
    tot, cond, vistos = [], [], {}
    for _ in range(muestras):
        x = rng.randrange(20)
        s = x if rng.random() < q else rng.choice([a for a in range(20) if a != x])
        d = simular_desde(hijos, corte, s, rng)
        clave = tuple(d[h] for h in sorted(hs))
        if clave not in vistos:
            ps = posterior(hijos, d, corte, hs)                      # P(s|E), con previa uniforme
            pxs = [[ps[b] * (q if a == b else r) for b in range(20)] for a in range(20)]
            px = [sum(f) for f in pxs]
            vistos[clave] = (-sum(v * math.log2(v) for v in px),
                             sum(v * math.log2(v / (px[a] * ps[b])) for a, f in enumerate(pxs) for b, v in enumerate(f) if v > 0))
        h, c = vistos[clave]; tot.append(h); cond.append(c)
    def media(v):
        mu = sum(v) / len(v); return mu * SITIOS, math.sqrt(sum((y - mu) ** 2 for y in v)) / len(v) * SITIOS
    return media(tot), media(cond)


def simular_desde(hijos, raiz, valor, rng):
    est, pila = {raiz: valor}, [raiz]
    while pila:
        n = pila.pop()
        for h in hijos.get(n, []):
            est[h] = est[n] if rng.random() < p_igual(MUT[h]) else rng.choice([a for a in range(20) if a != est[n]])
            pila.append(h)
    return est


def vueltas(hijos, est, corte):
    """Copias finales que muestran otra vez el valor original en posiciones que el corte había cambiado."""
    return sum(est[h][i] == est[21][i] for i in range(SITIOS) if est[corte][i] != est[21][i] for h in hojas(hijos, corte))


def desviar(hijos, est, c, rng):
    """Cada copia final toma del original una fracción c de sus posiciones, sin pasar por el corte."""
    return {n: ([est[21][i] if rng.random() < c else x for i, x in enumerate(s)] if n <= 19 else s) for n, s in est.items()}


def simular_codones(hijos, est21, rng):
    """Mutaciones de una sola letra del ADN, todas igual de probables, sin selección (codón inicial al azar)."""
    est = {21: [rng.choice(CODONES[AA[a]]) for a in est21]}
    pila = [21]
    while pila:
        n = pila.pop()
        for h in hijos.get(n, []):
            s, hechas = est[n][:], 0
            while hechas < MUT[h]:
                i, j = rng.randrange(SITIOS), rng.randrange(3)
                nuevo = s[i][:j] + rng.choice([b for b in BASES if b != s[i][j]]) + s[i][j + 1:]
                if CODIGO[nuevo] == "*":
                    continue
                hechas += CODIGO[nuevo] != CODIGO[s[i]]
                s[i] = nuevo
            est[h] = s; pila.append(h)
    return {n: [IDX[CODIGO[c]] for c in s] for n, s in est.items()}


def resumen(v):
    v = sorted(v); n = len(v)
    return dict(bajo=v[int(.025 * n)], media=round(sum(v) / n, 2), alto=v[int(.975 * n) - 1], minimo=v[0], maximo=v[-1])


def main():
    sec, hijos = construir()
    real = {n: [IDX[c] for c in s] for n, s in sec.items()}
    todos, cortes, rng = nodos(hijos, 21), hijos[21], random.Random(2026)
    res = dict(aviso="Análisis posteriores a ver los datos.")

    bits = json.loads((DIR / "resultados_bits.json").read_text(encoding="utf-8"))["comun"]
    total = math.log2(20) * SITIOS
    res["control_balance"] = {}
    for c in cortes:
        (h, eh), (i, ei) = balance(hijos, c)
        antes = total - SITIOS * info_canal(MUT[c])
        res["control_balance"][str(c)] = dict(antes_del_corte=antes, despues_directa=i, error=ei, despues_por_resta=h - antes, prevista=h, error_prevista=eh,
                                              observada=bits[str(c)]["observada"], cociente=bits[str(c)]["observada"] / h)
    hs, rng2, v = set(hojas(hijos, 21)), random.Random(8), []
    for _ in range(60000):
        p = posterior(hijos, simular_sitio(hijos, 21, rng2), 21, hs)
        v.append(-sum(x * math.log2(x) for x in p if x > 0))
    mu = sum(v) / len(v)
    res["control_balance"]["todas"] = dict(prevista=mu * SITIOS, error_prevista=math.sqrt(sum((x - mu) ** 2 for x in v)) / len(v) * SITIOS, observada=bits["todas"]["observada"])

    # 2. Corte
    libres = [simular(hijos, rng, 1.0, 19) for _ in range(400)]
    genes = [simular_codones(hijos, real[21], rng) for _ in range(300)]
    restr = [simular(hijos, rng, .4, 3) for _ in range(300)]
    corte = {}
    for c in cortes:
        nulo = sorted(vueltas(hijos, e, c) for e in libres)
        lim = nulo[int(.95 * len(nulo))]
        pot = {str(x): sum(vueltas(hijos, desviar(hijos, e, x, rng), c) > lim for e in libres[:200]) / 200 for x in (.05, .1, .2, .3)}
        otros = {k: resumen([vueltas(hijos, e, c) for e in g]) for k, g in dict(codigo_genetico=genes, restringido=restr).items()}
        camb = [i for i in range(SITIOS) if real[c][i] != real[21][i]]
        var = {i for i in range(SITIOS) if any(real[h][i] != real[c][i] for h in hojas(hijos, c))}
        corte[str(c)] = dict(cambiadas=len(camb), vueltas=vueltas(hijos, real, c), limite_95=lim, potencia=pot, con_otros_modelos=otros,
                             propensas=len(var & set(camb)), otras_variables=len(var - set(camb)), otras=SITIOS - len(camb))
    a = sum(v["propensas"] for v in corte.values()); n = sum(v["cambiadas"] for v in corte.values())
    mezcla = 0
    for _ in range(20000):
        t = 0
        for v in corte.values():
            nv = v["propensas"] + v["otras_variables"]
            t += sum(x < nv for x in rng.sample(range(SITIOS), v["cambiadas"]))
        mezcla += t >= a
    res["corte"] = dict(ramas=corte, propensas=a, cambiadas=n, otras_variables=sum(v["otras_variables"] for v in corte.values()), otras=sum(v["otras"] for v in corte.values()),
                        esperadas=sum((v["propensas"] + v["otras_variables"]) * v["cambiadas"] / SITIOS for v in corte.values()), p=(mezcla + 1) / 20001)

    # 3. Repeticiones, árbol completo
    st = lambda e: (lambda n, i: e[n][i])
    pos, rep = contar(hijos, todos, 21, st(real))
    res["repetidos"] = dict(real=dict(posiciones=pos, repetidos=rep))
    modelos = dict(libre=lambda: simular(hijos, rng, 1.0, 19), codigo_genetico=lambda: simular_codones(hijos, real[21], rng), restringido=lambda: simular(hijos, rng, .4, 3))
    for nombre, f in modelos.items():
        r = [contar(hijos, todos, 21, st(f())) for _ in range(300)]
        res["repetidos"][nombre] = dict(posiciones=resumen([x[0] for x in r]), repetidos=resumen([x[1] for x in r]))

    # 4. Reparto de la pérdida
    hs = set(hojas(hijos, 21))
    porsitio = [-math.log2(posterior(hijos, {n: real[n][i] for n in hs}, 21, hs)[real[21][i]]) for i in range(SITIOS)]
    orden = sorted(range(SITIOS), key=lambda i: -porsitio[i])
    boot = [sum(rng.choices(porsitio, k=SITIOS)) for _ in range(5000)]
    res["reparto"] = dict(total=sum(porsitio), mayores=[[i + 1, round(porsitio[i], 1)] for i in orden[:6]],
                          tres=sum(porsitio[i] for i in orden[:3]) / sum(porsitio), remuestreo=resumen(boot))

    # 5. Cosmos: solo temperatura, previa gaussiana de anchura 1 en ln A
    f = lambda N: .5 * math.log2(1 + N / 2)
    res["cosmos"] = dict(por_corte={str(L): dict(modos=(L + 1) ** 2 - 4, bits=f((L + 1) ** 2 - 4), error=math.sqrt(2 / ((L + 1) ** 2 - 4))) for L in (30, 1600, 2500)},
                         ideal_modos_planck=f(1_430_000), planck_real=dict(sigma_lnA=.014, bits=.5 * math.log2(1 + 1 / .014 ** 2)))
    (DIR / "resultados_corte.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False, indent=1))
