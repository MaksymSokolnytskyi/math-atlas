"""Аналітичне продовження (Шабат, ч. 1, §7): перерозклад елемента, ланцюжок кругів, гамма- і дзета-функції методом
Коші; прикладне — порожнина під дорогою, композит-шахівниця, сила Казимира, похідна порядку 1/2."""

from __future__ import annotations

import math
from itertools import pairwise

import numpy as np
from scipy.special import comb

# ── елементи й ланцюжки ─────────────────────────────────────────────────────────────────────


def recentre(c: np.ndarray, shift: complex) -> np.ndarray:
    """Перерозклад Σ cₙ(z − a)ⁿ за степенями z − b, b = a + shift; членів лишається стільки ж."""
    c = np.asarray(c, dtype=complex)
    n = np.arange(len(c))
    powers = np.triu(np.asarray(shift, dtype=complex) ** np.maximum(n - n[:, None], 0))
    return (comb(n, n[:, None]) * powers) @ c


def along(c: np.ndarray, path: np.ndarray, keep: float = 0.75) -> np.ndarray:
    """Елемент, продовжений ланцюжком кругів із центрами path; після кожного кроку лишаємо частку keep членів.
    Лише для демонстрації: похибки округлення ростуть експоненційно з довжиною шляху."""
    for a, b in pairwise(path):
        c = recentre(c, b - a)
        c = c[: max(int(keep * len(c)), 4)]
    return c


def root_element(a: complex, size: int, value: complex | None = None) -> np.ndarray:
    """Коефіцієнти √z у точці a; value — яке з двох значень кореня взяти."""
    c = np.empty(size, dtype=complex)
    c[0] = np.sqrt(complex(a)) if value is None else value
    for n in range(1, size):
        c[n] = c[n - 1] * (1.5 - n) / (n * a)
    return c


def root_along(path: np.ndarray, start: complex) -> np.ndarray:
    """√z, продовжений неперервно вздовж ламаної path, що не проходить через нуль."""
    turn = np.concatenate([[0], np.cumsum(np.angle(path[1:] / path[:-1]))])
    return start * np.sqrt(np.abs(path / path[0])) * np.exp(0.5j * turn)


# ── метод Коші ──────────────────────────────────────────────────────────────────────────────

NODES, WEIGHTS = np.polynomial.legendre.leggauss(80)
FAR, FAR_WEIGHTS = np.polynomial.laguerre.laggauss(60)


def mellin(near, far, principal, z: complex) -> complex:
    """Продовження ∫₀^∞ g(t) t^{z−1} dt. near(t) — це g без кількох перших членів розкладу в нулі, principal —
    ці члени парами (степінь, коефіцієнт), far(t) = g(t)·e^t."""
    u = (NODES + 1) / 2
    t = u**6  # згущення біля нуля
    inner = (WEIGHTS / 2 * 6 * u**5 * near(t) * t ** (z - 1)).sum()
    outer = math.exp(-1) * (FAR_WEIGHTS * far(FAR + 1) * (FAR + 1) ** (z - 1)).sum()
    return inner + outer + sum(c / (z + k) for k, c in principal)


def gamma(z: complex, n: int = 3) -> complex:
    """Γ(z) за формулою (2) §7: Re z > −(n + 1), z ≠ 0, −1, …, −n."""
    z = complex(z)

    def near(t):
        total, term = np.zeros_like(t), (-t) ** (n + 1) / math.factorial(n + 1)
        for k in range(n + 1, n + 30):
            total, term = total + term, term * -t / (k + 1)
        return total

    return mellin(near, np.ones_like, [(k, (-1) ** k / math.factorial(k)) for k in range(n + 1)], z)


# 1/(e^t − 1) = 1/t − 1/2 + t/12 − t³/720 + …
PLANCK = {
    -1: 1.0,
    0: -1 / 2,
    1: 1 / 12,
    3: -1 / 720,
    5: 1 / 30240,
    7: -1 / 1209600,
    9: 1 / 47900160,
    11: -691 / 1307674368000,
}


def gamma_zeta(z: complex) -> complex:
    """Γ(z)ζ(z) = ∫ t^{z−1}/(e^t − 1) dt, продовжене до Re z > −5."""

    def near(t):
        tail = sum(PLANCK[k] * t**k for k in (5, 7, 9, 11))
        exact = 1 / np.expm1(t) - sum(PLANCK[k] * t**k for k in (-1, 0, 1, 3))
        return np.where(t < 0.3, tail, exact)

    return mellin(
        near, lambda t: 1 / -np.expm1(-t), [(k, PLANCK[k]) for k in (-1, 0, 1, 3)], complex(z)
    )


