"""¿Son independientes los errores de ramas independientes? Diagnóstico hecho DESPUÉS de que fallara la predicción de los bits.

Cuenta los cambios idénticos en ramas distintas de la genealogía real y los compara con dos modelos:
  libre       cualquier posición cambia a cualquiera de los otros 19 aminoácidos
  restringido solo cambia una fracción f de las posiciones, y cada una solo admite k alternativas
f y k se calibran con la rama 22; el resto del árbol y la pérdida total no se usan para calibrar.
Uso: python unificacion/errores_repetidos.py   (escribe unificacion/resultados_errores.json)
"""
import json, math, random
from collections import Counter
from balance_bits import AA, DIR, IDX, MUT, SITIOS, construir, hojas, posterior


def nodos(hijos, n):
    return [x for h in hijos.get(n, []) for x in [h] + nodos(hijos, h)]


def contar(hijos, dentro, raiz, estado):
    """(posiciones que cambian, cambios repetidos en ramas distintas); estado(n, i) da el aminoácido."""
    padre = {v: u for u, vs in hijos.items() for v in vs}
    ev = Counter()
    for i in range(SITIOS):
        for v in dentro:
            a, b = estado(padre[v], i), estado(v, i)
            if a != b:
                ev[(i, a, b)] += 1
    return len({k[0] for k in ev}), sum(c - 1 for c in ev.values())


def simular(hijos, rng, f, k, raiz=21):
    est = {raiz: [rng.randrange(20) for _ in range(SITIOS)]}
    variables = rng.sample(range(SITIOS), max(1, round(f * SITIOS)))
    opciones = {i: [est[raiz][i]] + rng.sample([a for a in range(20) if a != est[raiz][i]], k) for i in variables}
    pila = [raiz]
    while pila:
        n = pila.pop()
        for h in hijos.get(n, []):
            s = est[n][:]
            for _ in range(MUT[h]):
                i = rng.choice(variables)
                s[i] = rng.choice([a for a in opciones[i] if a != s[i]])
            est[h] = s; pila.append(h)
    return est


def perdida_ingenua(hijos, est, hs):
    """Bits que pierde quien supone errores libres e independientes."""
    return -sum(math.log2(posterior(hijos, {n: est[n][i] for n in hs}, 21, hs)[est[21][i]]) for i in range(SITIOS))


def main():
    sec, hijos = construir()
    real = {n: [IDX[c] for c in s] for n, s in sec.items()}
    todos, rama = nodos(hijos, 21), nodos(hijos, 22)
    fuera, hs = [n for n in todos if n not in rama and n != 22], set(hojas(hijos, 21))
    st = lambda e: (lambda n, i: e[n][i])
    res = dict(real=dict(todo=contar(hijos, todos, 21, st(real)), rama22=contar(hijos, rama, 21, st(real)), resto=contar(hijos, fuera, 21, st(real)),
                         perdida=perdida_ingenua(hijos, real, hs)))
    rng, mejor = random.Random(11), None
    for f in [x / 20 for x in range(4, 21)]:
        for k in (1, 2, 3, 4, 6, 9, 19):
            c = [contar(hijos, rama, 21, st(simular(hijos, rng, f, k))) for _ in range(12)]
            a, b = (sum(x[j] for x in c) / 12 for j in (0, 1))
            d = ((a - res["real"]["rama22"][0]) / 6) ** 2 + ((b - res["real"]["rama22"][1]) / 5) ** 2
            if mejor is None or d < mejor[0]:
                mejor = (d, f, k)
    _, f, k = mejor
    for nombre, (ff, kk) in {"libre": (1.0, 19), "restringido": (f, k)}.items():
        s = [simular(hijos, rng, ff, kk) for _ in range(200)]
        r = [contar(hijos, fuera, 21, st(e)) for e in s]
        p = sorted(perdida_ingenua(hijos, e, hs) for e in s[:100])
        rep = sorted(x[1] for x in r); cam = sorted(x[0] for x in r)
        res[nombre] = dict(f=ff, k=kk, resto_repetidos=[rep[5], sum(rep) / 200, rep[194]], resto_posiciones=[cam[5], sum(cam) / 200, cam[194]],
                           perdida=[p[2], sum(p) / 100, p[97]])
    (DIR / "resultados_errores.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False, indent=1))
