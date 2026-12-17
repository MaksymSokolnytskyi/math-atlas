"""Теореми Шварца IV §9 (с. 682–741) як тести: символ ∫ₐᵇ dμ і співвідношення Шаля (теорема 81),
невизначені інтеграли (82–83, наслідки 1–2), повна варіація (IV, 9; 6), ліпшицеві функції,
(IV, 9; 6₂), теореми 83₂, 84, 84₂, 85, 86, формула (IV, 9; 22); частина 2 — теореми 87, 88,
наслідок про ліпшицеві функції, довжина шляху, натуральна параметризація, теорема 88₂;
частина 3 — теореми 89–92, формула Тейлора; частина 4 — заміна змінної (теореми 93–94, 99),
невласні інтеграли (теорема 97, наслідки), критерій Абеля, Френель, головне значення (теорема 100),
формула Сохоцького — Племеля (теорема 101); вправи, задачі й контрприклади на умови."""

from __future__ import annotations

import itertools
import math

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import bounded_variation as B

SEEDS = st.integers(0, 10_000)


def _measure(rng, vector=False):
    k = int(rng.integers(1, 5))
    pts = rng.uniform(-2, 2, size=k)
    if vector:
        coeffs = [rng.normal(size=2) for _ in range(k)]
        a = rng.normal(size=2)
        return B.LineMeasure(pts, coeffs, lambda x: a * np.cos(x))
    coeffs = rng.normal(size=k)
    s = rng.uniform(0.5, 2)
    return B.LineMeasure(pts, coeffs, lambda x: s * np.exp(-(x**2)))


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_thm81_chasles(seed):
    """(IV, 9; 3): ∫ₐᵇ + ∫_b^c + ∫_c^a = 0 для будь-якого порядку a, b, c (і векторних мір)."""
    rng = np.random.default_rng(seed)
    mu = _measure(rng, vector=bool(seed % 2))
    a, b, c = rng.uniform(-3, 3, size=3)
    if seed % 5 == 0:
        b = mu.points[0]  # кінець в атомі
    s = B.chasles_integral(mu, a, b) + B.chasles_integral(mu, b, c) + B.chasles_integral(mu, c, a)
    assert np.allclose(s, 0, atol=1e-9)


def test_eq1_half_open_convention_matters_for_atoms():
    """Виноска до (IV, 9; 1): з атомом у кінці [a, b[ і ]a, b] дають різне."""
    mu = B.LineMeasure([1.0], [2.0])
    assert B.chasles_integral(mu, 1.0, 3.0) == 2.0  # [1, 3[ містить атом
    assert mu.interval(1.0, 3.0, left_closed=False, right_closed=True) == 0.0
    assert B.chasles_integral(mu, 0.0, 1.0) == 0.0  # [0, 1[ — не містить
    assert B.chasles_integral(mu, 3.0, 1.0) == -2.0


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm82_indefinite_integrals_differ_by_constant(seed):
    """Теорема 82: M(b) − M(a) = ∫ₐᵇ dμ (IV, 9; 4); два невизначені інтеграли — різниця стала."""
    rng = np.random.default_rng(seed)
    mu = _measure(rng)
    c1, c2 = rng.uniform(-2, 2, size=2)
    m1 = B.indefinite(mu, c1)
    m2 = B.indefinite(mu, c2, const=3.0)
    xs = rng.uniform(-3, 3, size=5)
    diffs = [float(m1(x) - m2(x)) for x in xs]
    assert np.allclose(diffs, diffs[0], atol=1e-9)
    a, b = xs[:2]
    assert np.isclose(m1(b) - m1(a), B.chasles_integral(mu, a, b), atol=1e-9)


def test_eq5_heaviside_is_indefinite_integral_of_delta():
    """(IV, 9; 5): Y(x) = ∫_a^x dδ для будь-якого a ≤ 0... з конвенцією [a, x[ — при a < 0."""
    delta = B.LineMeasure([0.0], [1.0])
    for a in (-5.0, -1.0, -0.1):
        m = B.indefinite(delta, a)
        for x in (-2.0, -0.5, 0.0, 1e-6, 0.3, 4.0):
            assert m(x) == B.heaviside(x)


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm83_left_continuous_jump_is_atom(seed):
    """Теорема 83: M неперервна зліва скрізь; M(c + 0) − M(c) = μ({c})."""
    rng = np.random.default_rng(seed)
    mu = _measure(rng)
    m = B.indefinite(mu, -3.0)
    for c in [*list(mu.points), 0.37]:
        left = B.one_sided(m, c, -1, 1e-9)
        right = B.one_sided(m, c, +1, 1e-9)
        assert np.isclose(left, m(c), atol=1e-6)
        assert np.isclose(right - m(c), mu.atom(c), atol=1e-6)


def test_cor1_density_gives_continuous_integral():
    """Наслідок 1: для p dx кожна точка має міру 0, тож невизначений інтеграл неперервний."""
    mu = B.LineMeasure(density=lambda x: np.sign(x) + 2.0, kinks=(0.0,))
    m = B.indefinite(mu, -1.0)
    for c in (-0.5, 0.0, 0.7):
        assert abs(B.one_sided(m, c, 1, 1e-8) - B.one_sided(m, c, -1, 1e-8)) < 1e-6


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_lipschitz_has_bounded_variation(seed):
    """Ліпшицева з k на [a, b] ⇒ V ≤ k(b − a)."""
    rng = np.random.default_rng(seed)
    w = rng.uniform(1, 20)
    a, b = sorted(rng.uniform(-3, 3, size=2))

    def m(x):
        return np.sin(w * x) / w + 0.3 * x

    assert B.variation(m, a, b, n=2001) <= B.lipschitz_bound(1.3, a, b) + 1e-9


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_eq6_2_subadditive_homogeneous(seed):
    """(IV, 9; 6₂): V(N + M) ≤ V(N) + V(M), V(kM) = |k|V(M); V(M) = 0 ⇔ M стала."""
    rng = np.random.default_rng(seed)
    w1, w2, k = rng.uniform(1, 8), rng.uniform(1, 8), rng.normal()

    def n_(x):
        return np.cos(w1 * x)

    def m_(x):
        return np.sign(x - 0.3) + np.sin(w2 * x)

    kw = {"n": 3001, "extra": (0.3,)}
    vn, vm = B.variation(n_, 0, 2, **kw), B.variation(m_, 0, 2, **kw)
    assert B.variation(lambda x: n_(x) + m_(x), 0, 2, **kw) <= vn + vm + 1e-9
    assert np.isclose(B.variation(lambda x: k * m_(x), 0, 2, **kw), abs(k) * vm)
    assert B.variation(lambda x: 5.0 + 0 * x, 0, 2) == 0.0


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_refinement_increases_sum(seed):
    """Уточнення розбиття лише збільшує суму (IV, 9; 6) — нерівність трикутника."""
    rng = np.random.default_rng(seed)
    cuts = np.sort(rng.uniform(0, 1, size=6))
    finer = np.sort(np.concatenate([cuts, rng.uniform(cuts[0], cuts[-1], size=4)]))

    def m(x):
        return np.array([np.cos(7 * x), np.sin(3 * x)])

    assert B.partition_sum(m, finer) >= B.partition_sum(m, cuts) - 1e-12


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_thm83_2_additivity(seed):
    """Теорема 83₂: V([a, c]) = V([a, b]) + V([b, c])."""
    rng = np.random.default_rng(seed)
    a, b, c = np.sort(rng.uniform(-2, 2, size=3))
    j = rng.uniform(a, c)

    def m(x):
        return np.sin(3 * x) + np.where(x > j, 1.0, 0.0)

    kw = {"n": 3001, "extra": (j, b)}
    total = B.variation(m, a, c, **kw)
    assert np.isclose(total, B.variation(m, a, b, **kw) + B.variation(m, b, c, **kw), atol=1e-6)


def test_thm83_2_footnote_half_open_fails():
    """Виноска: V([a, c[) = V([a, b[) + V([b, c[) хибно без неперервності зліва в b."""

    def m(x):
        return np.where(np.asarray(x) >= 1.0, 1.0, 0.0)  # стрибок у b = 1, неперервна справа

    lhs = B.variation(m, 0, 2, right_open=True, extra=(1.0,))
    rhs = B.variation(m, 0, 1, right_open=True, extra=(1.0,)) + B.variation(
        m, 1, 2, right_open=True
    )
    assert np.isclose(lhs, 1.0) and np.isclose(rhs, 0.0)

    def m2(x):
        return np.where(np.asarray(x) > 1.0, 1.0, 0.0)  # неперервна зліва в 1

    lhs2 = B.variation(m2, 0, 2, right_open=True, extra=(1.0,))
    rhs2 = B.variation(m2, 0, 1, right_open=True) + B.variation(
        m2, 1, 2, right_open=True, extra=(1.0,)
    )
    assert np.isclose(lhs2, rhs2)


