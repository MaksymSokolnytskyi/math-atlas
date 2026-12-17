"""Шварц, гл. IV §8 (с. 657–664): тензорний добуток мір Радона — розкладні функції, теорема
густини 74, теореми 73 і 75 (існування й єдиність μ ⊗ ν), перестановка порядку (IV, 8; 16),
атомарні добутки, білінійність і норма, носій A × B (теорема 76); с. 664–673: теореми Фубіні — Лебега
(77) і Фубіні — Фату (78), зауваження 2°–3°, принцип Кавальєрі (IV, 8; 35₂), наслідок 3; с. 673–682:
теорема 79, лема про A × Y, (45), кратні інтеграли, теореми 80 і 80₂."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import product_measures as P
from mathkit.core import radon as R

seeds = st.integers(0, 10**6)


def _hat2(cx, cy, r):
    """Неперервна функція з компактним носієм — «піраміда» на квадраті [cx ± r] × [cy ± r]."""
    return lambda x, y: np.maximum(0.0, 1 - np.maximum(np.abs(x - cx), np.abs(y - cy)) / r)


def _wavy(cx=0.0, cy=0.0, r=1.0, k=3.0):
    """Нерозкладна φ ∈ 𝒞¹(ℝ²) з носієм у квадраті [cx ± r] × [cy ± r]:
    (1 − ξ²)₊²(1 − η²)₊²·cos(k·x·y), ξ = (x − cx)/r, η = (y − cy)/r."""

    def phi(x, y):
        xi, eta = (x - cx) / r, (y - cy) / r
        return (
            np.maximum(0.0, 1 - xi**2) ** 2 * np.maximum(0.0, 1 - eta**2) ** 2 * np.cos(k * x * y)
        )

    return phi


def _measure(rng, lo=-2.0, hi=2.0, signed=True):
    """Випадкова міра μ = Σcᵥδ_(aᵥ) + p dx з гладкою густиною."""
    k = rng.integers(1, 4)
    pts = rng.uniform(lo, hi, k)
    cs = rng.uniform(-1, 1, k) if signed else rng.uniform(0.2, 1, k)
    a, b = rng.uniform(0.2, 1.0, 2) * (rng.choice([-1, 1], 2) if signed else 1)
    return R.Measure(tuple(zip(pts, cs, strict=True)), lambda x, a=a, b=b: a + b * np.sin(x))


# ── Розкладні функції, (IV, 8; 2) ─────────────────────────────────────────────────────


def test_decomposable_support_is_product():
    """supp(u ⊗ v) = supp u × supp v."""
    u, v = R.bump(0.0, 2.0), R.bump(1.0, 4.0)
    phi = P.tensor(u, v)
    box = P.support_box(phi, np.linspace(-1, 5, 601), np.linspace(-1, 5, 601))
    assert np.allclose(box, (0.01, 1.99, 1.01, 3.99), atol=0.02)


# ── Теорема 74: густина ───────────────────────────────────────────────────────────────


def test_thm74_tents_are_partition_of_unity():
    grid = np.linspace(-1, 2, 13)
    alphas = P.tent_partition(grid)
    xs = np.linspace(-1, 2, 999)
    assert np.allclose(sum(a(xs) for a in alphas), 1.0)
    for i, a in enumerate(alphas):
        outside = (xs < grid[max(i - 1, 0)]) | (xs > grid[min(i + 1, len(grid) - 1)])
        assert np.all(a(xs[outside]) == 0)


@settings(max_examples=25, deadline=None)
@given(seeds)
def test_thm74_density_error_bound(seed):
    """Φ = Σ αᵢ(x)βⱼ(y)φ(xᵢ, yⱼ) (IV, 8; 7) — скінченна сума розкладних функцій з носіями в
    H × K; |Φ − φ| ≤ ω(η) (IV, 8; 8), η — крок сітки."""
    rng = np.random.default_rng(seed)
    k = rng.uniform(1, 5)
    phi = _wavy(r=1.0, k=k)  # носій у H₀ × K₀ = [−1, 1]²
    for n in (9, 21, 61):
        grid = np.linspace(-1.25, 1.25, n)  # H = K = [−1.25, 1.25] — окіл H₀
        h = grid[1] - grid[0]
        big = P.partition_approx(phi, grid, grid)
        err = P.sup_error(phi, big, (-1.3, 1.3, -1.3, 1.3))
        assert err <= P.modulus_of_continuity(phi, (-1.3, 1.3, -1.3, 1.3), h) + 1e-12
        assert P.sup_error(big, lambda x, y: 0 * x, (1.26, 2, -2, 2)) == 0  # носій у H × K
    assert err < 0.05


def test_thm74_error_goes_to_zero():
    phi = _wavy(k=4.0)
    errs = []
    for n in (11, 21, 41, 81):
        grid = np.linspace(-1.2, 1.2, n)
        errs.append(P.sup_error(phi, P.partition_approx(phi, grid, grid), (-1.2, 1.2, -1.2, 1.2)))
    assert all(b < a for a, b in itertools.pairwise(errs))
    assert errs[-1] < 0.06


# ── Теореми 73, 75: існування, єдиність, (IV, 8; 5) і (16) ─────────────────────────────


@settings(max_examples=15, deadline=None)
@given(seeds)
def test_thm75_formula5_on_decomposables(seed):
    """λ(u ⊗ v) = μ(u)ν(v) (IV, 8; 5) в обох порядках інтегрування."""
    rng = np.random.default_rng(seed)
    mu, nu = _measure(rng), _measure(rng)
    a, b = sorted(rng.uniform(-2, 2, 2))
    c, d = sorted(rng.uniform(-2, 2, 2))
    if b - a < 0.3 or d - c < 0.3:
        return
    u, v = R.bump(a, b), R.bump(c, d)
    lam = P.tensor_apply(
        mu, nu, P.tensor(u, v), (a, b), (c, d), points=(a, b, c, d, (a + b) / 2, (c + d) / 2)
    )
    assert np.isclose(lam, mu(u) * nu(v), atol=1e-7)
    lam2 = P.tensor_apply(
        mu,
        nu,
        P.tensor(u, v),
        (a, b),
        (c, d),
        order="x-first",
        points=(a, b, c, d, (a + b) / 2, (c + d) / 2),
    )
    assert np.isclose(lam2, lam, atol=1e-7)


@settings(max_examples=6, deadline=None)
@given(seeds)
def test_16_order_of_integration(seed):
    """(IV, 8; 16): для φ ∈ 𝒞(X × Y) з компактним носієм порядок інтегрування не важливий —
    хоча φ не розкладна."""
    rng = np.random.default_rng(seed)
    mu, nu = _measure(rng), _measure(rng)
    cx, cy = rng.uniform(-0.5, 0.5, 2)
    phi = _wavy(cx, cy, r=1.0, k=rng.uniform(1, 4))
    bx, by = (cx - 1, cx + 1), (cy - 1, cy + 1)
    y_first = P.tensor_apply(mu, nu, phi, bx, by)
    x_first = P.tensor_apply(mu, nu, phi, bx, by, order="x-first")
    assert np.isclose(y_first, x_first, atol=1e-6)


@settings(max_examples=8, deadline=None)
@given(seeds)
def test_thm75_psi_continuous_and_bounds(seed):
    """ψ(x) = ∫φ(x, y)dν(y) неперервна, з носієм у проєкції H; |ψ| ≤ |||φ|||·‖ν‖_K (11) і
    |λ(φ)| ≤ ‖μ‖_H‖ν‖_K|||φ||| (12)."""
    rng = np.random.default_rng(seed)
    mu, nu = _measure(rng), _measure(rng)
    phi = _wavy(0.3, -0.2, r=0.9, k=2.0)  # H = [−0.6, 1.2], K = [−1.1, 0.7]
    hx, ky = (-0.6, 1.2), (-1.1, 0.7)
    norm_nu = P.total_mass_abs(nu, *ky)
    xs = np.linspace(-1.5, 2.0, 22)
    psi = np.array([P.partial_integral(nu, phi, x, ky) for x in xs])
    assert np.all(np.abs(psi) <= norm_nu + 1e-9)  # |||φ||| = 1
    assert np.all(np.abs(psi[(xs < hx[0]) | (xs > hx[1])]) < 1e-12)
    d = np.abs(np.diff(psi))
    assert (
        d.max()
        < norm_nu * P.modulus_of_continuity(phi, (-1.5, 2.0, -1.5, 1.5), xs[1] - xs[0]) + 1e-9
    )
    lam = P.tensor_apply(mu, nu, phi, hx, ky)
    assert abs(lam) <= P.total_mass_abs(mu, *hx) * norm_nu + 1e-9


def test_17_dirac_product():
    """δ_(a) ⊗ δ_(b) = δ_(a, b) (IV, 8; 17)."""
    phi = _wavy(0.2, 0.1, r=1.5, k=2.5)
    val = P.tensor_apply(R.dirac(0.4), R.dirac(-0.7), phi, (-2, 2), (-2, 2))
    assert np.isclose(val, phi(0.4, -0.7))


@settings(max_examples=40, deadline=None)
@given(seeds)
def test_18_atomic_products(seed):
    """Σcᵢδ_(aᵢ) ⊗ Σdⱼδ_(bⱼ) = Σcᵢdⱼδ_(aᵢ,bⱼ) (IV, 8; 18)."""
    rng = np.random.default_rng(seed)
    mu = R.atomic(rng.uniform(-1, 1, 4), rng.normal(size=4))
    nu = R.atomic(rng.uniform(-1, 1, 3), rng.normal(size=3))
    phi = _wavy(k=3.0, r=1.2)
    assert np.isclose(
        P.tensor_apply(mu, nu, phi, (-1.2, 1.2), (-1.2, 1.2)),
        P.apply_atoms2(P.tensor_atoms(mu, nu), phi),
    )


# ── Елементарні властивості (IV, 8; 19), (19₂) ─────────────────────────────────────────


@settings(max_examples=20, deadline=None)
@given(seeds)
def test_19_bilinear(seed):
    rng = np.random.default_rng(seed)
    m1, m2 = (R.atomic(rng.uniform(-1, 1, 3), rng.normal(size=3)) for _ in range(2))
    n1, n2 = (R.atomic(rng.uniform(-1, 1, 3), rng.normal(size=3)) for _ in range(2))
    h, k = rng.normal(size=2)
    phi = _wavy(k=2.0, r=1.2)

    def lam(mu, nu):
        return P.apply_atoms2(P.tensor_atoms(mu, nu), phi)

    lhs = lam(m1 + m2, n1 + n2)
    assert np.isclose(lhs, lam(m1, n1) + lam(m1, n2) + lam(m2, n1) + lam(m2, n2))
    assert np.isclose(lam(h * m1, k * n1), h * k * lam(m1, n1))


@settings(max_examples=20, deadline=None)
@given(seeds)
def test_positivity_and_norm(seed):
    """μ, ν ≥ 0 ⇒ μ ⊗ ν ≥ 0; ‖μ ⊗ ν‖ ≤ ‖μ‖‖ν‖ (19₂) — для атомарних мір навіть рівність."""
    rng = np.random.default_rng(seed)
    mu = R.atomic(rng.uniform(-1, 1, 4), rng.uniform(0, 1, 4))
    nu = R.atomic(rng.uniform(-1, 1, 3), rng.uniform(0, 1, 3))
    phi = _hat2(0.1, -0.1, 1.5)
    assert P.apply_atoms2(P.tensor_atoms(mu, nu), phi) >= 0
    ms = R.atomic(rng.uniform(-1, 1, 4), rng.normal(size=4))
    ns = R.atomic(rng.uniform(-1, 1, 3), rng.normal(size=3))
    prod = sum(abs(c) for _, c in P.tensor_atoms(ms, ns))
    assert np.isclose(prod, sum(abs(c) for _, c in ms.atoms) * sum(abs(c) for _, c in ns.atoms))


def test_positivity_needs_both():
    """Якщо одна з мір знакозмінна, μ ⊗ ν може бути від'ємною на φ ≥ 0."""
    mu, nu = R.dirac(0.0), R.atomic([0.0], [-1.0])
    assert P.apply_atoms2(P.tensor_atoms(mu, nu), _hat2(0, 0, 1)) < 0


