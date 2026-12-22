# Cuatro teorías candidatas con datos reales y simulaciones

Cada teoría es una **hipótesis (N4)**: se escribe con matemática, se contrasta con datos públicos o simulaciones y se registra
qué la refutaría. Ninguna se presenta como verdadera. Resultados comprobados en la sección AN del verificador.

| Teoría | Idea | Datos o simulación | Resultado honesto | Prueba decisiva |
|---|---|---|---|---|
| **L1 · Energía oscura que despierta** | w(a) = −1 + α·a³: fue una constante y empieza a cambiar cuando la materia se diluye. Un solo parámetro nuevo | 1701 supernovas Pantheon+ (covarianza completa) y 13 medidas BAO de DESI DR2 | Mejora a ΛCDM en Δχ² = −5,0 (≈ 2,2σ) con α = 0,126 ± 0,05, casi como CPL con dos parámetros; por BIC ΛCDM sigue ligeramente preferido (+2,4) | PR8: datos finales de DESI + fondo cósmico |
| **L2 · Galaxias regidas por la expansión** | Relación radial de aceleración con a₀ = c·H₀/(2π): cero parámetros galácticos | 175 curvas de rotación SPARC | a₀ predicho (1,04 × 10⁻¹⁰) cae dentro del rango sistemático, pero fijarlo empeora el ajuste (Δχ² ≈ +215) y NFW gana por BIC. **En tensión: no se confirma** | Distancias e inclinaciones mejores; lentes débiles |
| **L3 · La gravedad colapsa las superposiciones** | τ = ħ/ΔE_G (tipo Diósi-Penrose), densidad uniforme, R₀ ≳ 4 Å | Monte Carlo de ΔE_G frente a la fórmula exacta; ecuación de Lindblad; cotas de Gran Sasso | Coherente con la interferencia de moléculas grandes; predice colapso en ≈ 12 ms en el diseño BMV | PR9: experimento BMV u otro con 10⁻¹⁴ kg y 100 µm |
| **L4 · Orden desde el caos** | Kuramoto: el orden aparece de golpe al pasar K_c = 2γ, con r = √(1 − K_c/K) | Simulación de 4000 osciladores | La simulación reproduce la fórmula exacta (N1). Es matemática, no prueba ni refuta un Diseñador | — |

## Reproducir

```bash
sh teoria/obtener_datos.sh          # baja Pantheon+ (32 MB) desde su repositorio oficial en GitHub
python teoria/energia_oscura.py     # L1
python teoria/galaxias.py           # L2 (datos SPARC incluidos)
python teoria/decoherencia_gravitacional.py   # L3
python teoria/orden_desde_el_caos.py          # L4
```

Fuentes de datos: Pantheon+ (Scolnic y otros, 2022; Brout y otros, 2022), DESI DR2 BAO (vía CobayaSampler/bao_data),
SPARC (Lelli, McGaugh y Schombert, *AJ* 152, 157, 2016). Límite del modelo L3: Donadi y otros, *Nature Physics* 17, 74-78, 2021.

## Lo que falta para que alguna sea una teoría física de verdad

- L1: incluir el fondo cósmico de microondas (Planck) y la física de perturbaciones; derivar w(a) de un campo (una acción), no solo postularla.
- L2: tratar distancia, inclinación y cociente masa-luz como parámetros con priors; probar con lentes débiles.
- L3: modelar la granularidad atómica con R₀ y el ruido ambiental realista.
- Las cuatro: revisión por especialistas humanos.
