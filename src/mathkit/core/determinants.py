"""Визначники (Вінберг, гл. 2 §4–5): перестановки й знак, формула (12), метод Гаусса для det,
розкладання за рядком, Вандермонд, LU без перестановок (задача 1), об'єм через матрицю Грама.

Точні обчислення — над ℚ (``Fraction``) або 𝔽ₚ (``p``), як у :mod:`mathkit.core.gauss`.
"""

from __future__ import annotations

import itertools
from collections.abc import Sequence
from fractions import Fraction
from math import factorial, prod

import numpy as np

from mathkit.core import gauss as G

Matrix = list[list]


# ── Перестановки ────────────────────────────────────────────────────────────────


def inversions(perm: Sequence[int]) -> int:
    """Кількість пар, де більше число стоїть лівіше меншого."""
    return sum(1 for i, j in itertools.combinations(range(len(perm)), 2) if perm[i] > perm[j])


def sign(perm: Sequence[int]) -> int:
    return -1 if inversions(perm) % 2 else 1


def sign_by_cycles(perm: Sequence[int]) -> int:
    """Знак через цикли: (−1)^(n − кількість циклів) — незалежна перевірка, O(n)."""
    seen, cycles = set(), 0
    for s in range(len(perm)):
        if s not in seen:
            cycles += 1
            k = s
            while k not in seen:
                seen.add(k)
                k = perm[k]
    return -1 if (len(perm) - cycles) % 2 else 1


def transpose_entries(perm: Sequence[int], i: int, j: int) -> tuple:
    p = list(perm)
    p[i], p[j] = p[j], p[i]
    return tuple(p)


# ── Визначник ───────────────────────────────────────────────────────────────────


def det_leibniz(a: Sequence[Sequence], p: int | None = None):
    """Формула (12): Σ_σ sgn σ · a_{1σ1} ⋯ a_{nσn} — n! доданків."""
    n = len(a)
    m = G.as_field(a, p)
    total = G._norm(0, p)
    for perm in itertools.permutations(range(n)):
        total = G._norm(
            total + sign(perm) * prod((m[i][perm[i]] for i in range(n)), start=G._norm(1, p)), p
        )
    return total


def det_gauss(a: Sequence[Sequence], p: int | None = None):
    """Пропозиції 2–3: тип 1 не змінює det, перестановка множить на −1, далі добуток діагоналі."""
    e = G.row_echelon(a, p)
    n = len(a)
    swaps = sum(1 for op in e.ops if op[0] == "swap")
    d = prod((e.matrix[i][i] for i in range(n)), start=G._norm(1, p))
    return G._norm(-d if swaps % 2 else d, p)


def minor(a: Sequence[Sequence], i: int, j: int) -> Matrix:
    """Підматриця без i-го рядка і j-го стовпця."""
    return [[x for c, x in enumerate(row) if c != j] for r, row in enumerate(a) if r != i]


def cofactor(a: Sequence[Sequence], i: int, j: int, p: int | None = None):
    """Алгебраїчне доповнення A_ij = (−1)^{i+j} M_ij."""
    return G._norm((-1) ** (i + j) * det_gauss(minor(a, i, j), p) if len(a) > 1 else 1, p)


def det_laplace(
    a: Sequence[Sequence], row: int | None = 0, col: int | None = None, p: int | None = None
):
    """Теорема 5: розкладання за рядком ``row`` (або стовпцем ``col``), рекурсивно."""
    n = len(a)
    if n == 1:
        return G._norm(a[0][0], p)
    if col is None:
        return G._norm(
            sum(
                G._norm(a[row][j], p)
                * (-1) ** (row + j)
                * det_laplace(minor(a, row, j), 0, None, p)
                for j in range(n)
            ),
            p,
        )
    return G._norm(
        sum(
            G._norm(a[i][col], p) * (-1) ** (i + col) * det_laplace(minor(a, i, col), 0, None, p)
            for i in range(n)
        ),
        p,
    )


