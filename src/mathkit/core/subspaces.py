"""Підпростори: сума й перетин, узгоджений базис, лінійна незалежність підпросторів, пряма
сума й проєкції, градуювання (Вінберг, гл. 5 §1).

Підпростір задаємо скінченною системою твірних — рядками над ℚ (``p=None``) або 𝔽ₚ.
Усі обчислення точні й зводяться до методу Гаусса (:mod:`mathkit.core.gauss`).
"""

from __future__ import annotations

import itertools
from collections.abc import Sequence

import numpy as np

from mathkit.core import bases as B
from mathkit.core import gauss as G

Vec = Sequence

# ── сума і перетин ────────────────────────────────────────────────────────────


def span_basis(vectors: Sequence[Vec], p: int | None = None) -> list[list]:
    """Базис ⟨vectors⟩ — ненульові рядки зведеної сходинкової форми."""
    if not vectors:
        return []
    e = G.rref([list(v) for v in vectors], p)
    return [row for row in e.matrix[: e.rank]]


def dim(vectors: Sequence[Vec], p: int | None = None) -> int:
    return B.rank(vectors, p)


def sum_basis(u: Sequence[Vec], w: Sequence[Vec], p: int | None = None) -> list[list]:
    """U + W = ⟨U ∪ W⟩ (означення 2)."""
    return span_basis([*u, *w], p)


def intersection_basis(u: Sequence[Vec], w: Sequence[Vec], p: int | None = None) -> list[list]:
    """U ∩ W: розв'язуємо Σ aᵢuᵢ = Σ bⱼwⱼ — ядро матриці зі стовпцями u₁, …, −w₁, …;
    з кожного розв'язку беремо x = Σ aᵢuᵢ."""
    u, w = span_basis(u, p), span_basis(w, p)
    if not u or not w:
        return []
    neg = -1 if p is None else p - 1
    cols = [list(c) for c in zip(*u, *[[neg * x for x in v] for v in w], strict=True)]
    ker = G.null_space(cols, p)
    xs = [
        [G._norm(sum(a * ui[j] for a, ui in zip(k[: len(u)], u, strict=True)), p)
         for j in range(len(u[0]))]
        for k in ker
    ]  # fmt: skip
    return span_basis(xs, p)


def contains(u: Sequence[Vec], x: Vec, p: int | None = None) -> bool:
    return dim([*u, x], p) == dim(u, p)


# ── узгоджені базиси: теорема 1 ───────────────────────────────────────────────


def is_compatible(basis: Sequence[Vec], u: Sequence[Vec], p: int | None = None) -> bool:
    """Базис узгоджений з U ⇔ рівно dim U базисних векторів лежать в U (означення 1):
    вони незалежні, тож їх оболонка — підпростір U тієї ж розмірності."""
    inside = [e for e in basis if contains(u, e, p)]
    return len(inside) == dim(u, p)


def extend_within(start: Sequence[Vec], big: Sequence[Vec], p: int | None = None) -> list[list]:
    """Доповнюємо незалежну систему start ⊂ ⟨big⟩ векторами з big до базису ⟨big⟩."""
    s = [list(v) for v in start] + [list(v) for v in big]
    chosen = B.maximal_independent(s, p, start=range(len(start)))
    return [s[i] for i in chosen]


def compatible_basis(
    u: Sequence[Vec], w: Sequence[Vec], n: int, p: int | None = None
) -> tuple[list[list], dict]:
    """Побудова з доведення теореми 1: базис e₁..e_p перетину → доповнюємо до U (e_(p+1)..e_k)
    і до W (e_(k+1)..e_(k+l−p)) → разом базис U + W → доповнюємо до Kⁿ.
    Повертає базис і межі блоків {"p", "k", "k+l-p"}."""
    cap = intersection_basis(u, w, p)
    ub = extend_within(cap, span_basis(u, p), p)
    wb = extend_within(cap, span_basis(w, p), p)
    k, m = len(ub), len(cap)
    sum_part = ub + wb[m:]
    full = B.extend_to_basis(sum_part, n, p)
    return full, {"p": m, "k": k, "k+l-p": len(sum_part)}


def grassmann(u: Sequence[Vec], w: Sequence[Vec], p: int | None = None) -> tuple[int, int]:
    """(dim(U + W), dim U + dim W − dim(U ∩ W)) — наслідок теореми 1: мають бути рівні."""
    return dim(sum_basis(u, w, p), p), dim(u, p) + dim(w, p) - len(intersection_basis(u, w, p))


# ── незалежність і пряма сума ─────────────────────────────────────────────────


def independent_subspaces(spaces: Sequence[Sequence[Vec]], p: int | None = None) -> bool:
    """Пропозиція 1, 3): U₁, …, U_k незалежні ⇔ dim(U₁ + … + U_k) = Σ dim Uᵢ."""
    union = [v for s in spaces for v in span_basis(s, p)]
    return dim(union, p) == sum(dim(s, p) for s in spaces)


