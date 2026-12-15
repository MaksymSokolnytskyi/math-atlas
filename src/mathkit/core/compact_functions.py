"""Неперервні функції на компактах (Шварц, гл. II §8): відстань до множини й найближча точка,
спуск модуля многочлена з доведення Д'Аламбера, модуль неперервності, умови Гельдера, рівномірна
неперервність; кусково-лінійна інтерполяція (наближення на компакті)."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import brentq

# ── відстань до множини ─────────────────────────────────────────────────────────


def dist_to_points(a: np.ndarray, pts: np.ndarray) -> np.ndarray:
    """d(a, F) для скінченної F (рядки pts); a — точка або масив точок."""
    a = np.atleast_2d(a)
    return np.linalg.norm(a[:, None, :] - pts[None, :, :], axis=2).min(axis=1)


def nearest_on_parabola(a: tuple[float, float]) -> tuple[float, float, float]:
    """Найближча до a точка параболи y = x²: корені 4x³ + (2 − 4a₂)x − 2a₁ = 0. Повертає (x, y, d)."""
    a1, a2 = a
    roots = np.roots([4.0, 0.0, 2.0 - 4.0 * a2, -2.0 * a1])
    xs = roots[np.abs(roots.imag) < 1e-9].real
    d = np.hypot(xs - a1, xs**2 - a2)
    i = int(np.argmin(d))
    return float(xs[i]), float(xs[i] ** 2), float(d[i])


def disk_hyperbola_distance(c: float) -> float:
    """d(одиничний круг, гілка xy = c > 0): найближча до 0 точка гіперболи — (√c, √c)."""
    return math.sqrt(2 * c) - 1


# ── Д'Аламбер ───────────────────────────────────────────────────────────────────


def taylor_at(coeffs: list[complex], z0: complex) -> list[complex]:
    """Коефіцієнти c_j розкладу P(z) = Σ c_j (z − z0)^j; coeffs — від a₀ до a_m."""
    p = Polynomial(coeffs)
    out = []
    for j in range(len(coeffs)):
        out.append(complex(p(z0)) / math.factorial(j))
        p = p.deriv()
    return out


def min_modulus_radius(coeffs: list[complex]) -> float:
    """R з |P(z)| ≥ |P(0)| при |z| ≥ R: R = max(1, (|a₀| + Σ_{i<m}|a_i|)/|a_m|)."""
    a = [abs(c) for c in coeffs]
    return max(1.0, (a[0] + sum(a[:-1])) / a[-1])


def descent_step(coeffs: list[complex], z0: complex) -> tuple[complex, int]:
    """Крок з доведення теореми 30: k — перший ненульовий c_k (k ≥ 1); напрям такий, що
    c_k (z − z0)^k протилежне до P(z0); ρ зменшуємо вдвічі, поки |P(z1)| ≤ |P(z0)| − ½|c_k|ρ^k
    (так буде для малих ρ — (II, 8; 4–6)). Повертає (z1, k).

    Чисельна поправка: біля критичної точки c_k може бути ненульовим, але таким малим, що гарантоване
    спадання ½|c_k|ρ^k тоне в округленні й ітерація стоїть. Тоді беремо наступне k — доведення
    працює для будь-якого k з c_k ≠ 0, перше ненульове воно бере лише для визначеності."""
    c = taylor_at(coeffs, z0)
    p0 = c[0]
    scale = max(1.0, abs(p0))
    p = Polynomial(coeffs)
    best: tuple[complex, int] | None = None
    for k in (j for j in range(1, len(c)) if abs(c[j]) > 1e-9 * scale):
        ck = c[k]
        phase = (-p0 / abs(p0)) / (ck / abs(ck))  # e^{ikθ}
        direction = np.exp(1j * np.angle(phase) / k)
        rho = (abs(p0) / abs(ck)) ** (1 / k)
        while True:
            z1 = z0 + rho * direction
            if abs(p(z1)) <= abs(p0) - 0.5 * abs(ck) * rho**k:
                break
            rho /= 2
        if best is None or abs(p(z1)) < abs(p(best[0])):
            best = (complex(z1), k)
        if abs(p(z1)) < abs(p0) * (1 - 1e-9):  # помітне спадання — досить
            return complex(z1), k
    assert best is not None
    return best


def descent_path(coeffs: list[complex], z0: complex, steps: int) -> list[complex]:
    p = Polynomial(coeffs)
    path = [complex(z0)]
    for _ in range(steps):
        if abs(p(path[-1])) < 1e-13:
            break
        path.append(descent_step(coeffs, path[-1])[0])
    return path


# ── модуль неперервності ────────────────────────────────────────────────────────


def modulus(
    f: Callable[[np.ndarray], np.ndarray], lo: float, hi: float, delta: float, m: int = 20001
) -> float:
    """ω(δ) = sup{|f(x) − f(y)| : x, y ∈ [lo, hi], |x − y| ≤ δ} на сітці."""
    w = max(1, math.ceil(delta * (m - 1) / (hi - lo)))  # δ — ціле число кроків сітки
    h = delta / w
    xs = np.arange(lo, hi + h / 2, h)
    xs = xs[xs <= hi]
    if xs[-1] < hi:
        xs = np.r_[xs, hi]
    ys = f(xs)
    best = 0.0
    for s in range(1, w + 1):
        best = max(best, float(np.max(np.abs(ys[s:] - ys[:-s]))))
    return best


def eta_for(
    f: Callable[[np.ndarray], np.ndarray], lo: float, hi: float, eps: float, m: int = 20001
) -> float:
    """Найбільше η (з точністю сітки), для якого ω(η) ≤ ε."""
    a, b = 0.0, hi - lo
    for _ in range(40):
        c = (a + b) / 2
        if modulus(f, lo, hi, c, m) <= eps:
            a = c
        else:
            b = c
    return a


def sq_modulus(r: float, delta: float) -> float:
    """ω(δ) для x² на [0, R]: R² − (R − δ)² = 2Rδ − δ²."""
    return 2 * r * delta - delta**2


def sq_eta(r: float, eps: float) -> float:
    """η(ε) для x² на [0, R]: R − √(R² − ε)."""
    return r - math.sqrt(r * r - eps)


def inv_log(x: np.ndarray) -> np.ndarray:
    """f(x) = 1/|ln x| на ]0, 1/2], f(0) = 0 — рівномірно неперервна, але не гельдерова."""
    x = np.asarray(x, dtype=float)
    out = np.zeros_like(x)
    pos = x > 0
    out[pos] = 1 / np.abs(np.log(x[pos]))
    return out


def holder_violation(alpha: float, k: float) -> float:
    """Найбільше x ∈ ]0, 1/2], де 1/|ln x| = k x^α (далі ліворуч оцінка k x^α порушена).
    З x = e^{−t}: t e^{−αt} = 1/k на спадній гілці t > 1/α."""
    g = lambda t: math.log(t) - alpha * t + math.log(k)  # noqa: E731
    if g(1 / alpha) <= 0:  # max t e^{−αt} = 1/(αe) ≤ 1/k: оцінка порушена на всьому ]0, 1/2]
        return 0.5
    t = brentq(g, 1 / alpha, 1e6)
    return math.exp(-t)


# ── наближення на компакті ─────────────────────────────────────────────────────


def pl_interpolation_error(
    f: Callable[[np.ndarray], np.ndarray], lo: float, hi: float, n: int, m: int = 20001
) -> float:
    """sup |f − L_n f| для кусково-лінійної інтерполяції по n рівних відрізках (≤ ω(h), h = (hi − lo)/n)."""
    nodes = np.linspace(lo, hi, n + 1)
    xs = np.linspace(lo, hi, m)
    return float(np.max(np.abs(f(xs) - np.interp(xs, nodes, f(nodes)))))