def vandermonde(xs: Sequence) -> Matrix:
    return [[Fraction(x) ** k for k in range(len(xs))] for x in xs]


def vandermonde_product(xs: Sequence) -> Fraction:
    """(13): Π_{i>j} (x_i − x_j)."""
    return prod(
        (Fraction(xs[i]) - Fraction(xs[j]) for i in range(len(xs)) for j in range(i)),
        start=Fraction(1),
    )


def tridiagonal(n: int, diag=2, off=1) -> Matrix:
    return [[diag if i == j else off if abs(i - j) == 1 else 0 for j in range(n)] for i in range(n)]


def block_upper(b: Matrix, d: Matrix, c: Matrix) -> Matrix:
    """(B D; 0 C)."""
    k, m = len(b), len(c)
    top = [list(b[i]) + list(d[i]) for i in range(k)]
    bottom = [[0] * k + list(c[i]) for i in range(m)]
    return top + bottom


# ── Задача 1: розклад A = UB без перестановок ──────────────────────────────────


def leading_minors(a: Sequence[Sequence]) -> list[Fraction]:
    return [det_gauss([row[:k] for row in a[:k]]) for k in range(1, len(a) + 1)]


def lu_no_pivot(a: Sequence[Sequence]) -> tuple[Matrix, Matrix] | None:
    """A = U B: U — нижня трикутна з одиницями, B — верхня трикутна. Додаємо до кожного рядка комбінацію
    **попередніх** — можливо ⇔ усі кутові мінори ≠ 0 (останній може бути нулем)."""
    n = len(a)
    b = G.as_field(a)
    u = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for k in range(n):
        if b[k][k] == 0:
            if any(b[i][k] != 0 for i in range(k + 1, n)):
                return None
            continue
        for i in range(k + 1, n):
            f = b[i][k] / b[k][k]
            u[i][k] = f
            b[i] = [x - f * y for x, y in zip(b[i], b[k], strict=True)]
    return u, b


# ── Геометрія: об'єм через матрицю Грама (приклад 8) ──────────────────────────


def gram_volume(vectors: np.ndarray) -> float:
    """k-вимірний об'єм паралелепіпеда на k векторах у ℝⁿ: √det(A Aᵀ) (A — рядки-вектори)."""
    a = np.asarray(vectors, float)
    return float(np.sqrt(max(np.linalg.det(a @ a.T), 0.0)))


def volume_from_angles(l1: float, l2: float, l3: float, a1: float, a2: float, a3: float) -> float:
    """Приклад 8: V = |a₁||a₂||a₃|·√(1 + 2cos α₁ cos α₂ cos α₃ − Σ cos² αᵢ)."""
    c1, c2, c3 = np.cos([a1, a2, a3])
    return l1 * l2 * l3 * float(np.sqrt(max(1 + 2 * c1 * c2 * c3 - c1**2 - c2**2 - c3**2, 0.0)))


def leibniz_cost(n: int) -> int:
    """Множень у формулі (12): n! доданків по n − 1 множенню."""
    return factorial(n) * (n - 1)


# ── Контрприклад: некомутативні елементи ───────────────────────────────────────


def naive_det2(m, mul) -> np.ndarray:
    """«ad − bc» для 2×2 матриці над некомутативним кільцем (множення ``mul``)."""
    (a, b), (c, d) = m
    return mul(a, d) - mul(b, c)


# ── Задачі ──────────────────────────────────────────────────────────────────────


def shoelace(poly: Sequence[Sequence[float]]) -> float:
    """Орієнтована площа многокутника: ½ Σ det(vᵢ, vᵢ₊₁) (формула шнурівки)."""
    n = len(poly)
    return 0.5 * sum(
        poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n)
    )


def constant_offdiag(n: int, x, a) -> Matrix:
    """x на діагоналі, a поза нею."""
    return [[x if i == j else a for j in range(n)] for i in range(n)]


def constant_offdiag_det(n: int, x, a):
    """(x + (n − 1)a)(x − a)^{n−1}."""
    return (x + (n - 1) * a) * (x - a) ** (n - 1)
