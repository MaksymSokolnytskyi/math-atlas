"""Цілі й мероморфні функції за нулями та полюсами: ряди Міттаг-Леффлера, добутки Вейєрштрасса, порядок росту;
ряд труб у підлозі, провід на мікросхемі, вихори в гелії, втрачені відліки."""

from __future__ import annotations

import math

import numpy as np

# ── суми за полюсами ─────────────────────────────────────────────────────────────────────────


def cot_series(z, n: int, corrected: bool = True) -> np.ndarray:
    """1/z + Σ' (1/(z − kπ) + 1/(kπ)) для −n ≤ k ≤ 2n: несиметрично, щоб поправка мала значення."""
    z = np.asarray(z, dtype=complex)
    k = np.r_[np.arange(-n, 0), np.arange(1, 2 * n + 1)] * np.pi
    s = (1 / (z[..., None] - k)).sum(-1) + 1 / z
    return s + (1 / k).sum() if corrected else s


def cosec2_series(z, n: int) -> np.ndarray:
    """Σ 1/(z − kπ)², |k| ≤ n."""
    k = np.arange(-n, n + 1) * np.pi
    return ((np.asarray(z, dtype=complex)[..., None] - k) ** -2.0).sum(-1)


# ── добутки за нулями ────────────────────────────────────────────────────────────────────────


def primary(zeta, p: int) -> np.ndarray:
    """Множник Вейєрштрасса (1 − ζ)exp(ζ + ζ²/2 + … + ζᵖ/p)."""
    zeta = np.asarray(zeta, dtype=complex)
    return (1 - zeta) * np.exp(sum(zeta**k / k for k in range(1, p + 1)))


def canonical(z, zeros, p: int) -> np.ndarray:
    """∏ E_p(z/aₙ)."""
    return primary(np.asarray(z, dtype=complex)[..., None] / np.asarray(zeros), p).prod(-1)


def fence(z, zeros, posts, p: int) -> np.ndarray:
    """Добуток (16): нулі aₙ, прив'язані до найближчих точок межі αₙ."""
    z = np.asarray(z, dtype=complex)[..., None]
    return primary((np.asarray(zeros) - posts) / (z - posts), p).prod(-1)


def growth_order(log_max, radii) -> np.ndarray:
    """ln ln M(R)/ln R за значеннями ln M(R)."""
    return np.log(log_max) / np.log(radii)


# ── тепла підлога ────────────────────────────────────────────────────────────────────────────


def floor_ripple(step: float, depth: float, conduct: float = 1.4, film: float = 11.0) -> float:
    """Амплітуда першої гармоніки температури поверхні відносно середнього перегріву."""
    k = 2 * math.pi / step
    return 2 * film * math.exp(-k * depth) / (conduct * k + film)


def floor_temperature(
    x,
    step: float,
    depth: float,
    power: float,
    conduct: float = 1.4,
    film: float = 11.0,
    n: int = 60,
):
    """Перегрів поверхні над повітрям; power — Вт на м² підлоги."""
    k = 2 * np.pi * np.arange(1, n) / step
    a = 2 * power * np.exp(-k * depth) / (conduct * k + film)
    return power / film + (a * np.cos(np.asarray(x)[..., None] * k)).sum(-1)


# ── провід на мікросхемі ─────────────────────────────────────────────────────────────────────


def wire_step(t, n: int = 200) -> np.ndarray:
    """Напруга на кінці RC-лінії після стрибка на вході; час — у RC. Передатна функція 1/ch√s."""
    k = np.arange(n)
    a = (k + 0.5) ** 2 * np.pi**2
    c = 4 / np.pi * (-1.0) ** k / (2 * k + 1)
    return 1 - (c * np.exp(-a * np.asarray(t, dtype=float)[..., None])).sum(-1)


def best_split(length: float, r: float, c: float, gate: float) -> tuple[int, float]:
    """Скільки повторювачів ставити: затримка n·(0,38·rc(L/n)² + gate) найменша."""
    wire = 0.38 * r * c * length**2
    n = max(1, round(math.sqrt(wire / gate)))
    best = min((n - 1, n, n + 1), key=lambda q: math.inf if q < 1 else wire / q + q * gate)
    return best, wire / best + best * gate


# ── вихори ───────────────────────────────────────────────────────────────────────────────────


def lattice(radius: float) -> np.ndarray:
    """Трикутна ґратка з одним вузлом на одиницю площі, у крузі."""
    step = math.sqrt(2 / math.sqrt(3))
    n = int(radius / step * 1.2) + 2
    i, j = np.meshgrid(np.arange(-n, n + 1), np.arange(-n, n + 1))
    p = step * (i + j * np.exp(1j * np.pi / 3)).ravel()
    return p[np.abs(p) < radius]


def vortex_velocity(z, spots, skip_self: bool = False) -> np.ndarray:
    """Швидкість u + iv від точкових вихорів з циркуляцією 1."""
    d = np.asarray(z, dtype=complex)[..., None] - spots
    if skip_self:
        d = np.where(np.abs(d) < 1e-12, np.inf, d)
    return np.conj((1 / d).sum(-1) / (2j * np.pi))


# ── втрачені відліки ─────────────────────────────────────────────────────────────────────────


def restore(signal, lost, ratio: float) -> np.ndarray:
    """Відновлює відліки lost сигналу, смуга якого займає частку ratio від половини частоти дискретизації."""
    x = np.array(signal, dtype=float)
    lost = np.asarray(lost)
    x[lost] = 0
    n = np.arange(len(x))
    known = np.array([(ratio * np.sinc(ratio * (i - n)) * x).sum() for i in lost])
    m = np.eye(len(lost)) - ratio * np.sinc(ratio * (lost[:, None] - lost))
    x[lost] = np.linalg.solve(m, known)
    return x


def gap_gain(width: int, ratio: float) -> float:
    """У скільки разів прогалина з width відліків підсилює шум (найгірший випадок)."""
    i = np.arange(width)
    m = np.eye(width) - ratio * np.sinc(ratio * (i[:, None] - i))
    return float(1 / np.linalg.eigvalsh(m)[0])
