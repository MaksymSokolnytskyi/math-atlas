"""Функціональні простори й рівномірна збіжність: sup-метрика, поточкова проти рівномірної,
нееквівалентні норми на C[a, b], ознака Вейєрштрасса, теорема Абеля для степеневих рядів,
явище Гіббса, емпірична функція розподілу, многочлени Бернштейна (Шварц, гл. II §15)."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

# ── Sup-метрика на (F^E)_b, (II, 15; 3), (II, 15; 6) ───────────────────────────


def sup_dist(f_vals: np.ndarray, g_vals: np.ndarray) -> float:
    """d(f, g) = sup_x |f(x) − g(x)| на сітці (для векторних значень — норма ℓ^∞ по осі −1)."""
    diff = np.abs(np.asarray(f_vals, float) - np.asarray(g_vals, float))
    if diff.ndim > 1:
        diff = diff.max(axis=-1)
    return float(diff.max())


def lp_norm(vals: np.ndarray, xs: np.ndarray, p: float = 1.0) -> float:
    """(∫|f|^p dx)^{1/p} за формулою трапецій; p = 1 — норма N (II, 15; 20)."""
    y = np.abs(np.asarray(vals, float)) ** p
    return float(np.sum((y[1:] + y[:-1]) * np.diff(xs)) / 2) ** (1 / p)


# ── Приклад 1: зсуви τ_n g, g(x) = 1/(1 + x²), (II, 15; 11)–(II, 15; 14) ───────


def shift_bump(x: np.ndarray | float, h: float) -> np.ndarray | float:
    """(τ_h g)(x) = g(x − h) = 1/(1 + (x − h)²)."""
    return 1.0 / (1.0 + (np.asarray(x) - h) ** 2)


def shift_halfline_bound(n: float, b: float) -> float:
    """sup_{x ≤ b} τ_n g(x) = 1/(1 + (b − n)²) при n ≥ b (рівномірно на ]−∞, b])."""
    return 1.0 / (1.0 + (b - n) ** 2) if n >= b else 1.0


# ── Приклад 2: «намети» f_n (рис. 4), (II, 15; 22) ──────────────────────────────


def tent(x: np.ndarray | float, n: float, alpha: float) -> np.ndarray:
    """0 при x ≤ 0 і x ≥ 1/n, n^α у точці 1/(2n), афінна на [0, 1/(2n)] і [1/(2n), 1/n]."""
    x = np.asarray(x, float)
    h = n**alpha
    return np.clip(h * (1 - np.abs(2 * n * x - 1)), 0.0, None) * ((x > 0) & (x < 1 / n))


def tent_norms(n: float, alpha: float) -> tuple[float, float, float]:
    """Точні (sup, L¹, L²): n^α, ½ n^{α−1}, n^{α−½}/√3."""
    return n**alpha, 0.5 * n ** (alpha - 1), n ** (alpha - 0.5) / math.sqrt(3)


# ── x^n на [0, 1]: поточкова, але не рівномірна збіжність, (II, 15; 23) ────────


def power_threshold(x: float, eps: float) -> int:
    """Найменше m з x^m ≤ ε (для x ∈ [0, 1[): m = ⌈ln ε / ln x⌉ — росте до ∞ при x → 1."""
    if x == 0:
        return 1
    return max(1, math.ceil(math.log(eps) / math.log(x) - 1e-12))


def power_limit(x: np.ndarray) -> np.ndarray:
    """Поточкова границя x^n на [0, 1]: 0 при x < 1 і 1 при x = 1 (розривна)."""
    return (np.asarray(x) >= 1).astype(float)


# ── Ознака Вейєрштрасса (нормальна збіжність): функція Вейєрштрасса ────────────


def weierstrass(x: np.ndarray, a: float = 0.5, b: float = 3.0, n_terms: int = 30) -> np.ndarray:
    """W_N(x) = Σ_{k<N} a^k cos(b^k π x); при 0 < a < 1 ряд нормально збіжний."""
    x = np.asarray(x, float)
    k = np.arange(n_terms)
    return (a**k * np.cos(np.outer(x, b**k) * np.pi)).sum(axis=-1)


def m_test_terms(a: float, tol: float) -> int:
    """Найменше N з хвостом Σ_{k≥N} a^k = a^N/(1 − a) ≤ tol."""
    return math.ceil(math.log(tol * (1 - a)) / math.log(a) - 1e-12)


# ── Теорема 67 (Абель): степеневий ряд, збіжний у x = R ────────────────────────


def log1p_partial(x: np.ndarray | float, m: int) -> np.ndarray:
    """Σ_{n=1}^m (−1)^{n−1} x^n / n — часткова сума ряду ln(1 + x), (II, 15; 28)."""
    x = np.asarray(x, float)
    n = np.arange(1, m + 1)
    return ((-1.0) ** (n - 1) * np.power.outer(x, n) / n).sum(axis=-1)


def arctan_partial(x: np.ndarray | float, m: int) -> np.ndarray:
    """Σ_{n<m} (−1)^n x^{2n+1}/(2n + 1)."""
    x = np.asarray(x, float)
    n = np.arange(m)
    return ((-1.0) ** n * np.power.outer(x, 2 * n + 1) / (2 * n + 1)).sum(axis=-1)


def abel_sup_error(m: int, xs: np.ndarray | None = None) -> float:
    """sup_{x∈[0,1]} |ln(1 + x) − Σ_{n≤m}| — за теоремою про знакозмінні ряди ≤ 1/(m + 1)."""
    xs = np.linspace(0, 1, 2001) if xs is None else xs
    return float(np.abs(np.log1p(xs) - log1p_partial(xs, m)).max())


def abel_mean(coeffs: np.ndarray, x: float) -> float:
    """Σ c_n x^n (для x < 1) — середнє за Абелем, якщо існує границя при x → 1⁻."""
    n = np.arange(len(coeffs))
    return float(np.sum(np.asarray(coeffs, float) * x**n))


# ── Явище Гіббса: прямокутна хвиля sign(sin x) ─────────────────────────────────


def square_partial(x: np.ndarray, n_terms: int) -> np.ndarray:
    """(4/π) Σ_{k<N} sin((2k+1)x)/(2k+1) — часткова сума ряду Фур'є для sign(sin x)."""
    k = 2 * np.arange(n_terms) + 1
    return 4 / np.pi * (np.sin(np.outer(np.asarray(x, float), k)) / k).sum(axis=-1)


GIBBS_PEAK = 2 / np.pi * 1.8519370519824662  # (2/π)·Si(π) ≈ 1.17898


# ── Емпірична функція розподілу: sup-відстань Колмогорова–Смирнова ─────────────


def ks_statistic(sample: np.ndarray, cdf: Callable[[np.ndarray], np.ndarray]) -> float:
    """D_n = sup_x |F_n(x) − F(x)| — точно: максимум по стрибках емпіричної функції."""
    x = np.sort(np.asarray(sample, float))
    n = len(x)
    f = cdf(x)
    i = np.arange(1, n + 1)
    return float(max((i / n - f).max(), (f - (i - 1) / n).max()))


def dkw_sample_size(eps: float, delta: float) -> int:
    """Нерівність Дворецького–Кіфера–Вольфовиця P(D_n > ε) ≤ 2e^{−2nε²}: n для ≤ δ."""
    return math.ceil(math.log(2 / delta) / (2 * eps**2))


# ── Многочлени Бернштейна (теорема Вейєрштрасса про наближення) ─────────────────


def bernstein(f: Callable[[np.ndarray], np.ndarray], n: int, x: np.ndarray) -> np.ndarray:
    """B_n f(x) = Σ_k f(k/n) C(n,k) x^k (1 − x)^{n−k} = E f(S_n/n), S_n ~ Bin(n, x)."""
    x = np.asarray(x, float)
    k = np.arange(n + 1)
    logc = np.array([math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) for j in k])
    with np.errstate(divide="ignore", invalid="ignore"):
        lx = np.log(x[:, None])
        l1x = np.log(1 - x[:, None])
        logw = logc + np.where(k == 0, 0.0, k * lx) + np.where(k == n, 0.0, (n - k) * l1x)
    return (np.exp(logw) * f(k / n)).sum(axis=-1)
