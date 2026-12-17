"""Функції від лінійного оператора (Вінберг, гл. 6 §5): многочлени від матриці, анулюючі й
мінімальний многочлени (лема 1, теорема 1, наслідки 1–3, Гамільтон — Келі), інтерполяція з кратними
вузлами (пропозиція 1) і обчислення f(A) = p(A) (приклад 3, теорема 3); норми в скінченновимірному
просторі (пропозиція 2), норма оператора (пропозиція 5, задача 2), степеневі ряди від оператора
(теорема 2), експонента (теореми 4–5, приклади 7–9).

Точні обчислення — у `Fraction` (малі матриці з прикладів), решта — numpy. Многочлени — списки
коефіцієнтів від старшого до вільного члена, як у `linear_operators.char_poly`.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from fractions import Fraction

import numpy as np
from scipy.linalg import expm

from mathkit.core import linear_operators as L

Mat = list[list[Fraction]]


# ── Многочлени від матриці; мінімальний многочлен (с. 265–268) ──────────────────────────────


def identity(n: int) -> Mat:
    return [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]


def poly_of_matrix(p: Sequence, a: Sequence[Sequence]) -> Mat:
    """f(A) = a₀Aᵐ + … + a_m E за схемою Горнера, точно над ℚ."""
    m = L.frac(a)
    n = len(m)
    out = [[Fraction(0)] * n for _ in range(n)]
    for c in p:
        out = L.mul(out, m)
        for i in range(n):
            out[i][i] += Fraction(c)
    return out


def is_zero(m: Sequence[Sequence]) -> bool:
    return all(x == 0 for row in m for x in row)


def poly_divmod(f: Sequence, g: Sequence) -> tuple[list[Fraction], list[Fraction]]:
    """Ділення з остачею f = qg + r, deg r < deg g."""
    f = [Fraction(c) for c in f]
    g = [Fraction(c) for c in g]
    while len(g) > 1 and g[0] == 0:
        g = g[1:]
    q = [Fraction(0)] * max(1, len(f) - len(g) + 1)
    r = f[:]
    while len(r) >= len(g) and any(r):
        if r[0] == 0:
            r = r[1:]
            continue
        k = len(r) - len(g)
        c = r[0] / g[0]
        q[len(q) - 1 - k] = c
        r = [x - c * y for x, y in zip(r, g + [Fraction(0)] * k, strict=True)][1:]
    while len(r) > 1 and r[0] == 0:
        r = r[1:]
    return q, r or [Fraction(0)]


def minimal_polynomial(a: Sequence[Sequence]) -> list[Fraction]:
    """m_𝒜: найменше k, при якому E, A, …, Aᵏ лінійно залежні, і зведена залежність
    Aᵏ + c₁Aᵏ⁻¹ + … + c_k E = 0 (точно, Гаусс над ℚ)."""
    m = L.frac(a)
    n = len(m)
    powers = [identity(n)]
    for k in range(1, n + 1):
        powers.append(L.mul(powers[-1], m))
        # стовпці — розгорнуті E, …, A^{k−1}; розв'язуємо Σ c_j A^j = −A^k
        cols = [[x for row in pw for x in row] for pw in powers[:k]]
        rhs = [-x for row in powers[k] for x in row]
        sol = _solve_least(cols, rhs)
        if sol is not None:
            return [Fraction(1)] + [sol[j] for j in range(k - 1, -1, -1)]
    raise AssertionError("Гамільтон — Келі гарантує k ≤ n")


def _solve_least(cols: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction] | None:
    """Розв'язок Σ x_j cols_j = rhs (якщо існує; стовпці лінійно незалежні) — Гаусс над ℚ."""
    k, rows = len(cols), len(rhs)
    aug = [[cols[j][i] for j in range(k)] + [rhs[i]] for i in range(rows)]
    piv = []
    r = 0
    for c in range(k):
        p = next((i for i in range(r, rows) if aug[i][c] != 0), None)
        if p is None:
            continue
        aug[r], aug[p] = aug[p], aug[r]
        aug[r] = [x / aug[r][c] for x in aug[r]]
        for i in range(rows):
            if i != r and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[r], strict=True)]
        piv.append(c)
        r += 1
    if any(aug[i][k] != 0 for i in range(r, rows)):
        return None
    x = [Fraction(0)] * k
    for i, c in enumerate(piv):
        x[c] = aug[i][k]
    return x


def min_poly_jordan(blocks: Sequence[tuple]) -> list[Fraction]:
    """Теорема 1: m_𝒜 = ∏(t − λᵢ)^{mᵢ}, mᵢ — найбільша клітина з λᵢ."""
    top: dict = {}
    for lam, m in blocks:
        top[lam] = max(top.get(lam, 0), m)
    out = [Fraction(1)]
    for lam, m in top.items():
        for _ in range(m):
            out = L.poly_mul(out, [Fraction(1), -Fraction(lam)])
    return out


