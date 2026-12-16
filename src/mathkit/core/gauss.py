"""Метод Гаусса над довільним полем (Вінберг, гл. 2 §1; далі — ранг §2.3).

Поле задаємо параметром ``p``: ``None`` — раціональні числа (``Fraction``, точно), просте ``p`` —
поле лишків 𝔽ₚ (цілі за модулем p). Кожна функція повертає не лише результат, а й «свідків»:
послідовність елементарних перетворень, ведучі стовпці, частинний розв'язок і базис однорідних.

Окремо — арифметика з плаваючою комою: Гаусс без вибору ведучого елемента, з частковим вибором і
метод обертань (Гівенса), що згадує Вінберг наприкінці параграфа.
"""

from __future__ import annotations

import itertools
from collections.abc import Sequence
from dataclasses import dataclass, field
from fractions import Fraction
from functools import reduce
from math import gcd, lcm

import numpy as np

Matrix = list[list]
Op = tuple  # ("add", i, j, c) — до i-го рядка додати j-й × c; ("swap", i, j); ("scale", i, c)


# ── Поле ────────────────────────────────────────────────────────────────────────


def _norm(x, p: int | None):
    return Fraction(x) if p is None else int(x) % p


def _inv(x, p: int | None):
    if p is None:
        return 1 / Fraction(x)
    return pow(int(x), -1, p)


def as_field(a: Sequence[Sequence], p: int | None = None) -> Matrix:
    return [[_norm(x, p) for x in row] for row in a]


# ── Елементарні перетворення й матриці ─────────────────────────────────────────


def apply_op(a: Matrix, op: Op, p: int | None = None) -> Matrix:
    """Елементарне перетворення рядків (означення 1′), повертає нову матрицю."""
    b = [row[:] for row in a]
    kind = op[0]
    if kind == "add":
        _, i, j, c = op
        if i == j:
            raise ValueError("тип 1: i ≠ j")
        b[i] = [_norm(x + c * y, p) for x, y in zip(b[i], b[j], strict=True)]
    elif kind == "swap":
        _, i, j = op
        b[i], b[j] = b[j], b[i]
    elif kind == "scale":
        _, i, c = op
        if _norm(c, p) == 0:
            raise ValueError("тип 3: множник ≠ 0")
        b[i] = [_norm(c * x, p) for x in b[i]]
    else:
        raise ValueError(kind)
    return b


def elementary_matrix(n: int, op: Op, p: int | None = None) -> Matrix:
    """E + cE_ij, P_ij або Q_i(c): результат того самого перетворення над одиничною матрицею."""
    eye = [[_norm(int(i == j), p) for j in range(n)] for i in range(n)]
    return apply_op(eye, op, p)


def inverse_op(op: Op, p: int | None = None) -> Op:
    """(E + cE_ij)⁻¹ = E − cE_ij, P_ij⁻¹ = P_ij, Q_i(c)⁻¹ = Q_i(c⁻¹)."""
    if op[0] == "add":
        return ("add", op[1], op[2], _norm(-op[3], p))
    if op[0] == "swap":
        return op
    return ("scale", op[1], _inv(op[2], p))


def matmul(a: Matrix, b: Matrix, p: int | None = None) -> Matrix:
    n = len(b)
    return [
        [_norm(sum(row[j] * b[j][k] for j in range(n)), p) for k in range(len(b[0]))] for row in a
    ]


def ops_matrix(ops: Sequence[Op], m: int, p: int | None = None) -> Matrix:
    """U = U_k ⋯ U_1 — добуток елементарних матриць, так що U A = результат."""
    u = elementary_matrix(m, ("swap", 0, 0), p) if m else []
    for op in ops:
        u = apply_op(u, op, p)
    return u


# ── Ступінчастий вигляд ─────────────────────────────────────────────────────────


def leading_index(row: Sequence) -> int | None:
    """Номер ведучого (першого ненульового) елемента рядка або None для нульового рядка."""
    return next((j for j, x in enumerate(row) if x != 0), None)