# ── Теорема 76: носій ─────────────────────────────────────────────────────────────────


def test_thm76_support_atomic():
    mu = R.atomic([0.0, 1.0, 2.0], [1.0, 0.0, -2.0])  # атом у 1 з нульовою масою — не в носії
    nu = R.atomic([-1.0, 0.5], [3.0, 1.0])
    supp = {pt for pt, c in P.tensor_atoms(mu, nu) if c != 0}
    a_set, b_set = P.atomic_support(mu), P.atomic_support(nu)
    assert supp == {(a, b) for a in a_set for b in b_set}


def test_thm76_support_mixed():
    """δ_(1) ⊗ (dy на ℝ, густина 1_[0,2]·…): носій {1} × [0, 2]. Пробна функція біля точки
    носія дає μ ⊗ ν(φ) ≠ 0, а з носієм поза A × B — нуль."""
    nu = R.Measure((), lambda y: np.where((y >= 0) & (y <= 2), 1.0 + y, 0.0), kinks=(0.0, 2.0))
    mu = R.dirac(1.0)
    near = P.tensor_apply(mu, nu, _hat2(1.0, 1.5, 0.2), (0, 2), (0, 3))
    away = P.tensor_apply(mu, nu, _hat2(1.5, 1.0, 0.3), (0, 2), (0, 3))
    above = P.tensor_apply(mu, nu, _hat2(1.0, 2.5, 0.3), (0, 2), (0, 3))
    assert near > 0 and away == 0 and abs(above) < 1e-12


