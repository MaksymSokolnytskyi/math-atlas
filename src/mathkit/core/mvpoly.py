"""Многочлени від кількох змінних (Вінберг, гл. 3 §7–8).

Многочлен — словник {показники (k₁, …, kₙ): коефіцієнт}, без нульових коефіцієнтів. Коефіцієнти —
int / Fraction / float, або лишки за модулем p (аргумент `p`). Тут же лексикографічний порядок,
однорідні компоненти, функції над скінченним полем, симетричні многочлени.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Iterable, Sequence

Mono = tuple[int, ...]
MvPoly = dict[Mono, object]


# ── арифметика ───────────────────────────────────────────────────────────────


def mv(terms: Iterable[tuple[object, Sequence[int]]], p: int | None = None) -> MvPoly:
    """Многочлен з пар (коефіцієнт, показники); подібні члени зводяться."""
    out: MvPoly = {}
    for c, k in terms:
        k = tuple(k)
        out[k] = out.get(k, 0) + c
    return mv_norm(out, p)


def mv_norm(f: MvPoly, p: int | None = None) -> MvPoly:
    if p is not None:
        f = {k: c % p for k, c in f.items()}
    return {k: c for k, c in f.items() if c != 0}


def nvars(f: MvPoly) -> int:
    return len(next(iter(f))) if f else 0


def var(i: int, n: int) -> MvPoly:
    """Змінна x_{i+1} у K[x₁, …, xₙ]."""
    return {tuple(int(j == i) for j in range(n)): 1}


def const(c, n: int) -> MvPoly:
    return {(0,) * n: c} if c else {}


def mv_add(f: MvPoly, g: MvPoly, p: int | None = None) -> MvPoly:
    out = dict(f)
    for k, c in g.items():
        out[k] = out.get(k, 0) + c
    return mv_norm(out, p)


def mv_scale(f: MvPoly, a, p: int | None = None) -> MvPoly:
    return mv_norm({k: a * c for k, c in f.items()}, p)


def mv_sub(f: MvPoly, g: MvPoly, p: int | None = None) -> MvPoly:
    return mv_add(f, mv_scale(g, -1), p)


def mv_mul(f: MvPoly, g: MvPoly, p: int | None = None) -> MvPoly:
    out: MvPoly = {}
    for (a, ca), (b, cb) in itertools.product(f.items(), g.items()):
        k = tuple(x + y for x, y in zip(a, b, strict=True))
        out[k] = out.get(k, 0) + ca * cb
    return mv_norm(out, p)


def mv_pow(f: MvPoly, e: int, n: int, p: int | None = None) -> MvPoly:
    out = const(1, n)
    for _ in range(e):
        out = mv_mul(out, f, p)
    return out


def mv_eval(f: MvPoly, x: Sequence, p: int | None = None):
    s = sum(c * math.prod(xi**ki for xi, ki in zip(x, k, strict=True)) for k, c in f.items())
    return s % p if p is not None else s


# ── степені й однорідні компоненти ───────────────────────────────────────────


def total_degree(f: MvPoly) -> int:
    """Степінь за сукупністю змінних; для 0 — −1 (умовно)."""
    return max((sum(k) for k in f), default=-1)


def degree_in(f: MvPoly, i: int) -> int:
    return max((k[i] for k in f), default=-1)


def homogeneous_components(f: MvPoly) -> dict[int, MvPoly]:
    out: dict[int, MvPoly] = {}
    for k, c in f.items():
        out.setdefault(sum(k), {})[k] = c
    return out


def is_homogeneous(f: MvPoly) -> bool:
    return len(homogeneous_components(f)) <= 1


def monomials_of_degree(n: int, d: int) -> list[Mono]:
    """Усі (k₁, …, kₙ) з k₁ + … + kₙ = d («зірки й перегородки»)."""
    out = []
    for bars in itertools.combinations(range(d + n - 1), n - 1):
        cuts = (-1, *bars, d + n - 1)
        out.append(tuple(b - a - 1 for a, b in itertools.pairwise(cuts)))
    return out


def count_monomials(n: int, d: int) -> int:
    """Задача 1: розмірність однорідних степеня d від n змінних — C(n + d − 1, d)."""
    return math.comb(n + d - 1, d)


def as_poly_in_first(f: MvPoly) -> list[MvPoly]:
    """(13): f = Σ f_k(x₂, …, xₙ) x₁ᵏ; повертає [f₀, f₁, …]."""
    out: list[MvPoly] = [{} for _ in range(degree_in(f, 0) + 1)]
    for k, c in f.items():
        out[k[0]][k[1:]] = c
    return out


# ── лексикографічний порядок ─────────────────────────────────────────────────


def lex_greater(u: Mono, v: Mono) -> bool:
    """u ≻ v: перша змінна з різними показниками входить в u з більшим показником."""
    return u > v  # порівняння кортежів у Python — саме лексикографічне


def grlex_key(u: Mono) -> tuple:
    """Градуйований лексикографічний: спершу степінь, потім лекс."""
    return (sum(u), u)


def lex_sorted(f: MvPoly, key: Callable = lambda u: u) -> list[tuple[Mono, object]]:
    """Члени за спаданням порядку (лекс за замовчуванням)."""
    return sorted(f.items(), key=lambda t: key(t[0]), reverse=True)


def leading_term(f: MvPoly, key: Callable = lambda u: u) -> tuple[Mono, object]:
    """Старший член (показники, коефіцієнт) — пропозиція 3 §7."""
    k = max(f, key=key)
    return k, f[k]


# ── функції над скінченним полем 𝔽_p ─────────────────────────────────────────


def function_table(f: MvPoly, n: int, p: int) -> tuple[int, ...]:
    """Значення f на всіх точках 𝔽_pⁿ (у фіксованому порядку product)."""
    return tuple(mv_eval(f, x, p) for x in itertools.product(range(p), repeat=n))


def reduce_exponents(f: MvPoly, p: int) -> MvPoly:
    """Найменший представник функції: xᵖ = x на 𝔽_p, тож показник k ≥ 1 замінюємо на 1 + (k − 1) mod (p − 1)."""

    def red(k: int) -> int:
        return k if k == 0 else 1 + (k - 1) % (p - 1)

    return mv([(c, tuple(map(red, k))) for k, c in f.items()], p)


def monomial_function_matrix(n: int, p: int) -> list[list[int]]:
    """Задача 2: рядки — одночлени з kᵢ < p, стовпці — точки 𝔽_pⁿ."""
    monos = list(itertools.product(range(p), repeat=n))
    return [list(function_table({k: 1}, n, p)) for k in monos]


def rank_mod_p(m: list[list[int]], p: int) -> int:
    m = [row[:] for row in m]
    r = 0
    for col in range(len(m[0]) if m else 0):
        piv = next((i for i in range(r, len(m)) if m[i][col] % p), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][col], -1, p)
        m[r] = [x * inv % p for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col]:
                f = m[i][col]
                m[i] = [(a - f * b) % p for a, b in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def interpolate_function(values: Sequence[int], n: int, p: int) -> MvPoly:
    """Многочлен з kᵢ < p, що задає функцію 𝔽_pⁿ → 𝔽_p з даними значеннями (задача 2).
    Індикатор точки a: Π (1 − (xᵢ − aᵢ)^{p−1})."""
    out: MvPoly = {}
    for a, v in zip(itertools.product(range(p), repeat=n), values, strict=True):
        if not v % p:
            continue
        ind = const(1, n)
        for i in range(n):
            xi_minus = mv_add(var(i, n), const(-a[i] % p, n), p)
            ind = mv_mul(ind, mv_sub(const(1, n), mv_pow(xi_minus, p - 1, n, p), p), p)
        out = mv_add(out, mv_scale(ind, v, p), p)
    return out


# ── симетричні многочлени (§8) ───────────────────────────────────────────────


def permute(f: MvPoly, perm: Sequence[int]) -> MvPoly:
    """Підстановка x_i ↦ x_{perm[i]}."""
    out: MvPoly = {}
    for k, c in f.items():
        nk = [0] * len(k)
        for i, ki in enumerate(k):
            nk[perm[i]] = ki
        out[tuple(nk)] = c
    return out


def is_symmetric(f: MvPoly, n: int | None = None) -> bool:
    n = n if n is not None else nvars(f)
    return all(
        permute(f, t) == f
        for t in (
            tuple(j if j not in (0, i) else (i if j == 0 else 0) for j in range(n))
            for i in range(1, n)
        )
    )


def elementary(n: int, k: int) -> MvPoly:
    """σ_k(x₁, …, xₙ)."""
    if k == 0:
        return const(1, n)
    return {tuple(int(i in s) for i in range(n)): 1 for s in itertools.combinations(range(n), k)}


def power_sum(n: int, k: int) -> MvPoly:
    """s_k = x₁ᵏ + … + xₙᵏ."""
    return {tuple(k * (i == j) for j in range(n)): 1 for i in range(n)} if k else const(n, n)


def vandermonde(n: int) -> MvPoly:
    """V = Π_{i>j} (x_i − x_j)."""
    out = const(1, n)
    for j, i in itertools.combinations(range(n), 2):
        out = mv_mul(out, mv_sub(var(i, n), var(j, n)))
    return out


# ── лема Шварца — Зіппеля ───────────────────────────────────────────────────


def zero_fraction(f: MvPoly, S: Sequence, n: int) -> float:
    """Частка точок Sⁿ, де f = 0 (повний перебір)."""
    pts = list(itertools.product(S, repeat=n))
    return sum(mv_eval(f, x) == 0 for x in pts) / len(pts)


def identity_test(f: MvPoly, g: MvPoly, n: int, S: Sequence, trials: int, rng) -> bool:
    """Імовірнісна перевірка f ≡ g: хибне «так» з імовірністю ≤ (deg/|S|)^trials."""
    h = mv_sub(f, g)
    for _ in range(trials):
        x = [S[int(rng.integers(len(S)))] for _ in range(n)]
        if mv_eval(h, x) != 0:
            return False
    return True
