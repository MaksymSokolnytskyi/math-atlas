"""an.04.03 (частина 2): нуль-множини, «майже всюди», вимірні й етажні функції, теореми 20–23₂.

Шварц I, с. 506–519. Висновки — на скінченних наближеннях; контрприклади — на кожну умову.
"""

import itertools
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import cardinality as C
from mathkit.core import logic as L
from mathkit.core import measurable as F
from mathkit.core import measure_sets as M

# ── теорема 20 і канторова множина ──────────────────────────────────────────


def test_cantor_levels_measure_two_thirds_power():
    for n in range(8):
        ivs = C.cantor_intervals(n)
        assert len(ivs) == 2**n
        assert F.cantor_measure_level(n) == Fraction(2, 3) ** n
        assert all(b - a == Fraction(1, 3**n) for a, b in ivs)
    assert F.cantor_measure_level(12) < Fraction(1, 100)  # (2/3)ⁿ → 0: ∩ Eₙ — нуль-множина


@given(st.lists(st.integers(0, 1), min_size=1, max_size=25))
@settings(max_examples=200, deadline=None)
def test_address_bijection_into_cantor(bits):
    x = F.cantor_point(bits)  # скінченна адреса → кінець відрізка рівня len(bits)
    assert C.in_cantor(x)
    assert all(d in (0, 2) for d in F.ternary_digits(x, len(bits)))


def test_address_map_is_injective_and_order_preserving():
    pts = [F.cantor_point(b) for b in itertools.product((0, 1), repeat=10)]
    assert len(set(pts)) == 2**10  # різні адреси → різні точки
    assert pts == sorted(pts)  # лексикографічний порядок адрес = порядок на прямій


def test_in_cantor_membership_examples():
    assert C.in_cantor(Fraction(1, 4))  # 0,0202… — у E, хоча не кінець відрізка
    assert C.in_cantor(Fraction(3, 4))  # 0,2020…
    assert C.in_cantor(Fraction(1, 3)) and C.in_cantor(Fraction(2, 3))  # 0,1 = 0,0222…
    assert not C.in_cantor(Fraction(1, 2))  # 0,1111…
    assert not C.in_cantor(Fraction(5, 9))  # 0,12 — у викинутому ]1/3, 2/3[


def test_cantor_set_perfect_no_isolated_points():
    # кожна точка E — границя інших точок E: кінець a відрізка рівня n має сусіда a ± 3⁻ᵏ… в E
    for a, _ in C.cantor_intervals(5):
        for k in range(6, 14):
            nb = a + F.cantor_point([0] * (k - 1) + [1])  # a + 2/3ᵏ
            assert C.in_cantor(nb) and 0 < nb - a <= Fraction(2, 3**k)


def test_cantor_function_is_cdf_of_singular_measure():
    xs = np.linspace(0, 1, 2001)
    c = np.array([C.cantor_function(x) for x in xs])
    assert np.all(np.diff(c) >= -1e-12)  # неспадна
    assert c[0] == 0 and c[-1] == 1
    assert C.cantor_function(1 / 3) == pytest.approx(0.5)
    assert C.cantor_function(0.4) == C.cantor_function(0.6) == 0.5  # стала на ]1/3, 2/3[
    assert C.cantor_function(0.25) == pytest.approx(1 / 3)  # 0,0202…₃ → 0,0101…₂


def test_cantor_measure_moments_and_support():
    rng = np.random.default_rng(1)
    x = F.cantor_sample(rng, 200_000)
    assert x.mean() == pytest.approx(0.5, abs=3e-3)
    assert x.var() == pytest.approx(1 / 8, abs=3e-3)  # Var = 1/8 з самоподібності
    assert np.mean((x > 1 / 3) & (x < 2 / 3)) == 0  # маса не потрапляє у викинуті інтервали
    # атомів немає: найбільша частка в одній точці мізерна
    assert np.max(np.unique(np.round(x, 12), return_counts=True)[1]) / x.size < 1e-3


def test_dense_open_set_of_small_measure():
    qs = [float(q) for q in M.rationals(300)]
    cs = [2.0**-k for k in range(300)]
    for eps in (1.0, 0.1, 0.01):
        cover = F.dense_null_cover(qs, cs, eps)
        assert M.union_length(cover) <= 2 * eps * sum(cs) + 1e-12
    # щільна: кожен відрізок довжини 0.05 у [0, 1] містить центр aₙ (а з ростом n — будь-який)
    grid = np.linspace(0, 0.95, 96)
    assert all(any(g <= q <= g + 0.05 for q in qs) for g in grid)


# ── «майже всюди», теорема 21 ────────────────────────────────────────────────


def test_thomae_discontinuities_are_rationals_only():
    big = L.thomae_bad_points(1 / 51)  # точки, де значення ≥ 1/50 — їх скінченно
    assert len(big) == len(set(big)) < 1000
    x0 = np.sqrt(2) - 1  # ірраціональна
    dist = min(abs(float(p) - x0) for p in big)
    assert dist > 0  # окіл x0 радіуса dist: усі значення < 1/50 → неперервність в x0
    assert L.thomae(Fraction(3, 7)) == Fraction(1, 7)  # розрив у 3/7: поряд ірраціональні з 0