# ── Контрприклади й застосування ──────────────────────────────────────────────────────


def test_counterexample_order_matters_without_compact_support():
    """f = (x² − y²)/(x² + y²)² на ]0, 1]² неперервна, але не має компактного носія в
    ]0, 1]² і не інтегровна: повторні інтеграли π/4 і −π/4."""
    for x in (0.2, 0.5, 0.9):
        val = math.fsum(
            [__import__("scipy").integrate.quad(lambda y, x=x: P.fubini_counter_f(x, y), 0, 1)[0]]
        )
        assert np.isclose(val, P.fubini_counter_inner_y(x), atol=1e-7)
    a, b = P.fubini_counter_iterated()
    assert np.isclose(a, math.pi / 4) and np.isclose(b, -math.pi / 4)
    from scipy import integrate

    # ∫∫|f| на [ε, 1]² росте як log(1/ε) — f ∉ L¹
    masses = [
        integrate.dblquad(lambda y, x: abs(P.fubini_counter_f(x, y)), e, 1, e, 1)[0]
        for e in (1e-1, 1e-2, 1e-3)
    ]
    assert masses[2] - masses[1] > 1.0 and masses[1] - masses[0] > 1.0


def test_lebesgue_product_area():
    """dx ⊗ dy на пробній трапеції-«плато» → площа прямокутника [0, 2] × [0, 1]."""
    u, v = R.plateau(0.0, 2.0, 0.01), R.plateau(0.0, 1.0, 0.01)
    leb = R.lebesgue()
    val = P.tensor_apply(leb, leb, P.tensor(u, v), (0, 2), (0, 1), points=(0.01, 1.99, 0.99))
    assert np.isclose(val, (2 - 0.01) * (1 - 0.01), atol=1e-6)