def is_echelon(a: Matrix) -> bool:
    """Означення 2: ведучі номери строго зростають, нульові рядки — в кінці."""
    lead = [leading_index(r) for r in a]
    nz = [j for j in lead if j is not None]
    first_zero = next((k for k, j in enumerate(lead) if j is None), len(lead))
    return all(j is None for j in lead[first_zero:]) and all(
        x < y for x, y in itertools.pairwise(nz)
    )


def is_reduced(a: Matrix) -> bool:
    """Зведений вигляд: ступінчастий, ведучі = 1, над ведучими — нулі."""
    if not is_echelon(a):
        return False
    for i, row in enumerate(a):
        j = leading_index(row)
        if j is None:
            continue
        if row[j] != 1 or any(a[k][j] != 0 for k in range(len(a)) if k != i):
            return False
    return True


@dataclass
class Echelon:
    matrix: Matrix
    pivots: list[int]  # j₁ < j₂ < … < j_r
    ops: list[Op] = field(default_factory=list)

    @property
    def rank(self) -> int:
        return len(self.pivots)


def row_echelon(a: Sequence[Sequence], p: int | None = None) -> Echelon:
    """Теорема 1 — дослівно за доведенням: перший ненульовий стовпець, перестановка, щоб ведучий ≠ 0,
    обнулення під ним перетвореннями типу 1, рекурсія на A₁. Перетворень типу 3 немає (зауваження 1)."""
    m = as_field(a, p)
    rows, cols = len(m), len(m[0]) if m else 0
    ops: list[Op] = []
    pivots: list[int] = []
    top = 0
    for j in range(cols):
        if top == rows:
            break
        k = next((i for i in range(top, rows) if m[i][j] != 0), None)
        if k is None:
            continue
        if k != top:
            ops.append(("swap", top, k))
            m = apply_op(m, ops[-1], p)
        inv = _inv(m[top][j], p)
        for i in range(top + 1, rows):
            if m[i][j] != 0:
                ops.append(("add", i, top, _norm(-m[i][j] * inv, p)))
                m = apply_op(m, ops[-1], p)
        pivots.append(j)
        top += 1
    return Echelon(m, pivots, ops)


def rref(a: Sequence[Sequence], p: int | None = None) -> Echelon:
    """Прямий хід + зворотний хід: над ведучими — нулі, ведучі = 1 (приклад 3)."""
    e = row_echelon(a, p)
    m, ops = e.matrix, list(e.ops)
    for i in reversed(range(e.rank)):
        j = e.pivots[i]
        for k in range(i):
            if m[k][j] != 0:
                ops.append(("add", k, i, _norm(-m[k][j] * _inv(m[i][j], p), p)))
                m = apply_op(m, ops[-1], p)
        if m[i][j] != 1:
            ops.append(("scale", i, _inv(m[i][j], p)))
            m = apply_op(m, ops[-1], p)
    return Echelon(m, e.pivots, ops)


# ── Розв'язування систем ───────────────────────────────────────────────────────


@dataclass
class Solution:
    case: str  # "inconsistent" | "unique" | "general"
    r: int  # кількість сходинок матриці коефіцієнтів
    r_ext: int  # кількість ненульових рядків розширеної матриці
    principal: list[int]  # головні невідомі
    free: list[int]  # вільні невідомі
    particular: list | None  # частинний розв'язок (вільні = 0)
    kernel: list[list]  # базис розв'язків однорідної системи (по одному на вільну)

    def general(self, values: Sequence) -> list:
        """Загальний розв'язок (3): частинний + Σ (значення вільної) · вектор ядра."""
        if self.particular is None:
            raise ValueError("система несумісна")
        x = list(self.particular)
        for t, v in zip(values, self.kernel, strict=True):
            x = [xi + t * vi for xi, vi in zip(x, v, strict=True)]
        return x


