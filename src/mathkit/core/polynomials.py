"""Алгебра многочленів K[x] (Вінберг, гл. 3): многочлен = фінітна послідовність коефіцієнтів.

Подання — список коефіцієнтів **за зростанням степенів** ``[a0, a1, …, an]`` без старших нулів
(нульовий многочлен — ``[]``). Поле: ``p=None`` — ℚ (``Fraction``), ``p`` просте — 𝔽ₚ, як у
:mod:`mathkit.core.gauss`. Тут: операції й степінь, ділення з остачею, схема Горнера, значення
й функції над 𝔽ₚ, інтерполяція, формальні степеневі ряди K[[x]].
"""

from __future__ import annotations

import itertools
from collections.abc import Sequence
from fractions import Fraction

from mathkit.core import gauss as G

Poly = list


def norm(f: Sequence, p: int | None = None) -> Poly:
    """Зводить коефіцієнти в поле і відкидає старші нулі."""
    out = [G._norm(c, p) for c in f]
    while out and out[-1] == 0:
        out.pop()
    return out


def deg(f: Sequence) -> float:
    """Степінь; для нульового многочлена −∞ (як у Вінберга, зауваження після (1)–(2))."""
    return len(f) - 1 if f else float("-inf")


def add(f: Sequence, g: Sequence, p: int | None = None) -> Poly:
    n = max(len(f), len(g))
    return norm([(f[k] if k < len(f) else 0) + (g[k] if k < len(g) else 0) for k in range(n)], p)


def neg(f: Sequence, p: int | None = None) -> Poly:
    return norm([-c for c in f], p)


def sub(f: Sequence, g: Sequence, p: int | None = None) -> Poly:
    return add(f, neg(g, p), p)


def scale(c, f: Sequence, p: int | None = None) -> Poly:
    return norm([c * a for a in f], p)


def mul(f: Sequence, g: Sequence, p: int | None = None) -> Poly:
    """Згортка коефіцієнтів: c_k = Σ_{l} a_l b_{k−l} (зауваження 4) — e_k e_l = e_{k+l}."""
    if not f or not g:
        return []
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] += a * b
    return norm(out, p)


def monomial(k: int, c=1) -> Poly:
    return [0] * k + [c]


def power(f: Sequence, n: int, p: int | None = None) -> Poly:
    out: Poly = [1]
    for _ in range(n):
        out = mul(out, f, p)
    return norm(out, p)


def divmod_poly(f: Sequence, g: Sequence, p: int | None = None) -> tuple[Poly, Poly]:
    """Теорема 2 §1: f = q g + r, r = 0 або deg r < deg g. «Ділення кутом»."""
    g = norm(g, p)
    if not g:
        raise ZeroDivisionError("ділення на нульовий многочлен")
    r = norm(f, p)
    q = [G._norm(0, p)] * max(len(r) - len(g) + 1, 0)
    inv = G._inv(g[-1], p)
    while r and len(r) >= len(g):
        k = len(r) - len(g)
        c = G._norm(r[-1] * inv, p)
        q[k] = c
        r = sub(r, mul(monomial(k, c), g, p), p)
    return norm(q, p), r


def division_steps(f: Sequence, g: Sequence, p: int | None = None) -> list[tuple[Poly, Poly]]:
    """Проміжні (частка, остача) «ділення кутом» — для анімації."""
    g = norm(g, p)
    r = norm(f, p)
    q: Poly = []
    steps = [(q, r)]
    inv = G._inv(g[-1], p)
    while r and len(r) >= len(g):
        k = len(r) - len(g)
        c = G._norm(r[-1] * inv, p)
        q = add(q, monomial(k, c), p)
        r = sub(r, mul(monomial(k, c), g, p), p)
        steps.append((q, r))
    return steps


def evaluate(f: Sequence, c, p: int | None = None):
    """f(c) схемою Горнера."""
    return horner(f, c, p)[1]


def horner(f: Sequence, c, p: int | None = None) -> tuple[Poly, object]:
    """Ділення на x − c схемою Горнера: f = (x − c)·q + r, r = f(c) (теорема Безу).

    Рекурентність b₀ = a₀, b_k = a_k + c·b_{k−1} — коефіцієнти за **спаданням** степенів."""
    f = norm(f, p)
    if not f:
        return [], G._norm(0, p)
    desc = f[::-1]
    b = [desc[0]]
    for a in desc[1:]:
        b.append(G._norm(a + c * b[-1], p))
    r = b.pop()
    return norm(b[::-1], p), r


def horner_table(f_desc: Sequence, c) -> list:
    """Другий рядок таблиці Горнера (b₀, …, b_{n−1}, r) для коефіцієнтів за спаданням."""
    b = [f_desc[0]]
    for a in f_desc[1:]:
        b.append(a + c * b[-1])
    return b


def naive_eval_mults(n: int) -> int:
    """Множень при обчисленні Σ a_k c^k «в лоб» (кожен степінь окремо): Σ_{k≤n} k."""
    return n * (n + 1) // 2