def test_gaussian_product_isotropic():
    """N(0, 1) ⊗ N(0, 1) має густину e^{−(x²+y²)/2}/2π — інваріантна щодо поворотів; добуток
    лапласівських — ні (теорема Гершеля — Максвелла)."""
    assert P.isotropy_defect(P.gaussian) < 1e-15
    assert P.isotropy_defect(P.laplace) > 1e-2


def test_task_two_orders():
    """Задача 1: μ = δ_(0) + dx, ν = 2δ_(1) − δ_(−1), φ = (4 − x² − y²)₊; (μ ⊗ ν)(φ) = 3 + 4√3
    в обох порядках."""
    mu = R.Measure(((0.0, 1.0),), lambda x: 1.0)
    nu = R.atomic([1.0, -1.0], [2.0, -1.0])

    def phi(x, y):
        return np.maximum(0.0, 4 - x**2 - y**2)

    expected = 3 + 4 * math.sqrt(3)
    s3 = math.sqrt(3)
    for order in ("y-first", "x-first"):
        val = P.tensor_apply(mu, nu, phi, (-2, 2), (-2, 2), order=order, points=(-s3, s3))
        assert np.isclose(val, expected, atol=1e-7)


def test_task_riemann_grid():
    """Задача 2: добуток мір Коші — Рімана — двовимірна сума Рімана на сітці n × n; похибка → 0."""
    phi = _wavy(0.5, 0.5, r=0.5, k=2.0)
    from scipy import integrate

    exact = integrate.dblquad(lambda y, x: phi(x, y), 0, 1, 0, 1, epsabs=1e-11)[0]
    errs = []
    for n in (10, 40, 160):
        rm = R.riemann_measure(0.0, 1.0, n)
        errs.append(abs(P.apply_atoms2(P.tensor_atoms(rm, rm), phi) - exact))
    assert errs[2] < errs[1] < errs[0] and errs[2] < 1e-3