def solve(a: Sequence[Sequence], b: Sequence, p: int | None = None) -> Solution:
    """Розбір трьох випадків параграфа: r̃ = r + 1; r̃ = r = n; r̃ = r < n."""
    n = len(a[0])
    ext = [[*row, bi] for row, bi in zip(a, b, strict=True)]
    e = rref(ext, p)
    r_ext = e.rank
    piv = [j for j in e.pivots if j < n]
    r = len(piv)
    if r_ext == r + 1:
        return Solution("inconsistent", r, r_ext, piv, [], None, [])
    free = [j for j in range(n) if j not in piv]
    zero = _norm(0, p)
    x = [zero] * n
    for i, j in enumerate(piv):
        x[j] = e.matrix[i][n]
    kernel = []
    for f in free:
        v = [zero] * n
        v[f] = _norm(1, p)
        for i, j in enumerate(piv):
            v[j] = _norm(-e.matrix[i][f], p)
        kernel.append(v)
    return Solution("unique" if not free else "general", r, r_ext, piv, free, x, kernel)


def null_space(a: Sequence[Sequence], p: int | None = None) -> list[list]:
    return solve(a, [0] * len(a), p).kernel


def residual(a: Sequence[Sequence], x: Sequence, b: Sequence, p: int | None = None) -> list:
    return [
        _norm(sum(ai * xi for ai, xi in zip(row, x, strict=True)) - bi, p)
        for row, bi in zip(a, b, strict=True)
    ]


def brute_force_solutions(a: Sequence[Sequence], b: Sequence, p: int) -> list[tuple]:
    """Усі розв'язки над 𝔽ₚ перебором pⁿ точок — незалежна перевірка solve."""
    n = len(a[0])
    return [x for x in itertools.product(range(p), repeat=n) if not any(residual(a, x, b, p))]


# ── Кільце замість поля: контрприклад ───────────────────────────────────────────


def brute_force_mod(a: Sequence[Sequence], b: Sequence, n_mod: int) -> list[tuple]:
    """Розв'язки над ℤ/n (не поле при складеному n) — кількість не завжди степінь n."""
    n = len(a[0])
    return [
        x
        for x in itertools.product(range(n_mod), repeat=n)
        if all(
            (sum(ai * xi for ai, xi in zip(row, x, strict=True)) - bi) % n_mod == 0
            for row, bi in zip(a, b, strict=True)
        )
    ]


# ── Плаваюча кома ───────────────────────────────────────────────────────────────


def gauss_float(a: np.ndarray, b: np.ndarray, pivoting: bool = True) -> np.ndarray:
    """Гаусс у float64; без вибору ведучого — саме як у доведенні теореми 1 (перший ненульовий)."""
    a = np.array(a, float)
    b = np.array(b, float)
    n = len(b)
    for k in range(n):
        if pivoting:
            q = k + int(np.argmax(np.abs(a[k:, k])))
        else:
            q = k + int(np.flatnonzero(a[k:, k] != 0)[0])
        if q != k:
            a[[k, q]] = a[[q, k]]
            b[[k, q]] = b[[q, k]]
        for i in range(k + 1, n):
            f = a[i, k] / a[k, k]
            a[i, k:] -= f * a[k, k:]
            b[i] -= f * b[k]
    x = np.zeros(n)
    for i in reversed(range(n)):
        x[i] = (b[i] - a[i, i + 1 :] @ x[i + 1 :]) / a[i, i]
    return x


