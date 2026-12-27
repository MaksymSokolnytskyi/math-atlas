"""Дія дифеоморфізмів: образ вектора й поля, збірка Уїтні, полярні координати, спряженість потоків,
випрямлення ẋ = x²; фаза осцилятора, світло на дні басейну, потік Ньютона, комета в координатах √z."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np
from scipy.optimize import brentq

Map = Callable[[np.ndarray], np.ndarray]

# ── Похідна відображення ──────────────────────────────────────────────────────────────────


def jacobian(f: Map, x, h: float = 1e-6) -> np.ndarray:
    """Матриця ∂f_i/∂x_j у точці x (центральні різниці)."""
    x = np.asarray(x, dtype=float)
    cols = [(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(len(x))]
    return np.stack(cols, axis=1)


def push_vector(f: Map, x, v) -> np.ndarray:
    """f_{*x} v — швидкість образу руху, що виходить з x зі швидкістю v."""
    return jacobian(f, x) @ np.asarray(v, dtype=float)


def push_field(g: Map, inverse: Map, field: Map) -> Map:
    """w(y) = g_{*x} v(x), x = g⁻¹(y)."""
    return lambda y: push_vector(
        g, inverse(np.asarray(y, dtype=float)), field(inverse(np.asarray(y, dtype=float)))
    )


def whitney(x) -> np.ndarray:
    """Збірка Уїтні (x₁, x₂) ↦ (x₁³ + x₁x₂, x₂)."""
    return np.stack([x[0] ** 3 + x[0] * x[1], x[1]])


def whitney_preimages(y1: float, y2: float) -> int:
    """Скільки розв'язків має x₁³ + x₁y₂ = y₁ (без виродженого випадку)."""
    return 3 if (y1 / 2) ** 2 + (y2 / 3) ** 3 < 0 else 1


# ── Рівняння в нових координатах ───────────────────────────────────────────────────────────


def cycle_field(z, twist: float = 0.0) -> np.ndarray:
    """ẋ₁ = x₂ + x₁(1 − r²), ẋ₂ = −x₁ + x₂(1 − r²); `twist` додає −twist·(1 − r²) до θ̇."""
    slack = 1 - z[0] ** 2 - z[1] ** 2
    spin = -1 - twist * slack
    return np.stack([z[0] * slack - spin * z[1], z[1] * slack + spin * z[0]])


def cycle_flow(t, r0, angle0) -> tuple[np.ndarray, np.ndarray]:
    """Той самий потік (twist = 0) у полярних координатах: ṙ = r(1 − r²), θ̇ = −1."""
    return 1 / np.sqrt(1 + (1 / np.asarray(r0) ** 2 - 1) * np.exp(-2 * t)), np.asarray(angle0) - t


def conjugate(x: float) -> float:
    """h, що переводить ẋ = 2 sin x у ẏ = 2 sin y + sin² y: tg(h/2)·e^{−G(h)} = tg(x/2), G′ = 1/(2 + sin)."""
    k = math.floor(x / math.pi)
    if abs(x - k * math.pi) < 1e-12:
        return k * math.pi
    low, high = k * math.pi, (k + 1) * math.pi
    target = math.log(abs(math.tan(x / 2)))
    grow = 1 if k % 2 == 0 else -1

    def gap(half: float) -> float:
        # y = low + π/(1 + e^{−s}): ln|tg(y/2)| без втрати точності біля кінців
        y = low + math.pi / (1 + math.exp(-half))
        near, far = math.pi / (1 + math.exp(-half)), math.pi / (1 + math.exp(half))
        log_tan = math.log(math.sin(near / 2)) - math.log(math.sin(far / 2))
        return grow * log_tan - _slow_time(y) - target

    s = brentq(gap, -60, 60, xtol=1e-13)
    return low + (high - low) / (1 + math.exp(-s))


def _slow_time(y: float) -> float:
    """G(y) = ∫₀^y dx/(2 + sin x), неперервна на всій прямій."""
    turn = math.floor((y + math.pi) / (2 * math.pi))
    rest = y - 2 * math.pi * turn
    base = math.atan(1 / math.sqrt(3))
    inside = (
        math.pi / 2
        if abs(abs(rest) - math.pi) < 1e-15 and rest > 0
        else math.atan((2 * math.tan(rest / 2) + 1) / math.sqrt(3))
    )
    return 2 / math.sqrt(3) * (inside - base + math.pi * turn)


def straighten(t, x) -> tuple[np.ndarray, np.ndarray]:
    """Дифеоморфізм площини, що випрямляє поле напрямів ẋ = x²: (t + x, s), s стале вздовж розв'язків."""
    t, x = np.asarray(t, dtype=float), np.asarray(x, dtype=float)
    a = 1 + t * x
    return t + x, 2 * x / (a + np.sqrt(a**2 + 4 * x**2))


# ── Задачі ─────────────────────────────────────────────────────────────────────────────────


def new_phase(phase, push: float) -> np.ndarray:
    """Фаза осцилятора після поштовху x₁ ↦ x₁ + push (θ̇ = +1, без закрутки)."""
    return np.arctan2(np.sin(phase), np.cos(phase) + push)


def focus_depth(height: float, wavelength: float, index: float = 4 / 3) -> float:
    """Глибина, на якій під гребенем хвилі вперше сходяться промені."""
    return 1 / ((1 - 1 / index) * height * (2 * math.pi / wavelength) ** 2)


def floor_light(x, y, t: float, depth: float) -> tuple[np.ndarray, np.ndarray]:
    """Куди на дні потрапляє вертикальний промінь, що входить у воду в точці (x, y); кілька хвиль."""
    dx, dy = np.zeros_like(x), np.zeros_like(y)
    for kx, ky, amp, shift in (
        (9, 4, 0.0062, 0.3),
        (-5, 10, 0.0055, 1.9),
        (12, -7, 0.0038, 4.0),
        (3, 14, 0.0030, 5.1),
        (-13, -6, 0.0032, 2.6),
    ):
        slope = -amp * np.sin(kx * x + ky * y - math.sqrt(9.81 * math.hypot(kx, ky)) * t + shift)
        dx, dy = dx + slope * kx, dy + slope * ky
    return x + depth / 4 * dx, y + depth / 4 * dy


def bowl_gradient(z, stiff: float = 30.0) -> np.ndarray:
    """∇f для опуклої чаші f = x²/2 + x⁴/12 + stiff·y²/2 + y⁴/4."""
    return np.stack([z[0] + z[0] ** 3 / 3, stiff * z[1] + z[1] ** 3])


def newton_point(z, t) -> np.ndarray:
    """Потік Ньютона ẋ = −(D²f)⁻¹∇f для `bowl_gradient`: градієнт просто гасне як e^{−t}."""
    p = bowl_gradient(np.asarray(z, dtype=float)) * np.exp(-t)
    x = next(r.real for r in np.roots([1 / 3, 0, 1, -p[0]]) if abs(r.imag) < 1e-9)
    y = next(r.real for r in np.roots([1, 0, 30.0, -p[1]]) if abs(r.imag) < 1e-9)
    return np.array([x, y])


def comet(near: float, far: float, s) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(w, z, t) в координаті Леві-Чивіти z = w², dt = |z| ds (μ = 1): w — гармонічне коливання."""
    omega = 1 / math.sqrt(2 * (near + far))
    s = np.asarray(s, dtype=float)
    w = math.sqrt(near) * np.cos(omega * s) + 1j * math.sqrt(far) * np.sin(omega * s)
    t = (near + far) / 2 * s - (far - near) / (4 * omega) * np.sin(2 * omega * s)
    return w, w**2, t
