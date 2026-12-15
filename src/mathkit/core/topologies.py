"""Топологічні простори (Шварц, гл. II §4): скінченні топології перебором, аксіоми відокремлюваності,
еквівалентні метрики й норми, топологія розширеної прямої."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Iterable

import numpy as np

Topology = frozenset  # frozenset[frozenset[int]]


# ── скінченні топології ─────────────────────────────────────────────────────


def is_topology(opens: Iterable[frozenset], n: int) -> bool:
    """Аксіоми a)–c) с. 44: ∅ і E відкриті, перетини й об'єднання (на скінченній множині досить пар)."""
    t = set(opens)
    full = frozenset(range(n))
    if frozenset() not in t or full not in t:
        return False
    return all(a & b in t and a | b in t for a in t for b in t)


def all_topologies(n: int) -> list[Topology]:
    """Усі топології на {0, …, n−1}. Перебираємо сім'ї, що містять ∅ і E; для n ≤ 4 це швидко,
    бо будуємо поступово: додаємо множини, зберігаючи замкненість (через замикання сім'ї)."""
    full = frozenset(range(n))
    subsets = [frozenset(c) for r in range(1, n) for c in itertools.combinations(range(n), r)]
    seen: set[Topology] = set()
    start = frozenset({frozenset(), full})
    stack = [start]
    seen.add(start)
    while stack:
        t = stack.pop()
        for s in subsets:
            if s in t:
                continue
            u = _close(t | {s})
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return sorted(seen, key=lambda t: (len(t), sorted(sorted(x) for x in t)))


def _close(fam: Iterable[frozenset]) -> Topology:
    t = set(fam)
    changed = True
    while changed:
        changed = False
        for a, b in itertools.combinations(list(t), 2):
            for c in (a & b, a | b):
                if c not in t:
                    t.add(c)
                    changed = True
    return frozenset(t)


def minimal_open(t: Topology, x: int) -> frozenset:
    """Найменша відкрита множина, що містить x (на скінченній множині існує — перетин усіх)."""
    out = None
    for u in t:
        if x in u:
            out = u if out is None else out & u
    return out


def is_t0(t: Topology, n: int) -> bool:
    """Колмогоров: для x ≠ y є відкрита множина, що містить рівно одну з них."""
    return all(
        minimal_open(t, x) != minimal_open(t, y) for x, y in itertools.combinations(range(n), 2)
    )


def is_t1(t: Topology, n: int) -> bool:
    """Точки замкнені."""
    full = frozenset(range(n))
    return all(full - {x} in t for x in range(n))


def is_hausdorff(t: Topology, n: int) -> bool:
    """Аксіома d) Шварца (T₂)."""
    for x, y in itertools.combinations(range(n), 2):
        if not any(x in u and y in v and not (u & v) for u in t for v in t):
            return False
    return True


def specialization(t: Topology, n: int) -> set[tuple[int, int]]:
    """Пари (x, y) з U_x ⊂ U_y (мінімальні відкриті), тобто y ∈ closure{x}: передпорядок спеціалізації."""
    return {(x, y) for x in range(n) for y in range(n) if minimal_open(t, x) <= minimal_open(t, y)}


def homeomorphic(t1: Topology, t2: Topology, n: int) -> bool:
    if len(t1) != len(t2):
        return False
    for perm in itertools.permutations(range(n)):
        if frozenset(frozenset(perm[i] for i in u) for u in t1) == t2:
            return True
    return False


def homeomorphism_classes(n: int) -> list[Topology]:
    reps: list[Topology] = []
    for t in all_topologies(n):
        if not any(homeomorphic(t, r, n) for r in reps):
            reps.append(t)
    return reps


def count_preorders(n: int) -> int:
    """Кількість передпорядків на n точках — дорівнює кількості топологій (Александров)."""
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    cnt = 0
    for bits in itertools.product((0, 1), repeat=len(pairs)):
        rel = {p for p, b in zip(pairs, bits, strict=True) if b}
        if all((a, c) in rel or a == c for (a, b) in rel for (b2, c) in rel if b == b2):
            cnt += 1
    return cnt


