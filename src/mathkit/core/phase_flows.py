"""Фазові потоки: однопараметричні групи перетворень площини й прямої, проєктивний потік ẋ = x²;
перемішування зсувами, дробові ітерації, імпульсне охолодження атомів, ракета з прискоренням g."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

from mathkit.core.linear_first_order import BOLTZMANN

LIGHT_YEAR_G = 1.0323  # прискорення 9,81 м/с² у світлових роках на рік²
Flow = Callable[[float, np.ndarray], np.ndarray]


# ── Точки площини — масиви (2, …) ───────────────────────────────────────────────────────────


def stretch(alpha: float, beta: float) -> Flow:
    """gᵗ(x, y) = (e^{αt}x, e^{βt}y)."""
    return lambda t, z: np.stack([np.exp(alpha * t) * z[0], np.exp(beta * t) * z[1]])


def rotation(t, z) -> np.ndarray:
    """Потік малих коливань ẋ = y, ẏ = −x: поворот на кут t за годинниковою стрілкою."""
    return np.stack([np.cos(t) * z[0] + np.sin(t) * z[1], np.cos(t) * z[1] - np.sin(t) * z[0]])


def boost(t, z) -> np.ndarray:
    """Потік перевернутого маятника ẋ = y, ẏ = x: гіперболічний поворот."""
    return np.stack([np.cosh(t) * z[0] + np.sinh(t) * z[1], np.sinh(t) * z[0] + np.cosh(t) * z[1]])


def drift(t, z) -> np.ndarray:
    """ẋ = y, ẏ = 0."""
    return np.stack([z[0] + t * z[1], z[1]])


def fall(t, z) -> np.ndarray:
    """ẋ = y, ẏ = 1."""
    return np.stack([z[0] + t * z[1] + t**2 / 2, z[1] + t])


def sine_shear(t, z) -> np.ndarray:
    """ẋ = sin y, ẏ = 0."""
    return np.stack([z[0] + t * np.sin(z[1]), z[1]])


def push_through(field: Callable, z: np.ndarray, t: float, steps: int = 60) -> np.ndarray:
    """Чисельний потік поля `field(z)` (RK4) для хмари точок."""
    z, h = np.array(z, dtype=float), t / steps
    for _ in range(steps):
        a = field(z)
        b = field(z + h / 2 * a)
        c = field(z + h / 2 * b)
        z = z + h / 6 * (a + 2 * b + 2 * c + field(z + h * c))
    return z


def area(outline: np.ndarray) -> float:
    """Орієнтована площа многокутника (формула шнурків)."""
    x, y = outline
    return float((x * np.roll(y, -1) - y * np.roll(x, -1)).sum() / 2)


def cat(n: int = 60) -> list[np.ndarray]:
    """Мордочка кота: контур, два ока, ніс — у квадраті приблизно [−1, 1]²."""
    turn = np.linspace(0.62, -np.pi - 0.62, n)
    jaw = np.stack([0.8 * np.cos(turn), 0.75 * np.sin(turn)])
    ears = _dense(
        np.array([jaw[:, -1], (-0.68, 1.0), (-0.3, 0.64), (0.3, 0.64), (0.68, 1.0), jaw[:, 0]]).T,
        12,
    )
    face = np.concatenate([jaw, ears[:, 1:]], 1)
    ring = np.linspace(0, 2 * np.pi, 24)
    eyes = [np.stack([s * 0.3 + 0.11 * np.cos(ring), 0.17 + 0.15 * np.sin(ring)]) for s in (-1, 1)]
    nose = _dense(np.array([[-0.1, 0.1, 0.0, -0.1], [-0.15, -0.15, -0.3, -0.15]]), 6)
    return [face, *eyes, nose]


def _dense(corners: np.ndarray, n: int) -> np.ndarray:
    s = np.linspace(0, corners.shape[1] - 1, n * (corners.shape[1] - 1) + 1)
    return np.stack([np.interp(s, np.arange(corners.shape[1]), c) for c in corners])


# ── Пряма й проєктивна пряма ───────────────────────────────────────────────────────────────


def projective(t, x) -> np.ndarray:
    """gᵗx = x/(1 − tx) — «потік» ẋ = x²; на звичайній прямій визначений не всюди."""
    return np.asarray(x, dtype=float) / (1 - t * np.asarray(x, dtype=float))


def on_circle(x) -> np.ndarray:
    """Точка проєктивної прямої як точка кола: стереографічна проєкція з верхньої точки (0, 1)."""
    x = np.asarray(x, dtype=float)
    return np.stack([2 * x, x**2 - 1]) / (x**2 + 1)


def projective_on_circle(t, angle) -> np.ndarray:
    """Той самий потік у координаті кола: x = ctg(θ/2) переходить у x/(1 − tx), формула — без ділення на 0."""
    c, s = np.cos(np.asarray(angle) / 2), np.sin(np.asarray(angle) / 2)
    return 2 * np.arctan2(s - t * c, c)


def affine_iterate(a: float, b: float, t, x) -> np.ndarray:
    """Дробова ітерація x ↦ ax + b (a > 0, a ≠ 1): aᵗ(x − p) + p, p = b/(1 − a)."""
    p = b / (1 - a)
    return a ** np.asarray(t, dtype=float) * (np.asarray(x) - p) + p


# ── Задачі ─────────────────────────────────────────────────────────────────────────────────


def alternate(z: np.ndarray, strength: float, rounds: int) -> np.ndarray:
    """По черзі: зсув ẋ = sin y, потім ẏ = sin x, кожен протягом часу `strength`."""
    z = np.array(z, dtype=float)
    for _ in range(rounds):
        z = np.stack([z[0] + strength * np.sin(z[1]), z[1]])
        z = np.stack([z[0], z[1] + strength * np.sin(z[0])])
    return z


def stretching_rate(strength: float, rounds: int, count: int, rng: np.random.Generator) -> float:
    """Середній логарифм розтягу за один раунд `alternate` (показник Ляпунова)."""
    z = rng.uniform(0, 2 * np.pi, size=(2, count))
    v = np.stack([np.ones(count), np.zeros(count)])
    total = 0.0
    for _ in range(rounds):
        v = np.stack([v[0] + strength * np.cos(z[1]) * v[1], v[1]])
        z = np.stack([z[0] + strength * np.sin(z[1]), z[1]])
        v = np.stack([v[0], v[1] + strength * np.cos(z[0]) * v[0]])
        z = np.stack([z[0], z[1] + strength * np.sin(z[0])])
        size = np.hypot(*v)
        total += np.log(size).mean()
        v = v / size
    return total / rounds


def kick_cooling(size: float, temperature: float, mass: float, time: float) -> tuple[float, float]:
    """(розмір хмари після розльоту, температура після вирівнювального поштовху)."""
    spread = math.sqrt(BOLTZMANN * temperature / mass)
    grown = math.hypot(size, spread * time)
    return grown, temperature * (size / grown) ** 2


def rocket(proper_time, accel: float = LIGHT_YEAR_G) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(швидкість/c, шлях у св. роках, земний час у роках) після розгону за власний час `proper_time`."""
    s = accel * np.asarray(proper_time, dtype=float)
    return np.tanh(s), (np.cosh(s) - 1) / accel, np.sinh(s) / accel


def crew_time(distance: float, accel: float = LIGHT_YEAR_G) -> float:
    """Власний час польоту на `distance` св. років: пів дороги розгін, пів — гальмування."""
    return 2 / accel * math.acosh(1 + accel * distance / 2)
