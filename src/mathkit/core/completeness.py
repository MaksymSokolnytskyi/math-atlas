"""Повнота метричних просторів: послідовності Коші, «дірки» в ℚ, неповні метрики, продовження
рівномірно неперервних відображень, некомпактність кулі в нескінченній вимірності (Шварц, гл. II §11)."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from fractions import Fraction

import numpy as np

# ── послідовності Коші ───────────────────────────────────────────────────────


def tail_diameters(seq: Sequence, dist: Callable = lambda a, b: abs(a - b)) -> np.ndarray:
    """D_p = sup_{m,n ≥ p} d(x_m, x_n) на скінченному відрізку послідовності (O(N²))."""
    n = len(seq)
    d = np.array([[float(dist(seq[i], seq[j])) for j in range(n)] for i in range(n)])
    out = np.empty(n)
    for p in range(n):
        out[p] = d[p:, p:].max()
    return out


def cauchy_index(seq: Sequence, eps: float, dist: Callable = lambda a, b: abs(a - b)) -> int | None:
    """Найменше p з D_p ≤ ε (II, 11; 1) на даному відрізку; None, якщо такого немає."""
    diam = tail_diameters(seq, dist)
    hits = np.nonzero(diam <= eps)[0]
    return int(hits[0]) if len(hits) and hits[0] < len(seq) - 1 else None


def bound_radius(seq: Sequence, p: int, dist: Callable = lambda a, b: abs(a - b)) -> float:
    """R = max[d(x_p, x_0), …, d(x_p, x_{p−1}), 1] з доведення теореми 39 (якщо d(x_m, x_n) ≤ 1 при m, n ≥ p)."""
    return max([float(dist(seq[p], seq[i])) for i in range(p)] + [1.0])


# ── «дірка» в ℚ: метод Герона ────────────────────────────────────────────────


def heron(n: int, a: int = 2, x0: Fraction = Fraction(2)) -> list[Fraction]:
    """x_{k+1} = (x_k + a/x_k)/2 у точних раціональних числах."""
    xs = [Fraction(x0)]
    for _ in range(n):
        x = xs[-1]
        xs.append((x + Fraction(a) / x) / 2)
    return xs


def sqrt2_convergents(k: int) -> list[Fraction]:
    """Підхідні дроби √2 = [1; 2, 2, 2, …]: p/q з p_{k+1} = p_k + 2q_k, q_{k+1} = p_k + q_k."""
    p, q = 1, 1
    out = []
    for _ in range(k):
        out.append(Fraction(p, q))
        p, q = p + 2 * q, p + q
    return out


# ── ℝ з метрикою arctg: неповна, хоча еквівалентна звичайній ──────────────────


def arctan_dist(x: float, y: float) -> float:
    return abs(math.atan(x) - math.atan(y))


def arctan_cauchy_index(eps: float) -> int:
    """Найменше p ∈ ℕ, для якого |arctg m − arctg n| ≤ ε при m, n ≥ p: sup = π/2 − arctg p ≤ ε."""
    return math.ceil(1 / math.tan(eps) - 1e-12)


def arctan_ball(center: float, rho: float) -> tuple[float, float]:
    """Замкнена куля B(c, ρ) у (ℝ, d_arctg): інтервал [tg(θ−ρ), tg(θ+ρ)] з θ = arctg c (±∞, якщо виходить за ±π/2)."""
    theta = math.atan(center)
    lo = -math.inf if theta - rho <= -math.pi / 2 else math.tan(theta - rho)
    hi = math.inf if theta + rho >= math.pi / 2 else math.tan(theta + rho)
    return lo, hi


# ── C[0, 1] з нормою L¹ неповний ─────────────────────────────────────────────


def ramp(n: int, x: np.ndarray) -> np.ndarray:
    """f_n: 0 до 1/2 − 1/(2n), лінійно до 1 на 1/2 + 1/(2n), далі 1."""
    return np.clip(0.5 + n * (np.asarray(x, dtype=float) - 0.5), 0.0, 1.0)


def ramp_l1(n: int, m: int) -> float:
    """‖f_n − f_m‖₁ = |1/(4n) − 1/(4m)| (вкладені рампи, різниця — два трикутники)."""
    return abs(1 / (4 * n) - 1 / (4 * m))


def ramp_sup(n: int, m: int) -> float:
    """‖f_n − f_m‖_∞ = 1/2 − min(n, m)/(2 max(n, m)): не прямує до 0 при m = 2n."""
    lo, hi = min(n, m), max(n, m)
    return 0.5 - lo / (2 * hi)


def l1_numeric(f: np.ndarray, g: np.ndarray, x: np.ndarray) -> float:
    return float(np.trapezoid(np.abs(f - g), x))


# ── продовження рівномірно неперервного: 2^x з раціональних ─────────────────


def power_on_rationals(q: Fraction, base: float = 2.0) -> float:
    """2^{p/q} = 2^{⌊p/q⌋}·(2^r)^{1/q}, r = p mod q — корінь q-го степеня з 2^r (обчислюємо як 2^{r/q})."""
    k, r = divmod(q.numerator, q.denominator)
    return base**k * base ** (r / q.denominator)


def power_lipschitz(a: float, b: float, base: float = 2.0) -> float:
    """Константа Ліпшиця x ↦ base^x на [a, b] (через теорему про скінченні прирости): ln(base)·base^b."""
    return math.log(base) * base**b


def extension_by_limits(
    x: float, approximants: Sequence[Fraction], base: float = 2.0
) -> list[float]:
    return [power_on_rationals(q, base) for q in approximants]


def dyadics(level: int, a: float = 0.0, b: float = 2.0) -> list[Fraction]:
    k = 2**level
    lo, hi = math.ceil(a * k), math.floor(b * k)
    return [Fraction(i, k) for i in range(lo, hi + 1)]


# ── некомпактність кулі: «шатра» в C[0, 1], базис ℓ^p ───────────────────────


def tent(k: int, x: np.ndarray) -> np.ndarray:
    """Шатро висоти 1 з носієм [2^{−k−1}, 2^{−k}]: носії попарно не перетинаються, ‖φ_k‖_∞ = 1."""
    a, b = 2.0 ** (-k - 1), 2.0**-k
    c, h = (a + b) / 2, (b - a) / 2
    return np.clip(1 - np.abs(np.asarray(x, dtype=float) - c) / h, 0.0, 1.0)


def lp_basis_distance(p: float) -> float:
    """‖e_n − e_m‖_p = 2^{1/p} (p = ∞ → 1)."""
    return 1.0 if math.isinf(p) else 2.0 ** (1.0 / p)


def separated_in_cube(n: int, eps: float) -> int:
    """Скільки точок одиничної кулі (ℝⁿ, ‖·‖_∞) попарно на відстані ≥ ε: решітка з кроком ε дає ⌊2/ε⌋ + 1 на вісь."""
    return (math.floor(2 / eps + 1e-12) + 1) ** n
