"""Auditoría del verificador con errores introducidos a propósito (prueba de mutación).

Pregunta: si uno de los números de entrada del verificador estuviera mal en un 5 %, ¿alguna prueba lo notaría?
Método: se toma una muestra al azar (semilla fija) de los números escritos en verificacion_ecuacion_logos.py, se cambia
UNO por copia (decimales × 1,05; enteros + 5 %, mínimo + 1) y se ejecuta el verificador completo sobre la copia.
  detectado     : falla al menos una prueba, o el programa se detiene;
  sobreviviente : las pruebas siguen dando todas correctas con el dato equivocado.
Quedan fuera de la muestra: textos, dato(...), índices, y los valores esperados y tolerancias que están dentro de la
condición de una prueba (cambiarlos solo comprobaría que la prueba compara). Las copias viven en una carpeta temporal.

    python robustez/mutantes.py --n 120 --procesos 4      # unos 10 minutos: ejecuta el verificador n veces
"""
import argparse
import ast
import json
import math
import pathlib
import random
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ARCHIVO = "verificacion_ecuacion_logos.py"
EXCLUIDAS = ("BD", "RESUMEN")          # la sección que cita este resultado no se audita a sí misma


def es_numero(n):
    return isinstance(n, ast.Constant) and type(n.value) in (int, float)


def candidatos(texto):
    """Números de entrada, con su posición y la sección en la que están."""
    arbol = ast.parse(texto)
    lineas = texto.split("\n")
    fuera = set()
    for n in ast.walk(arbol):
        if isinstance(n, (ast.JoinedStr, ast.Subscript)):
            zona = [n] if isinstance(n, ast.JoinedStr) else [n.slice]
            fuera.update(id(x) for z in zona for x in ast.walk(z))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            if n.func.id in ("dato", "print"):
                fuera.update(id(x) for x in ast.walk(n))
            if n.func.id == "prueba" and len(n.args) > 1:
                for comp in (x for x in ast.walk(n.args[1]) if isinstance(x, ast.Compare)):
                    for lado in [comp.left, *comp.comparators]:
                        if not any(isinstance(x, (ast.Name, ast.Call)) for x in ast.walk(lado)):
                            fuera.update(id(x) for x in ast.walk(lado))
    secciones, actual = {}, "?"
    for i, l in enumerate(lineas, 1):
        if l.startswith('print("\\n=== '):
            actual = l.split("=== ")[1].split(".")[0].split(" ")[0]
        secciones[i] = actual
    salida = []
    for n in ast.walk(arbol):
        if es_numero(n) and id(n) not in fuera and n.lineno == n.end_lineno and secciones[n.lineno] not in EXCLUIDAS:
            salida.append((n.lineno, n.col_offset, n.end_col_offset, n.value, secciones[n.lineno]))
    return sorted(salida)


def mutar(v):
    if isinstance(v, int):
        return v + max(1, round(0.05 * abs(v)))
    return v * 1.05 if v else 0.05


def aplicar(texto, c):
    lineas = texto.split("\n")
    lin, a, b, v, _ = c
    crudo = lineas[lin - 1].encode("utf-8")             # ast cuenta columnas en bytes UTF-8
    lineas[lin - 1] = (crudo[:a] + repr(mutar(v)).encode() + crudo[b:]).decode("utf-8")
    return "\n".join(lineas)


def ejecutar(carpeta, texto):
    (carpeta / ARCHIVO).write_text(texto, encoding="utf-8")
    # Se detiene en la primera prueba que falla: con eso el error ya está detectado.
    with tempfile.TemporaryFile("w+", encoding="utf-8") as err:
        p = subprocess.Popen([sys.executable, "-u", ARCHIVO], cwd=carpeta, stdout=subprocess.PIPE, stderr=err,
                             text=True, encoding="utf-8")
        reloj = threading.Timer(240, p.kill)
        reloj.start()
        try:
            for linea in p.stdout:
                if linea.startswith("✘ "):
                    p.kill()
                    return "detectado", linea[2:160].strip()
            if p.wait():
                err.seek(0)
                return "detenido", (err.read().strip().split("\n")[-1] or "tiempo agotado")[:160]
        finally:
            reloj.cancel()
            p.stdout.close()
            p.wait()
    return "sobreviviente", ""


def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n; m = (p + z * z / (2 * n)) / d
    s = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [m - s, m + s]


def localizar(texto, todos, filas):
    """Encuentra en la versión actual los números de un resultado anterior, por el código de su línea y su columna."""
    lineas = texto.split("\n")
    indice = {(lineas[c[0] - 1].strip()[:200], c[1]): c for c in todos}
    faltan = [f["linea"] for f in filas if (f["codigo"], f["columna"]) not in indice]
    if faltan:
        print("Ya no existen en esa forma (no se repiten), líneas:", faltan)
    return sorted(indice[f["codigo"], f["columna"]] for f in filas if (f["codigo"], f["columna"]) in indice)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n", type=int, default=120)
    ap.add_argument("--procesos", type=int, default=4)
    ap.add_argument("--semilla", type=int, default=20261226)
    ap.add_argument("--repetir", type=pathlib.Path, help="vuelve a probar solo los sobrevivientes de un resultado anterior")
    ap.add_argument("--salida", type=pathlib.Path, default=RAIZ / "robustez" / "resultados_mutantes.json")
    a = ap.parse_args()
    texto = (RAIZ / ARCHIVO).read_text(encoding="utf-8")
    todos = candidatos(texto)
    if a.repetir:
        previo = json.loads(a.repetir.read_text(encoding="utf-8"))
        muestra = localizar(texto, todos, [f for f in previo["mutantes"] if f["estado"] == "sobreviviente"])
    else:
        muestra = sorted(random.Random(a.semilla).sample(todos, min(a.n, len(todos))))
    with tempfile.TemporaryDirectory() as tmp:
        carpetas = []
        for i in range(a.procesos):
            d = pathlib.Path(tmp) / str(i)
            shutil.copytree(RAIZ, d, ignore=shutil.ignore_patterns(".git", "graphify-out", "__pycache__"))
            carpetas.append(d)
        estado, malas = ejecutar(carpetas[0], texto)
        if estado != "sobreviviente":
            sys.exit(f"El verificador sin cambios no pasa: {malas}")

        def lote(i):
            filas = []
            for c in muestra[i::a.procesos]:
                e, m = ejecutar(carpetas[i], aplicar(texto, c))
                filas.append({"linea": c[0], "columna": c[1], "seccion": c[4], "valor": c[3], "mutado": mutar(c[3]), "estado": e,
                              "quien": m, "codigo": texto.split("\n")[c[0] - 1].strip()[:200]})
            return filas
        with ThreadPoolExecutor(a.procesos) as ex:
            filas = sorted((f for l in ex.map(lote, range(a.procesos)) for f in l), key=lambda f: f["linea"])
    vivos = sum(f["estado"] == "sobreviviente" for f in filas)
    n = len(filas)
    res = {"semilla": a.semilla, "candidatos": len(todos), "muestra": n, "detectados": n - vivos,
           "de_ellos_detenidos": sum(f["estado"] == "detenido" for f in filas), "sobrevivientes": vivos,
           "tasa_deteccion": (n - vivos) / n, "ic95_wilson": wilson(n - vivos, n), "mutantes": filas}
    a.salida.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print({k: v for k, v in res.items() if k != "mutantes"})


if __name__ == "__main__":
    main()