def _trim(p: Sequence) -> list[Fraction]:
    p = [Fraction(c) for c in p]
    while len(p) > 1 and p[0] == 0:
        p = p[1:]
    return p or [Fraction(0)]


def poly_derivative(p: Sequence) -> list[Fraction]:
    d = len(p) - 1
    return _trim([Fraction(c) * (d - i) for i, c in enumerate(p[:-1])]) if d > 0 else [Fraction(0)]


def poly_gcd(f: Sequence, g: Sequence) -> list[Fraction]:
    """Зведений НСД (алгоритм Евкліда над ℚ)."""
    a, b = _trim(f), _trim(g)
    while b != [Fraction(0)]:
        _, r = poly_divmod(a, b)
        a, b = b, _trim(r)
    return [c / a[0] for c in a]


def has_multiple_roots(p: Sequence) -> bool:
    """НСД(p, p′) ≠ const ⇔ p має кратний корінь (над алгебраїчним замиканням)."""
    return len(poly_gcd(p, poly_derivative(p))) > 1


def cayley_hamilton_residual(a: Sequence[Sequence]) -> Mat:
    """f_𝒜(A) — має бути нульова (наслідок 3)."""
    return poly_of_matrix(L.char_poly(a), a)


# ── Інтерполяція з кратними вузлами (пропозиція 1, теорема 3) ─────────────────────────────


def confluent_vandermonde(nodes: Sequence[tuple], exact: bool = True):
    """Рядки (λ, j): j-та похідна мономів t^i (i = 0..n−1) у точці λ — матриця відображення φ з
    пропозиції 1 у базисі 1, t, …, t^{n−1}."""
    n = sum(k for _, k in nodes)
    rows = []
    for lam, k in nodes:
        lam = Fraction(lam) if exact else complex(lam)
        for j in range(k):
            row = []
            for i in range(n):
                if i < j:
                    row.append(Fraction(0) if exact else 0.0)
                else:
                    c = math.factorial(i) // math.factorial(i - j)
                    row.append(c * lam ** (i - j))
            rows.append(row)
    return rows


def hermite_interpolation(nodes: Sequence[tuple], values: Sequence, exact: bool = True) -> list:
    """Многочлен p степеня < n з p^{(j)}(λᵢ) = values[...] (порядок як у confluent_vandermonde);
    коефіцієнти від старшого до вільного."""
    v = confluent_vandermonde(nodes, exact)
    if exact:
        n = len(v)
        cols = [[v[i][j] for i in range(n)] for j in range(n)]
        sol = _solve_least(cols, [Fraction(x) for x in values])
        assert sol is not None
        return sol[::-1]
    sol = np.linalg.solve(np.array(v, dtype=complex), np.array(values, dtype=complex))
    return list(sol[::-1])


def matrix_function(
    a: np.ndarray, nodes: Sequence[tuple], derivs: Callable[[complex, int], complex]
):
    """Теорема 3: f(A) = p(A), p — інтерполяційний многочлен по значеннях f^{(j)}(λᵢ),
    j < kᵢ (kᵢ — кратності коренів f_𝒜)."""
    vals = [derivs(lam, j) for lam, k in nodes for j in range(k)]
    p = hermite_interpolation(nodes, vals, exact=False)
    a = np.asarray(a, dtype=complex)
    out = np.zeros_like(a)
    for c in p:
        out = out @ a + c * np.eye(len(a))
    return out


EXAMPLE3 = [[1, 0, -3], [1, -1, -6], [-1, 2, 5]]


def example3_power(m: int) -> Mat:
    """Приклад 3: Aᵐ = 2^{m−1}[(m − 2)A² − (3m − 8)A + (2m − 6)E] + A² − 4A + 4E."""
    a = L.frac(EXAMPLE3)
    a2 = L.mul(a, a)
    e = identity(3)
    c = Fraction(2) ** (m - 1)
    return [
        [
            c * ((m - 2) * a2[i][j] - (3 * m - 8) * a[i][j] + (2 * m - 6) * e[i][j])
            + a2[i][j]
            - 4 * a[i][j]
            + 4 * e[i][j]
            for j in range(3)
        ]
        for i in range(3)
    ]


def example9_solution(t: float) -> np.ndarray:
    """Приклад 9: x′ = Ax, x(0) = (1, 1, 0) з матрицею прикладу 3."""
    e2, e1 = math.exp(2 * t), math.exp(t)
    return np.array([(-3 * t + 3) * e2 - 2 * e1, (-3 * t + 2) * e2 - e1, t * e2])


