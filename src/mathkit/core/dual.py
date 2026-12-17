"""Спряжений простір V* (Вінберг, гл. 5 §3): лінійні функції, спряжений базис, V ≅ V**, анулятори;
спряжені базиси до значень у вузлах (Лагранж) і до похідних у точці (Тейлор); застосування —
квадратурні формули і скінченні різниці як розклад функціонала за спряженим базисом.

Вектори V = Kⁿ — стовпці координат; лінійна функція — рядок коефіцієнтів (a₁, …, aₙ), α(x) = Σ aᵢxᵢ.
Поле: p=None — ℚ (Fraction), p просте — 𝔽ₚ, як у :mod:`mathkit.core.gauss`."""

from __future__ import annotations

import math
from collections.abc import Sequence
from fractions import Fraction

from mathkit.core import gauss as G
from mathkit.core import polynomials as P

Vec = Sequence
Form = Sequence

# ── лінійні функції і спряжений базис ─────────────────────────────────────────


def evaluate(alpha: Form, x: Vec, p: int | None = None):
    """α(x) = a₁x₁ + … + aₙxₙ — формула (5)."""
    return G._norm(sum(a * b for a, b in zip(alpha, x, strict=True)), p)


def coefficients(alpha: Form, basis: Sequence[Vec], p: int | None = None) -> list:
    """Коефіцієнти α в базисі {eᵢ}: aᵢ = α(eᵢ)."""
    return [evaluate(alpha, e, p) for e in basis]


def dual_basis(basis: Sequence[Vec], p: int | None = None) -> list[list]:
    """Спряжений базис {εᵢ}: εᵢ(eⱼ) = δᵢⱼ. Якщо E — матриця зі стовпцями eⱼ, то εᵢ — рядки E⁻¹."""
    e = G.transpose([list(v) for v in basis])
    inv = G.inverse(e, p)
    if inv is None:
        raise ValueError("вектори не утворюють базис")
    return [list(r) for r in inv]


def pairing_matrix(
    forms: Sequence[Form], vectors: Sequence[Vec], p: int | None = None
) -> list[list]:
    """(εᵢ(eⱼ)) — для спряжених базисів одинична матриця."""
    return [[evaluate(f, v, p) for v in vectors] for f in forms]


def expand(x: Vec, basis: Sequence[Vec], p: int | None = None) -> list:
    """Формула (6): x = Σ εᵢ(x) eᵢ — повертає Σ εᵢ(x) eᵢ (має збігтися з x)."""
    eps = dual_basis(basis, p)
    n = len(x)
    out = [G._norm(0, p)] * n
    for f, e in zip(eps, basis, strict=True):
        c = evaluate(f, x, p)
        out = [G._norm(o + c * ei, p) for o, ei in zip(out, e, strict=True)]
    return out


def is_basis_of_dual(forms: Sequence[Form], p: int | None = None) -> bool:
    """Задача 1 Вінберга: n форм — базис V* ⇔ немає x ≠ 0 з ε₁(x) = … = εₙ(x) = 0."""
    return len(forms) == len(forms[0]) and not G.null_space([list(f) for f in forms], p)


def double_dual_coords(x: Vec, basis: Sequence[Vec], p: int | None = None) -> list:
    """Координати f_x ∈ V** у базисі {f_(eᵢ)}, спряженому до {εᵢ}: f_x(εᵢ) = εᵢ(x) — ті самі xᵢ (теорема 1)."""
    return [evaluate(f, x, p) for f in dual_basis(basis, p)]


# ── заміна базису: вектори контраваріантні, форми коваріантні ───────────────


def change_vector_coords(x: Vec, c: Sequence[Sequence], p: int | None = None) -> list:
    """Нові координати вектора: x' = C⁻¹x, де стовпці C — нові базисні вектори в старих координатах."""
    inv = G.inverse([list(r) for r in c], p)
    return [evaluate(r, x, p) for r in inv]


def change_form_coeffs(alpha: Form, c: Sequence[Sequence], p: int | None = None) -> list:
    """Нові коефіцієнти форми: a' = a C (a'ⱼ = α(e'ⱼ))."""
    cols = G.transpose([list(r) for r in c])
    return [evaluate(alpha, col, p) for col in cols]


# ── анулятори ─────────────────────────────────────────────────────────────────


def annihilator(u_basis: Sequence[Vec], n: int, p: int | None = None) -> list[list]:
    """U⁰ = {α : α|_U = 0} — розв'язки системи α(uⱼ) = 0 відносно коефіцієнтів α."""
    if not u_basis:
        return [[G._norm(int(i == j), p) for j in range(n)] for i in range(n)]
    return G.null_space([list(u) for u in u_basis], p)


