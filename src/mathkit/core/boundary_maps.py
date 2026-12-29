"""Конформні відображення на межі: еліптичний інтеграл, еліптичний синус, модулярна функція, опір пластинок, світ у квадраті."""

from __future__ import annotations

import math

import numpy as np
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.special import ellipj, elliprf


def twist(r, phi) -> np.ndarray:
    """Гомеоморфізм круга, що не продовжується на межу: ψ = φ + r/(1−r)."""
    r = np.asarray(r, dtype=float)
    return r * np.exp(1j * (np.asarray(phi) + r / (1 - r)))


# ── півплощина → прямокутник і назад ─────────────────────────────────────────────────────────


def elliptic_integral(z, k: float) -> np.ndarray:
    """F(z, k) у верхній півплощині (разом із дійсною віссю): прямокутник з вершинами ±K, ±K + iK'."""
    z = np.asarray(z, dtype=complex)
    q = z * z
    # зсув від розрізу: у першій чверті Im z² ≥ 0, у другій — навпаки
    side = np.where(z.real >= 0, -1e-300j, 1e-300j)
    return z * elliprf(1 - q + side, 1 - k * k * q + side, 1 + 0j)


def jacobi(z, m: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """sn, cn, dn комплексного аргументу, 0 < m = k² < 1."""
    z = np.asarray(z, dtype=complex)
    s, c, d, _ = ellipj(z.real, m)
    s1, c1, d1, _ = ellipj(z.imag, 1 - m)
    q = c1**2 + m * s**2 * s1**2
    return (
        (s * d1 + 1j * c * d * s1 * c1) / q,
        (c * c1 - 1j * s * d * s1 * d1) / q,
        (d * c1 * d1 - 1j * m * s * c * s1) / q,
    )


# ── модулярна функція ────────────────────────────────────────────────────────────────────────


def cayley(z) -> np.ndarray:
    """Круг → верхня півплощина: вершини 1, e^{2πi/3}, e^{4πi/3} переходять в ∞, 0, 1."""
    z = np.asarray(z, dtype=complex)
    w = np.exp(2j * np.pi / 3)
    v = w.conjugate()
    return (z - w) / (z - 1) * (v - 1) / (v - w)


def modular(tau) -> np.ndarray:
    """λ(τ) = θ₂⁴/θ₃⁴; зводимо τ до |Re τ| ≤ 1/2, |τ| ≥ 1 діями τ+1 і −1/τ."""
    tau = np.atleast_1d(np.asarray(tau, dtype=complex)).copy()
    # поточне λ(вихідне τ) = (a λ + b)/(c λ + d) від λ(зведене τ)
    a, b, c, d = (np.full(tau.shape, v, dtype=float) for v in (1, 0, 0, 1))
    for _ in range(200):
        n = np.round(tau.real)
        tau -= n
        odd = n % 2 != 0
        # λ(τ+1) = λ/(λ−1)
        a, b, c, d = (
            np.where(odd, a + b, a),
            np.where(odd, -b, b),
            np.where(odd, c + d, c),
            np.where(odd, -d, d),
        )
        flip = np.abs(tau) < 1 - 1e-12
        if not flip.any():
            break
        tau = np.where(flip, -1 / np.where(flip, tau, 1), tau)
        # λ(−1/τ) = 1 − λ
        a, b, c, d = (
            np.where(flip, -a, a),
            np.where(flip, a + b, b),
            np.where(flip, -c, c),
            np.where(flip, c + d, d),
        )
    q = np.exp(1j * np.pi * tau)
    n = np.arange(8)
    two = 2 * np.exp(0.25j * np.pi * tau) * (q[..., None] ** (n * (n + 1))).sum(-1)
    three = 1 + 2 * (q[..., None] ** (n[1:] ** 2)).sum(-1)
    base = (two / three) ** 4
    return (a * base + b) / (c * base + d)


def modular_inverse(w) -> np.ndarray:
    """Головна вітка λ⁻¹(w) = iK(1−w)/K(w)."""
    w = np.asarray(w, dtype=complex)
    return 1j * elliprf(0j, w, 1 + 0j) / elliprf(0j, 1 - w, 1 + 0j)


# ── пластинка з контактами ───────────────────────────────────────────────────────────────────


def disc_resistance(a: complex, b: complex, c: complex, d: complex) -> tuple[float, float]:
    """Круг опору 1 Ом на квадрат, контакти a, b, c, d по колу: R(ab, cd) і R(bc, da)."""
    x = abs((a - d) * (b - c)) / abs((a - c) * (b - d))
    return -math.log(1 - x) / math.pi, -math.log(x) / math.pi


def sheet_resistance(first: float, second: float) -> float:
    """Поверхневий опір за двома вимірами: exp(−πR₁/R) + exp(−πR₂/R) = 1."""
    s = first + second
    f = lambda q: math.exp(-math.pi * first / q) + math.exp(-math.pi * second / q) - 1  # noqa: E731
    return brentq(f, 1e-3 * s, 100 * s)


class Sheet:
    """Провідна пластинка на сітці: вузли — клітинки, сусідні з'єднано опором 1 Ом (поверхневий опір 1 Ом)."""

    def __init__(self, mask: np.ndarray):
        self.mask = mask
        self.index = np.full(mask.shape, -1)
        self.index[mask] = np.arange(mask.sum())
        rows, cols = [], []
        for first, second in (
            (self.index[1:], self.index[:-1]),
            (self.index[:, 1:], self.index[:, :-1]),
        ):
            ok = (first >= 0) & (second >= 0)
            rows.append(first[ok])
            cols.append(second[ok])
        i, j = np.concatenate(rows), np.concatenate(cols)
        n = int(mask.sum())
        one = np.ones(len(i))
        links = coo_matrix((np.r_[one, one], (np.r_[i, j], np.r_[j, i])), shape=(n, n)).tocsr()
        lap = -links
        lap.setdiag(np.asarray(links.sum(1)).ravel())
        self.lap = lap.tocsc()
        self.solve = splu(self.lap[1:, 1:].tocsc()).solve  # потенціал вузла 0 — нуль

    def potential(self, source: np.ndarray, sink: np.ndarray) -> np.ndarray:
        """Одиничний струм рівномірно входить у вузли source і виходить із sink."""
        rhs = np.zeros(self.lap.shape[0])
        rhs[source] += 1 / len(source)
        rhs[sink] -= 1 / len(sink)
        return np.r_[0.0, self.solve(rhs[1:])]


CORNER = 1 - 2 * math.log(2) / math.pi
"""Скільки квадратів додає прямий кут доріжки."""


def corner_squares(width: int, arm: int) -> float:
    """Те саме чисельно: доріжка Г завширшки width клітинок, плечі по arm ширин."""
    n = width * (arm + 1)
    mask = np.zeros((n, n), dtype=bool)
    mask[:width] = True
    mask[:, :width] = True
    s = Sheet(mask)
    ends = s.index[:width, -1], s.index[-1, :width]
    u = s.potential(*ends)
    return u[ends[0]].mean() - u[ends[1]].mean() - 2 * arm + 1 / width


# ── світ у квадраті ──────────────────────────────────────────────────────────────────────────

SIDE = float(math.gamma(0.25) ** 2 / (4 * math.sqrt(math.pi)))
"""Сторона квадрата, на який ∫dt/√(1+t⁴) відображає одиничний круг: K(1/√2) = 1,854."""


def disc_to_square(z) -> np.ndarray:
    """∫₀ᶻ dt/√(1+t⁴), |z| ≤ 1: круг → квадрат, вершини — образи точок e^{iπ/4 + iπn/2}."""
    z = np.asarray(z, dtype=complex)
    return z * elliprf(1 + 0j, 1 - 1j * z * z, 1 + 1j * z * z)


def square_to_sphere(w) -> np.ndarray:
    """Обернене, продовжене за принципом симетрії на всю площину: двоперіодична мероморфна функція."""
    turn = np.exp(1j * np.pi / 4)
    s, _, d = jacobi(math.sqrt(2) * turn * np.asarray(w, dtype=complex), 0.5)
    return s / (math.sqrt(2) * d) / turn


def places(z) -> tuple[np.ndarray, np.ndarray]:
    """Широта й довгота (у градусах) точки сфери зі стереографічною координатою z, полюс — z = 0."""
    z = np.asarray(z, dtype=complex)
    return 90 - 2 * np.degrees(np.arctan(np.abs(z))), np.degrees(np.angle(z))


def stereographic(lat, lon) -> np.ndarray:
    """Обернене до places."""
    return np.tan(np.radians(90 - np.asarray(lat)) / 2) * np.exp(1j * np.radians(lon))


# ── шестірні ────────────────────────────────────────────────────────────────────────────────


def farey_walk(x: float, depth: int) -> list[tuple[int, int]]:
    """Медіанти, через які спускається до x шлях у розбитті Фарея (дріб p/q)."""
    a, b, c, d = 0, 1, 1, 0
    out = []
    for _ in range(depth):
        p, q = a + c, b + d
        out.append((p, q))
        if p == x * q:
            break
        if x * q > p:
            a, b = p, q
        else:
            c, d = p, q
    return out


def gear_train(x: float, lo: int, hi: int) -> tuple[float, tuple[int, int, int, int]]:
    """Найкраще наближення x відношенням (a·b)/(c·d) чисел зубців між lo і hi."""
    teeth = np.arange(lo, hi + 1)
    i, j = np.triu_indices(len(teeth))
    pair = teeth[i] * teeth[j]
    order = np.argsort(pair)
    pair, i, j = pair[order], i[order], j[order]
    want = x * pair
    at = np.clip(np.searchsorted(pair, want), 1, len(pair) - 1)
    best = min(
        (abs(pair[k] / pair[n] - x), int(k), n)
        for n in range(len(pair))
        for k in (at[n] - 1, at[n])
    )
    err, k, n = best
    return float(err), (int(teeth[i[k]]), int(teeth[j[k]]), int(teeth[i[n]]), int(teeth[j[n]]))
