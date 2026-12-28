"""Кратні власні числа: жорданові клітки рівняння n-го порядку, рекурентні послідовності, малі коливання,
криві Лісажу й многочлени Чебишова; молекула CO₂, флатер, різницеве стиснення, прискорений спуск."""

from __future__ import annotations

import math

import numpy as np

# ── Одне рівняння й рекурентні послідовності ─────────────────────────────────────────────


def companion(coeffs) -> np.ndarray:
    """Матриця (5) рівняння x⁽ⁿ⁾ = a₁x⁽ⁿ⁻¹⁾ + … + aₙx."""
    a = np.asarray(coeffs)
    m = np.diag(np.ones(len(a) - 1, dtype=a.dtype), 1)
    m[-1] = a[::-1]
    return m


def from_roots(roots) -> np.ndarray:
    """Коефіцієнти a₁, …, aₙ, для яких корені характеристичного рівняння — roots."""
    return -np.poly(roots)[1:]


def block_sizes(a: np.ndarray, lam: complex, tol: float = 1e-7) -> list[int]:
    """Розміри жорданових кліток числа lam (за рангами степенів A − λE), спадно."""
    n = len(a)
    b = a - lam * np.eye(n)
    ranks, p = [n], np.eye(n)
    for _ in range(n + 1):
        p = p @ b
        ranks.append(int(np.linalg.matrix_rank(p, tol=tol)))
    at_least = [ranks[k] - ranks[k + 1] for k in range(n + 1)]
    return sorted(
        (k + 1 for k in range(n) for _ in range(at_least[k] - at_least[k + 1])), reverse=True
    )


def recurrent(coeffs, start, count: int) -> list:
    """x_n = a₁x_{n−1} + … + a_k x_{n−k}; точна арифметика для цілих."""
    x = list(start)
    while len(x) < count:
        x.append(sum(a * x[-1 - j] for j, a in enumerate(coeffs)))
    return x[:count]


def quasi_sequence(roots, orders, coeffs, n: np.ndarray) -> np.ndarray:
    """Σ λᵢⁿ·pᵢ(n), степінь pᵢ менший за orders[i]."""
    n = np.asarray(n)
    out, i = np.zeros(n.shape, dtype=complex), 0
    for lam, order in zip(roots, orders, strict=True):
        for k in range(order):
            out = out + coeffs[i] * n**k * np.power(complex(lam), n)
            i += 1
    return out


def sqrt2_convergents(count: int) -> list[tuple[int, int]]:
    x = recurrent([2, 1], [0, 1], count + 2)
    return [(x[k + 1] - x[k], x[k]) for k in range(1, count + 1)]


# ── Малі коливання ───────────────────────────────────────────────────────────────────────


def normal_modes(stiffness, masses=None) -> tuple[np.ndarray, np.ndarray]:
    """(ω², коливання у стовпцях) рівняння Mẍ = −Kx; K симетрична, маси додатні."""
    k = np.asarray(stiffness, dtype=float)
    r = np.sqrt(np.ones(len(k)) if masses is None else np.asarray(masses, dtype=float))
    w, v = np.linalg.eigh(k / np.outer(r, r))
    return w, v / r[:, None]


def lissajous(w1: float, w2: float, shift: float, t: np.ndarray) -> np.ndarray:
    return np.stack([np.cos(w1 * t), np.cos(w2 * t + shift)])


def chebyshev(n: int, x) -> np.ndarray:
    """T_n(x) за рекурентним правилом T_{n+1} = 2xT_n − T_{n−1}."""
    x = np.asarray(x, dtype=float)
    a, b = np.ones_like(x), x
    if n == 0:
        return a
    for _ in range(n - 1):
        a, b = b, 2 * x * b - a
    return b


# ── Задачі ───────────────────────────────────────────────────────────────────────────────


