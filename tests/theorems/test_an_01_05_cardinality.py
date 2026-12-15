"""Шварц, гл. I §5 — потужності: явні бієкції, діагональні аргументи, задачі параграфа."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import cardinality as c

# ── ℕ × ℕ ≅ ℕ (с. 32) ───────────────────────────────────────────────────────


@given(st.integers(0, 10**6), st.integers(0, 10**6))
def test_pairing_is_injective_with_inverse(m, n):
    assert c.cantor_unpair(c.cantor_pair(m, n)) == (m, n)


@given(st.integers(0, 10**12))
def test_pairing_is_surjective(k):
    assert c.cantor_pair(*c.cantor_unpair(k)) == k


def test_pairing_order_is_the_books():
    """Шварц: (0,0), (1,0), (0,1), (2,0), (1,1), (0,2), … — діагоналями."""
    assert [c.cantor_unpair(k) for k in range(6)] == [
        (0, 0),
        (1, 0),
        (0, 1),
        (2, 0),
        (1, 1),
        (0, 2),
    ]


# ── ℚ зліченна: Калкін–Вілф ─────────────────────────────────────────────────


def test_calkin_wilf_lists_each_positive_rational_once():
    first = list(itertools.islice(c.calkin_wilf(), 2**12 - 1))
    assert len(set(first)) == len(first)
    # кожен дріб a/b з a, b ≤ 12 уже з'явився (рівень дерева ≤ a + b − 2 < 12)
    small = {Fraction(a, b) for a in range(1, 13) for b in range(1, 13) if a + b <= 13}
    assert small <= set(first)


@given(st.integers(1, 10**6))
def test_calkin_wilf_index_inverts_nth(k):
    assert c.calkin_wilf_index(c.calkin_wilf_nth(k)) == k


def test_calkin_wilf_nth_matches_newman_iteration():
    seq = list(itertools.islice(c.calkin_wilf(), 500))
    assert seq == [c.calkin_wilf_nth(k) for k in range(1, 501)]


def test_problem_calkin_wilf_answers():
    """Задача 2: 355/113 стоїть на місці 67 107 847; 1000-й дріб — 11/39."""
    assert c.calkin_wilf_path(Fraction(355, 113)) == "R" * 15 + "L" * 7 + "RRR"
    assert c.calkin_wilf_index(Fraction(355, 113)) == 67_107_847
    assert c.calkin_wilf_nth(1000) == Fraction(11, 39)


# ── теорема Бернштейна (теорема 3, 2°) ───────────────────────────────────────


def test_bernstein_on_naturals_gives_bijection():
    """f(n) = 2n, g(n) = 2n + 1: обидві ін'єкції ℕ → ℕ, жодна не сюр'єкція."""
    h = c.bernstein(
        f=lambda n: 2 * n,
        g=lambda n: 2 * n + 1,
        f_inv=lambda b: b // 2 if b % 2 == 0 else None,
        g_inv=lambda a: (a - 1) // 2 if a % 2 == 1 else None,
    )
    values = [h(n) for n in range(4000)]
    assert len(set(values)) == len(values)  # ін'єкція
    assert set(range(500)) <= set(values)  # покриває початок ℕ


def test_problem_bernstein_halving():
    """Задача 1: доведення Бернштейна для f(x) = x/2, g = id дає h(x) = x/2 на {0, 1, 1/2, …}."""
    h = c.bernstein(
        f=lambda x: x / 2,
        g=lambda y: y,
        f_inv=lambda b: 2 * b if 2 * b <= 1 else None,
        g_inv=lambda a: a if a < 1 else None,
    )
    sample = {Fraction(p, q) for q in range(1, 40) for p in range(q + 1)}
    for x in sample:
        assert h(x) == c.halving_bijection(x)
        assert 0 <= h(x) < 1
    assert len({h(x) for x in sample}) == len(sample)
    # і на образ потрапляє 1/2 = h(1), 1/4 = h(1/2), …, а 1 — ні
    assert h(Fraction(1)) == Fraction(1, 2)


def test_bernstein_chain_types():
    f_inv = lambda b: 2 * b if 2 * b <= 1 else None  # noqa: E731
    g_inv = lambda a: a if a < 1 else None  # noqa: E731
    assert c.chain_type(Fraction(1), f_inv, g_inv) == "A"
    assert c.chain_type(Fraction(1, 8), f_inv, g_inv) == "A"
    assert c.chain_type(Fraction(1, 3), f_inv, g_inv) == "B"
    assert c.chain_type(Fraction(0), f_inv, g_inv) == "∞"


def test_knaster_tarski_iterates_increase():
    """Доведення через §4: φ(X) = A ∖ g(B ∖ f(X)) зростає, ітерації від ∅ — ланцюг."""
    a = frozenset(range(20))
    f = {x: 2 * x for x in a}
    g = {y: y + 1 for y in range(40)}

    def phi(x: frozenset) -> frozenset:
        fx = {f[t] for t in x}
        return a - {g[y] for y in range(40) if y not in fx and g[y] in a}

    it = c.knaster_tarski_iterates(phi, n=30)
    assert all(p <= q for p, q in itertools.pairwise(it))
    assert phi(it[-1]) == it[-1]  # нерухома точка


# ── діагональ: теореми 6 і 9 ─────────────────────────────────────────────────


def test_cantor_theorem_exhaustive_small():
    """Жодне відображення E → 𝔓(E) не сюр'єктивне (|E| = 3: перебір усіх 8³ відображень)."""
    e = [0, 1, 2]
    subsets = [set(s) for r in range(4) for s in itertools.combinations(e, r)]
    for images in itertools.product(subsets, repeat=3):
        f = dict(zip(e, images, strict=True))
        d = c.cantor_diagonal_set(e, f.__getitem__)
        assert all(f[x] != d for x in e)


