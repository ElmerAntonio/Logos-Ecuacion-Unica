"""Genera el inventario de software (SBOM) en formato SPDX 2.3 (norma ISO/IEC 5962:2021).

Lista las dependencias fijadas en requirements.txt con su versión, licencia declarada y
URL de paquete (purl), más el propio repositorio. Imprime JSON por la salida estándar.
"""
import datetime, hashlib, json, pathlib

LICENCIAS = {"numpy": "BSD-3-Clause", "scipy": "BSD-3-Clause", "sympy": "BSD-3-Clause", "mpmath": "BSD-3-Clause",
             "z3-solver": "MIT", "astropy": "BSD-3-Clause", "pip-audit": "Apache-2.0"}
req = pathlib.Path("requirements.txt").read_text(encoding="utf-8")
paquetes = [l.split("==") for l in req.splitlines() if "==" in l and not l.startswith("#")]
huella = hashlib.sha256(req.encode()).hexdigest()
doc = {
    "spdxVersion": "SPDX-2.3", "dataLicense": "CC0-1.0", "SPDXID": "SPDXRef-DOCUMENT",
    "name": "Logos-Ecuacion-Unica", "documentNamespace": f"https://github.com/ElmerAntonio/Logos-Ecuacion-Unica/sbom/{huella[:16]}",
    "creationInfo": {"created": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                     "creators": ["Tool: herramientas/generar_sbom.py"]},
    "packages": [{"SPDXID": "SPDXRef-Proyecto", "name": "Logos-Ecuacion-Unica", "downloadLocation": "https://github.com/ElmerAntonio/Logos-Ecuacion-Unica",
                  "licenseConcluded": "MIT", "licenseDeclared": "MIT", "copyrightText": "Copyright (c) 2026 ElmerAntonio", "filesAnalyzed": False}] + [
        {"SPDXID": f"SPDXRef-{n}", "name": n, "versionInfo": v, "downloadLocation": f"https://pypi.org/project/{n}/{v}/",
         "licenseConcluded": LICENCIAS.get(n, "NOASSERTION"), "licenseDeclared": LICENCIAS.get(n, "NOASSERTION"),
         "copyrightText": "NOASSERTION", "filesAnalyzed": False,
         "externalRefs": [{"referenceCategory": "PACKAGE-MANAGER", "referenceType": "purl", "referenceLocator": f"pkg:pypi/{n}@{v}"}]}
        for n, v in paquetes],
    "relationships": [{"spdxElementId": "SPDXRef-DOCUMENT", "relationshipType": "DESCRIBES", "relatedSpdxElement": "SPDXRef-Proyecto"}] + [
        {"spdxElementId": "SPDXRef-Proyecto", "relationshipType": "DEPENDS_ON", "relatedSpdxElement": f"SPDXRef-{n}"} for n, _ in paquetes],
}
print(json.dumps(doc, ensure_ascii=False, indent=1))
