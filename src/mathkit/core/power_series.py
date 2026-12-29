"""Степеневі ряди в комплексній площині (Шабат, §5): часткові суми, порядок нуля, наближення многочленами за Рунге,
метод рядів Тейлора для задачі двох тіл, ланцюжки на ґратці, найменший залишок, слова з обмеженими серіями."""

from __future__ import annotations

import math

import numpy as np

# ── ряди ────────────────────────────────────────────────────────────────────────────────────


def partial_sums(coefficients, z: complex) -> np.ndarray:
    """Часткові суми Σ cₙ zⁿ — ланцюжок точок на площині."""
    c = np.asarray(coefficients, dtype=complex)
    return np.cumsum(c * complex(z) ** np.arange(len(c)))


def zero_order(f, a: complex, r: float = 0.1, points: int = 256) -> int:
    """Порядок нуля: скільки разів f обходить нуль, поки z обходить a по колу радіуса r."""
    w = f(a + r * np.exp(2j * np.pi * np.arange(points + 1) / points))
    return round(np.angle(w[1:] / w[:-1]).sum() / (2 * np.pi))


# ── наближення многочленами ─────────────────────────────────────────────────────────────────


class Fit:
    """Найкраще (за найменшими квадратами) наближення значень на точках z многочленом степеня n.

    Базис — многочлени, ортогональні на самих точках (процес Арнольді): степені z^k тут майже лінійно залежні.
    """

    def __init__(self, z, values, degree: int):
        z = np.asarray(z, dtype=complex)
        size = math.sqrt(len(z))
        basis = [np.ones(len(z), dtype=complex)]
        self.h = np.zeros((degree + 1, degree), dtype=complex)
        for k in range(degree):
            v = z * basis[k]
            for _ in range(2):
                for j, q in enumerate(basis):
                    s = np.vdot(q, v) / len(z)
                    self.h[j, k] += s
                    v = v - s * q
            self.h[k + 1, k] = np.linalg.norm(v) / size
            basis.append(v / self.h[k + 1, k])
        self.c = np.array([np.vdot(q, values) / len(z) for q in basis])
        self.error = float(np.abs(self.c @ np.array(basis) - values).max())

    def __call__(self, z) -> np.ndarray:
        z = np.asarray(z, dtype=complex)
        basis = [np.ones_like(z)]
        for k in range(len(self.c) - 1):
            v = z * basis[k] - sum(self.h[j, k] * basis[j] for j in range(k + 1))
            basis.append(v / self.h[k + 1, k])
        return sum(c * q for c, q in zip(self.c, basis, strict=True))


def residuals(spectrum, steps: int) -> np.ndarray:
    """Відносні залишки GMRES для нормальної матриці з такими власними числами й рівномірного b:
    min ‖p(A)b‖/‖b‖ за многочленами степеня ≤ k з p(0) = 1."""
    z = np.asarray(spectrum, dtype=complex)
    q = [np.ones(len(z), dtype=complex) / math.sqrt(len(z))]
    h = np.zeros((steps + 1, steps), dtype=complex)
    out = [1.0]
    for k in range(steps):
        v = z * q[k]
        for _ in range(2):
            for j, u in enumerate(q):
                s = np.vdot(u, v)
                h[j, k] += s
                v = v - s * u
        h[k + 1, k] = np.linalg.norm(v)
        e = np.zeros(k + 2, dtype=complex)
        e[0] = 1
        y = np.linalg.lstsq(h[: k + 2, : k + 1], e, rcond=None)[0]
        out.append(float(np.linalg.norm(e - h[: k + 2, : k + 1] @ y)))
        if abs(h[k + 1, k]) < 1e-13:
            break
        q.append(v / h[k + 1, k])
    return np.array(out)


# ── метод рядів Тейлора для задачі двох тіл ─────────────────────────────────────────────────


def kepler_series(position: complex, velocity: complex, order: int) -> np.ndarray:
    """Коефіцієнти Тейлора за часом для z̈ = −z/|z|³ (z = x + iy, час дійсний)."""
    z = np.zeros(order + 1, dtype=complex)
    z[0], z[1] = position, velocity
    u, w = np.zeros(order + 1), np.zeros(order + 1)  # u = |z|², w = u^{−3/2}
    for n in range(order - 1):
        u[n] = (z[: n + 1] * np.conj(z[n::-1])).sum().real
        if n == 0:
            w[0] = u[0] ** -1.5
        else:
            j = np.arange(1, n + 1)
            w[n] = ((-1.5 * j - (n - j)) * u[1 : n + 1] * w[n - 1 :: -1]).sum() / (n * u[0])
        z[n + 2] = -(z[: n + 1] * w[n::-1]).sum() / ((n + 1) * (n + 2))
    return z


