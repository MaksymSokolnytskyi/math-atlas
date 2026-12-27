"""Інтегральні формули Коші (Шварц, гл. VII §2): контурні інтеграли, вітки логарифма, формула
Коші та її дискретний варіант, стрибок на контурі, причинність (Крамерс — Кроніг), спіраль Ешера."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

Function = Callable[[np.ndarray], np.ndarray]


def partial_integrals(f: Function, points: np.ndarray) -> np.ndarray:
    """∫ f dz уздовж ламаної: значення після кожної ланки (Гаусс — Лежандр, 4 вузли)."""
    p = np.asarray(points, complex)
    nodes, weights = np.polynomial.legendre.leggauss(4)
    d = np.diff(p)
    z = p[:-1, None] + d[:, None] * (1 + nodes) / 2
    return np.concatenate([[0], np.cumsum((f(z) * weights).sum(1) * d / 2)])


def contour_integral(f: Function, points: np.ndarray) -> complex:
    return complex(partial_integrals(f, points)[-1])


def log_along(points: np.ndarray, start: complex | None = None) -> np.ndarray:
    """Неперервне значення логарифма вздовж шляху без нуля; start — значення в першій точці."""
    p = np.asarray(points, complex)
    first = np.log(p[0]) if start is None else start
    return first + np.concatenate([[0], np.cumsum(np.log(p[1:] / p[:-1]))])


# ── Формула Коші на колі ────────────────────────────────────────────────────────────────────


def circle(n: int, centre: complex = 0, radius: float = 1) -> np.ndarray:
    return centre + radius * np.exp(2j * np.pi * np.arange(n) / n)


def cauchy_sum(values: np.ndarray, nodes: np.ndarray, z, centre: complex = 0) -> np.ndarray:
    """(1/2πi) ∮ f(ζ)/(ζ − z) dζ за правилом трапецій у рівновіддалених вузлах кола."""
    z = np.asarray(z, complex)
    w = (nodes - centre) / len(nodes)
    return (values * w / (nodes - z[..., None])).sum(-1)


def barycentric(values: np.ndarray, nodes: np.ndarray, z, centre: complex = 0) -> np.ndarray:
    """Та сама сума, поділена на суму для f = 1: похибки біля контуру скорочуються."""
    return cauchy_sum(values, nodes, z, centre) / cauchy_sum(np.ones(len(nodes)), nodes, z, centre)


# ── Причинність: дійсна частина за уявною ───────────────────────────────────────────────────


def oscillators(w, strengths, centres, widths):
    """Сприйнятливість χ(ω) = Σ S/(ω₀² − ω² − iγω): голоморфна при Im ω > 0."""
    w = np.asarray(w, complex)
    return sum(
        s / (c**2 - w**2 - 1j * g * w) for s, c, g in zip(strengths, centres, widths, strict=True)
    )


def dispersion(w: np.ndarray, absorption: np.ndarray) -> np.ndarray:
    """Re χ за Im χ на рівномірній сітці ω > 0 (правило Маклорена: вузли іншої парності)."""
    h = w[1] - w[0]
    k = np.arange(len(w))
    out = np.empty(len(w))
    for i in k:
        j = k[(k - i) % 2 == 1]
        out[i] = 2 / np.pi * 2 * h * np.sum(w[j] * absorption[j] / (w[j] ** 2 - w[i] ** 2))
    return out


def response(t, strength: float, centre: float, width: float) -> np.ndarray:
    """Відгук осцилятора на поштовх у момент 0: до поштовху — нуль."""
    q = math.sqrt(centre**2 - width**2 / 4)
    t = np.asarray(t, float)
    return np.where(t > 0, strength * np.exp(-width * np.maximum(t, 0) / 2) * np.sin(q * t) / q, 0)


# ── Комплексний степінь: спіраль Ешера ──────────────────────────────────────────────────────


def escher_exponent(factor: float) -> complex:
    """β, для якого z ↦ z^β переводить повний оберт у множник factor (з точністю до оберту)."""
    return (2j * math.pi + math.log(factor)) / (2j * math.pi)


def picture(z, factor: float) -> np.ndarray:
    """Плоска картинка з картинкою всередині: інваріантна при z → factor·z. Повертає 0…5."""
    z = np.asarray(z, complex)
    size = np.maximum(abs(z.real), abs(z.imag))
    level = np.floor(np.log(np.maximum(size, 1e-300)) / math.log(factor))
    u = z / factor**level  # тепер 1 ≤ max(|x|, |y|) < factor
    x, y = u.real, u.imag
    r = np.maximum(abs(x), abs(y)) / factor
    out = np.where(y > 0.0, 0, 1)  # небо й земля
    out = np.where(
        (y <= 0) & ((np.floor(6 * x / factor) + np.floor(6 * y / factor)) % 2 == 0), 2, out
    )
    sun = abs(x / factor - 0.62 + 1j * (y / factor - 0.62)) < 0.17
    out = np.where(sun, 3, out)
    house = (abs(x / factor + 0.62) < 0.17) & (y > 0) & (y / factor < 0.42)
    roof = (y / factor >= 0.42) & (y / factor < 0.66 - abs(x / factor + 0.62) * 1.05)
    out = np.where(house, 4, out)
    out = np.where(roof, 5, out)
    out = np.where((r > 0.93) | (np.maximum(abs(x), abs(y)) < 1.12), 6, out)  # рама
    return out


def escher(z, factor: float, zoom: float = 0.0) -> np.ndarray:
    """Картинка, в яку вплетено саму себе: picture(z^β); zoom ∈ [0, 1] — наближення по колу."""
    log = np.log(np.asarray(z, complex))
    return picture(np.exp(escher_exponent(factor) * log + zoom * math.log(factor)), factor)


# ── Обернення перетворення Лапласа вигнутим контуром ─────────────────────────────────────────


def heated_wall(s, depth: float) -> np.ndarray:
    """Перетворення Лапласа температури на глибині depth, коли поверхню нагріли до 1 (D = 1)."""
    root = np.exp(np.log(np.asarray(s, complex)) / 2)  # вітка з розрізом уздовж s < 0
    return np.exp(-depth * root) / s


def parabola(n: int, t: float, u) -> np.ndarray:
    """Контур s = μ(1 + iu)², що охоплює від'ємну піввісь; μ = πn/(12t) (Weideman, Trefethen)."""
    return math.pi * n / (12 * t) * (1 + 1j * np.asarray(u)) ** 2


def invert_parabola(image: Function, t: float, n: int) -> float:
    """Обернене перетворення Лапласа: 2n вузлів середніх прямокутників на параболі."""
    h = 3 / n
    u = (np.arange(-n, n) + 0.5) * h
    s = parabola(n, t, u)
    ds = 2 * math.pi * n / (12 * t) * 1j * (1 + 1j * u)
    return float((h * (np.exp(s * t) * image(s) * ds).sum() / (2j * math.pi)).real)


def invert_line(image: Function, t: float, n: int, shift: float = 1.0, top: float = 200.0) -> float:
    """Те саме на прямій Re s = shift/t, обрізаній на висоті top/t."""
    y = (np.arange(-n, n) + 0.5) * top / n / t
    s = shift / t + 1j * y
    return float(((np.exp(s * t) * image(s)).sum() * top / n / t / (2 * math.pi)).real)
