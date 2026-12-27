"""Диференційовність над ℝ і над ℂ (Шварц, гл. VII §1): похідні ∂/∂z і ∂/∂z̄, коефіцієнт Бельтрамі,
спряжена гармонічна; прикладне — крило Жуковського, рівень Ландау, картографія, відновлення фази."""

from __future__ import annotations

import cmath
import math
from collections.abc import Callable

import numpy as np

Function = Callable[[np.ndarray], np.ndarray]


def wirtinger(f: Function, z, h: float = 1e-5):
    """(∂f/∂z, ∂f/∂z̄) за формулами (VII, 1; 11), центральними різницями."""
    fx = (f(z + h) - f(z - h)) / (2 * h)
    fy = (f(z + 1j * h) - f(z - 1j * h)) / (2 * h)
    return (fx - 1j * fy) / 2, (fx + 1j * fy) / 2


def split(m: np.ndarray) -> tuple[complex, complex]:
    """ℝ-лінійне відображення площини як αz + βz̄; ℂ-лінійне ⇔ β = 0."""
    (a, b), (c, d) = m
    return complex(a + d, c - b) / 2, complex(a - d, c + b) / 2


def laplacian(f: Function, z, h: float = 1e-3):
    return (f(z + h) + f(z - h) + f(z + 1j * h) + f(z - 1j * h) - 4 * f(z)) / h**2


def conjugate_harmonic(p: Function, path: np.ndarray) -> np.ndarray:
    """Q уздовж шляху: Q = ∫ (−P_y dx + P_x dy), Q(початок) = 0; методом трапецій."""
    h = 1e-5
    px = (p(path + h) - p(path - h)) / (2 * h)
    py = (p(path + 1j * h) - p(path - 1j * h)) / (2 * h)
    dz = np.diff(path)
    step = -(py[1:] + py[:-1]) / 2 * dz.real + (px[1:] + px[:-1]) / 2 * dz.imag
    return np.concatenate([[0], np.cumsum(step)])


# ── Крило Жуковського ───────────────────────────────────────────────────────────────────────


class Wing:
    """Обтікання профілю z = ζ + 1/ζ: коло з центром c проходить через ζ = 1 (гостра кромка)."""

    def __init__(self, centre: complex = -0.1 + 0.12j, attack: float = 0.12, kutta: bool = True):
        self.c, self.a = centre, attack
        self.r = abs(1 - centre)
        self.beta = math.asin(centre.imag / self.r)
        self.circulation = 4 * math.pi * self.r * math.sin(attack + self.beta) if kutta else 0.0

    def outline(self, n: int = 400) -> np.ndarray:
        s = self.c + self.r * np.exp(1j * (np.linspace(0, 2 * np.pi, n) - self.beta))
        return s + 1 / s

    def potential(self, s):
        """Комплексний потенціал W(ζ); Re W — потенціал, Im W — функція течії."""
        u = s - self.c
        e = cmath.exp(-1j * self.a)
        return e * u + self.r**2 / (e * u) + 1j * self.circulation / (2 * np.pi) * np.log(u)

    def slope(self, s):
        """dW/dζ."""
        u = s - self.c
        e = cmath.exp(-1j * self.a)
        return e - self.r**2 / (e * u**2) + 1j * self.circulation / (2 * np.pi * u)

    def to_circle(self, z):
        """Обернене до ζ + 1/ζ зовні кола."""
        root = np.sqrt(np.asarray(z, complex) ** 2 - 4)
        a, b = (z + root) / 2, (z - root) / 2
        return np.where(abs(a - self.c) >= abs(b - self.c), a, b)

    def velocity(self, s):
        """Швидкість у площині z: спряжена до dW/dz."""
        return np.conj(self.slope(s) / (1 - 1 / s**2))

    def drift(self, s, dt: float):
        """Крок Рунге — Кутти частинки, записаної в площині ζ."""

        def rate(q):
            return np.conj(self.slope(q)) / abs(1 - 1 / q**2) ** 2

        k1 = rate(s)
        k2 = rate(s + dt / 2 * k1)
        k3 = rate(s + dt / 2 * k2)
        k4 = rate(s + dt * k3)
        out = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        u = out - self.c
        return self.c + u * np.maximum(1, (self.r + 1e-4) / abs(u))

    def force(self, n: int = 200_000) -> complex:
        """Сила тиску на профіль (ρ = U = 1): −∮ p·(зовнішня нормаль) dl, p = (1 − |v|²)/2."""
        t = (np.arange(n) + 0.5) / n * 2 * np.pi - self.beta
        s = self.c + self.r * np.exp(1j * t)
        dz = (1 - 1 / s**2) * 1j * self.r * np.exp(1j * t) * (2 * np.pi / n)
        pressure = (1 - abs(self.velocity(s)) ** 2) / 2
        return complex((pressure * 1j * dz).sum())


