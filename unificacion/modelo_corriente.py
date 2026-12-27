"""El modelo que usan hoy los biólogos, aplicado a la misma genealogía, y el tercer término del balance medido en bits.

Modelo: mutaciones de una letra del ADN (con preferencia κ por las transiciones) y ritmo distinto en cada posición (gamma de forma α).
α y κ se estiman solo con las 19 copias finales, por máxima verosimilitud; los antepasados guardados no se usan para ajustar.
Análisis posterior a ver los datos y pedido por la ronda 3 de críticos.
Uso: python unificacion/modelo_corriente.py   (escribe unificacion/resultados_modelo.json; tarda cerca de un minuto)
"""
import json
import numpy as np
from scipy.linalg import expm
from scipy.special import gammainc
from scipy.stats import gamma
from balance_bits import AA, DIR, IDX, MUT, SITIOS, construir, hojas
from errores_repetidos import nodos
from prueba_corte import BASES, CODIGO, CODONES

CLASES = 6
TRANSICION = {"TC", "CT", "AG", "GA"}


def matriz(kappa):
    """(Q, π) entre aminoácidos por mutación de una letra; kappa = None da el modelo libre de 20 estados iguales."""
    if kappa is None:
        Q, pi = np.ones((20, 20)), np.full(20, 1 / 20)
    else:
        pi = np.array([len(CODONES[a]) for a in AA], float); pi /= pi.sum()
        Q = np.zeros((20, 20))
        for a in AA:
            for c in CODONES[a]:
                for j in range(3):
                    for b in BASES:
                        d = CODIGO[c[:j] + b + c[j + 1:]]
                        if b != c[j] and d not in ("*", a):
                            Q[IDX[a], IDX[d]] += (kappa if c[j] + b in TRANSICION else 1) / len(CODONES[a])
    np.fill_diagonal(Q, 0); np.fill_diagonal(Q, -Q.sum(1))
    return Q / -(pi @ np.diag(Q)), pi


def ritmos(alfa):
    """Ritmo medio de cada una de las clases de igual probabilidad de una gamma de media 1."""
    if alfa is None:
        return np.ones(1)
    cortes = gamma.ppf(np.arange(CLASES + 1) / CLASES, alfa, scale=1 / alfa)
    return np.diff(gammainc(alfa + 1, cortes * alfa)) * CLASES


class Modelo:
    def __init__(self, hijos, alfa, kappa):
        self.hijos, self.r = hijos, ritmos(alfa)
        Q, self.pi = matriz(kappa)
        self.P = {h: np.array([expm(Q * MUT[h] / SITIOS * r) for r in self.r]).clip(0) for v in hijos.values() for h in v}

    def verosimil(self, datos, raiz):
        """L[clase, posición, estado] de las copias finales bajo `raiz`."""
        if raiz <= 19:
            return np.broadcast_to(np.eye(20)[datos[raiz]], (len(self.r), len(datos[raiz]), 20))
        L = 1.0
        for h in self.hijos[raiz]:
            L = L * (self.verosimil(datos, h) @ self.P[h].transpose(0, 2, 1))
        return L

    def lnL(self, datos):
        return float(np.log((self.verosimil(datos, 21) @ self.pi).mean(0)).sum())

    def posterior(self, datos, hijas=None):
        """P(aminoácido del original | copias finales de las ramas elegidas)."""
        L = 1.0
        for h in hijas or self.hijos[21]:
            L = L * (self.verosimil(datos, h) @ self.P[h].transpose(0, 2, 1))
        p = L.mean(0) * self.pi
        return p / p.sum(1, keepdims=True)

    def simular(self, rng, n=SITIOS, x=None):
        x = rng.choice(20, n, p=self.pi) if x is None else np.asarray(x)
        c, est, pila = rng.integers(len(self.r), size=len(x)), {21: x}, [21]
        while pila:
            u = pila.pop()
            for h in self.hijos.get(u, []):
                ac = self.P[h][c, est[u]].cumsum(1)
                est[h] = (rng.random((len(x), 1)) * ac[:, -1:] > ac).sum(1); pila.append(h)
        return est

    def balance(self, corte, e):
        """Los tres términos en bits para 225 posiciones, con una sola rama. Con copias simuladas da el promedio del modelo; con las reales, un solo caso."""
        n = len(e[21])
        x, s = e[21], e[corte]
        L, P = self.verosimil(e, corte), self.P[corte]                       # P(E|s,clase), P(s|x,clase)
        i = np.arange(n)
        pe_xs = (P[:, x, s] * L[:, i, s]).mean(0)                             # P(s,E|x)
        ps_x = P[:, x, s].mean(0)
        todas = P.transpose(0, 2, 1)[:, s]                                    # [clase, i, x'] = P(s|x',clase)
        ps, pse = todas.mean(0) @ self.pi, (todas * L[:, i, s][..., None]).mean(0) @ self.pi
        pe = (L @ P.transpose(0, 2, 1)).mean(0)                               # P(E|x')
        a = np.log2(ps_x / ps)
        tot = np.log2(pe[i, x] / (pe @ self.pi))
        desvio = np.log2(pe_xs / ps_x / (pse / ps))
        pend = np.log2(pe_xs / pe[i, x] / (pse / (pe @ self.pi)))              # calculado aparte, no por resta
        m = lambda v: float(v.mean() * SITIOS)
        return dict(paso=m(a), pendiente=m(pend), desvio=m(desvio), total=m(tot), error_desvio=float(desvio.std() / n ** .5 * SITIOS), H=float(-(self.pi * np.log2(self.pi)).sum() * SITIOS))


