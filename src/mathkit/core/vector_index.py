"""Індекс кривої й особливої точки: число обертів поля, пошук нулів за індексом, лічба вершин і перевалів;
гравітаційна лінза, поле напрямків відбитка пальця."""

from __future__ import annotations

import math
from itertools import pairwise

import numpy as np

# ── число обертів ────────────────────────────────────────────────────────────────────────


def turns(v, curve: np.ndarray) -> float:
    """Скільки обертів робить v(x, y) уздовж замкненої ламаної curve (n × 2, остання точка = перша)."""
    a = np.unwrap(np.arctan2(*np.asarray(v(curve[:, 0], curve[:, 1]), float)[::-1]))
    return float((a[-1] - a[0]) / (2 * np.pi))


def circle(center, r: float, n: int = 721) -> np.ndarray:
    t = np.linspace(0, 2 * np.pi, n)
    c = np.stack([center[0] + r * np.cos(t), center[1] + r * np.sin(t)], 1)
    c[-1] = c[0]
    return c


def square(x0, y0, side: float, n: int = 60) -> np.ndarray:
    s = np.linspace(0, side, n)
    e = np.full(n, side)
    p = np.concatenate(
        [
            np.stack([s, 0 * s], 1),
            np.stack([e, s], 1),
            np.stack([e - s, e], 1),
            np.stack([0 * s, e - s], 1),
        ]
    )
    return p + np.array([x0, y0])


def index_at(v, point, r: float = 1e-3) -> int:
    return round(turns(v, circle(point, r)))


def hunt(
    v, x0: float, y0: float, side: float, least: float = 1e-3, grid: int = 24
) -> list[tuple[float, float, int]]:
    """Усі особливі точки в квадраті: ділимо на клітинки, лишаємо ті, де поле робить оберти, і дрібнимо їх."""
    cells = [
        (x0 + side * i / grid, y0 + side * j / grid, side / grid)
        for i in range(grid)
        for j in range(grid)
    ]
    while cells[0][2] > least:
        keep = [(x, y, s) for x, y, s in cells if round(turns(v, square(x, y, s))) != 0]
        if not keep:
            return []
        cells = [
            (x + a * s / 2, y + b * s / 2, s / 2)
            for x, y, s in keep
            for a in (0, 1)
            for b in (0, 1)
        ]
    found = [(x + s / 2, y + s / 2, round(turns(v, square(x, y, s)))) for x, y, s in cells]
    return [f for f in found if f[2] != 0]


# ── вершини, перевали, западини ──────────────────────────────────────────────────────────


def sphere_mesh(depth: int) -> tuple[np.ndarray, np.ndarray]:
    """Ікосаедр, кожну грань якого depth разів поділено на чотири; вершини — на сфері."""
    g = (1 + math.sqrt(5)) / 2
    v = [
        [-1, g, 0],
        [1, g, 0],
        [-1, -g, 0],
        [1, -g, 0],
        [0, -1, g],
        [0, 1, g],
        [0, -1, -g],
        [0, 1, -g],
        [g, 0, -1],
        [g, 0, 1],
        [-g, 0, -1],
        [-g, 0, 1],
    ]
    v = [np.array(p) / math.hypot(1, g) for p in v]
    f = [
        (0, 11, 5),
        (0, 5, 1),
        (0, 1, 7),
        (0, 7, 10),
        (0, 10, 11),
        (1, 5, 9),
        (5, 11, 4),
        (11, 10, 2),
        (10, 7, 6),
        (7, 1, 8),
    ]
    f += [
        (3, 9, 4),
        (3, 4, 2),
        (3, 2, 6),
        (3, 6, 8),
        (3, 8, 9),
        (4, 9, 5),
        (2, 4, 11),
        (6, 2, 10),
        (8, 6, 7),
        (9, 8, 1),
    ]
    for _ in range(depth):
        middle: dict[tuple[int, int], int] = {}

        def mid(a, b, middle=middle):
            key = (min(a, b), max(a, b))
            if key not in middle:
                p = v[a] + v[b]
                v.append(p / np.linalg.norm(p))
                middle[key] = len(v) - 1
            return middle[key]

        f = [
            t
            for a, b, c in f
            for t in (
                (a, mid(a, b), mid(a, c)),
                (b, mid(b, c), mid(a, b)),
                (c, mid(a, c), mid(b, c)),
                (mid(a, b), mid(b, c), mid(a, c)),
            )
        ]
    return np.array(v), np.array(f)


def torus_mesh(n: int, m: int) -> tuple[np.ndarray, np.ndarray]:
    a, b = np.meshgrid(2 * np.pi * np.arange(n) / n, 2 * np.pi * np.arange(m) / m, indexing="ij")
    p = np.stack([(2 + np.cos(b)) * np.cos(a), (2 + np.cos(b)) * np.sin(a), np.sin(b)], -1).reshape(
        -1, 3
    )
    i, j = np.meshgrid(np.arange(n), np.arange(m), indexing="ij")
    k = [((i + u) % n * m + (j + w) % m).ravel() for u, w in ((0, 0), (1, 0), (1, 1), (0, 1))]
    return p, np.concatenate([np.stack([k[0], k[1], k[2]], 1), np.stack([k[0], k[2], k[3]], 1)])


