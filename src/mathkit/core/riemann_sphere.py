"""Комплексна площина й сфера Рімана (Шабат, ч. 1, §1): стереографічна проєкція на сферу діаметра 1,
сферична метрика (17)–(18) та її кулі, порядок зв'язності області за растром.

Задачі: зоряний знімок, пошук за відстанню на Землі, довжина треку з похибками, обхід лабіринту."""

from __future__ import annotations

import math

import numpy as np

from mathkit.core.connectedness import pixel_components

INF = complex(math.inf)

# ── Сфера Рімана (п. 1) ───────────────────────────────────────────────────────


def to_sphere(z) -> np.ndarray:
    """(14): z ↦ (x, y, |z|²)/(1 + |z|²) на сфері ξ² + η² + ζ² = ζ; ∞ ↦ (0, 0, 1). Остання вісь — координати."""
    z = np.asarray(z, dtype=complex)
    far = np.isinf(z)
    w = np.where(far, 0, z)
    q = 1 + np.abs(w) ** 2
    p = np.stack([w.real / q, w.imag / q, 1 - 1 / q], -1)
    return np.where(far[..., None], [0.0, 0.0, 1.0], p)


def from_sphere(p) -> np.ndarray:
    """(15): (ξ, η, ζ) ↦ (ξ + iη)/(1 − ζ)."""
    p = np.asarray(p, dtype=float)
    return (p[..., 0] + 1j * p[..., 1]) / (1 - p[..., 2])


def chordal(z, w) -> np.ndarray:
    """(17), (18): сферична відстань ρ — довжина хорди між образами на сфері."""
    z, w = np.broadcast_arrays(np.asarray(z, dtype=complex), np.asarray(w, dtype=complex))
    fz, fw = np.isinf(z), np.isinf(w)
    a, b = np.where(fz, 0, z), np.where(fw, 0, w)
    top = np.where(fz | fw, 1.0, np.abs(a - b))
    top = np.where(fz & fw, 0.0, top)
    return top / (np.where(fz, 1, np.hypot(1, np.abs(a))) * np.where(fw, 1, np.hypot(1, np.abs(b))))


def chordal_ball(a: complex, eps: float) -> tuple[str, complex, float]:
    """Куля ρ(z, a) < ε на площині: ("disk", центр, радіус), ("outside", центр, радіус) або
    ("half", напрям, зсув c): півплощина Re(z·conj(напрям)) > c."""
    if np.isinf(a):
        return "outside", 0j, math.sqrt(1 / eps**2 - 1)
    k = eps**2 * (1 + abs(a) ** 2)
    if math.isclose(k, 1, rel_tol=1e-12):
        return "half", a / abs(a), (abs(a) ** 2 - 1) / (2 * abs(a))
    r = math.sqrt(k * (1 + abs(a) ** 2 - k)) / abs(1 - k)
    return ("disk" if k < 1 else "outside"), a / (1 - k), r


def connectivity(domain: np.ndarray) -> int:
    """Порядок зв'язності обмеженої області за її маскою: кількість компонент доповнення в замкненій площині
    (кожна дає одну компоненту межі)."""
    return pixel_components(~np.pad(np.asarray(domain, dtype=bool), 1), diagonal=True)


# ── Задача 1: зоряний знімок ──────────────────────────────────────────────────


def sky_angle(p1, p2, focal: float) -> float:
    """Кут між двома зорями на знімку стереографічним об'єктивом: r = 2f·tg(α/2), тож z = r/(2f) — точка (14),
    а кут — 2·arcsin ρ."""
    return 2 * math.asin(float(chordal(complex(*p1) / (2 * focal), complex(*p2) / (2 * focal))))


def on_plate(alpha: float, theta: float, focal: float) -> tuple[float, float]:
    """Де на матриці зоря з кутом alpha від осі й азимутом theta."""
    r = 2 * focal * math.tan(alpha / 2)
    return r * math.cos(theta), r * math.sin(theta)


# ── Задача 2: пошук на Землі ──────────────────────────────────────────────────

