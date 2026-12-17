"""Лінійні оператори V → V за Вінбергом (гл. 6): матриця в одному базисі, заміна базису A′ = C⁻¹AC,
інваріантні підпростори й блочні матриці, приклади (повороти, проєкція, диференціювання, зсув,
ліве множення), алгебра L(V) і інваріанти подібності (ранг, визначник, слід).

Точні обчислення — у `Fraction` (малі матриці з прикладів), решта — numpy.
"""

from __future__ import annotations

import itertools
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


# ── §06.02 власні вектори ────────────────────────────────────────────────────


def det_frac(a: Sequence[Sequence]) -> Fraction:
    """Точний визначник (Гаусс над ℚ)."""
    m = frac(a)
    n = len(m)
    d = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            m[r] = [x - f * y for x, y in zip(m[r], m[c], strict=True)]
    return d


def rank_frac(a: Sequence[Sequence]) -> int:
    """Точний ранг (Гаусс над ℚ)."""
    m = frac(a)
    rows, cols = len(m), len(m[0]) if m else 0
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if m[i][c] != 0), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(rows):
            if i != r and m[i][c] != 0:
                f = m[i][c] / m[r][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def char_poly(a: Sequence[Sequence]) -> list[Fraction]:
    """f_𝒜(t) = det(tE − A), коефіцієнти від tⁿ до t⁰ (Фаддєєв — Левер'є, точно над ℚ)."""
    m = frac(a)
    n = len(m)
    coeffs = [Fraction(1)]
    mk = [[Fraction(0)] * n for _ in range(n)]
    for k in range(1, n + 1):
        mk = mul(m, mk)
        for i in range(n):
            mk[i][i] += coeffs[-1]
        am = mul(m, mk)
        c = -sum((am[i][i] for i in range(n)), Fraction(0)) / k
        coeffs.append(c)
    return coeffs


def principal_minor_sums(a: Sequence[Sequence]) -> list[Fraction]:
    """Задача 1 Вінберга: σ_k = сума головних мінорів порядку k; коефіцієнт при t^{n−k} у f_𝒜 —
    (−1)^k σ_k."""
    n = len(a)
    out = [Fraction(1)]
    for k in range(1, n + 1):
        s = Fraction(0)
        for idx in itertools.combinations(range(n), k):
            s += det_frac([[a[i][j] for j in idx] for i in idx])
        out.append(s)
    return out


def poly_mul(p: Sequence[Fraction], q: Sequence[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += Fraction(x) * Fraction(y)
    return out


def poly_eval(p: Sequence, t):
    v = 0
    for c in p:
        v = v * t + c
    return v


def eigenspace_dim(a: Sequence[Sequence], lam) -> int:
    """dim V_λ(𝒜) = n − rk(A − λE) — точно для раціональних λ."""
    n = len(a)
    return n - rank_frac(
        [[Fraction(a[i][j]) - (Fraction(lam) if i == j else 0) for j in range(n)] for i in range(n)]
    )


def multiplicity(p: Sequence[Fraction], lam) -> int:
    """Кратність кореня λ многочлена p (ділення Горнера)."""
    p = [Fraction(c) for c in p]
    lam = Fraction(lam)
    k = 0
    while len(p) > 1 and poly_eval(p, lam) == 0:
        q = [p[0]]
        for c in p[1:-1]:
            q.append(c + q[-1] * lam)
        p = q
        k += 1
    return k


def multiplicities(a: Sequence[Sequence], eigenvalues: Sequence) -> list[tuple[int, int]]:
    """Для кожного λ: (алгебраїчна кратність, dim V_λ) — теорема 4 порівнює саме їх."""
    f = char_poly(a)
    return [(multiplicity(f, lam), eigenspace_dim(a, lam)) for lam in eigenvalues]


def diagonalizable_rational(a: Sequence[Sequence], eigenvalues: Sequence) -> bool:
    """Теорема 4 для раціональних власних значень: Σ кратностей = n і dim V_λ = кратність."""
    ms = multiplicities(a, eigenvalues)
    return sum(k for k, _ in ms) == len(a) and all(k == d for k, d in ms)


def is_diagonalizable_np(a: np.ndarray, tol: float = 1e-7) -> bool:
    """Чисельно (над ℂ): існує базис із власних векторів ⇔ матриця власних векторів невироджена."""
    _, v = np.linalg.eig(a)
    return bool(np.linalg.matrix_rank(v, tol=tol) == a.shape[0])


def real_invariant_plane(a: np.ndarray) -> tuple[np.ndarray, np.ndarray] | None:
    """Пропозиція 1: для уявного власного значення λ + iμ (μ ≠ 0) з вектором x + iy — базис {x, y}
    дводимірного інваріантного підпростору і матриця обмеження [[λ, μ], [−μ, λ]] (15)."""
    w, v = np.linalg.eig(a)
    k = next((i for i in range(len(w)) if w[i].imag > 1e-9), None)
    if k is None:
        return None
    x, y = v[:, k].real, v[:, k].imag
    basis = np.column_stack([x, y])
    lam, mu = w[k].real, w[k].imag
    return basis, np.array([[lam, mu], [-mu, lam]])


def projector(u: np.ndarray, w: np.ndarray) -> np.ndarray:
    """Приклад 4: проектор на U паралельно W (стовпці u, w — базиси; V = U ⊕ W)."""
    c = np.hstack([u, w])
    d = np.diag([1.0] * u.shape[1] + [0.0] * w.shape[1])
    return c @ d @ np.linalg.inv(c)


def reflection(u: np.ndarray, w: np.ndarray) -> np.ndarray:
    """Приклад 5: відбиття відносно U паралельно W: R = 2P − ℰ."""
    return 2 * projector(u, w) - np.eye(u.shape[0])


def projector_decomposition(p: np.ndarray, tol: float = 1e-9) -> tuple[np.ndarray, np.ndarray]:
    """Задача 2 Вінберга: для P² = P — U = Im P, W = Ker P (базиси з SVD), V = U ⊕ W."""
    uu, s, vt = np.linalg.svd(p)
    r = int(np.sum(s > tol))
    return uu[:, :r], vt[r:].T


def rotation_axis_angle(r: np.ndarray) -> tuple[np.ndarray, float]:
    """Задача: вісь повороту — власний вектор з λ = 1, кут — з tr R = 1 + 2 cos α."""
    w, v = np.linalg.eig(r)
    k = int(np.argmin(np.abs(w - 1)))
    axis = np.real(v[:, k])
    axis = axis / np.linalg.norm(axis)
    alpha = math.acos(max(-1.0, min(1.0, (np.trace(r) - 1) / 2)))
    # орієнтація: знак (R − Rᵀ) уздовж осі
    s = np.array([r[2, 1] - r[1, 2], r[0, 2] - r[2, 0], r[1, 0] - r[0, 1]])
    if s @ axis < 0:
        axis = -axis
    return axis, alpha


def fibonacci_binet(n: int) -> float:
    """Задача: A = [[1, 1], [1, 0]] має власні значення φ, ψ = (1 ± √5)/2; F_n = (φⁿ − ψⁿ)/√5."""
    s5 = math.sqrt(5)
    phi, psi = (1 + s5) / 2, (1 - s5) / 2
    return (phi**n - psi**n) / s5


def fibonacci_matrix_power(n: int) -> int:
    """F_n з Aⁿ = [[F_{n+1}, F_n], [F_n, F_{n−1}]] (точно, швидке піднесення до степеня)."""
    result = [[1, 0], [0, 1]]
    base = [[1, 1], [1, 0]]
    k = n
    while k:
        if k & 1:
            result = [
                [sum(result[i][t] * base[t][j] for t in range(2)) for j in range(2)]
                for i in range(2)
            ]
        base = [
            [sum(base[i][t] * base[t][j] for t in range(2)) for j in range(2)] for i in range(2)
        ]
        k >>= 1
    return result[0][1]


def stationary_distribution(p: np.ndarray) -> np.ndarray:
    """Задача: стаціонарний розподіл ланцюга Маркова — власний вектор Pᵀ з λ = 1, нормований до 1."""
    w, v = np.linalg.eig(p.T)
    k = int(np.argmin(np.abs(w - 1)))
    pi = np.real(v[:, k])
    return pi / pi.sum()


# ── §06.03 оператори в евклідовому просторі ──────────────────────────────────


def bilinear_of_operator(a: np.ndarray, g: np.ndarray) -> np.ndarray:
    """Матриця φ_𝒜(x, y) = (x, 𝒜y) (19) у базисі з матрицею Грама G: G·A. В ортонормованому
    базисі (G = E) збігається з A, в іншому — ні."""
    return np.asarray(g) @ np.asarray(a)


def adjoint(a: np.ndarray, g: np.ndarray | None = None) -> np.ndarray:
    """Матриця 𝒜* ((𝒜*x, y) = (x, 𝒜y), (20)) у базисі з матрицею Грама G: G⁻¹AᵀG;
    в ортонормованому базисі — Aᵀ (в ермітовому — Āᵀ)."""
    a = np.asarray(a)
    at = a.conj().T
    if g is None:
        return at
    g = np.asarray(g)
    return np.linalg.solve(g, at @ g)


def is_symmetric_op(a: np.ndarray, tol: float = 1e-10) -> bool:
    return bool(np.allclose(a, adjoint(a), atol=tol))


def is_skew_op(a: np.ndarray, tol: float = 1e-10) -> bool:
    return bool(np.allclose(a, -adjoint(a), atol=tol))


def is_orthogonal_op(a: np.ndarray, tol: float = 1e-10) -> bool:
    a = np.asarray(a)
    return bool(np.allclose(adjoint(a) @ a, np.eye(len(a)), atol=tol))


def jacobi_eigen(a: np.ndarray, tol: float = 1e-12, max_sweeps: int = 100):
    """Теорема 1 конструктивно: метод Якобі. Кожен крок — поворот у площині ⟨eₚ, e_q⟩, що
    діагоналізує 2×2-блок (той самий двовимірний випадок, з якого Вінберг виводить теорему);
    повороти накопичуються в ортогональну Q, і QᵀAQ → diag(λ). Повертає (λ, Q)."""
    a = np.array(a, dtype=float)
    n = len(a)
    q = np.eye(n)
    for _ in range(max_sweeps):
        off = float(np.linalg.norm(a - np.diag(np.diag(a))))
        if off < tol:
            break
        for p in range(n - 1):
            for r in range(p + 1, n):
                if abs(a[p, r]) < 1e-300:
                    continue
                theta = 0.5 * math.atan2(2 * a[p, r], a[r, r] - a[p, p])
                c, s = math.cos(theta), math.sin(theta)
                j = np.eye(n)
                j[p, p] = j[r, r] = c
                j[p, r], j[r, p] = s, -s
                a = j.T @ a @ j
                q = q @ j
    return np.diag(a).copy(), q


def principal_axes(q: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Наслідок 2: q(x) = Σ λᵢ xᵢ² в ортонормованому базисі зі стовпців Q (λ за спаданням)."""
    w, v = np.linalg.eigh(np.asarray(q, dtype=float))
    order = np.argsort(w)[::-1]
    return w[order], v[:, order]


def rayleigh_ascent(a: np.ndarray, x0: np.ndarray, steps: int = 500, lr: float = 0.2):
    """Пропозиція 2: підйом q(x) = (𝒜x, x) по сфері (градієнт 2𝒜x, проєкція на дотичну
    площину (x, dx) = 0, нормування). Збігається до власного вектора з найбільшим λ."""
    a = np.asarray(a, dtype=float)
    x = np.asarray(x0, dtype=float)
    x = x / np.linalg.norm(x)
    for _ in range(steps):
        g = 2 * a @ x
        g = g - (g @ x) * x
        x = x + lr * g
        x = x / np.linalg.norm(x)
    return x, float(x @ a @ x)


def real_schur_blocks(a: np.ndarray, tol: float = 1e-9) -> tuple[np.ndarray, np.ndarray]:
    """Ортонормований базис Q, у якому QᵀAQ блочно-діагональна (для нормальних A — кососиметричних,
    ортогональних, симетричних): дійсна форма Шура (scipy) з блоками 1×1 і 2×2."""
    from scipy.linalg import schur

    t, q = schur(np.asarray(a, dtype=float), output="real")
    t[np.abs(t) < tol] = 0.0
    return t, q


def skew_canonical(a: np.ndarray) -> list[float]:
    """Теорема 2: числа aᵢ > 0 у блоках H(aᵢ) = [[0, −aᵢ], [aᵢ, 0]] (решта — нулі)."""
    w = np.linalg.eigvals(np.asarray(a, dtype=float))
    return sorted(float(abs(z.imag)) for z in w if z.imag > 1e-9)


def orthogonal_canonical(a: np.ndarray) -> tuple[list[float], int, int]:
    """Теорема 3: (кути αᵢ ∈ ]0, π[ блоків Π(αᵢ), кількість −1, кількість +1)."""
    w = np.linalg.eigvals(np.asarray(a, dtype=float))
    angles = sorted(float(math.atan2(z.imag, z.real)) for z in w if z.imag > 1e-9)
    real = [z.real for z in w if abs(z.imag) <= 1e-9]
    return angles, sum(1 for x in real if x < 0), sum(1 for x in real if x > 0)


def reflection_line(beta: float) -> np.ndarray:
    """r_β — відбиття площини відносно прямої під кутом β до осі (приклад 4)."""
    c, s = math.cos(2 * beta), math.sin(2 * beta)
    return np.array([[c, s], [s, -c]])


def householder(v: np.ndarray) -> np.ndarray:
    """Відбиття відносно гіперплощини v^⊥: E − 2vvᵀ/(v, v)."""
    v = np.asarray(v, dtype=float).reshape(-1, 1)
    return np.eye(len(v)) - 2 * (v @ v.T) / float((v.T @ v)[0, 0])


def reflections_of(o: np.ndarray, tol: float = 1e-12) -> list[np.ndarray]:
    """Задача 1: розклад ортогонального O в добуток ≤ n відбиттів відносно гіперплощин
    (Картан — Дьєдонне): відбиття Хаусхолдера переводять стовпці O в базисні вектори."""
    o = np.array(o, dtype=float)
    n = len(o)
    hs = []
    m = o.copy()
    for k in range(n):
        target = np.zeros(n)
        target[k] = 1.0
        col = m[:, k]
        if np.linalg.norm(col - target) > tol:
            h = householder(col - target)
            hs.append(h)
            m = h @ m
    # тепер m = E, тож O = H₁H₂…H_s (кожне Hᵢ — інволюція)
    return hs


def sqrt_pos_def(b: np.ndarray) -> np.ndarray:
    """Пропозиція 3: єдиний додатно визначений симетричний 𝒞 з 𝒞² = ℬ — множення на √λᵢ
    на власних підпросторах ℬ."""
    w, v = np.linalg.eigh(np.asarray(b, dtype=float))
    if np.min(w) <= 0:
        raise ValueError("ℬ не додатно визначений")
    return v @ np.diag(np.sqrt(w)) @ v.T


def polar(a: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Теорема 4: 𝒜 = 𝒞𝒪 з 𝒞 = √(𝒜𝒜*) додатно визначеним симетричним, 𝒪 = 𝒞⁻¹𝒜 ортогональним."""
    a = np.asarray(a, dtype=float)
    c = sqrt_pos_def(a @ a.T)
    return c, np.linalg.solve(c, a)


def svd_from_polar(a: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Задача 2 Вінберга: A = O₁DO₂ з ортогональними O₁, O₂ і D > 0 діагональною: A = 𝒞𝒪,
    𝒞 = O₁DO₁ᵀ (теорема 1) ⇒ A = O₁·D·(O₁ᵀ𝒪)."""
    c, o = polar(a)
    w, o1 = principal_axes(c)
    return o1, np.diag(w), o1.T @ o


def kabsch(p: np.ndarray, q: np.ndarray) -> np.ndarray:
    """Задача Прокруста: обертання R (det R = 1), що мінімізує Σ‖R pᵢ − qᵢ‖² для центрованих
    хмар p, q (стовпці — точки): ортогональний множник полярного розкладу матриці Q Pᵀ."""
    m = np.asarray(q) @ np.asarray(p).T
    u, _, vt = np.linalg.svd(m)
    d = np.sign(np.linalg.det(u @ vt))
    return u @ np.diag([1.0] * (len(m) - 1) + [d]) @ vt


def is_hermitian(a: np.ndarray, tol: float = 1e-10) -> bool:
    return bool(np.allclose(a, np.asarray(a).conj().T, atol=tol))


def is_unitary(a: np.ndarray, tol: float = 1e-10) -> bool:
    a = np.asarray(a)
    return bool(np.allclose(a.conj().T @ a, np.eye(len(a)), atol=tol))


def complexified_inner(x1, y1, x2, y2) -> complex:
    """(x₁ + iy₁, x₂ + iy₂) = [(x₁, x₂) + (y₁, y₂)] + i[(x₁, y₂) − (y₁, x₂)] (с. 257) — ермітів
    добуток у V(ℂ), лінійний за другим аргументом, як у Вінберга."""
    x1, y1, x2, y2 = (np.asarray(t, dtype=float) for t in (x1, y1, x2, y2))
    return complex(x1 @ x2 + y1 @ y2, x1 @ y2 - y1 @ x2)
