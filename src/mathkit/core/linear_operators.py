"""Лінійні оператори V → V за Вінбергом (гл. 6): матриця в одному базисі, заміна базису A′ = C⁻¹AC,
інваріантні підпростори й блочні матриці, приклади (повороти, проєкція, диференціювання, зсув,
ліве множення), алгебра L(V) і інваріанти подібності (ранг, визначник, слід).

Точні обчислення — у `Fraction` (малі матриці з прикладів), решта — numpy.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from fractions import Fraction

import numpy as np

Mat = list[list[Fraction]]


# ── точна арифметика матриць (малі приклади) ─────────────────────────────────


def frac(a: Sequence[Sequence]) -> Mat:
    return [[Fraction(x) for x in row] for row in a]


def mul(a: Sequence[Sequence], b: Sequence[Sequence]) -> Mat:
    return [
        [
            sum((Fraction(a[i][k]) * Fraction(b[k][j]) for k in range(len(b))), Fraction(0))
            for j in range(len(b[0]))
        ]
        for i in range(len(a))
    ]


def inverse(a: Sequence[Sequence]) -> Mat:
    """Обернена методом Гаусса — Жордана; ValueError для виродженої."""
    n = len(a)
    m = [
        [*map(Fraction, row), *(Fraction(int(i == j)) for j in range(n))] for i, row in enumerate(a)
    ]
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None:
            raise ValueError("вироджена матриця")
        m[c], m[piv] = m[piv], m[c]
        p = m[c][c]
        m[c] = [x / p for x in m[c]]
        for r in range(n):
            if r != c and m[r][c] != 0:
                f = m[r][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c], strict=True)]
    return [row[n:] for row in m]


# ── означення 2 і формула (5) ────────────────────────────────────────────────


def matrix_of(op: Callable[[np.ndarray], np.ndarray], basis: np.ndarray) -> np.ndarray:
    """Матриця оператора в базисі (стовпці `basis`): j-й стовпець — координати 𝒜e_j (1)."""
    b = np.asarray(basis, dtype=complex if np.iscomplexobj(basis) else float)
    images = np.column_stack([op(b[:, j]) for j in range(b.shape[1])])
    return np.linalg.solve(b, images)


def change_basis(a: Sequence[Sequence], c: Sequence[Sequence]) -> Mat:
    """(5): A′ = C⁻¹AC, де (e′₁, …, e′ₙ) = (e₁, …, eₙ)C — точно."""
    return mul(mul(inverse(c), a), c)


def change_basis_np(a: np.ndarray, c: np.ndarray) -> np.ndarray:
    return np.linalg.solve(c, a @ c)


def wrong_change_basis(a: np.ndarray, c: np.ndarray) -> np.ndarray:
    """Типова помилка: Cᵀ A C — так змінюється матриця білінійної функції, а не оператора."""
    return c.T @ a @ c


# ── інваріантні підпростори (означення 3, (6)–(8)) ───────────────────────────


def is_invariant(a: np.ndarray, u: np.ndarray, tol: float = 1e-9) -> bool:
    """U = ⟨стовпці u⟩ інваріантний ⇔ rk[U | AU] = rk U."""
    u = np.atleast_2d(np.asarray(u))
    r = np.linalg.matrix_rank(u, tol=tol)
    return np.linalg.matrix_rank(np.hstack([u, a @ u]), tol=tol) == r


def complete_basis(u: np.ndarray) -> np.ndarray:
    """Доповнює стовпці u (лінійно незалежні) до базису: додає одиничні вектори, що збільшують ранг."""
    n = u.shape[0]
    cols = [u[:, j] for j in range(u.shape[1])]
    for i in range(n):
        e = np.zeros(n)
        e[i] = 1
        if np.linalg.matrix_rank(np.column_stack([*cols, e])) > len(cols):
            cols.append(e)
    return np.column_stack(cols)


def block_form(a: np.ndarray, u: np.ndarray) -> np.ndarray:
    """(6): у базисі {базис U, доповнення} матриця має вигляд [[B, D], [0, C]] для інваріантного U."""
    return change_basis_np(a, complete_basis(u))


def block_diag(*blocks: np.ndarray) -> np.ndarray:
    """(8): A = diag(A₁, …, A_k) — оператор на V₁ ⊕ … ⊕ V_k."""
    n = sum(b.shape[0] for b in blocks)
    out = np.zeros((n, n), dtype=np.result_type(*blocks))
    k = 0
    for b in blocks:
        m = b.shape[0]
        out[k : k + m, k : k + m] = b
        k += m
    return out


# ── приклади 1–6 ─────────────────────────────────────────────────────────────


def rotation(alpha: float) -> np.ndarray:
    """(9): Π(α)."""
    c, s = math.cos(alpha), math.sin(alpha)
    return np.array([[c, -s], [s, c]])


def rotation_axis(axis: Sequence[float], alpha: float) -> np.ndarray:
    """Приклад 2: поворот навколо осі (формула Родріга); у базисі з e₃ уздовж осі — diag(Π(α), 1)."""
    k = np.asarray(axis, dtype=float)
    k = k / np.linalg.norm(k)
    kx = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(alpha) * kx + (1 - math.cos(alpha)) * (kx @ kx)


def projection_plane(normal: Sequence[float]) -> np.ndarray:
    """Приклад 3: ортогональна проєкція на площину n^⊥ як оператор у E³."""
    n = np.asarray(normal, dtype=float)
    n = n / np.linalg.norm(n)
    return np.eye(3) - np.outer(n, n)


def derivative_monomial(n: int) -> Mat:
    """Приклад 4: d/dx у базисі {1, x, …, xⁿ}: над діагоналлю 1, 2, …, n."""
    a = [[Fraction(0)] * (n + 1) for _ in range(n + 1)]
    for j in range(1, n + 1):
        a[j - 1][j] = Fraction(j)
    return a


def derivative_factorial(n: int) -> Mat:
    """(12): d/dx у базисі {1, x/1!, …, xⁿ/n!} — жорданова клітка: над діагоналлю одиниці."""
    c = [[Fraction(int(i == j), math.factorial(j)) for j in range(n + 1)] for i in range(n + 1)]
    return change_basis(derivative_monomial(n), c)


def shift_poly_matrix(n: int, a: Fraction | int) -> Mat:
    """Задача: φ_* f(x) = f(x − a) на многочленах степеня ≤ n у базисі {xᵏ/k!}: (φ_*)_{ij} =
    (−a)^{j−i}/(j−i)! при j ≥ i — це exp(−aN), N — матриця (12) (формула Тейлора)."""
    a = Fraction(a)
    return [
        [(-a) ** (j - i) / math.factorial(j - i) if j >= i else Fraction(0) for j in range(n + 1)]
        for i in range(n + 1)
    ]


def exp_nilpotent(nm: Sequence[Sequence], t: Fraction | int) -> Mat:
    """exp(tN) = Σ tᵏNᵏ/k! для нільпотентної N (ряд обривається)."""
    n = len(nm)
    out = frac(np.eye(n, dtype=int).tolist())
    term = frac(np.eye(n, dtype=int).tolist())
    for k in range(1, n + 1):
        term = [[x * Fraction(t) / k for x in row] for row in mul(term, nm)]
        out = [
            [x + y for x, y in zip(r1, r2, strict=True)] for r1, r2 in zip(out, term, strict=True)
        ]
    return out


def shift_trig_matrix(a: float, m: int = 64) -> np.ndarray:
    """Приклад 5: матриця φ_* (зсув на a) на ⟨cos x, sin x⟩ у базисі {cos, sin}, обчислена за
    значеннями функцій на сітці (найменші квадрати) — має дорівнювати Π(a)."""
    x = np.linspace(0, 2 * np.pi, m, endpoint=False)
    basis = np.column_stack([np.cos(x), np.sin(x)])
    images = np.column_stack([np.cos(x - a), np.sin(x - a)])
    return np.linalg.lstsq(basis, images, rcond=None)[0]


def left_mult_complex(a: float, b: float) -> np.ndarray:
    """Приклад 6: L_{a+bi} на ℂ ≅ ℝ² у базисі {1, i}."""
    return np.array([[a, -b], [b, a]], dtype=float)


def matrix_units(n: int) -> list[np.ndarray]:
    """Матричні одиниці E_ij у порядку E₁₁, E₁₂, …, E_nn (по рядках)."""
    out = []
    for i in range(n):
        for j in range(n):
            e = np.zeros((n, n))
            e[i, j] = 1
            out.append(e)
    return out


def operator_on_matrices(
    op: Callable[[np.ndarray], np.ndarray], basis: Sequence[np.ndarray]
) -> np.ndarray:
    """Матриця оператора на L_n(K) у базисі з матриць `basis` (координати — розклад за базисом)."""
    b = np.column_stack([e.reshape(-1) for e in basis])
    images = np.column_stack([op(e).reshape(-1) for e in basis])
    return np.linalg.solve(b, images)


def left_mult_matrix(a: np.ndarray, order: str = "rows") -> np.ndarray:
    """Задача 1 Вінберга: L_A: X ↦ AX на L₂(K). order="rows": базис E₁₁, E₁₂, E₂₁, E₂₂ — матриця A ⊗ E;
    order="columns": E₁₁, E₂₁, E₁₂, E₂₂ — diag(A, A) (стовпці X перетворюються незалежно)."""
    units = matrix_units(a.shape[0])
    n = a.shape[0]
    basis = units if order == "rows" else [units[i * n + j] for j in range(n) for i in range(n)]
    return operator_on_matrices(lambda x: a @ x, basis)


def transpose_matrix(n: int) -> np.ndarray:
    """Задача: X ↦ Xᵀ на L_n(K) у базисі матричних одиниць — матриця-перестановка; det = (−1)^{n(n−1)/2}."""
    return operator_on_matrices(lambda x: x.T, matrix_units(n))


def commutator_matrix(a: np.ndarray) -> np.ndarray:
    """Задача: ad_A: X ↦ AX − XA на L_n(K) у базисі матричних одиниць: A ⊗ E − E ⊗ Aᵀ."""
    return operator_on_matrices(lambda x: a @ x - x @ a, matrix_units(a.shape[0]))


# ── інваріанти подібності (с. 240) ───────────────────────────────────────────


def similarity_invariants(a: np.ndarray) -> tuple[int, float, float]:
    """(rk, det, tr) — не залежать від базису за (5)."""
    return int(np.linalg.matrix_rank(a)), float(np.linalg.det(a)), float(np.trace(a))


def is_similar_2x2_jordan_vs_identity() -> tuple[np.ndarray, np.ndarray]:
    """Контрприклад: J = [[1, 1], [0, 1]] і E мають однакові rk, det, tr, але не подібні:
    C⁻¹EC = E ≠ J для будь-якої C."""
    return np.array([[1.0, 1.0], [0.0, 1.0]]), np.eye(2)