def test_thm84_bv_is_bounded_and_regulated():
    """Теорема 84: d(M(x), M(y)) ≤ V; одностороння границя — через збіжність Коші."""

    def m(x):
        x = np.asarray(x, dtype=float)
        return np.floor(4 * x) / 4 + 0.1 * np.sin(5 * x)

    v = B.variation(m, 0, 2, extra=(0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75))
    xs = np.linspace(0, 2, 101)
    vals = m(xs)
    assert vals.max() - vals.min() <= v + 1e-9
    seq = [float(m(0.5 + 2.0**-k)) for k in range(5, 40)]
    assert abs(seq[-1] - seq[-2]) < 1e-9


def test_remark_continuous_not_bv():
    """Зауваження с. 689: зигзаг неперервний, але варіація розбіжна (≈ 2 ln n)."""
    assert B.zigzag(0.0) == 0.0
    for n in (2, 5, 17):
        assert np.isclose(B.zigzag(1.0 / n), (-1) ** n / n)
    assert abs(B.zigzag(1e-9)) < 1e-8
    vs = [B.zigzag_partial_variation(n) for n in (10, 100, 1000, 10_000)]
    assert all(b > a + 3.5 for a, b in itertools.pairwise(vs))
    cuts = [0.0] + [1.0 / k for k in range(1000, 0, -1)]
    assert np.isclose(B.partition_sum(B.zigzag, cuts), B.zigzag_partial_variation(1000) + 1e-3)


def test_thm84_2_variation_function_continuity():
    """Теорема 84₂: x ↦ V([a, x]) неперервна зліва (справа) в c ⇔ так само M; стрибок V = |стрибок M|."""

    def m(x):
        x = np.asarray(x, dtype=float)
        return np.cos(2 * x) + np.where(x > 1.0, -0.7, 0.0)  # стрибок справа від 1

    def v(x):
        return B.variation(m, 0.0, x, n=2001, extra=(1.0,) if x > 1.0 else ())

    h = 1e-6
    assert abs(v(1.0) - v(1.0 - h)) < 1e-4  # зліва неперервна
    assert np.isclose(v(1.0 + h) - v(1.0), 0.7, atol=1e-3)  # справа стрибок |−0.7|


def test_lemma2_left_continuity_needed():
    """Лема 2: V([a, c[) = V([a, c]) ⇔ M неперервна зліва в c."""

    def m(x):
        return np.where(np.asarray(x) >= 1.0, 2.0, 0.0)  # розрив зліва в c = 1

    closed = B.variation(m, 0, 1, extra=(1.0,))
    half = B.variation(m, 0, 1, right_open=True)
    assert np.isclose(closed, 2.0) and np.isclose(half, 0.0)


@settings(max_examples=15, deadline=None)
@given(SEEDS)
def test_thm85_fine_partitions(seed):
    """Теорема 85: для M, неперервної зліва, суми по розбиттях з малим кроком → V."""
    rng = np.random.default_rng(seed)
    jumps = np.sort(rng.uniform(0.1, 0.9, size=3))

    def m(x):
        x = np.asarray(x, dtype=float)
        return np.sin(6 * x) + sum(np.where(x > j, 0.5, 0.0) for j in jumps)

    v = B.variation(m, 0, 1, n=6001, extra=tuple(jumps))
    sums = B.fine_partition_sums(m, 0.0, 1.0, [1e-1, 1e-2, 1e-4], rng, trials=3)
    # в клітинці зі стрибком втрачається O(η·|M'|) — збіжність лінійна за η
    assert sums[-1] > v - 6 * 3 * 2e-4
    # v — варіація на сітці 6001 точок, сама недооцінює V на O(h²): допуск 1e-6
    assert all(s <= v + 1e-6 for s in sums)


def test_thm85_needs_left_continuity():
    """Контрприклад: індикатор однієї точки — V = 2, але розбиття, що її оминають, дають 0."""
    p = np.sqrt(2) / 3

    def m(x):
        return np.where(np.isclose(np.asarray(x, float), p, rtol=0, atol=1e-15), 1.0, 0.0)

    assert np.isclose(B.variation(m, 0, 1, extra=(p,)), 2.0)
    rng = np.random.default_rng(0)
    assert B.fine_partition_sums(m, 0.0, 1.0, [1e-3], rng, trials=3)[0] == 0.0


def test_thm86_components_and_jordan():
    """Теорема 86: V компонент ≤ V(M) ≤ сума (норма ℓ¹ — рівність); M = V − W, обидві зростають."""

    def m(x):
        return np.array([np.cos(3 * x), np.sin(5 * x)])

    l1 = B.variation(m, 0, 2, dist=lambda u, v: float(np.abs(np.asarray(u) - np.asarray(v)).sum()))
    vx = B.variation(lambda x: np.cos(3 * x), 0, 2)
    vy = B.variation(lambda x: np.sin(5 * x), 0, 2)
    assert np.isclose(l1, vx + vy, rtol=1e-6)
    v2 = B.variation(m, 0, 2)
    assert max(vx, vy) <= v2 + 1e-9 and v2 <= vx + vy + 1e-9
    xs = np.linspace(0, 2, 81)

    def f(x):
        return np.sin(4 * x) + np.where(x > 1.0, -0.5, 0.0)

    v, w = B.jordan(f, 0.0, xs, n=801, extra=(1.0,))
    assert np.all(np.diff(v) >= -1e-9) and np.all(np.diff(w) >= -1e-9)
    assert np.allclose(v - w, [f(x) for x in xs])


def test_eq22_piecewise_monotone():
    """(IV, 9; 22): варіація кусково монотонної функції — сума приростів і стрибків."""

    def m(x):
        x = float(x)
        if x < 1:
            return x**2
        if x == 1:
            return 3.0
        if x < 2:
            return 2.0 - (x - 1)
        return 5.0 + x

    breaks = [0.0, 1.0, 2.0, 3.0]
    formula = B.piecewise_monotone_variation(m, breaks)
    direct = B.variation(m, 0.0 + 1e-9, 3.0 - 1e-9, n=6001, extra=(1.0, 2.0))
    # ]0,1[: 1; у 1: |3−1| + |2−3|; ]1,2[: 1; у 2: |7−1| + 0; ]2,3[: 1
    assert np.isclose(formula, 1 + 2 + 1 + 1 + 6 + 1, atol=1e-6)
    assert np.isclose(direct, formula, atol=1e-5)


# ── Вправи й задачі ─────────────────────────────────────────────────────────────────────


def test_exercise1_x_sin_vs_x2_sin():
    """x sin(1/x) — неперервна без обмеженої варіації; x² sin(1/x) — 3-ліпшицева, V ≤ 3."""

    def f1(x):
        x = np.asarray(x, dtype=float)
        return np.where(x == 0, 0.0, x * np.sin(1.0 / np.where(x == 0, 1.0, x)))

    def f2(x):
        x = np.asarray(x, dtype=float)
        return np.where(x == 0, 0.0, x**2 * np.sin(1.0 / np.where(x == 0, 1.0, x)))

    sums = []
    for k in (10, 100, 1000):
        cuts = sorted([0.0, 1.0] + [1 / (np.pi / 2 + j * np.pi) for j in range(k)])
        sums.append(B.partition_sum(f1, cuts))
    assert sums[1] > sums[0] + 1.0 and sums[2] > sums[1] + 1.0
    for k in (10, 100, 1000):
        cuts = sorted([0.0, 1.0] + [1 / (np.pi / 2 + j * np.pi) for j in range(k)])
        assert B.partition_sum(f2, cuts) <= 3.0


def test_problem1_cos_jordan():
    xs = np.linspace(0, 2 * np.pi, 201)
    v, w = B.jordan(np.cos, 0.0, xs, n=4001)
    exact = np.where(xs <= np.pi, 1 - np.cos(xs), 3 + np.cos(xs))
    assert np.allclose(v, exact, atol=1e-6)
    assert np.isclose(v[-1], 4.0, atol=1e-6)
    assert np.allclose(w, np.where(xs <= np.pi, 1 - 2 * np.cos(xs), 3.0), atol=1e-6)


