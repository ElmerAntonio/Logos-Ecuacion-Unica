"""Red de sensibilidad para la resurrección. No contiene estimaciones históricas."""
import argparse
import itertools
import json
import math
from pathlib import Path

HIPOTESIS = ("T1", "N1_psicologico", "N2_sociologico", "N3_historico")
N = 4


def validar(red):
    if set(red) != set(HIPOTESIS):
        raise ValueError("Se requieren las cuatro hipótesis declaradas")
    for h, modelo in red.items():
        filas = {"C": modelo["C"], **modelo["condicionales"]}
        esperadas = {"C"} | {
            f"{c}:{''.join(map(str, pref)) or '-'}"
            for c in (0, 1) for n in range(N)
            for pref in itertools.product((0, 1), repeat=n)
        }
        if set(filas) != esperadas:
            raise ValueError(f"Filas incompletas en {h}")
        for clave, fila in filas.items():
            a, b = fila["rango"]
            if not (0 <= a <= b <= 1):
                raise ValueError(f"Rango inválido en {h}/{clave}")


def punto(modelo):
    """Devuelve parámetros puntuales solo si todos los rangos son puntuales."""
    filas = {"C": modelo["C"], **modelo["condicionales"]}
    if any(a != b for a, b in (f["rango"] for f in filas.values())):
        return None
    return {k: f["rango"][0] for k, f in filas.items()}


def conjunta(param, evidencia):
    """P(E=e|H), marginalizando C y usando la regla de la cadena."""
    if len(evidencia) != N or any(e not in (0, 1) for e in evidencia):
        raise ValueError("Se requieren cuatro observaciones binarias")
    total = 0.0
    for c in (0, 1):
        p = param["C"] if c else 1 - param["C"]
        for i, e in enumerate(evidencia):
            pref = "".join(map(str, evidencia[:i])) or "-"
            q = param[f"{c}:{pref}"]
            p *= q if e else 1 - q
        total += p
    return total


def marginales(param):
    return [sum(conjunta(param, e) for e in itertools.product((0, 1), repeat=N)
                if e[i] == 1) for i in range(N)]


def conjunta_limites(modelo):
    """Extremos exactos de P(1111|H) para intervalos independientes por fila."""
    filas = modelo["condicionales"]
    ramas = []
    for c in (0, 1):
        claves = [f"{c}:{'1' * i or '-'}" for i in range(N)]
        ramas.append(tuple(math.prod(filas[k]["rango"][j] for k in claves)
                           for j in (0, 1)))
    extremos = modelo["C"]["rango"]
    return (min((1-p)*ramas[0][0]+p*ramas[1][0] for p in extremos),
            max((1-p)*ramas[0][1]+p*ramas[1][1] for p in extremos))


def cociente_limites(a, b):
    """Cotas extendidas. Si el denominador es cero, el BF puede ser indefinido."""
    if b[1] == 0:
        return None
    return a[0] / b[1], (a[1] / b[0] if b[0] else (math.inf if a[1] else 0.0))


def marginal_limites(modelo, indice):
    """Extremos de una marginal por programación hacia atrás del árbol."""
    if not 0 <= indice < N:
        raise ValueError("Índice inválido")
    def recorrer(c, pref):
        clave = f"{c}:{''.join(map(str, pref)) or '-'}"
        qs = modelo["condicionales"][clave]["rango"]
        if len(pref) == indice:
            return tuple(qs)
        a = recorrer(c, pref + (0,))
        b = recorrer(c, pref + (1,))
        return (min((1-q)*a[0]+q*b[0] for q in qs),
                max((1-q)*a[1]+q*b[1] for q in qs))
    a, b = recorrer(0, ()), recorrer(1, ())
    ps = modelo["C"]["rango"]
    return (min((1-p)*a[0]+p*b[0] for p in ps),
            max((1-p)*a[1]+p*b[1] for p in ps))


def producto_marginal_limites(modelo):
    """Cota conservadora. Los extremos de distintas marginales pueden discrepar."""
    cotas = [marginal_limites(modelo, i) for i in range(N)]
    return tuple(math.prod(c[j] for c in cotas) for j in (0, 1))


def comparar(t, n):
    jt, jn = conjunta(t, (1,)*N), conjunta(n, (1,)*N)
    mt, mn = math.prod(marginales(t)), math.prod(marginales(n))
    return {"conjunto": jt/jn if jn else None,
            "ingenuo": mt/mn if mn else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parametros", type=Path,
                        default=Path(__file__).with_name("parametros.json"))
    args = parser.parse_args()
    red = json.loads(args.parametros.read_text(encoding="utf-8"))["hipotesis"]
    validar(red)
    t = conjunta_limites(red["T1"])
    for h in HIPOTESIS[1:]:
        n = conjunta_limites(red[h])
        print(f"T1 frente a {h}: cotas de verosimilitud {t} / {n}; "
              f"cotas BF {cociente_limites(t, n)}")
        mt = producto_marginal_limites(red["T1"])
        mn = producto_marginal_limites(red[h])
        print(f"  BF ingenuo, cotas exteriores: {cociente_limites(mt, mn)}")
        pt, pn = punto(red["T1"]), punto(red[h])
        if pt is not None and pn is not None:
            print("Comparación puntual:", comparar(pt, pn))
    print("Sin estimaciones especializadas, las cotas no cuantifican evidencia histórica.")


if __name__ == "__main__":
    main()

