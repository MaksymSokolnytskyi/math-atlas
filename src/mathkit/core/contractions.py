"""Стискальні відображення: ітерації, метрика, у якій матриця стискає; мапа на підлозі, запізнілий момент,
магнетик у середньому полі, шторм повторних транзакцій."""

from __future__ import annotations

import cmath
import math

import numpy as np
from scipy.linalg import solve_discrete_lyapunov


def iterate(f, x, steps: int) -> list:
    """x, f(x), f²(x), …"""
    out = [x]
    for _ in range(steps):
        x = f(x)
        out.append(x)
    return out


def adapted(a: np.ndarray) -> tuple[np.ndarray, float]:
    """P = Σ(Aᵀ)ᵏAᵏ і стала стиску λ відображення A в нормі √(Px, x) (спектр A — у крузі |z| < 1)."""
    p = solve_discrete_lyapunov(np.asarray(a, float).T, np.eye(len(a)))
    return p, math.sqrt(1 - 1 / np.linalg.eigvalsh(p)[-1])


# ── мапа на підлозі ──────────────────────────────────────────────────────────────────────


def map_point(scale: float, turn: float, corner: complex) -> complex:
    """Єдина точка мапи, що лежить над собою: z = scale·e^{i·turn}z + corner."""
    return corner / (1 - scale * cmath.exp(1j * turn))


# ── запізнілий момент ────────────────────────────────────────────────────────────────────


def retarded(path, t: float, where: np.ndarray, speed: float = 1.0, steps: int = 60) -> list[float]:
    """Наближення до s = t − |where − path(s)|/speed: коли джерело випустило те, що видно зараз."""
    where = np.asarray(where, float)
    return iterate(lambda s: t - float(np.linalg.norm(where - path(s))) / speed, t, steps)


def circling(beta: float):
    """Заряд на одиничному колі зі швидкістю beta (в одиницях c)."""
    return lambda s: np.array([math.cos(beta * s), math.sin(beta * s)])


# ── магнетик ─────────────────────────────────────────────────────────────────────────────


def magnet(ratio: float, start: float = 1.0, steps: int = 200, field: float = 0.0) -> np.ndarray:
    """Ітерації m ← th((m + field)/ratio), ratio = T/T_c."""
    return np.array(iterate(lambda m: math.tanh((m + field) / ratio), start, steps))


def patience(ratio: float, gap: float = 1e-6) -> int:
    """Скільки ітерацій до |m| < gap вище від точки Кюрі (старт з 1)."""
    m, n = 1.0, 0
    while m >= gap:
        m, n = math.tanh(m / ratio), n + 1
    return n


# ── оптимістичні транзакції ──────────────────────────────────────────────────────────────


def attempts(load: float) -> tuple[float, float]:
    """Два розв'язки y = load·e^y (load < 1/e): стале навантаження спробами і поріг, за яким починається шторм."""
    low = iterate(lambda y: load * math.exp(y), 0.0, 400)[-1]
    high = iterate(lambda y: math.log(y / load), 2.0, 400)[-1]
    return low, high


def limit_rate(duration: float, conflict: float) -> float:
    """Найбільша кількість успішних транзакцій за секунду."""
    return 1 / (math.e * duration * conflict)
