"""Лінійні рівняння з періодичними коефіцієнтами: монодромія, мультиплікатори, зони параметричного резонансу;
маятник Капіци, іонна пастка й мас-фільтр, сильне фокусування, гойдалка, зони кристала, мигання основного вузла."""

from __future__ import annotations

import math

import numpy as np
from scipy.optimize import brentq

from mathkit.core.variable_coefficients import transition


def monodromy(a, period: float, steps: int = 400) -> np.ndarray:
    """A = g₀^T — перетворення за період рівняння ẋ = a(t)x."""
    return transition(a, np.linspace(0, period, steps + 1))[-1]


def rotation(w, t) -> np.ndarray:
    """Перетворення (x, ẋ) за час t для ẍ = −w²x; уявне w — для ẍ = +|w|²x (гіперболічний поворот)."""
    w = complex(w)
    c, s = np.cos(w * t), np.sin(w * t)
    return np.array([[c, s / w if w else t], [-w * s, c]]).real


# ── зони нестійкості ─────────────────────────────────────────────────────────────────────


def square_trace(w, e):
    """П. 4, (5): слід монодромії для f = (w + e)² на [0, π), (w − e)² на [π, 2π)."""
    w1, w2 = w + e, w - e
    c = np.cos(np.pi * w1) * np.cos(np.pi * w2)
    return 2 * c - (w1 / w2 + w2 / w1) * np.sin(np.pi * w1) * np.sin(np.pi * w2)


def mathieu_map(w, e, friction=0.0, steps: int = 160) -> np.ndarray:
    """Монодромія ẍ + 2·friction·ẋ + w²(1 + e cos t)x = 0 за T = 2π; w, e — масиви. Форма (2, 2, …)."""
    w, e = np.broadcast_arrays(np.asarray(w, float), np.asarray(e, float))
    x = np.stack([np.ones_like(w), np.zeros_like(w)])
    y = np.stack([np.zeros_like(w), np.ones_like(w)])
    h = 2 * np.pi / steps

    def rate(t, x, y):
        return y, -(w**2) * (1 + e * math.cos(t)) * x - 2 * friction * y

    for j in range(steps):
        t = j * h
        a, b = rate(t, x, y)
        c, d = rate(t + h / 2, x + h / 2 * a, y + h / 2 * b)
        p, q = rate(t + h / 2, x + h / 2 * c, y + h / 2 * d)
        r, s = rate(t + h, x + h * p, y + h * q)
        x = x + h / 6 * (a + 2 * c + 2 * p + r)
        y = y + h / 6 * (b + 2 * d + 2 * q + s)
    return np.stack([x, y])


def radius(m: np.ndarray) -> np.ndarray:
    """Найбільший модуль мультиплікатора матриць форми (2, 2, …)."""
    tr = m[0, 0] + m[1, 1]
    det = m[0, 0] * m[1, 1] - m[0, 1] * m[1, 0]
    root = np.sqrt((tr / 2) ** 2 - det + 0j)
    return np.maximum(abs(tr / 2 + root), abs(tr / 2 - root))


# ── маятник Капіци ───────────────────────────────────────────────────────────────────────


def kapitza_trace(length: float, amp: float, rate: float, gravity: float = 9.8) -> float:
    """Слід (7) для перевернутого маятника: підвіс коливається параболами з амплітудою amp, rate разів на секунду."""
    tau = 1 / (2 * rate)
    w2, a2 = gravity / length, 8 * amp / (length * tau**2)
    first = rotation(1j * math.sqrt(a2 + w2), tau)
    second = rotation(math.sqrt(a2 - w2) if a2 > w2 else 1j * math.sqrt(w2 - a2), tau)
    return float(np.trace(second @ first))


def kapitza_threshold(length: float, amp: float, gravity: float = 9.8) -> float:
    """Найменша частота, за якої верхнє положення стійке."""
    guess = math.sqrt(3) / 8 * math.sqrt(gravity / length) * length / amp
    return brentq(lambda n: kapitza_trace(length, amp, n, gravity) - 2, 0.7 * guess, 1.4 * guess)


def kapitza_run(
    angle: float,
    length: float,
    amp: float,
    rate: float,
    friction: float,
    t_end: float,
    steps: int = 200,
):
    """Повне (нелінійне) рівняння з підвісом amp·cos(2πrate·t); кут — від вертикалі вгору. steps кроків на період."""
    w = 2 * math.pi * rate
    n = round(t_end * rate * steps)
    h = 1 / (rate * steps)
    out = np.empty(n + 1)
    x, y = angle, 0.0

    def acc(t, x, y):
        return (9.8 - amp * w * w * math.cos(w * t)) / length * math.sin(x) - friction * y

    for j in range(n + 1):
        out[j] = x
        t = j * h
        a1, b1 = y, acc(t, x, y)
        a2, b2 = y + h / 2 * b1, acc(t + h / 2, x + h / 2 * a1, y + h / 2 * b1)
        a3, b3 = y + h / 2 * b2, acc(t + h / 2, x + h / 2 * a2, y + h / 2 * b2)
        a4, b4 = y + h * b3, acc(t + h, x + h * a3, y + h * b3)
        x += h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        y += h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
    return np.arange(n + 1) * h, out