def function_table(f: Sequence, p: int) -> tuple[int, ...]:
    """Функція 𝔽ₚ → 𝔽ₚ, яку визначає многочлен."""
    return tuple(evaluate(f, c, p) for c in range(p))


def polys_of_degree_below(n: int, p: int):
    """Усі многочлени степеня < n над 𝔽ₚ (як нормалізовані списки)."""
    for coeffs in itertools.product(range(p), repeat=n):
        yield norm(list(coeffs), p)


def lagrange(xs: Sequence, ys: Sequence, p: int | None = None) -> Poly:
    """Задача 1 §1: єдиний многочлен степеня < n з f(xᵢ) = yᵢ (формула Лагранжа)."""
    n = len(xs)
    if len(set(G._norm(x, p) for x in xs)) != n:
        raise ValueError("вузли мають бути різними")
    out: Poly = []
    for i in range(n):
        basis: Poly = [1]
        denom = G._norm(1, p)
        for j in range(n):
            if j != i:
                basis = mul(basis, [-xs[j], 1], p)
                denom = G._norm(denom * (xs[i] - xs[j]), p)
        out = add(out, scale(G._norm(ys[i] * G._inv(denom, p), p), basis, p), p)
    return out


def lagrange_basis(xs: Sequence, i: int) -> Poly:
    basis: Poly = [Fraction(1)]
    for j, xj in enumerate(xs):
        if j != i:
            basis = mul(basis, [Fraction(-xj) / (xs[i] - xj), Fraction(1) / (xs[i] - xj)])
    return basis


# ── K[[x]]: формальні степеневі ряди (обрізані до N членів) ────────────────────


def series_mul(a: Sequence, b: Sequence, n: int, p: int | None = None) -> list:
    """Перші n коефіцієнтів добутку рядів (та сама згортка, зауваження 4)."""
    return [
        G._norm(sum(a[i] * b[k - i] for i in range(k + 1) if i < len(a) and k - i < len(b)), p)
        for k in range(n)
    ]


def series_inverse(a: Sequence, n: int, p: int | None = None) -> list:
    """Обернений ряд (перші n членів); існує ⇔ a₀ ≠ 0."""
    if G._norm(a[0], p) == 0:
        raise ZeroDivisionError("ряд з нульовим вільним членом не оборотний")
    inv0 = G._inv(a[0], p)
    b = [G._norm(inv0, p)]
    for k in range(1, n):
        s = sum(a[i] * b[k - i] for i in range(1, k + 1) if i < len(a))
        b.append(G._norm(-s * inv0, p))
    return b


def order(a: Sequence) -> float:
    """Порядок ряду — номер першого ненульового коефіцієнта (∞ для нуля)."""
    return next((k for k, c in enumerate(a) if c != 0), float("inf"))


# ── §2: корені, кратність, Вієт, похідна, Тейлор ───────────────────────────────


def derivative(f: Sequence, p: int | None = None) -> Poly:
    """Формальна похідна: D xⁿ = n xⁿ⁻¹ (пропозиція 1 §2) — над будь-яким полем."""
    return norm([k * f[k] for k in range(1, len(f))], p)


def roots_fp(f: Sequence, p: int) -> list[int]:
    """Усі корені в 𝔽ₚ перебором."""
    return [c for c in range(p) if evaluate(f, c, p) == 0]


def multiplicity(f: Sequence, c, p: int | None = None) -> int:
    """Кратність кореня c: найбільше k з (x − c)ᵏ | f (0, якщо не корінь)."""
    f = norm(f, p)
    if not f:
        raise ValueError("кратність кореня нульового многочлена не означена")
    k = 0
    while True:
        q, r = horner(f, c, p)
        if r != 0:
            return k
        f, k = q, k + 1


def taylor_shift(f: Sequence, c, p: int | None = None) -> Poly:
    """Коефіцієнти розкладу (7) f = Σ b_k (x − c)^k — послідовні ділення Горнером (приклад 3)."""
    f = norm(f, p)
    b = []
    while f:
        f, r = horner(f, c, p)
        b.append(r)
    return b


def from_roots(roots: Sequence, p: int | None = None) -> Poly:
    """Нормований многочлен Π (x − cᵢ)."""
    out: Poly = [1]
    for c in roots:
        out = mul(out, [-c, 1], p)
    return norm(out, p)


def elementary_symmetric(roots: Sequence, k: int):
    """σ_k = Σ_{i₁<…<i_k} c_{i₁}⋯c_{i_k}."""
    total = 0
    for combo in itertools.combinations(roots, k):
        prod = 1
        for c in combo:
            prod *= c
        total += prod
    return total


def vieta_coefficients(roots: Sequence) -> list:
    """Формули Вієта: коефіцієнти a₁, …, aₙ нормованого xⁿ + a₁xⁿ⁻¹ + … + aₙ, aₖ = (−1)ᵏ σₖ."""
    return [(-1) ** k * elementary_symmetric(roots, k) for k in range(1, len(roots) + 1)]