# ── Норми й ряди (с. 270–273) ───────────────────────────────────────────────────────────────


def norm_ratio_bounds(p: float, q: float, n: int) -> tuple[float, float]:
    """Точні константи a, b пропозиції 2 для ℓ^p і ℓ^q у Kⁿ: a ≤ ‖x‖_q/‖x‖_p ≤ b."""

    def exponent(r):
        return 0.0 if r == np.inf else 1.0 / r

    s = exponent(q) - exponent(p)
    return (1.0, n**s) if s > 0 else (n**s, 1.0)


def tent_norms(k: int) -> tuple[float, float]:
    """Зауваження 2: f_k(x) = max(0, 1 − kx) на [0, 1]: ‖f_k‖₁ = 1/(2k) → 0, ‖f_k‖_∞ = 1."""
    return 1.0 / (2 * k), 1.0


def operator_norm_sampled(a: np.ndarray, p: float, rng, samples: int = 20000) -> float:
    """max ‖Ax‖_p/‖x‖_p по випадкових x — нижня оцінка норми оператора (означення 4)."""
    x = rng.standard_normal((samples, a.shape[1]))
    y = x @ a.T
    return float(np.max(np.linalg.norm(y, ord=p, axis=1) / np.linalg.norm(x, ord=p, axis=1)))


def exp_partial_sums(a: np.ndarray, terms: int) -> list[np.ndarray]:
    """Часткові суми ряду (29): E + A + A²/2! + …"""
    a = np.asarray(a, dtype=float)
    out, s, term = [], np.eye(len(a)), np.eye(len(a))
    out.append(s.copy())
    for k in range(1, terms):
        term = term @ a / k
        s = s + term
        out.append(s.copy())
    return out


def power_series(coeffs: Sequence[float], a: np.ndarray) -> np.ndarray:
    """f(A) = Σ a_m Aᵐ (28) — скінченний відрізок ряду."""
    a = np.asarray(a, dtype=float)
    out, pw = np.zeros_like(a), np.eye(len(a))
    for c in coeffs:
        out = out + c * pw
        pw = pw @ a
    return out


def neumann_partial(a: np.ndarray, terms: int) -> np.ndarray:
    """Σ_{m<terms} Aᵐ — ряд для (E − A)⁻¹ (f(t) = 1/(1 − t), R = 1)."""
    return power_series([1.0] * terms, a)


def spectral_radius(a: np.ndarray) -> float:
    return float(np.max(np.abs(np.linalg.eigvals(np.asarray(a, dtype=float)))))


ROT_GEN = np.array([[0.0, -1.0], [1.0, 0.0]])


def rotation(t: float) -> np.ndarray:
    """Приклад 8: exp(t·[[0, −1], [1, 0]]) = поворот на кут t."""
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


def commutator(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    return a @ b - b @ a


def exp_defect(a: np.ndarray, b: np.ndarray, t: float) -> float:
    """‖e^{t(A+B)} − e^{tA}e^{tB}‖ ≈ t²‖[A, B]‖/2 — теорема 4 без комутування."""
    return float(np.linalg.norm(expm(t * (a + b)) - expm(t * a) @ expm(t * b), 2))


def lie_trotter(a: np.ndarray, b: np.ndarray, t: float, n: int) -> np.ndarray:
    """(e^{tA/n}e^{tB/n})ⁿ → e^{t(A+B)} з похибкою O(1/n)."""
    step = expm(t * a / n) @ expm(t * b / n)
    return np.linalg.matrix_power(step, n)


def sqrt_via_interpolation(a: np.ndarray, nodes: Sequence[tuple]) -> np.ndarray:
    """√A = p(A) з інтерполяцією √t та її похідних у власних значеннях (λ > 0)."""

    def d(lam, j):
        c = 1.0
        for i in range(j):
            c *= 0.5 - i
        return c * complex(lam) ** (0.5 - j)

    return matrix_function(a, nodes, d)


def count_jordan_types_a3_eq_a2(n: int) -> int:
    """Приклад 2: кількість жорданових форм з клітинами J₂(0), J₁(0), J₁(1) у розмірності n —
    кількість (x, y, z) ≥ 0 з 2x + y + z = n."""
    return sum(n - 2 * x + 1 for x in range(n // 2 + 1))


def strang(a: np.ndarray, b: np.ndarray, t: float, n: int) -> np.ndarray:
    """(e^{tA/2n}e^{tB/n}e^{tA/2n})ⁿ — симетричне розщеплення, похибка O(1/n²)."""
    h = expm(t * a / (2 * n))
    step = h @ expm(t * b / n) @ h
    return np.linalg.matrix_power(step, n)
