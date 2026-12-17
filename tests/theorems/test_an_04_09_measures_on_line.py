"""Теореми Шварца IV §9 (с. 682–706) як тести: символ ∫ₐᵇ dμ і співвідношення Шаля (теорема 81),
невизначені інтеграли (82–83, наслідки 1–2), повна варіація (IV, 9; 6), ліпшицеві функції,
(IV, 9; 6₂), теореми 83₂, 84, 84₂, 85, 86, формула (IV, 9; 22); частина 2 — теореми 87, 88,
наслідок про ліпшицеві функції, довжина шляху, натуральна параметризація, теорема 88₂;
контрприклади на умови."""

from __future__ import annotations

import itertools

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