def test_problem2_circle_length():
    def m(t):
        return np.array([np.cos(t), np.sin(t)])

    assert np.isclose(B.variation(m, 0, 2 * np.pi, n=20001), 2 * np.pi, atol=1e-6)
    l1 = B.variation(
        m,
        0,
        2 * np.pi,
        n=20001,
        dist=lambda u, v: float(np.abs(np.asarray(u) - np.asarray(v)).sum()),
    )
    assert np.isclose(l1, 8.0, atol=1e-6)
    for n in (6, 12, 96):
        cuts = np.linspace(0, 2 * np.pi, n + 1)
        assert np.isclose(B.partition_sum(m, cuts), 2 * n * np.sin(np.pi / n))


def test_problem3_mixed_cdf():
    mu = B.LineMeasure([0.0], [0.3], lambda x: 0.7 * np.exp(-x) * (x > 0), kinks=(0.0,))
    m = B.indefinite(mu, -1.0)
    assert m(0.0) == 0.0 and m(-0.5) == 0.0
    assert np.isclose(m(1e-9), 0.3, atol=1e-6)
    assert np.isclose(m(2.0), 0.3 + 0.7 * (1 - np.exp(-2.0)))
    assert np.isclose(B.chasles_integral(mu, 0.0, 1.0), 0.3 + 0.7 * (1 - np.exp(-1.0)))
    assert np.isclose(B.chasles_integral(mu, 0.0, 1.0), 0.7425, atol=1e-4)


# ── Частина 2 (с. 694–706): теореми 87, 88, наслідки, довжина шляху, теорема 88₂ ─────────


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm87_variation_is_integral_of_norm(seed):
    """Теорема 87, (IV, 9; 23)/(35): V([a, b]; ∫p) = ∫ₐᵇ ‖p‖ dt (векторна p)."""
    rng = np.random.default_rng(seed)
    w = rng.uniform(1, 6, size=2)
    ph = rng.uniform(0, 3, size=2)

    def p(t):
        return np.array([np.cos(w[0] * t + ph[0]), np.sin(w[1] * t + ph[1])])

    v, integral = B.variation_of_density_integral(p, 0.0, 2.0)
    assert np.isclose(v, integral, rtol=1e-4)


def test_thm87_discontinuous_density():
    """(IV, 9; 23) і для розривної p (крок з теоремою 32): p = sign(sin 5t)."""
    v, integral = B.variation_of_density_integral(
        lambda t: np.sign(np.sin(5 * t)), 0.0, 3.0, n=30001
    )
    assert np.isclose(integral, 3.0, atol=1e-3) and np.isclose(v, 3.0, atol=2e-3)


def test_eq24_2_inequality_strict_for_cancellation():
    """(IV, 9; 24): кожна сума ≤ ∫‖p‖; з одним доданком на [0, 2π] для p = cos — 0 < 4."""
    m = B.indefinite(B.LineMeasure(density=np.cos), 0.0)
    assert abs(B.partition_sum(m, [0.0, 2 * np.pi])) < 1e-9
    assert B.partition_sum(m, list(np.linspace(0, 2 * np.pi, 9))) <= 4.0 + 1e-9


def test_thm88_recovers_measure():
    """Теорема 88: неперервна зліва BV-функція — невизначений інтеграл єдиної міри; атоми = стрибки."""

    def m(x):
        x = float(x)
        return x**2 / 2 + (0.7 if x > 0.4 else 0.0) - (0.2 if x > 1.3 else 0.0)

    pts, masses, xs, dens = B.derivative_measure(m, 0.0, 2.0, n=4001)
    assert np.allclose(pts, [0.4, 1.3], atol=1e-3) and np.allclose(masses, [0.7, -0.2], atol=1e-6)
    inner = (xs > 0.05) & (xs < 1.95) & (np.abs(xs - 0.4) > 0.01) & (np.abs(xs - 1.3) > 0.01)
    assert np.allclose(dens[inner], xs[inner], atol=1e-3)


def test_thm88_needs_left_continuity():
    """Теорема 83 ⇒ невизначений інтеграл неперервний зліва; 1_{[1,∞[} таким не є."""
    m = B.indefinite(B.LineMeasure([1.0], [1.0]), 0.0)
    assert m(1.0) == 0.0  # інтеграл δ₁ — 1_{]1,∞[}, а не 1_{[1,∞[}


@settings(max_examples=20, deadline=None)
@given(SEEDS)
def test_cor_lipschitz_iff_bounded_density(seed):
    """Наслідок с. 701: M k-ліпшицева ⇔ dM = p dx, ‖p‖ ≤ k."""
    rng = np.random.default_rng(seed)
    k = rng.uniform(0.5, 3)

    def m(t):
        return np.array([k * np.cos(t), k * np.sin(t)]) / np.sqrt(1.0)

    est = B.lipschitz_density_bound(m, 0.0, 3.0)
    assert est <= k + 1e-9 and est > k * 0.999


def test_path_length_straight_and_circle():
    """Прямолінійний шлях: Σ = ‖B − A‖ для кожного розбиття; коло — 2π."""
    a, b = np.array([1.0, 2.0]), np.array([4.0, -2.0])

    def seg(t):
        return a + t * (b - a)

    for cuts in ([0, 1], [0, 0.2, 0.9, 1], list(np.linspace(0, 1, 17))):
        assert np.isclose(B.partition_sum(seg, cuts), B.straight_path_length(a, b))
    assert np.isclose(
        B.path_length(lambda t: np.array([np.cos(t), np.sin(t)]), 0, 2 * np.pi),
        2 * np.pi,
        atol=1e-6,
    )


@settings(max_examples=20, deadline=None)
@given(SEEDS)
def test_length_invariant_under_reparametrization(seed):
    """Еквівалентні шляхи N = M ∘ ξ мають однакову довжину."""
    rng = np.random.default_rng(seed)
    q = rng.uniform(0.3, 3)

    def m(t):
        return np.array([np.sin(2 * t), np.cos(3 * t)])

    def n(u):
        return m(np.pi * u**q)  # ξ(u) = π u^q — гомеоморфізм [0, 1] → [0, π]

    assert np.isclose(B.path_length(m, 0, np.pi, n=8001), B.path_length(n, 0, 1, n=8001), rtol=2e-3)


def test_properties_1_2_of_length():
    """1°: довжина ≥ d(A, B); 2°: адитивність; виноска 3: A → C → A має довжину 2‖C − A‖."""
    c = np.array([3.0, 4.0])

    def there_and_back(t):
        return c * (1 - abs(1 - t))  # 0 → c → 0 на [0, 2]

    assert np.isclose(B.path_length(there_and_back, 0, 2), 10.0)

    def m(t):
        return np.array([t, np.sin(3 * t)])

    full = B.path_length(m, 0, 2)
    assert np.isclose(full, B.path_length(m, 0, 0.7) + B.path_length(m, 0.7, 2), rtol=1e-6)
    assert full >= np.linalg.norm(m(2) - m(0))


def test_footnote2_shortest_path_not_unique_in_l1():
    """Виноска 2: у нормі ℓ¹ «сходинка» A → C → B так само коротка, як відрізок AB."""
    a, c, b = np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([1.0, 1.0])

    def l1(u, v):
        return float(np.abs(np.asarray(u) - np.asarray(v)).sum())

    def stair(t):
        return a + t * (c - a) if t <= 1 else c + (t - 1) * (b - c)

    assert np.isclose(B.path_length(stair, 0, 2, dist=l1), l1(a, b))


def test_natural_parametrization_is_1_lipschitz():
    """(IV, 9; 37₃): ‖M₀(s″) − M₀(s′)‖ ≤ |s″ − s′|; рівномірна за s сітка — рівні дуги."""

    def m(t):
        return np.array([t**3, np.sin(t)])  # нерівномірна швидкість

    s, pts = B.natural_parametrization(m, 0.0, 1.5, n=6001)
    steps = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    ds = np.diff(s)
    assert np.all(steps <= ds * (1 + 1e-3) + 1e-9)
    assert np.isclose(s[-1], B.path_length(m, 0, 1.5, n=6001))


def test_arc_length_constant_where_path_stops():
    """Не строго зростаюча s: M стоїть на місці ⇔ s стала (M = M₀ ∘ s)."""

    def m(t):
        u = np.clip(t, 0, 1) + np.clip(t - 2, 0, 1)  # стоїть на [1, 2]
        return np.array([np.cos(u), np.sin(u)])

    ts = np.linspace(0, 3, 301)
    s = B.arc_length_function(m, ts)
    flat = (ts > 1.0) & (ts < 2.0)
    assert np.ptp(s[flat]) < 1e-9 and np.isclose(s[-1], 2.0, atol=1e-6)