def pairwise_trivial(spaces: Sequence[Sequence[Vec]], p: int | None = None) -> bool:
    return all(not intersection_basis(a, b, p) for a, b in itertools.combinations(spaces, 2))


def decompose(spaces: Sequence[Sequence[Vec]], v: Vec, p: int | None = None) -> list[list]:
    """v = u₁ + … + u_k, uᵢ ∈ Uᵢ — проєкції v на Uᵢ вздовж решти доданків (означення 5)."""
    bases = [span_basis(s, p) for s in spaces]
    union = [x for b in bases for x in b]
    coef = B.express(v, union, p)
    if coef is None:
        raise ValueError("v не лежить у сумі")
    out, i = [], 0
    n = len(v)
    for b in bases:
        c = coef[i : i + len(b)]
        out.append(
            [G._norm(sum(cj * bj[t] for cj, bj in zip(c, b, strict=True)), p) for t in range(n)]
        )
        i += len(b)
    return out


def projection_matrix(u: np.ndarray, w: np.ndarray) -> np.ndarray:
    """Матриця проєкції ℝⁿ = U ⊕ W на U вздовж W (стовпці u, w — базиси): P = [U 0][U W]⁻¹."""
    m = np.hstack([u, w])
    return np.hstack([u, np.zeros_like(w)]) @ np.linalg.inv(m)


# ── приклади прямих сум ───────────────────────────────────────────────────────


def sym_skew(a: Sequence[Sequence], p: int | None = None) -> tuple[list[list], list[list]]:
    """A = ½(A + Aᵀ) + ½(A − Aᵀ) — потребує char K ≠ 2 (приклад 1)."""
    if p == 2:
        raise ZeroDivisionError("char K = 2: ½ не існує")
    half = G._inv(2, p)
    n = len(a)
    s = [[G._norm(half * (a[i][j] + a[j][i]), p) for j in range(n)] for i in range(n)]
    k = [[G._norm(half * (a[i][j] - a[j][i]), p) for j in range(n)] for i in range(n)]
    return s, k


def matrix_space_basis(n: int, kind: str) -> list[list]:
    """Базиси Lₙ⁺ (kind="sym") і Lₙ⁻ (kind="skew") як вектори довжини n² (рядок за рядком)."""
    out = []
    for i in range(n):
        for j in range(i, n):
            if kind == "skew" and i == j:
                continue
            m = [[0] * n for _ in range(n)]
            m[i][j] = 1
            m[j][i] = 1 if kind == "sym" else (-1 if i != j else 0)
            out.append([x for row in m for x in row])
    return out


def even_odd(f, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """f = (f(x) + f(−x))/2 + (f(x) − f(−x))/2 — парна й непарна частини (приклад 2)."""
    return (f(x) + f(-x)) / 2, (f(x) - f(-x)) / 2


# ── градуювання ───────────────────────────────────────────────────────────────


def matrix_degree(i: int, j: int) -> int:
    """Задача 3: E_ij має степінь j − i."""
    return j - i


def unit_product(i: int, j: int, k: int, m: int) -> tuple[int, int] | None:
    """E_ij E_km = δ_jk E_im (None — нульова матриця)."""
    return (i, m) if j == k else None


def homogeneous_parts(poly: dict[tuple[int, ...], object]) -> dict[int, dict]:
    """Розклад многочлена {показники: коефіцієнт} у суму однорідних компонент (приклад 4)."""
    out: dict[int, dict] = {}
    for exps, c in poly.items():
        if c:
            out.setdefault(sum(exps), {})[exps] = c
    return out


# ── підрахунки над 𝔽_q ───────────────────────────────────────────────────────


def intersection_profile(n: int, k: int, m: int, q: int) -> dict[int, int]:
    """Перебір над 𝔽_q: кількість упорядкованих пар (U, W), dim U = k, dim W = m, за dim(U ∩ W)."""
    us = [sorted(s) for s in B.subspaces_brute(n, k, q)]
    ws = us if m == k else [sorted(s) for s in B.subspaces_brute(n, m, q)]
    out: dict[int, int] = {}
    for a in us:
        sa = set(map(tuple, a))
        for b in ws:
            d = _dim_of_set(sa & set(map(tuple, b)), q)
            out[d] = out.get(d, 0) + 1
    return dict(sorted(out.items()))


def _dim_of_set(points: set, q: int) -> int:
    """|S| = q^d для підпростору S."""
    d, size = 0, 1
    while size < len(points):
        size *= q
        d += 1
    return d


def pairs_with_intersection(n: int, k: int, m: int, d: int, q: int) -> int:
    """Формула: [n k]_q · q^((k−d)(m−d)) · [k d]_q · [n−k m−d]_q — кількість (U, W) з dim(U ∩ W) = d.
    Вибір U; потім D ⊂ U (dim d); потім W/D — m−d-вимірний підпростір Kⁿ/D, що перетинає U/D у 0."""
    gb = B.gaussian_binomial
    if d > min(k, m) or m - d > n - k:
        return 0
    return gb(n, k, q) * gb(k, d, q) * gb(n - k, m - d, q) * q ** ((k - d) * (m - d))