def series_radius(coefficients) -> float:
    """Радіус збіжності за Коші — Адамаром з двох останніх коефіцієнтів."""
    c = np.abs(coefficients)
    n = len(c) - 1
    return float(min(c[n] ** (-1 / n), c[n - 1] ** (-1 / (n - 1))))


def kepler_orbit(e: float, order: int = 20, shrink: float = math.e**2):
    """Один оберт від перигелію (a = GM = 1): моменти, положення, швидкості, радіуси рядів."""
    t, z, v = 0.0, complex(1 - e), 1j * math.sqrt((1 + e) / (1 - e))
    rows = []
    while True:
        c = kepler_series(z, v, order)
        r = series_radius(c)
        rows.append((t, z, v, r))
        if t >= 2 * math.pi:
            return tuple(np.array(x) for x in zip(*rows, strict=True))
        h = min(r / shrink, 2 * math.pi - t)
        n = np.arange(order + 1)
        z, v = complex((c * h**n).sum()), complex((n[1:] * c[1:] * h ** (n[1:] - 1)).sum())
        t = 2 * math.pi if h < r / shrink else t + h


def kepler_singularity(e: float) -> float:
    """Уявна частина моменту, коли |z|² = 0: arch(1/e) − √(1 − e²)."""
    return math.acosh(1 / e) - math.sqrt(1 - e * e)


# ── ланцюжки без самоперетинів ──────────────────────────────────────────────────────────────

# OEIS A001411: кількість ланцюжків із n ланок на квадратній ґратці, n = 0, 1, …
WALKS = (
    1,
    4,
    12,
    36,
    100,
    284,
    780,
    2172,
    5916,
    16268,
    44100,
    120292,
    324932,
    881500,
    2374444,
    6416596,
    17245332,
)
WALKS += (46466676, 124658732, 335116620, 897697164)


def count_walks(n: int) -> int:
    """Кількість шляхів без самоперетинів із n ланок (перебором; перша ланка — праворуч, далі ×4)."""
    if n == 0:
        return 1
    used = {0, 1}

    def go(p: int, left: int) -> int:
        total = 0
        for d in (1, -1, 1000, -1000):
            q = p + d
            if q not in used:
                if left == 1:
                    total += 1
                else:
                    used.add(q)
                    total += go(q, left - 1)
                    used.discard(q)
        return total

    return 4 * (go(1, n - 1) if n > 1 else 1)


def growth(counts) -> tuple[np.ndarray, np.ndarray]:
    """Оцінки (μ, γ) з cₙ ≈ A μⁿ n^{γ−1}: відношення через одного, r = cₙ/cₙ₋₂ ≈ μ²(1 + 2(γ−1)/n)."""
    c = np.array(counts, dtype=float)
    n = np.arange(2, len(c))
    r = c[2:] / c[:-2]
    m = n[2:] - 1  # середина між n − 2 та n
    slope = (r[2:] - r[:-2]) / (1 / (n[2:] - 1) - 1 / (n[2:] - 3))
    square = r[2:] - slope / m
    return np.sqrt(square), 1 + slope / square / 2


# ── слова з обмеженими серіями ──────────────────────────────────────────────────────────────


def run_words(low: int, high: int, n: int) -> int:
    """Скільки є бітових слів довжини n, де між сусідніми одиницями від low до high нулів, а на краях ≤ high."""
    ways = [0] * (n + 1)  # ways[m]: слова довжини m, що закінчуються одиницею
    for m in range(1, n + 1):
        ways[m] = (m - 1 <= high) + sum(ways[m - j] for j in range(low + 1, high + 2) if m - j >= 1)
    return sum(ways[m] for m in range(1, n + 1) if n - m <= high) + (n <= high)


def run_radius(low: int, high: int) -> float:
    """Радіус збіжності твірної функції: корінь Σ_{j=low+1}^{high+1} z^j = 1 на (0, 1)."""
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        if sum(m**j for j in range(low + 1, high + 2)) < 1:
            a = m
        else:
            b = m
    return a
