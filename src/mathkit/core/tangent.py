"""Дотичне розшарування: поле в двох картах сфери, реперне поле на S³; поворот перед стисненням векторів,
антена без нулів, маятник на сфері."""

from __future__ import annotations

import math

import numpy as np
from scipy.cluster.vq import kmeans2
from scipy.integrate import solve_ivp
from scipy.linalg import expm

# ── поля й карти ─────────────────────────────────────────────────────────────────────────


def carry_vector(u, a) -> np.ndarray:
    """Вектор a, прикладений у точці u карти φ₁ сфери, — у карті φ₂: похідна інверсії u/|u|²."""
    u, a = np.asarray(u, float), np.asarray(a, float)
    r = np.sum(u**2, -1, keepdims=True)
    return a / r - 2 * u * np.sum(u * a, -1, keepdims=True) / r**2


def lift(u, a) -> np.ndarray:
    """Той самий вектор як стрілка в просторі: похідна φ₁⁻¹ (u ↦ (2u, |u|² − 1)/(|u|² + 1))."""
    u, a = np.asarray(u, float), np.asarray(a, float)
    s = 1 + np.sum(u**2, -1, keepdims=True)
    d = 2 * np.sum(u * a, -1, keepdims=True)
    return np.concatenate([2 * a / s - 2 * u * d / s**2, d / s - (s - 2) * d / s**2], -1)


def quaternion_frame(q) -> np.ndarray:
    """Три дотичні вектори qi, qj, qk до S³ у точці q = (w, x, y, z) — рядки 3 × 4."""
    w, x, y, z = q
    return np.array([[-x, w, z, -y], [-y, -z, w, x], [-z, y, -x, w]], float)


# ── стиснення векторів ───────────────────────────────────────────────────────────────────


def loss(s: np.ndarray, k: int) -> float:
    """Σ det(S_mm)^{1/k} за діагональними блоками k × k — похибка стиснення блоками (з точністю до множника)."""
    return float(
        sum(np.linalg.det(s[i : i + k, i : i + k]) ** (1 / k) for i in range(0, len(s), k))
    )


def slope(s: np.ndarray, k: int) -> np.ndarray:
    """Кососиметрична матриця-градієнт: похідна loss уздовж R ↦ R·exp(tA) дорівнює ⟨slope, A⟩."""
    g = np.zeros_like(s)
    for i in range(0, len(s), k):
        b = s[i : i + k, i : i + k]
        g[i : i + k, i : i + k] = np.linalg.det(b) ** (1 / k) / k * np.linalg.inv(b)
    return s @ g - g @ s


def turn(
    cov: np.ndarray, k: int, start: np.ndarray, rounds: int, rate: float = 1.0
) -> tuple[np.ndarray, list[float]]:
    """Спуск по групі поворотів: крок уздовж дотичного вектора R·A, повернення на групу — експонентою."""
    r, history = np.array(start, float), []
    for _ in range(rounds):
        s = r.T @ cov @ r
        now = loss(s, k)
        history.append(now)
        g, step = slope(s, k), rate
        while step > 1e-8:
            trial = r @ expm(-step * g)
            if loss(trial.T @ cov @ trial, k) < now:
                r = trial
                break
            step /= 2
        rate = min(step * 1.6, 50.0)
    return r, history


def block_code_error(x: np.ndarray, k: int, words: int, seed: int = 0) -> float:
    """Справжня похибка: кожен блок із k координат замінюємо найближчим із words зразків."""
    total = 0.0
    for i in range(0, x.shape[1], k):
        b = x[:, i : i + k]
        c, j = kmeans2(b, words, iter=25, minit="points", seed=seed)
        total += float(np.mean(np.sum((b - c[j]) ** 2, 1)))
    return total


# ── середнє на сфері ─────────────────────────────────────────────────────────────────────


def log_map(m, x) -> np.ndarray:
    """Дотичний вектор у точці m, що веде найкоротшою дугою до x (рядки x — точки сфери)."""
    m, x = np.asarray(m, float), np.asarray(x, float)
    c = np.clip(x @ m, -1, 1)
    side = x - c[..., None] * m
    size = np.linalg.norm(side, axis=-1)
    return side * (np.arctan2(size, c) / np.maximum(size, 1e-300))[..., None]


def exp_map(m, v) -> np.ndarray:
    """Пройти з точки m найкоротшою дугою за вектором v."""
    r = float(np.linalg.norm(v))
    return (
        np.asarray(m, float)
        if r < 1e-15
        else math.cos(r) * np.asarray(m, float) + math.sin(r) / r * np.asarray(v, float)
    )


def center(x: np.ndarray, rounds: int = 30) -> tuple[np.ndarray, list[float]]:
    """Точка з найменшою сумою квадратів відстаней: усереднюємо дотичні вектори й робимо крок."""
    m = x.sum(0) / np.linalg.norm(x.sum(0))
    steps = []
    for _ in range(rounds):
        v = log_map(m, x).mean(0)
        steps.append(float(np.linalg.norm(v)))
        m = exp_map(m, v)
    return m, steps


# ── антена ───────────────────────────────────────────────────────────────────────────────


def far_field(n, dipole) -> np.ndarray:
    """Далеке поле диполя (комплексний вектор) у напрямі n: проєкція на дотичну площину."""
    n, d = np.asarray(n, float), np.asarray(dipole, complex)
    return d - n * np.sum(n * d, -1, keepdims=True)


def intensity(n, dipole) -> np.ndarray:
    return np.sum(np.abs(far_field(n, dipole)) ** 2, -1)


def directions(n: int) -> np.ndarray:
    """Майже рівномірні напрями (спіраль Фібоначчі)."""
    z = 1 - (2 * np.arange(n) + 1) / n
    a = np.pi * (1 + math.sqrt(5)) * np.arange(n)
    return np.stack([np.sqrt(1 - z**2) * np.cos(a), np.sqrt(1 - z**2) * np.sin(a), z], -1)


# ── сферичний маятник ────────────────────────────────────────────────────────────────────


def swing_angles(theta: float, spin: float, t: np.ndarray, tol: float = 1e-8):
    """У кутах (θ від нижньої точки, φ); повертає координати x(t) ∈ R³ і кількість обчислень поля."""

    def rate(_, s):
        a, _, da, db = s
        return [
            da,
            db,
            math.sin(a) * math.cos(a) * db**2 - math.sin(a),
            -2 * math.cos(a) / math.sin(a) * da * db,
        ]

    s = solve_ivp(rate, (t[0], t[-1]), [theta, 0, 0, spin], t_eval=t, rtol=tol, atol=tol)
    a, b = s.y[0], s.y[1]
    return np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), -np.cos(a)], 1), s.nfev


def swing_space(theta: float, spin: float, t: np.ndarray, tol: float = 1e-8):
    """На TS² ⊂ R⁶: ẍ = −e₃ + λx, λ = x₃ − |ẋ|² (реакція стрижня)."""

    def rate(_, s):
        x, v = s[:3], s[3:]
        return np.concatenate([v, (x[2] - v @ v) * x - np.array([0, 0, 1.0])])

    start = [math.sin(theta), 0, -math.cos(theta), 0, math.sin(theta) * spin, 0]
    s = solve_ivp(rate, (t[0], t[-1]), start, t_eval=t, rtol=tol, atol=tol)
    return s.y[:3].T, s.nfev