@given(st.lists(st.text("0123456789", min_size=30, max_size=30), min_size=30, max_size=30))
def test_escape_digits_differs_from_every_row(rows):
    xi = c.escape_digits(rows)
    assert all(xi[n] != rows[n][n] for n in range(len(rows)))
    assert set(xi) <= set("12345678")  # без 0 і 9 — немає подвійного запису


# ── арифметика потужностей (теорема 4, (I, 5; 1)) ───────────────────────────


@given(st.integers(1, 3), st.integers(0, 2), st.integers(0, 2))
def test_exponent_laws_by_counting(a, b, g):
    e, f, gg = list(range(a)), list(range(b)), [("g", k) for k in range(g)]
    assert len(c.all_maps(f + gg, e)) == len(c.all_maps(f, e)) * len(c.all_maps(gg, e))
    assert len(c.all_maps(gg, list(itertools.product(e, f)))) == a**g * b**g


@given(st.integers(1, 3), st.integers(1, 2), st.integers(1, 2))
def test_currying_is_a_bijection(a, b, g):
    """E^{F×G} ↔ (E^F)^G — доведення третьої рівності (I, 5; 1)."""
    e, xs, ys = list(range(a)), list(range(b)), list(range(g))
    maps = c.all_maps(list(itertools.product(xs, ys)), e)
    curried = [c.curry(m, xs, ys) for m in maps]
    assert len({tuple(sorted(k.items())) for k in curried}) == len(maps) == a ** (b * g)
    assert all(c.uncurry(k, xs, ys) == m for k, m in zip(curried, maps, strict=True))


def test_characteristic_functions_biject_with_powerset():
    """Зауваження 2: A ↦ φ_A — бієкція 𝔓(E) → {0,1}^E, звідси card 𝔓(E) = 2^card E."""
    e = list(range(5))
    subsets = [frozenset(s) for r in range(6) for s in itertools.combinations(e, r)]
    phis = {tuple(int(x in a) for x in e) for a in subsets}
    assert len(phis) == len(subsets) == 2 ** len(e)


def test_surjection_has_injective_section():
    """Сюр'єкція E → F дає ін'єкцію F → E (вибір прообразу) — card F ≤ card E."""
    rng = np.random.default_rng(0)
    for _ in range(50):
        f = {x: int(v) for x, v in enumerate(rng.integers(0, 5, 12))}
        image = set(f.values())
        section = {y: min(x for x in f if f[x] == y) for y in image}
        assert len(set(section.values())) == len(image)
        assert all(f[section[y]] == y for y in image)


# ── канторова множина: континуум міри нуль ───────────────────────────────────