# ── порожнина під дорогою ───────────────────────────────────────────────────────────────────

NEWTON = 6.674e-11


def pull(z, places, masses) -> np.ndarray:
    """g_z + i g_x у точці z = x + iy (y вгору) від довгих ниток під землею; маси — на метр довжини.
    Ця функція голоморфна поза нитками."""
    z = np.asarray(z, dtype=complex)
    places, masses = np.asarray(places, dtype=complex), np.asarray(masses, dtype=float)
    return (2j * NEWTON * masses / (z[..., None] - places)).sum(-1)


def line_poles(
    x: np.ndarray, g: np.ndarray, sources: int = 1, rounds: int = 8
) -> tuple[np.ndarray, np.ndarray]:
    """Наближає криву g(x) дробом P/Q, deg Q = 2·sources, найменшими квадратами (ваги 1/Q уточнюються).
    Повертає полюси у верхній півплощині (x₀ + i·глибина) і маси на метр."""
    scale = np.abs(x).max()
    t, m = x / scale, 2 * sources
    powers = t[:, None] ** np.arange(m + 1)
    q = np.ones_like(t)
    for _ in range(rounds):
        # g·(t^m + Σ_{k<m} b_k t^k) = Σ_{k<m} a_k t^k
        rows = np.hstack([powers[:, :m], -g[:, None] * powers[:, :m]]) / q[:, None]
        solution = np.linalg.lstsq(rows, g * powers[:, m] / q, rcond=None)[0]
        a, b = solution[:m], np.append(solution[m:], 1)
        q = np.abs(powers @ b)
    roots = np.roots(b[::-1])
    roots = roots[roots.imag > 0]
    derivative = np.arange(1, m + 1) * b[1:]
    residues = np.array(
        [(a * r ** np.arange(m)).sum() / (derivative * r ** np.arange(m)).sum() for r in roots]
    )
    return roots * scale, (1j * residues * scale / NEWTON).real


# ── композит ────────────────────────────────────────────────────────────────────────────────


def contrast_series(size: int) -> np.ndarray:
    """Коефіцієнти √(1 + h): провідність шахівниці, в якій h — відносний надлишок другого матеріалу."""
    return root_element(1.0, size).real


def compose(c: np.ndarray, inner: np.ndarray) -> np.ndarray:
    """Перші коефіцієнти Σ cₙ(inner(w))ⁿ за степенями w; inner(0) = 0."""
    size = len(c)
    total, power = np.zeros(size), np.eye(1, size)[0]
    for a in c:
        total = total + a * power
        power = np.convolve(power, inner)[:size]
    return total


def cut_to_disc(h):
    """Площина з розрізом (−∞, −1] → круг: w = (√(1 + h) − 1)/(√(1 + h) + 1); обернене h = 4w/(1 − w)²."""
    r = np.sqrt(1 + np.asarray(h))
    return (r - 1) / (r + 1)


def disc_series(c: np.ndarray) -> np.ndarray:
    """Той самий ряд, переписаний за степенями w."""
    return compose(np.asarray(c, dtype=float), 4.0 * np.arange(len(c)))


# ── сила Казимира ───────────────────────────────────────────────────────────────────────────


def cubes(eps: float) -> float:
    """Σ n³ e^{−εn} − 6/ε⁴; при ε → 0 це 1/120."""
    q = math.exp(-eps)
    return q * (1 + 4 * q + q * q) / (1 - q) ** 4 - 6 / eps**4


def casimir_pressure(gap: float) -> float:
    """Тиск між ідеальними пластинами, Па."""
    return math.pi**2 * 1.054571817e-34 * 299792458 / (240 * gap**4)


# ── порядок похідної як комплексна змінна ───────────────────────────────────────────────────


def fractional(f: np.ndarray, dt: float, order: float) -> np.ndarray:
    """I^α f для α > −1 на рівномірній сітці, f(0) = 0: точний інтеграл від ламаної.
    α = 1 — інтеграл, 0 — сама функція, α → −1 — похідна."""
    slope = np.diff(f) / dt
    m = np.arange(len(f))
    kernel = np.diff((m * dt) ** (order + 1.0)) / math.gamma(order + 2)
    return np.concatenate([[0], np.convolve(slope, kernel)[: len(slope)]])


def heat_flux(temperature: np.ndarray, dt: float, effusivity: float) -> np.ndarray:
    """Потік тепла в ґрунт за температурою поверхні: e·D^{1/2}T."""
    return effusivity * fractional(temperature - temperature[0], dt, -0.5)
