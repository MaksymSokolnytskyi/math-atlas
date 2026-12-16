"""Шварц, гл. III §7: теореми 20A, 20 (Тейлор з залишком), 21 і 21₂ (єдиність розкладу, лема
поляризації), контрприклад x^{m+1} sin(1/x^{m+1}), 21₃ (Фаа ді Бруно), 21₄ (мультиіндекси,
γ_p = k!/p!), 22 (поліноми), 23 (Ферма), 24 (достатні умови) і шість випадків для двох змінних."""

from __future__ import annotations

from math import comb, factorial

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import derivatives as D
from mathkit.core import taylor as T

# ── Теореми 20A, 20, 21 ──────────────────────────────────────────────────────────


def _f(p):
    return np.exp(p[0]) * np.sin(p[1])


def _tensors(p):
    """f, f', f'', f''' для f = eˣ sin y — точні тензори."""
    ex, s, c = np.exp(p[0]), np.sin(p[1]), np.cos(p[1])
    t0 = np.array(ex * s)
    t1 = ex * np.array([s, c])
    t2 = ex * np.array([[s, c], [c, -s]])
    t3 = np.zeros((2, 2, 2))
    for i in range(2):
        for j in range(2):
            for k in range(2):
                ny = [i, j, k].count(1)  # кількість диференціювань по y
                t3[i, j, k] = ex * [s, c, -s, -c][ny % 4]
    return [t0, t1, t2, t3]


@settings(max_examples=30, deadline=None)
@given(st.floats(-0.5, 0.5), st.floats(-0.5, 0.5))
def test_theorem20_remainder_bound(h1, h2):
    """(III, 7; 2): ‖f(x+h) − Σ_{k≤2} f^{(k)}(x)h^k/k!‖ ≤ M‖h‖³/3!, M = sup ‖f'''‖ на відрізку."""
    x, h = np.array([0.2, 0.4]), np.array([h1, h2])
    approx = T.taylor_poly(_tensors(x)[:3], h)
    ts = np.linspace(0, 1, 41)
    # операторна норма симетричної 3-форми ≤ сума модулів коефіцієнтів (груба, але чесна оцінка)
    big_m = max(np.abs(_tensors(x + t * h)[3]).sum() for t in ts)
    assert abs(_f(x + h) - approx) <= T.lagrange_bound(big_m, np.linalg.norm(h), 2) + 1e-12


def test_theorem20a_theta():
    """(III, 7; 1₂): для дійсної f є θ ∈ ]0, 1[ із залишком f^{(m+1)}(x+θh)h^{m+1}/(m+1)!."""
    x, h = np.array([0.1, 0.3]), np.array([0.5, -0.4])
    rem = _f(x + h) - T.taylor_poly(_tensors(x)[:2], h)  # m = 1
    ts = np.linspace(0, 1, 2001)[1:-1]
    vals = np.array([D.multilinear_eval(_tensors(x + t * h)[2], h, h) / 2 for t in ts]) - rem
    assert np.any(np.sign(vals[:-1]) != np.sign(vals[1:]))


def test_theorem21_little_o():
    """(III, 7; 10): залишок порядку m — це o(‖h‖^m)."""
    x, d = np.array([0.3, -0.2]), np.array([0.6, 0.8])
    ratios = []
    for r in [1e-1, 1e-2, 1e-3]:
        h = r * d
        ratios.append(abs(_f(x + h) - T.taylor_poly(_tensors(x)[:3], h)) / r**2)
    assert ratios[0] > ratios[1] > ratios[2]


# ── Теорема 21₂ і лема ───────────────────────────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10_000), st.integers(2, 4))
def test_polarization_lemma(seed, k):
    """Лема: симетрична k-лінійна A відновлюється з діагоналі X ↦ AX^k (поляризація)."""
    rng = np.random.default_rng(seed)
    a = D.symmetrize(rng.normal(size=(3,) * k))
    vs = rng.normal(size=(k, 3))

    def diag(x):
        return float(D.multilinear_eval(a, *([x] * k)))

    assert T.polarize(diag, vs) == pytest.approx(float(D.multilinear_eval(a, *vs)), abs=1e-9)