EARTH = 6371.0


def place(lat, lon) -> np.ndarray:
    """Точка сфери діаметра 1 із центром у нулі за широтою й довготою в градусах."""
    f, g = np.radians(lat), np.radians(lon)
    return 0.5 * np.stack([np.cos(f) * np.cos(g), np.cos(f) * np.sin(g), np.sin(f)], -1)


def ground(chord):
    """Відстань поверхнею Землі (км) за довжиною хорди сфери діаметра 1."""
    return 2 * EARTH * np.arcsin(np.minimum(chord, 1))


def reach(km: float) -> float:
    """Поріг для хорди, що відповідає відстані km поверхнею."""
    return math.sin(km / (2 * EARTH))


# ── Задача 3: довжина треку ───────────────────────────────────────────────────


def track_ratio(step: float, radius: float, sigma: float, rng=None, points: int = 200_000) -> float:
    """Довжина ламаної за виміряними точками кола, поділена на справжню (похибка σ на кожну координату)."""
    rng = np.random.default_rng(0) if rng is None else rng
    z = radius * np.exp(1j * step / radius * np.arange(points + 1))
    z = z + sigma * (rng.normal(size=z.shape) + 1j * rng.normal(size=z.shape))
    return float(np.abs(np.diff(z)).sum() / (step * points))


def track_theory(step, radius: float, sigma: float):
    """Перше наближення: 1 + σ²/d² − d²/(24R²)."""
    step = np.asarray(step, dtype=float)
    return 1 + (sigma / step) ** 2 - step**2 / (24 * radius**2)


def best_step(radius: float, sigma: float) -> float:
    """Крок, за якого дві похибки гасяться: d⁴ = 24σ²R²."""
    return 24**0.25 * math.sqrt(sigma * radius)


# ── Задача 4: лабіринт ────────────────────────────────────────────────────────

STEPS = ((0, 1), (1, 0), (0, -1), (-1, 0))  # схід, південь, захід, північ


def labyrinth(n: int, seed: int, ring: int | None = None) -> np.ndarray:
    """Маска проходів (2n+1)×(2n+1) лабіринту-дерева n×n; ring — зробити навколо центра кільцевий коридор
    на відстані ring клітинок, через який внутрішні стіни відриваються від зовнішніх."""
    rng = np.random.default_rng(seed)
    free = np.zeros((2 * n + 1, 2 * n + 1), dtype=bool)
    stack = [(0, 0)]
    free[1, 1] = True
    while stack:
        i, j = stack[-1]
        near = [
            (i + a, j + b)
            for a, b in STEPS
            if 0 <= i + a < n and 0 <= j + b < n and not free[2 * (i + a) + 1, 2 * (j + b) + 1]
        ]
        if not near:
            stack.pop()
            continue
        k, m = near[rng.integers(len(near))]
        free[i + k + 1, j + m + 1] = free[2 * k + 1, 2 * m + 1] = True
        stack.append((k, m))
    if ring is not None:
        lo, hi = 2 * (n // 2 - ring) + 1, 2 * (n // 2 + ring) + 1
        free[lo, lo : hi + 1] = free[hi, lo : hi + 1] = True
        free[lo : hi + 1, lo] = free[lo : hi + 1, hi] = True
    return free


def right_hand(free: np.ndarray, start=(1, 1), facing: int = 0) -> list[tuple[int, int]]:
    """Обхід «права рука на стіні» від start, доки не повториться стан (клітинка, напрям)."""
    at, way = start, facing
    path, seen = [at], set()
    while (at, way) not in seen:
        seen.add((at, way))
        for turn in (1, 0, 3, 2):  # праворуч, прямо, ліворуч, назад
            d = (way + turn) % 4
            to = (at[0] + STEPS[d][0], at[1] + STEPS[d][1])
            if free[to]:
                at, way = to, d
                path.append(at)
                break
    return path


def wall_pieces(free: np.ndarray) -> int:
    """Скільки окремих шматків утворюють стіни (по сторонах і кутах)."""
    return pixel_components(~free, diagonal=True)
