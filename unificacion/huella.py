"""Teoría de la huella: teoremas comprobados con cálculo y prueba con una genealogía real.

Notación
  H, N     dos hipótesis sobre un suceso pasado
  S        corte: conjunto de estados intermedios que separa el suceso de todas las huellas E que hoy se conservan
  BF(E)    factor de Bayes = P(E|H) / P(E|N)   (sin unidades)
  r(s)     P(S = s|H) / P(S = s|N)
  eta      fracción máxima de información que deja pasar un canal (0 a 1)
Uso: python unificacion/huella.py   (escribe unificacion/resultados_huella.json)
"""
import itertools, json, math, pathlib, random
from fractions import Fraction

DIR = pathlib.Path(__file__).resolve().parent


# ---------- Teoremas ----------
def cota_corte(ph, pn):
    """Mínimo y máximo de r(s) en un corte: ninguna huella posterior da un BF fuera de ese intervalo."""
    r = [a / b for a, b in zip(ph, pn) if b > 0]
    return min(r), (math.inf if any(b == 0 and a > 0 for a, b in zip(ph, pn)) else max(r))


def ley_al_azar(rng, n):
    x = [rng.randint(1, 20) for _ in range(n)]
    return [Fraction(a, sum(x)) for a in x]


def comprobar_corte(intentos=2000, semilla=1):
    """Suceso → S (hasta 4 estados) → red de huellas con dependencias arbitrarias dado S. Aritmética exacta."""
    rng, fallos, vieja_falla = random.Random(semilla), 0, 0
    for _ in range(intentos):
        m, k = rng.randint(2, 4), rng.randint(2, 8)          # k combinaciones posibles de todas las huellas juntas
        ph, pn = ley_al_azar(rng, m), ley_al_azar(rng, m)
        canal = [ley_al_azar(rng, k) for _ in range(m)]      # P(E|S), igual para H y N
        lo, hi = cota_corte(ph, pn)
        for e in range(k):
            bf = sum(p * canal[s][e] for s, p in enumerate(ph)) / sum(p * canal[s][e] for s, p in enumerate(pn))
            fallos += not lo <= bf <= hi
            vieja_falla += bf > ph[0] / pn[0]                # la cota anterior del repositorio: solo el estado «hubo convicción»
    return dict(intentos=intentos, fallos=fallos, la_cota_anterior_falla=vieja_falla)


def info_mutua(px, canal):
    py = [sum(p * canal[x][y] for x, p in enumerate(px)) for y in range(len(canal[0]))]
    return sum(p * canal[x][y] * math.log2(canal[x][y] / py[y]) for x, p in enumerate(px) for y in range(len(py)) if canal[x][y] > 0)


def cadena_binaria(eps, n):
    """Información (bits) que queda de un bit tras n copias con probabilidad de error eps, y su cota (1 − 2·eps)^(2n)."""
    d = (1 - (1 - 2 * eps) ** n) / 2
    return info_mutua([0.5, 0.5], [[1 - d, d], [d, 1 - d]]), (1 - 2 * eps) ** (2 * n)


def arbol_acierto(b, eps, niveles):
    """Probabilidad de acertar la raíz de un árbol con b copias por ejemplar, sabiendo todas las copias finales (recursión exacta por muestreo de densidad)."""
    rng = random.Random(7)
    pob = [math.inf] * 4000                                  # log-odds a favor del estado verdadero; las hojas se conocen
    th = 1 - 2 * eps
    def paso(L):                                             # mensaje de un hijo a través del canal
        t = 1.0 if L == math.inf else math.tanh(L / 2)
        return 2 * math.atanh(max(-0.999999999999, min(0.999999999999, th * t)))
    for _ in range(niveles):
        nueva = []
        for _ in range(4000):
            tot = 0.0
            for _ in range(b):
                L = rng.choice(pob)
                tot += paso(L) * (1 if rng.random() > eps else -1)   # verdad = +1
            nueva.append(tot)
        pob = nueva
    return sum(1.0 if L > 0 else 0.5 if L == 0 else 0.0 for L in pob) / len(pob)