# ── еквівалентні метрики й норми ─────────────────────────────────────────────


def min_metric(d: float) -> float:
    return min(d, 1.0)


def frac_metric(d: float) -> float:
    return d / (1 + d)


def norm_equivalence_constants(p: float, q: float, n: int) -> tuple[float, float]:
    """Найкращі k₁, k₂ з ‖x‖_q ≤ k₁‖x‖_p і ‖x‖_p ≤ k₂‖x‖_q у ℝⁿ (p < q): k₁ = 1, k₂ = n^{1/p − 1/q}."""
    if p > q:
        p, q = q, p
    inv = (1 / p) - (0 if math.isinf(q) else 1 / q)
    return 1.0, float(n**inv)


def ellipse_norm_constants(a) -> tuple[float, float]:
    """‖x‖_A = √(xᵀAx): √λ_min ‖x‖₂ ≤ ‖x‖_A ≤ √λ_max ‖x‖₂."""
    lam = np.linalg.eigvalsh(np.asarray(a, dtype=float))
    return float(np.sqrt(lam[0])), float(np.sqrt(lam[-1]))


def norm_ratio_extremes(norm1: Callable, norm2: Callable, dim: int, rng, samples: int = 20000):
    """Емпіричні inf і sup ‖x‖₁/‖x‖₂ на випадкових напрямках (для перевірки констант)."""
    x = rng.standard_normal((samples, dim))
    x = np.r_[x, np.eye(dim), np.ones((1, dim))]
    r = norm1(x) / norm2(x)
    return float(r.min()), float(r.max())


# ── C[0, 1]: sup і L¹ не еквівалентні ──────────────────────────────────────────


def tent(x, n: int, centre: float = 0.5):
    """Шапочка висоти 1 і ширини 2/n з центром centre."""
    return np.maximum(0.0, 1 - n * np.abs(np.asarray(x, dtype=float) - centre))


def tent_norms(n: int, m: int = 200001) -> tuple[float, float]:
    """(sup, L¹) шапочки: (1, 1/n)."""
    x = np.linspace(0, 1, m)
    f = tent(x, n)
    return float(f.max()), float(np.trapezoid(f, x))


# ── ℕ з двома еквівалентними метриками ────────────────────────────────────────


def reciprocal_metric(p: int, q: int) -> float:
    """d(p, q) = |1/p − 1/q| на ℕ₁ — еквівалентна |p − q| (обидві дискретні), але обмежена."""
    return abs(1 / p - 1 / q)


def reciprocal_isolation_radius(p: int) -> float:
    """Радіус кулі навколо p, що містить лише p: 1/p − 1/(p+1)."""
    return 1 / p - 1 / (p + 1)


# ── розширена пряма ℝ̄ ──────────────────────────────────────────────────────────


def ext_arctan(x):
    x = np.asarray(x, dtype=float)
    return np.where(np.isposinf(x), np.pi / 2, np.where(np.isneginf(x), -np.pi / 2, np.arctan(x)))


def ext_metric(x, y):
    """δ(x, y) = |arctan x − arctan y| з arctan(±∞) = ±π/2 — метрика на ℝ̄, що задає її топологію."""
    return np.abs(ext_arctan(x) - ext_arctan(y))


def ball_at_plus_infinity(eps: float) -> float:
    """δ-куля радіуса ε < π навколо +∞ — це ]A, +∞] з A = tan(π/2 − ε)."""
    return float(math.tan(math.pi / 2 - eps))


# ── пряма з подвоєним нулем ──────────────────────────────────────────────────


def doubled_origin_neighbourhood(which: int, r: float) -> list[tuple[float, int]]:
    """Базовий окіл нуля 0_which у прямій з двома нулями: ]−r, 0[ ∪ {0_which} ∪ ]0, r[ (маркер точки — пара)."""
    return [(-r, 0), (0.0, which), (r, 0)]
