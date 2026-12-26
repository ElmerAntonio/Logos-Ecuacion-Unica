"""«Orden y número»: ¿las piezas publicadas de una misma hipótesis piden el mismo tamaño mínimo ℓ?

Uso: python teoria/orden_y_numero.py     (unos segundos; no necesita datos ni red)
Unidades: ℓ_P = √(Għ/c³) = 1. ℓ es la escala de los conjuntos causales: un suceso por cada volumen ℓ⁴.
Todo es N1 en lo matemático (se comprueba la cuenta) y N4 en lo físico (nadie ha medido ℓ).
"""
import itertools, json, math
from pathlib import Path
import mpmath as mp
import numpy as np
import scipy.constants as C
from scipy.integrate import quad
from scipy.optimize import brentq

RED = 8 * math.pi                       # Carlip (2024) usa ℓ_p² = 8πGħ; aquí ℓ_P² = Għ


def enlaces_por_area():
    """«Moléculas» de horizonte plano en 4 dimensiones, por unidad ℓ² (Barton y otros, 2019): enlaces cuyo extremo superior es
    el único suceso posterior antes de la superficie Σ.
    Un suceso a tiempo T antes de Σ tiene un cono de volumen πT⁴/3; la parte tras el horizonte, integrada en x, es T⁵·4π/15."""
    radial = quad(lambda s: s * 4 * math.pi / 3 * s**3, 0, 1)[0]
    tiempo = quad(lambda T: T**5 * math.exp(-math.pi * T**4 / 3), 0, np.inf)[0]
    return radial * tiempo


def enlaces_montecarlo(n=4_000_000, semilla=1):
    """La misma cantidad por sorteo: comprueba la geometría sin usar la integral anterior."""
    g = np.random.default_rng(semilla)
    T = 2.6 * g.random(n); x0 = 5.2 * g.random(n) - 2.6           # suceso p = (−T, x0); fuera del horizonte: x0 > −T
    s = T * g.random(n)                                         # altura sobre p
    u = g.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    r = s * g.random(n)**(1 / 3)
    dentro = (x0 > -T) & (x0 + r * u[:, 0] < -T + s)            # q = (−T + s, x) con x < t
    peso = np.where(dentro, 4 * math.pi / 3 * s**3 * T * np.exp(-math.pi * T**4 / 3), 0) * 2.6 * 5.2
    return float(peso.mean()), float(peso.std() / math.sqrt(n))


def entropia_molecular(aL, chi=1.53):
    """Homšak y Veroni (2024): moléculas Λ_n con p_n = (e^χ − 1)e^(−nχ); S = −N Σ p ln p."""
    q = math.exp(-chi); p = (1 - q) * q**np.arange(200)
    return aL * (1 - q) * float(-(p * np.log(p)).sum())


def coeficiente_accion(k=0.01):
    """Benincasa y Dowker (2010): el operador discreto promedia a □ en 4 D. Se comprueba el 4/√6 con φ = e^(kt), donde □φ = −k²φ:
    B φ(0) = (4/√6)·[−φ(0) + ∫(1 − 9ξ + 8ξ² − (4/3)ξ³)e^(−ξ) φ dV], ξ = πτ⁴/24. Integrar en rapidez deja una K₁ de Bessel."""
    mp.mp.dps = 30
    f = lambda y: (1 - 9 * y + 8 * y**2 - mp.mpf(4) / 3 * y**3) * mp.exp(-y)
    I = mp.quad(lambda t: 4 * mp.pi * f(mp.pi * t**4 / 24) * t**2 * mp.besselk(1, k * t) / k, [0, 1, 2, 3, 5, 8])
    return float((-1 + I) / (-mp.mpf(k)**2))                     # debe valer √6/4 cuando k → 0


def supresion_bicapa(m, beta):
    """Suma e^(iβL) sobre las 2^m redes de dos capas con m enlaces posibles: exacta y por enumeración."""
    exacta = (1 + np.exp(1j * beta))**m
    enum = sum(np.exp(1j * beta * sum(b)) for b in itertools.product((0, 1), repeat=m)) if m <= 14 else None
    return exacta, enum


def ventana_dinamica():
    """Las redes de dos capas se anulan entre sí si |1 + e^(iβ)| < 1, o sea 2π/3 < β < 4π/3 (y vueltas completas),
    con β = (4/√6)·ℓ²/(8π G). La cota publicada (Carlip 2024, ec. 3.4) da casi lo mismo."""
    c = 4 / math.sqrt(6) / RED
    publicada = math.sqrt(2 * math.atan(math.sqrt(27 / 4 * math.exp(-0.5) - 1)) / c)
    return math.sqrt(2 * math.pi / 3 / c), math.sqrt(4 * math.pi / 3 / c), publicada


