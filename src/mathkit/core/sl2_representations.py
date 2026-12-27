"""Незвідні представлення SL₂, SU₂ і SO₃ (Вінберг, гл. 12 §4).

* `irreducible` — матриці ℋ, ℰ₊, ℰ₋ за формулами (26)–(28); `form_matrix` — дія на бінарних формах;
* `tensor`, `highest_weights` — тензорний добуток і розклад за вагами;
* `lowering_vector` — нормований вектор старшого доданка в добутку двох представлень;
* `real_harmonic`, `power` — сферичні функції й потужність на одному рівні l;
* `shell` — розклад оболонки водню.
"""

from __future__ import annotations

import math
from collections import Counter
from collections.abc import Iterable

import numpy as np
from scipy.special import lpmv


def irreducible(n: int):
    """(H, E₊, E₋) у базисі v₀, …, vₙ; старша вага n."""
    k = np.arange(n + 1)
    h = np.diag((n - 2 * k).astype(float))
    up = np.diag((k * (n - k + 1)).astype(float)[1:], 1)
    down = np.diag(np.ones(n), -1)
    return h, up, down


def form_matrix(g, n: int):
    """Матриця R_n(g): f(x, y) ↦ f(ax + cy, bx + dy) у базисі x^{n−k}y^k."""
    (a, b), (c, d) = g
    columns = []
    for k in range(n + 1):
        poly = np.ones(1)
        for _ in range(n - k):
            poly = np.convolve(poly, [a, c])
        for _ in range(k):
            poly = np.convolve(poly, [b, d])
        columns.append(poly)
    return np.array(columns).T


def tensor(first, second):
    """dR для тензорного добутку: A ⊗ E + E ⊗ B."""
    p, q = np.eye(len(first[0])), np.eye(len(second[0]))
    return tuple(np.kron(a, q) + np.kron(p, b) for a, b in zip(first, second, strict=True))


def highest_weights(weights: Iterable[int]) -> list[int]:
    """Старші ваги незвідних доданків за списком усіх ваг."""
    left = Counter(weights)
    out = []
    while +left:
        top = max(w for w, c in left.items() if c > 0)
        out.append(top)
        left.subtract(range(-top, top + 1, 2))
        if min(left.values()) < 0:
            raise ValueError("це не ваги представлення SL₂")
    return out


def _lengths(n: int):
    """Довжини векторів v_k в інваріантній ермітовій нормі, |v₀| = 1."""
    out = [1.0]
    for k in range(1, n + 1):
        out.append(out[-1] * math.sqrt(k * (n - k + 1)))
    return np.array(out)


def lowering_vector(m: int, n: int, steps: int):
    """ℰ₋^steps(v₀ ⊗ w₀) в ортонормованому базисі, нормований; рядки — перший множник."""
    down = tensor(irreducible(m), irreducible(n))[2]
    vector = np.zeros((m + 1) * (n + 1))
    vector[0] = 1
    vector = np.linalg.matrix_power(down, steps) @ vector
    vector = vector.reshape(m + 1, n + 1) * np.outer(_lengths(m), _lengths(n))
    return vector / np.linalg.norm(vector)


def shell(k: int) -> list[int]:
    """Моменти l, що входять у V_k ⊗ V_k."""
    weights = [(k - 2 * a) + (k - 2 * b) for a in range(k + 1) for b in range(k + 1)]
    return sorted(w // 2 for w in highest_weights(weights))


def real_harmonic(degree: int, order: int, theta, phi):
    """Дійсна сферична функція з нормою 1 на сфері; theta — від полюса."""
    m = abs(order)
    scale = (
        (2 * degree + 1) / (4 * math.pi) * math.factorial(degree - m) / math.factorial(degree + m)
    )
    legendre = math.sqrt(scale) * lpmv(m, degree, np.cos(theta))
    if order == 0:
        return legendre
    wave = np.cos(m * phi) if order > 0 else np.sin(m * phi)
    return math.sqrt(2) * legendre * wave


def power(values, degree: int, theta, phi, weights) -> float:
    """Σₘ aₘ² для функції, заданої на квадратурі сфери."""
    return sum(
        float((values * real_harmonic(degree, m, theta, phi) * weights).sum()) ** 2
        for m in range(-degree, degree + 1)
    )
