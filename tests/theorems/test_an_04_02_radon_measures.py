"""Шварц, гл. IV §2 (частина 1) — міри Радона: означення, приклади, норми (IV, 2; 7), (16), (19),
локально компактний випадок, дійсні й комплексні норми, векторні міри, фізичні міри.

Висновки — hypothesis; умови — контрприклади: атом на межі компакта, нелокально скінченна сума,
векторна міра з нерівністю замість рівності, слабка збіжність без збіжності за нормою.
"""

from __future__ import annotations

import itertools
import math

import numpy as np
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import radon as R

finite = st.floats(-3, 3, allow_nan=False, allow_infinity=False)
# без денормалізованих чисел: для маси 10⁻³¹³ одиничний напрям c̄/|c| уже не порахувати
coef = st.complex_numbers(
    max_magnitude=3, allow_nan=False, allow_infinity=False, allow_subnormal=False
)
FAST = settings(max_examples=20, deadline=None)


# ── (IV, 2; 1)–(4): лінійність і неперервність ──────────────────────────────


@FAST
@given(st.lists(st.tuples(st.floats(0.05, 0.95), coef), min_size=1, max_size=4), coef, coef)
def test_linearity(atoms, k1, k2):
    mu = R.Measure(tuple(atoms)) + R.lebesgue(lambda x: math.cos(3 * x))
    f, g = R.bump(0.0, 1.0), R.plateau(0.1, 0.9, 0.2)
    lin = R.TestFn(f.xs, tuple(k1 * v for v in f.vals))
    # μ(k₁φ) = k₁μ(φ), μ(φ + ψ) = μ(φ) + μ(ψ) — на спільних вузлах
    assert np.isclose(mu(lin), k1 * mu(f), atol=1e-9)
    xs = sorted(set(f.xs) | set(g.xs))
    s = R.TestFn(tuple(xs), tuple(f(x) + k2 * g(x) for x in xs))
    assert np.isclose(mu(s), mu(f) + k2 * mu(g), atol=1e-9)


@FAST
@given(st.lists(st.tuples(st.floats(0.05, 0.95), coef), min_size=1, max_size=4), st.floats(0.1, 3))
def test_norm_inequality_2(atoms, h):
    """|μ(φ)| ≤ ‖μ‖_K |||φ||| (IV, 2; 2), (18)."""
    mu = R.Measure(tuple(atoms)) + R.lebesgue(lambda x: math.sin(5 * x))
    phi = R.bump(0.0, 1.0, h)
    assert abs(mu(phi)) <= R.norm_formula(mu, 0, 1) * phi.sup_norm() + 1e-9


def test_dirac():
    phi = R.bump(-1, 3, 2.0)
    assert R.dirac(1.0)(phi) == phi(1.0) == 2.0
    assert R.dirac(-2.0)(phi) == 0.0  # поза носієм φ


# ── (IV, 2; 7): норма атомарної міри ─────────────────────────────────────────


@FAST
@given(
    st.lists(
        st.tuples(st.floats(0.02, 0.98), coef),
        min_size=1,
        max_size=6,
        unique_by=lambda t: round(t[0], 3),
    )
)
def test_atomic_norm_eq7(atoms):
    assume(all(abs(c) > 1e-6 for _, c in atoms))
    mu = R.Measure(tuple(atoms))
    w = R.norm_witness(mu, 0.0, 1.0, n=1)
    assert w.sup_norm() <= 1 + 1e-12 and w.in_ck(0, 1)
    # свідок дає рівно Σ|cᵥ|, а більше не дає жодна φ з |φ| ≤ 1
    assert np.isclose(abs(mu(w)), R.atomic_norm_complex([c for _, c in atoms]))


def test_atomic_norm_needs_distinct_points():
    # (7) вимагає різних aᵥ: δ_a − δ_a = 0, а Σ|cᵥ| = 2
    mu = R.dirac(0.5, 1.0) + R.dirac(0.5, -1.0)
    assert mu(R.bump(0, 1)) == 0.0
    assert R.atomic_norm_complex([1, -1]) == 2


def test_series_of_masses_normally_convergent():
    # Σ 2⁻ⁿ δ_(1/n): ряд у 𝒞′ нормально збіжний (‖cδ_a‖ = |c|), і μ(φ) = Σ cₙ φ(aₙ) (IV, 2; 11)
    pts = [1 / n for n in range(1, 60)]
    cs = [2.0**-n for n in range(1, 60)]
    mu = R.atomic(pts, cs)
    phi = R.bump(0.0, 2.0)
    assert np.isclose(mu(phi), sum(c * phi(a) for a, c in zip(pts, cs, strict=True)))
    assert np.isclose(R.atomic_norm_complex(cs), 1 - 2.0**-59)


# ── приклад 2 і (IV, 2; 16): густина й сума ──────────────────────────────────