def test_thm88_2_rectifiable_image_is_null():
    """Теорема 88₂: сума об'ємів кубів η^{n−1}·L → 0; box-counting площі кола → 0."""

    def circle(t):
        return np.array([np.cos(t), np.sin(t)])

    vols = [B.chord_cover_volume(circle, 0, 2 * np.pi, k, 2) for k in (10, 100, 1000)]
    assert np.allclose(vols, [(2 * np.pi) ** 2 / k for k in (10, 100, 1000)], rtol=1e-5)
    t = np.linspace(0, 2 * np.pi, 200_000)
    pts = np.column_stack([np.cos(t), np.sin(t)])
    areas = [B.box_count_area(pts, e) for e in (0.1, 0.01, 0.001)]
    assert areas[0] > areas[1] > areas[2] and areas[2] < 0.02


def test_problem5_cycloid_length():
    """Задача 5: арка циклоїди (t − sin t, 1 − cos t), t ∈ [0, 2π], має довжину 8 = ∫ 2|sin(t/2)|."""

    def cyc(t):
        return np.array([t - np.sin(t), 1 - np.cos(t)])

    assert np.isclose(B.path_length(cyc, 0, 2 * np.pi, n=20001), 8.0, atol=1e-5)
    _, integral = B.variation_of_density_integral(
        lambda t: np.array([1 - np.cos(t), np.sin(t)]), 0, 2 * np.pi, n=20001
    )
    assert np.isclose(integral, 8.0, atol=1e-5)


def test_problem6_derivative_measure_of_ceiling():
    """Задача 6: M(x) = ⌈x⌉ + x²/2 на [0, 3]: dM = δ₀ + δ₁ + δ₂ + x dx, V([0, 3[; M) = 7.5."""

    def m(x):
        return float(np.ceil(x) + x**2 / 2)

    pts, masses, xs, dens = B.derivative_measure(m, 0.0, 3.0, n=3001)
    inside = pts < 3.0 - 1e-9
    assert np.allclose(pts[inside], [0.0, 1.0, 2.0]) and np.allclose(masses[inside], 1.0, atol=1e-6)
    ok = (np.abs(xs - np.round(xs)) > 0.01) & (xs > 0.01) & (xs < 2.99)
    assert np.allclose(dens[ok], xs[ok], atol=1e-3)
    assert np.isclose(B.variation(m, 0.0, 3.0, extra=[0.0, 1.0, 2.0]), 7.5, atol=1e-6)


def test_exercise4_graph_of_non_bv_is_not_rectifiable():
    """Вправа 4: довжина графіка (x, f(x)) ≥ V(f); для x sin(1/x) — нескінченна."""

    def graph(x):
        return np.array([x, x * np.sin(1 / x) if x > 0 else 0.0])

    lens = []
    for k in (10, 100, 1000):
        cuts = sorted([0.0, 1.0] + [1 / (np.pi / 2 + j * np.pi) for j in range(k)])
        lens.append(B.partition_sum(graph, cuts))
    assert lens[2] > lens[1] + 1.0 > lens[0] + 2.0


# ── Частина 3 (с. 706–720) ──


def test_thm89_derivative_at_continuity_points():
    """Теорема 89: F′(c) = f(c), де f неперервна; (IV, 9; 38₂) — оцінка через коливання f."""
    f = np.cos
    mu = B.LineMeasure(density=f)
    big_f = B.indefinite(mu, 0.0)
    for c in (0.3, 1.1, 2.0):
        for h in (1e-1, 1e-2, 1e-3):
            q = B.difference_quotient(big_f, c, h)
            assert abs(float(q) - f(c)) <= B.quotient_bound(f, c, h) + 1e-9


def test_thm89_one_sided_at_jump():
    """У точці стрибку f лише односторонні похідні: F′(c ± 0) = f(c ± 0)."""

    def f(x):
        return 1.0 if x > 1.0 else -1.0

    mu = B.LineMeasure(density=f, kinks=(1.0,))
    big_f = B.indefinite(mu, 0.0)
    assert np.isclose(float(B.difference_quotient(big_f, 1.0, 1e-4)), 1.0, atol=1e-6)
    assert np.isclose(float(B.difference_quotient(big_f, 1.0, -1e-4)), -1.0, atol=1e-6)


def test_eq38_3_and_eq39():
    """(38₃): F(b) − F(a) = ∫ f; (39): F(x, y) = ∫_x^y f має dF = f(y)dy − f(x)dx."""
    mu = B.LineMeasure(density=np.exp)
    for a, b in ((0.0, 1.0), (2.0, -1.0)):
        assert np.isclose(B.chasles_integral(mu, a, b), np.exp(b) - np.exp(a))

    def big_f(x, y):
        return B.chasles_integral(mu, x, y)

    x, y, h = 0.4, 1.3, 1e-5
    assert np.isclose((big_f(x, y + h) - big_f(x, y - h)) / (2 * h), np.exp(y), rtol=1e-6)
    assert np.isclose((big_f(x + h, y) - big_f(x - h, y)) / (2 * h), -np.exp(x), rtol=1e-6)


def test_remark3_derivative_not_integrable():
    """Зауваження 3°: F(x) = x² sin(1/x²) диференційовна всюди, але F′ не інтегровна за Лебегом
    на [0, 1]: ∫ |F′| по [1/√((k+1)π), 1/√(kπ)] не прямує до нуля достатньо швидко."""

    def dfun(x):
        return 2 * x * np.sin(1 / x**2) - 2 / x * np.cos(1 / x**2)

    # |F′| ≥ (2/x)|cos(1/x²)| − 2x; інтеграл від 2/x · |cos(1/x²)| розходиться логарифмічно
    pieces = []
    for k in (10, 100, 1000):
        lo, hi = 1 / np.sqrt((10 * k) * np.pi), 1 / np.sqrt(k * np.pi)
        xs = np.linspace(lo, hi, 400_001)
        pieces.append(np.trapezoid(np.abs(dfun(xs)), xs))
    # кожна «декада» дає приблизно однаковий внесок ⇒ сума розходиться
    assert min(pieces) > 0.5 and max(pieces) / min(pieces) < 1.5


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_cor2_arc_length_c1(seed):
    """Наслідок 2 теореми 89 (40₂): s = ∫‖M′‖ збігається з повною варіацією (довжиною)."""
    rng = np.random.default_rng(seed)
    w = rng.uniform(1, 4, size=2)

    def m(t):
        return np.array([np.cos(w[0] * t), np.sin(w[1] * t), 0.3 * t])

    def dm(t):
        return np.array([-w[0] * np.sin(w[0] * t), w[1] * np.cos(w[1] * t), 0.3])

    assert np.isclose(B.arc_length_c1(dm, 0, 2), B.path_length(m, 0, 2, n=20001), rtol=1e-6)


def test_thm89_2_tangent_and_chord():
    """Теорема 89₂: dM₀/ds = M′/‖M′‖; хорда ~ дуга (40₇)."""

    def m(t):
        return np.array([t**2, t**3])

    def dm(t):
        return np.array([2 * t, 3 * t**2])

    s_grid, p0 = B.natural_parametrization(m, 0.5, 1.5, n=20001)
    i = len(s_grid) // 2
    num = (p0[i + 1] - p0[i - 1]) / (s_grid[i + 1] - s_grid[i - 1])
    ts = np.linspace(0.5, 1.5, 20001)
    s_t = B.arc_length_function(m, ts, n=20001)
    t_mid = float(np.interp(s_grid[i], s_t, ts))
    assert np.allclose(num, B.unit_tangent(dm, t_mid), atol=1e-3)
    ratios = [B.chord_arc_ratio(m, dm, 1.0, h) for h in (0.3, 0.1, 0.01)]
    assert ratios[0] < ratios[1] < ratios[2] <= 1.0 and ratios[2] > 0.9999


def test_thm89_2_cusp_no_tangent_direction_from_derivative():
    """Умова M′(t₀) ≠ 0 достатня, але не необхідна: M(t) = (t², t³) у 0 — вістря, M′(0) = 0.
    Обидві півхорди (до t = ±h) прямують до напрямку (1, 0): шлях приходить і йде назад по
    тому самому променю — дотична пряма є, але похідна її не дає, а одиничного вектора
    «вздовж руху» немає (напівдотичні не протилежні)."""

    def m(t):
        return np.array([t**2, t**3])

    for h in (1e-2, 1e-3):
        right = m(h) - m(0)
        left = m(-h) - m(0)
        assert np.allclose(right / np.linalg.norm(right), [1, 0], atol=2e-2)
        assert np.allclose(left / np.linalg.norm(left), [1, 0], atol=2e-2)