def test_task_separable_kernel_rank():
    """Задача 3: гаусове ядро exp(−(x − y)²/(2·0.3²)) на [−1, 1]² — скільки розкладних доданків
    дає відносну похибку < 10⁻³ (σ_{r+1}/σ₁)? Відповідь: 9. Для ядра |x − y| (злам) — набагато більше."""
    xs = np.linspace(-1, 1, 200)

    def gauss_k(x, y):
        return np.exp(-((x - y) ** 2) / (2 * 0.3**2))

    s = P.separable_svd(gauss_k, xs, xs)
    r = int(np.argmax(s / s[0] < 1e-3))
    assert r == 9
    approx = P.separable_rank_r(gauss_k, xs, xs, r)
    gx, gy = np.meshgrid(xs, xs, indexing="ij")
    assert np.isclose(np.linalg.norm(gauss_k(gx, gy) - approx, 2), s[r])
    s_abs = P.separable_svd(lambda x, y: np.abs(x - y), xs, xs)
    assert int(np.argmax(s_abs / s_abs[0] < 1e-3)) == 25  # повільний степеневий спад


# ══ Частина 2: Фубіні — Лебег (теорема 77), Фубіні — Фату (теорема 78), наслідки ══════


def test_thm77_integrable_both_orders():
    """f = x y e^{−(x+y)} на [0, ∞)² інтегровна; обидва повторні інтеграли = Γ(2)² = 1."""

    def f(x, y):
        return x * y * np.exp(-(x + y))

    for order in ("y-first", "x-first"):
        assert np.isclose(P.iterated(f, (0, np.inf), (0, np.inf), order), 1.0, atol=1e-8)


def test_thm77_vector_valued():
    """Банахозначна f: ℝ² → ℂ (= ℝ²): f = e^{i(x+y)}e^{−x²−y²}; покомпонентно обидва порядки
    збігаються, і інтеграл = (∫e^{ix}e^{−x²}dx)² = π e^{−1/2}."""
    for part in (np.cos, np.sin):

        def f(x, y, part=part):
            return part(x + y) * np.exp(-(x**2) - y**2)

        a = P.iterated(f, (-np.inf, np.inf), (-np.inf, np.inf))
        b = P.iterated(f, (-np.inf, np.inf), (-np.inf, np.inf), "x-first")
        assert np.isclose(a, b, atol=1e-8)
        assert np.isclose(a, np.pi * np.exp(-0.5) if part is np.cos else 0.0, atol=1e-8)


def test_remark2_polar_mass_diverges():
    """Зауваження 2°: ∫∫|f| по ε < r < 1 у першій чверті = ln(1/ε) (полярні координати), отже
    f = (x² − y²)/(x² + y²)² не інтегровна, і теорема 77 не застосовна."""
    from scipy import integrate

    for eps in (0.1, 0.01):
        num = integrate.dblquad(
            lambda r, t: abs(np.cos(2 * t)) / r, 0, np.pi / 2, eps, 1, epsabs=1e-10
        )[0]
        assert np.isclose(num, P.polar_abs_mass(eps), rtol=1e-7)


def test_remark2_discrete_double_series():
    """Те саме для лічильних мір на ℕ × ℕ: суми рядків 0, стовпців — (1, 0, …)."""
    a = P.double_series_counter(50)
    assert np.allclose(a.sum(axis=1), 0)
    cols = a.sum(axis=0)
    assert cols[0] == 1 and np.allclose(cols[1:-1], 0)  # останній стовпець обрізано
    assert a.sum(axis=1).sum() == 0 and cols[:-1].sum() == 1


def test_remark3_values_on_a_null_line_do_not_matter():
    """Зауваження 3°: зміна f на прямій x = a (міра нуль у ℝ²) не змінює подвійного інтеграла,
    хоча частинна функція f_a може стати неінтегровною."""

    def f(x, y):
        return np.exp(-(x**2) - y**2)

    a = 0.3
    base = P.iterated(f, (-6, 6), (-6, 6), "x-first")

    def g(x, y):
        return 1.0 / abs(y) if x == a else f(x, y)  # f_a(y) = 1/|y| — не інтегровна

    assert np.isclose(P.iterated(g, (-6, 6), (-6, 6), "x-first"), base)


