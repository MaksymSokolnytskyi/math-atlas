"""Лінійні рівняння першого порядку y' = f(x)y + g(x): мультиплікатор, варіація сталої,
функція впливу, вимушені коливання; дози ліків, запізнення сезонів, Adam, броунівський рух."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np
from scipy.integrate import cumulative_simpson, quad

Scalar = Callable[[np.ndarray], np.ndarray]
BOLTZMANN = 1.380649e-23


def multiplier(f: Scalar, period: float) -> float:
    """Мультиплікатор λ = exp ∫₀ᵀ f рівняння y' = f(x)y з T-періодичним f."""
    return math.exp(quad(f, 0, period, limit=200, epsabs=1e-12)[0])


def solution(f: Scalar, g: Scalar, x: np.ndarray, start: float = 0.0) -> np.ndarray:
    """Розв'язок y' = fy + g на рівномірній сітці x, y(x[0]) = start, за формулою (5)."""
    x = np.asarray(x, dtype=float)
    phi = np.exp(cumulative_simpson(np.broadcast_to(f(x), x.shape), x=x, initial=0))
    return phi * (start + cumulative_simpson(g(x) / phi, x=x, initial=0))


def influence(f: Scalar, x, xi: float) -> np.ndarray:
    """Функція впливу G_ξ(x): 0 при x < ξ і exp ∫_ξ^x f при x > ξ."""
    x = np.asarray(x, dtype=float)
    return np.array([math.exp(quad(f, xi, p)[0]) if p > xi else 0.0 for p in x.ravel()]).reshape(
        x.shape
    )


def bump(x, n: float) -> np.ndarray:
    """Прямокутна δ-подібна послідовність: n при |x| < 1/(2n), інакше 0."""
    return np.where(np.abs(x) < 0.5 / n, float(n), 0.0)


def bump_response(x, n: float) -> np.ndarray:
    """Розв'язок y' = y + h_n(x − 1), y(0) = 0 (задача 1, с. 57)."""
    x = np.asarray(x, dtype=float)
    a, b = 1 - 0.5 / n, 1 + 0.5 / n
    return n * np.where(
        x < a, 0.0, np.where(x < b, np.exp(x - a) - 1, np.exp(x - a) - np.exp(x - b))
    )


def periodic_start(f: Scalar, g: Scalar, period: float, n: int = 2001) -> float:
    """Початкове значення єдиного T-періодичного розв'язку: y₀ = C/(1 − λ)."""
    shift = solution(f, g, np.linspace(0, period, n))[-1]
    return float(shift / (1 - multiplier(f, period)))


# ── Задачі ─────────────────────────────────────────────────────────────────────────────────


def dose_level(t, half_life: float, times: Sequence[float], doses: Sequence[float]) -> np.ndarray:
    """Кількість ліків у крові: сума відгуків e^{−k(t − tᵢ)} на миттєві дози."""
    t = np.asarray(t, dtype=float)
    k = math.log(2) / half_life
    return sum(
        np.where(t >= s, d * np.exp(-k * np.maximum(t - s, 0)), 0.0)
        for s, d in zip(times, doses, strict=True)
    )


def relaxation_time(lag: float, period: float) -> float:
    """Стала часу τ рівняння τy' = −y + cos ωt, за якої максимум запізнюється на `lag`."""
    omega = 2 * math.pi / period
    return math.tan(omega * lag) / omega


def damping(tau: float, period: float) -> float:
    """У скільки разів менша амплітуда вимушеного коливання: 1/√(1 + ω²τ²)."""
    return 1 / math.hypot(1, 2 * math.pi * tau / period)


def adam_boost(step, beta1: float = 0.9, beta2: float = 0.999) -> np.ndarray:
    """Крок Adam без виправлення зсуву, у частках правильного, при сталому градієнті."""
    step = np.asarray(step, dtype=float)
    return (1 - beta1**step) / np.sqrt(1 - beta2**step)


def diffusion(radius: float, viscosity: float = 1.0e-3, temperature: float = 293.0) -> float:
    """Коефіцієнт дифузії кульки (Стокс — Ейнштейн): kT/(6πηa)."""
    return BOLTZMANN * temperature / (6 * math.pi * viscosity * radius)


def langevin(
    rng: np.random.Generator, count: int, steps: int, dt: float
) -> tuple[np.ndarray, np.ndarray]:
    """(швидкості, зміщення) для v̇ = −v + поштовхи, одиниці γ = 1, kT/m = 1; форма (count, steps + 1)."""
    keep = math.exp(-dt)
    kicks = rng.normal(scale=math.sqrt(1 - keep**2), size=(count, steps))
    v = np.empty((count, steps + 1))
    v[:, 0] = 0
    for i in range(steps):
        v[:, i + 1] = keep * v[:, i] + kicks[:, i]
    path = np.concatenate(
        [np.zeros((count, 1)), np.cumsum((v[:, 1:] + v[:, :-1]) / 2 * dt, axis=1)], 1
    )
    return v, path
