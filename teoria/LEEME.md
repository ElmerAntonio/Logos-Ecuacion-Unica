# Cuatro teorías candidatas con datos reales y simulaciones

Cada teoría es una **hipótesis (N4)**: se escribe con matemática, se contrasta con datos públicos o simulaciones y se registra
qué la refutaría. Ninguna se presenta como verdadera. Resultados comprobados en la sección AN del verificador.

| Teoría | Idea | Pruebas hechas | Estado honesto (21-12-2026) | Prueba decisiva |
|---|---|---|---|---|
| **L1 · Energía oscura que despierta** | w(a) = −1 + α·a³; un parámetro | Pantheon+ (1701) y DESI DR2 (13); después **+ fondo cósmico de Planck**, sondas por separado y jackknife | Sin CMB parecía mejorar (Δχ² = −5). **Con el CMB la señal desaparece**: α = 0,003 ± 0,04, empate con ΛCDM. Las supernovas piden α > 0 y BAO + CMB piden α < 0: L1 no puede reconciliarlas sin cruzar w = −1. **Sin apoyo** | PR8; un análisis con los espectros completos del CMB |
| **L2 · Galaxias regidas por la expansión** | a₀ = c·H₀/(2π); cero parámetros galácticos | 175 galaxias SPARC; universalidad por tamaño y por gas; después con distancia y masa-luz por galaxia | Con parámetros de molestia el a₀ global (1,14 × 10⁻¹⁰) queda muy cerca de cH₀/2π (castigo Δχ² ≈ 8 con H₀ = 73). Pero a₀ **no sale universal**: 1,64 en galaxias grandes frente a 0,70 en pequeñas (≈ 4,9σ). **En tensión**. **Corrección (ronda 7):** el 0,9σ sin enanas no se reproduce (2,5σ con 300 remuestreos; solo baja de 2σ cortando en 70-80 km/s). Universalidad **no demostrada**; vínculo cósmico **no concluyente** (0,7σ y 0,1σ con error bootstrap). Ver `galaxias_sin_enanas.py` | Inclinación; lentes débiles |
| **L3 · La gravedad colapsa las superposiciones** | τ = ħ/ΔE_G (tipo Diósi-Penrose) | Monte Carlo de ΔE_G, ecuación de Lindblad, interferencia de moléculas, barrido de R₀ | Coherente con todo lo observado. Predice colapso en ≈ 12 ms en BMV, y BMV podría refutarla para cualquier R₀ entre 4 Å y ≈ 0,1 mm. **Viva y refutable** | PR9: experimento BMV |
| **L4 · Orden desde el caos** | Kuramoto: el orden aparece al pasar K_c | Distribución de Lorentz y gaussiana; escala de tamaño finito | Reproduce la fórmula exacta en las dos distribuciones (K_c gaussiano 0,80) y el ruido 1/√N por debajo del umbral. **Confirmada (es matemática, N1)** | — |

**Lección del método:** una teoría solo se vuelve fuerte si sobrevive a las pruebas que podrían tumbarla. L1 parecía buena con
dos tipos de datos y cayó con el tercero; L2 mejora al tratar bien los datos pero falla la universalidad. Eso no es un fracaso
del estudio: es exactamente lo que el método debe mostrar.

## Reproducir

```bash
sh teoria/obtener_datos.sh          # baja Pantheon+ (32 MB) desde su repositorio oficial en GitHub
python teoria/energia_oscura.py     # L1 (supernovas + BAO)
python teoria/energia_oscura_cmb.py # L1 con fondo cósmico, sondas separadas y jackknife
python teoria/galaxias.py           # L2 (datos SPARC incluidos)
python teoria/galaxias_pruebas.py   # universalidad de a₀ y Tully-Fisher
python teoria/galaxias_molestia.py  # L2 con distancia y masa-luz por galaxia
python teoria/decoherencia_gravitacional.py   # L3
python teoria/orden_desde_el_caos.py          # L4
python teoria/pruebas_extra.py                # L3 (barrido de R₀) y L4 (gaussiana, tamaño finito)
```

Fuentes de datos: Pantheon+ (Scolnic y otros, 2022; Brout y otros, 2022), DESI DR2 BAO (vía CobayaSampler/bao_data),
SPARC (Lelli, McGaugh y Schombert, *AJ* 152, 157, 2016). Límite del modelo L3: Donadi y otros, *Nature Physics* 17, 74-78, 2021. Priors del CMB: Chen, Huang y Wang, *JCAP* 02, 028, 2019. Parámetros de molestia: Li y otros, *A&A* 615, A3, 2018.

## Lo que falta para que alguna sea una teoría física de verdad

- L1: incluir el fondo cósmico de microondas (Planck) y la física de perturbaciones; derivar w(a) de un campo (una acción), no solo postularla.
- L2: tratar distancia, inclinación y cociente masa-luz como parámetros con priors; probar con lentes débiles.
- L3: modelar la granularidad atómica con R₀ y el ruido ambiental realista.
- Las cuatro: revisión por especialistas humanos.

## El Niño (sección AY, `el_nino.py`)

Oscilador de recarga (Jin 1997) con acoplamiento que cambia según el mes. Explica el origen (ondas de Kelvin, 2,7 meses para
cruzar el Pacífico), la causa (retroalimentación de Bjerknes), el ciclo de 2 a 7 años (3,5 en el modelo), la barrera de
primavera y por qué tras un Niño fuerte suele venir La Niña. Proyección desde diciembre de 2026: La Niña hacia el final de 2027
(registrada como PR10). Parámetros calibrados, no ajustados a datos: N4.

### El Niño con datos reales (sección AZ, `el_nino_datos.py`)

Oscilador de recarga ajustado a 539 meses reales (Niño 3.4 relativo de la NOAA y volumen de agua cálida de PMEL, 1982-2026),
con coeficientes que cambian con el mes y un término no lineal de la termoclina (T·h), elegido entre cuatro candidatos por su
habilidad **fuera de muestra**. Cada año de 1995 a 2025 se pronostica con un modelo ajustado solo con los años anteriores.
Resultado: r = 0,88 a 3 meses, 0,70 a 6, 0,50 a 9 y 0,41 a 12, muy por encima de la persistencia; barrera de primavera medida;
en 1997-98 y 2015-16 pone La Niña 2 meses tarde (antes, 7). Pronóstico desde noviembre de 2026: ≈ 54 % de La Niña en la ventana
de PR10. Datos en `datos/enso/` (dominio público; GTMBA Project Office, NOAA/PMEL).

## Aparte: la hipótesis «Orden y número»

No es una quinta teoría de esta tabla: une propuestas de otros autores para el término Ĥ_gravedad cuántica[?] y es rival de L3. Se explica en
`docs/tesis/ORDEN_Y_NUMERO.md`; programas: `orden_y_numero.py`, `union_gravedad.py` y `lambda_fluctuante.py` (sección BF del verificador).
