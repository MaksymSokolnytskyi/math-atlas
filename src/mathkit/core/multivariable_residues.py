"""Багатовимірні лишки: інтеграли по торах, коефіцієнт зачеплення, сума лишків Якобі, форма Лере, підрахунок таблиць."""

from __future__ import annotations

import numpy as np

TURN = 2 * np.pi


def torus_integral(f, radii, points: int = 64) -> complex:
    """$\\oint\\dots\\oint f\\,dz_1\\wedge\\dots\\wedge dz_n$ по тору $|z_\\nu|=r_\\nu$."""
    circles = [r * np.exp(1j * TURN * np.arange(points) / points) for r in radii]
    z = np.meshgrid(*circles, indexing="ij")
    return complex(np.sum(f(*z) * np.prod(z, axis=0)) * (1j * TURN / points) ** len(radii))


def linking(a: np.ndarray, b: np.ndarray) -> float:
    """Коефіцієнт зачеплення двох замкнених кривих — інтеграл Ґаусса; точки йдуть рівномірно за параметром."""
    da, db = (np.roll(c, -1, axis=0) - np.roll(c, 1, axis=0) for c in (a, b))
    gap = a[:, None] - b[None]
    volume = np.einsum("ijk,ijk->ij", gap, np.cross(da[:, None], db[None]))
    return float((volume / np.linalg.norm(gap, axis=-1) ** 3).sum() / (16 * np.pi))


def strands(turns: float, points: int = 400, thin: float = 0.35) -> tuple[np.ndarray, np.ndarray]:
    """Дві нитки, що обвивають коло, роблячи `turns` півобертів одна навколо одної: замкнені, коли це число парне."""
    t = TURN * np.arange(points) / points
    pair = []
    for shift in (0, np.pi):
        s = turns * t / 2 + shift
        r = 2 + thin * np.cos(s)
        pair.append(np.column_stack([r * np.cos(t), r * np.sin(t), thin * np.sin(s)]))
    return pair[0], pair[1]


# Квадратична система з чотирма заданими рівновагами


def line(p, q):
    """Лінійна функція, нульова на прямій $pq$."""
    (a, b), (c, d) = p, q
    return lambda x, y: (x - a) * (d - b) - (y - b) * (c - a)


def through(points, mix: np.ndarray):
    """Пара многочленів другого степеня, що зникають рівно в чотирьох точках; `mix` — матриця $2\\times2$."""
    a, b, c, d = points
    first, second = [(line(a, b), line(c, d)), (line(a, c), line(b, d))]

    def field(x, y):
        u, v = first[0](x, y) * first[1](x, y), second[0](x, y) * second[1](x, y)
        return mix[0][0] * u + mix[0][1] * v, mix[1][0] * u + mix[1][1] * v

    return field


def jacobian(field, p, h: float = 1e-5) -> np.ndarray:
    x, y = p
    columns = [
        np.subtract(field(x + h, y), field(x - h, y)),
        np.subtract(field(x, y + h), field(x, y - h)),
    ]
    return np.column_stack(columns) / (2 * h)


# Маятник: форма Лере dq/p на лінії рівня енергії


def momentum(q, energy):
    return np.sqrt(np.maximum(2 * (energy + np.cos(q)), 0))


def swing(energy: float) -> float:
    """Найбільший кут."""
    return float(np.arccos(-energy))


def area(energy: float, points: int = 4000) -> float:
    """Площа фазової області $p^2/2-\\cos q\\le E$, $-1<E<1$."""
    s = (np.arange(points) + 0.5) / points * np.pi / 2
    top = swing(energy)
    return float(
        4 * np.sum(momentum(top * np.sin(s), energy) * top * np.cos(s)) * np.pi / 2 / points
    )


def period(energy: float) -> float:
    """$\\oint\\frac{dq}p=4K(k)$, $k^2=\\frac{1+E}2$; повний еліптичний інтеграл — через середнє арифметико-геометричне."""
    a, b = 1.0, np.sqrt((1 - energy) / 2)
    while abs(a - b) > 1e-15:
        a, b = (a + b) / 2, np.sqrt(a * b)
    return float(TURN / a)


def motion(energy: float, points: int) -> np.ndarray:
    """Положення $(q,p)$ через рівні проміжки часу за один період (метод Верле)."""
    fine = 200
    h = period(energy) / (points * fine)
    q, p, out = swing(energy), 0.0, []
    for k in range(points * fine):
        if k % fine == 0:
            out.append((q, p))
        p -= h / 2 * np.sin(q)
        q += h * p
        p -= h / 2 * np.sin(q)
    return np.array(out)


# Таблиці із заданими підсумками


def tables(rows, columns) -> int:
    """Кількість цілих невід'ємних таблиць — коефіцієнт $\\prod\\frac1{1-x_iy_j}$, тобто інтеграл по тору."""
    size = max(sum(rows), sum(columns)) + 1
    y = np.exp(1j * TURN * np.arange(size) / size)
    grid = np.meshgrid(
        *[y] * (len(columns) - 1), indexing="ij"
    )  # останню змінну беремо рівною 1: сума відома
    values = np.ones(grid[0].shape, complex)
    for r in rows:
        values = values * complete(r, [*grid, np.ones_like(grid[0])])
    for g, c in zip(grid, columns, strict=False):
        values = values * g ** (-c)
    return int(np.rint(values.mean().real)) if sum(rows) == sum(columns) else 0


def complete(r: int, variables) -> np.ndarray:
    """Повний симетричний многочлен $h_r$: сума всіх одночленів степеня $r$."""
    h = [np.ones_like(variables[0])] + [np.zeros_like(variables[0]) for _ in range(r)]
    for v in variables:
        for k in range(1, r + 1):
            h[k] = h[k] + v * h[k - 1]
    return h[r]


def cell(rows, columns, known=()) -> np.ndarray:
    """Скільки таблиць мають у лівій верхній клітинці $0,1,2,\\dots$; `known` — значення далі в першому рядку."""
    rows, columns = list(rows), list(columns)
    for j, value in enumerate(known, start=1):
        rows[0] -= value
        columns[j] -= value
    free = [0, *range(1 + len(known), len(columns))]
    out = []
    for k in range(min(rows[0], columns[0]) + 1):
        rest = rows[0] - k
        total = 0
        for split in splits(rest, len(free) - 1):
            left = columns.copy()
            left[0] -= k
            for j, s in zip(free[1:], split, strict=True):
                left[j] -= s
            total += tables(rows[1:], left) if min(left) >= 0 else 0
        out.append(total)
    return np.array(out)


def splits(total: int, parts: int):
    """Усі способи розкласти число на `parts` невід'ємних доданків."""
    if parts == 0:
        if total == 0:
            yield ()
        return
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in splits(total - first, parts - 1):
            yield (first, *rest)
