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


# ── §3: основна теорема алгебри (комплексні коефіцієнти, числа з плаваючою комою) ──────────


def c_eval(f: Sequence, z: complex) -> complex:
    """Значення многочлена з комплексними коефіцієнтами (Горнер)."""
    acc = 0j
    for a in reversed(f):
        acc = acc * z + a
    return acc


def c_taylor(f: Sequence, z0: complex) -> list[complex]:
    """Коефіцієнти розкладу f = Σ b_k (z − z0)^k повторним Горнером (як ``taylor_shift``, над ℂ)."""
    g = [complex(a) for a in f]
    out = []
    while g:
        q = [0j] * (len(g) - 1)
        acc = 0j
        for i in range(len(g) - 1, -1, -1):
            acc = acc * z0 + g[i]
            if i:
                q[i - 1] = acc
        out.append(acc)
        g = q
    return out


def dalembert_step(f: Sequence, z0: complex, tol: float = 1e-12) -> dict:
    """Лема 6 (Д'Аламбер) у формі Вінберга. f(z)/f(z0) = 1 + c_p(z−z0)^p + … + c_n(z−z0)^n;
    z1 — корінь c_p z1^p = −1; C — максимум модулів коефіцієнтів φ(t) = Σ_{j>p} c_j z1^j t^{j−p−1},
    A = (n − p)·C; беремо t = min(1/2, 1/(2A)) < 1/A і z = z0 + t·z1. Тоді гарантовано
    |f(z)/f(z0)| ≤ 1 − t^p(1 − A t) < 1."""
    b = c_taylor(f, z0)
    if abs(b[0]) <= tol:
        raise ValueError("z0 — корінь: спускатися нікуди")
    c = [x / b[0] for x in b]
    n = len(c) - 1
    p = next(j for j in range(1, n + 1) if abs(c[j]) > tol)
    z1 = (-1 / c[p]) ** (1 / p)  # одне з p значень кореня
    coeffs_phi = [c[j] * z1**j for j in range(p + 1, n + 1)]
    big_c = max((abs(x) for x in coeffs_phi), default=0.0)
    big_a = (n - p) * big_c
    t = 0.5 if big_a == 0 else min(0.5, 1 / (2 * big_a))
    z = z0 + t * z1
    return {
        "z": z,
        "p": p,
        "z1": z1,
        "A": big_a,
        "t": t,
        "ratio": abs(c_eval(f, z) / b[0]),
        "bound": 1 - t**p * (1 - big_a * t),
    }


def cauchy_bound(f: Sequence) -> float:
    """Усі корені f = a0 + … + an zⁿ лежать у крузі |z| < 1 + max_{i<n} |a_i/a_n| (задача 1)."""
    return 1 + max(abs(a) for a in f[:-1]) / abs(f[-1])


def winding_number(f: Sequence, radius: float, center: complex = 0j, m: int = 4096) -> int:
    """Скільки разів крива f(center + r e^{iθ}) обходить 0 (= кількість коренів у крузі, задача 3)."""
    import numpy as np

    th = np.linspace(0, 2 * np.pi, m + 1)
    w = np.polynomial.polynomial.polyval(center + radius * np.exp(1j * th), np.asarray(f, complex))
    d = np.diff(np.unwrap(np.angle(w)))
    return round(float(d.sum()) / (2 * np.pi))


def durand_kerner(f: Sequence, iters: int = 200, tol: float = 1e-14) -> tuple[list, list]:
    """Метод Вейєрштрасса — Дюрана — Кернера: усі n коренів одночасно,
    z_i ← z_i − f(z_i)/(a_n Π_{j≠i}(z_i − z_j)). Повертає (корені, історію ітерацій)."""
    n = len(f) - 1
    a_n = complex(f[-1])
    z = [(0.4 + 0.9j) ** k for k in range(n)]
    hist = [list(z)]
    for _ in range(iters):
        new = []
        for i, zi in enumerate(z):
            den = a_n
            for j, zj in enumerate(z):
                if j != i:
                    den *= zi - zj
            new.append(zi - c_eval(f, zi) / den)
        shift = max(abs(a - b) for a, b in zip(new, z, strict=True))
        z = new
        hist.append(list(z))
        if shift < tol:
            break
    return z, hist


