"""Інтеграл форми по орієнтованому многовиду (Шварц, т. 2, гл. VI §6): кратний інтеграл прообразу,
криволінійний інтеграл, суми Рімана. Прикладне: куля-затичка, планіметр, цикл Карно, зачеплення."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np

from mathkit.core.derivatives import jacobian
from mathkit.core.differential_forms import Form, solid_angle_form
from mathkit.core.exterior_forms import pullback


def form_integral(w: Form, h: Callable, box: Sequence[tuple[float, float]], n: int = 24) -> float:
    """(VI, 6; 17), (VI, 6; 60): ∫ H*ω по паралелепіпеду в канонічній орієнтації; квадратура Гаусса."""
    nodes, weights = np.polynomial.legendre.leggauss(n)
    dim = len(box)
    total = 0.0
    for idx in np.ndindex(*(n,) * dim):
        u = np.array([(a + b + (b - a) * nodes[i]) / 2 for i, (a, b) in zip(idx, box, strict=True)])
        c = math.prod((b - a) / 2 * weights[i] for i, (a, b) in zip(idx, box, strict=True))
        f = pullback(np.asarray(w(np.asarray(h(u), float)), float), jacobian(h, u))
        total += c * f[tuple(range(dim))]
    return float(total)


def riemann_sum(w: Callable, points: np.ndarray, tag: float = 0.0) -> float:
    """(VI, 6; 75): Σ ω(M(θᵢ))·(M(tᵢ₊₁) − M(tᵢ)), де M(θᵢ) — точка хорди з часткою tag."""
    points = np.asarray(points, float)
    steps = np.diff(points, axis=0)
    at = points[:-1] + tag * steps
    return float(sum(np.dot(w(x), dx) for x, dx in zip(at, steps, strict=True)))


def line_integral(w: Callable, path: Callable, a: float, b: float, n: int = 2000) -> float:
    """(VI, 6; 67): криволінійний інтеграл; знак міняється, коли a > b."""
    return riemann_sum(w, np.array([path(t) for t in np.linspace(a, b, n + 1)]), tag=0.5)


# ── Гіперповерхні: півсфери та потік ─────────────────────────────────────────────────────────


def hemisphere_flux(field: Callable, radius: float, sign: int, n: int = 60) -> float:
    """(VI, 6; 40)–(41): потік поля (A, B, C) крізь верхню (+1) чи нижню (−1) півсферу назовні,
    зведений до подвійного інтеграла по кругу; r = R sin θ прибирає особливість на краю."""
    nodes, weights = np.polynomial.legendre.leggauss(n)
    theta = np.pi / 4 * (nodes + 1)
    phi = np.linspace(0, 2 * np.pi, 2 * n, endpoint=False)
    t, p = np.meshgrid(theta, phi, indexing="ij")
    x, y = radius * np.sin(t) * np.cos(p), radius * np.sin(t) * np.sin(p)
    root = radius * np.cos(t)
    a, b, c = field(x, y, sign * root)
    f = sign * (c + sign * (a * x + b * y) / root)
    jac = radius**2 * np.sin(t) * np.cos(t)
    return float(np.sum(weights[:, None] * f * jac) * (np.pi / 4) * (np.pi / n))


def plug_volume(radius: float, hole: float) -> float:
    """Об'єм частини кулі над площиною дна, коли куля лежить на круглому отворі радіуса hole."""
    h = math.sqrt(radius**2 - hole**2)
    return math.pi * (2 * radius**3 / 3 + radius**2 * h - h**3 / 3)


def plug_force(radius: float, hole: float, depth: float) -> float:
    """Сила води на кулю-затичку вгору, у одиницях ρg: V − πa²H."""
    return plug_volume(radius, hole) - math.pi * hole**2 * depth


def insolation(lat, dec, solar: float = 1361.0):
    """Середній за добу потік сонячного світла (Вт/м²) на широті lat, коли схилення Сонця dec."""
    lat, dec = np.broadcast_arrays(np.asarray(lat, float), np.asarray(dec, float))
    sunset = np.arccos(np.clip(-np.tan(np.clip(lat, -1.5707, 1.5707)) * np.tan(dec), -1, 1))
    direct = sunset * np.sin(lat) * np.sin(dec) + np.cos(lat) * np.cos(dec) * np.sin(sunset)
    return solar / np.pi * direct


# ── Планіметр ───────────────────────────────────────────────────────────────────────────────


def planimeter(tracer: np.ndarray, pivot: Sequence[float], arm: float, rod: float):
    """Полярний планіметр: tracer — точки обводу. Повертає шарніри J та накопичений хід колеса
    ∫ n·dJ. Площа контуру = rod · (повний хід)."""
    z = tracer[:, 0] + 1j * tracer[:, 1] - complex(*pivot)
    d = np.abs(z)
    lift = np.arccos((arm**2 + d**2 - rod**2) / (2 * arm * d))
    joint = arm * np.exp(1j * (np.angle(z) + lift))
    e = (z - joint) / rod
    mid = (e[1:] + e[:-1]) / 2
    roll = np.concatenate([[0], np.cumsum(np.real(np.diff(joint) * np.conj(1j * mid)))])
    joint = joint + complex(*pivot)
    return np.stack([joint.real, joint.imag], axis=1), roll


