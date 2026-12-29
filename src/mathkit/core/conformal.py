"""Функції комплексної змінної (Шабат, ч. 1, §2): похідна за напрямком, гілка кореня з розрізом уздовж [0, ∞),
течія над перешкодою, комплексний крок; прикладне — розбаланс приймача, картографічна сітка, шпунтова стінка,
магніт прискорювача."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

from mathkit.core.complex_diff import wirtinger

Function = Callable[[np.ndarray], np.ndarray]


def directional_derivative(f: Function, z: complex, angle) -> np.ndarray:
    """Границя Δf/Δz, коли arg Δz → angle: ∂f/∂z + ∂f/∂z̄·e^{−2iθ}, формула (10) п. 6."""
    a, b = wirtinger(f, z)
    return a + b * np.exp(-2j * np.asarray(angle))


def upper_root(z) -> np.ndarray:
    """Корінь із 0 ≤ arg z < 2π: плоска площина з розрізом [0, ∞) → верхня півплощина."""
    w = np.sqrt(np.asarray(z, dtype=complex))
    return np.where(w.imag < 0, -w, w)


def complex_step(f: Function, x, h: float = 1e-20):
    """f′(x) = Im f(x + ih)/h: похідна в напрямку уявної осі, без віднімання близьких чисел."""
    return np.imag(f(np.asarray(x) + 1j * h)) / h


# ── Течія над перешкодою висоти h ───────────────────────────────────────────────────────────


def over_wall(z, h: float) -> np.ndarray:
    """Комплексний потенціал (17): w = √(z² + h²), верхня півплощина без [0, ih] → верхня півплощина.

    z² + h² = (z − ih)(z + ih); корені множників беремо з розрізом, що йде вниз від ±ih, тому лівий і
    правий боки стінки дістають свої значення.
    """
    z = np.asarray(z, dtype=complex)
    turn = np.exp(0.25j * np.pi)  # √(−i·s)·e^{iπ/4} = √s з розрізом уздовж від'ємної уявної півосі
    return np.sqrt(-1j * (z - 1j * h)) * turn * np.sqrt(-1j * (z + 1j * h)) * turn


def wall_velocity(z, h: float) -> np.ndarray:
    """V = спряжене до dw/dz = z/√(z² + h²), формула (16)."""
    return np.conj(z / over_wall(z, h))


def streamline(x, level: float, h: float):
    """(18): лінія течії ψ = level."""
    return level * np.sqrt(1 + h**2 / (np.asarray(x) ** 2 + level**2))


# ── Приймач із розбалансом: y = αx + βx̄ ─────────────────────────────────────────────────────


def imbalance(gain: float, phase: float) -> tuple[complex, complex]:
    """(α, β) для уявного каналу з підсиленням gain і зсувом фази phase."""
    turn = np.exp(1j * phase)
    return complex((1 + gain / turn) / 2), complex((1 - gain * turn) / 2)


def image_rejection(a: complex, b: complex) -> float:
    """Наскільки дзеркальний сигнал слабший за корисний, у децибелах."""
    return 20 * math.log10(abs(a) / abs(b))


def mirror_share(y: np.ndarray) -> complex:
    """c = β/ᾱ навмання, лише з прийнятого сигналу: E y²/E|y|² = 2c/(1 + |c|²), якщо E x² = 0."""
    r = np.mean(y**2) / np.mean(np.abs(y) ** 2)
    return complex(r / (1 + math.sqrt(max(0.0, 1 - abs(r) ** 2))))


def unmix(y: np.ndarray, c: complex) -> np.ndarray:
    """y − cȳ = (α − |β|²/ᾱ)·x, якщо c = β/ᾱ."""
    return y - c * np.conj(y)


# ── Поперечна проєкція Меркатора на кулі ────────────────────────────────────────────────────


def isometric(lat, lon) -> np.ndarray:
    """ζ = q + iλ, q = ln tg(π/4 + φ/2): конформна координата на кулі, ds = cos φ·|dζ|. Кути в радіанах."""
    return np.arctanh(np.sin(lat)) + 1j * np.asarray(lon)


def transverse_mercator(lat, lon) -> np.ndarray:
    """Північ + i·схід у радіусах кулі: 2 arctg th(ζ/2); осьовий меридіан λ = 0 — без спотворень."""
    return 2 * np.arctan(np.tanh(isometric(lat, lon) / 2))


def grid_factors(lat, lon):
    """(масштаб, збіжність меридіанів): |f′(ζ)|/cos φ і arg f′(ζ), де f′(ζ) = 1/ch ζ."""
    slope = 1 / np.cosh(isometric(lat, lon))
    return np.abs(slope) / np.cos(lat), np.angle(slope)


# ── Фільтрація під шпунтовою стінкою ────────────────────────────────────────────────────────


def seepage(z, depth: float) -> np.ndarray:
    """f = arcsin(√(z² + s²)/s): півплощина ґрунту без стінки [0, is] → півсмуга |Re f| < π/2, Im f > 0."""
    s = over_wall(z, depth) / depth
    return np.arcsin(s.real + 1j * np.maximum(s.imag, 0.0))


def head(z, depth: float, drop: float) -> np.ndarray:
    """Напір: drop на поверхні ліворуч від стінки, 0 — праворуч."""
    return drop * (0.5 - seepage(z, depth).real / math.pi)


def exit_gradient(x, depth: float, drop: float):
    """Градієнт напору на поверхні праворуч, на відстані x від стінки."""
    return drop / (math.pi * np.hypot(x, depth))


# ── Магніт прискорювача: F = B_y + iB_x голоморфна ─────────────────────────────────────────


def multipoles(values: np.ndarray, radius: float) -> np.ndarray:
    """Коефіцієнти c_n многочлена F(z) = Σ c_n zⁿ за значеннями в n рівновіддалених точках кола."""
    values = np.asarray(values, dtype=complex)
    return np.fft.fft(values) / len(values) / radius ** np.arange(len(values))


def magnet_axis(c: np.ndarray) -> complex:
    """Де поле нульове: корінь F, найближчий до центра (Ньютон від −c₀/c₁)."""
    p = np.polynomial.Polynomial(c)
    z = -c[0] / c[1]
    for _ in range(20):
        z = z - p(z) / p.deriv()(z)
    return complex(z)