# ---------- Genealogía real ----------
def leer_fasta(ruta):
    sec, k = {}, None
    for l in pathlib.Path(ruta).read_text(encoding="utf-8").splitlines():
        if l.startswith(">"):
            k = int(l[1:].split()[0]); sec[k] = ""
        else:
            sec[k] += l.strip()
    return sec


def distancia(a, b):
    return sum(x != y for x, y in zip(a, b))


def arbol_minimo(sec):
    """Árbol de recorrido mínimo; las hojas (1-19) solo se enganchan a antepasados."""
    dentro, aristas = {21}, []
    while len(dentro) < len(sec):
        d, u, v = min((distancia(sec[u], sec[v]), u, v) for u in dentro if u > 19 for v in sec if v not in dentro)
        dentro.add(v); aristas.append((u, v, d))
    # El artículo dice que el nodo 24 tiene cuatro hojas descendientes y su tabla da 7 mutaciones en su rama y 1 en la del 26:
    # el orden real es 23 → 24 → 26. El árbol mínimo los invierte porque la rama del 26 deshizo una mutación.
    aristas = [a for a in aristas if a[1] not in (24, 26)]
    return aristas + [(23, 24, distancia(sec[23], sec[24])), (24, 26, distancia(sec[24], sec[26]))]


# Mutaciones no sinónimas observadas en la rama que lleva a cada nodo (tabla suplementaria 1c del artículo).
RAMAS = {1: 11, 2: 11, 3: 16, 4: 9, 5: 12, 6: 11, 7: 13, 8: 12, 9: 15, 10: 13, 11: 13, 12: 11, 13: 13, 14: 17, 15: 12, 16: 16, 17: 11,
         18: 16, 19: 13, 22: 19, 23: 4, 24: 7, 25: 10, 26: 1, 27: 1, 28: 4, 29: 4, 30: 7, 31: 9, 32: 2, 33: 8, 34: 9, 35: 2, 36: 4, 37: 17}


def fitch(hijos, sec, raiz, hojas):
    """Conjuntos de Fitch en la raíz para las hojas elegidas, por posición. Con más de dos hijos usa los estados más votados."""
    def sube(n):
        if n <= 19:
            return [{c} for c in sec[n]] if n in hojas else None
        partes = [p for p in (sube(h) for h in hijos.get(n, [])) if p]
        if not partes:
            return None
        res = []
        for sitio in zip(*partes):
            votos = {}
            for s in sitio:
                for c in s:
                    votos[c] = votos.get(c, 0) + 1
            m = max(votos.values()); res.append({c for c, v in votos.items() if v == m})
        return res
    return sube(raiz)


def error_raiz(hijos, sec, raiz, hojas):
    est = fitch(hijos, sec, raiz, set(hojas))
    return sum(1 - (1 / len(s) if c in s else 0) for s, c in zip(est, sec[raiz]))


