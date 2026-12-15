"""Відкриті й замкнені множини (Шварц, гл. II §2) на точно обчислюваних моделях.

`LineSet` — підмножини ℝ, складені зі скінченної кількості «шматків» між точками розбиття
b₀ < … < b_{m−1}: кожна точка bᵢ або входить, або ні, а кожен відкритий проміжок між сусідніми
точками (і два промені) — порожній, повний, «лише раціональні» або «лише ірраціональні».
Для таких множин замикання, внутрішність, межа, доповнення й відносна відкритість обчислюються
точно — досить, щоб розв'язати задачу Куратовського про 14 множин.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Iterable, Sequence
from dataclasses import dataclass

import numpy as np

EMPTY, FULL, RAT, IRR = "empty", "full", "rat", "irr"
_COMPL = {EMPTY: FULL, FULL: EMPTY, RAT: IRR, IRR: RAT}


def _meet(a: str, b: str) -> str:
    if a == EMPTY or b == EMPTY:
        return EMPTY
    if a == FULL:
        return b
    if b == FULL:
        return a
    return a if a == b else EMPTY


def _join(a: str, b: str) -> str:
    return _COMPL[_meet(_COMPL[a], _COMPL[b])]  # де Морган


@dataclass(frozen=True)
class LineSet:
    """Частина ℝ: breaks — точки розбиття, points[i] — чи bᵢ ∈ A, gaps[j] — стан j-го проміжку
    (gaps[0] = ]−∞, b₀[, gaps[m] = ]b_{m−1}, +∞[)."""

    breaks: tuple[float, ...]
    points: tuple[bool, ...]
    gaps: tuple[str, ...]

    def __post_init__(self) -> None:
        if len(self.points) != len(self.breaks) or len(self.gaps) != len(self.breaks) + 1:
            raise ValueError("розміри не узгоджені")

    # ── операції ──
    def complement(self) -> LineSet:
        return LineSet(
            self.breaks, tuple(not p for p in self.points), tuple(_COMPL[g] for g in self.gaps)
        )

    def closure(self) -> LineSet:
        """Ā: непорожній проміжок (навіть ℚ ∩ ]a, b[) щільний у ]a, b[, тож його замикання — [a, b];
        точка bᵢ — точка дотику, якщо вона в A або сусідній проміжок непорожній."""
        gaps = tuple(EMPTY if g == EMPTY else FULL for g in self.gaps)
        pts = tuple(
            p or self.gaps[i] != EMPTY or self.gaps[i + 1] != EMPTY
            for i, p in enumerate(self.points)
        )
        return LineSet(self.breaks, pts, gaps)

    def interior(self) -> LineSet:
        """Å = ∁ closure(∁A) — внутрішність як доповнення зовнішності (теорема 4)."""
        return self.complement().closure().complement()

    def boundary(self) -> LineSet:
        return self.closure() & self.complement().closure()

    def __and__(self, other: LineSet) -> LineSet:
        self._same(other)
        return LineSet(self.breaks, tuple(a and b for a, b in zip(self.points, other.points, strict=True)),
                       tuple(_meet(a, b) for a, b in zip(self.gaps, other.gaps, strict=True)))  # fmt: skip

    def __or__(self, other: LineSet) -> LineSet:
        self._same(other)
        return LineSet(self.breaks, tuple(a or b for a, b in zip(self.points, other.points, strict=True)),
                       tuple(_join(a, b) for a, b in zip(self.gaps, other.gaps, strict=True)))  # fmt: skip

    def minus(self, other: LineSet) -> LineSet:
        return self & other.complement()

    def _same(self, other: LineSet) -> None:
        if self.breaks != other.breaks:
            raise ValueError("різні розбиття")

    # ── властивості ──
    def is_empty(self) -> bool:
        return not any(self.points) and all(g == EMPTY for g in self.gaps)

    def is_open(self) -> bool:
        return self == self.interior()

    def is_closed(self) -> bool:
        return self == self.closure()

    def is_dense(self) -> bool:
        c = self.closure()
        return all(c.points) and all(g == FULL for g in c.gaps)

    def contains_point(self, x: float, rational: bool) -> bool:
        if x in self.breaks:
            return self.points[self.breaks.index(x)]
        j = sum(b < x for b in self.breaks)
        g = self.gaps[j]
        return g == FULL or (g == RAT and rational) or (g == IRR and not rational)


def open_in(a: LineSet, f: LineSet) -> bool:
    """A ⊂ F відкрита в підпросторі F ⇔ A не має точок дотику в F ∖ A, тобто A ∩ closure(F ∖ A) = ∅.
    (Еквівалентно теоремі 5: A = F ∩ A₁ з відкритою A₁.)"""
    return (a & f.minus(a).closure()).is_empty()


def closed_in(a: LineSet, f: LineSet) -> bool:
    """A ⊂ F замкнена в F ⇔ closure(A) ∩ F = A (теорема 5 з A₁ = Ā)."""
    return (a.closure() & f) == a


def kuratowski_orbit(a: LineSet) -> list[LineSet]:
    """Усі множини, які дають A послідовності замикань і доповнень (у порядку пошуку в ширину)."""
    seen = [a]
    frontier = [a]
    while frontier:
        nxt = []
        for s in frontier:
            for t in (s.closure(), s.complement()):
                if t not in seen:
                    seen.append(t)
                    nxt.append(t)
        frontier = nxt
    return seen


def kuratowski_example() -> LineSet:
    """A = ]0, 1[ ∪ ]1, 2[ ∪ {3} ∪ (ℚ ∩ ]4, 5[) — класичний приклад з 14 множинами."""
    return LineSet((0.0, 1.0, 2.0, 3.0, 4.0, 5.0), (False, False, False, True, False, False),
                   (EMPTY, FULL, FULL, EMPTY, EMPTY, RAT, EMPTY))  # fmt: skip


# ── ε-околи ─────────────────────────────────────────────────────────────────────


def union_length(intervals: Iterable[tuple[float, float]]) -> float:
    """Довжина об'єднання відрізків (злиття відсортованих)."""
    total, cur = 0.0, None
    for a, b in sorted(intervals):
        if cur is None or a > cur[1]:
            if cur is not None:
                total += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur is not None:
        total += cur[1] - cur[0]
    return total


def cantor_level(k: int) -> list[tuple[float, float]]:
    """2^k відрізків k-го кроку побудови канторової множини."""
    ivs = [(0.0, 1.0)]
    for _ in range(k):
        ivs = [iv for a, b in ivs for iv in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    return ivs


def cantor_eps_measure(eps: float) -> float:
    """Довжина замкненого ε-околу C_ε = {x : d(x, C) ≤ ε} канторової множини.
    Для k з 3^{−k} ≤ 2ε: C_ε = ∪ [a − ε, b + ε] по відрізках k-го рівня (кінці лежать у C)."""
    k = max(0, math.ceil(math.log(1 / (2 * eps), 3) - 1e-12))
    return union_length((a - eps, b + eps) for a, b in cantor_level(k))


def cantor_eps_formula(k: int) -> float:
    """Точна відповідь при ε = 3^{−k}/2: |C_ε| = 2 (2/3)^k = 2 (2ε)^{1 − log 2/log 3}."""
    return 2 * (2 / 3) ** k


# ── синусоїда тополога ─────────────────────────────────────────────────────────


def sine_curve_distance(p: tuple[float, float], x_max: float = 1.0, n: int = 400_000) -> float:
    """Наближена відстань від p до {(x, sin(1/x)) : 0 < x ≤ x_max} (густа сітка по x, згущена біля 0)."""
    x = np.geomspace(1e-6, x_max, n)
    return float(np.min(np.hypot(x - p[0], np.sin(1 / x) - p[1])))


# ── ℓ^∞ не сепарабельний ──────────────────────────────────────────────────────


def zero_one_sup_distances(n: int) -> set[float]:
    """Множина попарних sup-відстаней між різними 0/1-векторами довжини n: завжди {1}."""
    vs = list(itertools.product((0, 1), repeat=n))
    return {
        max(abs(a - b) for a, b in zip(u, v, strict=True)) for u, v in itertools.combinations(vs, 2)
    }


# ── морфологія на сітці: ε-окіл і «ε-внутрішність» ─────────────────────────────


def _disk(r: int) -> np.ndarray:
    y, x = np.ogrid[-r : r + 1, -r : r + 1]
    return x * x + y * y <= r * r


def dilate(mask: np.ndarray, r: int) -> np.ndarray:
    """ε-окіл (об'єднання куль радіуса r пікселів з центрами в mask) — морфологічне нарощування."""
    from scipy.ndimage import binary_dilation

    return binary_dilation(mask, structure=_disk(r))


def erode(mask: np.ndarray, r: int) -> np.ndarray:
    """Точки, що лежать у mask разом з кулею радіуса r, — морфологічна ерозія («ε-внутрішність»)."""
    from scipy.ndimage import binary_erosion

    return binary_erosion(mask, structure=_disk(r))


def components_of_balls(points: Sequence[Sequence[float]], eps: float) -> int:
    """Кількість компонент зв'язності об'єднання замкнених куль радіуса ε (дві кулі перетинаються ⇔ d ≤ 2ε)."""
    pts = np.asarray(points, dtype=float)
    n = len(pts)
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    d = np.linalg.norm(pts[:, None, :] - pts[None, :, :], axis=-1)
    for i, j in zip(*np.nonzero(np.triu(d <= 2 * eps, 1)), strict=True):
        parent[find(i)] = find(j)
    return len({find(i) for i in range(n)})
