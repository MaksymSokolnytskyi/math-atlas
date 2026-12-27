"""Лишки, ряди Лорана й розклади мероморфних функцій (Шварц, гл. VII §4): коефіцієнти з кола,
кількість коренів, ряди простих дробів, кільцевий полімер, петля з затримкою, вихори, вітки."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

TAU = 2 * np.pi

# ── Лоран, лишок, логарифмічний лишок ───────────────────────────────────────────────────────


def laurent(f: Callable, a: complex, radius: float, orders, count: int = 256) -> np.ndarray:
    """Коефіцієнти c_n (VII, 4; 2) за count точками кола |z − a| = radius."""
    w = np.exp(1j * TAU * np.arange(count) / count)
    v = f(a + radius * w)
    return np.array([(v * w ** (-n)).mean() / radius**n for n in orders])


def residue(f: Callable, a: complex, radius: float, count: int = 256) -> complex:
    return complex(laurent(f, a, radius, [-1], count)[0])


def moments(f: Callable, df: Callable, a: complex, radius: float, top: int, count: int = 512):
    """(VII, 4; 32) для Φ = (z − a)^k, k = 0…top: суми степенів коренів мінус полюсів у крузі."""
    w = radius * np.exp(1j * TAU * np.arange(count) / count)
    q = df(a + w) / f(a + w)
    return np.array([(q * w ** (k + 1)).mean() for k in range(top + 1)])


def roots_inside(f: Callable, df: Callable, a: complex, radius: float, count: int = 512):
    """Усі корені голоморфної f у крузі: кількість і суми степенів → многочлен (Ньютон)."""
    n = round(float(moments(f, df, a, radius, 0, count)[0].real))
    s = moments(f, df, a, radius, n, count)
    e = [1.0 + 0j]
    for k in range(1, n + 1):
        e.append(sum((-1) ** (j - 1) * e[k - j] * s[j] for j in range(1, k + 1)) / k)
    return a + np.roots([(-1) ** k * c for k, c in enumerate(e)])


# ── Розклади ────────────────────────────────────────────────────────────────────────────────


def cot_sum(z, terms: int) -> np.ndarray:
    """Часткова сума (VII, 4; 44) для π·ctg πz."""
    z = np.asarray(z)
    n = np.arange(1, terms + 1)
    return 1 / z + (2 * z[..., None] / (z[..., None] ** 2 - n**2)).sum(-1)


def sin_product(z, terms: int) -> np.ndarray:
    """Частковий добуток (VII, 4; 61) для sin πz."""
    z = np.asarray(z)
    n = np.arange(1, terms + 1)
    return np.pi * z * np.prod(1 - z[..., None] ** 2 / n**2, axis=-1)


# ── Кільцевий полімер ───────────────────────────────────────────────────────────────────────


def ring_energy(theta: float, beads: int) -> float:
    """Середня енергія осцилятора в одиницях kT за кільцем із beads намистин; θ = ħω/kT."""
    k = np.arange(beads)
    nu = 2 * beads * np.sin(np.pi * k / beads)
    return float((theta**2 / (theta**2 + nu**2)).sum())


def quantum_energy(theta: float) -> float:
    return theta / 2 / math.tanh(theta / 2)


def ring_sample(theta: float, beads: int, count: int, rng) -> np.ndarray:
    """Випадкові кільця (count, beads); одиниця довжини — класичне відхилення √(kT/m)/ω."""
    k = np.arange(beads)
    nu = 2 * beads * np.sin(np.pi * k / beads)
    noise = np.fft.fft(rng.normal(size=(count, beads)), axis=1, norm="ortho")
    return np.fft.ifft(
        noise * theta / np.sqrt(theta**2 + nu**2), axis=1, norm="ortho"
    ).real * math.sqrt(beads)


# ── Петля з затримкою ───────────────────────────────────────────────────────────────────────


def loop_gain(s, gain: float, delay: float, centre: float, width: float):
    """Підсилення за один обхід: смуговий фільтр (максимум gain на частоті centre) і затримка."""
    s = np.asarray(s, dtype=complex)
    return gain * width * s / (s * s + width * s + centre**2) * np.exp(-s * delay)


def loop_slope(s, gain: float, delay: float, centre: float, width: float):
    s = np.asarray(s, dtype=complex)
    d = s * s + width * s + centre**2
    return loop_gain(s, gain, delay, centre, width) * (1 / s - (2 * s + width) / d - delay)


def howling(gain: float, delay: float, centre: float, width: float, count: int = 400001) -> int:
    """Скільки коренів 1 − L(s) = 0 у правій півплощині: оберти L(iω) навколо одиниці."""
    w = np.linspace(200, -200, count) * centre
    q = 1 - loop_gain(1j * w, gain, delay, centre, width)
    return round(float(np.unwrap(np.angle(q))[-1] - np.angle(q[0])) / TAU)


# ── Вихори ──────────────────────────────────────────────────────────────────────────────────


def vortex_velocity(z, centres: np.ndarray, strengths: np.ndarray, period: float) -> np.ndarray:
    """u − iv нескінченних рядів вихорів із кроком period (Theorem 29: сума — котангенс)."""
    d = np.asarray(z)[..., None] - centres
    with np.errstate(divide="ignore", invalid="ignore"):
        c = 1 / np.tan(np.pi * d / period)
    c = np.where(np.abs(d) < 1e-12, 0, c)
    return (strengths * c).sum(-1) / (2j * period)


def vortex_step(points: np.ndarray, count: int, strengths, period: float, dt: float) -> np.ndarray:
    """Крок Рунге — Кутти: перші count точок — самі вихори, решта — позначки в рідині."""

    def v(p):
        return np.conj(vortex_velocity(p, p[:count], strengths, period))

    a = v(points)
    b = v(points + dt / 2 * a)
    c = v(points + dt / 2 * b)
    d = v(points + dt * c)
    return points + dt / 6 * (a + 2 * b + 2 * c + d)


def street(pairs: int, spread: float):
    """Доріжка Кармана з кроком 1: верхній ряд −1, нижній +1, зсунутий на пів кроку."""
    n = np.arange(pairs)
    z = np.concatenate([n + 0.5j * spread, n + 0.5 - 0.5j * spread])
    return z, np.concatenate([-np.ones(pairs), np.ones(pairs)])


def growth_rate(z: np.ndarray, strengths: np.ndarray, period: float) -> float:
    """Найбільша швидкість наростання збурень рівноважної конфігурації (Γ = 1, крок 1)."""
    n = len(z)
    d = z[:, None] - z[None]
    with np.errstate(divide="ignore", invalid="ignore"):
        k = strengths * (np.pi / period) ** 2 / np.sin(np.pi * d / period) ** 2 / (TAU * 1j)
    k[np.eye(n, dtype=bool)] = 0
    m = k - np.diag(k.sum(1))  # спряжена швидкість: ζ̄' = mζ
    big = np.block([[np.zeros((n, n)), np.conj(m)], [m, np.zeros((n, n))]])
    return float(np.linalg.eigvals(big).real.max())


def street_rate(spread) -> np.ndarray:
    """Швидкість наростання найнебезпечнішого збурення (через одного в протилежні боки)."""
    return np.pi / 2 * np.abs(0.5 - 1 / np.cosh(np.pi * np.asarray(spread)) ** 2)


# ── Точка злиття частот ─────────────────────────────────────────────────────────────────────


def pair_modes(detuning, loss, coupling: float = 1.0) -> np.ndarray:
    """Квадрат відхилення частот двох зв'язаних резонаторів: λ² = κ² + (δ/2 − iγ)²."""
    return coupling**2 + (np.asarray(detuning) / 2 - 1j * np.asarray(loss)) ** 2


def follow(squares: np.ndarray) -> np.ndarray:
    """Неперервна вітка кореня вздовж шляху."""
    r = np.sqrt(np.abs(squares))
    return r * np.exp(0.5j * np.unwrap(np.angle(squares)))