def coannihilator(forms: Sequence[Form], n: int, p: int | None = None) -> list[list]:
    """W⁰ ⊂ V для W ⊂ V*: спільне ядро форм — множина розв'язків однорідної системи (теорема 4)."""
    if not forms:
        return [[G._norm(int(i == j), p) for j in range(n)] for i in range(n)]
    return G.null_space([list(f) for f in forms], p)


def same_span(a: Sequence[Vec], b: Sequence[Vec], p: int | None = None) -> bool:
    ra, rb = (
        G.rank([list(v) for v in a], p) if a else 0,
        G.rank([list(v) for v in b], p) if b else 0,
    )
    both = [list(v) for v in a] + [list(v) for v in b]
    return ra == rb == (G.rank(both, p) if both else 0)


# ── многочлени: Лагранж і Тейлор як спряжені базиси ──────────────────────────


def poly_eval(f: Sequence, x):
    return sum(c * x**k for k, c in enumerate(f))


def lagrange_dual_basis(xs: Sequence) -> list[list]:
    """Базис V = K[x]_(≤n), спряжений до εᵢ(f) = f(xᵢ): многочлени Лагранжа Lⱼ, Lⱼ(xᵢ) = δᵢⱼ."""
    return [P.lagrange_basis(list(xs), j) for j in range(len(xs))]


def taylor_dual_basis(x0, n: int) -> list[list]:
    """Базис, спряжений до εᵢ(f) = f⁽ⁱ⁾(x₀), char K = 0: (x − x₀)ʲ / j!."""
    out = []
    for j in range(n + 1):
        f = P.power([Fraction(-x0), Fraction(1)], j) if j else [Fraction(1)]
        out.append([c / math.factorial(j) for c in f])
    return out


def nth_derivative(f: Sequence, k: int) -> list:
    for _ in range(k):
        f = P.derivative(f)
    return list(f)


def taylor_functionals(f: Sequence, x0, n: int) -> list:
    """(f(x₀), f'(x₀), …, f⁽ⁿ⁾(x₀)) — значення спряжених до Тейлорового базису функцій."""
    return [
        poly_eval(nth_derivative(f, i), Fraction(x0)) if nth_derivative(f, i) else 0
        for i in range(n + 1)
    ]


# ── задачі: функціонал у спряженому базисі значень ───────────────────────────


def poly_integral(f: Sequence, a, b):
    """∫_a^b f — для многочлена з раціональними коефіцієнтами."""
    a, b = Fraction(a), Fraction(b)
    return sum(Fraction(c) / (k + 1) * (b ** (k + 1) - a ** (k + 1)) for k, c in enumerate(f))


def quadrature_weights(xs: Sequence, a, b) -> list[Fraction]:
    """∫_a^b = Σ wᵢ εᵢ на K[x]_(≤n): wᵢ = ∫ Lᵢ — коефіцієнти функціонала інтеграла в базисі {εᵢ}."""
    return [poly_integral(L, a, b) for L in lagrange_dual_basis(xs)]


def derivative_weights(xs: Sequence, x0, k: int = 1) -> list[Fraction]:
    """f⁽ᵏ⁾(x₀) = Σ wᵢ f(xᵢ) на K[x]_(≤n): wᵢ = Lᵢ⁽ᵏ⁾(x₀) — шаблон скінченної різниці."""
    out = []
    for L in lagrange_dual_basis(xs):
        d = nth_derivative(L, k)
        out.append(poly_eval(d, Fraction(x0)) if d else Fraction(0))
    return out


def stencil_error(weights: Sequence, offsets: Sequence, h: float, f, df, x0: float) -> float:
    """|Σ wᵢ f(x₀ + h·oᵢ) / h − f'(x₀)| для шаблону, обчисленого на сітці кроку 1."""
    approx = sum(float(w) * f(x0 + h * o) for w, o in zip(weights, offsets, strict=True)) / h
    return abs(approx - df(x0))


def finitary_dual_independent(ts: Sequence, n: int) -> int:
    """Зауваження 1: форми α_t з коефіцієнтами (1, t, t², …) на K^∞ лінійно незалежні при різних t
    (Вандермонд). Повертає точний ранг матриці (tᵢᵏ), k < n: для n ≥ len(ts) він дорівнює len(ts)."""
    return G.rank([[Fraction(t) ** k for k in range(n)] for t in ts])