def medidas(e, hijos, todos):
    """Cantidades que se comparan con los datos reales. Las vueltas se cuentan por sucesos, no por copias."""
    padre = {v: u for u, vs in hijos.items() for v in vs}
    ev, pos = {}, set()
    vueltas = {c: 0 for c in hijos[21]}
    for v in todos:
        a, b = e[padre[v]], e[v]
        for i in np.flatnonzero(a != b):
            k = (i, a[i], b[i]); ev[k] = ev.get(k, 0) + 1; pos.add(i)
    for c in vueltas:
        for v in nodos(hijos, c):
            vueltas[c] += int(((e[c] != e[21]) & (e[v] == e[21]) & (e[padre[v]] != e[21])).sum())
    prop = camb = 0
    for c in hijos[21]:
        d = e[c] != e[21]; var = np.any([e[h] != e[c] for h in hojas(hijos, c)], axis=0)
        prop += int((d & var).sum()); camb += int(d.sum())
    return dict(posiciones=len(pos), repetidos=sum(x - 1 for x in ev.values()), propensas=prop, cambiadas=camb, **{f"vueltas_{c}": n for c, n in vueltas.items()})


def intervalo(v):
    return [float(np.percentile(v, 2.5)), float(np.mean(v)), float(np.percentile(v, 97.5))]


def main():
    sec, hijos = construir()
    real = {n: np.array([IDX[c] for c in s]) for n, s in sec.items()}
    todos, rng, i = nodos(hijos, 21), np.random.default_rng(2026), np.arange(SITIOS)
    alfas, kappas = [.2, .3, .4, .5, .7, 1, 1.5, 3], [1, 2, 4, 6, 8, 12]
    mejor = lambda op: max(((Modelo(hijos, a, k).lnL(real), a, k) for a, k in op), key=lambda t: t[0])
    ajustes = dict(libre=mejor([(None, None)]), codigo=mejor([(None, k) for k in kappas]), ritmos=mejor([(a, None) for a in alfas]),
                   corriente=mejor([(a, k) for a in alfas for k in kappas]))
    res = dict(aviso="Análisis posterior a ver los datos. α y κ salen solo de las 19 copias finales.", real=medidas(real, hijos, todos), modelos={})
    for nombre, (ln, a, k) in ajustes.items():
        m = Modelo(hijos, a, k)
        bits = lambda e: float(-np.log2(m.posterior(e)[i, e[21]]).sum())
        sims = [m.simular(rng, x=real[21]) for _ in range(400)]
        md = [medidas(e, hijos, todos) for e in sims]
        n_par = (a is not None) + (k is not None)
        fila = dict(alfa=a, kappa=k, lnL=ln, AIC=2 * n_par - 2 * ln, perdida_real=bits(real), perdida_prevista=intervalo([bits(e) for e in sims]),
                    medidas={q: intervalo([x[q] for x in md]) for q in md[0]})
        p = m.posterior(real); fila["errores_reales"] = int((p.argmax(1) != real[21]).sum())
        fila["balance"] = {str(c): m.balance(c, m.simular(rng, 240000)) for c in hijos[21]}
        fila["balance_caso_real"] = {str(c): m.balance(c, real) for c in hijos[21]}
        res["modelos"][nombre] = fila
    # Potencia de PF1: cuántas veces el modelo corriente pierde menos bits que el libre, si la verdad es uno u otro
    libre, corr = Modelo(hijos, None, None), Modelo(hijos, *ajustes["corriente"][1:])
    per = lambda m, e: float(-np.log2(m.posterior(e)[i, e[21]]).sum())
    def gana(verdad):
        es = [verdad.simular(rng) for _ in range(1000)]
        return float(np.mean([per(corr, e) < per(libre, e) for e in es]))
    res["potencia_PF1"] = dict(si_es_corriente=gana(corr), si_es_libre=gana(libre))
    (DIR / "resultados_modelo.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False, indent=1))
