"""Топологічний тип лінійної системи: числа m₋, m₊, функція Ляпунова, гомеоморфізм на стандартну систему, вуса сідла;
перехід через бар'єр із тертям, холодний кеш, плато навчання, підсилення в трубі."""

from __future__ import annotations

import math

import numpy as np
from scipy.linalg import eigh, schur, solve_continuous_lyapunov

# ── Індекси й вуса ────────────────────────────────────────────────────────────────────────


def indices(a: np.ndarray, tol: float = 1e-9) -> tuple[int, int]:
    """(m₋, m₊): скільки власних чисел ліворуч і праворуч від уявної осі."""
    re = np.linalg.eigvals(np.asarray(a, dtype=float)).real
    if np.any(np.abs(re) <= tol):
        raise ValueError("є власне число на уявній осі")
    return int(np.sum(re < 0)), int(np.sum(re > 0))


def whiskers(a: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Базиси вхідного й вихідного вусів (стовпці)."""
    a = np.asarray(a, dtype=float)
    _, z_in, k = schur(a, output="real", sort=lambda re, im=0.0: np.real(re) < 0)
    _, z_out, m = schur(a, output="real", sort=lambda re, im=0.0: np.real(re) > 0)
    return z_in[:, :k], z_out[:, :m]


# ── Функція Ляпунова ──────────────────────────────────────────────────────────────────────


def lyapunov_form(a: np.ndarray, rate: np.ndarray | None = None) -> np.ndarray:
    """P з AᵀP + PA = Q (типово Q = E): похідна форми xᵀPx уздовж поля Ax дорівнює xᵀQx."""
    a = np.asarray(a, dtype=float)
    q = np.eye(len(a)) if rate is None else np.asarray(rate, dtype=float)
    p = solve_continuous_lyapunov(a.T, q)
    return (p + p.T) / 2


def growth_bounds(a: np.ndarray, p: np.ndarray) -> tuple[float, float]:
    """α, β: αr² ≤ L_A r² ≤ βr² для r² = xᵀPx."""
    w = eigh(a.T @ p + p @ a, p, eigvals_only=True)
    return float(w[0]), float(w[-1])


def almost_eigenbasis(a: np.ndarray, eps: float) -> np.ndarray:
    """Комплексний базис (стовпці), у якому матриця трикутна з наддіагональними елементами, меншими за eps."""
    t, z = schur(np.asarray(a, dtype=complex), output="complex")
    top = np.abs(np.triu(t, 1)).max(initial=0.0)
    n = min(1.0, eps / (2 * top)) if top > 0 else 1.0
    return z * n ** np.arange(len(t))


def derivative_operator(a: np.ndarray) -> np.ndarray:
    """Матриця оператора L_A: P ↦ AᵀP + PA на симетричних матрицях."""
    n = len(a)
    pairs = [(i, j) for i in range(n) for j in range(i, n)]
    cols = []
    for i, j in pairs:
        p = np.zeros((n, n))
        p[i, j] = p[j, i] = 1
        d = a.T @ p + p @ a
        cols.append([d[k, m] for k, m in pairs])
    return np.array(cols).T


class Straightener:
    """Гомеоморфізм h потоку ẋ = Ax (Re λ > 0) на потік ẋ = x: сфера r² = 1 нерухома."""

    def __init__(self, a: np.ndarray, p: np.ndarray | None = None):
        self.a = np.asarray(a, dtype=float)
        self.p = lyapunov_form(self.a) if p is None else p
        self.w, self.v = np.linalg.eig(self.a)
        self.vi = np.linalg.inv(self.v)

    def flow(self, t, x):
        """e^{tA}x; x — стовпці, t — по одному числу на стовпець."""
        return np.real(
            self.v @ (np.exp(np.multiply.outer(self.w, np.asarray(t, dtype=float))) * (self.vi @ x))
        )

    def radius2(self, x):
        return np.einsum("i...,ij,j...->...", x, self.p, x)

    def split(self, x):
        """x = f^t x₀, x₀ на сфері: повертає (t, x₀). Ньютон для ln r²(f^{−s}x) = 0, утримуваний у вилці з леми 6."""
        x = np.asarray(x, dtype=float)
        start = np.log(self.radius2(x))
        ends = np.stack([start / g for g in growth_bounds(self.a, self.p)])
        lo, hi = ends.min(0) - 1e-9, ends.max(0) + 1e-9
        s = (lo + hi) / 2
        rate = self.a.T @ self.p + self.p @ self.a
        for _ in range(80):
            y = self.flow(-s, x)
            r2 = self.radius2(y)
            lo, hi = np.where(r2 > 1, s, lo), np.where(r2 > 1, hi, s)
            new = s + np.log(r2) * r2 / np.einsum("i...,ij,j...->...", y, rate, y)
            new = np.where((new > lo) & (new < hi), new, (lo + hi) / 2)
            done = np.max(np.abs(new - s)) < 1e-12
            s = new
            if done:
                break
        return s, self.flow(-s, x)

    def __call__(self, x):
        t, x0 = self.split(x)
        return np.exp(t) * x0


def map_type(m: np.ndarray, tol: float = 1e-9) -> tuple[int, int, int, int]:
    """Топологічний тип x ↦ Mx без |λ| = 1 і λ = 0: (стискальних, знак det на них, розтягувальних, знак det)."""
    w = np.linalg.eigvals(np.asarray(m, dtype=float))
    if np.any(np.abs(np.abs(w) - 1) <= tol) or np.any(np.abs(w) <= tol):
        raise ValueError("не гіперболічне")
    out = []
    for part in (w[np.abs(w) < 1], w[np.abs(w) > 1]):
        out += [len(part), int(np.sign(np.prod(part).real)) if len(part) else 1]
    return tuple(out)


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def barrier_rates(friction: float, steepness: float = 1.0) -> tuple[float, float]:
    """λ₋ < 0 < λ₊ рівняння q̈ = ω²q − γq̇ на вершині бар'єра."""
    root = math.hypot(friction / 2, steepness)
    return -friction / 2 - root, -friction / 2 + root


def kramers_factor(friction: float, steepness: float = 1.0) -> float:
    """У скільки разів тертя зменшує потік через бар'єр: λ₊/ω."""
    return barrier_rates(friction, steepness)[1] / steepness


CACHE = {"peak": 0.4, "warm": 0.02, "jam": 0.05, "timeout": 2.0, "keys": 100.0, "life": 900.0}


def served(q: np.ndarray, c: dict = CACHE) -> np.ndarray:
    """Скільки тисяч запитів за секунду встигає база при q тисячах одночасних: спершу більше, потім пробуксовка."""
    return c["peak"] * q / (c["warm"] + q + q * q / c["jam"])


def cache_field(load: float = 1.0, c: dict = CACHE):
    """(частка теплого кешу, ln q)."""

    def field(t, y):
        q = np.exp(y[1])
        s = served(q, c)
        return [s / c["keys"] - y[0] / c["life"], (load * (1 - y[0]) - s) / q - 1 / c["timeout"]]

    return field


def two_layer(w: np.ndarray) -> np.ndarray:
    """Градієнтний спуск для ½(w₁w₂ − 1)²."""
    e = w[0] * w[1] - 1
    return np.stack([-e * w[1], -e * w[0]])


def pipe(reynolds: float) -> np.ndarray:
    """Модель течії в трубі: обидва збурення гаснуть, але поздовжній вихор живить смуги швидкості."""
    return np.array([[-1 / reynolds, 1.0], [0.0, -2 / reynolds]])