def polygon_area(p: np.ndarray) -> float:
    q = np.roll(p, -1, axis=0)
    return float(np.sum(p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]) / 2)


# ── Теплова машина (1 моль одноатомного газу, R = 1) ─────────────────────────────────────────


def entropy(v, t, cv: float = 1.5):
    return np.log(v) + cv * np.log(t)


def carnot(hot: float, cold: float, v1: float, v2: float, n: int = 60, cv: float = 1.5):
    """Цикл Карно в координатах (V, T): ізотерма hot від v1 до v2, адіабата, ізотерма, адіабата."""
    k = (hot / cold) ** cv
    t = np.linspace(0, 1, n, endpoint=False)
    legs = [
        (v1 * (v2 / v1) ** t, np.full(n, hot)),
        (v2 * k**t, hot * (cold / hot) ** t),
        (v2 * k * (v1 / v2) ** t, np.full(n, cold)),
        (v1 * k ** (1 - t), cold * (hot / cold) ** t),
    ]
    return np.concatenate([a for a, _ in legs]), np.concatenate([b for _, b in legs])


def loop_work(x: np.ndarray, y: np.ndarray) -> float:
    """∮ y dx по замкненій ламаній."""
    return float(np.sum((np.roll(x, -1) - x) * (y + np.roll(y, -1)) / 2))


# ── Число зачеплення ────────────────────────────────────────────────────────────────────────


def gauss_density(c1: Callable, c2: Callable, n: int) -> np.ndarray:
    """Прообраз форми тілесного кута при H(s, t) = c₂(t) − c₁(s), поділений на 4π, на сітці n × n."""
    s = np.linspace(0, 2 * np.pi, n, endpoint=False)
    h = 1e-5
    p, q = c1(s), c2(s)
    dp, dq = (c1(s + h) - c1(s - h)) / (2 * h), (c2(s + h) - c2(s - h)) / (2 * h)
    r = q[:, None, :] - p[:, :, None]
    # H*σ(∂s, ∂t) = r·(−c₁′ × c₂′)/|r|³
    cross = np.cross(-dp[:, :, None], dq[:, None, :], axis=0)
    return np.sum(r * cross, axis=0) / np.sum(r * r, axis=0) ** 1.5 / (4 * np.pi)


def linking_number(c1: Callable, c2: Callable, n: int = 240) -> float:
    """Інтеграл Гаусса: (1/4π)∬ H*σ по тору."""
    return float(np.sum(gauss_density(c1, c2, n)) * (2 * np.pi / n) ** 2)


def crossing_count(c1: Callable, c2: Callable, n: int = 700) -> int:
    """Прообрази напрямку e₃ зі знаками: перехрестя, де c₂ проходить над c₁ (вигляд згори)."""
    s = np.linspace(0, 2 * np.pi, n + 1)
    p, q = c1(s), c2(s)
    a, b = p[:, :-1, None], q[:, None, :-1]
    da, db = np.diff(p, axis=1)[:, :, None], np.diff(q, axis=1)[:, None, :]
    det = da[0] * db[1] - da[1] * db[0]
    det = np.where(np.abs(det) < 1e-15, np.inf, det)
    r = b - a
    u = (r[0] * db[1] - r[1] * db[0]) / det
    v = (r[0] * da[1] - r[1] * da[0]) / det
    hit = (u >= 0) & (u < 1) & (v >= 0) & (v < 1) & (r[2] + v * db[2] - u * da[2] > 0)
    return int(-np.sum(np.sign(det[hit])))


def torus_strand(q: int, phase: float = 0.0, big: float = 2.0, small: float = 0.8) -> Callable:
    """Крива на торі: один оберт уздовж осі та q обертів навколо; q разів проходить крізь круг осі
    в напрямку e₃."""

    def curve(s):
        s = np.asarray(s, float)
        a = q * s + phase
        r = big + small * np.cos(a)
        return np.array([r * np.cos(s), r * np.sin(s), -small * np.sin(a)])

    return curve


def solid_angle_pull(c1: Callable, c2: Callable) -> Callable:
    """Та сама густина через загальне означення прообразу — для перевірки."""

    def h(u):
        return c2(u[1]) - c1(u[0])

    return lambda u: pullback(solid_angle_form(h(u)), jacobian(h, u))[0, 1] / (4 * np.pi)


def brownian(rng: np.random.Generator, n: int, total: float = 1.0) -> np.ndarray:
    return np.concatenate([[0], np.cumsum(rng.normal(size=n) * math.sqrt(total / n))])