def fase_bmv(m, dx, cerca, t):
    """Fase de entrelazamiento (rad) de dos masas en línea, cada una en dos lugares separados dx; «cerca» es la distancia mínima."""
    d = cerca + dx
    return C.G * m**2 * t / C.hbar * (1 / (d - dx) + 1 / (d + dx) - 2 / d)


def r0_maximo(m, dx, t):
    """Mayor resolución R₀ del modelo de Diósi y Penrose para la que el colapso tardaría menos de t (masas suavizadas con R₀)."""
    tau = lambda R: C.hbar / (C.G * m**2 * (1 / (math.sqrt(math.pi) * R) - math.erf(dx / 2 / R) / dx))
    return brentq(lambda R: tau(R) - t, 1e-6, 1e-4)


def calcular():
    aL = enlaces_por_area(); mc = enlaces_montecarlo(); S = entropia_molecular(aL)
    l_ent = 2 * math.sqrt(S); l_enl = 2 * math.sqrt(aL)          # S·A/ℓ² = A/4
    l_min, l_max, l_pub = ventana_dinamica()
    alfa = lambda l: 0.5 / l**2                                  # Das, Nasiri y Yazdi (2023), ec. 23
    r = {
        "enlaces_por_area": aL, "enlaces_montecarlo": mc, "entropia_molecular": S,
        "l_por_entropia": l_ent, "l_por_entropia_1_nat_por_enlace": l_enl,
        "l_por_dinamica": [l_min, l_max], "l_por_dinamica_publicada": l_pub,
        "coeficiente_1/(4/raiz6)": coeficiente_accion(), "raiz6/4": math.sqrt(6) / 4,
        "alfa_si_l_entropia": alfa(l_ent), "alfa_si_l_dinamica": [alfa(l_max), alfa(l_min)],
        "l_minimo_para_alfa_0,015": math.sqrt(.5 / .015), "l_minimo_para_CMB_alfa_1e-6": math.sqrt(.5 / 1e-6),
        "nats_por_enlace_que_harian_falta": l_min**2 / 4 / aL,
        "G_debe_bajar_por": (l_min / l_ent)**2,
    }
    # Con la acción «suavizada» de Benincasa y Dowker (escala ℓ_k, ε = (ℓ/ℓ_k)⁴), el peso de cada enlace baja con ε^(3/2)
    r["l_min_con_suavizado"] = {e: l_min * e**-0.75 for e in (1.0, 0.5, 0.1)}
    # Puente posible: que la G de la suma sobre redes sea menor que la medida. Bonanno y Reuter (2000): G(k) = G/(1 + ωGk²),
    # ω = (4/π)(1 − π²/144), k = ξ/d. Ellos mismos fijan ωξ² = 118/(15π) comparando con la gravedad a gran distancia.
    w = 4 / math.pi * (1 - math.pi**2 / 144); xi = math.sqrt(118 / (15 * math.pi) / w)
    r["puente"] = {
        "omega": w, "xi_publicado": xi, "xi_necesario": [math.sqrt((l**2 - l_ent**2) / w) for l in (l_min, l_max)],
        "G_entre_G(l)_necesario": [(l / l_ent)**2 for l in (l_min, l_max)], "G_entre_G(l)_con_xi_publicado": 1 + w * xi**2 / l_ent**2,
        # con ξ = 2π la condición se cumple para CUALQUIER ℓ menor que este valor: no mide ℓ
        "con_xi_2pi_vale_todo_l_menor_que": math.sqrt(l_max**2 - w * 4 * math.pi**2),
    }
    r["bmv"] = {"fase_0,1_s_100um": fase_bmv(1e-14, 100e-6, 200e-6, 0.1), "fase_2,5_s_250um": fase_bmv(1e-14, 250e-6, 200e-6, 2.5),
                "R0_maximo_que_refuta_0,1_s": r0_maximo(1e-14, 100e-6, 0.1)}
    return r


if __name__ == "__main__":
    texto = json.dumps(calcular(), ensure_ascii=False, indent=1)
    (Path(__file__).parent / "resultados_orden_y_numero.json").write_text(texto + "\n", encoding="utf-8")
    print(texto)
