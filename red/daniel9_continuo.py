"""Daniel 9 con verosimilitud del desplazamiento observado Δt (diseño de Gemini, ronda 6).

Sustituye la malla de 81 escenarios (que promediaba eventos distintos) por la densidad del mejor
desplazamiento |X| entre M_eff lecturas candidatas:
  N     : las M_eff lecturas son ruido normal de escala τ_N  → densidad del mínimo de |X|.
  T_lit : una lectura apunta al suceso con precisión σ_T; las demás son ruido.
Se marginaliza la incertidumbre de datación σ_hist y se integran priors continuos (no una malla a mano).
BF(T:N) = 1 + r·[BF(T_lit:N) − 1], con r = probabilidad de que T produzca una cronología literal.
Los priors son ilustrativos y declarados: no son estimaciones históricas.
"""
import numpy as np
from scipy.special import log_ndtr, logsumexp


def log_pdf_plegada(x, sigma):
    return 0.5 * np.log(2.0 / np.pi) - np.log(sigma) - 0.5 * (x / sigma) ** 2


def log_sup_plegada(x, sigma):
    return np.log(2.0) + log_ndtr(-x / sigma)


def log_min_N(x, tau_N, M):
    return np.log(M) + log_pdf_plegada(x, tau_N) + (M - 1.0) * log_sup_plegada(x, tau_N)


def log_min_Tlit(x, sigma_T, tau_N, M):
    t1 = log_pdf_plegada(x, sigma_T) + (M - 1.0) * log_sup_plegada(x, tau_N)
    t2 = (np.log(np.maximum(M - 1.0, 1e-300)) + log_sup_plegada(x, sigma_T)
          + log_pdf_plegada(x, tau_N) + (M - 2.0) * log_sup_plegada(x, tau_N))
    return np.where(M <= 1.0, log_pdf_plegada(x, sigma_T), np.logaddexp(t1, t2))


def bf_continuo(d_obs, n=200_000, semilla=42, mediana_tau=250.0, log_M=(np.log(3.0), np.log(30.0)),
                sigma_T=(0.5, 5.0), sigma_hist=(1.0, 2.5)):
    rng = np.random.default_rng(semilla)
    tau = np.exp(rng.normal(np.log(mediana_tau), 0.5, n))
    M = np.exp(rng.uniform(*log_M, n))
    sT = np.exp(rng.uniform(np.log(sigma_T[0]), np.log(sigma_T[1]), n))
    sh = rng.uniform(*sigma_hist, n)
    x = np.abs(d_obs + sh * rng.normal(0.0, 1.0, n))     # muestreo exacto del núcleo de datación plegado
    lT, lN = log_min_Tlit(x, sT, tau, M), log_min_N(x, tau, M)
    return float(np.exp(logsumexp(lT) - logsumexp(lN)))


if __name__ == "__main__":
    for d in (0.0, 1.0, 3.0, 10.0, 20.0):
        b = bf_continuo(d)
        print(f"d_obs = {d:5.1f} años · BF(T_lit:N) = {b:8.3f} · BF(T:N) con r = 0,1: {1 + 0.1 * (b - 1):.3f}")