# ── Найнижчий рівень Ландау ─────────────────────────────────────────────────────────────────


def landau_density(m: int, r: np.ndarray) -> np.ndarray:
    """|ψ_m|² для ψ_m ∝ zᵐ exp(−|z|²/4), нормовано на 1; довжина — магнітна."""
    x = r**2 / 2
    return np.exp(m * np.log(np.maximum(x, 1e-300)) - x - math.lgamma(m + 1)) / (2 * np.pi)


def lowering(f: Function, z):
    """a ψ = √2 (∂/∂z̄ + z/4) ψ для ψ = f·exp(−|z|²/4)."""

    def psi(w):
        return f(w) * np.exp(-(abs(w) ** 2) / 4)

    return math.sqrt(2) * (wirtinger(psi, z)[1] + z / 4 * psi(z))


# ── Картографія ─────────────────────────────────────────────────────────────────────────────


def mercator(lat):
    """Ордината Меркатора: розв'язок ψ′ = 1/cos φ, ψ(0) = 0."""
    return np.log(np.tan(np.pi / 4 + np.asarray(lat) / 2))


CYLINDERS = {
    "mercator": (mercator, lambda lat: 1 / np.cos(lat)),
    "plate": (lambda lat: np.asarray(lat, float), lambda lat: np.ones_like(np.asarray(lat, float))),
    "equal_area": (np.sin, np.cos),
}


def tissot(name: str, lat: float) -> tuple[float, float, float]:
    """Розтяги вздовж паралелі й меридіана та |μ| = |∂f/∂z̄| / |∂f/∂z| для циліндричної проєкції."""
    k, h = 1 / math.cos(lat), float(CYLINDERS[name][1](lat))
    return k, h, abs(k - h) / (k + h)


# ── Відновлення фази ────────────────────────────────────────────────────────────────────────


def coded_masks(rng: np.random.Generator, count: int, shape: tuple[int, int]) -> np.ndarray:
    """Маски 1, −1, i, −i."""
    return np.array([1, -1, 1j, -1j])[rng.integers(0, 4, (count, *shape))]


def intensities(x: np.ndarray, masks: np.ndarray) -> np.ndarray:
    """|F(d·x)|² — те, що бачить камера; фаза втрачена."""
    return abs(np.fft.fft2(masks * x, norm="ortho")) ** 2


def retrieval_gradient(z: np.ndarray, masks: np.ndarray, y: np.ndarray) -> tuple[float, np.ndarray]:
    """L = ½·середнє (|Az|² − y)² і ∂L/∂z̄."""
    az = np.fft.fft2(masks * z, norm="ortho")
    gap = abs(az) ** 2 - y
    back = np.fft.ifft2(gap * az, norm="ortho") * masks.conj()
    return float((gap**2).sum() / (2 * len(masks))), back.sum(0) / len(masks)


def wirtinger_flow(masks: np.ndarray, y: np.ndarray, steps: int, rng) -> list[np.ndarray]:
    """Спуск z ← z − μ ∂L/∂z̄ від головного власного вектора (степеневий метод)."""
    power = y.sum() / len(masks)
    z = rng.normal(size=y.shape[1:]) + 1j * rng.normal(size=y.shape[1:])
    for _ in range(60):
        z = (
            np.fft.ifft2(y * np.fft.fft2(masks * z, norm="ortho"), norm="ortho") * masks.conj()
        ).sum(0)
        z /= np.linalg.norm(z)
    z *= math.sqrt(power)
    out = [z]
    for k in range(steps):
        rate = min(k / 40, 1) * 0.8 / y.max()
        z = z - rate * retrieval_gradient(z, masks, y)[1]
        out.append(z)
    return out


def align(z: np.ndarray, x: np.ndarray) -> np.ndarray:
    """Прибрати спільну фазу, якої камера не бачить."""
    c = np.vdot(z, x)
    return z * c / abs(c)
