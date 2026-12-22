"""Genera un solo archivo de texto para árbitros que no pueden entrar al repositorio (Gemini, ChatGPT).

Reúne los documentos clave, las secciones del verificador indicadas y su salida real.
Uso: python herramientas/paquete_revision.py [SECCIONES ...]   (por defecto AF AG AH)
Escribe docs/revision/PAQUETE_REVISION.md
"""
import pathlib, re, subprocess, sys, datetime

secciones = sys.argv[1:] or ["AF", "AG", "AH"]
raiz = pathlib.Path(__file__).resolve().parent.parent
codigo = (raiz / "verificacion_ecuacion_logos.py").read_text(encoding="utf-8")
salida = subprocess.run([sys.executable, str(raiz / "verificacion_ecuacion_logos.py")], capture_output=True, text=True, cwd=raiz).stdout
commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=raiz).stdout.strip() or "sin git"

def bloque_codigo(sec):
    m = re.search(rf'print\("\\n=== {sec}\..*?(?=print\("\\n=== )', codigo, re.S)
    return m.group(0).rstrip() if m else f"(sección {sec} no encontrada)"

def bloque_salida(sec):
    m = re.search(rf"=== {sec}\..*?(?=\n=== )", salida, re.S)
    return m.group(0).rstrip() if m else f"(sin salida para {sec})"

partes = [f"# Paquete de revisión — La Ecuación del Logos\n\nRepositorio: https://github.com/ElmerAntonio/Logos-Ecuacion-Unica · commit {commit} · "
          f"generado {datetime.date.today().isoformat()}\n\nEste archivo reúne todo lo necesario para revisar sin entrar al repositorio: "
          "documentos, el código de las secciones indicadas y su salida real al ejecutarlo.\n",
          "## Resumen de la ejecución\n\n```\n" + salida.strip().splitlines()[-1] + "\n```\n"]
for doc in ["README.md", "docs/tesis/TESIS.md", "docs/tesis/EVIDENCIA.md", "docs/tesis/E2b_expediente_fuentes.md", "red/LEEME.md", "red/LEEME_estructurada.md", "red/red_resurreccion.py", "red/daniel9_parametros.json", "red/daniel9_continuo.py"] + sorted(str(p.relative_to(raiz)) for p in (raiz / "docs/rondas").glob("*.md"))[-2:]:
    partes.append(f"\n---\n\n## Archivo: `{doc}`\n\n" + (raiz / doc).read_text(encoding="utf-8"))
for sec in secciones:
    partes.append(f"\n---\n\n## Sección {sec} del verificador\n\n### Código\n\n```python\n{bloque_codigo(sec)}\n```\n\n### Salida real\n\n```\n{bloque_salida(sec)}\n```\n")
partes.append("\n---\n\n## Archivo: `predicciones_registradas.json`\n\n```json\n" + (raiz / "predicciones_registradas.json").read_text(encoding="utf-8") + "\n```\n")
destino = raiz / "docs/revision/PAQUETE_REVISION.md"
destino.parent.mkdir(parents=True, exist_ok=True)
destino.write_text("".join(partes), encoding="utf-8")
print(f"Escrito {destino.relative_to(raiz)} ({destino.stat().st_size // 1024} KB)")