# ── іонна пастка ─────────────────────────────────────────────────────────────────────────


def ion_trace(a, q, steps: int = 120) -> np.ndarray:
    """Слід монодромії ẍ + (a − 2q cos 2t)x = 0 за T = π (масиви)."""
    a, q = np.broadcast_arrays(np.asarray(a, float), np.asarray(q, float))
    out = 0
    for k in range(2):
        x, y = np.full(a.shape, 1.0 - k), np.full(a.shape, float(k))
        h = np.pi / steps

        def rate(t, x, y):
            return y, -(a - 2 * q * math.cos(2 * t)) * x

        for j in range(steps):
            t = j * h
            k1, l1 = rate(t, x, y)
            k2, l2 = rate(t + h / 2, x + h / 2 * k1, y + h / 2 * l1)
            k3, l3 = rate(t + h / 2, x + h / 2 * k2, y + h / 2 * l2)
            k4, l4 = rate(t + h, x + h * k3, y + h * l3)
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            y = y + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
        out = out + (x if k == 0 else y)
    return out


def ion_kept(a, q) -> np.ndarray:
    """Чи втримується іон за обома осями: для другої осі знаки a й q протилежні."""
    return (abs(ion_trace(a, q)) < 2) & (abs(ion_trace(-np.asarray(a), -np.asarray(q))) < 2)


ATOMIC, CHARGE = 1.66054e-27, 1.602177e-19


def filter_point(mass, direct: float, alternating: float, r0: float, frequency: float):
    """Параметри (a, q) іона маси mass (а. о. м.) у квадрупольному фільтрі з напругами U + V cos Ωt."""
    base = 4 * CHARGE / (np.asarray(mass) * ATOMIC * (r0 * 2 * math.pi * frequency) ** 2)
    return 2 * direct * base, alternating * base


# ── сильне фокусування ───────────────────────────────────────────────────────────────────


def cell(gap: float, focus: float) -> np.ndarray:
    """Комірка: збиральна лінза, проліт, розсіювальна лінза, проліт."""
    drift = np.array([[1, gap], [0, 1.0]])
    good, bad = np.array([[1, 0], [-1 / focus, 1]]), np.array([[1, 0], [1 / focus, 1]])
    return drift @ bad @ drift @ good


def beam(gap: float, focus: float, cells: int, start: np.ndarray, first: int = 1) -> np.ndarray:
    """Відхилення променів біля кожної лінзи й на кінці; first = 1 — починаємо зі збиральної."""
    x = np.array(start, dtype=float)
    out = [x[0]]
    for j in range(2 * cells):
        sign = first if j % 2 == 0 else -first
        x = np.stack([x[0], x[1] - sign * x[0] / focus])
        x = np.stack([x[0] + gap * x[1], x[1]])
        out.append(x[0])
    return np.array(out)


# ── гойдалка ─────────────────────────────────────────────────────────────────────────────


def pump(ratio: float, phase: float = math.pi / 2) -> np.ndarray:
    """Півцикл гойдалки в змінних (θ, l²θ̇): чверть присівши (l₁), чверть стоячи (l₂ = l₁/ratio); phase — кут чверті."""
    k = ratio**1.5
    c, s = math.cos(phase), math.sin(phase)
    low = np.array([[c, s / k], [-k * s, c]])
    high = np.array([[c, s], [-s, c]])
    return high @ low


# ── кристал ──────────────────────────────────────────────────────────────────────────────


def crystal_trace(k, strength: float):
    """Кроніг — Пенні: половина сліду за одну комірку довжини 1 з δ-бар'єром; k = √E."""
    k = np.asarray(k, float)
    return np.cos(k) + strength * np.sinc(k / np.pi)


# ── мигання основного вузла ──────────────────────────────────────────────────────────────


def mode(retries: float, active: int) -> np.ndarray:
    """Черги двох центрів: кожен сам розбирає свою зі швидкістю 1; неактивний скидає активному retries повторів."""
    m = -np.eye(2)
    m[active, 1 - active] = retries
    return m


def flap_growth(retries: float, hold: float) -> float:
    """Спектральний радіус за повний цикл, якщо основний вузол міняється через кожні hold одиниць часу."""
    first = math.exp(-hold) * np.array([[1, retries * hold], [0, 1.0]])
    second = math.exp(-hold) * np.array([[1.0, 0], [retries * hold, 1]])
    return float(np.max(np.abs(np.linalg.eigvals(second @ first))))


def safe_hold(retries: float) -> float:
    """Найменший час витримки: sh τ = retries·τ/2 (для retries > 2)."""
    return brentq(
        lambda t: math.sinh(t) - retries * t / 2, 1e-6 + math.sqrt(3 * (retries - 2)) * 0.5, 50
    )