def test_countable_conjunction_of_ae_properties_thm21():
    # Pₙ = «x ≠ qₙ» — кожна виконується dx-м.в.; їх зліченна кон'юнкція «x ∉ ℚ» — теж м.в.
    qs = M.rationals(200)
    cover = M.countable_cover(qs, 1e-6)
    assert M.union_length(cover) <= 1e-6 * (1 + 1e-9)  # доповнення кон'юнкції — нуль-множина
    # незліченна кон'юнкція «x ≠ a для всіх a» не виконується в жодній точці — перевірка на сітці
    xs = np.linspace(0, 1, 11)
    assert not any(all(x != a for a in xs) for x in xs)


# ── вимірні функції: теореми 21₂–23 ──────────────────────────────────────────


def test_sandwich_iv_3_13_strict_on_both_sides():
    xs = np.linspace(-0.5, 1.5, 4001)
    fns = [lambda x, n=n: x + 1 / (n + 1) for n in range(4000)]  # fₙ → f(x) = x
    a = F.sandwich_sets(fns, (0.0, 1.0), xs, 50)
    pre_b = (xs > 0) & (xs < 1)  # f⁻¹(]0, 1[)
    pre_bbar = (xs >= 0) & (xs <= 1)  # f⁻¹([0, 1])
    assert np.all(a <= pre_bbar)  # 𝒜ₘ ⊂ f⁻¹(B̄)
    assert a[np.argmin(np.abs(xs))]  # 0 ∈ 𝒜ₘ, хоча 0 ∉ f⁻¹(B)
    assert not np.all(a >= pre_b)  # але для скінченного m 𝒜ₘ ще не покриває f⁻¹(B)
    big_m = F.sandwich_sets(fns, (0.0, 1.0), xs, 1000)
    assert np.all(big_m[(xs > 0) & (xs < 0.99)])  # 𝒜ₘ зростають до [0, 1[


def test_pointwise_limit_of_continuous_is_indicator():
    xs = np.linspace(0, 1, 1001)
    fn = [xs**n for n in (1, 10, 100, 10_000)]
    limit = (xs == 1).astype(float)
    assert np.abs(fn[-1] - limit)[xs < 0.999].max() < 1e-4
    assert fn[-1][-1] == 1.0  # границя — індикатор {1}: розривна, але вимірна (теорема 23)


@given(st.floats(0.02, 0.5), st.integers(20, 200))
@settings(max_examples=40, deadline=None)
def test_step_approx_error_below_eps_thm23_2(eps, n_max):
    centres = F.van_der_corput(512)
    f = np.sin
    g = F.step_approx(lambda x: (np.sin(x) + 1) / 2, centres, eps, n_max, default=0.0)
    xs = np.linspace(0, 6, 400)
    vals = (f(xs) + 1) / 2
    approx = g(xs)
    good = np.array(
        [
            F.ball_index(v, centres, eps) is not None and F.ball_index(v, centres, eps) <= n_max
            for v in vals
        ]
    )
    assert np.all(np.abs(approx[good] - vals[good]) < eps)
    assert len(set(np.round(approx, 12))) <= n_max + 2  # скінченна кількість значень — етажна


def test_step_approx_converges_everywhere_when_n_grows():
    centres = F.van_der_corput(4096)
    xs = np.linspace(0, 6, 300)
    vals = (np.sin(xs) + 1) / 2
    errs = []
    for k in (1, 2, 3, 4, 5, 6):
        eps = 2.0**-k
        g = F.step_approx(lambda x: (np.sin(x) + 1) / 2, centres, eps, 4095, default=0.0)
        errs.append(np.abs(g(xs) - vals).max())
    assert all(e < 2.0**-k for e, k in zip(errs, (1, 2, 3, 4, 5, 6), strict=True))


def test_dyadic_simple_increasing_to_f():
    vals = np.abs(np.random.default_rng(3).normal(size=500)) * 3
    prev = np.zeros_like(vals)
    for n in range(1, 12):
        phi = F.dyadic_simple(vals, n)
        assert np.all(phi >= prev - 1e-15) and np.all(phi <= vals)
        prev = phi
    assert np.abs(prev - vals).max() <= 2.0**-11


def test_van_der_corput_is_dense():
    pts = np.array(F.van_der_corput(1024))
    assert len(set(pts)) == 1024
    assert np.max(np.diff(np.sort(np.append(pts, 1.0)))) <= 1 / 1024 + 1e-15


# ── задачі ────────────────────────────────────────────────────────────────────


def test_task4_quantizer_is_step_function():
    t = np.linspace(0, 1, 20001)
    s = 0.35 * np.sin(2 * np.pi * 3 * t) + 0.12 * np.sin(2 * np.pi * 11 * t)
    for b in (3, 5, 8):
        delta = 2.0**-b
        q = (np.floor(s / delta) + 0.5) * delta
        assert len(np.unique(q)) <= 2**b  # скінченна кількість значень
        assert np.abs(s - q).max() <= delta / 2 + 1e-15  # рівномірна оцінка
        assert np.mean((s - q) ** 2) == pytest.approx(delta**2 / 12, rel=0.2)


def test_task6_relu_convention_matters_only_with_atom():
    rng = np.random.default_rng(7)
    z = rng.normal(size=400_000)
    d = rng.random(400_000) < 0.8
    x_cont, x_atom = z, np.maximum(z, 0) * d

    def mean_grad(x, c):
        return np.mean(np.where(x > 0, 1.0, np.where(x < 0, 0.0, c)))

    for c in (0.0, 0.5, 1.0):
        assert mean_grad(x_cont, c) == pytest.approx(0.5, abs=3e-3)
        assert mean_grad(x_atom, c) == pytest.approx(0.4 + 0.6 * c, abs=3e-3)