def test_lebesgue_norm_b_minus_a():
    for a, b in ((0.0, 1.0), (-2.0, 3.0)):
        L = R.lebesgue()
        w = R.norm_witness(L, a, b, n=50, shrink=0.001)
        assert w.in_ck(a, b)
        # ‖dx‖_[a,b] = b − a, але в 𝒞_[a,b](ℝ) супремум не досягається: φ(a) = φ(b) = 0
        assert (b - a) - 0.01 < L(w) < b - a


@FAST
@given(
    st.lists(
        st.tuples(st.floats(0.05, 0.95), coef), max_size=3, unique_by=lambda t: round(t[0], 2)
    ),
    st.integers(1, 6),
)
def test_norm_eq16(atoms, freq):
    mu = R.Measure(tuple(atoms)) + R.lebesgue(lambda x: math.sin(freq * x) + 0.3j * math.cos(2 * x))
    w = R.norm_witness(mu, 0.0, 1.0, n=120, shrink=0.002)
    assert w.sup_norm() <= 1 + 1e-12
    assert abs(abs(mu(w)) - R.norm_formula(mu, 0, 1)) < 0.03


def test_density_changed_at_finitely_many_points():
    p = lambda x: x**2  # noqa: E731
    q = lambda x: 5.0 if x in (0.25, 0.5) else x**2  # noqa: E731
    phi = R.bump(0.0, 1.0)
    assert np.isclose(R.lebesgue(p)(phi), R.lebesgue(q)(phi))


def test_example3_box_volume():
    # dx₁dx₂ на [0, 2] × [0, 3]: норма = об'єм 6 (φ ≡ 1 на компактному X)
    from scipy import integrate

    vol = integrate.dblquad(lambda y, x: 1.0, 0, 2, 0, 3)[0]
    assert np.isclose(vol, 6.0)


# ── локально компактний X: 𝒞_K(X), локальні норми ───────────────────────────


def test_atom_on_boundary_is_invisible():
    # δ_0 і K = [0, 1]: будь-яка φ ∈ 𝒞_[0,1](ℝ) має φ(0) = 0, тож ‖δ_0‖_[0,1] = 0 (с. 448)
    mu = R.dirac(0.0, 1.0)
    for d in (0.5, 0.1, 0.01):
        phi = R.plateau(0.0, 1.0, d)
        assert phi.in_ck(0, 1) and mu(phi) == 0.0
    assert R.norm_formula(mu, 0, 1, interior=True) == 0
    assert R.norm_formula(mu, 0, 1, interior=False) == 1  # «наївна» оцінка з с. 448 — груба
    # а для 𝒞([0, 1]) (функції на самому компакті) норма δ_0 дорівнює 1: φ ≡ 1
    assert R.dirac(0.0)(R.TestFn((0.0, 1.0), (1.0, 1.0))) == 1.0


def test_local_norms_grow_but_finite():
    # p = e^{x²}: міра Радона на ℝ (кожна ‖μ‖_K скінченна), але ‖μ‖ = sup_K = +∞ (IV, 2; 19)
    mu = R.lebesgue(lambda x: math.exp(x * x))
    norms = [R.norm_formula(mu, -r, r) for r in (1, 2, 3, 4)]
    assert all(np.isfinite(norms)) and all(b > 10 * a for a, b in itertools.pairwise(norms))


def test_locally_finite_depends_on_space():
    # Σ_{n≥1} δ_(1/n): на X = ]0, ∞[ локально скінченна (у компакт [ε, 1] — скінченно атомів),
    # на X = ℝ — ні: компакт [0, 1] містить усі 1/n, Σ 1 = ∞
    pts = [1 / n for n in range(1, 10001)]
    for eps in (0.1, 0.01, 0.001):
        assert sum(1 for p in pts if p >= eps) == math.floor(1 / eps)
    assert sum(1 for p in pts if 0 <= p <= 1) == len(pts)


def test_dirac_comb_radon():
    # Ш = Σ_{n∈ℤ} δ_n: ‖Ш‖_[−N, N] = 2N − 1 (атоми у внутрішності), ‖Ш‖ = ∞
    for n in (1, 3, 10):
        atoms = tuple((float(k), 1.0) for k in range(-n - 2, n + 3))
        assert R.norm_formula(R.Measure(atoms), -n, n) == 2 * n - 1


# ── дійсні й комплексні норми (виноска с. 451–452) ─────────────────────────


def test_complex_vs_real_norm():
    # μ = δ_a + i δ_b: на комплексних φ норма 2, на дійсних — √2
    assert R.atomic_norm_complex([1, 1j]) == 2
    assert np.isclose(R.atomic_norm_real([1, 1j]), math.sqrt(2))


