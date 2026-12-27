"""Випрямлення: явні випрямляючі координати, ряди Ньютона, перетворення за час від t₀ до t, теорія збурень;
розбіжний ряд Ейлера, маятниковий годинник, димовий слід, межа прогнозу."""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping

import numpy as np
from scipy.integrate import quad

# ── Випрямляючі координати ─────────────────────────────────────────────────────────────────


def straighten_affine(t, x) -> np.ndarray:
    """ẋ = x + t: y = (x + t + 1)e^{−t} стале вздовж розв'язків; час не змінюється."""
    return (np.asarray(x) + np.asarray(t) + 1) * np.exp(-np.asarray(t))


def two_branches(t, c: float) -> np.ndarray:
    """Розв'язки ẋ = −2tx²: x = 1/(t² + c); при c ↓ 0 границею є одразу дві криві."""
    return 1 / (np.asarray(t, dtype=float) ** 2 + c)


def straighten_box(z) -> np.ndarray:
    """Поле x₁∂₁ + (1 − x₁²)∂₂ у координатах ξ = x₂ + x₁²/2, η = x₁e^{−ξ} має вигляд ∂_ξ."""
    xi = z[1] + z[0] ** 2 / 2
    return np.stack([xi, z[0] * np.exp(-xi)])


def unstraighten_box(w) -> np.ndarray:
    """Обернене до `straighten_box`: воно задане на всій площині."""
    x = w[1] * np.exp(w[0])
    return np.stack([x, w[0] - x**2 / 2])


def contact_defect(
    alpha: Callable[[np.ndarray], np.ndarray], x: np.ndarray, h: float = 1e-5
) -> float:
    """(α, rot α) у точці x: нуль ⇔ поле площин α = 0 дотикається до сім'ї поверхонь."""
    jac = np.stack([(alpha(x + h * e) - alpha(x - h * e)) / (2 * h) for e in np.eye(3)], axis=1)
    curl = np.array([jac[2, 1] - jac[1, 2], jac[0, 2] - jac[2, 0], jac[1, 0] - jac[0, 1]])
    return float(alpha(x) @ curl)


# ── Ряди Ньютона ──────────────────────────────────────────────────────────────────────────


def newton_coefficients(
    field: Mapping[tuple[int, int], float], x0: float, order: int
) -> np.ndarray:
    """Коефіцієнти ряду розв'язку ẋ = Σ a_{ij} tⁱxʲ, x(0) = x₀: (k + 1)φ_{k+1} — коефіцієнт правої частини."""
    phi = np.zeros(order + 1)
    phi[0] = x0
    for k in range(order):
        total = 0.0
        for (i, j), a in field.items():
            power = np.zeros(k + 1)
            power[0] = 1.0
            for _ in range(j):
                power = np.convolve(power, phi[: k + 1])[: k + 1]
            if i <= k:
                total += a * power[k - i]
        phi[k + 1] = total / (k + 1)
    return phi


# ── Перетворення за час від t₀ до t ───────────────────────────────────────────────────────


def transition(field: Callable, z, t0: float, t1: float, steps: int = 400) -> np.ndarray:
    """g_{t₀}^{t₁} для ż = field(t, z), застосоване до масиву точок (RK4)."""
    z, t, h = np.array(z, dtype=float), t0, (t1 - t0) / steps
    for _ in range(steps):
        a = np.asarray(field(t, z))
        b = np.asarray(field(t + h / 2, z + h / 2 * a))
        c = np.asarray(field(t + h / 2, z + h / 2 * b))
        z = z + h / 6 * (a + 2 * b + 2 * c + np.asarray(field(t + h, z + h * c)))
        t += h
    return z


def driven(t, z) -> np.ndarray:
    """Кулька у двох ямах, яку розгойдують: ẍ = x − x³ + 0,3 cos t."""
    return np.stack([z[1], z[0] - z[0] ** 3 + 0.3 * np.cos(t) + 0 * z[0]])


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def euler_partial(t: float, terms: int) -> float:
    """Σ_{k=1}^{terms} (−1)^{k−1}(k − 1)! tᵏ."""
    total, term = 0.0, t
    for k in range(1, terms + 1):
        total += term
        term *= -k * t
    return total


def euler_exact(t: float) -> float:
    """Розв'язок t²ẏ = t − y, y(0) = 0: ∫₀^∞ e^{−s} t/(1 + ts) ds."""
    return quad(lambda s: math.exp(-s) * t / (1 + t * s), 0, np.inf, epsabs=1e-13, epsrel=1e-13)[0]


def pendulum_period(amplitude: float) -> float:
    """Період θ̈ = −sin θ з розмахом `amplitude` (арифметико-геометричне середнє)."""
    a, b = 1.0, math.cos(amplitude / 2)
    for _ in range(30):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return 2 * math.pi / a


def plume(now: float, age, wind: float, side: float, omega: float) -> np.ndarray:
    """Де зараз дим, випущений `age` секунд тому; вітер (wind, side·cos ωt)."""
    age = np.asarray(age, dtype=float)
    return np.stack(
        [wind * age, side / omega * (np.sin(omega * now) - np.sin(omega * (now - age)))]
    )


def lorenz(_t, z) -> np.ndarray:
    """Система Лоренца (10, 28, 8/3)."""
    return np.stack([10 * (z[1] - z[0]), z[0] * (28 - z[2]) - z[1], z[0] * z[1] - 8 / 3 * z[2]])


def lorenz_rate(total: float = 60.0, count: int = 60, seed: int = 0) -> float:
    """Середня швидкість росту малого відхилення (рівняння у варіаціях)."""
    rng = np.random.default_rng(seed)
    z = transition(
        lorenz, rng.normal(size=(3, count)) + np.array([[1.0], [1.0], [20.0]]), 0, 15, 3000
    )

    def pair(t, w):
        x, v = w[:3], w[3:]
        dv = np.stack(
            [
                10 * (v[1] - v[0]),
                v[0] * (28 - x[2]) - x[0] * v[2] - v[1],
                v[0] * x[1] + x[0] * v[1] - 8 / 3 * v[2],
            ]
        )
        return np.concatenate([lorenz(t, x), dv])

    w = np.concatenate([z, rng.normal(size=(3, count))])
    logs, pieces = 0.0, int(total)
    for k in range(pieces + 5):
        w = transition(pair, w, 0, 1, 200)
        size = np.linalg.norm(w[3:], axis=0)
        if k >= 5:
            logs += np.log(size).mean()
        w[3:] /= size
    return logs / pieces