def test_thm90_lebesgue_differentiation():
    """Теорема 90: F′ = f майже скрізь; у точці стрибку симетричне частка → середнє."""

    def f(x):
        return float(np.floor(3 * x) % 2)  # ступінчаста, стрибки в k/3

    mu = B.LineMeasure(density=f, kinks=(1 / 3, 2 / 3, 1.0, 4 / 3))
    big_f = B.indefinite(mu, 0.0)
    rng = np.random.default_rng(0)
    for x in rng.uniform(0.05, 1.3, size=20):
        if min(abs(x - k / 3) for k in range(5)) > 1e-3:
            assert np.isclose(float(B.difference_quotient(big_f, x, 1e-4)), f(x), atol=1e-6)
    h = 1e-4
    sym = (float(big_f(1 / 3 + h)) - float(big_f(1 / 3 - h))) / (2 * h)
    assert np.isclose(sym, 0.5, atol=1e-6)


def test_cor1_thm90_lipschitz_counterexamples():
    """Зауваження до наслідку 1: |x| — 1-ліпшицева без похідної в 0; Хевісайд має
    похідну 0 майже скрізь, але не ліпшицева."""
    q_right = (abs(1e-6) - 0) / 1e-6
    q_left = (abs(-1e-6) - 0) / -1e-6
    assert q_right == 1 and q_left == -1
    assert B.heaviside(1e-9) - B.heaviside(0.0) == 1.0  # стрибок на відстані 1e-9


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_thm91_repeated_primitive(seed):
    """Теорема 91 (41): F_m(x) = ∫_c^x (x − ξ)^{m−1}/(m − 1)! f(ξ) dξ = m-кратна первісна."""
    rng = np.random.default_rng(seed)
    m = int(rng.integers(1, 5))
    w = rng.uniform(0.5, 3)

    def f(x):
        return np.cos(w * x) + x

    xs = np.linspace(0.0, 1.5, 6001)
    it = B.iterated_primitive(f, 0.0, m, xs)[:, 0]
    for k in (1500, 3000, 6000):
        assert np.isclose(float(B.repeated_primitive(f, 0.0, m, xs[k])[0]), it[k], atol=1e-6)


def test_thm91_example_exp():
    """Для f = eˣ, c = 0: F_m(x) = eˣ − Σ_{k<m} xᵏ/k!."""
    for m in (1, 2, 3, 5):
        for x in (-1.0, 0.7, 2.0):
            exact = np.exp(x) - sum(x**k / math.factorial(k) for k in range(m))
            assert np.isclose(float(B.repeated_primitive(np.exp, 0.0, m, x)[0]), exact, atol=1e-10)


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_cor2_taylor_integral_remainder(seed):
    """(47)–(48): f(x) = многочлен Тейлора + інтегральний залишок; дві форми залишку рівні."""
    rng = np.random.default_rng(seed)
    m = int(rng.integers(0, 6))
    c, x = rng.uniform(-1, 1, size=2)
    derivs = [np.sin, np.cos, lambda t: -np.sin(t), lambda t: -np.cos(t)] * 3
    poly, rem = B.taylor_integral(derivs, c, x, m)
    assert np.isclose(float(poly) + float(rem[0]), np.sin(x), atol=1e-10)
    rem2 = B.taylor_remainder_unit(derivs, c, x - c, m)
    assert np.isclose(float(rem[0]), float(rem2[0]), atol=1e-12)


def test_cor2_vector_valued():
    """Формула Тейлора (47) для векторної f(t) = (eᵗ, cos t) — без теореми про середнє."""
    derivs = [
        lambda t: np.array([np.exp(t), np.cos(t)]),
        lambda t: np.array([np.exp(t), -np.sin(t)]),
        lambda t: np.array([np.exp(t), -np.cos(t)]),
        lambda t: np.array([np.exp(t), np.sin(t)]),
    ]
    poly, rem = B.taylor_integral(derivs, 0.0, 1.2, 2)
    assert np.allclose(poly + rem, [np.exp(1.2), np.cos(1.2)], atol=1e-10)


def test_cor3_multivariate_taylor():
    """Наслідок 3 (49): f(x, y) = e^{x+2y}, f^{(k)}(x)h^k = (h₁ + 2h₂)^k e^{x+2y}."""

    def f(z):
        return np.exp(z[0] + 2 * z[1])

    def dk(z, k, h):
        return (h[0] + 2 * h[1]) ** k * np.exp(z[0] + 2 * z[1])

    for m in (0, 1, 3):
        lhs, poly, rem = B.taylor_multivariate(f, dk, [0.1, -0.2], [0.3, 0.25], m)
        assert np.isclose(lhs, poly + rem, atol=1e-12)


def test_eq50_lagrange_and_eq51_bound():
    """(50): θ ∈ ]0, 1[ для дійсних функцій; (51): |залишок| ≤ sup|f^{(m+1)}| |h|^{m+1}/(m+1)!."""
    derivs = [np.exp] * 6
    for m in (0, 1, 2, 4):
        theta = B.lagrange_theta(derivs, 0.0, 1.0, m)
        assert theta is not None and 0 < theta < 1
        rem = float(B.taylor_remainder_unit(derivs, 0.0, 1.0, m)[0])
        assert rem <= np.e / math.factorial(m + 1) + 1e-12


def test_eq50_fails_for_vector_values():
    """Теорема про середнє — лише для дійсних значень: для f(t) = (cos t, sin t), m = 0, h = 2π
    залишок f(2π) − f(0) = 0, але f′(θh)·h ≠ 0 для кожного θ."""

    def d1(t):
        return np.array([-np.sin(t), np.cos(t)])

    rem = B.taylor_remainder_unit(
        [lambda t: np.array([np.cos(t), np.sin(t)]), d1], 0.0, 2 * np.pi, 0
    )
    assert np.allclose(rem, 0, atol=1e-10)
    assert all(np.linalg.norm(d1(t) * 2 * np.pi) > 1 for t in np.linspace(0, 2 * np.pi, 50))


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm92_by_parts_c1(seed):
    """Теорема 92, 1° (54): з B — скалярним добутком у ℝ² і з B — множенням матриці на вектор."""
    rng = np.random.default_rng(seed)
    a, b = rng.uniform(-1, 2, size=2)
    w = rng.uniform(0.5, 2, size=2)

    def u(x):
        return np.array([np.sin(w[0] * x), x**2])

    def du(x):
        return np.array([w[0] * np.cos(w[0] * x), 2 * x])

    def v(x):
        return np.array([np.exp(-x), np.cos(w[1] * x)])

    def dv(x):
        return np.array([-np.exp(-x), -w[1] * np.sin(w[1] * x)])

    lhs, rhs = B.by_parts_c1(u, du, v, dv, a, b)
    assert np.isclose(lhs, rhs, atol=1e-9)


def test_thm92_by_parts_measures():
    """Теорема 92, 2° (55): атоми в різних точках — формула правильна."""
    mu = B.LineMeasure([0.3, 0.8], [1.0, -0.5], density=lambda x: x, kinks=())
    nu = B.LineMeasure([0.5], [2.0], density=lambda x: np.cos(x), kinks=())
    lhs, rhs = B.by_parts_measures(mu, nu, 0.0, 1.0)
    assert np.isclose(lhs, rhs, atol=1e-9)


def test_thm92_common_atom_breaks_formula():
    """Контрприклад до умови «немає спільних точкових мас»: μ = ν = δ₀.₅ на [0, 1]: ліва частина
    ∫ M dν = M(0.5) = 0, права — M(1)N(1) − ∫ N dμ = 1 − 0 = 1; різниця — μ({c})ν({c})."""
    mu = B.LineMeasure([0.5], [1.0])
    nu = B.LineMeasure([0.5], [1.0])
    lhs, rhs = B.by_parts_measures(mu, nu, 0.0, 1.0)
    assert np.isclose(lhs, 0.0) and np.isclose(rhs, 1.0)


def test_exercise5_leibniz_rule():
    """Вправа 5: d/dx ∫_{a(x)}^{b(x)} f = f(b)b′ − f(a)a′ — з (IV, 9; 39) і похідної композиції."""
    mu = B.LineMeasure(density=np.cos)

    def g(x):
        return B.chasles_integral(mu, x**2, np.sin(x))

    x, h = 0.7, 1e-5
    num = (g(x + h) - g(x - h)) / (2 * h)
    exact = np.cos(np.sin(x)) * np.cos(x) - np.cos(x**2) * 2 * x
    assert np.isclose(num, exact, rtol=1e-6)


