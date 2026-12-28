"""Дійсний оператор як сума прямих і площин: інваріантні площини з комплексних власних векторів, комплексна структура
на площині, загальний розв'язок; маятник із тертям, літак, генна петля, автомасштабування, ділові цикли."""

from __future__ import annotations

import math

import numpy as np

# ── Прямі й площини ───────────────────────────────────────────────────────────────────────


def blocks(a: np.ndarray, tol: float = 1e-9) -> list[tuple[complex, np.ndarray]]:
    """[(λ, базис)]: для дійсного λ — один стовпець, для пари λ, λ̄ (Im λ > 0) — стовпці x, y, ξ = x + iy."""
    w, v = np.linalg.eig(np.asarray(a, dtype=float))
    out = []
    for lam, xi in zip(w, v.T, strict=True):
        if abs(lam.imag) <= tol:
            out.append((complex(lam.real, 0), np.real(xi)[:, None]))
        elif lam.imag > 0:
            out.append((complex(lam), np.stack([xi.real, xi.imag], 1)))
    return out


def structure_on_plane(a: np.ndarray) -> tuple[complex, np.ndarray]:
    """λ = α + iω і оператор I = (A − αE)/ω, I² = −E (плоский оператор без дійсних власних чисел)."""
    a = np.asarray(a, dtype=float)
    alpha = np.trace(a) / 2
    square = np.linalg.det(a) - alpha**2
    if square <= 0:
        raise ValueError("власні числа дійсні")
    omega = math.sqrt(square)
    return complex(alpha, omega), (a - alpha * np.eye(2)) / omega


def real_solution(a: np.ndarray, start: np.ndarray, t: np.ndarray) -> np.ndarray:
    """Σ a_k e^{λ_k t} ξ_k + 2 Re Σ c_k e^{λ_k t} ξ_k; вісь часу — остання."""
    a = np.asarray(a, dtype=float)
    w, v = np.linalg.eig(a)
    c = np.linalg.solve(v.astype(complex), np.asarray(start, dtype=complex))
    out = np.zeros((len(a), len(np.atleast_1d(t))))
    for lam, xi, ck in zip(w, v.T, c, strict=True):
        if lam.imag >= 0:
            twice = 1 if lam.imag == 0 else 2
            out += twice * np.real(
                ck * np.multiply.outer(xi, np.exp(lam * np.asarray(t, dtype=float)))
            )
    return out


def portrait(a: np.ndarray, tol: float = 1e-12) -> str:
    """Тип особливої точки плоскої системи за слідом і визначником."""
    s, d = float(np.trace(a)), float(np.linalg.det(a))
    if abs(d) <= tol:
        return "вироджений"
    if d < 0:
        return "сідло"
    side = "стійкий" if s < 0 else "нестійкий"
    gap = s * s - 4 * d
    if abs(gap) <= tol:
        return f"{side} вузол, кратний корінь"
    if gap > 0:
        return f"{side} вузол"
    return "центр" if abs(s) <= tol else f"{side} фокус"


def pendulum_field(k: float):
    def field(x):
        return np.stack([x[1], -np.sin(x[0]) - k * x[1]])

    return field


# ── Задачі ────────────────────────────────────────────────────────────────────────────────

# бічний рух Boeing 747 на висоті 12 км: ковзання, рискання, крен (кутова швидкість), кут крену
JET = np.array(
    [
        [-0.0558, -0.9968, 0.0802, 0.0415],
        [0.5980, -0.1150, -0.0318, 0.0],
        [-3.0500, 0.3880, -0.4650, 0.0],
        [0.0, 0.0805, 1.0, 0.0],
    ]
)


def ring(gain: float, n: int = 3) -> np.ndarray:
    """Коло з n генів, кожен пригнічує наступний: ẋ_j = −x_j − g·x_{j−1}."""
    return -np.eye(n) - gain * np.roll(np.eye(n), 1, axis=0)


def hill(x: np.ndarray, power: float) -> np.ndarray:
    return 1 / (1 + np.abs(x) ** power)


def repressilator(strength: float, power: float):
    def field(x):
        return strength * hill(np.roll(x, 1, axis=0), power) - x

    return field


def repressilator_gain(strength: float, power: float) -> tuple[float, float]:
    """Симетрична рівновага x = a/(1 + xⁿ) і нахил g пригнічення в ній."""
    lo, hi = 0.0, strength
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid * (1 + mid**power) < strength else (lo, mid)
    x = (lo + hi) / 2
    return x, strength * power * x ** (power - 1) / (1 + x**power) ** 2


def autoscaler(speed: float, brake: float) -> np.ndarray:
    """q — черга, c — зайві сервери: q̇ = −c, ċ = speed·q − brake·c."""
    return np.array([[0.0, -1.0], [speed, -brake]])


def accelerator(spend: float, boost: float) -> np.ndarray:
    """(Y_n, Y_{n−1}) для Y_n = spend·Y_{n−1} + spend·boost·(Y_{n−1} − Y_{n−2}) (Семюелсон)."""
    return np.array([[spend * (1 + boost), -spend * boost], [1.0, 0.0]])
