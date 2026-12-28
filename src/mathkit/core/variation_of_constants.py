"""Варіація сталих: розв'язок неоднорідного рівняння через перетворення однорідного; відгук будинку на землетрус,
поворот перигелію, рейтинги зі згасанням, поштовхи годинникового маятника, шар зі станом (SSM)."""

from __future__ import annotations

import heapq
import math

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.linalg import expm


def constants(flow: np.ndarray, force: np.ndarray, t: np.ndarray, start) -> np.ndarray:
    """c(t) = c₀ + ∫(g^τ)⁻¹h(τ)dτ; flow — матриці g^t у вузлах сітки, force — h у тих самих вузлах."""
    rate = np.linalg.solve(flow, force[..., None])[..., 0]
    return np.asarray(start, float) + cumulative_trapezoid(rate, t, axis=0, initial=0)


def forced(flow: np.ndarray, force: np.ndarray, t: np.ndarray, start) -> np.ndarray:
    """φ(t) = g^t c(t)."""
    return np.einsum("tij,tj->ti", flow, constants(flow, force, t, start))


def rotation(w: float, t) -> np.ndarray:
    """g^t для ẍ + w²x = 0 у змінних (x, ẋ); форма (len(t), 2, 2)."""
    t = np.asarray(t, float)
    c, s = np.cos(w * t), np.sin(w * t)
    return np.moveaxis(np.array([[c, s / w], [-w * s, c]]), -1, 0)


# ── землетрус ────────────────────────────────────────────────────────────────────────────


def quake(t: np.ndarray) -> np.ndarray:
    """Умовна акселерограма (м/с²): сильна фаза 3–12 с, головні періоди 0,3–1 с."""
    envelope = (t / 3) ** 2 * np.exp(2 * (1 - t / 3))
    waves = [(2.1, 0.0, 0.7), (3.2, 1.1, 0.5), (1.4, 2.0, 0.8), (1.05, 0.4, 0.6), (5.3, 2.7, 0.25)]
    return envelope * sum(a * np.sin(2 * np.pi * f * t + p) for f, p, a in waves)


def building(period: float, damping: float, t: np.ndarray, ground: np.ndarray) -> np.ndarray:
    """Зміщення верху будинку відносно землі: ẍ + 2ζωẋ + ω²x = −ground (інтеграл Дюамеля)."""
    w = 2 * math.pi / period
    wd = w * math.sqrt(1 - damping**2)
    grow = np.exp(damping * w * t) * ground
    c = cumulative_trapezoid(grow * np.cos(wd * t), t, initial=0)
    s = cumulative_trapezoid(grow * np.sin(wd * t), t, initial=0)
    return -np.exp(-damping * w * t) / wd * (np.sin(wd * t) * c - np.cos(wd * t) * s)


def spectrum(periods, damping: float, t: np.ndarray, ground: np.ndarray) -> np.ndarray:
    """Спектр відгуку: найбільше прискорення ω²·max|x| для кожного періоду."""
    return np.array(
        [(2 * math.pi / p) ** 2 * np.abs(building(p, damping, t, ground)).max() for p in periods]
    )


# ── перигелій ────────────────────────────────────────────────────────────────────────────


def orbit(small: float, e: float, turns: float, n: int = 4000):
    """u'' + u = 1 + small·u² (u — обернена відстань в одиницях p); старт у перигелії. Повертає φ, u, u'."""
    phi = np.linspace(0, 2 * math.pi * turns, n + 1)
    s = solve_ivp(
        lambda _, y: [y[1], 1 - y[0] + small * y[0] ** 2],
        (0, phi[-1]),
        [1 + e, 0.0],
        t_eval=phi,
        rtol=1e-11,
        atol=1e-12,
    )
    return phi, s.y[0], s.y[1]


def elements(phi, u, du):
    """«Сталі» c₁, c₂ з u = 1 + c₁cos φ + c₂ sin φ: ексцентриситет і напрям на перигелій."""
    c1 = (u - 1) * np.cos(phi) - du * np.sin(phi)
    c2 = (u - 1) * np.sin(phi) + du * np.cos(phi)
    return c1, c2


def perihelion_shift(half_axis: float, e: float, period_days: float) -> float:
    """Поворот перигелію за сторіччя в кутових секундах: 6πGM/(c²a(1−e²)) за оберт."""
    per_turn = 6 * math.pi * 1.32712440e20 / (299_792_458.0**2 * half_axis * (1 - e * e))
    return per_turn * 36525 / period_days * 180 / math.pi * 3600


# ── рейтинг зі згасанням ─────────────────────────────────────────────────────────────────


def naive_scores(events, items: int, rate: float, now: float) -> np.ndarray:
    """Σ e^{−rate(now − t)} по подіях (t, номер)."""
    out = np.zeros(items)
    for t, k in events:
        if t <= now:
            out[k] += math.exp(-rate * (now - t))
    return out


class DecayBoard:
    """Таблиця «сталих»: зберігаємо ln c, c = Σe^{rate·t}; рядок змінюється лише при події."""

    def __init__(self, items: int, rate: float):
        self.rate, self.log, self.writes = rate, np.full(items, -np.inf), 0

    def hit(self, t: float, k: int) -> None:
        self.log[k] = np.logaddexp(self.log[k], self.rate * t)
        self.writes += 1

    def top(self, n: int) -> list[int]:
        return heapq.nlargest(n, range(len(self.log)), key=self.log.__getitem__)

    def scores(self, now: float) -> np.ndarray:
        return np.exp(self.log - self.rate * now)


# ── годинник ─────────────────────────────────────────────────────────────────────────────


def clock_error(quality: float, angle: float) -> float:
    """Секунд за добу: маятник добротності quality підштовхують раз на період за angle (рад) після нижньої точки."""
    return 86400 * math.tan(angle) / (2 * quality)


def clock_run(quality: float, angle: float, periods: int) -> np.ndarray:
    """Точна стрибкова модель (ω = 1): фаза в моменти поштовхів після усталення амплітуди; повертає зсув фази за період."""
    loss = math.exp(-math.pi / quality)
    amp, out = 1.0, []
    kick = (1 - loss) / math.cos(angle)
    for _ in range(periods):
        # момент, коли справжня фаза дорівнює angle: x = amp·sin, ẋ = amp·cos
        x, v = amp * math.sin(angle), amp * math.cos(angle) + kick
        out.append(math.atan2(x, v) - angle)
        amp = math.hypot(x, v) * loss
    return np.array(out)


# ── шар зі станом ────────────────────────────────────────────────────────────────────────


def ssm_step(a: np.ndarray, b: np.ndarray, step: float) -> tuple[np.ndarray, np.ndarray]:
    """Точний крок ẋ = ax + bu для сталого на кроці u: (e^{ah}, ∫₀ʰe^{as}ds·b) через експоненту блочної матриці."""
    n, m = b.shape
    big = np.zeros((n + m, n + m))
    big[:n, :n], big[:n, n:] = a * step, b * step
    e = expm(big)
    return e[:n, :n], e[:n, n:]
