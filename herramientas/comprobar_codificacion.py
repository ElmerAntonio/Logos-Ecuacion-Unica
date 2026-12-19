"""Comprueba la codificación de todos los archivos de texto del repositorio.

Reglas (ver docs/NORMAS.md): UTF-8 sin BOM, fin de línea LF, texto en forma
normal Unicode NFC (para que «á» se guarde siempre igual) y JSON válido.
Sale con código 1 si algún archivo no cumple.
"""
import json, pathlib, subprocess, sys, unicodedata

TEXTO = {".py", ".c", ".md", ".json", ".yml", ".yaml", ".cff", ".txt", ".html", ".toml", ".cfg"}
archivos = subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split() or \
           [str(p) for p in pathlib.Path(".").rglob("*") if p.is_file() and ".git" not in p.parts]
errores = []
for nombre in archivos:
    p = pathlib.Path(nombre)
    if p.suffix not in TEXTO and p.name not in {".editorconfig", ".gitattributes", ".gitignore"}:
        continue
    datos = p.read_bytes()
    if datos.startswith(b"\xef\xbb\xbf"):
        errores.append(f"{nombre}: tiene BOM")
    try:
        texto = datos.decode("utf-8")
    except UnicodeDecodeError as e:
        errores.append(f"{nombre}: no es UTF-8 ({e})"); continue
    if "\r\n" in texto:
        errores.append(f"{nombre}: usa CRLF en vez de LF")
    if unicodedata.normalize("NFC", texto) != texto:
        errores.append(f"{nombre}: no está en forma NFC")
    if p.suffix == ".json":
        try:
            json.loads(texto)
        except json.JSONDecodeError:
            # algunos resultados son JSON por líneas
            try:
                [json.loads(l) for l in texto.splitlines() if l.strip()]
            except json.JSONDecodeError as e:
                errores.append(f"{nombre}: JSON inválido ({e})")
if errores:
    print("\n".join(errores)); sys.exit(1)
print(f"Codificación correcta en todos los archivos de texto ({len(archivos)} revisados)")