def rootless_over_fp(p: int) -> Poly:
    """Π_{a∈𝔽ₚ}(x − a) + 1 = xᵖ − x + 1 — без коренів у 𝔽ₚ: скінченне поле не алгебраїчно замкнене."""
    return add(from_roots(range(p), p), [1], p)


# ── §4: корені многочленів з дійсними коефіцієнтами ───────────────────────────────────


def real_factorization(f: Sequence, tol: float = 1e-8) -> tuple[float, list, list]:
    """Наслідок теореми 1: f = a·Π(x − c_i)·Π(x² + p_j x + q_j), p_j² − 4q_j < 0 (чисельно).
    Повертає (старший коефіцієнт, дійсні корені, пари (p, q))."""
    import numpy as np

    roots = np.roots(np.asarray(f, float)[::-1])
    real = sorted(float(r.real) for r in roots if abs(r.imag) <= tol)
    upper = sorted((r for r in roots if r.imag > tol), key=lambda r: (r.real, r.imag))
    quads = [(-2 * float(r.real), float(abs(r) ** 2)) for r in upper]
    return float(f[-1]), real, quads


def sign_changes(seq: Sequence) -> int:
    """L — кількість змін знака в послідовності (нулі пропускаються)."""
    count, last = 0, 0
    for a in seq:
        if a == 0:
            continue
        s = 1 if a > 0 else -1
        if last and s != last:
            count += 1
        last = s
    return count


def descartes_bound(f: Sequence) -> int:
    """L(f) — оцінка Декарта зверху для кількості додатних коренів."""
    return sign_changes(norm(f))


def reflect(f: Sequence) -> Poly:
    """f̄(x) = (−1)ⁿ f(−x): додатні корені f̄ — це від'ємні корені f, узяті з мінусом."""
    f = norm(f)
    n = len(f) - 1
    return [(-1) ** (n + k) * a for k, a in enumerate(f)]


def positive_upper_bound(f: Sequence, start: int = 0) -> int:
    """Найменше ціле c ≥ start, для якого всі коефіцієнти розкладу f за степенями x − c однакового
    знака (≥ 0 при додатному старшому): тоді всі дійсні корені f менші за c (приклад 6)."""
    f = norm(f)
    sgn = 1 if f[-1] > 0 else -1
    c = start
    while True:
        if all(sgn * b >= 0 for b in taylor_shift(f, c)) and evaluate(f, c) != 0:
            return c
        c += 1


def sturm_sequence(f: Sequence) -> list[Poly]:
    """Ряд Штурма над ℚ: f₀ = f, f₁ = f′, f_{k+1} = −(f_{k−1} mod f_k)."""
    seq = [norm(f), derivative(f)]
    while seq[-1]:
        _, r = divmod_poly(seq[-2], seq[-1])
        seq.append(neg(r))
    return seq[:-1]


def _sturm_signs_at(seq: list[Poly], x) -> int:
    if x == float("inf"):
        return sign_changes([g[-1] for g in seq])
    if x == float("-inf"):
        return sign_changes([g[-1] * (-1) ** (len(g) - 1) for g in seq])
    return sign_changes([evaluate(g, Fraction(x)) for g in seq])


def sturm_count(f: Sequence, a=float("-inf"), b=float("inf")) -> int:
    """Теорема Штурма: кількість **різних** дійсних коренів f у (a, b] = V(a) − V(b)."""
    seq = sturm_sequence(f)
    return _sturm_signs_at(seq, a) - _sturm_signs_at(seq, b)


def decimal_search(f: Sequence, a, b, digits: int) -> tuple[Fraction, Fraction]:
    """Приклад 7: корінь на (a, b) зі зміною знака уточнюємо десятковими кроками до 10^{−digits}."""
    a, b = Fraction(a), Fraction(b)
    sa = evaluate(f, a) > 0
    for d in range(1, digits + 1):
        h = Fraction(1, 10**d)
        x = a
        while x + h <= b and (evaluate(f, x + h) > 0) == sa:
            x += h
        a, b = x, x + h
    return a, b


# ── §6: многочлени з раціональними (цілими) коефіцієнтами ─────────────────────────────


