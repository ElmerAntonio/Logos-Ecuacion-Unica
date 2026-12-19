# Normas que sigue este repositorio

Cada norma dice **dónde se aplica** y **cómo se comprueba**. Lo que no se comprueba automáticamente lo dice.

## Normas ISO

| Norma | Qué exige | Dónde se aplica | Comprobación |
|---|---|---|---|
| **ISO 8601** | Fechas AAAA-MM-DD; horas con zona | `fecha_registro` de las predicciones, CHANGELOG, etiquetas | revisión en el pull request |
| **ISO 80000-1** (magnitudes y unidades) | Unidad explícita en cada magnitud; coma o punto decimal declarado | Pasos de integración en **días**, frecuencias en **″/año**, períodos en **miles de años** | pruebas del verificador que citan la unidad |
| **ISO/IEC 10646 + UTF-8** (Unicode) | Texto en UTF-8, forma NFC | Todos los archivos de texto | `herramientas/comprobar_codificacion.py` (automático) |
| **ISO 690** | Referencias bibliográficas completas | `docs/articulos/*/bibliografia.md`, `dato(...)` del verificador | revisión |
| **ISO/IEC/IEEE 12207** (ciclo de vida del software) | Proceso definido: requisito → cambio → verificación → entrega | `FLUJO_DE_TRABAJO.md`: issue → rama → prueba → PR → etiqueta | GitHub Actions |
| **ISO/IEC 25010** (calidad del software) | Ver tabla siguiente | — | — |
| **ISO 639-1 / ISO 15924** | Idioma y escritura declarados | `es` (latín) en documentos; `en` solo en resúmenes para revistas; hebreo transliterado | revisión |

### ISO/IEC 25010 aplicada

| Característica | Cómo se cumple |
|---|---|
| Adecuación funcional | Cada afirmación calculable tiene una prueba; 201/201 |
| Fiabilidad | Las pruebas corren en cada cambio; los resultados de C se guardan en JSON |
| Mantenibilidad | Una sección del verificador por ronda (A … AF); cada prueba cita su origen |
| Portabilidad | Solo Python 3.12 y bibliotecas libres (`requirements.txt`); C estándar con `-lm` |
| Seguridad | Ver `docs/SEGURIDAD.md` (ISO/IEC 27001, 27002, 27034, 29147, 30111, 5962, 5230, 18974) |

## Buenas prácticas científicas

| Práctica | Aplicación |
|---|---|
| **FAIR** (encontrable, accesible, interoperable, reutilizable) | Repositorio público, `CITATION.cff`, JSON abierto, licencias explícitas; DOI con Zenodo al publicar una versión |
| **Preregistro** | `predicciones_registradas.json` con cadena de huellas SHA-256; el historial de git fija la fecha |
| **Reproducibilidad** | Un comando ejecuta todo; P159 con casos ocultos; semillas y pasos declarados en `sim/LEEME.md` |
| **Separar dato, cálculo e interpretación** | `prueba(...)` = calculado (N1-N2); `dato(...)` = citado (N2-N3); niveles N4-N5 declarados |
| **Errores a la vista** | «Error propio corregido» en el verificador; la versión errónea queda en el historial |
| **Tres salidas por predicción** | apoyo, fallo o inconcluso; lo inconcluso nunca cuenta como confirmación |

## Buenas prácticas de informática

| Práctica | Aplicación |
|---|---|
| **Versionado semántico** (SemVer) | Etiquetas `vMAYOR.MENOR.PARCHE` además de `juicio-N`: MAYOR cambia la tesis, MENOR añade pruebas, PARCHE corrige |
| **Mensajes de commit** | Tipo al inicio: `prueba:`, `corrige:`, `docs:`, `datos:`, `predicción:` |
| **Keep a Changelog** | `CHANGELOG.md` por juicio |
| **Integración continua** | `.github/workflows/verificar.yml` |
| **Codificación** | `.editorconfig`, `.gitattributes`, verificación automática |
| **Rama protegida** | Reglas de rama descritas en `docs/SEGURIDAD.md` (gratis en repositorios públicos) |
| **Dependencias fijadas** | `requirements.txt` con versiones exactas; Dependabot propone actualizaciones |
