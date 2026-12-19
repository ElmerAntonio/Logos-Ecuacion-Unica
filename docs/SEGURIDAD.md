# Seguridad: normas y estado (revisado el 2026-12-19)

Este repositorio es de **uso libre** (MIT para el código, CC BY 4.0 para los textos) y acepta aportes de cualquier persona,
**solo con la aprobación del dueño**. Funciona entero con la cuenta gratuita de GitHub: en un repositorio público
son gratis las Actions, CodeQL, Dependabot, la revisión de dependencias, el escaneo de secretos con bloqueo,
el reporte privado de vulnerabilidades y las reglas de rama.

## Normas de seguridad aplicadas

| Norma | Qué toma este proyecto | Cómo se cumple |
|---|---|---|
| **ISO/IEC 27001:2022** | Gestión de la seguridad por riesgos y controles | Tabla de riesgos en `SECURITY.md`; revisión semanal automática |
| **ISO/IEC 27002:2022** | 5.15 control de acceso · 8.2 privilegios mínimos · 8.4 acceso al código fuente · 8.8 vulnerabilidades técnicas · 8.25 desarrollo seguro · 8.28 codificación segura · 8.32 gestión de cambios | CODEOWNERS y reglas de rama · `permissions: contents: read` · pip-audit, Dependabot, CodeQL · `revisar_seguridad.py` · todo cambio por PR con pruebas |
| **ISO/IEC 27034** | Seguridad de las aplicaciones en su ciclo de vida | Controles dentro del flujo issue → rama → PR → pruebas |
| **ISO/IEC 29147:2018** | Divulgación de vulnerabilidades | Reporte privado y aviso público (`SECURITY.md`) |
| **ISO/IEC 30111:2019** | Tratamiento de vulnerabilidades | Plazo de respuesta y corrección en `main` |
| **ISO/IEC 5962:2021** (SPDX) | Inventario de software | SBOM en cada ejecución |
| **ISO/IEC 5230:2020** (OpenChain) | Cumplimiento de licencias de código abierto | Licencias declaradas; la revisión de dependencias solo admite licencias compatibles |
| **ISO/IEC 18974:2023** (OpenChain) | Seguridad del software de código abierto usado | pip-audit + Dependabot + SBOM |

Prácticas actuales adicionales: OpenSSF Scorecard (fijar acciones por SHA, permisos mínimos, revisión de código, sin `pull_request_target`)
y SLSA nivel 1 (la construcción es un guion versionado y reproducible).

## Ajustes que debe activar el dueño en GitHub (una sola vez, gratis)

1. *Settings → Code security*: activar **Dependabot alerts**, **Dependabot security updates**, **Secret scanning**, **Push protection** y **Private vulnerability reporting**.
2. *Settings → Rules → Rulesets → New branch ruleset* sobre `main`:
   - Exigir pull request con **1 aprobación** y **revisión de Code Owners**.
   - Exigir que pasen **Verificar la ecuación** y **CodeQL**.
   - Bloquear *force push* y borrado de la rama.
   - En *Bypass list*, añadir solo al dueño (así él y Claude, que sube con su cuenta, pueden trabajar directo; los demás pasan por revisión).
3. *Settings → Actions → General*: **Require approval for all outside collaborators** y permisos del token en **Read repository contents**.
4. Activar la verificación en dos pasos en la cuenta de GitHub (*Settings → Password and authentication*).

## Niveles de confianza

| Quién | Qué puede hacer |
|---|---|
| Dueño (ElmerAntonio) | Aprobar y unir cambios; cambiar ajustes |
| Claude (con la cuenta del dueño) | Subir cambios que pasan las pruebas; nunca cambia ajustes de seguridad |
| Cualquier persona | Abrir issues y pull requests desde su copia; sus pruebas corren sin secretos ni escritura, y nada entra sin aprobación |
