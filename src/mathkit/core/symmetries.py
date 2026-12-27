"""Симетрії й подібність: однорідні та квазіоднорідні рівняння, σ-процес, інтегрувальний множник Лі;
вибух за фотографіями, крок на Місяці, чирп злиття чорних дір, нормалізовані ваги з weight decay."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

GRAVITY = 9.81
SUN_SECONDS = 4.925491e-6  # GM☉/c³, с
KILOTON = 4.184e12  # Дж

# ── Однорідні та квазіоднорідні рівняння ───────────────────────────────────────────────────


def homogeneous_curve(x, c: float) -> np.ndarray:
    """Розв'язок dy/dx = 2y/x + y²/x² (с. 81, задача 3): v = y/x, v/(1 + v) = cx."""
    x = np.asarray(x, dtype=float)
    return c * x**2 / (1 - c * x)


def newton_degree(monomials: list[tuple[int, int]], alpha: float, beta: float) -> set[float]:
    """Квазіоднорідні степені мономів xᵖy^q за ваг deg x = α, deg y = β."""
    return {round(alpha * p + beta * q, 12) for p, q in monomials}


def euler_field(f: Callable, weights, x, h: float = 1e-6) -> float:
    """Σ α_i x_i ∂f/∂x_i у точці x — похідна вздовж квазіоднорідного ейлерового поля."""
    x, weights = np.asarray(x, dtype=float), np.asarray(weights, dtype=float)
    return float((f(*(x * np.exp(weights * h))) - f(*(x * np.exp(-weights * h)))) / (2 * h))


def lie_multiplier(p: Callable, q: Callable, xi: Callable, eta: Callable) -> Callable:
    """Інтегрувальний множник форми q dy − p dx, якщо ξ∂ₓ + η∂_y — симетрія поля напрямів."""
    return lambda x, y: 1 / (q(x, y) * eta(x, y) - p(x, y) * xi(x, y))


def curl(p: Callable, q: Callable, factor: Callable, x: float, y: float, h: float = 1e-5) -> float:
    """∂ₓ(μq) + ∂_y(μp): нуль ⇔ μ(q dy − p dx) — повний диференціал."""

    def a(x, y):
        return factor(x, y) * q(x, y)

    def b(x, y):
        return factor(x, y) * p(x, y)

    return (a(x + h, y) - a(x - h, y) + b(x, y + h) - b(x, y - h)) / (2 * h)


# ── Роздуття (σ-процес) ────────────────────────────────────────────────────────────────────


def moebius(radius, angle, big: float = 2.0) -> np.ndarray:
    """Точка поверхні Σ: (пряма під кутом `angle`, точка на ній з координатою `radius`)."""
    radius, angle = np.asarray(radius, dtype=float), np.asarray(angle, dtype=float)
    out = big + radius * np.cos(angle)
    return np.stack([out * np.cos(2 * angle), out * np.sin(2 * angle), radius * np.sin(angle)])


# ── Подібність ────────────────────────────────────────────────────────────────────────────


def power_period(amplitude: float, power: float, steps: int = 4000) -> float:
    """Період ẍ = −x|x|^{power−1}: 4∫₀ᴬ dx/v; підстановка x = A(1 − s²) знімає особливість."""
    s = (np.arange(steps) + 0.5) / steps
    u = 1 - s**2
    speed = np.sqrt(2 / (power + 1) * (1 - u ** (power + 1)))
    return float(4 * amplitude ** ((1 - power) / 2) * np.mean(2 * s / speed))


def orbit(size: float, ecc: float, t) -> np.ndarray:
    """Кеплерова орбіта (μ = 1) з великою піввіссю `size`; початок — у перигелії."""
    m = np.asarray(t, dtype=float) / size**1.5
    e = m + ecc * np.sin(m)
    for _ in range(12):
        e = e - (e - ecc * np.sin(e) - m) / (1 - ecc * np.cos(e))
    return size * np.stack([np.cos(e) - ecc, math.sqrt(1 - ecc**2) * np.sin(e)])


def freezing_depth(known: float, ratio: float) -> float:
    """Глибина промерзання, коли період коливань температури менший у `ratio` разів."""
    return known / math.sqrt(ratio)


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def blast_energy(radius: float, time: float, density: float = 1.25) -> float:
    """E = ρR⁵/t² (безрозмірну сталу взято рівною 1)."""
    return density * radius**5 / time**2


def walking_limit(leg: float, gravity: float = GRAVITY, froude: float = 0.5) -> float:
    """Швидкість, за якої v²/(g·нога) сягає `froude`: перехід від ходи до бігу."""
    return math.sqrt(froude * gravity * leg)


def chirp_frequency(tau, chirp_mass: float) -> np.ndarray:
    """Частота гравітаційної хвилі за `tau` секунд до злиття; маса — у сонячних."""
    m = chirp_mass * SUN_SECONDS
    return (5 / (256 * np.asarray(tau, dtype=float))) ** 0.375 * m ** (-0.625) / math.pi


def chirp_mass(f1: float, f2: float, elapsed: float) -> float:
    """Чирп-маса (у сонячних) за двома частотами та проміжком між ними."""
    rate = (f1 ** (-8 / 3) - f2 ** (-8 / 3)) / elapsed
    return (5 * rate / (256 * math.pi ** (8 / 3))) ** 0.6 / SUN_SECONDS


def normalized_training(
    rate: float, decay: float, start: float, steps: int, rng: np.random.Generator, size: int = 200
):
    """SGD з weight decay на функції, що не залежить від довжини w: (норми, кути повороту за крок)."""
    w = rng.normal(size=size)
    w *= start / np.linalg.norm(w)
    norms, turns = [np.linalg.norm(w)], []
    for _ in range(steps):
        noise = rng.normal(size=size) / math.sqrt(size)
        noise -= (noise @ w) / (w @ w) * w  # тотожність Ейлера: ∇L ⟂ w
        new = (1 - rate * decay) * w - rate * noise / np.linalg.norm(w)
        cos = (new @ w) / (np.linalg.norm(new) * np.linalg.norm(w))
        turns.append(math.acos(min(1.0, cos)))
        w = new
        norms.append(np.linalg.norm(w))
    return np.array(norms), np.array(turns)