def test_cantor_levels_measure():
    for n in range(8):
        segs = c.cantor_intervals(n)
        assert len(segs) == 2**n
        assert sum(b - a for a, b in segs) == Fraction(2, 3) ** n


def test_cantor_membership():
    assert c.in_cantor(Fraction(1, 4)) and c.in_cantor(Fraction(3, 4))
    assert c.in_cantor(Fraction(1, 10)) and c.in_cantor(Fraction(1, 3))
    assert not c.in_cantor(Fraction(1, 2)) and not c.in_cantor(Fraction(5, 9))


@given(st.fractions(min_value=0, max_value=Fraction(1999, 1000)))
def test_problem_cantor_sum(x):
    """Задача 3: C + C = [0, 2] — x = a + b з трійковими цифрами a, b лише 0 і 2."""
    n = 25
    a, b = c.cantor_sum_split(x, n)
    assert abs(a + b - x) <= Fraction(2, 3**n)
    for t in (a, b):
        assert set(c.ternary_digits(t, n)) <= {0, 2}


def test_cantor_staircase():
    assert math.isclose(c.cantor_function(0.25), 1 / 3, abs_tol=1e-9)
    assert c.cantor_function(0.5) == 0.5
    xs = np.linspace(0, 1, 200)
    ys = [c.cantor_function(x) for x in xs]
    assert all(p <= q + 1e-12 for p, q in itertools.pairwise(ys))


def test_cantor_to_unit_is_onto_dyadics():
    """Сюр'єкція C → [0,1]: двійковий дріб 0.b₁b₂… має прообраз 0.(2b₁)(2b₂)…₃."""
    for k in range(64):
        bits = format(k, "06b")
        assert c.cantor_to_unit("".join(str(2 * int(t)) for t in bits)) == Fraction(k, 64)


# ── алгебраїчні числа (наслідок 3°) ──────────────────────────────────────────


def test_finitely_many_polynomials_per_height():
    assert [c.polynomial_count(h) for h in range(2, 8)] == [1, 4, 11, 28, 69, 168]


def test_problem_algebraic_height_four():
    """Задача 4: дійсні алгебраїчні висоти ≤ 4 — це {0, ±1/2, ±1, ±2}."""
    expected = [Fraction(k, 2) for k in (-4, -2, -1, 0, 1, 2, 4)]
    assert c.algebraic_reals_up_to(4) == expected
    roots = np.sort(c.algebraic_numbers(4, real_only=True))
    assert np.allclose(roots, [float(q) for q in expected])


# ── ℝ² ↔ ℝ на рівні цифр ─────────────────────────────────────────────────────


def test_morton_is_bijection():
    b = 4
    codes = {c.morton(x, y, b) for x in range(2**b) for y in range(2**b)}
    assert codes == set(range(4**b))


def test_hilbert_curve_is_bijective_and_continuous_step():
    for order_ in range(1, 6):
        cells = [c.hilbert_d2xy(order_, d) for d in range(4**order_)]
        assert len(set(cells)) == 4**order_
        assert all(
            abs(x1 - x2) + abs(y1 - y2) == 1 for (x1, y1), (x2, y2) in itertools.pairwise(cells)
        )


# ── задача 5: монотонна функція з розривами в усіх раціональних ─────────────


def test_problem_rational_jumps():
    qs = c.rationals_in_unit(300)
    assert len(set(qs)) == 300 and all(0 < q < 1 for q in qs)
    eps = Fraction(1, 10**15)
    for k, q in enumerate(qs[:30], 1):
        jump = c.rational_jump_cdf(q) - c.rational_jump_cdf(q - eps)
        assert math.isclose(jump, 2.0**-k, rel_tol=1e-6)
    # стрибків > ε не більше 1/ε — бо сума стрибків ≤ F(1) − F(0) ≤ 1
    assert c.rational_jump_cdf(1.0) <= 1


# ── задача 6: число Ліувілля ─────────────────────────────────────────────────


def test_problem_liouville_approximation():
    """|L − p/q| < 2/q^{n+1} з q = 10^{n!}: швидше за будь-який степінь — трансцендентне."""
    big = c.liouville_partial(7)
    for n in range(1, 5):
        q = 10 ** math.factorial(n)
        err = big - c.liouville_partial(n)
        assert 0 < err < Fraction(2, q ** (n + 1))
        assert c.liouville_partial(n).denominator == q
