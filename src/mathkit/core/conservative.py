"""Консервативна система з одним ступенем вільності: період, лема Морса, приріст енергії за оберт;
обертони молекули, кругові орбіти біля чорної діри, аварія в енергомережі, маятниковий годинник."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

# ── Рух у потенціалі ──────────────────────────────────────────────────────────────────────


def newton(slope: Callable, friction: float = 0.0, torque: float = 0.0) -> Callable:
    """ẍ = −U′(x) − friction·ẋ + torque як система; slope = U′."""

    def field(_t, z):
        return np.stack([z[1], -slope(z[0]) - friction * z[1] + torque])

    return field


def period(potential: Callable, energy: float, a: float, b: float) -> float:
    """T = 2∫dξ/√(2(E − U)) між точками повороту a < b; заміна ξ = c + r·sin θ прибирає особливості."""
    c, r = (a + b) / 2, (b - a) / 2

    def f(theta):
        x = c + r * math.sin(theta)
        return r * math.cos(theta) / math.sqrt(2 * max(energy - potential(x), 1e-300))

    edge = math.pi / 2 - 1e-7
    return 2 * quad(f, -edge, edge, limit=400)[0]


def agm(a: float, b: float) -> float:
    """Арифметико-геометричне середнє."""
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def pendulum_period(amplitude: float) -> float:
    """Точний період ẍ = −sin x з амплітудою amplitude (Гаусс)."""
    return 2 * math.pi / agm(1.0, math.cos(amplitude / 2))


def morse_coordinate(f: Callable, x):
    """y = sgn(x)·√|f(x)|: у цій координаті f = ±y²."""
    x = np.asarray(x, dtype=float)
    return np.sign(x) * np.sqrt(np.abs(f(x)))


# ── Малі збурення ─────────────────────────────────────────────────────────────────────────


def energy_gain(f1: Callable, f2: Callable, amplitude: float, n: int = 400) -> float:
    """F(A) = ∫(x₁f₁ + x₂f₂)dt по колу x₁ = A cos t, x₂ = −A sin t: приріст енергії за оберт, поділений на ε."""
    t = np.arange(n) * 2 * np.pi / n
    x, y = amplitude * np.cos(t), -amplitude * np.sin(t)
    return float((x * f1(x, y) + y * f2(x, y)).mean() * 2 * np.pi)


def van_der_pol(eps: float) -> Callable:
    def field(_t, z):
        return np.stack([z[1], -z[0] + eps * z[1] * (1 - z[0] ** 2)])

    return field


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def anharmonic(first: float, second: float) -> tuple[float, float, float]:
    """За лініями 0→1 і 0→2: ω, c та глибина ями D = ω²/4c для рівнів ω(n+½) − c(n+½)²."""
    c = (2 * first - second) / 2
    w = first + 2 * c
    return w, c, w * w / (4 * c)


def black_hole_potential(x, h: float):
    """Ефективний потенціал пробного тіла: r = x·GM/c², момент h у GM/c."""
    x = np.asarray(x, dtype=float)
    return -1 / x + h * h / (2 * x**2) - h * h / x**3


def circular_orbits(h: float) -> tuple[float, ...]:
    """Радіуси кругових орбіт (внутрішня нестійка, зовнішня стійка) або порожньо, коли h² < 12."""
    d = h**4 - 12 * h**2
    if d < 0:
        return ()
    return (h * h - math.sqrt(d)) / 2, (h * h + math.sqrt(d)) / 2


def critical_angle(load: float) -> float:
    """Кут ротора, до якого треба вимкнути коротке замикання; load = P/P_max, під час аварії передача нульова."""
    start = math.asin(load)
    return math.acos(load * (math.pi - 2 * start) - math.cos(start))


def clearing_time(load: float, inertia: float, frequency: float = 50.0) -> float:
    """Критичний час, с: δ̈ = load·ω/(2H) під час аварії."""
    rate = load * 2 * math.pi * frequency / (2 * inertia)
    return math.sqrt(2 * (critical_angle(load) - math.asin(load)) / rate)


def swing(
    load: float, inertia: float, cleared: float, t: np.ndarray, frequency: float = 50.0
) -> np.ndarray:
    """Кут ротора в моменти t, коли аварію вимкнено в момент cleared."""
    k = 2 * math.pi * frequency / (2 * inertia)
    d, w = math.asin(load), 0.0
    out = [d]
    for a, b in itertools.pairwise(t):
        n = 8
        h = (b - a) / n
        for i in range(n):
            on = a + i * h >= cleared
            w += h / 2 * k * (load - (math.sin(d) if on else 0))
            d += h * w
            on = a + (i + 1) * h >= cleared
            w += h / 2 * k * (load - (math.sin(d) if on else 0))
        out.append(d)
    return np.array(out)


def clock_energy(n, start: float, push: float, quality: float):
    """Енергія маятника після n періодів: щоразу +push, −2πE/Q."""
    steady = push * quality / (2 * math.pi)
    return steady + (start - steady) * (1 - 2 * math.pi / quality) ** np.asarray(n, dtype=float)


def turning_points(
    potential: Callable, energy: float, inside: float, reach: float
) -> tuple[float, float]:
    """Найближчі до inside точки, де U = E; ValueError, якщо на відстані reach такої немає."""

    def g(x):
        return potential(x) - energy

    out = []
    for sign in (-1, 1):
        grid = inside + sign * np.linspace(0, reach, 2001)
        above = np.flatnonzero([g(x) >= 0 for x in grid])
        if len(above) == 0 or above[0] == 0:
            raise ValueError("точки повороту в межах пошуку немає")
        out.append(brentq(g, *sorted(grid[above[0] - 1 : above[0] + 1])))
    return out[0], out[1]
