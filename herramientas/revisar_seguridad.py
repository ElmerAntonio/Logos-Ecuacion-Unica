"""Revisión de seguridad de los archivos del repositorio (se ejecuta en cada cambio).

Rechaza lo que podría traer código malicioso o filtrar secretos:
  * ejecutables binarios (ELF, Windows PE, Mach-O) y extensiones ejecutables o de macro;
  * archivos de más de 5 MB (los datos grandes se regeneran, no se suben);
  * claves privadas y tokens con formato conocido;
  * llamadas peligrosas en Python fuera de una lista aprobada (eval, exec, pickle, os.system, shell=True).
Sale con código 1 y explica cada hallazgo.
"""
import pathlib, re, subprocess, sys

PROHIBIDAS = {".exe", ".dll", ".so", ".dylib", ".bat", ".cmd", ".ps1", ".vbs", ".scr", ".msi", ".jar",
              ".apk", ".com", ".docm", ".xlsm", ".pptm", ".pyc", ".bin", ".o", ".a"}
FIRMAS = {b"\x7fELF": "ejecutable ELF", b"MZ": "ejecutable de Windows", b"\xcf\xfa\xed\xfe": "ejecutable Mach-O",
          b"\xca\xfe\xba\xbe": "ejecutable Mach-O o clase Java"}
SECRETOS = [r"-----BEGIN (RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----", r"gh[pousr]_[A-Za-z0-9]{36,}",
            r"github_pat_[A-Za-z0-9_]{60,}", r"AKIA[0-9A-Z]{16}", r"sk-[A-Za-z0-9]{32,}", r"AIza[0-9A-Za-z_\-]{35}",
            r"xox[baprs]-[A-Za-z0-9-]{10,}"]
PELIGROSO = re.compile(r"\b(eval|exec)\s*\(|pickle\.loads?|marshal\.loads|os\.system\s*\(|shell\s*=\s*True|__import__\s*\(")
APROBADOS = set()   # rutas revisadas a mano que pueden usar algo de PELIGROSO (vacío: ninguna lo necesita)
LIMITE = 5 * 1024 * 1024

archivos = subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split()
hallazgos = []
for nombre in archivos:
    p = pathlib.Path(nombre)
    if p.suffix.lower() in PROHIBIDAS:
        hallazgos.append(f"{nombre}: extensión no permitida ({p.suffix})")
    datos = p.read_bytes()
    if len(datos) > LIMITE:
        hallazgos.append(f"{nombre}: pesa {len(datos) / 1e6:.1f} MB (límite 5 MB)")
    for firma, que in FIRMAS.items():
        if datos.startswith(firma) and p.suffix.lower() not in {".png", ".webp", ".zip"}:
            hallazgos.append(f"{nombre}: parece un {que}")
    if p.suffix.lower() in {".png", ".webp", ".zip"}:
        continue
    texto = datos.decode("utf-8", errors="ignore")
    for patron in SECRETOS:
        if re.search(patron, texto):
            hallazgos.append(f"{nombre}: contiene algo con formato de clave o token secreto")
    if p.suffix == ".py" and nombre not in APROBADOS and p.name != "revisar_seguridad.py":
        for n, linea in enumerate(texto.splitlines(), 1):
            if PELIGROSO.search(linea.split("#")[0]):
                hallazgos.append(f"{nombre}:{n}: llamada peligrosa → {linea.strip()[:80]}")
if hallazgos:
    print("Revisión de seguridad: NO PASA\n" + "\n".join(hallazgos)); sys.exit(1)
print(f"Revisión de seguridad correcta ({len(archivos)} archivos)")
