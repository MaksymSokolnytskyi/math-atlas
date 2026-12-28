"""e^{tA} як однопараметрична група: степені малих кроків, генератор, комплексна експонента, ламані Ейлера;
мушля наутилуса, спінова луна, багаторазове розмиття, поворотні позиційні коди."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

# ── Степені малого кроку ──────────────────────────────────────────────────────────────────


def compound(step: Callable, t: float, m: int) -> np.ndarray:
    """F(t/m)ᵐ: m однакових малих кроків."""
    return np.linalg.matrix_power(step(t / m), m)


def explicit(a: np.ndarray) -> Callable:
    """Крок ламаної Ейлера E + hA."""
    return lambda h: np.eye(len(a)) + h * a


def implicit(a: np.ndarray) -> Callable:
    """Неявний крок (E − hA)⁻¹."""
    return lambda h: np.linalg.inv(np.eye(len(a)) - h * a)


def midpoint(a: np.ndarray) -> Callable:
    """(E − hA/2)⁻¹(E + hA/2)."""
    return lambda h: implicit(a)(h / 2) @ explicit(a)(h / 2)


def second_definition_bound(norm: float, m: int) -> float:
    """‖e^A − (E + A/m)ᵐ‖ ≤ eᵃ − (1 + a/m)ᵐ."""
    return math.exp(norm) - (1 + norm / m) ** m


def multiplication(z: complex) -> np.ndarray:
    """Матриця множення на z = u + iv у базисі 1, i."""
    return np.array([[z.real, -z.imag], [z.imag, z.real]])


def generator_of(group: Callable, h: float = 1e-5) -> np.ndarray:
    """A = dgᵗ/dt при t = 0."""
    return (np.asarray(group(h)) - np.asarray(group(-h))) / (2 * h)


def euler_polygon(a: np.ndarray, start, t: float, n: int) -> np.ndarray:
    """Вершини ламаної Ейлера: рядки x₀, x₁, …, x_n."""
    out = [np.asarray(start, dtype=float)]
    for _ in range(n):
        out.append(out[-1] + t / n * a @ out[-1])
    return np.array(out)


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def spiral_growth(ratio_per_turn: float) -> float:
    """b у спіралі r = e^{bθ}, що за оберт зростає в ratio разів."""
    return math.log(ratio_per_turn) / (2 * math.pi)


def echo_signal(t, tau: float, offsets, t2: float):
    """|середнє| намагніченостей e^{(iδ − 1/T₂)t}; у момент τ усі відбито (спряження)."""
    t = np.asarray(t, dtype=float)[..., None]
    phase = np.where(t < tau, offsets * t, offsets * (t - 2 * tau))
    return np.abs(np.exp(1j * phase).mean(-1)) * np.exp(-t[..., 0] / t2)


def best_echo(t_long: float, t_short: float) -> float:
    """Час, при якому різниця e^{−t/T_long} − e^{−t/T_short} найбільша."""
    return math.log(t_long / t_short) / (1 / t_short - 1 / t_long)


def repeated(kernel, times: int) -> np.ndarray:
    """Згортка ядра із собою times разів."""
    out = np.array([1.0])
    for _ in range(times):
        out = np.convolve(out, kernel)
    return out


def spread(kernel) -> float:
    """σ симетричного ядра з сумою 1."""
    n = np.arange(len(kernel)) - (len(kernel) - 1) / 2
    return math.sqrt(float((kernel * n**2).sum()))


def rotary_rates(dim: int, base: float = 10000.0) -> np.ndarray:
    """θ_j = base^{−2j/dim}: кутові швидкості dim/2 площин."""
    return base ** (-np.arange(0, dim, 2) / dim)


def rotary(x: np.ndarray, position: float, rates: np.ndarray) -> np.ndarray:
    """e^{position·A}x: пари координат повернуто на кути position·θ_j."""
    c, s = np.cos(position * rates), np.sin(position * rates)
    a, b = x[..., 0::2], x[..., 1::2]
    return np.stack([a * c - b * s, a * s + b * c], axis=-1).reshape(x.shape)
