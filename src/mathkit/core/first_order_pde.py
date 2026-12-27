"""Рівняння з частинними похідними першого порядку: характеристики, градієнтна катастрофа, 1-графік;
черга на світлофорі, глікований гемоглобін, звук у нагрітому повітрі, фреза в еліптичній кишені."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

# ── Квазілінійне рівняння ─────────────────────────────────────────────────────────────────


def free_stream(u0: Callable, s, t: float) -> tuple[np.ndarray, np.ndarray]:
    """Графік розв'язку u_t + u u_x = 0 у момент t, параметризований початковою точкою s."""
    s = np.asarray(s, dtype=float)
    return s + t * u0(s), u0(s)


def breaking_time(u0: Callable, s) -> float:
    """Перший момент, коли графік стає вертикальним: −1/min u₀′ (нескінченність, якщо u₀ не спадає)."""
    slope = np.gradient(u0(s), s)
    return math.inf if slope.min() >= 0 else float(-1 / slope.min())


def nonlinear_characteristic(fx: Callable, fp: Callable, fy: Callable, dim: int) -> Callable:
    """ẋ = F_p, ṗ = −F_x − pF_y, ẏ = pF_p; стан — (x, p, y) підряд."""

    def field(_t, z):
        x, p, y = z[:dim], z[dim : 2 * dim], z[2 * dim]
        a = fp(x, p, y)
        return np.concatenate([a, -fx(x, p, y) - p * fy(x, p, y), [p @ a]])

    return field


# ── Черга ─────────────────────────────────────────────────────────────────────────────────


def queue_tail(t, red: float, load: float, speed: float):
    """Хвіст черги (м, світлофор у нулі) у час t від зеленого; load = ρ₀/ρ_max, перед світлофором рух вільний."""
    t = np.asarray(t, dtype=float)
    meet = red * load / (1 - load)
    before = -speed * load * (red + t)
    after = (1 - 2 * load) * speed * t - 2 * np.sqrt(
        load * (1 - load) * red * np.maximum(t, 0)
    ) * speed
    return np.where(t < meet, before, after)


def recovery(pause: float, utilization: float) -> float:
    """За скільки після паузи розсмокчеться черга: pause·u/(1 − u)."""
    return pause * utilization / (1 - utilization)


# ── Глікований гемоглобін ─────────────────────────────────────────────────────────────────


def seen_share(days, life: float = 120.0):
    """Яку частку зміни глюкози, що сталася days тому, вже видно в середньому по клітинах."""
    left = np.clip(1 - np.asarray(days, dtype=float) / life, 0, 1)
    return 1 - left**2


def hba1c(glucose: float) -> float:
    """HbA1c (%) за сталою середньою глюкозою (ммоль/л): формула ADAG."""
    return (glucose + 2.59) / 1.59


# ── Звук ──────────────────────────────────────────────────────────────────────────────────


def sound_ray(
    height: float,
    angle: float,
    gradient: float,
    length: float,
    c0: float = 340.0,
    steps: int = 2000,
):
    """Промінь у повітрі, де c(z) = c₀ + gradient·z; angle — кут угору від горизонталі. Повертає x, z."""
    x, z, a = 0.0, height, angle
    ds = length / steps
    out = [(x, z)]
    for _ in range(steps):
        # кривина променя −c′cos(a)/c; середня точка
        k = -gradient * math.cos(a) / (c0 + gradient * z)
        mid = a + k * ds / 2
        x, z, a = x + ds * math.cos(mid), z + ds * math.sin(mid), a + k * ds
        out.append((x, z))
    return np.array(out).T


def shadow_distance(source: float, listener: float, gradient: float, c0: float = 340.0) -> float:
    """Де починається акустична тінь, коли c спадає з висотою на gradient (1/с)."""
    radius = c0 / gradient
    return math.sqrt(2 * radius) * (math.sqrt(source) + math.sqrt(listener))


# ── Фреза ─────────────────────────────────────────────────────────────────────────────────


def ellipse_offset(a: float, b: float, r: float, s) -> np.ndarray:
    """Зсув еліпса на r усередину вздовж нормалей."""
    s = np.asarray(s, dtype=float)
    n = np.hypot(b * np.cos(s), a * np.sin(s))
    return np.array([a * np.cos(s) - r * b * np.cos(s) / n, b * np.sin(s) - r * a * np.sin(s) / n])


def left_at_tip(a: float, b: float, r: float) -> float:
    """Скільки матеріалу лишить фреза радіуса r у вершині (±a, 0) еліптичної кишені."""
    if r <= b * b / a:
        return 0.0
    return a - r - math.sqrt((a * a - b * b) * (1 - (r / b) ** 2))