def test_thm78_tonelli_discontinuous():
    """Теорема 78: f = e^{−x}·1_{y<x} ≥ 0 вимірна (не неперервна): обидва порядки = 1."""

    def f(x, y):
        return np.exp(-x) if y < x else 0.0

    from scipy import integrate

    # спершу за y: переріз {y < x} — відрізок [0, x], ψ(x) = x e^{−x}
    first = integrate.quad(lambda x: integrate.quad(lambda y: f(x, y), 0, x)[0], 0, np.inf)[0]
    assert np.isclose(first, 1.0)

    other = integrate.quad(lambda y: integrate.quad(lambda x: np.exp(-x), y, np.inf)[0], 0, np.inf)[
        0
    ]
    assert np.isclose(other, 1.0)


@pytest.mark.parametrize(("a", "b"), [(1.0, 2.0), (0.5, 3.0), (2.0, 7.0)])
def test_thm78_frullani(a, b):
    """Задача 5: інтеграл Фрулані ∫₀^∞(e^{−ax} − e^{−bx})/x dx = ln(b/a) — через Фубіні — Фату
    для e^{−xy} ≥ 0 на ]0, ∞[ × [a, b]."""
    direct, swapped = P.frullani(a, b)
    assert np.isclose(direct, swapped, atol=1e-8)


def test_35_2_cavalieri():
    """(IV, 8; 35₂): площа круга = ∫2√(1 − x²)dx = π; об'єм кулі = ∫π(1 − x²)dx = 4π/3;
    задача 7: тіло Штейнмеца (перетин двох циліндрів) — перерізи квадрати, об'єм 16/3."""
    assert np.isclose(P.cavalieri(lambda x: 2 * np.sqrt(1 - x * x), -1, 1), np.pi)
    assert np.isclose(P.cavalieri(lambda x: np.pi * (1 - x * x), -1, 1), 4 * np.pi / 3)
    assert np.isclose(P.cavalieri(lambda x: 4 * (1 - x * x), -1, 1), 16 / 3)


def test_cor3_graph_is_null():
    """Наслідок 3: графік неперервної функції має (dx ⊗ dy)-міру 0 — перерізи x = const —
    точки. Покриття n прямокутниками має площу ≤ 2π·ω(2π/n) → 0."""
    areas = [P.graph_cover_area(np.sin, 0, 2 * np.pi, n) for n in (10, 100, 1000)]
    assert areas[0] > areas[1] > areas[2] and areas[2] < 0.05


def test_task_change_order_region():
    """Задача 4: ∫₀¹dx∫_{x²}^{√x} xy dy = ∫₀¹dy∫_{y²}^{√y} xy dx = 1/12."""
    from scipy import integrate

    a = integrate.dblquad(lambda y, x: x * y, 0, 1, lambda x: x * x, lambda x: np.sqrt(x))[0]
    b = integrate.dblquad(lambda x, y: x * y, 0, 1, lambda y: y * y, lambda y: np.sqrt(y))[0]
    assert np.isclose(a, 1 / 12) and np.isclose(b, 1 / 12)


def test_task_gaussian_by_tonelli():
    """Задача 6: (∫₀^∞e^{−x²}dx)² = π/4 без полярних координат (трюк Лапласа)."""
    sq, swapped = P.laplace_gaussian_trick()
    assert np.isclose(sq, np.pi / 4) and np.isclose(swapped, np.pi / 4)


@pytest.mark.parametrize(("lam", "mu"), [(1.0, 1.0), (2.0, 0.5), (0.3, 3.0)])
def test_task_exponential_race(lam, mu):
    """Задача 8: X ~ Exp(λ), Y ~ Exp(μ) незалежні: P(X < Y) = ∫∫_{x<y} λe^{−λx}μe^{−μy} =
    λ/(λ + μ)."""

    def dens(x, y):
        return lam * np.exp(-lam * x) * mu * np.exp(-mu * y) if x < y else 0.0

    from scipy import integrate

    val = integrate.quad(lambda x: integrate.quad(lambda y: dens(x, y), x, np.inf)[0], 0, np.inf)[0]
    assert np.isclose(val, lam / (lam + mu))


# ══ Частина 3: теорема 79, кратні інтеграли, теореми 80 і 80₂ ══════════════════════════


def test_thm79_37_product_of_integrable():
    """(IV, 8; 37): ∫∫f(x)g(y) = (∫f)(∫g) для інтегровних f, g без компактних носіїв —
    з (IV, 8; 4) це не випливає."""
    double, single = P.product_integral(
        lambda x: np.exp(-abs(x)), lambda y: 1 / (1 + y * y), (-40, 40), (-200, 200)
    )
    assert np.isclose(double, single, rtol=1e-6)
    assert np.isclose(single, 2 * 2 * np.arctan(200) * (1 - np.exp(-40)), rtol=1e-8)


