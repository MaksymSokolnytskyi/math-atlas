"""Сім'ї функцій: рівностепенева неперервність, ε-ентропія, стійкість схем, ітерації, нулі.

* `follow`, `replay` — код кривої з обмеженою швидкістю зміни: один біт на крок (ентропія Колмогорова);
* `upwind`, `upwind_norm` — різницева схема для переносу і норма її степеня;
* `newton_basin`, `uncertain_share` — корінь, до якого веде метод Ньютона для z³ = 1, і частка точок,
  для яких відповідь залежить від похибки початку;
* `sign_roots`, `zeros_bound` — корені многочленів із коефіцієнтами ±1 і межа для кількості нулів
  обмеженої голоморфної функції в меншому крузі.
"""

from __future__ import annotations

import itertools

import numpy as np

CUBE_ROOTS = np.exp(2j * np.pi * np.arange(3) / 3)


def follow(samples, eps: float):
    """Біти для значень f(τ), f(2τ), … кривої з f(0) = 0 і |f′| ≤ ε/τ: +1 — вгору, −1 — вниз."""
    centre, bits = 0.0, []
    for value in samples:
        bits.append(1 if value >= centre else -1)
        centre += bits[-1] * eps
    return np.array(bits)


def replay(bits, eps: float):
    """Вузли ламаної, відновленої за бітами."""
    return np.concatenate([[0.0], eps * np.cumsum(bits)])


def upwind(u, ratio: float, steps: int):
    """uⱼ ← (1 − λ)uⱼ + λuⱼ₋₁ на періодичній сітці, λ = c·Δt/Δx."""
    u = np.array(u, dtype=float)
    for _ in range(steps):
        u = (1 - ratio) * u + ratio * np.roll(u, 1)
    return u


def upwind_norm(ratio: float, steps: int) -> float:
    """Норма n кроків у максимум-нормі: (|1 − λ| + λ)ⁿ."""
    return (abs(1 - ratio) + ratio) ** steps


def newton_basin(z, steps: int = 60):
    """Номер кореня z³ = 1, до якого збігається метод Ньютона, і час збіжності; −1 — не встиг."""
    z = np.array(z, dtype=complex)
    time = np.full(z.shape, steps, dtype=float)
    for k in range(steps):
        with np.errstate(all="ignore"):
            z = z - (z**3 - 1) / (3 * z**2)
        gap = np.abs(z[..., None] - CUBE_ROOTS).min(-1)
        time = np.where((gap < 1e-3) & (time == steps), k, time)
    gaps = np.abs(z[..., None] - CUBE_ROOTS)
    gaps = np.where(np.isfinite(gaps), gaps, np.inf)
    return np.where(gaps.min(-1) < 1e-3, gaps.argmin(-1), -1), time


def uncertain_share(eps: float, count: int, rng) -> float:
    """Частка точок квадрата [−1, 1]², у яких зсув початку на ε в один із чотирьох боків міняє корінь."""
    z = rng.uniform(-1, 1, count) + 1j * rng.uniform(-1, 1, count)
    base = newton_basin(z)[0]
    changed = np.zeros(count, bool)
    for shift in (1, -1, 1j, -1j):
        changed |= newton_basin(z + eps * shift)[0] != base
    return float(changed.mean())


def sign_roots(degree: int):
    """Корені всіх многочленів степеня n з коефіцієнтами ±1 і старшим коефіцієнтом 1."""
    signs = np.array(list(itertools.product((1.0, -1.0), repeat=degree)))
    matrices = np.zeros((len(signs), degree, degree))
    matrices[:, 0, :] = -signs
    matrices[:, np.arange(1, degree), np.arange(degree - 1)] = 1
    return np.linalg.eigvals(matrices)


def zeros_bound(radius: float) -> float:
    """Межа для кількості нулів у |z| ≤ r многочлена з коефіцієнтами ±1, найкраща за R."""
    outer = np.linspace(radius, 1, 4001)[1:-1]
    return float((-np.log(1 - outer) / np.log(outer / radius)).min())