def test_exercise7_wallis_recursion():
    """Вправа 7: Iₙ = ∫₀^{π/2} sinⁿ = (n − 1)/n · I_{n−2} — інтегрування частинами (54)."""

    def wallis(n):
        return float(B._quad_vec(lambda x: np.sin(x) ** n, 0.0, np.pi / 2)[0])

    for n in range(2, 12):
        assert np.isclose(wallis(n), (n - 1) / n * wallis(n - 2), rtol=1e-10)
    # n = 2 напряму через (54): u = sin, v = −cos, v′ = sin
    lhs, rhs = B.by_parts_c1(np.sin, np.cos, lambda x: -np.cos(x), np.sin, 0.0, np.pi / 2)
    assert np.isclose(lhs, rhs)


def test_problem7_cauchy_problem():
    """Задача 7: y″ = cos x, y(0) = 1, y′(0) = 2 ⇒ y = 1 + 2x + (1 − cos x) — формула (46)."""
    for x in (-1.0, 0.5, 2.0):
        y = 1 + 2 * x + float(B.repeated_primitive(np.cos, 0.0, 2, x)[0])
        assert np.isclose(y, 2 + 2 * x - np.cos(x), atol=1e-10)


def test_problem8_exp_taylor_degree():
    """Задача 8: найменше m з e/(m + 1)! < 10⁻⁶ — m = 9; фактична похибка в x = 1 менша за оцінку."""
    m = next(k for k in range(30) if np.e / math.factorial(k + 1) < 1e-6)
    assert m == 9
    derivs = [np.exp] * 12
    poly, rem = B.taylor_integral(derivs, 0.0, 1.0, m)
    assert abs(np.e - float(poly)) < 1e-6 and abs(float(rem[0])) < np.e / math.factorial(m + 1)
    poly8, _ = B.taylor_integral(derivs, 0.0, 1.0, 8)
    assert abs(np.e - float(poly8)) > 1e-6


def test_problem9_stieltjes_by_parts():
    """Задача 9: μ = dx, ν = δ₁ + δ₂ на [0, 3]: ∫ x dν = 3 = M(3)N(3) − ∫ N dx = 6 − 3."""
    mu = B.LineMeasure(density=lambda x: 1.0)
    nu = B.LineMeasure([1.0, 2.0], [1.0, 1.0])
    lhs, rhs = B.by_parts_measures(mu, nu, 0.0, 3.0)
    assert np.isclose(lhs, 3.0) and np.isclose(rhs, 3.0)


def test_problem10_astroid_length():
    """Задача 10: астроїда (cos³t, sin³t): довжина 6; у t = kπ/2 M′ = 0 (вістря)."""

    def dm(t):
        return np.array([-3 * np.cos(t) ** 2 * np.sin(t), 3 * np.sin(t) ** 2 * np.cos(t)])

    assert np.isclose(B.arc_length_c1(dm, 0, 2 * np.pi), 6.0, atol=1e-8)
    for k in range(4):
        assert np.allclose(dm(k * np.pi / 2), 0, atol=1e-12)


# ── Частина 4: заміна змінної, невласні інтеграли, головне значення ───────────────────────


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm93_change_of_variable(seed):
    """Теорема 93 (67): довільна (не обов'язково монотонна) ξ ∈ C¹, векторна f."""
    rng = np.random.default_rng(seed)
    p = rng.normal(size=4)
    al, be = rng.uniform(-1.5, 1.5, size=2)

    def xi(t):
        return p[0] + p[1] * t + p[2] * t**2 + p[3] * t**3

    def dxi(t):
        return p[1] + 2 * p[2] * t + 3 * p[3] * t**2

    def f(x):
        return np.array([np.cos(x), x * np.exp(-(x**2))])

    lhs, rhs = B.change_of_variable(f, xi, dxi, al, be)
    assert np.allclose(lhs, rhs, atol=1e-8)


def test_thm93_needs_f_on_whole_image():
    """Прогалина в теоремі 93: ξ(t) = sin t на [0, π] — ξ(0) = ξ(π) = 0, тож [a, b] = {0},
    але ξ пробігає [0, 1]. Формула правильна (обидві частини 0), проте права частина
    використовує f на [0, 1]: f, задана лише на [a, b], її б не визначала."""
    seen = []

    def f(x):
        seen.append(x)
        return x**2

    lhs, rhs = B.change_of_variable(f, np.sin, np.cos, 0.0, math.pi)
    assert abs(lhs[0]) < 1e-12 and abs(rhs[0]) < 1e-10
    assert max(seen) > 0.99


@settings(max_examples=20, deadline=None)
@given(SEEDS)
def test_eq71_monotone_abs_derivative(seed):
    """(IV, 9; 71): для спадної ξ ∫_I f = ∫_J f(ξ)|ξ′| — множини, без орієнтації."""
    rng = np.random.default_rng(seed)
    s = rng.uniform(0.5, 2.0)

    def xi(t):
        return -s * t - t**3

    def dxi(t):
        return -s - 3 * t**2

    lhs, rhs = B.change_of_variable_abs(np.exp, xi, dxi, -1.0, 1.0)
    assert lhs[0] > 0 and abs(lhs[0] - rhs[0]) < 1e-8
    signed = B.change_of_variable(np.exp, xi, dxi, -1.0, 1.0)
    assert abs(signed[0][0] + lhs[0]) < 1e-8  # орієнтований інтеграл — з мінусом


def test_thm94_pushforward_of_abs_derivative_is_lebesgue():
    """Теорема 94 і наслідок 1: ξ = exp — гомеоморфізм ℝ на ]0, +∞[ класу C¹ з оберненим ln.
    Для f з компактним носієм ∫ f dx = ∫ f(eᵗ) eᵗ dt (72)."""

    def f(x):
        return max(0.0, 1 - (x - 2) ** 2) ** 2

    from scipy import integrate

    lhs = integrate.quad(f, 1, 3)[0]
    rhs = integrate.quad(lambda t: f(math.exp(t)) * math.exp(t), 0, math.log(3))[0]
    assert abs(lhs - rhs) < 1e-10 and abs(lhs - 16 / 15) < 1e-10


def test_cor94_2_integrability_transfers():
    """Наслідок 2 теореми 94: f = x^{−1/2} інтегровна на ]0, 1[; ξ(t) = t² — гомеоморфізм ]0, 1[;
    f(ξ)|ξ′| = 2 — обмежена; інтеграли рівні (2 = 2)."""
    tr = B.truncated_integrals(lambda x: x**-0.5, 1e-10, [1.0])
    assert abs(tr[-1] - 2) < 1e-4


def test_thm97_absolute_convergence_equals_lebesgue():
    """Теорема 97: ∫_0^{b′} |e^{−x} cos x| обмежені ⇒ невласний інтеграл = інтеграл Лебега = 1/2."""
    bs = [5.0, 10.0, 20.0, 40.0]
    tr = B.truncated_integrals(lambda x: math.exp(-x) * math.cos(x), 0.0, bs)
    ab = B.truncated_integrals(lambda x: abs(math.exp(-x) * math.cos(x)), 0.0, bs)
    assert np.all(np.diff(ab) >= 0) and ab[-1] < 1
    assert abs(tr[-1] - 0.5) < 1e-10


def test_thm97_counterexample_sinc_not_lebesgue():
    """Виноска на с. 726: ∫_0^{→+∞} sin x/x = π/2, але ∫_0^{nπ} |sin x|/x ~ (2/π) ln n → ∞."""
    assert abs(B.sine_integral(1e6) - math.pi / 2) < 1e-5
    a1, a2 = B.abs_sine_integral(100), B.abs_sine_integral(1000)
    assert abs((a2 - a1) - 2 / math.pi * math.log(10)) < 0.01
    assert a2 > 5


@settings(max_examples=30, deadline=None)
@given(st.floats(0.1, 3.0), st.floats(0.2, 0.9), st.floats(1.1, 5.0))
def test_eq76_power_integral(alpha, c, d):
    """(IV, 9; 76) порівняно з квадратурою."""
    from scipy import integrate

    num = integrate.quad(lambda x: x**-alpha, c, d)[0]
    assert abs(B.power_integral(alpha, c, d) - num) < 1e-9
    assert abs(B.power_integral(1, c, d) - math.log(d / c)) < 1e-12


@settings(max_examples=30, deadline=None)
@given(st.floats(0.05, 3.0).filter(lambda a: abs(a - 1) > 0.25))
def test_cor97_1_power_integrability(alpha):
    """Наслідок 1: біля 0 — α < 1, на нескінченності — α > 1 (за первісною (76))."""
    near0 = B.power_integral(alpha, 1e-12, 1.0)
    far = B.power_integral(alpha, 1.0, 1e12)
    if alpha < 1:
        assert B.power_integrable(alpha, "zero") and abs(near0 - 1 / (1 - alpha)) < 1e-2
        assert not B.power_integrable(alpha, "infinity") and far > 1e2
    else:
        assert B.power_integrable(alpha, "infinity") and abs(far - 1 / (alpha - 1)) < 1e-2
        assert not B.power_integrable(alpha, "zero") and near0 > 1e2
    assert not B.power_integrable(1, "zero") and not B.power_integrable(1, "infinity")


