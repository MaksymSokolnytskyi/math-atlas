"""Формула Стокса (Шварц, т. 2, гл. VI §7): ланцюги з клітинок і межа, перевірка ∫dω = ∫_∂ω;
прикладне — плавання колоди, магніт у трубі, тунель крізь Землю, взаємність електродів."""

from __future__ import annotations

import math
from collections import Counter
from collections.abc import Callable, Iterable

import numpy as np

from mathkit.core.differential_forms import Form
from mathkit.core.exterior_derivative import ext_d
from mathkit.core.form_integrals import form_integral, polygon_area

Cell = tuple[int, int]
Edge = tuple[Cell, Cell]


def cell_boundary(cell: Cell) -> list[Edge]:
    """Межа клітинки, обхід проти годинникової стрілки."""
    i, j = cell
    p = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
    return [(p[k], p[(k + 1) % 4]) for k in range(4)]


def chain_boundary(cells: Iterable[Cell]) -> Counter:
    """Межа суми клітинок: спільні ребра проходяться двічі в протилежних напрямках і зникають."""
    out: Counter = Counter()
    for c in cells:
        for a, b in cell_boundary(c):
            if out[b, a]:
                out[b, a] -= 1
            else:
                out[a, b] += 1
    return +out


def stokes_box(w: Form, h: Callable, n: int, order: int = 16) -> tuple[float, float]:
    """(VI, 7; 4) для H: [0, 1]ⁿ → Ω: пара (∫ dω, ∫_∂ ω). Грань u_i = 1 має знак (−1)^(i),
    грань u_i = 0 — протилежний (i від 0): «спершу зовнішня нормаль»."""
    inside = form_integral(ext_d(w), h, [(0, 1)] * n, order)
    edge = 0.0
    for i in range(n):
        for side in (0, 1):

            def face(v, i=i, side=side):
                return h(np.insert(np.asarray(v, float), i, side))

            sign = (-1) ** i * (1 if side else -1)
            edge += sign * form_integral(w, face, [(0, 1)] * (n - 1), order)
    return inside, edge


def crossings(inside: Callable, a: float, b: float, n: int = 2000) -> list[tuple[float, int]]:
    """Точки межі на прямій: (x, +1), якщо пряма виходить з області, і (x, −1), якщо входить."""
    grid = np.linspace(a, b, n)
    flags = np.array([bool(inside(x)) for x in grid])
    out = []
    for k in np.nonzero(flags[1:] != flags[:-1])[0]:
        lo, hi = grid[k], grid[k + 1]
        for _ in range(50):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if bool(inside(mid)) == flags[k] else (lo, mid)
        out.append((float(hi), 1 if flags[k] else -1))
    return out


# ── Плавання: сила й момент тиску через об'єм ────────────────────────────────────────────────


def clip_below(poly: np.ndarray, level: float) -> np.ndarray:
    """Частина опуклого многокутника під прямою y = level."""
    out = []
    for p, q in zip(poly, np.roll(poly, -1, axis=0), strict=True):
        if p[1] <= level:
            out.append(p)
        if (p[1] - level) * (q[1] - level) < 0:
            t = (level - p[1]) / (q[1] - p[1])
            out.append(p + t * (q - p))
    return np.array(out)


def centroid(p: np.ndarray) -> np.ndarray:
    q = np.roll(p, -1, axis=0)
    cross = p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]
    return np.sum((p + q) * cross[:, None], axis=0) / (3 * cross.sum())


def pressure(poly: np.ndarray, level: float, n: int = 400) -> tuple[np.ndarray, float]:
    """Сила −∮p ν ds і момент відносно початку при p = max(level − y, 0), сумою по сторонах."""
    force, torque = np.zeros(2), 0.0
    nodes = (np.arange(n) + 0.5) / n
    for a, b in zip(poly, np.roll(poly, -1, axis=0), strict=True):
        x = a + nodes[:, None] * (b - a)
        push = np.maximum(level - x[:, 1], 0)[:, None] * np.array([-(b - a)[1], (b - a)[0]]) / n
        force += push.sum(axis=0)
        torque += float(np.sum(x[:, 0] * push[:, 1] - x[:, 1] * push[:, 0]))
    return force, torque


