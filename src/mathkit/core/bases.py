"""Лінійна залежність, базис, розмірність, матриця переходу (Вінберг, гл. 2 §2).

Вектори — рядки (кортежі) над ℚ (``p=None``) або 𝔽ₚ (``p`` просте); усі перевірки зводяться до
методу Гаусса з :mod:`mathkit.core.gauss`. Для скінченних полів — підрахунки (кількість векторів,
базисів, підпросторів) двома способами: формулою і повним перебором.
"""

from __future__ import annotations

import itertools
from collections.abc import Sequence
from fractions import Fraction
from math import comb, prod

from mathkit.core import gauss as G

Vec = Sequence


def rank(vectors: Sequence[Vec], p: int | None = None) -> int:
    """Розмірність лінійної оболочки ⟨a₁, …, a_k⟩ — кількість сходинок матриці з рядками aᵢ."""
    if not vectors:
        return 0
    return G.row_echelon([list(v) for v in vectors], p).rank


def is_independent(vectors: Sequence[Vec], p: int | None = None) -> bool:
    return rank(vectors, p) == len(vectors)


def dependence(vectors: Sequence[Vec], p: int | None = None) -> list | None:
    """Нетривіальна комбінація λ з Σ λᵢaᵢ = 0 або None (означення 1): ядро матриці зі стовпцями aᵢ."""
    if not vectors:
        return None
    cols = G.as_field([list(c) for c in zip(*vectors, strict=True)], p)
    ker = G.null_space(cols, p)
    return ker[0] if ker else None


def express(b: Vec, vectors: Sequence[Vec], p: int | None = None) -> list | None:
    """Коефіцієнти b = Σ λᵢaᵢ (частинний розв'язок) або None, якщо b ∉ ⟨aᵢ⟩ (лема 2)."""
    if not vectors:
        return [] if all(G._norm(x, p) == 0 for x in b) else None
    cols = [list(c) for c in zip(*vectors, strict=True)]
    s = G.solve(cols, list(b), p)
    return None if s.case == "inconsistent" else s.particular


def expressions_count(b: Vec, vectors: Sequence[Vec], p: int) -> int:
    """Кількість різних виразів b через aᵢ над 𝔽ₚ — 1 лише для незалежних aᵢ (лема 3)."""
    cols = [list(c) for c in zip(*vectors, strict=True)]
    return len(G.brute_force_solutions(cols, list(b), p))


def maximal_independent(
    s: Sequence[Vec], p: int | None = None, start: Sequence[int] = ()
) -> list[int]:
    """Жадібно: додаємо вектор, якщо незалежність зберігається. Результат — максимальна незалежна
    підмножина S, що містить ``start`` (пропозиція 2, теорема 3)."""
    chosen = list(start)
    if not is_independent([s[i] for i in chosen], p):
        raise ValueError("початкова система залежна")
    for i in range(len(s)):
        if i not in chosen and is_independent([s[j] for j in chosen] + [s[i]], p):
            chosen.append(i)
    return chosen


def extract_basis_by_removal(s: Sequence[Vec], p: int | None = None) -> list[int]:
    """Доведення теореми 1 дослівно: поки S залежна — викидаємо вектор, що виражається через інші."""
    idx = list(range(len(s)))
    while True:
        lam = dependence([s[i] for i in idx], p)
        if lam is None:
            return idx
        k = next(k for k, c in enumerate(lam) if c != 0)  # лема 1: з λ_k ≠ 0 вектор a_k виражається
        idx.pop(k)


def extend_to_basis(indep: Sequence[Vec], n: int, p: int | None = None) -> list[list]:
    """Теорема 3: доповнюємо незалежну систему одиничними векторами Kⁿ."""
    units = [[int(i == j) for j in range(n)] for i in range(n)]
    s = [list(v) for v in indep] + units
    chosen = maximal_independent(s, p, start=range(len(indep)))
    return [s[i] for i in chosen]


# ── Підрахунки над 𝔽_q (задачі 1, 3, 4 Вінберга) ─────────────────────────────


def all_vectors(n: int, q: int) -> list[tuple]:
    return list(itertools.product(range(q), repeat=n))


def count_ordered_bases(n: int, q: int) -> int:
    """|GL_n(𝔽_q)| = (qⁿ − 1)(qⁿ − q)⋯(qⁿ − qⁿ⁻¹): i-й вектор — будь-який поза ⟨e₁, …, e_{i−1}⟩."""
    return prod(q**n - q**i for i in range(n))


def count_ordered_bases_brute(n: int, q: int) -> int:
    vs = all_vectors(n, q)
    return sum(1 for combo in itertools.product(vs, repeat=n) if is_independent(combo, q))


def gaussian_binomial(n: int, k: int, q: int) -> int:
    """Кількість k-вимірних підпросторів 𝔽_qⁿ: (базиси k-систем) / |GL_k|."""
    if not 0 <= k <= n:
        return 0
    return prod(q**n - q**i for i in range(k)) // prod(q**k - q**i for i in range(k))


def subspaces_brute(n: int, k: int, q: int) -> set[frozenset]:
    """Усі k-вимірні підпростори як множини векторів (лінійні оболонки k незалежних векторів)."""
    out = set()
    vs = all_vectors(n, q)
    for combo in itertools.combinations(vs, k):
        if is_independent(combo, q):
            span = frozenset(
                tuple(sum(c * v[j] for c, v in zip(coef, combo, strict=True)) % q for j in range(n))
                for coef in itertools.product(range(q), repeat=k)
            )
            out.add(span)
    return out


def invertible_probability(n: int, q: int) -> float:
    """Імовірність, що випадкова n×n матриця над 𝔽_q оборотна: Π_{i=1}^{n} (1 − q^{−i})."""
    return prod(1 - q ** (-i) for i in range(1, n + 1))


# ── Матриця переходу (7)–(10) ────────────────────────────────────────────────


def transition_matrix(e: Sequence[Vec], e_new: Sequence[Vec], p: int | None = None) -> list[list]:
    """C з e′_j = Σᵢ eᵢ c_ij: j-й стовпець C — координати e′_j у базисі e."""
    cols = [express(v, e, p) for v in e_new]
    if any(c is None for c in cols):
        raise ValueError("e′ не лежить в ⟨e⟩")
    return [list(r) for r in zip(*cols, strict=True)]


def coordinates(x: Vec, e: Sequence[Vec], p: int | None = None) -> list:
    c = express(x, e, p)
    if c is None:
        raise ValueError("x ∉ ⟨e⟩")
    return c


def monomial_to_bernstein(n: int) -> list[list]:
    """Матриця переходу від мономів 1, t, …, tⁿ до базису Бернштейна B_{k,n}(t) = C(n,k)tᵏ(1−t)ⁿ⁻ᵏ:
    стовпець k — коефіцієнти B_{k,n} за степенями t."""
    c = [[Fraction(0)] * (n + 1) for _ in range(n + 1)]
    for k in range(n + 1):
        for j in range(n - k + 1):  # (1−t)^{n−k} = Σ_j C(n−k, j)(−t)^j
            c[k + j][k] += Fraction(comb(n, k) * comb(n - k, j) * (-1) ** j)
    return c
