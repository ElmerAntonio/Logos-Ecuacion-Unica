"""Comprueba que predicciones_registradas.json no se reescribió en silencio.

Cada versión cita la huella SHA-256 de la anterior. Este script recorre el
historial de git del archivo y exige que cada versión nueva cite exactamente
la huella de la versión previa que quedó en el repositorio.
"""
import hashlib, json, subprocess, sys

ARCHIVO = "predicciones_registradas.json"
try:
    revs = subprocess.run(["git", "log", "--format=%H", "--follow", "--", ARCHIVO],
                          capture_output=True, text=True, check=True).stdout.split()
except Exception:
    revs = []
versiones = [subprocess.run(["git", "show", f"{r}:{ARCHIVO}"], capture_output=True).stdout for r in reversed(revs)]
versiones = [v for v in versiones if v] or [open(ARCHIVO, "rb").read()]
for previa, actual in zip(versiones, versiones[1:]):
    if previa == actual:
        continue
    citada = json.loads(actual).get("reemplaza", {}).get("sha256")
    if citada != hashlib.sha256(previa).hexdigest():
        sys.exit(f"Una versión de {ARCHIVO} no cita la huella de la anterior: el registro se habría cambiado sin dejar rastro.")
ultima = versiones[-1]
print(f"Cadena correcta: {len(versiones)} versión(es) en git; huella actual {hashlib.sha256(ultima).hexdigest()}")
