"""Скінченнопороджені абелеві групи (Вінберг, гл. 9 §1): форма Сміта (пропозиція 1), вирівняні базиси
(теорема 5), розклад на примарні частини (теорема 6), решітки; застосування — гомології, пісочниця."""

from __future__ import annotations

import itertools
import math
from collections import Counter
from collections.abc import Sequence
from fractions import Fraction

import numpy as np

IntMat = list[list[int]]


def eye(n: int) -> IntMat:
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matmul(a: Sequence[Sequence[int]], b: Sequence[Sequence[int]]) -> IntMat:
    cols = list(zip(*b, strict=True))
    return [[sum(x * y for x, y in zip(r, c, strict=True)) for c in cols] for r in a]


def smith(c: Sequence[Sequence[int]], steps: list | None = None) -> tuple[IntMat, IntMat, IntMat]:
    """(U, D, V): U·C·V = D = diag(u₁, …, u_p), uᵢ ≥ 0, uᵢ | uᵢ₊₁; U, V цілі з визначником ±1.
    steps, якщо задано, збирає проміжні матриці — для рисунка."""
    a = [list(map(int, r)) for r in c]
    n, m = len(a), len(a[0])
    u, v = eye(n), eye(m)

    def row_add(i, j, q):  # рядок i += q · рядок j
        a[i] = [x + q * y for x, y in zip(a[i], a[j], strict=True)]
        u[i] = [x + q * y for x, y in zip(u[i], u[j], strict=True)]

    def col_add(i, j, q):
        for mat in (a, v):
            for r in mat:
                r[i] += q * r[j]

    def swap_rows(i, j):
        a[i], a[j] = a[j], a[i]
        u[i], u[j] = u[j], u[i]

    def swap_cols(i, j):
        for mat in (a, v):
            for r in mat:
                r[i], r[j] = r[j], r[i]

    def note():
        if steps is not None:
            steps.append([r[:] for r in a])

    note()
    for t in range(min(n, m)):
        while True:
            live = [(abs(a[i][j]), i, j) for i in range(t, n) for j in range(t, m) if a[i][j]]
            if not live:
                break
            _, i, j = min(live)  # найменший за модулем — у кут
            if (i, j) != (t, t):
                swap_rows(t, i)
                swap_cols(t, j)
                note()
            p = a[t][t]
            for i in range(t + 1, n):
                row_add(i, t, -(a[i][t] // p))
            for j in range(t + 1, m):
                col_add(j, t, -(a[t][j] // p))
            note()
            if any(a[i][t] for i in range(t + 1, n)) or any(a[t][j] for j in range(t + 1, m)):
                continue  # лишилася ненульова остача, менша за |p|
            bad = next((i for i in range(t + 1, n) for j in range(t + 1, m) if a[i][j] % p), None)
            if bad is None:
                break
            row_add(t, bad, 1)
            note()
        if t < n and t < m and a[t][t] < 0:
            a[t] = [-x for x in a[t]]
            u[t] = [-x for x in u[t]]
            note()
    return u, a, v


def invariant_factors(c: Sequence[Sequence[int]]) -> list[int]:
    d = smith(c)[1]
    return [d[i][i] for i in range(min(len(d), len(d[0])))]


def int_det(a: Sequence[Sequence[int]]) -> int:
    """Визначник методом Барейса — без дробів."""
    m = [list(r) for r in a]
    n, sign, prev = len(m), 1, 1
    for k in range(n - 1):
        if m[k][k] == 0:
            s = next((i for i in range(k + 1, n) if m[i][k]), None)
            if s is None:
                return 0
            m[k], m[s] = m[s], m[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) // prev
        prev = m[k][k]
    return sign * m[-1][-1] if n else 1


def determinantal_divisors(c: Sequence[Sequence[int]]) -> list[int]:
    """dᵢ — НСД мінорів порядку i (задача 3): uᵢ = dᵢ/dᵢ₋₁."""
    n, m = len(c), len(c[0])
    out = []
    for k in range(1, min(n, m) + 1):
        g = 0
        for rows in itertools.combinations(range(n), k):
            for cols in itertools.combinations(range(m), k):
                g = math.gcd(g, int_det([[c[i][j] for j in cols] for i in rows]))
        out.append(g)
    return out


# ── Групи за інваріантними множниками ──────────────────────────────────────────────────────


def prime_powers(n: int) -> list[int]:
    """n = ∏ pᵏ → [pᵏ, …] (наслідок пропозиції 2)."""
    out, p = [], 2
    while n > 1:
        if p * p > n:
            p = n
        q = 1
        while n % p == 0:
            n, q = n // p, q * p
        if q > 1:
            out.append(q)
        p += 1
    return out


def primary_decomposition(factors: Sequence[int]) -> list[int]:
    """Порядки примарних доданків (теорема 6) групи ⊕ ℤ_{uᵢ}, uᵢ > 0."""
    return sorted(q for u in factors for q in prime_powers(u))


def factors_from_primary(primary: Sequence[int]) -> list[int]:
    """Обернене: u_m — добуток найбільших степенів кожного простого, далі з решти (с. 385)."""
    by_p: dict[int, list[int]] = {}
    for q in primary:
        p = next(d for d in range(2, q + 1) if q % d == 0)
        by_p.setdefault(p, []).append(q)
    k = max(map(len, by_p.values()), default=0)
    out = [1] * k
    for qs in by_p.values():
        for i, q in enumerate(sorted(qs, reverse=True)):
            out[k - 1 - i] *= q
    return out


def order_profile(factors: Sequence[int]) -> Counter:
    """Скільки елементів кожного порядку в ⊕ ℤ_{uᵢ}."""
    c: Counter = Counter()
    for a in itertools.product(*map(range, factors)):
        c[math.lcm(*(u // math.gcd(x, u) for x, u in zip(a, factors, strict=True)))] += 1
    return c


def partitions(n: int) -> int:
    ways = [1] + [0] * n
    for k in range(1, n + 1):
        for s in range(k, n + 1):
            ways[s] += ways[s - k]
    return ways[n]


def count_abelian_groups(n: int) -> int:
    """Число абелевих груп порядку n: ∏ p(kᵢ) за показниками простих."""
    out = 1
    for q in prime_powers(n):
        p = next(d for d in range(2, q + 1) if q % d == 0)
        out *= partitions(round(math.log(q, p)))
    return out


def crt_general(residues: Sequence[int], moduli: Sequence[int]) -> tuple[int, int] | None:
    """Задача 8: x ≡ mᵢ (mod nᵢ) без взаємної простоти; None, якщо розв'язку немає."""
    x, n = 0, 1
    for r, ni in zip(residues, moduli, strict=True):
        g = math.gcd(n, ni)
        if (r - x) % g:
            return None
        k = ni // g
        t = (r - x) // g * pow(n // g, -1, k) % k if k > 1 else 0
        x, n = x + n * t, n * k
    return x % n, n


def solve_integer(a: Sequence[Sequence[int]], b: Sequence[int]) -> tuple[list[int], IntMat] | None:
    """Цілі розв'язки Ax = b: (частинний, базис однорідних) або None. U A V = D ⇒ x = V y, D y = U b."""
    u, d, v = smith(a)
    n, m = len(a), len(a[0])
    ub = [r[0] for r in matmul(u, [[x] for x in b])]
    y = [0] * m
    free = []
    for i in range(max(n, m)):
        di = d[i][i] if i < min(n, m) else 0
        if i < n:
            if (di == 0 and ub[i]) or (di and ub[i] % di):
                return None
            if di:
                y[i] = ub[i] // di
        if di == 0 and i < m:
            free.append([r[i] for r in v])
    return [r[0] for r in matmul(v, [[t] for t in y])], free


# ── Решітки ────────────────────────────────────────────────────────────────────────────────


def gauss_reduce(a, b) -> tuple[np.ndarray, np.ndarray]:
    """Зведений базис решітки на площині (Лагранж — Гаусс): |a| ≤ |b|, 2|(a, b)| ≤ |a|²."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    while True:
        if a @ a > b @ b:
            a, b = b, a
        q = round(float(a @ b) / float(a @ a))
        if q == 0:
            return a, b
        b = b - q * a


def reciprocal(basis) -> np.ndarray:
    """Обернена решітка: рядки b_j з (a_i, b_j) = 2πδ_ij."""
    return 2 * math.pi * np.linalg.inv(np.asarray(basis, float)).T


# ── Гомології й пісочниця ──────────────────────────────────────────────────────────────────


def homology(
    d_in: Sequence[Sequence[int]], d_out: Sequence[Sequence[int]]
) -> tuple[int, list[int]]:
    """Ker ∂_out / Im ∂_in: (ранг вільної частини, кручення). Стовпці — образи базису."""
    n = len(d_in)
    f_in = [u for u in invariant_factors(d_in) if u]
    r_out = sum(1 for u in invariant_factors(d_out) if u)
    return n - r_out - len(f_in), [u for u in f_in if u > 1]


def laplacian(n: int, edges: Sequence[tuple[int, int]]) -> IntMat:
    m = [[0] * n for _ in range(n)]
    for i, j in edges:
        m[i][i] += 1
        m[j][j] += 1
        m[i][j] -= 1
        m[j][i] -= 1
    return m


def sandpile_group(n: int, edges: Sequence[tuple[int, int]]) -> list[int]:
    """Інваріантні множники (≠ 1) зведеного лапласіана; їхній добуток — число кістякових дерев."""
    red = [r[1:] for r in laplacian(n, edges)[1:]]
    return [u for u in invariant_factors(red) if u != 1]


def rational_inverse(a: Sequence[Sequence[int]]) -> list[list[Fraction]]:
    n = len(a)
    m = [
        [Fraction(x) for x in r] + [Fraction(int(i == j)) for j in range(n)]
        for i, r in enumerate(a)
    ]
    for k in range(n):
        p = next(i for i in range(k, n) if m[i][k])
        m[k], m[p] = m[p], m[k]
        m[k] = [x / m[k][k] for x in m[k]]
        for i in range(n):
            if i != k:
                m[i] = [x - m[i][k] * y for x, y in zip(m[i], m[k], strict=True)]
    return [r[n:] for r in m]