@given(st.lists(coef, min_size=1, max_size=6))
def test_real_norm_between(cs):
    re, cx = R.atomic_norm_real(cs), R.atomic_norm_complex(cs)
    assert re <= cx + 1e-9
    # для дійсних коефіцієнтів норми збігаються
    rs = [c.real for c in cs]
    assert np.isclose(R.atomic_norm_real(rs), R.atomic_norm_complex(rs))
    # вправа 3: ‖μ_ℝ‖ ≥ (2/π)‖μ‖ — усереднення |Re(c e^{−iθ})| по θ дає (2/π)|c|
    assert re >= 2 / math.pi * cx - 1e-9


def test_real_norm_constant_2_over_pi_sharp():
    # cᵥ = e^{2πiν/m}: ‖μ‖ = m, а ‖μ_ℝ‖/m → 2/π
    m = 16
    cs = [complex(math.cos(2 * math.pi * k / m), math.sin(2 * math.pi * k / m)) for k in range(m)]
    ratio = R.atomic_norm_real(cs) / R.atomic_norm_complex(cs)
    assert 2 / math.pi - 1e-9 <= ratio < 2 / math.pi + 0.01


# ── векторні міри ────────────────────────────────────────────────────────────


def test_vector_measure_inequality_can_be_strict():
    # p⃗(x) = (cos x, sin x) на [0, 2π]: ∫‖p⃗‖ = 2π, а sup_φ ‖∫ φ p⃗‖ = 4 (на дійсних φ)
    p = lambda x: np.array([math.cos(x), math.sin(x)])  # noqa: E731
    tv = R.vector_total_variation(p, 0, 2 * math.pi)
    sv = R.vector_semivariation_2d(p, 0, 2 * math.pi, n_dirs=180)
    assert np.isclose(tv, 2 * math.pi) and np.isclose(sv, 4.0, atol=1e-3)
    # свідок: φ = sgn cos — дає ‖μ⃗(φ)‖ ≈ 4
    phi = R.TestFn(
        (
            0,
            1e-4,
            math.pi / 2 - 1e-4,
            math.pi / 2 + 1e-4,
            3 * math.pi / 2 - 1e-4,
            3 * math.pi / 2 + 1e-4,
            2 * math.pi - 1e-4,
            2 * math.pi,
        ),
        (0, 1, 1, -1, -1, 1, 1, 0),
    )
    assert np.isclose(np.linalg.norm(R.vector_density_apply(p, phi)), 4.0, atol=1e-2)


def test_vector_measure_scalar_direction_equality():
    # якщо p⃗ = p·e (сталий напрямок), то ‖p⃗ dx‖ = ∫|p|: зводиться до скалярного (16)
    p = lambda x: math.sin(3 * x) * np.array([0.6, 0.8])  # noqa: E731
    assert np.isclose(
        R.vector_semivariation_2d(p, 0, 2, n_dirs=360), R.vector_total_variation(p, 0, 2), rtol=1e-3
    )


# ── слабка збіжність ≠ збіжність за нормою (місток до §04.07) ────────────────


def test_riemann_sums_converge_weakly_not_in_norm():
    phi = R.TestFn((0.0, 2**-0.5, 1.0), (0.0, 1.0, 0.0))  # злам не у вузлі сітки
    exact = R.lebesgue()(phi)
    errs = [abs(R.riemann_measure(0, 1, n)(phi) - exact) for n in (10, 100, 1000)]
    assert errs[0] > errs[1] > errs[2] and errs[2] < 1e-4
    # але ‖μₙ − dx‖_K ≥ … : атоми й густина не гасять одне одного, (16) дає Σ|cᵥ| + ∫|p| = 2
    for n in (10, 40):
        diff = R.riemann_measure(0, 1, n) - R.lebesgue()
        assert np.isclose(R.norm_formula(diff, -0.01, 1.01), 2.02)
        w = R.norm_witness(diff, -0.01, 1.01, n=4 * n, shrink=0.001)
        assert abs(diff(w)) > 1.9


def test_mean_value_formula_40():
    # (IV, 1; 40): 𝔐(f; [a, b]) = lim 1/(n+1) Σ_{k=0}^{n} f(a + k(b−a)/n)
    f, a, b = math.exp, 0.0, 1.0
    for n in (10, 100, 1000):
        m = sum(f(a + k * (b - a) / n) for k in range(n + 1)) / (n + 1)
        assert abs(m - (math.e - 1)) < 2 / n


# ── механіка й фізика (с. 450) ──────────────────────────────────────────────


