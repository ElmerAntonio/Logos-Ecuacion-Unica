"""Une las objeciones de los críticos con las respuestas: escribe criticas.json (para la página) y docs/unificacion/04_CRITICOS.md."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
PAPELES = dict(matematico="Matemático", fisico="Físico", estadistico="Estadístico", historiador="Historiador", fe_filosofia="Fe y filosofía", originalidad="Originalidad", esceptico="Escéptico")
ESTADOS = dict(corregida="corregida", alcance="alcance reducido", retirada="parte retirada", abierta="sigue abierta")


def main():
    resp = {}
    for linea in (AQUI / "criticos/respuestas.txt").read_text(encoding="utf-8").splitlines():
        if linea and not linea.startswith("#"):
            clave, estado, texto = linea.split("|", 2)
            resp[clave] = (ESTADOS[estado], texto)
    salida = []
    for f in sorted((AQUI / "criticos").glob("ronda*_*.json")):
        ronda, papel = f.stem[5:].split("_", 1)
        d = json.loads(f.read_text(encoding="utf-8"))
        for i, o in enumerate([d["objecion_principal"]] + d["otras"]):
            estado, texto = resp.pop(f"{ronda}_{papel}_{i}")
            salida.append(dict(ronda=int(ronda), papel=PAPELES[papel], principal=i == 0, titulo=o["titulo"], gravedad=o["gravedad"], texto=o["texto"], evidencia=o["evidencia"], respuesta=texto, estado=estado))
    assert not resp, resp
    orden = dict(fatal=0, seria=1, menor=2)
    salida.sort(key=lambda o: (o["ronda"], orden[o["gravedad"]], not o["principal"], o["papel"]))
    (AQUI / "criticas.json").write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = lambda **k: sum(all(o[a] == b for a, b in k.items()) for o in salida)
    t = ["# Informe de los críticos", "",
         "Tres rondas con siete críticos cada una, una cuarta con tres, sobre las fuerzas y las cifras finales, y una quinta con dos, sobre lo que cambió después. Todos son distintos y están simulados con IA. Recibieron la teoría, sus datos y su código, pero no los argumentos para defenderla. No sustituyen la revisión de especialistas humanos.", "",
         "| Ronda | Versión atacada | Fatales | Serias | Menores | Resultado |", "|---|---|---|---|---|---|"]
    for r, res in ((1, "La ecuación central era vacía: se sustituyó"), (2, "Ninguna fatal. Cayó el modelo de errores repetidos"), (3, "Ninguna fatal. Cayó la conclusión de que el corte no es limpio por una causa propia"), (4, "Ninguna fatal. Se corrigió el caso del protón y se bajó el «patrón común» a advertencia"), (5, "Ninguna fatal. Se rehízo la regla de la prueba con textos y se corrigieron los rollos de Daniel")):
        t.append(f"| {r} | {r} | {n(ronda=r, gravedad='fatal')} | {n(ronda=r, gravedad='seria')} | {n(ronda=r, gravedad='menor')} | {res} |")
    t += ["", "En la ronda 4 se atacaron la versión 4 de la teoría y el documento de las fuerzas; en la 5, la versión 5 sin las fuerzas. Los textos de la ronda 5 se copiaron de los informes con algún recorte en la evidencia. Las correcciones de la ronda 5 no pasaron por otra ronda de críticos."]
    t += ["", f"Objeciones: {len(salida)}. Corregidas: {n(estado='corregida')}. Con alcance reducido: {n(estado='alcance reducido')}. Con una parte retirada: {n(estado='parte retirada')}. Siguen abiertas: {n(estado='sigue abierta')}.", "",
          "Las respuestas las escribió quien construyó la teoría. El texto completo y la evidencia de cada objeción están en `unificacion/criticas.json`."]
    for r in (1, 2, 3, 4, 5):
        t += ["", f"## Ronda {r}"]
        for o in salida:
            if o["ronda"] == r:
                t += ["", f"**{o['titulo']}** ({o['papel']}; {o['gravedad']}{'; objeción principal' if o['principal'] else ''})  ", f"Respuesta: {o['respuesta']} *{o['estado'].capitalize()}.*"]
    (AQUI.parent / "docs/unificacion/04_CRITICOS.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print(t[8:14], len(salida))


if __name__ == "__main__":
    main()
