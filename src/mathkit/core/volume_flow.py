"""Визначник, слід і зміна об'єму потоком; похідна визначника; вертикальний вітер за трикутником станцій,
коефіцієнт Пуассона, об'єм у системі Лоренца, трикутники графа за слідом куба."""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping, Sequence

import numpy as np

# ── Визначник і слід ──────────────────────────────────────────────────────────────────────


def signed_volume(edges: np.ndarray) -> float:
    """Орієнтований об'єм паралелепіпеда; ребра — стовпці."""
    return float(np.linalg.det(np.asarray(edges, dtype=float)))


def log_det_derivative(m: np.ndarray, dm: np.ndarray) -> float:
    """Похідна ln|det M| у напрямі dM: tr(M⁻¹dM)."""
    return float(np.trace(np.linalg.solve(m, dm)))


def polygon_area(points: np.ndarray) -> float:
    """Орієнтована площа многокутника (рядки — вершини)."""
    x, y = np.asarray(points, dtype=float).T
    return float((x * np.roll(y, -1) - np.roll(x, -1) * y).sum() / 2)


def damped_pendulum(k: float) -> np.ndarray:
    """Матриця рівняння ẍ = −x + kẋ."""
    return np.array([[0.0, 1.0], [-1.0, k]])


def divergence(field: Callable, x: np.ndarray, h: float = 1e-5) -> np.ndarray:
    """div v у точках x форми (n, …)."""
    x = np.asarray(x, dtype=float)
    total = np.zeros(x.shape[1:])
    for i in range(len(x)):
        e = np.zeros_like(x)
        e[i] = h
        total = total + (field(x + e)[i] - field(x - e)[i]) / (2 * h)
    return total


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def rain_rate(convergence: float, depth: float, density: float, moisture: float) -> float:
    """мм/год: повітря збігається в шарі depth, піднімається й лишає всю вологу."""
    return convergence * depth * density * moisture * 3600


def stretch_tensor(strain: float, poisson: float) -> np.ndarray:
    """Малі видовження стрижня вздовж осі й поперек."""
    return np.diag([strain, -poisson * strain, -poisson * strain])


def squeezed_length(length: float, width: float, hole: float) -> float:
    """Довжина нестисливої пробки після втискання в отвір: det = 1."""
    return length * (width / hole) ** 2


def lorenz(
    x: np.ndarray, sigma: float = 10.0, rho: float = 28.0, beta: float = 8 / 3
) -> np.ndarray:
    a, b, c = x
    return np.stack([sigma * (b - a), a * (rho - c) - b, a * b - beta * c])


def attractor_dimension(largest: float, trace: float) -> tuple[float, float]:
    """Третій показник із λ₁ + 0 + λ₃ = tr і розмірність за Капланом — Йорком."""
    third = trace - largest
    return third, 2 + largest / -third


KARATE: Mapping[int, Sequence[int]] = {
    1: (2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 18, 20, 22, 32),
    2: (3, 4, 8, 14, 18, 20, 22, 31),
    3: (4, 8, 9, 10, 14, 28, 29, 33),
    4: (8, 13, 14),
    5: (7, 11),
    6: (7, 11, 17),
    7: (17,),
    9: (31, 33, 34),
    10: (34,),
    14: (34,),
    15: (33, 34),
    16: (33, 34),
    19: (33, 34),
    20: (34,),
    21: (33, 34),
    23: (33, 34),
    24: (26, 28, 30, 33, 34),
    25: (26, 28, 32),
    26: (32,),
    27: (30, 34),
    28: (34,),
    29: (32, 34),
    30: (33, 34),
    31: (33, 34),
    32: (33, 34),
    33: (34,),
}


def adjacency(graph: Mapping[int, Sequence[int]], n: int) -> np.ndarray:
    a = np.zeros((n, n))
    for i, row in graph.items():
        for j in row:
            a[i - 1, j - 1] = a[j - 1, i - 1] = 1
    return a


def spectral_triangles(a: np.ndarray) -> np.ndarray:
    """Часткові суми λ³/6 за спаданням |λ|: оцінки кількості трикутників."""
    w = np.linalg.eigvalsh(a)
    return np.cumsum(w[np.argsort(-np.abs(w), kind="stable")] ** 3) / 6


def probe_triangles(a: np.ndarray, probes: int, rng: np.random.Generator) -> np.ndarray:
    """Оцінки zᵀA³z/6 з випадковими z = ±1: три множення на розріджену матрицю на кожну."""
    z = rng.choice([-1.0, 1.0], size=(len(a), probes))
    y = a @ z
    return (y * (a @ y)).sum(0) / 6


def frobenius(m: np.ndarray) -> float:
    return math.sqrt(float((np.asarray(m) ** 2).sum()))
