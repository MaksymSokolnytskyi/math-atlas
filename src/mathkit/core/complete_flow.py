"""Потоки на компактних многовидах: поле з компактним носієм, лінійне поле на проєктивній площині;
рівняння, що сортує, перенесення зображення, головний напрям потоку даних, спінове відлуння."""

from __future__ import annotations

import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

# ── поле з компактним носієм ─────────────────────────────────────────────────────────────


def bump(r) -> np.ndarray:
    """Гладка функція: 1 при r = 0, нуль при r ≥ 1."""
    r = np.asarray(r, float)
    inside = np.minimum(r**2, 1 - 1e-12)
    return np.where(r < 1, np.exp(1 - 1 / (1 - inside)), 0.0)


def swirl(p) -> np.ndarray:
    """Вир, що дорівнює нулю поза одиничним кругом; p — рядки (x, y)."""
    p = np.asarray(p, float)
    s = 3 * bump(np.linalg.norm(p, axis=-1))
    return np.stack([-p[..., 1] * s + 0.35 * s, p[..., 0] * s], -1)


def flow(v, p, t: float, steps: int = 60) -> np.ndarray:
    """g^t для автономного поля, усі точки разом (Рунге — Кутта)."""
    p, h = np.array(p, float), t / steps
    for _ in range(steps):
        a = v(p)
        b = v(p + h / 2 * a)
        c = v(p + h / 2 * b)
        d = v(p + h * c)
        p = p + h / 6 * (a + 2 * b + 2 * c + d)
    return p


# ── лінійне поле на проєктивному просторі ────────────────────────────────────────────────


def at_infinity(a: np.ndarray, y) -> np.ndarray:
    """Поле ẋ = Ax на карті y₁ = 1/x₁, y_k = x_k/x₁ проєктивного простору (формули с. 311)."""
    y = np.asarray(y, float)
    x = np.concatenate([[1.0], y[1:]])
    w = a @ x
    return np.concatenate([[-y[0] * w[0]], w[1:] - y[1:] * w[0]])


def on_disk(x) -> np.ndarray:
    """Проєктивна площина як круг: x ↦ x/√(1 + |x|²); нескінченно далека пряма — край."""
    x = np.asarray(x, float)
    return x / np.sqrt(1 + np.sum(x**2, -1, keepdims=True))


# ── рівняння, що сортує ──────────────────────────────────────────────────────────────────


def bracket(a, b) -> np.ndarray:
    return a @ b - b @ a


def sort_flow(numbers, times: np.ndarray, tilt: float = 0.05, seed: int = 0) -> np.ndarray:
    """Ḣ = [H, [H, N]], N = diag(n, …, 1); H(0) — діагональ із числами, злегка повернута."""
    x = np.asarray(numbers, float)
    n = len(x)
    a = np.random.default_rng(seed).normal(0, tilt, (n, n))
    q = expm(a - a.T)
    order = np.diag(np.arange(n, 0, -1.0))

    def rate(_, s):
        h = s.reshape(n, n)
        return bracket(h, bracket(h, order)).ravel()

    s = solve_ivp(
        rate, (0, times[-1]), (q @ np.diag(x) @ q.T).ravel(), t_eval=times, rtol=1e-9, atol=1e-10
    )
    return s.y.T.reshape(-1, n, n)


# ── перенесення зображення ───────────────────────────────────────────────────────────────


def push(p, shift: float, width: float) -> np.ndarray:
    """Проста деформація: кожну точку зсунути на shift·exp(−|x|²/2σ²) праворуч."""
    p = np.asarray(p, float)
    out = p.copy()
    out[..., 0] += shift * np.exp(-np.sum(p**2, -1) / (2 * width**2))
    return out


def carry(p, shift: float, width: float, steps: int = 80) -> np.ndarray:
    """Те саме потоком: горб швидкості їде разом із точкою, яку несе."""
    p, h = np.array(p, float), 1 / steps

    def v(t, q):
        out = np.zeros_like(q)
        d2 = (q[..., 0] - shift * t) ** 2 + q[..., 1] ** 2
        out[..., 0] = shift * np.exp(-d2 / (2 * width**2))
        return out

    for k in range(steps):
        t = k * h
        a = v(t, p)
        b = v(t + h / 2, p + h / 2 * a)
        c = v(t + h / 2, p + h / 2 * b)
        d = v(t + h, p + h * c)
        p = p + h / 6 * (a + 2 * b + 2 * c + d)
    return p


def folding(f, reach: float = 4.0, n: int = 401) -> float:
    """Найменший якобіан відображення f на квадраті (від'ємний — зображення склалося)."""
    g = np.linspace(-reach, reach, n)
    x, y = np.meshgrid(g, g, indexing="ij")
    q = f(np.stack([x, y], -1))
    h = g[1] - g[0]
    ux, uy = np.gradient(q[..., 0], h, h)
    vx, vy = np.gradient(q[..., 1], h, h)
    return float((ux * vy - uy * vx).min())


# ── головний напрям потоку даних ─────────────────────────────────────────────────────────


def sphere_flow(c: np.ndarray, w, t: float) -> np.ndarray:
    """Розв'язок ẇ = Cw − (w, Cw)w на сфері: e^{Ct}w, поділене на довжину."""
    x = expm(np.asarray(c, float) * t) @ np.asarray(w, float)
    return x / np.linalg.norm(x)


def follow(stream: np.ndarray, seed: int = 0, gain: float = 2.0, delay: float = 50.0) -> np.ndarray:
    """Правило Ойї: один вектор пам'яті, один прохід. Повертає w після кожного рядка."""
    w = np.random.default_rng(seed).normal(size=stream.shape[1])
    w /= np.linalg.norm(w)
    out = np.empty_like(stream)
    for k, x in enumerate(stream):
        s = x @ w
        w = w + gain / (k + delay) * s * (x - s * w)
        w /= np.linalg.norm(w)
        out[k] = w
    return out


# ── спінове відлуння ─────────────────────────────────────────────────────────────────────


def signal(
    rates: np.ndarray, t: np.ndarray, pulse: float | None = None, decay: float = 0.0
) -> np.ndarray:
    """|середня намагніченість| у площині: спіни обертаються зі швидкостями rates; у мить pulse — поворот на 180°."""
    t = np.asarray(t, float)
    phase = np.where(t < pulse, t, t - 2 * pulse) if pulse is not None else t
    return np.abs(np.exp(1j * np.outer(phase, rates)).mean(1)) * np.exp(-decay * t)


def half_width(sigma: float) -> float:
    """Час, за який сигнал гауссового розкиду швидкостей спадає в e разів."""
    return math.sqrt(2) / sigma