def _divisors(n: int) -> list[int]:
    n = abs(n)
    small = [d for d in range(1, int(n**0.5) + 1) if n % d == 0]
    return sorted(set(small + [n // d for d in small]))


def rational_root_candidates(f: Sequence) -> list[Fraction]:
    """Теорема 1: u/v з u | aₙ (вільний член), v | a₀ (старший). Нульовий корінь — окремо."""
    f = [int(c) for c in f]
    k = next(i for i, c in enumerate(f) if c)  # f = x^k · g, g(0) ≠ 0
    g = f[k:]
    cands = {Fraction(s * u, v) for u in _divisors(g[0]) for v in _divisors(g[-1]) for s in (1, -1)}
    if k:
        cands.add(Fraction(0))
    return sorted(cands)


def rational_roots(f: Sequence) -> list[Fraction]:
    """Усі раціональні корені (без кратностей) перебором кандидатів теореми 1."""
    return [c for c in rational_root_candidates(f) if evaluate(f, c) == 0]


def content(f: Sequence) -> int:
    """Зміст — НСД коефіцієнтів цілочислового многочлена (зі знаком старшого)."""
    import math

    g = 0
    for c in f:
        g = math.gcd(g, int(c))
    return g if f[-1] > 0 else -g


def primitive_part(f: Sequence) -> list[int]:
    """Примітивний многочлен, пропорційний f ∈ ℚ[x] (зі старшим коефіцієнтом > 0)."""
    import math

    fr = [Fraction(c) for c in f]
    den = 1
    for c in fr:
        den = den * c.denominator // math.gcd(den, c.denominator)
    ints = [int(c * den) for c in fr]
    cont = content(ints)
    return [c // cont for c in ints]


def reduce_mod(f: Sequence, p: int) -> Poly:
    """Редукція [f]ₚ ∈ ℤₚ[x] — гомоморфізм ℤ[x] → ℤₚ[x]."""
    return norm([int(c) % p for c in f], p)


def gauss_rescale(g: Sequence, h: Sequence) -> tuple[list[int], list[int]]:
    """Теорема 2: якщо gh ∈ ℤ[x], є λ ∈ ℚ* з λg, λ⁻¹h ∈ ℤ[x]. Беремо λg = ±prim(g)."""
    gi = primitive_part(g)
    lam = Fraction(gi[-1]) / Fraction(g[-1])
    hi = [c / lam for c in map(Fraction, h)]
    assert all(c.denominator == 1 for c in hi), "gh не цілочисловий"
    return gi, [int(c) for c in hi]


def is_eisenstein(f: Sequence, p: int) -> bool:
    """Критерій Ейзенштейна: p ∤ a₀ (старший), p | решти, p² ∤ вільного члена."""
    f = [int(c) for c in f]
    return f[-1] % p != 0 and all(c % p == 0 for c in f[:-1]) and f[0] % (p * p) != 0


def shift(f: Sequence, c) -> Poly:
    """Многочлен x ↦ f(x + c): його коефіцієнти — це розклад f за степенями (x − c), §2 (7)."""
    return taylor_shift(f, c)


def cyclotomic_prime(p: int) -> list[int]:
    """xᵖ⁻¹ + … + x + 1 = (xᵖ − 1)/(x − 1) — «многочлен ділення кола на p частин»."""
    return [1] * p


def kronecker_factor(f: Sequence) -> list[int] | None:
    """Метод Кронекера: дільник g ∈ ℤ[x] степеня 1..⌊n/2⌋, або None (f незвідний над ℚ).
    g(x_i) | f(x_i) для x_i = 0, ±1, ±2, …; g відновлюємо інтерполяцією за наборами дільників."""
    f = primitive_part(f)
    n = len(f) - 1
    xs: list[int] = []
    k = 0
    while len(xs) < n // 2 + 1:
        for x in (k, -k) if k else (0,):
            if len(xs) < n // 2 + 1:
                xs.append(x)
        k += 1
    vals = [evaluate(f, x) for x in xs]
    if any(v == 0 for v in vals):  # цілий корінь — лінійний множник
        c = xs[vals.index(0)]
        return [-c, 1]
    for m in range(1, n // 2 + 1):
        pts = xs[: m + 1]
        divs = [[s * d for d in _divisors(v) for s in (1, -1)] for v in vals[: m + 1]]
        for choice in itertools.product(*divs):
            g = lagrange(pts, list(choice))
            if len(g) - 1 != m or any(Fraction(c).denominator != 1 for c in g):
                continue
            _, r = divmod_poly(f, g)
            if not r:
                gi = [int(c) for c in g]
                return gi if gi[-1] > 0 else [-c for c in gi]
    return None


# ── §9: дискримінант і кубічні рівняння ─────────────────────────────────────────


def _det(m: list[list]) -> object:
    """Визначник точною арифметикою (Гаусс з Fraction)."""
    a = [[Fraction(x) if not isinstance(x, complex | float) else x for x in row] for row in m]
    n, det = len(a), Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if a[r][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            a[c], a[piv] = a[piv], a[c]
            det = -det
        det *= a[c][c]
        for r in range(c + 1, n):
            f = a[r][c] / a[c][c]
            a[r] = [x - f * y for x, y in zip(a[r], a[c], strict=True)]
    return det


def resultant(f: Sequence, g: Sequence):
    """Результант Res(f, g) — визначник матриці Сильвестра (коефіцієнти за зростанням)."""
    m, n = len(f) - 1, len(g) - 1
    fd, gd = list(reversed(f)), list(reversed(g))
    rows = [[0] * i + fd + [0] * (n - 1 - i) for i in range(n)]
    rows += [[0] * i + gd + [0] * (m - 1 - i) for i in range(m)]
    return _det(rows)


def discriminant(f: Sequence):
    """(25): D(φ) = a₀^{2n−2} Π_{i>j}(c_i − c_j)² = (−1)^{n(n−1)/2} Res(φ, φ′)/a₀."""
    n = len(f) - 1
    if n == 1:
        return 1
    return (-1) ** (n * (n - 1) // 2) * resultant(f, derivative(f)) / Fraction(f[-1])


def discriminant_from_roots(roots: Sequence, a0=1):
    """Означення (24)."""
    out = a0 ** (2 * len(roots) - 2)
    for ci, cj in itertools.combinations(roots, 2):
        out *= (ci - cj) ** 2
    return out


def cubic_discriminant(a0, a1, a2, a3):
    """Зауваження 3: a₁²a₂² − 4a₁³a₃ − 4a₀a₂³ + 18a₀a₁a₂a₃ − 27a₀²a₃²."""
    return (
        a1**2 * a2**2
        - 4 * a1**3 * a3
        - 4 * a0 * a2**3
        + 18 * a0 * a1 * a2 * a3
        - 27 * a0**2 * a3**2
    )


def depress(f: Sequence) -> Poly:
    """Неповний многочлен: нормуємо й підставляємо x = y − a₁/n (char K ∤ n)."""
    n = len(f) - 1
    g = [Fraction(c) / Fraction(f[-1]) for c in f]
    return taylor_shift(g, -g[n - 1] / n)


def cardano(p, q) -> list[complex]:
    """Формула Кардано для x³ + px + q: c = (d₁ + d₂)/3, d₁³, d₂³ — корені x² + 27qx − 27p³ (30)–(31),
    кубічні корені узгоджено умовою d₁d₂ = −3p (32)."""
    import cmath

    disc = complex(p**3 / 27 + q**2 / 4)
    # u³ і v³ — обидва корені резольвенти, вибір рівноправний; беремо більший за модулем,
    # щоб уникнути скорочення −q/2 + √D ≈ 0 при малому p (як у стійкій формулі квадратного)
    s = cmath.sqrt(disc)
    u3 = -q / 2 + s if abs(-q / 2 + s) >= abs(-q / 2 - s) else -q / 2 - s
    w = cmath.exp(2j * cmath.pi / 3)
    u = u3 ** (1 / 3) if u3 != 0 else 0
    out = []
    for k in range(3):
        uk = u * w**k
        vk = -p / (3 * uk) if uk != 0 else 0  # (32): d₁d₂ = −3p ⇔ uv = −p/3
        out.append(uk + vk)
    return out


def viete_trig(p: float, q: float) -> list[float]:
    """Тригонометрична формула (casus irreducibilis, D > 0, p < 0):
    c_k = 2√(−p/3) cos(θ/3 − 2πk/3), cos θ = (3q/2p)√(−3/p)."""
    import math

    r = 2 * math.sqrt(-p / 3)
    theta = math.acos(max(-1.0, min(1.0, 3 * q / (2 * p) * math.sqrt(-3 / p))))
    return [r * math.cos(theta / 3 - 2 * math.pi * k / 3) for k in range(3)]


def real_root_pairs(f: Sequence, tol: float = 1e-9) -> int:
    """t — кількість пар комплексно спряжених невещественних коренів (задача 1)."""
    import numpy as np

    r = np.roots([complex(c) for c in reversed(f)])
    return int(sum(abs(z.imag) > tol for z in r) // 2)
