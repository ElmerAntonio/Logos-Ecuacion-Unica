# Simulaciones

| Archivo | Qué hace |
|---|---|
| `sistema_solar.c` | Sol + 8 planetas, integrador de Yoshida (4.º orden). `gcc -O3 -march=native -o sistema_solar sistema_solar.c -lm` |
| `ini.txt` | Estados iniciales J2000 (ERFA plan94) |
| `convergencia.json`, `convergencia_metodos.json` | g₂ y g₅ con pasos de 1, 0,5 y 0,25 **días** y dos métodos espectrales |
| `lambda_q.py` → `lambda_q.json` | Análisis (Λ, Q): degeneración f_Λ ∝ f_Q³ y dependencia del prior |
| `gray_scott.c` | Orden desde reglas locales (reclasificado: no se usa como evidencia de diseño) |

Regenerar una serie de 2 millones de años (varias horas en 2 núcleos):
`./sistema_solar ini.txt 730500000 0.25 100 conv_dt025.txt`