def test_cor97_2_complex_exponent_no_conditional_convergence():
    """Наслідок 2: α = 1 + i — |x^{−α}| = 1/x не інтегровна на [1, ∞[, і ∫_1^R x^{−α} dx =
    (1 − R^{−i})/i не має границі: значення при R = e^{2πk} і R = e^{π(2k+1)} різні."""
    alpha = 1 + 1j
    assert not B.power_integrable(alpha, "infinity") and not B.power_integrable(alpha, "zero")
    for k in (3, 6):
        v_even = B.power_integral(alpha, 1.0, math.exp(2 * math.pi * k))
        v_odd = B.power_integral(alpha, 1.0, math.exp(math.pi * (2 * k + 1)))
        assert abs(v_even) < 1e-9 and abs(v_odd - 2 / 1j) < 1e-9
    assert B.power_integrable(0.5 + 3j, "zero") and B.power_integrable(1.5 - 2j, "infinity")


def test_thm98_by_parts_improper():
    """(IV, 9; 77): u = 1/x, v = −cos x на [1, →∞[: B(u, v) → 0, тож
    ∫_1^{→∞} sin x/x = cos 1 − ∫_1^∞ cos x/x² (останній — абсолютно збіжний)."""
    from scipy import integrate

    rest = integrate.quad(lambda x: math.cos(x) / x**2, 1, np.inf, limit=4000)[0]
    target = math.pi / 2 - B.sine_integral(1.0)
    assert abs(math.cos(1) - rest - target) < 1e-6


@settings(max_examples=20, deadline=None)
@given(st.floats(0.3, 3.0), st.floats(0.3, 2.0), st.floats(1.0, 4.0), st.floats(0.0, 3.0))
def test_abel_bound_eq84(lam, p, c, s):
    """Оцінка (84): u(x) = (x + s)^{−p} спадає до 0, U(c) = u(c);
    |∫_c^d e^{iλx}u dx| ≤ U(c)·2/λ для будь-якого d ≥ c."""

    def u(x):
        return (x + s) ** -p

    for d in (c + 1.0, c + 7.3, c + 40.0):
        val = B.abel_oscillatory(u, lam, c, d)
        assert abs(val) <= u(c) * 2 / lam + 1e-9


def test_abel_alternating_blocks_footnote2():
    """Виноска 2 на с. 733: блоки ∫ u sin λx по [kπ/λ, (k+1)π/λ] — знакозмінні, спадають за модулем."""
    blocks = B.alternating_blocks(lambda x: 1 / (1 + x), 2.0, 30)
    assert np.all(np.sign(blocks) == (-1.0) ** np.arange(30))
    assert np.all(np.diff(np.abs(blocks)) < 0)


def test_abel_series_as_step_functions():
    """Зауваження на с. 732 (IV, 9; 82): ∫_0^N u v dx = Σ uₙ vₙ для сходинкових u, v;
    uₙ = 1/(n+1), vₙ = sin(n+1): частинні суми Σ sin n / n → (π − 1)/2."""
    n = 4000
    us = 1 / np.arange(1, n + 1)
    vs = np.sin(np.arange(1, n + 1))
    integral, ssum = B.abel_step_functions(us[:50], vs[:50])
    assert abs(integral - ssum) < 1e-12
    assert abs(np.dot(us, vs) - (math.pi - 1) / 2) < 1e-3


def test_eq86_sine_power_convergence_ranges():
    """(86): ∫_0^1 sin x/x^α має сенс при α < 2 (sin x/x^α ~ x^{1−α}); при α = 2.2 —
    ні (частинні інтеграли від δ ростуть як δ^{−0.2})."""
    from scipy import integrate

    ok = integrate.quad(lambda x: math.sin(x) / x**1.8, 0, 1, limit=400)[0]
    assert ok < 10
    vals = [integrate.quad(lambda x: math.sin(x) / x**2.2, d, 1)[0] for d in (1e-3, 1e-6)]
    assert vals[1] > 3 * vals[0]


@settings(max_examples=20, deadline=None)
@given(st.floats(0.2, 5.0))
def test_eq87_sine_integral(lam):
    """(IV, 9; 87): ∫_0^{→∞} sin λx/x dx = π/2 при λ > 0 (не залежить від λ — заміна x ↦ x/λ)."""
    assert abs(B.sine_integral(1e7, lam) - math.pi / 2) < 1e-6


@settings(max_examples=20, deadline=None)
@given(st.floats(0.2, 5.0))
def test_eq90_fresnel(lam):
    """(IV, 9; 90): ∫_0^{→∞} cos λx² = ∫_0^{→∞} sin λx² = ½√(π/(2λ)); через теорему 99 з x = √t
    це (87₂): ∫ cos λt/√t = ∫ sin λt/√t = √(π/(2λ))."""
    target = 0.5 * math.sqrt(math.pi / (2 * lam))
    c, s = B.fresnel_partial(1e4, lam)
    assert abs(c - target) < 1e-3 and abs(s - target) < 1e-3


def test_thm99_change_of_variable_improper_to_proper():
    """Теорема 99 (88): ∫_0^{→1} dx/√(1−x) = 2; ξ(t) = 1 − (1−t)², ξ′ = 2(1−t):
    f(ξ(t))ξ′(t) ≡ 2 на [0, 1[ — невласний інтеграл стає власним."""
    tr = B.truncated_integrals(lambda x: (1 - x) ** -0.5, 0.0, [1 - 1e-4, 1 - 1e-8])
    assert abs(tr[-1] - 2) < 1e-3

    def xi(t):
        return 1 - (1 - t) ** 2

    def dxi(t):
        return 2 * (1 - t)

    lhs, rhs = B.change_of_variable(lambda x: (1 - x) ** -0.5, xi, dxi, 0.0, 0.999)
    assert abs(rhs[0] - 2 * 0.999) < 1e-8 and abs(lhs[0] - rhs[0]) < 1e-6


def test_pv_symmetric_vs_independent():
    """С. 736: для 1/x на [−1, 1] симетричне вирізання дає 0 при кожному δ, а δ′ = 2δ — −ln 2:
    невласного інтеграла з незалежними δ, δ′ немає, v.p. існує."""
    for d in (1e-2, 1e-4, 1e-6):
        assert abs(B.principal_value_sym(lambda x: 1 / x, 0, -1, 1, d)) < 1e-9
        assert abs(B.principal_value_sym(lambda x: 1 / x, 0, -1, 1, d, 2 * d) + math.log(2)) < 1e-9


@settings(max_examples=25, deadline=None)
@given(st.floats(-3.0, -0.2), st.floats(0.2, 3.0))
def test_eq95_pv_one_over_x(a, b):
    """(IV, 9; 95): v.p.∫_a^b dx/x = ln|b/a|; QAWC дає те саме."""
    assert abs(B.pv_cauchy(lambda x: 1.0, 0.0, a, b) - math.log(abs(b / a))) < 1e-9
    assert abs(B.principal_value_sym(lambda x: 1 / x, 0, a, b, 1e-5) - math.log(b / -a)) < 1e-7


def test_thm100_odd_even_decomposition():
    """Теорема 100: f = f₁ + f₂, f₁ непарна, f₂ парна; v.p. існує ⇔ ∫_{]0←, α]} f₂ збігається.
    f = 1/x + 1/|x|^{1/2}: f₂ = |x|^{−1/2} інтегровна — v.p. існує;
    f = 1/x + 1/|x|: f₂ = 1/|x| — ні: симетричні суми ростуть як 2 ln(1/δ)."""

    def g(x):
        return 1 / x + abs(x) ** -0.5

    f1, f2 = B.odd_even_parts(g)
    for x in (0.3, 1.7):
        assert abs(f1(x) + f1(-x)) < 1e-12 and abs(f2(x) - f2(-x)) < 1e-12
        assert abs(f1(x) + f2(x) - g(x)) < 1e-12
    vals = [B.principal_value_sym(g, 0, -1, 1, d) for d in (1e-4, 1e-8)]
    assert abs(vals[1] - 4) < 1e-3 and abs(vals[0] - vals[1]) < 0.05

    def h(x):
        return 1 / x + 1 / abs(x)

    w = [B.principal_value_sym(h, 0, -1, 1, d) for d in (1e-3, 1e-6)]
    assert abs((w[1] - w[0]) - 2 * math.log(1e3)) < 1e-6