def test_thm79_36_bilinear_matrix_product():
    """(IV, 8; 36) для B = множення матриць: ∫∫A(x)C(y) = (∫A)(∫C)."""
    from scipy import integrate

    def amat(x):
        return np.array([[np.exp(-x), x * np.exp(-x)], [0.0, np.exp(-2 * x)]])

    def cmat(y):
        return np.array([[1.0, y], [y * y, 1.0]]) * np.exp(-y)

    ia = np.array(
        [
            [integrate.quad(lambda x, i=i, j=j: amat(x)[i, j], 0, np.inf)[0] for j in range(2)]
            for i in range(2)
        ]
    )
    ic = np.array(
        [
            [integrate.quad(lambda y, i=i, j=j: cmat(y)[i, j], 0, np.inf)[0] for j in range(2)]
            for i in range(2)
        ]
    )
    entry = integrate.dblquad(lambda y, x: (amat(x) @ cmat(y))[0, 1], 0, 30, 0, 30)[0]
    assert np.isclose(entry, (ia @ ic)[0, 1], rtol=1e-6)


def test_thm79_converse_needs_nonnull_factor():
    """Обернене: fg інтегровна і жодна з f, g не нуль майже всюди ⇒ f і g інтегровні.
    Виноска: при g = 0 функція f(x)g(y) = 0 інтегровна для будь-якої f (навіть f = 1 на ℝ)."""
    from scipy import integrate

    # f = 1/(1 + x²), g = e^{−|y|}: fg інтегровна, і ∫f, ∫g скінченні
    f_int = integrate.quad(lambda x: 1 / (1 + x * x), -np.inf, np.inf)[0]
    assert np.isclose(f_int, np.pi)
    # f = 1 не інтегровна на ℝ, але 1·0 = 0 інтегровна
    assert integrate.quad(lambda x: 1.0 * 0.0, -1e6, 1e6)[0] == 0.0


def test_lemma_null_times_infinite():
    """Лема с. 674: μ(A) = 0 ⇒ (μ ⊗ ν)(A × Y) = 0, навіть якщо ν(Y) = ∞: пряма {0} × ℝ
    покривається смугами сумарної площі < ε."""
    for eps in (1.0, 1e-3, 1e-9):
        assert P.null_strip_cover(eps, 60) < eps


def test_cor1_45_rectangles():
    """(IV, 8; 45): (μ ⊗ ν)(A × B) = μ(A)ν(B), 0·∞ = 0."""
    assert P.rectangle_measure(2.0, 3.5) == 7.0
    assert P.rectangle_measure(0.0, np.inf) == 0.0
    assert P.rectangle_measure(np.inf, 2.0) == np.inf


def test_cor2_density_products():
    """Наслідок 2: (p ⊗ q)(μ ⊗ ν) = pμ ⊗ qν — перевірка на нерозкладній φ, μ = dx + δ₀, ν = dy."""
    from scipy import integrate

    def p(x):
        return 1 + x * x

    def q(y):
        return np.cos(y)

    def phi(x, y):
        return max(0.0, 1 - x * x - y * y) * (1 + x * y)

    # ліва частина: ∫∫p(x)q(y)φ d(μ ⊗ ν) = ∫∫ p q φ dx dy + ∫ p(0) q(y) φ(0, y) dy
    lhs = integrate.dblquad(lambda y, x: p(x) * q(y) * phi(x, y), -1, 1, -1, 1, epsabs=1e-10)[0]
    lhs += integrate.quad(lambda y: p(0) * q(y) * phi(0, y), -1, 1)[0]

    # права: повторний інтеграл за pμ (спершу за y з густиною q)
    def inner(x):
        return integrate.quad(lambda y: q(y) * phi(x, y), -1, 1)[0]

    rhs = integrate.quad(lambda x: p(x) * inner(x), -1, 1)[0] + p(0) * inner(0)
    assert np.isclose(lhs, rhs, atol=1e-8)


def test_48_50_triple_orders():
    """(IV, 8; 48)–(50): три порядки повторного інтегрування збігаються (f = xy²e^{z})."""
    res = P.triple_orders(lambda x, y, z: x * y * y * np.exp(z), ((0, 1), (0, 2), (0, 1)))
    exact = 0.5 * (8 / 3) * (np.e - 1)
    assert all(np.isclose(v, exact) for v in res.values())


