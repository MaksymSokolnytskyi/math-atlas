"""Дії груп (Вінберг, гл. 10 §3): орбіти, класи спряженості, лема Бернсайда; прикладне — ізомери
фулерену, класи логічних функцій, еквіваріантні шари, цикли бозонів, дефекти рідких кристалів."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Hashable, Iterable, Sequence

import numpy as np

from mathkit.core.groups import Perm, inv, mul


def orbits(points: Iterable[Hashable], gens: Sequence[Callable]) -> list[frozenset]:
    """Орбіти групи, породженої перетвореннями gens скінченної множини."""
    left, out = set(points), []
    while left:
        queue = [left.pop()]
        seen = set(queue)
        while queue:
            x = queue.pop()
            for g in gens:
                y = g(x)
                if y not in seen:
                    seen.add(y)
                    queue.append(y)
        left -= seen
        out.append(frozenset(seen))
    return out


def cycle_type(p: Perm) -> tuple[int, ...]:
    """Довжини циклів за спаданням — повний інваріант спряженості в Sₙ (приклад 5)."""
    seen, out = set(), []
    for i in range(len(p)):
        k = 0
        while i not in seen:
            seen.add(i)
            i, k = p[i], k + 1
        if k:
            out.append(k)
    return tuple(sorted(out, reverse=True))


def conjugacy_classes(group: Sequence[Perm]) -> list[frozenset[Perm]]:
    left, out = set(group), []
    while left:
        x = next(iter(left))
        c = frozenset(mul(mul(g, x), inv(g)) for g in group)
        left -= c
        out.append(c)
    return out


def rotation_group(gens: Sequence[np.ndarray]) -> np.ndarray:
    """Скінченна група матриць, породжена gens."""
    found = [np.eye(3)]
    for m in found:
        for g in gens:
            n = g @ m
            if min(np.abs(n - f).max() for f in found) > 1e-6:
                found.append(n)
    return np.array(found)


def as_permutations(group: np.ndarray, points: np.ndarray) -> list[Perm]:
    """Дія матриць на скінченній інваріантній множині точок."""
    out = []
    for m in group:
        far = np.linalg.norm((points @ m.T)[:, None] - points[None], axis=2)
        assert far.min(axis=1).max() < 1e-6
        out.append(tuple(int(k) for k in far.argmin(axis=1)))
    return out


def cube_group() -> np.ndarray:
    return rotation_group(
        [
            np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.0]]),
            np.array([[0, 0, 1], [1, 0, 0], [0, 1.0, 0]]),
        ]
    )


CUBE_FACES = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1.0]])


def colour_count(perms: Sequence[Perm], colours: int) -> int:
    """Лема Бернсайда для розфарбувань: (1/|G|) Σ k^(кількість циклів)."""
    total = sum(colours ** len(cycle_type(p)) for p in perms)
    return total // len(perms)


# ── Фулерен C₆₀ ─────────────────────────────────────────────────────────────────────────────


def fullerene() -> tuple[np.ndarray, list[tuple[int, int]]]:
    """60 вершин зрізаного ікосаедра і 90 ребер."""
    phi = (1 + 5**0.5) / 2
    pts = set()
    for base in ((0, 1, 3 * phi), (1, 2 + phi, 2 * phi), (phi, 2, 2 * phi + 1)):
        for s in itertools.product((1, -1), repeat=3):
            v = [a * b for a, b in zip(base, s, strict=True)]
            for k in range(3):
                pts.add(tuple(round(v[(i + k) % 3], 9) + 0.0 for i in range(3)))
    v = np.array(sorted(pts))
    d = np.linalg.norm(v[:, None] - v[None], axis=2)
    edges = [(i, j) for i, j in itertools.combinations(range(len(v)), 2) if abs(d[i, j] - 2) < 1e-6]
    return v, edges


def axis_rotation(axis: np.ndarray, angle: float) -> np.ndarray:
    a = np.asarray(axis, float) / np.linalg.norm(axis)
    k = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(angle) * k + (1 - math.cos(angle)) * k @ k


def icosahedral_group() -> np.ndarray:
    phi = (1 + 5**0.5) / 2
    return rotation_group(
        [
            axis_rotation(np.array([0, 1, phi]), 2 * math.pi / 5),
            axis_rotation(np.ones(3), 2 * math.pi / 3),
        ]
    )


def pair_classes(perms: Sequence[Perm]) -> list[frozenset]:
    """Орбіти на двоелементних підмножинах: ізомери з двома замісниками."""
    pairs = {frozenset(c) for c in itertools.combinations(range(len(perms[0])), 2)}
    out = []
    while pairs:
        a, b = next(iter(pairs))
        orbit = frozenset(frozenset((p[a], p[b])) for p in perms)
        pairs -= orbit
        out.append(orbit)
    return out


# ── Логічні функції з точністю до перейменування ────────────────────────────────────────────


def npn_classes(n: int) -> int:
    """Орбіти функцій n бітів: переставити входи, інвертувати деякі, інвертувати вихід (Бернсайд)."""
    total = 0
    points = list(itertools.product((0, 1), repeat=n))
    index = {x: k for k, x in enumerate(points)}
    for perm in itertools.permutations(range(n)):
        for flips in points:
            p = tuple(index[tuple(x[perm[i]] ^ flips[i] for i in range(n))] for x in points)
            cycles = cycle_type(p)
            total += 2 ** len(cycles)
            # з інверсією виходу значення вздовж циклу чергуються: потрібні парні довжини
            total += 2 ** len(cycles) if all(c % 2 == 0 for c in cycles) else 0
    return total // (2 * math.factorial(n) * 2**n)


# ── Еквіваріантні шари ──────────────────────────────────────────────────────────────────────


def tie_weights(perms: Sequence[Perm]) -> np.ndarray:
    """Номер орбіти кожної пари (i, j): рівні номери — однакові ваги матриці W з gW = Wg."""
    n = len(perms[0])
    out = -np.ones((n, n), dtype=int)
    count = 0
    p = np.array(perms)
    for i, j in itertools.product(range(n), repeat=2):
        if out[i, j] < 0:
            out[p[:, i], p[:, j]] = count
            count += 1
    return out


def shifts(n: int) -> list[Perm]:
    return [tuple((i + k) % n for i in range(n)) for k in range(n)]


def on_pairs(n: int) -> list[Perm]:
    """Sₙ діє на впорядкованих парах (ребрах графа, разом із петлями)."""
    return [
        tuple(p[i] * n + p[j] for i in range(n) for j in range(n))
        for p in itertools.permutations(range(n))
    ]


def grid_symmetries(n: int) -> list[Perm]:
    """Повороти й відбиття квадратної картинки n × n."""
    cells = np.arange(n * n).reshape(n, n)
    return [tuple(np.rot90(c, k).ravel()) for c in (cells, cells.T) for k in range(4)]


# ── Однакові частинки: цикли підстановок ────────────────────────────────────────────────────


def trap_sum(beta: float, dim: int = 3) -> float:
    """Z₁(β) для осцилятора, енергія відлічується від основного стану, ħω = 1."""
    return (1 - math.exp(-beta)) ** -dim


def boson_sums(n: int, beta: float, dim: int = 3) -> tuple[np.ndarray, np.ndarray, float]:
    """Z_m = (1/m) Σ_k Z₁(kβ) Z_{m−k} — усереднення за підстановками, цикл за циклом.

    Повертає (Z₁(kβ)/cᵏ), (Z_m/cᵐ) і c: множник c не дає числам переповнитися."""
    c = max(1.0, math.e * trap_sum(beta, dim) / n)
    one = np.array([0.0] + [trap_sum(k * beta, dim) * c**-k for k in range(1, n + 1)])
    z = np.ones(n + 1)
    for m in range(1, n + 1):
        z[m] = one[1 : m + 1] @ z[m - 1 :: -1][:m] / m
    return one, z, c


def sample_cycles(rng, n: int, beta: float, dim: int = 3) -> list[int]:
    """Довжини циклів випадкової підстановки у стані рівноваги."""
    one, z, _ = boson_sums(n, beta, dim)
    out = []
    while n:
        w = one[1 : n + 1] * z[n - 1 :: -1][:n]
        k = int(rng.choice(n, p=w / w.sum())) + 1
        out.append(k)
        n -= k
    return sorted(out, reverse=True)


def ground_fraction(n: int, beta: float, dim: int = 3) -> float:
    """Середня частка частинок в основному стані: Σ_k Z_{n−k}/Z_n / n."""
    _, z, c = boson_sums(n, beta, dim)
    return float(np.sum(z[n - 1 :: -1] * c ** -np.arange(1.0, n + 1)) / z[n] / n)


# ── Дефекти в полі напрямків ────────────────────────────────────────────────────────────────


def winding(angle: Callable, turn: float, n: int = 400) -> float:
    """Скільки обертів робить напрямок angle(φ) за обхід кола, якщо його визначено mod turn."""
    a = np.array([angle(p) for p in np.linspace(0, 2 * np.pi, n)])
    d = np.diff(a)
    d = (d + turn / 2) % turn - turn / 2
    return float(d.sum() / (2 * np.pi))
