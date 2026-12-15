"""Стискаючі відображення та ітерації Пікара (Banach fixed-point theorem).

Нехай (E, d) — повний метричний простір, f: E → E, d(f(x), f(y)) ≤ k·d(x, y), 0 ≤ k < 1.
Тоді f має єдину нерухому точку x*, і для x_{n+1} = f(x_n):

    a priori:      d(x_n, x*) ≤ kⁿ/(1−k) · d(x_0, x_1)
    a posteriori:  d(x_n, x*) ≤ k/(1−k) · d(x_{n−1}, x_n)
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np

Metric = Callable[[Any, Any], float]


def euclidean(x: Any, y: Any) -> float:
    return float(np.linalg.norm(np.asarray(x, dtype=float) - np.asarray(y, dtype=float)))


def _check_k(k: float) -> None:
    if not 0.0 <= k < 1.0:
        raise ValueError(f"константа стиснення має бути в [0, 1), отримано k={k}")


def orbit(f: Callable[[Any], Any], x0: Any, n: int) -> list[Any]:
    """[x_0, x_1, …, x_n], де x_{i+1} = f(x_i)."""
    xs = [x0]
    for _ in range(n):
        xs.append(f(xs[-1]))
    return xs


def a_priori_bound(k: float, d01: float, n: int | np.ndarray) -> float | np.ndarray:
    """Оцінка d(x_n, x*) ≤ kⁿ/(1−k)·d(x_0, x_1) — відома ще до початку ітерацій."""
    _check_k(k)
    return np.power(k, n) / (1.0 - k) * d01


def a_posteriori_bound(k: float, d_last_step: float) -> float:
    """Оцінка d(x_n, x*) ≤ k/(1−k)·d(x_{n−1}, x_n) — за останнім кроком."""
    _check_k(k)
    return k / (1.0 - k) * d_last_step


def iterations_needed(k: float, d01: float, eps: float) -> int:
    """Найменше n, для якого a priori оцінка ≤ eps."""
    _check_k(k)
    if d01 == 0.0 or d01 / (1.0 - k) <= eps:
        return 0
    if k == 0.0:
        return 1
    return math.ceil(math.log(eps * (1.0 - k) / d01) / math.log(k))


@dataclass(frozen=True)
class FixedPointResult:
    x: Any
    iterations: int
    converged: bool
    orbit: list[Any]


def solve(
    f: Callable[[Any], Any],
    x0: Any,
    *,
    k: float,
    tol: float = 1e-12,
    max_iter: int = 10_000,
    dist: Metric = euclidean,
) -> FixedPointResult:
    """Ітерації Пікара з гарантованою (a posteriori) зупинкою: d(x_n, x*) ≤ tol."""
    _check_k(k)
    xs = [x0]
    for n in range(1, max_iter + 1):
        xs.append(f(xs[-1]))
        if a_posteriori_bound(k, dist(xs[-2], xs[-1])) <= tol:
            return FixedPointResult(xs[-1], n, True, xs)
    return FixedPointResult(xs[-1], max_iter, False, xs)


# ── §12 Шварца: застосування й задачі ──────────────────────────────────────────

DOTTIE = 0.7390851332151607  # корінь cos x = x


def coscos_contraction_constant() -> float:
    """Зауваження 2°: на ℝ cos не стиск (sup|sin| = 1), а cos∘cos — стиск: |sin(cos x)·sin x| ≤ ≈ 0,461."""
    x = np.linspace(-math.pi, math.pi, 200_001)
    return float(np.max(np.abs(np.sin(np.cos(x)) * np.sin(x))))


def kepler_map(mean_anomaly: float, e: float) -> Callable[[float], float]:
    """E ↦ M + e·sin E — стиск на ℝ зі сталою e < 1 (рівняння Кеплера E − e sin E = M)."""
    return lambda x: mean_anomaly + e * math.sin(x)


# value iteration: оператор Беллмана — γ-стиск у sup-нормі


def bellman(v: np.ndarray, rewards: np.ndarray, trans: np.ndarray, gamma: float) -> np.ndarray:
    """(Tv)(s) = max_a [r(s, a) + γ Σ_{s'} P(s'|s, a) v(s')]; rewards[s, a], trans[a, s, s']."""
    q = rewards + gamma * np.einsum("ast,t->sa", trans, v)
    return q.max(axis=1)


def toy_mdp() -> tuple[np.ndarray, np.ndarray]:
    """3 стани на колі, дії «лишитись» / «крок праворуч»; нагорода 1 за «лишитись» у стані 2."""
    stay = np.eye(3)
    move = np.roll(np.eye(3), 1, axis=1)
    rewards = np.array([[0.0, 0.0], [0.0, 0.0], [1.0, 0.0]])
    return rewards, np.stack([stay, move])


def value_iteration(gamma: float, n: int) -> list[np.ndarray]:
    rewards, trans = toy_mdp()
    return orbit(lambda v: bellman(v, rewards, trans, gamma), np.zeros(3), n)


def toy_mdp_values(gamma: float) -> np.ndarray:
    """Точні V*: (γ², γ, 1)/(1 − γ)."""
    return np.array([gamma**2, gamma, 1.0]) / (1 - gamma)


def sup_dist(x, y) -> float:
    return float(np.max(np.abs(np.asarray(x) - np.asarray(y))))


# PageRank: r ↦ αPᵀr + (1 − α)/N — α-стиск у ‖·‖₁ на симплексі

PAGERANK_EDGES = [(0, 1), (0, 2), (1, 2), (2, 0), (3, 2), (4, 3), (4, 0)]


def google_step(r: np.ndarray, edges=PAGERANK_EDGES, alpha: float = 0.85) -> np.ndarray:
    n = len(r)
    out = np.zeros(n)
    outdeg = np.bincount([a for a, _ in edges], minlength=n)
    for a, b in edges:
        out[b] += r[a] / outdeg[a]
    dangling = r[outdeg == 0].sum()
    return alpha * (out + dangling / n) + (1 - alpha) / n


def pagerank(
    edges=PAGERANK_EDGES, n: int = 5, alpha: float = 0.85, tol: float = 1e-13
) -> np.ndarray:
    l1 = lambda a, b: float(np.abs(a - b).sum())  # noqa: E731
    return solve(
        lambda r: google_step(r, edges, alpha), np.full(n, 1 / n), k=alpha, tol=tol, dist=l1
    ).x


# Пікар для y′ = y на [0, T]: (Φy)(t) = 1 + ∫₀ᵗ y — не стиск при T ≥ 1, але Φⁿ — стиск


def picard_taylor(n: int, t: np.ndarray) -> np.ndarray:
    """Φⁿ(1) — многочлен Тейлора e^t степеня n."""
    t = np.asarray(t, dtype=float)
    return sum(t**j / math.factorial(j) for j in range(n + 1))


def picard_iterate_lipschitz(T: float, n: int) -> float:
    """Стала Ліпшиця Φⁿ у sup-нормі на [0, T]: Tⁿ/n!."""
    return T**n / math.factorial(n)


def first_contracting_power(T: float) -> int:
    n = 1
    while picard_iterate_lipschitz(T, n) >= 1:
        n += 1
    return n


# теорема 46₂: нерухома точка неперервно залежить від параметра


def param_fixed_point(lam: float, k: float = 0.5, tol: float = 1e-13) -> float:
    """Нерухома точка f_λ(x) = λ + k·cos x (стала k не залежить від λ)."""
    return solve(lambda x: lam + k * math.cos(x), lam, k=k, tol=tol, dist=lambda a, b: abs(a - b)).x


def deq_fixed_point(x: np.ndarray, w: np.ndarray, u: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Deep equilibrium: z* = tanh(Wz + Ux) — стиск при ‖W‖₂ < 1 (tanh 1-ліпшицева)."""
    k = float(np.linalg.norm(w, 2))
    return solve(lambda z: np.tanh(w @ z + u @ x), np.zeros(w.shape[0]), k=k, tol=tol).x


# IFS: трикутник Серпінського — нерухома точка оператора Гатчінсона в метриці Гаусдорфа

SIERPINSKI = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, math.sqrt(3) / 2]])


def hutchinson(points: np.ndarray, vertices: np.ndarray = SIERPINSKI) -> np.ndarray:
    """H(A) = ⋃ (A + v)/2 — стиск зі сталою 1/2."""
    return np.concatenate([(points + v) / 2 for v in vertices])


def hausdorff(a: np.ndarray, b: np.ndarray) -> float:
    from scipy.spatial.distance import cdist

    d = cdist(a, b)
    return float(max(d.min(axis=1).max(), d.min(axis=0).max()))