@settings(max_examples=20, deadline=None)
@given(st.floats(-2.0, -0.3), st.floats(0.3, 2.0), st.floats(-0.2, 0.2), st.floats(-2.0, 2.0))
def test_eq94_laurent_pv(a, b, c, cm1):
    """(IV, 9; 94): f = c₋₁/(x − c) + cos x ⇒ v.p.∫ f = c₋₁ ln((b−c)/(c−a)) + ∫ cos."""
    pv = B.pv_laurent(cm1, math.cos, c, a, b)
    direct = cm1 * B.pv_cauchy(lambda x: 1.0, c, a, b) + math.sin(b) - math.sin(a)
    assert abs(pv - direct) < 1e-9


def test_eq96_pv_on_line_needs_symmetry():
    """(IV, 9; 96): v.p.∫_ℝ dx/x = lim ∫_{−B}^{B} = 0, але ∫_{−B}^{2B} (поза 0) → ln 2."""
    for big in (10.0, 1e3):
        sym = B.principal_value_sym(lambda x: 1 / x, 0, -big, big, 1e-6)
        asym = B.principal_value_sym(lambda x: 1 / x, 0, -big, 2 * big, 1e-6)
        assert abs(sym) < 1e-9 and abs(asym - math.log(2)) < 1e-9


def test_series_pv_remark():
    """Зауваження на с. 738–739: uₙ = 1/n при n > 0, −1/|n| при n < 0, u₀ = 0 — симетричні
    суми нульові («v.p. ряду» = 0), але Σ_{n≥0} uₙ розбіжний — у звичному сенсі ряд по ℤ розбіжний."""

    def u(n):
        return 0.0 if n == 0 else 1.0 / n

    sums = B.symmetric_partial_sums(u, 1000)
    assert np.all(np.abs(sums) < 1e-12)
    assert sum(1 / n for n in range(1, 10**5)) > 11


@settings(max_examples=12, deadline=None)
@given(st.floats(-2.0, -0.5), st.floats(0.5, 2.0), st.floats(-1.0, 1.0), st.sampled_from([1, -1]))
def test_thm101_sokhotski_plemelj(a, b, s, eps):
    """Теорема 101 (98): ∫_a^b f/(x + iy) → v.p.∫ f/x − εiπ f(0) при y → 0 зі знаком ε."""

    def f(x):
        return math.exp(s * x) / (1 + x * x)

    pv = B.pv_cauchy(f, 0.0, a, b)
    target = complex(pv, -eps * math.pi * f(0.0))
    val = B.sokhotski(f, a, b, eps * 1e-5)
    assert abs(val - target) < 1e-3


def test_eq100_log_term():
    """(IV, 9; 100): [ln(x + iy)]_{−A}^{A} = i(φ₂ − φ₁) → −iπ (y → 0+), +iπ (y → 0−)."""
    for y in (1e-3, 1e-6):
        assert abs(B.log_term(2.0, y) + 1j * math.pi) < 2e-3
        assert abs(B.log_term(2.0, -y) - 1j * math.pi) < 2e-3
    assert abs(B.log_term(2.0, 0.5).real) < 1e-12


def test_thm101_condition_needed():
    """Контрприклад на умову теореми 101: f(x) = sgn x/|ln|x|| неперервна, f(0) = 0, але
    (f(x) − f(0))/|x|^α не обмежена ні при якому α > 0. Тоді f/x = 1/(|x| |ln|x||) парна, і
    симетричні суми ∫_{δ<|x|<1/2} f/x = 2(ln|ln δ| − ln ln 2) → ∞: v.p. не існує."""

    def f(x):
        return math.copysign(1 / abs(math.log(abs(x))), x)

    for d in (1e-4, 1e-10):
        val = B.principal_value_sym(lambda x: f(x) / x, 0, -0.5, 0.5, d)
        exact = 2 * (math.log(abs(math.log(d))) - math.log(math.log(2)))
        assert abs(val - exact) < 1e-6
    ratios = [abs(f(math.exp(-big))) / math.exp(-big) ** 0.1 for big in (100.0, 200.0, 400.0)]
    assert ratios[0] > 1 and np.all(np.diff(ratios) > 0)  # (f(x) − f(0))/|x|^0.1 → ∞


# ── Частина 4: вправи й задачі ──────────────────────────────────────────────────────────────


def test_exercise8_sin_squared_over_x_squared():
    """Вправа 8: ∫_0^{→∞} sin²x/x² = ∫_0^{→∞} sin 2x/x = π/2 (частинами, (77))."""
    from scipy import integrate

    head = integrate.quad(lambda x: (math.sin(x) / x) ** 2 if x else 1.0, 0, 200, limit=2000)[0]
    tail_bound = 1 / 200  # ∫_200^∞ sin²x/x² ≤ ∫ 1/x²
    assert abs(head - math.pi / 2) < tail_bound
    assert abs(B.sine_integral(1e7, 2.0) - math.pi / 2) < 1e-6


def test_exercise9_pv_of_inverse_powers():
    """Вправа 9: v.p.∫_{−1}^{1} dx/xⁿ існує ⇔ n непарне (тоді = 0); для парних n ≥ 2 —
    симетричні суми 2(δ^{1−n} − 1)/(n − 1) → ∞."""
    for n in (1, 3, 5):
        assert abs(B.principal_value_sym(lambda x, n=n: x**-n, 0, -1, 1, 1e-3)) < 1e-6
    for n in (2, 4):
        v1 = B.principal_value_sym(lambda x, n=n: x**-n, 0, -1, 1, 1e-2)
        assert abs(v1 - 2 * (1e-2 ** (1 - n) - 1) / (n - 1)) < 1e-6 * abs(v1)


def test_exercise10_sin_exp_by_substitution():
    """Вправа 10: ∫_0^{→∞} sin(eˣ) dx = ∫_1^{→∞} sin t/t dt = π/2 − Si(1) (теорема 99, t = eˣ)."""
    target = math.pi / 2 - B.sine_integral(1.0)
    tr = B.truncated_integrals(
        lambda x: math.sin(math.exp(x)), 0.0, [math.log(10.0**k) for k in (2, 4)]
    )
    assert abs(tr[-1] - target) < 2e-4  # хвіст ≤ 2/10⁴ за (84)


@settings(max_examples=20, deadline=None)
@given(st.floats(0.5, 4.0), st.floats(0.0, 1.0))
def test_problem11_power_rational(q, frac):
    """Задача 11: ∫_0^{→∞} xᵖ/(1 + x^q) dx збігається ⇔ −1 < p < q − 1, і тоді
    = π/(q sin(π(p+1)/q))."""
    from scipy import integrate

    p = -1 + 0.1 + frac * (q - 0.2)
    f = lambda x: x**p / (1 + x**q)  # noqa: E731
    val = integrate.quad(f, 0, 1, limit=400)[0] + integrate.quad(f, 1, np.inf, limit=400)[0]
    assert abs(val - math.pi / (q * math.sin(math.pi * (p + 1) / q))) < 1e-6 * max(1.0, val)


def test_problem12_abel_tail_cosine():
    """Задача 12: |∫_c^{→∞} cos x/x dx| = |Ci(c)| ≤ 2/c (оцінка (84) з U(c) = 1/c, λ = 1);
    c = 2000 гарантує хвіст < 10⁻³."""
    from scipy.special import sici

    for c in (1.0, 10.0, 2000.0):
        assert abs(sici(c)[1]) <= 2 / c
    assert 2 / 2000 <= 1e-3


def test_problem13_pv_exp_over_x():
    """Задача 13: v.p.∫_{−1}^{2} eˣ/x dx = ln 2 + ∫_{−1}^{2}(eˣ − 1)/x dx = Ei(2) − Ei(−1)."""
    from scipy.special import expi

    def g(x):
        return math.expm1(x) / x if x else 1.0

    pv = B.pv_laurent(1.0, g, 0.0, -1.0, 2.0)
    assert abs(pv - (expi(2.0) - expi(-1.0))) < 1e-9
    assert abs(pv - B.pv_cauchy(math.exp, 0.0, -1.0, 2.0)) < 1e-9


def test_problem14_sokhotski_cosine():
    """Задача 14: lim_{y→0±} ∫_{−π/2}^{π} cos x/(x + iy) dx = Ci(π) − Ci(π/2) ∓ iπ."""
    from scipy.special import sici

    pv = sici(math.pi)[1] - sici(math.pi / 2)[1]
    for eps in (1, -1):
        val = B.sokhotski(math.cos, -math.pi / 2, math.pi, eps * 1e-6)
        assert abs(val - complex(pv, -eps * math.pi)) < 1e-4