def test_polarization_k2_identity():
    """k = 2: A(X+Y, X+Y) − A(X, X) − A(Y, Y) = 2A(X, Y) (у скані — 4A, див. verify)."""
    a = np.array([[2.0, 0.5], [0.5, -1.0]])
    x, y = np.array([1.0, 2.0]), np.array([-0.5, 3.0])
    q = lambda v: v @ a @ v  # noqa: E731
    assert q(x + y) - q(x) - q(y) == pytest.approx(2 * x @ a @ y)
    assert q(x + y) - q(x - y) == pytest.approx(4 * x @ a @ y)


def test_expansion_without_second_derivative():
    """Зауваження до 21₂: x² sin(1/x²) має розклад f(h) = 0 + 0·h + o(h), але f' розривна в 0."""
    h = np.array([1e-2, 1e-3, 1e-4])
    assert np.all(np.abs(T.wild_example(h, 1)) <= h**2)
    xs = 1 / np.sqrt(2 * np.pi * np.arange(1000, 1003))  # cos(1/x²) = 1
    assert np.all(np.abs(T.wild_derivative(xs, 1)) > 100)


# ── Теореми 21₃, 21₄ ─────────────────────────────────────────────────────────────


def test_faa_di_bruno_exp_sin():
    """(III, 7; 13₃): (e^{sin x})^{(m)} у 0 — порівняння з відомими значеннями 1, 1, 0, −3, −8, −3."""
    f_d = [0.0, 1.0, 0.0, -1.0, 0.0, 1.0, 0.0]  # sin^{(p)}(0)
    g_d = [1.0] * 7  # exp^{(q)}(0) = 1
    expected = [1, 1, 0, -3, -8, -3]
    got = [round(T.faa_di_bruno(f_d, g_d, m)) for m in range(1, 7)]
    assert got == expected


def test_faa_di_bruno_matches_numeric():
    """h = log(1 + x²) ∘ ... : g = log, f = 1 + x + x², a = 0.3; m = 3 числово."""
    a = 0.3
    fa = 1 + a + a * a
    f_d = [fa, 1 + 2 * a, 2.0, 0.0]
    g_d = [np.log(fa), 1 / fa, -1 / fa**2, 2 / fa**3]
    h = 1e-3
    hh = lambda x: np.log(1 + x + x * x)  # noqa: E731
    num3 = (hh(a + 2 * h) - 2 * hh(a + h) + 2 * hh(a - h) - hh(a - 2 * h)) / (2 * h**3)
    assert T.faa_di_bruno(f_d, g_d, 3) == pytest.approx(num3, rel=1e-4)


def test_faa_di_bruno_term_count():
    """Кількість доданків у (III, 7; 13₃) — число розбиттів m: 1, 2, 3, 5, 7, 11."""
    assert [T.bell_terms(m) for m in range(1, 7)] == [1, 2, 3, 5, 7, 11]


@settings(max_examples=20, deadline=None)
@given(st.lists(st.integers(0, 3), min_size=2, max_size=3))
def test_gamma_p(p):
    """(III, 7; 15): γ_p = k!/p! = кількість відображень j з |j⁻¹(i)| = pᵢ."""
    if sum(p) == 0:
        return
    assert T.perms_with_repetition(p) == T.count_maps(p)


def test_multinomial_26():
    """(III, 7; 26): (x₁ + … + xₙ)^k = Σ_{|p|=k} k!/p! x^p."""
    x = np.array([0.3, -1.2, 2.0])
    k = 4
    total = 0.0
    for p1 in range(k + 1):
        for p2 in range(k + 1 - p1):
            p = (p1, p2, k - p1 - p2)
            total += T.perms_with_repetition(p) * np.prod(x ** np.array(p))
    assert total == pytest.approx(x.sum() ** k)


