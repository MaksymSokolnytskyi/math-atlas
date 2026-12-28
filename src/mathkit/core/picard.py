"""Відображення Пікара й ламані Ейлера, вуса сідла; межі часу в розподіленій базі, паралельне інтегрування,
виправлення дисторсії камери, точка Лагранжа L₁."""

from __future__ import annotations

import math

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.optimize import brentq


def picard(v, x0, t: np.ndarray, steps: int) -> list[np.ndarray]:
    """φ₀ = x₀, φ_{n+1}(t) = x₀ + ∫v(τ, φ_n(τ))dτ у вузлах сітки; v приймає (t, x) цілими масивами, x — (len(t), n)."""
    x0 = np.atleast_1d(np.asarray(x0, float))
    out = [np.tile(x0, (len(t), 1))]
    for _ in range(steps):
        out.append(x0 + cumulative_trapezoid(v(t, out[-1]), t, axis=0, initial=0))
    return out


def euler(v, x0, t: np.ndarray) -> np.ndarray:
    """Ламана Ейлера у вузлах t."""
    out = [np.atleast_1d(np.asarray(x0, float))]
    for a, h in zip(t[:-1], np.diff(t), strict=True):
        out.append(out[-1] + h * np.asarray(v(a, out[-1]), float))
    return np.array(out)


def safe_time(size: float, slope: float, height: float) -> float:
    """a' з пп. 5–7: конус розхилу size = max|v| не виходить із циліндра висоти height, і slope·a' < 1."""
    return min(height / size, 1 / slope)


def pendulum(t, x):
    """ẍ = −sin x (масиви форми (…, 2))."""
    return np.stack([x[..., 1], -np.sin(x[..., 0])], axis=-1)


# ── вуса сідла ───────────────────────────────────────────────────────────────────────────


def henon(p: np.ndarray, a: float = 1.4, b: float = 0.3) -> np.ndarray:
    """Відображення Енона; p — масив (…, 2)."""
    return np.stack([1 - a * p[..., 0] ** 2 + p[..., 1], b * p[..., 0]], axis=-1)


def henon_saddle(a: float = 1.4, b: float = 0.3):
    """Сідло, його власні числа (вихідне перше) і вихідний напрям."""
    x = (-(1 - b) + math.sqrt((1 - b) ** 2 + 4 * a)) / (2 * a)
    w, v = np.linalg.eig(np.array([[-2 * a * x, 1], [b, 0]]))
    k = np.argsort(-abs(w))
    return np.array([x, b * x]), w[k].real, v[:, k[0]].real


def whisker(steps: int, n: int = 4000, start: float = 1e-4) -> np.ndarray:
    """Γ_N = A^N Γ₀: образ малого відрізка вздовж вихідного напряму."""
    p, _, d = henon_saddle()
    curve = p + np.linspace(-start, start, n)[:, None] * d
    for _ in range(steps):
        curve = henon(curve)
    return curve


# ── межі часу ────────────────────────────────────────────────────────────────────────────


def uncertainty(since: float, base: float, drift: float) -> float:
    """Конус |похибка| ≤ base + drift·since."""
    return base + drift * since


def commit_wait(base: float, drift: float, sync: float) -> float:
    """Найдовше очікування перед підтвердженням: 2ε наприкінці проміжку між синхронізаціями."""
    return 2 * uncertainty(sync, base, drift)


# ── паралельне інтегрування ──────────────────────────────────────────────────────────────


def rounds(horizon: float, window: float, tol: float = 1e-6, per_unit: int = 100) -> int:
    """Скільки паралельних раундів Пікара треба маятнику на [0, horizon] вікнами завдовжки window."""
    x, total = np.array([2.0, 0.0]), 0
    for _ in range(round(horizon / window)):
        t = np.linspace(0, window, round(window * per_unit) + 1)
        phi = np.tile(x, (len(t), 1))
        while True:
            new = x + cumulative_trapezoid(pendulum(t, phi), t, axis=0, initial=0)
            total += 1
            gap = np.abs(new - phi).max()
            phi = new
            if gap < tol:
                break
        x = phi[-1]
    return total


# ── камера ───────────────────────────────────────────────────────────────────────────────


def distort(p: np.ndarray, k: float) -> np.ndarray:
    """Бочкоподібна дисторсія: p ↦ p(1 + k|p|²), k < 0."""
    return p * (1 + k * np.sum(p**2, axis=-1, keepdims=True))


def undistort(q: np.ndarray, k: float, steps: int) -> list[np.ndarray]:
    """p ← q − φ(p), φ(p) = k|p|²p."""
    p, out = q, [q]
    for _ in range(steps):
        p = q - k * np.sum(p**2, axis=-1, keepdims=True) * p
        out.append(p)
    return out


# ── точка Лагранжа ───────────────────────────────────────────────────────────────────────

MOON = 0.0121505856
DAY = 27.321661 / (2 * math.pi)  # діб в одиниці часу
SPAN = 384_400.0  # км в одиниці довжини


def three_body(t, s, mu: float = MOON):
    """Плоска обмежена задача трьох тіл в обертовій системі: s = (x, y, ẋ, ẏ)."""
    x, y, vx, vy = s
    r1 = math.hypot(x + mu, y) ** 3
    r2 = math.hypot(x - 1 + mu, y) ** 3
    ax = 2 * vy + x - (1 - mu) * (x + mu) / r1 - mu * (x - 1 + mu) / r2
    ay = -2 * vx + y - (1 - mu) * y / r1 - mu * y / r2
    return [vx, vy, ax, ay]


def lagrange(mu: float = MOON):
    """L₁: координата x, матриця лінеаризації, додатне власне число та його вектор."""
    x = brentq(lambda s: three_body(0, [s, 0, 0, 0], mu)[2], 0.5, 1 - mu - 1e-3)
    c = (1 - mu) / (x + mu) ** 3 + mu / (1 - mu - x) ** 3
    a = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [1 + 2 * c, 0, 0, 2], [0, 1 - c, -2, 0.0]])
    w, v = np.linalg.eig(a)
    k = int(np.argmax(w.real))
    vec = v[:, k].real
    return x, a, float(w[k].real), vec * np.sign(vec[0])


def jacobi(s, mu: float = MOON):
    """Стала Якобі."""
    x, y, vx, vy = s
    return (
        x * x
        + y * y
        + 2 * (1 - mu) / np.hypot(x + mu, y)
        + 2 * mu / np.hypot(x - 1 + mu, y)
        - vx**2
        - vy**2
    )


def tube(side: int, back: bool, span: float, start: float = 1e-6, n: int = 1500) -> np.ndarray:
    """Вус L₁: вихідний (back = False) чи вхідний, у бік Місяця (side = 1) або Землі (−1)."""
    x, a, _, vec = lagrange()
    if back:
        w, v = np.linalg.eig(a)
        vec = v[:, int(np.argmin(w.real))].real
        vec = vec * np.sign(vec[0])
    t = np.linspace(0, -span if back else span, n)
    s = solve_ivp(
        three_body,
        (0, t[-1]),
        np.array([x, 0, 0, 0]) + side * start * vec / np.linalg.norm(vec[:2]),
        t_eval=t,
        rtol=1e-11,
        atol=1e-12,
        method="DOP853",
    )
    return s.y
