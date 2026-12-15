"""Компактність (Шварц, гл. II §7): скінченні підпокриття інтервалами, бісекція з доведення
теореми 18, число Лебега, ε-сітки й числа покриття, точки згущення, Больцано–Вейєрштрасс, верхня й
нижня границі; застосування (branch-and-bound, сітки параметрів)."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np

Interval = tuple[float, float]  # відкритий ]a, b[

# ── покриття відрізка ──────────────────────────────────────────────────────────


def gauge_cover(
    delta: Callable[[float], float], a: float, b: float, m: int = 2001
) -> list[Interval]:
    """Покриття [a, b] інтервалами ]t − δ(t), t + δ(t)[ по сітці точок t (δ > 0)."""
    ts = np.linspace(a, b, m)
    return [(float(t - delta(t)), float(t + delta(t))) for t in ts]


def greedy_subcover(cover: Sequence[Interval], a: float, b: float) -> list[Interval] | None:
    """Мінімальне скінченне підпокриття [a, b] відкритими інтервалами (жадібний вибір найдальшого
    правого кінця оптимальний). None, якщо покриття не покриває [a, b]."""
    x, out = a, []
    while True:
        cands = [iv for iv in cover if iv[0] < x < iv[1]]
        if not cands:
            return None
        best = max(cands, key=lambda iv: iv[1])
        out.append(best)
        if best[1] > b:
            return out
        x = best[
            1
        ]  # правий кінець не покритий best (інтервал відкритий) — далі покриваємо саме його


def lebesgue_number(cover: Sequence[Interval], a: float, b: float, m: int = 4001) -> float:
    """Число Лебега (лема 1): inf по x ∈ [a, b] від max по інтервалах відстані x до доповнення."""
    xs = np.linspace(a, b, m)
    ls = np.array([iv[0] for iv in cover])
    rs = np.array([iv[1] for iv in cover])
    depth = np.minimum(xs[:, None] - ls[None, :], rs[None, :] - xs[:, None]).max(axis=1)
    return float(depth.min())


def bisection_trap(
    bad: Callable[[float, float], bool], a: float, b: float, steps: int
) -> list[Interval]:
    """Доведення теореми 18: [a_n, b_n] — половина попереднього, що «погана» (не покривається
    скінченно). bad(lo, r) — предикат на відрізках. Повертає вкладені відрізки."""
    out = [(a, b)]
    for _ in range(steps):
        lo, r = out[-1]
        c = (lo + r) / 2
        out.append((lo, c) if bad(lo, c) else (c, r))
    return out


# ── ε-сітки (лема 2) ───────────────────────────────────────────────────────────


def greedy_net(points: np.ndarray, eps: float, ord=2) -> np.ndarray:
    """Жадібна ε-сітка (як у доведенні леми 2): беремо точку, не покриту кулями B₀(·, ε) вибраних."""
    pts = np.asarray(points, dtype=float)
    if pts.ndim == 1:
        pts = pts[:, None]
    uncovered = np.ones(len(pts), dtype=bool)
    centres = []
    while uncovered.any():
        c = pts[np.flatnonzero(uncovered)[0]]
        centres.append(c)
        d = (
            np.linalg.norm(pts - c, ord=ord, axis=1)
            if pts.shape[1] > 1
            else np.abs(pts[:, 0] - c[0])
        )
        uncovered &= d >= eps
    return np.array(centres)


def cube_covering_number(eps: float, d: int) -> int:
    """Мінімальна кількість sup-куль радіуса ε (кубів ребра 2ε), що покривають [0, 1]^d: ⌈1/(2ε)⌉^d."""
    return math.ceil(1 / (2 * eps) - 1e-12) ** d


def ball_net_bound(eps: float, d: int) -> float:
    """Об'ємна оцінка: N(ε) для одиничної кулі ℝ^d не більше (1 + 2/ε)^d."""
    return (1 + 2 / eps) ** d


# ── точки згущення, Больцано–Вейєрштрасс ─────────────────────────────────────


def cluster_points(
    x: Sequence[float], grid: np.ndarray, radius: float, tail: int, min_hits: int = 3
) -> list[float]:
    """Чисельні точки згущення: вузли сітки, біля яких (у радіусі) є ≥ min_hits членів хвоста x[tail:]."""
    t = np.asarray(x[tail:], dtype=float)
    return [float(g) for g in grid if np.sum(np.abs(t - g) < radius) >= min_hits]


def subsequence_to(x: Sequence[float], a: float) -> list[int]:
    """Доведення теореми 24: p_k — перший номер після p_{k−1} з |x_p − a| < 1/k (поки вистачає членів)."""
    out, start = [], 0
    k = 1
    arr = np.asarray(x, dtype=float)
    while True:
        idx = np.flatnonzero(np.abs(arr[start:] - a) < 1 / k)
        if len(idx) == 0:
            return out
        p = start + int(idx[0])
        out.append(p)
        start, k = p + 1, k + 1


def bw_bisection(
    x: Sequence[float], lo: float, hi: float, steps: int
) -> tuple[list[Interval], list[int]]:
    """Больцано–Вейєрштрасс бісекцією: на кожному кроці лишаємо половину, де більше членів хвоста, і
    беремо в ній наступний номер. Повертає відрізки й номери підпослідовності."""
    arr = np.asarray(x, dtype=float)
    boxes, idx = [(lo, hi)], []
    last = -1
    for _ in range(steps):
        lo, r = boxes[-1]
        c = (lo + r) / 2
        tail = arr[last + 1 :]
        left = np.sum((tail >= lo) & (tail <= c))
        right = np.sum((tail > c) & (tail <= r))
        lo, r = (lo, c) if left >= right else (c, r)
        boxes.append((lo, r))
        hits = np.flatnonzero((arr[last + 1 :] >= lo) & (arr[last + 1 :] <= r))
        if len(hits) == 0:
            break
        last = last + 1 + int(hits[0])
        idx.append(last)
    return boxes, idx


def limsup_liminf(x: Sequence[float], tail: int) -> tuple[float, float]:
    """Чисельно: sup і inf хвоста x[tail:] (наближення до lim sup і lim inf)."""
    t = np.asarray(x[tail:], dtype=float)
    return float(t.max()), float(t.min())


def tail_sups(x: Sequence[float]) -> np.ndarray:
    """s_n = sup_{k ≥ n} x_k (спадає до lim sup)."""
    a = np.asarray(x, dtype=float)
    return np.maximum.accumulate(a[::-1])[::-1]


def tail_infs(x: Sequence[float]) -> np.ndarray:
    a = np.asarray(x, dtype=float)
    return np.minimum.accumulate(a[::-1])[::-1]


def interleaved(n: int) -> np.ndarray:
    """Зауваження до теореми 27: 1, 1, 2, 1/2, 3, 1/3, … — єдина точка згущення в ℝ (нуль), але не збігається."""
    k = np.arange(1, n // 2 + 1, dtype=float)
    return np.ravel(np.c_[k, 1 / k])


# ── теорема 23: константи норм через компактність сфери ──────────────────────


def cube_sphere_extrema(
    norm: Callable[[np.ndarray], np.ndarray], n: int = 2, m: int = 4001
) -> tuple[float, float]:
    """min і max норми N на «сфері» |x|_∞ = 1 у ℝ² (чисельно по периметру квадрата)."""
    if n != 2:
        raise NotImplementedError
    t = np.linspace(-1, 1, m)
    one = np.ones_like(t)
    pts = np.concatenate([np.c_[one, t], np.c_[-one, t], np.c_[t, one], np.c_[t, -one]])
    v = norm(pts)
    return float(v.min()), float(v.max())


def problem_norm(x: np.ndarray) -> np.ndarray:
    """N(x) = |x₁| + 2|x₂| + |x₁ − x₂| — норма на ℝ² для задачі 5."""
    x = np.atleast_2d(x)
    return np.abs(x[:, 0]) + 2 * np.abs(x[:, 1]) + np.abs(x[:, 0] - x[:, 1])


# ── застосування ────────────────────────────────────────────────────────────────


def branch_and_bound(
    f: Callable[[float], float], lip: float, a: float, b: float, tol: float
) -> tuple[float, float, int]:
    """Глобальний мінімум f на [a, b] з ліпшицевою константою lip: бісекція як у теоремі 18,
    відкидаємо відрізки з нижньою межею f(c) − lip·(r − lo)/2 > найкращого. Повертає (x*, f*, кількість
    оброблених відрізків)."""
    best_x = (a + b) / 2
    best = f(best_x)
    stack = [(a, b)]
    count = 0
    while stack:
        lo, r = stack.pop()
        count += 1
        c = (lo + r) / 2
        fc = f(c)
        if fc < best:
            best, best_x = fc, c
        if fc - lip * (r - lo) / 2 > best - tol:
            continue
        stack += [(lo, c), (c, r)]
    return best_x, best, count


def rotation_orbit(alpha: float, n: int) -> np.ndarray:
    """x_k = kα mod 1: для ірраціонального α кожна точка [0, 1] — точка згущення."""
    return np.mod(alpha * np.arange(n), 1.0)