def vertex_index(faces: np.ndarray, height: np.ndarray) -> np.ndarray:
    """Індекс кожної вершини: 1 − (скільки разів висота сусідів по колу переходить через висоту вершини)/2."""
    out = np.ones(len(height))
    for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        up1, up2 = (
            height[faces[:, b]] > height[faces[:, a]],
            height[faces[:, c]] > height[faces[:, a]],
        )
        np.add.at(out, faces[:, a], -0.5 * (up1 != up2))
    return out.round().astype(int)


def terrain(p: np.ndarray, seed: int = 0, waves: int = 40, scale: float = 3.0) -> np.ndarray:
    """Випадковий рельєф на сфері: сума хвиль cos((k, x) + φ)."""
    rng = np.random.default_rng(seed)
    k = rng.normal(0, scale, (waves, 3))
    return np.cos(p @ k.T + rng.uniform(0, 2 * np.pi, waves)).sum(1) / math.sqrt(waves)


def kinds(faces: np.ndarray, height: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Індекси вершин трьох видів: (гори, перевали, западини)."""
    ind = vertex_index(faces, height)
    up = np.full(len(height), -np.inf)
    for a, b in ((0, 1), (1, 2), (2, 0)):
        np.maximum.at(up, faces[:, a], height[faces[:, b]])
        np.maximum.at(up, faces[:, b], height[faces[:, a]])
    top = (ind == 1) & (up < height)
    return np.nonzero(top)[0], np.nonzero(ind < 0)[0], np.nonzero((ind == 1) & ~top)[0]


def census(faces: np.ndarray, height: np.ndarray) -> tuple[int, int, int]:
    """(гори, перевали з кратністю, западини)."""
    top, passes, pits = kinds(faces, height)
    return len(top), int(-vertex_index(faces, height)[passes].sum()), len(pits)


# ── гравітаційна лінза ───────────────────────────────────────────────────────────────────


def bend(x, y, strength: float = 1.0, core: float = 0.12, flat: float = 0.25):
    """Відхилення променя еліптичною галактикою: градієнт потенціалу strength·√(core² + (1−flat)x² + (1+flat)y²)."""
    r = np.sqrt(core**2 + (1 - flat) * x**2 + (1 + flat) * y**2)
    return strength * (1 - flat) * x / r, strength * (1 + flat) * y / r


def lens_field(source):
    """Поле, нулі якого — зображення джерела: v(x) = x − α(x) − β."""

    def v(x, y):
        a, b = bend(x, y)
        return x - a - source[0], y - b - source[1]

    return v


def images(source) -> list[tuple[float, float, int]]:
    """Зображення джерела: шукаємо за індексом, уточнюємо методом Ньютона."""
    v = lens_field(source)
    out = []
    for x, y, i in hunt(v, -2.51, -2.52, 5.03, least=2e-3, grid=48):
        p = np.array([x, y])
        for _ in range(12):
            h = 1e-6
            j = np.array(
                [
                    [
                        (
                            v(p[0] + h * e[0], p[1] + h * e[1])[k]
                            - v(p[0] - h * e[0], p[1] - h * e[1])[k]
                        )
                        / (2 * h)
                        for e in np.eye(2)
                    ]
                    for k in (0, 1)
                ]
            )
            p = p - np.linalg.solve(j, np.array(v(*p)))
        if not any(math.hypot(p[0] - q[0], p[1] - q[1]) < 1e-5 for q in out):
            out.append((float(p[0]), float(p[1]), i))
    return out


# ── відбиток пальця ──────────────────────────────────────────────────────────────────────


def ridges(x, y, cores, deltas, base: float = 0.0) -> np.ndarray:
    """Кут лінії візерунка (з точністю до π): кожне ядро додає пів оберту, кожна дельта — віднімає."""
    a = np.full(np.broadcast(x, y).shape, base)
    for p, q in cores:
        a = a + 0.5 * np.arctan2(y - q, x - p)
    for p, q in deltas:
        a = a - 0.5 * np.arctan2(y - q, x - p)
    return a


def half_turns(angle, curve: np.ndarray) -> float:
    """Індекс поля напрямків: подвоюємо кут, рахуємо оберти, ділимо навпіл."""
    return turns(lambda x, y: (np.cos(2 * angle(x, y)), np.sin(2 * angle(x, y))), curve) / 2


def defects(angles: np.ndarray) -> list[tuple[int, int, float]]:
    """Особливі клітинки сітки кутів: сума найкоротших поворотів по чотирьох кутах клітинки."""
    corners = [angles[:-1, :-1], angles[1:, :-1], angles[1:, 1:], angles[:-1, 1:], angles[:-1, :-1]]
    total = sum((b - a + np.pi / 2) % np.pi - np.pi / 2 for a, b in pairwise(corners)) / (2 * np.pi)
    return [
        (int(i), int(j), float(round(2 * total[i, j]) / 2))
        for i, j in zip(*np.nonzero(np.abs(total) > 0.25), strict=True)
    ]