def givens_solve(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Метод обертань: U — матриці повороту в площині (i, j); ортогональні, тож не роздувають похибку."""
    a = np.array(a, float)
    b = np.array(b, float)
    n = len(b)
    for k in range(n):
        for i in range(k + 1, n):
            if a[i, k] == 0:
                continue
            rr = np.hypot(a[k, k], a[i, k])
            c, s = a[k, k] / rr, a[i, k] / rr
            g = np.array([[c, s], [-s, c]])
            a[[k, i], k:] = g @ a[[k, i], k:]
            b[[k, i]] = g @ b[[k, i]]
    x = np.zeros(n)
    for i in reversed(range(n)):
        x[i] = (b[i] - a[i, i + 1 :] @ x[i + 1 :]) / a[i, i]
    return x


def growth_factor(a: np.ndarray, pivoting: bool) -> float:
    """max|a_ij^(k)| / max|a_ij| — наскільки ростуть елементи під час виключення."""
    a = np.array(a, float)
    n = len(a)
    g0 = np.abs(a).max()
    g = g0
    for k in range(n - 1):
        if pivoting:
            q = k + int(np.argmax(np.abs(a[k:, k])))
            a[[k, q]] = a[[q, k]]
        a[k + 1 :, k:] -= np.outer(a[k + 1 :, k] / a[k, k], a[k, k:])
        g = max(g, np.abs(a).max())
    return g / g0


def gauss_flops(n: int) -> int:
    """Кількість множень/ділень прямого ходу для n×n: Σₖ (n−k)(n−k+1) ≈ n³/3."""
    return sum((n - k) * (n - k + 1) for k in range(1, n))


# ── Задачі ──────────────────────────────────────────────────────────────────────


def lights_out_matrix(rows: int, cols: int) -> Matrix:
    """«Lights Out»: натискання клітинки перемикає її й сусідів — система над 𝔽₂."""
    n = rows * cols
    a = [[0] * n for _ in range(n)]
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c
            for dr, dc in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                rr, cc = r + dr, c + dc
                if 0 <= rr < rows and 0 <= cc < cols:
                    a[rr * cols + cc][k] = 1
    return a


def balance_reaction(composition: Sequence[Sequence[int]], n_reactants: int) -> list[int]:
    """Коефіцієнти реакції: стовпці — речовини (склад за елементами), продукти зі знаком мінус.
    Однорідна система, рівнянь (елементів) менше за невідомих ⇒ ненульовий розв'язок (теорема 2)."""
    a = [[(c if j < n_reactants else -c) for j, c in enumerate(row)] for row in composition]
    ker = null_space(a)
    if len(ker) != 1:
        raise ValueError("коефіцієнти визначені неоднозначно")
    v = ker[0]
    den = lcm(*(x.denominator for x in v))
    ints = [int(x * den) for x in v]
    if ints[0] < 0:
        ints = [-x for x in ints]
    g = reduce(gcd, ints)
    return [x // g for x in ints]


# ── Ранг і обернена матриця (§2.3) ──────────────────────────────────────────────


def transpose(a: Sequence[Sequence]) -> Matrix:
    return [list(c) for c in zip(*a, strict=True)]


def rank(a: Sequence[Sequence], p: int | None = None) -> int:
    """Ранг = кількість ненульових рядків ступінчастого вигляду (пропозиція 1)."""
    return row_echelon(a, p).rank if a and a[0] else 0


def column_basis(a: Sequence[Sequence], p: int | None = None) -> list[int]:
    """Номери стовпців **вихідної** матриці, що проходять через ведучі елементи ступінчастого вигляду —
    максимальна лінійно незалежна система стовпців (після теореми 4)."""
    return row_echelon(a, p).pivots


def inverse(a: Sequence[Sequence], p: int | None = None) -> Matrix | None:
    """Метод Гаусса — Жордана для [A | E] (теорема 7, приклад 1); None, якщо A вироджена."""
    n = len(a)
    ext = [[*row, *(int(i == j) for j in range(n))] for i, row in enumerate(a)]
    e = rref(ext, p)
    if e.pivots[:n] != list(range(n)):
        return None
    return [row[n:] for row in e.matrix[:n]]


def is_nondegenerate(a: Sequence[Sequence], p: int | None = None) -> bool:
    return len(a) == len(a[0]) and rank(a, p) == len(a)


def numerical_rank(a: np.ndarray, rtol: float = 1e-10) -> int:
    """Чисельний ранг: кількість сингулярних чисел > rtol · σ_max (у float точний ранг нестійкий)."""
    s = np.linalg.svd(np.asarray(a, float), compute_uv=False)
    return int(np.sum(s > rtol * s[0])) if s.size and s[0] > 0 else 0


def best_rank_k(a: np.ndarray, k: int) -> np.ndarray:
    """Найкраще наближення рангу k (Еккарт — Янг): обрізаний SVD."""
    u, s, vt = np.linalg.svd(np.asarray(a, float), full_matrices=False)
    return (u[:, :k] * s[:k]) @ vt[:k]