def co2(stretch: float = 1.0, bend: float = 0.08, carbon: float = 12.0, oxygen: float = 16.0):
    """(ω², коливання) молекули O–C–O: 9 координат (x₁, x₂, x₃, y₁, …, z₃), вісь молекули — x."""
    line = np.array([[1, -1, 0], [-1, 2, -1], [0, -1, 1]], dtype=float) * stretch
    fold = np.outer([1, -2, 1], [1, -2, 1]).astype(float) * bend
    k = np.zeros((9, 9))
    k[:3, :3] = line
    k[3:6, 3:6] = k[6:, 6:] = fold
    return normal_modes(k, np.tile([oxygen, carbon, oxygen], 3))


def isotope_shift(line: float = 2349.0, carbon: float = 13.0) -> float:
    """Куди пересунеться антисиметрична лінія ¹²CO₂, якщо замінити вуглець."""

    def f(m: float) -> float:
        return math.sqrt(1 / 16 + 2 / m)

    return line * f(carbon) / f(12.0)


def wing(
    q: float,
    offset: float = 0.2,
    inertia: float = 0.25,
    plunge: float = 1.0,
    twist: float = 4.0,
    arm: float = 0.1,
):
    """(M, K) крила: вертикальний зсув і закручування; q — швидкісний напір, offset — зсув центра мас назад."""
    m = np.array([[1.0, offset], [offset, inertia]])
    k = np.array([[plunge, q], [0.0, inertia * twist - q * arm]])
    return m, k


def wing_squares(q: float, **kw) -> np.ndarray:
    """Два числа ω² (комплексні, коли крило флатерує)."""
    m, k = wing(q, **kw)
    return np.sort_complex(np.linalg.eigvals(np.linalg.solve(m, k)).astype(complex))


def flutter_speed(top: float = 9.0, **kw) -> float:
    """Найменший напір q, за якого частоти зливаються й розходяться в комплексну пару (inf, якщо немає)."""
    grid = np.linspace(0, top, 4001)
    bad = [np.abs(wing_squares(q, **kw).imag).max() > 1e-6 for q in grid]
    if not any(bad):
        return math.inf
    j = int(np.argmax(bad))
    lo, hi = grid[j - 1], grid[j]
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if np.abs(wing_squares(mid, **kw).imag).max() > 1e-9 else (mid, hi)
    return (lo + hi) / 2


def residual(x: np.ndarray, order: int) -> np.ndarray:
    """order-та різниця: (S − 1)^order x."""
    return np.diff(np.asarray(x), n=order)


def code_bits(r: np.ndarray) -> float:
    """Середня довжина коду цілих: 1 біт для нуля, інакше 2⌈log₂(|r| + 1)⌉ + 2 (самообмежений код)."""
    a = np.abs(np.asarray(r)).astype(float)
    return float(np.mean(np.where(a == 0, 1.0, 2 * np.ceil(np.log2(a + 1)) + 2)))


def descent(eigenvalues: np.ndarray, start: np.ndarray, count: int, how: str) -> np.ndarray:
    """|похибка| після 0, …, count кроків у власних координатах: how = "gradient" | "chebyshev"."""
    lam = np.asarray(eigenvalues, dtype=float)
    lo, hi = lam.min(), lam.max()
    e = np.asarray(start, dtype=float)
    out = [float(np.linalg.norm(e))]
    if how == "gradient":
        for _ in range(count):
            e = e * (1 - 2 * lam / (lo + hi))
            out.append(float(np.linalg.norm(e)))
        return np.array(out)
    x0 = (hi + lo) / (hi - lo)
    x = (hi + lo - 2 * lam) / (hi - lo)
    a, b, ta, tb = e, e * x / x0, 1.0, x0
    out.append(float(np.linalg.norm(b)))
    for _ in range(count - 1):
        tc = 2 * x0 * tb - ta
        a, b = b, (2 * x * tb * b - ta * a) / tc
        ta, tb = tb, tc
        out.append(float(np.linalg.norm(b)))
    return np.array(out)
