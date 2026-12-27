"""Теореми Силова (Вінберг, гл. 10 §4): p-групи, силовські підгрупи, лічба за модулем p;
прикладне — п'ять реперів ікосаедра, турнірні сітки, порядок листків дендрограми, суми двох квадратів."""

from __future__ import annotations

import itertools
import math
from collections.abc import Iterable, Sequence

import numpy as np

from mathkit.core.groups import Perm, generate, identity, inv, mul


def prime_factors(n: int) -> dict[int, int]:
    out, p = {}, 2
    while n > 1:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    return out


def allowed_counts(n: int) -> dict[int, list[int]]:
    """Для кожного p | n: дільники N числа n/pᵏ з N ≡ 1 (mod p) — теорема 4."""
    out = {}
    for p, k in prime_factors(n).items():
        m = n // p**k
        out[p] = [d for d in range(1, m + 1) if m % d == 0 and d % p == 1]
    return out


def verdict(n: int) -> str:
    """Що самі лише теореми Силова кажуть про групи порядку n: чи може така група бути простою?"""
    f = prime_factors(n)
    if n == 1 or sum(f.values()) == 1:
        return "prime"
    if len(f) == 1:
        return "p-group"  # нетривіальний центр
    counts = allowed_counts(n)
    if any(c == [1] for c in counts.values()):
        return "unique"  # силовська підгрупа єдина, отже, нормальна
    # проста група вкладається в A_N, тож n має ділити N!/2
    if any(all(d == 1 or (math.factorial(d) // 2) % n for d in c) for c in counts.values()):
        return "action"
    return "open"


def sylow_subgroup(group: Sequence[Perm], p: int) -> frozenset[Perm]:
    """Нарощуємо p-підгрупу: поки вона не силовська, у нормалізаторі є g ∉ H з gᵖ ∈ H (задача 1)."""
    n = len(group[0])
    size = p ** prime_factors(len(group)).get(p, 0)
    h = frozenset([identity(n)])
    while len(h) < size:
        for g in group:
            if g in h or any(mul(mul(g, x), inv(g)) not in h for x in h):
                continue
            power = g
            for _ in range(p - 1):
                power = mul(power, g)
            if power in h:
                h = generate([*h, g], mul, identity(n))
                break
    return h


def conjugates(group: Iterable[Perm], h: Iterable[Perm]) -> set[frozenset[Perm]]:
    h = list(h)
    return {frozenset(mul(mul(g, x), inv(g)) for x in h) for g in group}


# ── Ікосаедр ────────────────────────────────────────────────────────────────────────────────


def half_turn_axes(group: np.ndarray) -> np.ndarray:
    """Осі поворотів на 180° (слід −1) у групі матриць."""
    out = []
    for m in group:
        if abs(np.trace(m) + 1) < 1e-6:
            w, v = np.linalg.eigh((m + m.T) / 2)
            out.append(v[:, np.argmax(w)])
    return np.array(out)


def frames(axes: np.ndarray) -> list[tuple[int, int, int]]:
    """Трійки попарно перпендикулярних осей."""
    flat = np.abs(axes @ axes.T) < 1e-6
    return [
        c
        for c in itertools.combinations(range(len(axes)), 3)
        if all(flat[i, j] for i, j in itertools.combinations(c, 2))
    ]


def on_frames(group: np.ndarray, axes: np.ndarray) -> list[Perm]:
    """Як кожен поворот переставляє трійки осей."""
    trios = frames(axes)
    out = []
    for m in group:
        far = np.abs((axes @ m.T) @ axes.T).argmax(axis=1)
        out.append(tuple(trios.index(tuple(sorted(int(far[i]) for i in t))) for t in trios))
    return out


# ── Двійкові дерева ─────────────────────────────────────────────────────────────────────────


def bracket(order: Sequence[int]) -> tuple | int:
    """Турнірна сітка без зайвого: у кожній парі менше ставимо першим."""
    if len(order) == 1:
        return order[0]
    half = len(order) // 2
    a, b = bracket(order[:half]), bracket(order[half:])
    return (a, b) if _least(a) < _least(b) else (b, a)


def _least(t) -> int:
    return t if isinstance(t, int) else min(_least(t[0]), _least(t[1]))


def leaves(tree) -> list[int]:
    return [tree] if isinstance(tree, int) else leaves(tree[0]) + leaves(tree[1])


def average_linkage(d: np.ndarray) -> tuple:
    """Ієрархічна кластеризація: щокроку зливаємо дві найближчі групи. Дерево — вкладені пари."""
    groups = [(i, [i]) for i in range(len(d))]
    while len(groups) > 1:
        i, j = min(
            itertools.combinations(range(len(groups)), 2),
            key=lambda ij: d[np.ix_(groups[ij[0]][1], groups[ij[1]][1])].mean(),
        )
        merged = ((groups[i][0], groups[j][0]), groups[i][1] + groups[j][1])
        groups = [g for k, g in enumerate(groups) if k not in (i, j)] + [merged]
    return groups[0][0]


def random_flips(tree, rng) -> list[int]:
    if isinstance(tree, int):
        return [tree]
    a, b = random_flips(tree[0], rng), random_flips(tree[1], rng)
    return a + b if rng.random() < 0.5 else b + a


def best_order(tree, d: np.ndarray) -> list[int]:
    """Серед 2ⁿ⁻¹ порядків, які дозволяє дерево, — найкоротший шлях між сусідами. Динамічне програмування."""

    def solve(t) -> dict[tuple[int, int], tuple[float, list[int]]]:
        """(перший, останній) → (довжина, порядок)."""
        if isinstance(t, int):
            return {(t, t): (0.0, [t])}
        a, b = solve(t[0]), solve(t[1])
        out: dict = {}
        for x, y in ((a, b), (b, a)):
            for (i, k), (cost_x, order_x) in x.items():
                for (m, j), (cost_y, order_y) in y.items():
                    c = cost_x + d[k, m] + cost_y
                    if (i, j) not in out or c < out[i, j][0]:
                        out[i, j] = (c, order_x + order_y)
        return out

    return min(solve(tree).values(), key=lambda v: v[0])[1]


def path_length(order: Sequence[int], d: np.ndarray) -> float:
    return float(sum(d[i, j] for i, j in itertools.pairwise(order)))


def clock_genes(rng, n: int = 28, hours: int = 48) -> tuple[np.ndarray, np.ndarray]:
    """Добові ритми: n генів зі своїми фазами, відліки щогодини."""
    phase = np.sort(rng.uniform(0, 24, n))[rng.permutation(n)]
    t = np.arange(hours)
    x = np.cos(2 * np.pi * (t[None] - phase[:, None]) / 24) + 0.35 * rng.normal(size=(n, hours))
    return x, phase


# ── Суми двох квадратів: дві інволюції ──────────────────────────────────────────────────────


def windmills(p: int) -> list[tuple[int, int, int]]:
    """Усі (x, y, z) з x² + 4yz = p: квадрат і чотири однакові крила."""
    out = []
    for x in range(1, math.isqrt(p) + 1, 2):
        m, r = divmod(p - x * x, 4)
        if r == 0 and m > 0:
            out += [(x, y, m // y) for y in range(1, m + 1) if m % y == 0]
    return out


def reshape(w: tuple[int, int, int]) -> tuple[int, int, int]:
    """Інволюція Цаг'є: той самий контур, інший центральний квадрат."""
    x, y, z = w
    if x < y - z:
        return x + 2 * z, z, y - x - z
    if x < 2 * y:
        return 2 * y - x, y, x - y + z
    return x - 2 * y, x - y + z, y


def turn_wings(w: tuple[int, int, int]) -> tuple[int, int, int]:
    return w[0], w[2], w[1]


def two_squares_path(p: int) -> list[tuple[int, int, int]]:
    """Від єдиної нерухомої точки першої інволюції — до нерухомої точки другої."""
    path = [(1, 1, (p - 1) // 4)]
    for step in itertools.cycle((turn_wings, reshape)):
        nxt = step(path[-1])
        if nxt == path[-1]:
            return path
        path.append(nxt)
    raise AssertionError