def prueba_real(muestras=400, semilla=3):
    sec = leer_fasta(DIR / "datos/randall2016.fasta")
    aristas = arbol_minimo(sec)
    hijos, padre = {}, {}
    for u, v, d in aristas:
        hijos.setdefault(u, []).append(v); padre[v] = (u, d)
    # La distancia entre extremos no puede superar las mutaciones contadas en la rama (varias pueden caer en la misma posición).
    incoherentes = {v: (d, RAMAS[v]) for v, (u, d) in padre.items() if d > RAMAS[v]}
    def hojas(n):
        return [n] if n <= 19 else [x for h in hijos.get(n, []) for x in hojas(h)]
    ramas = {h: hojas(h) for h in hijos[21]}
    rng, curvas = random.Random(semilla), {"una": {}, "varias": {}}
    grandes = [h for h, x in ramas.items() if len(x) >= 2]
    for h in grandes:
        for k in range(1, len(ramas[h]) + 1):
            combos = list(itertools.combinations(ramas[h], k))
            combos = combos if len(combos) <= muestras else rng.sample(combos, muestras)
            e = [error_raiz(hijos, sec, 21, c) for c in combos]
            curvas["una"].setdefault(h, {})[k] = sum(e) / len(e)
    todas = [x for v in ramas.values() for x in v]
    for k in range(len(ramas), len(todas) + 1):
        e = []
        for _ in range(muestras):
            c = {rng.choice(v) for v in ramas.values()}      # al menos una copia de cada rama
            c |= set(rng.sample([x for x in todas if x not in c], k - len(c)))
            e.append(error_raiz(hijos, sec, 21, c))
        curvas["varias"][k] = sum(e) / len(e)
    minimo = {h: distancia(sec[h], sec[21]) for h in ramas}
    # Prueba directa del supuesto (añadida después de ver el resultado): en las posiciones que el cuello de botella ya había
    # cambiado, ¿cuántas veces recuperan el original las copias de esa rama?
    recupera = {}
    for h in ramas:
        est = fitch(hijos, sec, 21, set(ramas[h]))
        perdidas = [i for i in range(225) if sec[h][i] != sec[21][i]]
        recupera[h] = [sum(1 / len(est[i]) for i in perdidas if sec[21][i] in est[i]), len(perdidas)]
    return dict(aristas=aristas, incoherentes=incoherentes, ramas=ramas, minimo=minimo, recupera=recupera, curvas=curvas)


# ---------- Intervalo con lo no considerado ----------
def intervalo(pi_h, l_h, rivales, pi_0):
    """P(H|E) mínimo y máximo. rivales = [(previa, verosimilitud)]; pi_0 = previa de lo no considerado, con verosimilitud de 0 a 1."""
    a, b = pi_h * l_h, sum(p * l for p, l in rivales)
    return a / (a + b + pi_0), a / (a + b)


# ---------- Balance por áreas ----------
def balance():
    mu = 1.30e-8                                             # sustituciones por base y generación (Noyes y otros 2026)
    return dict(
        cosmos_precision=math.sqrt(2 / 1_430_000),           # error relativo mínimo de una amplitud con N modos (Planck 2018 I)
        adn_queda_10_vidas=0.5 ** 10, adn_vida_media=521,    # años; 242 pares de bases, 13,1 °C (Allentoft 2012)
        genes_generaciones_mitad=0.75 * math.log(2) / mu,    # modelo de Jukes-Cantor sin selección
        virus_copias_mitad=0.75 * math.log(2) / 1e-4,        # tasa intermedia del intervalo 1e-3 a 1e-6 (Domingo 2021)
        obras_sobreviven=[1 - 1 / 2.3, 1 - 1 / 2.6],         # nacimiento y muerte con λ/μ de 2,3 a 2,6 (Camps 2026), una copia inicial
        intervalo={str(l): intervalo(1 / 21, l, [(18 / 21, l * 1e-6)], 2 / 21) for l in (1.0, 0.5, 0.1, 0.01)})


if __name__ == "__main__":
    r = dict(corte=comprobar_corte(), real=prueba_real(), balance=balance())
    r["cadena"] = {str(e): [cadena_binaria(e, n) for n in (1, 5, 10, 50, 100)] for e in (0.001, 0.01, 0.05)}
    r["arbol"] = {f"b={b}, eps={e}": dict(bλ2=round(b * (1 - 2 * e) ** 2, 3), acierto=[round(arbol_acierto(b, e, n), 3) for n in (2, 5, 10, 20)])
                  for b, e in ((2, 0.05), (2, 0.1), (2, 0.2), (2, 0.3), (3, 0.2))}
    (DIR / "resultados_huella.json").write_text(json.dumps(r, ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in r.items()}, ensure_ascii=False, indent=None, default=str))