def test_ring_mass_centre_potential():
    g, dg = R.circle(2.0, (1.0, -1.0))
    ring = R.CurveMeasure(g, dg, lambda x: 0.5, 0, 2 * math.pi)
    assert np.isclose(ring.mass(), 0.5 * 4 * math.pi)
    assert np.allclose(ring.centre(), [1.0, -1.0])
    # логарифмічний потенціал однорідного кола: стала всередині, = M ln(1/R); ззовні = M ln(1/|y−c|)
    m = ring.mass()
    for y in ((1.0, -1.0), (1.5, -0.5), (0.0, -1.2)):
        assert np.isclose(R.log_potential(ring, y), -m * math.log(2.0), atol=1e-6)
    for y in ((5.0, 2.0), (-3.0, -1.0)):
        assert np.isclose(
            R.log_potential(ring, y), -m * math.log(math.dist(y, (1.0, -1.0))), atol=1e-6
        )


def test_point_masses_plus_line_density():
    g, dg = R.circle(1.0)
    mu = R.CurveMeasure(g, dg, lambda x: 1.0 + x[0], 0, 2 * math.pi, atoms=(((0.0, 0.0), 2.0),))
    # маса: 2 + ∫(1 + cos t) dt = 2 + 2π; центр мас зсунутий до x > 0 густиною
    assert np.isclose(mu.mass(), 2 + 2 * math.pi)
    c = mu.centre()
    assert c[0] > 0 and np.isclose(c[1], 0, atol=1e-9)
    assert np.isclose(c[0], math.pi / (2 + 2 * math.pi))


# ── означення на локально компактному X: чому не sup-норма на 𝒞(ℝ) ───────────


def test_dx_not_continuous_in_sup_norm_on_c_r():
    # φₙ = (1/n)·трапеція ширини n²: |||φₙ||| = 1/n → 0, але ∫φₙ ≈ n → ∞.
    # Тому dx не є неперервною формою на (𝒞(ℝ), sup) — лише на кожному 𝒞_K(ℝ)
    L = R.lebesgue()
    for n in (1, 4, 16):
        phi = R.plateau(0.0, float(n * n), 0.5, 1.0 / n)
        assert np.isclose(phi.sup_norm(), 1 / n)
        assert np.isclose(L(phi), (n * n - 0.5) / n)


def test_c_r_sup_norm_not_complete():
    # φₙ = e^{−x²}·(обрізка на [−n, n]) — фундаментальна в sup-нормі, а границя e^{−x²} ∉ 𝒞(ℝ)
    xs = np.linspace(-12, 12, 4801)

    def phi(n):
        return np.exp(-(xs**2)) * np.clip(n + 1 - np.abs(xs), 0, 1)

    gaps = [np.max(np.abs(phi(n) - phi(n + 1))) for n in (1, 2, 3, 4)]
    assert all(b < a for a, b in itertools.pairwise(gaps)) and gaps[-1] < 1e-6
    assert np.all(np.exp(-(xs**2)) > 0)  # границя ніде не 0: носій — уся ℝ


# ── задачі ──────────────────────────────────────────────────────────────────


def test_task2_wasserstein_vs_total_variation():
    # μₙ = Σ (1/n) δ_(k/n): sup по 1-ліпшицевих φ |μₙ(φ) − ∫φ| = 1/(2n), а по |φ| ≤ 1 — ≈ 2
    for n in (4, 10, 25):
        mu = R.riemann_measure(0, 1, n)
        # свідок для W₁: «пилка» φ(x) = −(x − k/n) на кожній клітинці; 1-ліпшицева, крім стрибків,
        # тож беремо неперервний варіант: φ(x) = dist(x, сітка зліва) обрізаний — значення в атомах 0
        xs, vs = [], []
        for k in range(n):
            xs += [k / n, (k + 1) / n - 1e-9]
            vs += [0.0, 1.0 / n - 1e-9]
        phi = R.TestFn(tuple(xs), tuple(vs))
        gap = abs(mu(phi) - R.lebesgue()(phi))
        assert np.isclose(gap, 1 / (2 * n), rtol=1e-4)
        # оцінка зверху: на клітинці |φ(x) − φ(k/n)| ≤ x − k/n, середнє 1/(2n)
        assert gap <= 1 / (2 * n) + 1e-9


def test_task3_beam_reactions():
    # балка [0, L] на двох опорах; навантаження μ = q dx + P δ_(a) (вниз, Н); реакції R_A, R_B:
    # R_A + R_B = μ(1),  L·R_B = μ(x)  (рівновага сил і моментів відносно 0)
    L, P, a = 6.0, 10.0, 4.0
    q = lambda x: 2.0 + 0.5 * x  # noqa: E731
    from scipy import integrate

    total = integrate.quad(q, 0, L)[0] + P
    moment = integrate.quad(lambda x: x * q(x), 0, L)[0] + P * a
    rb = moment / L
    ra = total - rb
    assert np.isclose(total, 12 + 9 + 10)
    assert np.isclose(moment, 36 + 36 + 40)
    assert np.isclose(rb, 112 / 6) and np.isclose(ra, 31 - 112 / 6)
