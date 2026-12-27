"""Une las fuentes de las cinco áreas y el complemento en unificacion/fuentes.json con ids únicos y aplica verificacion.json.

Los archivos por área quedan como los entregó cada investigador; las correcciones del verificador se aplican aquí.
Uso: python unificacion/unir_fuentes.py
"""
import json, pathlib, sys

DIR = pathlib.Path(__file__).resolve().parent / "fuentes"
AREAS = {"fisica_cosmos": "FC", "matematica": "MA", "vida": "VI", "historia": "HI", "fe_filosofia": "FE", "complemento": "CO"}
# La misma obra registrada en dos áreas: se conserva la primera ficha y se anota la segunda.
REPETIDAS = {("vida", "V04"): ("matematica", "M9"), ("matematica", "M7"): ("historia", "H4")}

veredictos = {(v["area"], v["id"]): v for v in json.loads((DIR / "verificacion.json").read_text(encoding="utf-8"))}
salida, ids, errores = [], {}, []
for area, pref in AREAS.items():
    for f in json.loads((DIR / f"{area}.json").read_text(encoding="utf-8")):
        ids[(area, f["id"])] = f"{pref}{int(f['id'][1:])}"
for area in AREAS:
    for f in json.loads((DIR / f"{area}.json").read_text(encoding="utf-8")):
        clave = (area, f["id"])
        if clave in REPETIDAS:
            continue
        v = veredictos.get(clave)
        if v is None:
            errores.append(f"sin verificar: {clave}")
            continue
        for c in v.get("correccion") or []:
            campo, viejo = c["campo"], str(c["dice"])
            if viejo not in str(f[campo]):
                errores.append(f"{clave}: no aparece «{viejo[:50]}» en {campo}")
            f[campo] = str(f[campo]).replace(viejo, c["cambiar_por"])
        f.update(id=ids[clave], area=area, verificada={"correcta": "sí", "corregir": "sí, con correcciones"}.get(v["veredicto"], "no"))
        salida.append(f)
if errores:
    sys.exit("\n".join(errores))
(DIR.parent / "fuentes.json").write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(salida), "fuentes;", sum(f["leida"] == "completa" for f in salida), "leídas completas;", sum(f["verificada"] == "no" for f in salida), "sin comprobar")
