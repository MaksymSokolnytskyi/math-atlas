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


# ── основна теорема про симетричні многочлени (§8) ─────────────────────────────


def lemma2_exponents(k: Sequence[int]) -> Mono:
    """(17): l_i = k_i − k_{i+1}, l_n = k_n — показники σ₁^l₁…σₙ^lₙ зі старшим членом x^k."""
    k = tuple(k)
    return (*(a - b for a, b in itertools.pairwise(k)), k[-1])


def sigma_power(ls: Sequence[int], n: int) -> MvPoly:
    """σ₁^l₁ σ₂^l₂ … σₙ^lₙ як многочлен від x."""
    out = const(1, n)
    for i, li in enumerate(ls):
        out = mv_mul(out, mv_pow(elementary(n, i + 1), li, n))
    return out


def from_elementary(F: MvPoly, n: int) -> MvPoly:
    """F(σ₁, …, σₙ) ∈ K[x₁, …, xₙ]."""
    out: MvPoly = {}
    for ls, c in F.items():
        out = mv_add(out, mv_scale(sigma_power(ls, n), c))
    return out


def to_elementary(f: MvPoly, n: int, trace: list | None = None) -> MvPoly:
    """Теорема 1 §8: F з F(σ₁, …, σₙ) = f. Алгоритм доведення: віднімаємо c·σ^l зі старшим
    членом, що дорівнює старшому члену залишку, поки залишок не стане нулем.
    У `trace` (якщо передано) — кроки (u_m, l, c)."""
    if not is_symmetric(f, n) and f:
        raise ValueError("многочлен не симетричний")
    F: MvPoly = {}
    rest = dict(f)
    while rest:
        k, c = leading_term(rest)
        assert all(a >= b for a, b in itertools.pairwise(k)), "лема 1"
        ls = lemma2_exponents(k)
        F[ls] = F.get(ls, 0) + c
        if trace is not None:
            trace.append((k, ls, c))
        rest = mv_sub(rest, mv_scale(sigma_power(ls, n), c))
    return mv_norm(F)


def candidate_exponents(top: Mono, degree: int) -> list[Mono]:
    """Приклад 7: усі незростаючі набори показників суми `degree`, не старші за `top`."""
    n = len(top)
    out = [
        k
        for k in itertools.product(range(top[0], -1, -1), repeat=n)
        if sum(k) == degree and all(a >= b for a, b in itertools.pairwise(k)) and k <= top
    ]
    return sorted(out, reverse=True)


def eval_elementary_at_coefficients(F: MvPoly, coeffs_desc: Sequence):
    """(20): f(c₁, …, cₙ) = F(−a₁/a₀, a₂/a₀, …, (−1)ⁿaₙ/a₀) для a₀xⁿ + a₁xⁿ⁻¹ + … + aₙ."""
    from fractions import Fraction

    a0 = coeffs_desc[0]
    sig = [
        (-1) ** k * Fraction(coeffs_desc[k]) / a0
        if isinstance(a0, int)
        else (-1) ** k * coeffs_desc[k] / a0
        for k in range(1, len(coeffs_desc))
    ]
    return mv_eval(F, sig)


def newton_power_sums(e: Sequence, m: int) -> list:
    """Тотожності Ньютона: s₁, …, s_m з σ₁, …, σₙ (σ_k = 0 при k > n).
    s_k = Σ_{i=1}^{k−1} (−1)^{i−1} σ_i s_{k−i} + (−1)^{k−1} k σ_k."""
    e = list(e)
    sig = lambda i: e[i - 1] if i <= len(e) else 0  # noqa: E731
    s: list = []
    for k in range(1, m + 1):
        v = sum((-1) ** (i - 1) * sig(i) * s[k - i - 1] for i in range(1, k)) + (-1) ** (
            k - 1
        ) * k * sig(k)
        s.append(v)
    return s


def newton_elementary(s: Sequence, n: int) -> list:
    """Обернено: σ₁, …, σₙ зі степеневих сум s₁, …, sₙ (потрібне ділення на k: char K = 0 або > n)."""
    from fractions import Fraction

    e: list = []
    for k in range(1, n + 1):
        # k σ_k = Σ_{i=0}^{k−1} (−1)^{i} σ_i s_{k−i} · (−1)^{k−1}  (σ₀ = 1) — та сама рекурсія Ньютона
        acc = sum((-1) ** i * (e[i - 1] if i else 1) * s[k - i - 1] for i in range(k))
        e.append(
            (-1) ** (k - 1) * Fraction(acc) / k
            if isinstance(acc, int)
            else (-1) ** (k - 1) * acc / k
        )
    return e


def cubic_resolvent(p, q, r) -> list:
    """(22): y³ − p y² − 4r y + (4pr − q²) для x⁴ + p x² + q x + r; коефіцієнти за зростанням."""
    return [4 * p * r - q * q, -4 * r, -p, 1]


def solve_quartic(p: complex, q: complex, r: complex) -> list[complex]:
    """Корені x⁴ + px² + qx + r через кубічну резольвенту (приклад 8, задача 2):
    c = ½(±√(d₁ − p) ± √(d₂ − p) ± √(d₃ − p)) з парною кількістю мінусів, добуток коренів = −q."""
    import numpy as np

    d = np.roots([1, -p, -4 * r, 4 * p * r - q * q])
    w = [complex(np.sqrt(complex(di - p))) for di in d]
    if abs(w[0] * w[1] * w[2] + q) > abs(-w[0] * w[1] * w[2] + q):  # (23): w₁w₂w₃ = −q
        w[2] = -w[2]
    signs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    return [0.5 * (a * w[0] + b * w[1] + c * w[2]) for a, b, c in signs]
