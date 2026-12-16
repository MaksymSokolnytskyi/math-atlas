"""Поле відношень і раціональні дроби K(x) (Вінберг, гл. 3 §10).

Дріб — пара (чисельник, знаменник) многочленів (коефіцієнти за зростанням) над ℚ (Fraction) або
𝔽_p (аргумент `p`). Нескоротний вигляд: ділимо на НСД, знаменник нормований. Тут же ціла частина
(пропозиція 2), розклад за взаємно простими знаменниками (пропозиція 3), простіші дроби (теорема 1)
і формула (36).
"""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction

from mathkit.core import euclidean as E
from mathkit.core import polynomials as P

Poly = list
Frac = tuple[Poly, Poly]


def _ring(p: int | None):
    return E.poly_ring(p)


def _coerce(f: Sequence, p: int | None) -> Poly:
    return P.norm([int(c) % p for c in f], p) if p is not None else P.norm([Fraction(c) for c in f])


def _inv(c, p: int | None):
    return pow(int(c), -1, p) if p is not None else 1 / Fraction(c)


def reduce(num: Sequence, den: Sequence, p: int | None = None) -> Frac:
    """Нескоротний вигляд a/b: (a, b) = 1, b нормований (наслідок пропозиції 1)."""
    num, den = _coerce(num, p), _coerce(den, p)
    if not den:
        raise ZeroDivisionError("знаменник 0")
    if not num:
        return [], [1]
    d = E.gcd(_ring(p), num, den)
    num, den = P.divmod_poly(num, d, p)[0], P.divmod_poly(den, d, p)[0]
    lc = _inv(den[-1], p)
    return P.scale(lc, num, p), P.scale(lc, den, p)


def equivalent(a: Frac, b: Frac, p: int | None = None) -> bool:
    """(a₁, b₁) ∼ (a₂, b₂) ⇔ a₁b₂ = a₂b₁."""
    return P.mul(a[0], b[1], p) == P.mul(b[0], a[1], p)


def add(a: Frac, b: Frac, p: int | None = None) -> Frac:
    return reduce(P.add(P.mul(a[0], b[1], p), P.mul(b[0], a[1], p), p), P.mul(a[1], b[1], p), p)


def mul(a: Frac, b: Frac, p: int | None = None) -> Frac:
    return reduce(P.mul(a[0], b[0], p), P.mul(a[1], b[1], p), p)


def neg(a: Frac, p: int | None = None) -> Frac:
    return reduce(P.neg(a[0], p), a[1], p)


def inv(a: Frac, p: int | None = None) -> Frac:
    return reduce(a[1], a[0], p)


def evaluate(a: Frac, c):
    """Значення дробу в точці c (де знаменник нескоротного вигляду ≠ 0)."""
    num, den = reduce(*a)
    return P.evaluate(num, c) / P.evaluate(den, c)


def is_proper(a: Frac) -> bool:
    """Правильний дріб: deg f < deg g."""
    return len(P.norm(a[0])) < len(P.norm(a[1]))


def integer_part(num: Sequence, den: Sequence, p: int | None = None) -> tuple[Poly, Frac]:
    """Пропозиція 2, (35): f/g = q + r/g, deg r < deg g."""
    num, den = _coerce(num, p), _coerce(den, p)
    q, r = P.divmod_poly(num, den, p)
    return q, (r, den)


def split_coprime(
    f: Sequence, g1: Sequence, g2: Sequence, p: int | None = None
) -> tuple[Poly, Poly]:
    """Пропозиція 3 (s = 2): правильний f/(g₁g₂), (g₁, g₂) = 1 ⇒ f/(g₁g₂) = r₁/g₁ + r₂/g₂.
    Через Безу: g₁u₁ + g₂u₂ = f ⇒ f/(g₁g₂) = u₂/g₁ + u₁/g₂, потім відкидаємо цілі частини."""
    ring = _ring(p)
    f, g1, g2 = _coerce(f, p), _coerce(g1, p), _coerce(g2, p)
    d, u, v = E.ext_gcd(ring, g1, g2)  # g₁u + g₂v = d — стала
    assert len(d) == 1, "знаменники не взаємно прості"
    c = _inv(d[0], p)
    u1, u2 = P.scale(c, P.mul(u, f, p), p), P.scale(c, P.mul(v, f, p), p)  # g₁u₁ + g₂u₂ = f
    r1 = P.divmod_poly(u2, g1, p)[1]
    r2 = P.divmod_poly(u1, g2, p)[1]
    return r1, r2


def partial_fractions(
    f: Sequence, factors: Sequence[tuple[Sequence, int]], p: int | None = None
) -> list:
    """Теорема 1: f/(Π pᵢ^{kᵢ}) як сума простіших дробей. `factors` — [(pᵢ, kᵢ)] з попарно взаємно
    простими незвідними pᵢ; f/g — правильний. Повертає [(pᵢ, j, rᵢⱼ)]: доданок rᵢⱼ/pᵢʲ."""
    f = _coerce(f, p)
    powers = [P.power(_coerce(q, p), k, p) for q, k in factors]
    out = []
    # пропозиція 3: f/g = Σ fᵢ / pᵢ^{kᵢ}, по одному множнику (індукція за s)
    rest_num = f
    for i, ((q, k), qk) in enumerate(zip(factors, powers, strict=True)):
        others = [1]
        for qj in powers[i + 1 :]:
            others = P.mul(others, qj, p)
        if i < len(factors) - 1:
            fi, rest_num = split_coprime(rest_num, qk, others, p)
        else:
            fi = P.divmod_poly(rest_num, qk, p)[1]
        # fᵢ / q^k = Σ_j r_j / q^j: «q-кові цифри» fᵢ
        q = _coerce(q, p)
        cur = fi
        digits = []
        for _ in range(k):
            cur, r = P.divmod_poly(cur, q, p)
            digits.append(r)
        # fᵢ = d₀ + d₁q + … + d_{k−1}q^{k−1} ⇒ fᵢ/q^k = Σ d_m / q^{k−m}
        for m, d in enumerate(digits):
            if d:
                out.append((q, k - m, d))
    return out


def sum_terms(terms: Sequence, p: int | None = None, poly_part: Sequence = ()) -> Frac:
    """Зібрати суму простіших дробей назад в один дріб."""
    acc: Frac = (_coerce(poly_part, p) if poly_part else [], [1])
    for q, j, r in terms:
        acc = add(acc, (r, P.power(q, j, p)), p)
    return acc


def residues_simple(f: Sequence, roots: Sequence) -> list:
    """(36): f/g = Σ f(cᵢ) / (g′(cᵢ)(x − cᵢ)) для g = Π(x − cᵢ), cᵢ різні, deg f < deg g."""
    import math

    out = []
    for i, c in enumerate(roots):
        dg = math.prod(c - d for j, d in enumerate(roots) if j != i)  # g′(cᵢ) = Π_{j≠i}(cᵢ − cⱼ)
        fc = P.evaluate(f, c)
        out.append(fc / dg if isinstance(c, complex | float) else Fraction(fc) / dg)
    return out