@pytest.mark.parametrize(("r", "h"), [(1.0, 2.0), (0.5, 3.0)])
def test_51_54_cone_volume_two_ways(r, h):
    """Задача 9: об'єм конуса радіуса r, висоти h — шарами S(z) = π r²(1 − z/h)² і «стовпчиками»
    l(x, y) = h(1 − ρ/r); обидва = πr²h/3."""
    v1 = P.volume_by_slices(lambda z: np.pi * r * r * (1 - z / h) ** 2, 0, h)
    v2 = P.volume_by_sticks(lambda x, y: h * max(0.0, 1 - np.hypot(x, y) / r), (-r, r), (-r, r))
    assert np.isclose(v1, np.pi * r * r * h / 3)
    assert np.isclose(v2, np.pi * r * r * h / 3, rtol=1e-5)


def test_thm80_narrow_convergence_of_products():
    """Теорема 80: ρₙ → dx на [0, 1] (суми Рімана), νₙ = N(½, 1/n²) → δ_{½} ⇒
    ρₙ ⊗ νₙ → dx ⊗ δ_{½}: (ρₙ ⊗ νₙ)(φ) → ∫₀¹φ(x, ½)dx."""
    from scipy import integrate

    def phi(x, y):
        return np.exp(-((x - 0.3) ** 2)) * np.cos(2 * y) * max(0.0, 1 - (y - 0.5) ** 2)

    target = integrate.quad(lambda x: phi(x, 0.5), 0, 1)[0]
    errs = []
    for n in (2, 8, 256):
        xs = np.arange(n) / n
        val = 0.0
        for x in xs:
            val += (
                integrate.quad(
                    lambda y, x=x, n=n: (
                        phi(x, y) * n * np.exp(-(((y - 0.5) * n) ** 2) / 2) / np.sqrt(2 * np.pi)
                    ),
                    -0.5,
                    1.5,
                    points=[0.5],
                )[0]
                / n
            )
        errs.append(abs(val - target))
    # похибка — сума двох: суми Рімана O(1/n) і згладжування O(1/n²), різних знаків
    assert errs[0] > errs[1] > errs[2] and errs[2] < 5e-4


def test_cor80_landau_products_to_dirac():
    """Наслідок теореми 80: Pₙ(x)Pₙ(y)dx dy → δ₀ в ℝ²."""
    from mathkit.core.narrow_convergence import landau_poly

    ts = np.linspace(-1, 1, 801)
    h = ts[1] - ts[0]
    gx, gy = np.meshgrid(ts, ts, indexing="ij")
    phi = np.clip(1 - gx**2 - gy**2, 0, None) * (2 + np.sin(3 * gx + gy))  # φ(0) = 2
    errs = []
    for n in (8, 32, 128):
        e = n**0.25
        w = landau_poly(ts, n, e)
        errs.append(abs(w @ phi @ w * h * h - 2.0))
    assert errs[0] > errs[1] > errs[2]


def test_thm80_2_weierstrass_is_polynomial_and_converges():
    """Теорема 80₂, (IV, 8; 55)–(56): Q = g ∗ (Pₙ ⊗ Pₙ) — многочлен (коефіцієнти з (56) дають ту
    саму функцію, що й пряма згортка), і max_K |Q − g| спадає зі зростанням n."""
    ts = np.linspace(-1, 1, 401)
    gx, gy = np.meshgrid(ts, ts, indexing="ij")
    g = np.clip(1 - 4 * (gx**2 + gy**2), 0, None) * np.cos(3 * gx)  # носій — круг радіуса ½
    k = np.linspace(-0.4, 0.4, 9)  # компакт K
    errs = []
    for n in (6, 12, 24):
        e = n**0.25
        d = P.weierstrass_2d(g, ts, n, e)
        assert d.shape == (2 * n + 1, 2 * n + 1)
        for x, y in ((0.1, -0.2), (0.3, 0.25)):
            assert np.isclose(
                P.poly2_eval(d, x, y), P.convolve_2d_direct(g, ts, n, e, x, y), atol=1e-9
            )
        kx, ky = np.meshgrid(k, k, indexing="ij")
        exact = np.clip(1 - 4 * (kx**2 + ky**2), 0, None) * np.cos(3 * kx)
        errs.append(np.abs(P.poly2_eval(d, kx, ky) - exact).max())
    assert errs[0] > errs[1] > errs[2]
