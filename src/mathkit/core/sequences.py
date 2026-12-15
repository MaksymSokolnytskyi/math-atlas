"""Послідовності й границі (Шварц, гл. II §5): ε–n₀, подвійні послідовності («і» / «або»), границя
вздовж множини, секвенційні характеристики замикання й неперервності; застосування й задачі."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np
from scipy.special import sici

# ── ε–n₀ ──────────────────────────────────────────────────────────────────────


def tail_index(x: Sequence[float] | np.ndarray, limit: float, eps: float) -> int | None:
    """Найменше n₀ з |x_n − l| ≤ ε для всіх n ≥ n₀ (у межах масиву); None, якщо хвоста немає."""
    bad = np.flatnonzero(np.abs(np.asarray(x, dtype=float) - limit) > eps)
    if len(bad) == 0:
        return 0
    n0 = int(bad[-1]) + 1
    return n0 if n0 < len(x) else None


def compound(n):
    """(1 + 1/n)^n, точно для великих n через log1p."""
    n = np.asarray(n, dtype=float)
    return np.exp(n * np.log1p(1 / n))


def e_index(eps: float) -> int:
    """Найменше n₀ з e − (1 + 1/n)^n ≤ ε для всіх n ≥ n₀. Послідовність зростає, тож досить першого n."""
    lo, hi = 1, 1
    while math.e - float(compound(hi)) > eps:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if math.e - float(compound(mid)) <= eps:
            hi = mid
        else:
            lo = mid + 1
    return lo


def reorder(x: Sequence[float], perm: Sequence[int]) -> list[float]:
    """Виноска 1 с. 61: x_{p(n)} для бієкції p: ℕ → ℕ."""
    return [x[p] for p in perm]


# ── подвійні послідовності ─────────────────────────────────────────────────────

DOUBLE = {
    "1/(m+n)": lambda m, n: 1 / (m + n),
    "1/m+1/n": lambda m, n: 1 / m + 1 / n,
    "(-1)^m/n": lambda m, n: (-1.0) ** m / n,
    "m/(m+n)": lambda m, n: m / (m + n),
}


def _grid(f: Callable, size: int):
    m, n = np.meshgrid(np.arange(1, size + 1), np.arange(1, size + 1), indexing="ij")
    return f(m.astype(float), n.astype(float))


def double_index(f: Callable, limit: float, eps: float, mode: str, size: int = 400) -> int | None:
    """Найменше k (= m₀ = n₀) з |x_{m,n} − l| ≤ ε у зоні «m ≥ k і n ≥ k» (mode="and") чи «m ≥ k або
    n ≥ k» (mode="or") — у межах сітки size×size. Зона «або» — повна смуга, тож перевіряємо рядки й
    стовпці від 1. None, якщо такого k ≤ size/2 немає."""
    bad = np.abs(_grid(f, size) - limit) > eps
    for k in range(1, size // 2 + 1):
        i = k - 1
        zone = bad[i:, i:] if mode == "and" else np.r_[bad[i:, :].ravel(), bad[:, i:].ravel()]
        if not zone.any():
            return k
    return None


def iterated_limits(f: Callable, outer: int = 10**4, inner: int = 10**10) -> tuple[float, float]:
    """(lim_m lim_n, lim_n lim_m) чисельно: внутрішня змінна набагато більша за зовнішню (цілі, парні)."""
    return float(f(float(outer), float(inner))), float(f(float(inner), float(outer)))


# ── границя вздовж множини ────────────────────────────────────────────────────


def oscillation_near(f: Callable, a: float, points: np.ndarray, delta: float) -> float:
    """sup − inf значень f на точках множини A в (a − δ, a + δ). Границя вздовж A існує ⇔ → 0 при δ → 0."""
    pts = np.asarray(points, dtype=float)
    near = pts[np.abs(pts - a) < delta]
    if len(near) == 0:
        return 0.0
    v = np.array([f(x) for x in near])
    return float(v.max() - v.min())


def bump(x: float) -> float:
    return 1.0 if x == 0 else 0.0


# ── теорема 15: точки дотику через послідовності ─────────────────────────────


def witness_sequence(a: np.ndarray, sample: np.ndarray, n: int) -> np.ndarray:
    """x_k ∈ A ∩ B(a, 1/k), k = 1..n (з доведення теореми 15): з вибірки A беремо найближчу точку
    в кулі радіуса 1/k (вибірка має бути достатньо густою)."""
    a = np.asarray(a, dtype=float)
    d = np.linalg.norm(np.asarray(sample) - a, axis=-1)
    out = []
    for k in range(1, n + 1):
        idx = np.flatnonzero(d <= 1 / k)
        if len(idx) == 0:
            raise ValueError(f"вибірка не має точок у B(a, 1/{k})")
        out.append(
            sample[idx[np.argmax(d[idx])]]
        )  # найдальша з допустимих — щоб не стояти на місці
    return np.array(out)


def sin_hit(t: float, eps: float, start: int = 1, n_max: int = 10**7) -> int:
    """Найменше n ≥ start з |sin n − t| < ε (sin ℕ щільна в [−1, 1], бо π ірраціональне)."""
    for lo in range(start, n_max + 1, 10**5):
        n = np.arange(lo, min(lo + 10**5, n_max + 1))
        idx = np.flatnonzero(np.abs(np.sin(n) - t) < eps)
        if len(idx):
            return int(n[idx[0]])
    raise ValueError("не знайдено")


def sin_subsequence(t: float, k: int) -> list[int]:
    """Зростаюча n_1 < n_2 < … з |sin n_j − t| < 1/j (2^{−j} швидше збігається, але повільно шукати)."""
    out, start = [], 1
    for j in range(1, k + 1):
        n = sin_hit(t, 1 / (j * j), start)
        out.append(n)
        start = n + 1
    return out


# ── теорема 16: секвенційна неперервність ──────────────────────────────────────


def parabola_fn(x, y):
    """f(x, y) = x²y/(x⁴ + y²), f(0, 0) = 0: на кожній прямій через 0 → 0, на y = x² рівна 1/2."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    den = x**4 + y**2
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den == 0, 0.0, x**2 * y / np.where(den == 0, 1, den))


def angle_fn(x, y):
    """f(x, y) = 2xy/(x² + y²), f(0, 0) = 0: на прямій y = kx стала 2k/(1 + k²)."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    den = x**2 + y**2
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den == 0, 0.0, 2 * x * y / np.where(den == 0, 1, den))


# ── застосування ────────────────────────────────────────────────────────────────


def magnet(n_spins, h):
    """Іграшкова намагніченість m(N, h) = tanh(N h): lim_{h→0+} lim_N = 1, lim_N lim_{h→0} = 0."""
    return np.tanh(np.asarray(n_spins, dtype=float) * np.asarray(h, dtype=float))


def square_partial(x, n_terms: int):
    """Частинна сума Фур'є меандра sign(sin x): (4/π) Σ_{k=1}^{n} sin((2k−1)x)/(2k−1)."""
    x = np.asarray(x, dtype=float)
    k = np.arange(1, n_terms + 1)[:, None] * 2 - 1
    return 4 / np.pi * np.sum(np.sin(k * x.ravel()) / k, axis=0).reshape(x.shape)


def gibbs_limit() -> float:
    """lim S_N(π/(2N)) = (2/π) Si(π) ≈ 1.17898: діагональна послідовність не прямує до f(0+) = 1."""
    return float(2 / np.pi * sici(np.pi)[0])


def running_mean(samples: np.ndarray) -> np.ndarray:
    s = np.asarray(samples, dtype=float)
    return np.cumsum(s) / np.arange(1, len(s) + 1)
