"""Рівняння на прямій і відокремлення змінних: єдиність, вузли й сідла, хижак і жертва,
народження та смерть циклів; водяний годинник, епідемія, олівець на вістрі."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from mathkit.core.cauchy_problem import cubic_family

G = 9.81
HBAR = 1.054571817e-34


def delayed_cubic(t, delay: float = math.inf) -> np.ndarray:
    """Розв'язок ẋ = x^{2/3}: стоїть у нулі до `delay`, далі (t − delay)³/27."""
    return cubic_family(np.asarray(t, dtype=float) / 3, -math.inf, delay / 3)


def product_flow(k: float, start, t) -> np.ndarray:
    """Розв'язок прямого добутку ẋ₁ = x₁, ẋ₂ = k x₂; координати — перша вісь."""
    t = np.asarray(t, dtype=float)
    return np.stack([start[0] * np.exp(t), start[1] * np.exp(k * t)])


def predator_prey(
    k: float, a: float, l_: float, b: float, extra: Callable | None = None
) -> Callable:
    """Поле ẋ = x(k − ay + f), ẏ = y(−l + bx + g); `extra(x, y)` повертає поправки (f, g)."""

    def field(_, z):
        x, y = z
        f, g = extra(x, y) if extra else (0.0, 0.0)
        return np.array([x * (k - a * y + f), y * (-l_ + b * x + g)])

    return field


def prey_integral(z, k: float, a: float, l_: float, b: float) -> np.ndarray:
    """Перший інтеграл p(x) + q(y) = bx − l ln x + ay − k ln y; координати — перша вісь."""
    x, y = np.asarray(z)
    return b * x - l_ * np.log(x) + a * y - k * np.log(y)


def prey_orbit(start, k: float, a: float, l_: float, b: float, turns: int = 1, n: int = 400):
    """(період, моменти, точки) для циклу, що стартує в точці з x = l/b; рахує в логарифмах."""

    def field(_, w):
        return [k - a * math.exp(w[1]), -l_ + b * math.exp(w[0])]

    rising = start[1] < k / a

    def crossing(t, w):
        # сам старт лежить на прямій x = l/b; його не рахуємо поверненням
        return w[0] - math.log(l_ / b) if t > 0 else (1.0 if rising else -1.0)

    crossing.direction = 1 if rising else -1
    guess = 40 * (1 + abs(math.log(start[1] * a / k))) / min(k, l_)
    crossing.terminal = 1
    s = solve_ivp(
        field,
        (0, guess),
        [math.log(start[0]), math.log(start[1])],
        events=crossing,
        rtol=1e-10,
        atol=1e-12,
        method="LSODA",
        dense_output=True,
    )
    period = float(s.t_events[0][0])
    t = np.linspace(0, period, n)
    one = np.exp(s.sol(t))
    return period, np.concatenate([t + j * period for j in range(turns)]), np.tile(one, turns)


def cycle_radii(c: float) -> tuple[float, ...]:
    """Радіуси циклів системи ṙ = cr − r³ + r⁵, φ̇ = 1, за зростанням (стійкий — менший)."""
    d = 1 - 4 * c
    if d < 0:
        return ()
    squares = {(1 - math.sqrt(d)) / 2, (1 + math.sqrt(d)) / 2}
    return tuple(math.sqrt(s) for s in sorted(squares) if s > 0)


def vessel_radius(height, hole: float, drop: float) -> np.ndarray:
    """Радіус посудини на висоті `height`, щоб рівень спадав рівномірно зі швидкістю `drop`.

    `hole` — площа отвору; закон Торрічеллі v = √(2gx).
    """
    return np.sqrt(hole * np.sqrt(2 * G * np.asarray(height, dtype=float)) / (math.pi * drop))


def cylinder_level(share) -> np.ndarray:
    """Частка висоти, що лишилася в циліндрі, коли минула частка `share` часу спорожнення."""
    return np.maximum(1 - np.asarray(share, dtype=float), 0) ** 2


def infected(susceptible, r0: float) -> np.ndarray:
    """Частка хворих як функція частки сприйнятливих: I = 1 − S + ln S / R₀."""
    s = np.asarray(susceptible, dtype=float)
    return 1 - s + np.log(s) / r0


def spared(r0: float) -> float:
    """Частка тих, хто так і не захворіє: менший корінь ln S = −R₀(1 − S)."""
    return brentq(lambda s: float(infected(s, r0)), 1e-12, 1 / r0)


def fall_time(amplitude: float, omega: float, angle: float = math.pi / 2) -> float:
    """Час падіння стрижня до кута `angle`, якщо зростальна складова відхилення — `amplitude`.

    Точний рух уздовж сепаратриси θ = 4 arctg e^{ω(t − t₀)}, біля вертикалі θ ≈ 4e^{ω(t − t₀)}.
    """
    return math.log(4 * math.tan(angle / 4) / amplitude) / omega


def quantum_tilt(inertia: float, omega: float) -> float:
    """Найменша зростальна складова, яку дозволяє співвідношення невизначеностей: ½√(ħ/(Iω))."""
    return math.sqrt(HBAR / (inertia * omega)) / 2


def lorenz(_, z) -> np.ndarray:
    """Система Лоренца, σ = 10, ρ = 28, β = 8/3."""
    x, y, w = z
    return np.array([10 * (y - x), x * (28 - w) - y, x * y - 8 * w / 3])