def beam(angle: float) -> np.ndarray:
    """Одиничний квадрат із центром у нулі, повернутий на angle."""
    c, s = math.cos(angle), math.sin(angle)
    q = np.array([[-0.5, -0.5], [0.5, -0.5], [0.5, 0.5], [-0.5, 0.5]])
    return q @ np.array([[c, s], [-s, c]])


def float_level(poly: np.ndarray, density: float) -> float:
    """Рівень води, за якого зануреною є частка density площі (закон Архімеда)."""
    lo, hi = poly[:, 1].min(), poly[:, 1].max()
    for _ in range(45):
        mid = (lo + hi) / 2
        part = clip_below(poly, mid)
        if len(part) > 2 and polygon_area(part) > density * polygon_area(poly):
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def float_energy(angle: float, density: float) -> float:
    """Потенціальна енергія: висота центра мас над центром витісненої води (×вага)."""
    poly = beam(angle)
    level = float_level(poly, density)
    return -float(centroid(clip_below(poly, level))[1])


def float_angle(density: float) -> float:
    """Стійкий кут плавання квадратної колоди, 0…45°, у градусах (з точністю 0,5°)."""
    angles = np.linspace(0, np.pi / 4, 91)
    return float(np.degrees(angles[np.argmin([float_energy(a, density) for a in angles])]))


# ── Магніт у мідній трубі ───────────────────────────────────────────────────────────────────

MU0 = 4e-7 * math.pi


def dipole_potential(x, moment: float) -> np.ndarray:
    """Векторний потенціал диполя на осі z: A = μ₀m/(4π)·(−y, x, 0)/r³."""
    x = np.asarray(x, float)
    return MU0 * moment / (4 * math.pi) * np.array([-x[1], x[0], 0]) / np.linalg.norm(x) ** 3


def ring_flux(z, radius: float, moment: float):
    """Потік диполя крізь кільце на висоті z = ∮A·dl."""
    return MU0 * moment * radius**2 / 2 / (radius**2 + np.asarray(z) ** 2) ** 1.5


def drag_coefficient(moment: float, radius: float, wall: float, sigma: float) -> float:
    """k у гальмівній силі F = kv: 45μ₀²m²σw/(1024a⁴)."""
    return 45 * (MU0 * moment) ** 2 * sigma * wall / (1024 * radius**4)


# ── Тунель крізь Землю ──────────────────────────────────────────────────────────────────────


def gravity_inside(r, mass_below: Callable, big_g: float = 6.674e-11):
    """Закон Гауса: 4πr²·g(r) = 4πG·M(r)."""
    return big_g * mass_below(r) / np.asarray(r) ** 2


def fall_time(gravity: Callable, radius: float, n: int = 4000) -> float:
    """Час падіння крізь центр до протилежної поверхні: 2∫₀^R dr/v(r), v² = 2∫_r^R g."""
    s = (np.arange(n) + 0.5) / n * np.pi / 2
    r = radius * np.cos(s)
    grid = np.linspace(0, radius, 20001)
    g = np.array([gravity(x) if x > 0 else 0.0 for x in grid])
    work = np.concatenate([[0], np.cumsum((g[1:] + g[:-1]) / 2 * np.diff(grid))])
    v = np.sqrt(2 * (work[-1] - np.interp(r, grid, work)))
    return float(2 * np.sum(radius * np.sin(s) / v) * (np.pi / 2 / n))


# ── Пластинка з електродами ─────────────────────────────────────────────────────────────────


def plate_laplacian(mask: np.ndarray) -> tuple[np.ndarray, dict]:
    """Граф-лапласіан пластинки (сусідні клітинки mask з'єднано одиничними провідностями)."""
    index = {tuple(c): k for k, c in enumerate(np.argwhere(mask))}
    lap = np.zeros((len(index), len(index)))
    for (i, j), k in index.items():
        for other in ((i + 1, j), (i, j + 1)):
            m = index.get(other)
            if m is not None:
                lap[k, k] += 1
                lap[m, m] += 1
                lap[k, m] -= 1
                lap[m, k] -= 1
    return lap, index


def plate_potential(lap: np.ndarray, source: int, sink: int) -> np.ndarray:
    """Потенціал, коли струм 1 входить у source і виходить у sink; середнє нуль."""
    b = np.zeros(len(lap))
    b[source], b[sink] = 1, -1
    return np.linalg.solve(lap + 1 / len(lap), b)