def test_theorem21_4_two_forms_agree():
    """(III, 7; 14): Σ f^{(k)}h^k/k! = Σ_{|p|≤m} D^p f h^p/p! — для eˣ sin y, m = 3."""
    x, h = np.array([0.2, 0.4]), np.array([0.3, -0.1])
    ex, s, c = np.exp(x[0]), np.sin(x[1]), np.cos(x[1])
    cyc = [s, c, -s, -c]
    partials = {(i, j): ex * cyc[j % 4] for i in range(4) for j in range(4) if i + j <= 3}
    assert T.taylor_poly_multi(partials, h) == pytest.approx(T.taylor_poly(_tensors(x), h))


def test_binomial_coefficients_two_vars():
    """(III, 7; 26₃): у Маклорені двох змінних третій степінь має коефіцієнти 1, 3, 3, 1."""
    assert [comb(3, j) for j in range(4)] == [1, 3, 3, 1]
    assert T.perms_with_repetition((2, 1)) == 3 and factorial(3) // (factorial(2) * 1) == 3


# ── Екстремуми ────────────────────────────────────────────────────────────────────


def test_theorem23_fermat():
    """f'(a) = 0 у точці екстремуму; зауваження 1°: x² на [−1, 1] — максимум у кінцях, f' ≠ 0."""
    g = lambda p: -((p[0] - 1) ** 2) - 2 * (p[1] + 0.5) ** 2  # noqa: E731
    grad = D.jacobian(g, [1.0, -0.5])
    assert np.allclose(grad, 0, atol=1e-6)
    assert abs(2 * 1.0) > 0  # (x²)' = 2 у x = 1 — максимум на межі, теорема 23 не застосовна


def test_theorem24_odd_order_no_extremum():
    """Перша ненульова похідна непарного порядку ⇒ екстремуму немає (x³, x⁵)."""
    for m in (3, 5):
        assert (1e-3) ** m > 0 > (-1e-3) ** m


def test_theorem24_remark_counterexamples():
    """(III, 7; 36) і (III, 7; 38): та сама форма −X², але максимум є лише в −(x² + y⁴)."""
    h36 = D.hessian(lambda p: -(p[0] ** 2 + p[1] ** 4), [0.0, 0.0])
    h38 = D.hessian(lambda p: -(p[0] ** 2) + p[1] ** 4, [0.0, 0.0])
    assert np.allclose(h36, h38, atol=1e-6)
    assert T.classify_quadratic(h36, tol=1e-6) == "degenerate-max"
    ys = np.linspace(-0.3, 0.3, 13)
    assert np.all(-(ys**4) <= 0) and np.any(ys**4 > 0)


def test_classify_and_schwartz_cases():
    """Шість випадків зі с. 291–292 і відповідність спектру гессіана."""
    cases = {
        (-2.0, 0.5, -1.0): (1, "max"),
        (2.0, 0.5, 1.0): (2, "min"),
        (1.0, 2.0, 1.0): (3, "saddle"),
        (-1.0, 1.0, -1.0): (4, "degenerate-max"),
        (1.0, 1.0, 1.0): (5, "degenerate-min"),
        (0.0, 0.0, 0.0): (6, "zero"),
    }
    for (r, s, t), (case, kind) in cases.items():
        assert T.schwartz_case(r, s, t) == case
        assert T.classify_quadratic(np.array([[r, s], [s, t]])) == kind


def test_saddle_xy_lines():
    """Виноска с. 290: xy уздовж y = kx — kx²: мінімум при k > 0, максимум при k < 0."""
    x = np.linspace(-1, 1, 101)
    assert np.all(x * (2 * x) >= 0) and np.all(x * (-2 * x) <= 0)
    assert T.classify_quadratic(np.array([[0.0, 1.0], [1.0, 0.0]])) == "saddle"


def test_theorem22_polynomial_degree():
    """Теорема 22: (m+1)-ша похідна многочлена степеня ≤ m дорівнює нулю (числово, m = 2)."""
    poly = lambda p: 1 + 2 * p[0] - p[1] + 3 * p[0] * p[1] - p[1] ** 2  # noqa: E731
    h = 1e-2
    third = (poly([3 * h, 0]) - 3 * poly([2 * h, 0]) + 3 * poly([h, 0]) - poly([0, 0])) / h**3
    assert abs(third) < 1e-6
