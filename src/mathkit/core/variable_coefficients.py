"""Лінійні рівняння зі змінними коефіцієнтами: перетворення за час, вронскіан, теорема Ліувілля, кут Штурма й
власні числа; рівні аміаку, межа концентрації світла, втрата реплік, адіабатичний інваріант."""

from __future__ import annotations

import math
from itertools import pairwise

import numpy as np


def transition(a, t: np.ndarray) -> np.ndarray:
    """g_{t₀}^{t_j} для ẋ = a(t)x у вузлах сітки t (крок сітки — крок методу Рунге — Кутти)."""
    g = np.eye(len(np.asarray(a(t[0]), dtype=float)))
    out = [g]
    for p, q in pairwise(t):
        h = q - p
        a0, a1, a2 = (np.asarray(a(s), dtype=float) for s in (p, (p + q) / 2, q))
        k1 = a0 @ g
        k2 = a1 @ (g + h / 2 * k1)
        k3 = a1 @ (g + h / 2 * k2)
        k4 = a2 @ (g + h * k3)
        g = g + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(g)
    return np.array(out)


def swing(q):
    """Матриця системи для ẍ + q(t)x = 0."""
    return lambda t: np.array([[0.0, 1.0], [-q(t), 0.0]])


def frozen_trap(t: float) -> np.ndarray:
    """Власні числа (−1 ± i√7)/4 за кожного t, а розв'язок e^{t/2}(−cos t, sin t) росте."""
    c, s = math.cos(t), math.sin(t)
    return np.array([[-1 + 1.5 * c * c, 1 - 1.5 * s * c], [-1 - 1.5 * s * c, -1 + 1.5 * s * s]])


# ── Штурм ────────────────────────────────────────────────────────────────────────────────


def sturm_angle(q, t: np.ndarray, start=0.0) -> np.ndarray:
    """Кут φ (від осі y = ẋ до осі x) уздовж розв'язку ẍ + q(t)x = 0; q(t) може бути масивом (багато рівнянь)."""

    def rate(s, phi):
        return np.cos(phi) ** 2 + q(s) * np.sin(phi) ** 2

    phi = np.broadcast_to(
        np.asarray(start, dtype=float), np.broadcast_shapes(np.shape(q(t[0])), np.shape(start))
    )
    out = [phi]
    for a, b in pairwise(t):
        h, m = b - a, (a + b) / 2
        k1 = rate(a, phi)
        k2 = rate(m, phi + h / 2 * k1)
        k3 = rate(m, phi + h / 2 * k2)
        k4 = rate(b, phi + h * k3)
        phi = phi + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(phi)
    return np.array(out)


def zeros_of(q, t: np.ndarray, start: float = 0.0) -> np.ndarray:
    """Нулі розв'язку на відрізку: моменти, коли φ проходить кратні π."""
    phi = sturm_angle(q, t, start)
    k = np.arange(math.ceil(start / math.pi - 1e-12), math.floor(phi[-1] / math.pi + 1e-12) + 1)
    return np.interp(k * math.pi, phi, t)


def eigenvalues(q, t: np.ndarray, count: int, low: float, high: float) -> np.ndarray:
    """Перші count чисел λ, для яких ẍ + (q + λ)x = 0 має розв'язок з нулями на кінцях: φ(l, λ) = πk."""
    lo, hi = np.full(count, float(low)), np.full(count, float(high))
    goal = math.pi * np.arange(1, count + 1)
    for _ in range(46):
        mid = (lo + hi) / 2
        above = sturm_angle(lambda s, m=mid: q(s) + m, t)[-1] > goal
        lo, hi = np.where(above, lo, mid), np.where(above, mid, hi)
    return (lo + hi) / 2


def solution(q, t: np.ndarray, x: float = 0.0, v: float = 1.0) -> np.ndarray:
    return transition(swing(q), t) @ np.array([x, v])


# ── Задачі ───────────────────────────────────────────────────────────────────────────────


def double_well(barrier: float):
    """Енергія U(x) = barrier·(x² − 1)²."""
    return lambda x: barrier * (x * x - 1) ** 2


def well_levels(barrier: float, count: int = 4, half: float = 2.0, steps: int = 1200) -> np.ndarray:
    """Рівні ψ″ + (E − U)ψ = 0 на [−half, half]."""
    u = double_well(barrier)
    t = np.linspace(-half, half, steps + 1)
    return eigenvalues(lambda x: -u(x), t, count, 0.0, 6 * barrier + 60)


def sun_limit(half_angle_deg: float = 0.2665, index: float = 1.0) -> float:
    """Найбільша концентрація сонячного світла: (n/sin θ)²."""
    return (index / math.sin(math.radians(half_angle_deg))) ** 2


def lens_spot(focus: float, radius: float, half_angle_deg: float = 0.2665) -> tuple[float, float]:
    """(концентрація, половинний кут збіжності) ідеальної тонкої лінзи (параксіально)."""
    spot = focus * math.tan(math.radians(half_angle_deg))
    return (radius / spot) ** 2, math.atan(radius / focus)


def replica_rates(fail, repair: float, copies: int = 3):
    """Матриця ланцюга: стан — скільки копій втрачено; copies — поглинальний (дані втрачено)."""

    def a(t):
        f = fail(t)
        m = np.zeros((copies + 1, copies + 1))
        for k in range(copies):
            m[k + 1, k] += (copies - k) * f
            m[k, k] -= (copies - k) * f
            if k:
                m[k - 1, k] += k * repair
                m[k, k] -= k * repair
        return m

    return a


def loss_probability(
    fail, repair: float, hours: float, step: float = 0.5, copies: int = 3
) -> float:
    t = np.linspace(0, hours, round(hours / step) + 1)
    return float(transition(replica_rates(fail, repair, copies), t)[-1][copies, 0])


def burst(mean: float, share: float, part: float, period: float):
    """Частота відмов із середнім mean: частку share усіх відмов зібрано у частці part кожного періоду."""
    peak, calm = mean * share / part, mean * (1 - share) / (1 - part)
    return lambda t: peak if (t / period) % 1.0 < part else calm


def slow_pendulum(
    ratio: float, duration: float, steps_per_unit: int = 40
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(t, ω, розв'язки з двома початковими фазами) для ẍ + ω²(t)x = 0, де ω плавно росте від 1 до ratio."""
    t = np.linspace(-8, duration + 8, round((duration + 16) * steps_per_unit * ratio) + 1)

    def omega(s):
        z = np.clip(np.asarray(s) / duration, 0, 1)
        return 1 + (ratio - 1) * z**3 * (10 - 15 * z + 6 * z * z)

    g = transition(swing(lambda s: float(omega(s)) ** 2), t)
    return t, omega(t), g


def action(x: np.ndarray, v: np.ndarray, w) -> np.ndarray:
    """E/ω = (v² + ω²x²)/(2ω)."""
    return (v**2 + w**2 * x**2) / (2 * w)
