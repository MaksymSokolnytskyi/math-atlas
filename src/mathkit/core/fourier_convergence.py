"""Збіжність ряду й інтеграла Фур'є: ядро Діріхле, сталі Лебега, хвости спектра.

* `partial_sum`, `dirichlet`, `lebesgue_constant` — часткові суми для періоду 1 та їхня норма;
* `polygon_transform`, `disc_transform` — інтеграл Фур'є характеристичної функції фігури;
* `pluck`, `string` — струна, яку відтягли в одній точці й відпустили;
* `line_response` — відгук вікна спостереження на чисту частоту, зсунуту на d кроків сітки.
"""

from __future__ import annotations

import itertools

import numpy as np
from scipy.special import j1


def coefficients(samples, order: int):
    """c₋N, …, c_N функції з періодом 1 за її відліками (рівномірна сітка)."""
    c = np.fft.fft(samples) / len(samples)
    return c[np.arange(-order, order + 1)]


def partial_sum(samples, order: int):
    """S_N на тій самій сітці."""
    c = np.fft.fft(samples)
    k = np.abs(np.fft.fftfreq(len(samples), 1 / len(samples)))
    return np.fft.ifft(np.where(k <= order + 0.5, c, 0)).real


def dirichlet(order: int, t):
    """R_N(t) = sin((2N + 1)πt)/sin πt для періоду 1."""
    t = np.asarray(t, float)
    low = np.sin(np.pi * t)
    flat = np.abs(low) < 1e-12
    safe = np.where(flat, 1, low)
    return np.where(flat, 2 * order + 1, np.sin((2 * order + 1) * np.pi * t) / safe)


def lebesgue_constant(order: int) -> float:
    """∫|R_N| за період: у стільки разів S_N може перевищити max|f| (інтегруємо між нулями ядра)."""
    x, w = np.polynomial.legendre.leggauss(12)
    edges = np.append(np.arange(order + 1) / (2 * order + 1), 0.5)
    half = np.diff(edges) / 2
    nodes = (edges[:-1] + half)[:, None] + half[:, None] * x
    return float(2 * (np.abs(dirichlet(order, nodes)) * w).sum(1) @ half)


def polygon_transform(vertices, kx, ky):
    """∫∫ e^{−i(kx·x + ky·y)} по многокутнику (вершини проти годинникової стрілки)."""
    v = np.asarray(vertices, float)
    kx, ky = np.asarray(kx, float), np.asarray(ky, float)
    square = kx**2 + ky**2
    total = np.zeros(np.broadcast(kx, ky).shape, complex)
    for a, b in itertools.pairwise([*v, v[0]]):
        d, m = b - a, (a + b) / 2
        flux = kx * d[1] - ky * d[0]
        wave = np.sinc((kx * d[0] + ky * d[1]) / (2 * np.pi))
        total += flux * wave * np.exp(-1j * (kx * m[0] + ky * m[1]))
    return 1j * total / np.where(square > 0, square, np.nan)


def disc_transform(radius: float, kx, ky):
    k = np.hypot(kx, ky)
    k = np.where(k > 0, k, np.nan)
    return 2 * np.pi * radius * j1(k * radius) / k


def pluck(p: float, count: int):
    """Коефіцієнти при sin kπx форми-трикутника з вершиною 1 у точці p."""
    k = np.arange(1, count + 1)
    return 2 * np.sin(k * np.pi * p) / (k**2 * np.pi**2 * p * (1 - p))


def string(x, t: float, p: float, count: int = 400):
    """Форма струни в момент t; період — 2."""
    k = np.arange(1, count + 1)
    return np.sin(np.pi * np.outer(x, k)) @ (pluck(p, count) * np.cos(np.pi * k * t))


def energy_share(p: float, first: int, count: int = 200_000) -> float:
    """Частка енергії в обертонах з номером ≥ first."""
    k = np.arange(1, count + 1)
    energy = (k * pluck(p, count)) ** 2
    return float(energy[first - 1 :].sum() / energy.sum())


def line_response(d, window: str = "box"):
    """Модуль відгуку на частоту, зсунуту на d (в одиницях 1/T); у центрі — 1."""
    d = np.asarray(d, float)
    if window == "box":
        return np.abs(np.sinc(d))
    near = np.abs(np.abs(d) - 1) < 1e-9
    return np.where(near, 0.5, np.abs(np.sinc(d) / np.where(near, 1, 1 - d**2)))
