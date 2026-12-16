"""Шварц, гл. III §11: теореми 38–40 (перша варіація, рівняння Ейлера), лема Хаара і контрприклад
на неперервність, брахістохрона, геодезичні (циліндр, Клеро, формула (III, 11; 87)),
ізопериметрична нерівність (теорема 41), теорема 45 (Гамільтон), задача Діріхле, мінімальні
поверхні, задачі."""

from __future__ import annotations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import variations as V

coef = st.floats(-2, 2, allow_nan=False)


# ── Теореми 38–39 ────────────────────────────────────────────────────────────────


@settings(max_examples=25, deadline=None)
@given(coef, coef, coef, st.floats(-1, 1))
def test_theorem38_first_variation(c1, c2, c3, k):
    """(III, 11; 6): δJ = ∫(∂L/∂y·η + ∂L/∂y'·η') збігається з (J(f + εη) − J(f − εη))/2ε."""

    def lag(x, y, yp):
        return yp**2 + c1 * np.sin(x) * y**2 + c2 * y * yp + c3 * yp**4 / 4

    def ly(x, y, yp):
        return 2 * c1 * np.sin(x) * y + c2 * yp

    def lyp(x, y, yp):
        return 2 * yp + c2 * y + c3 * yp**3

    def f(x):
        return np.cos(x) + k * x**2

    def df(x):
        return -np.sin(x) + 2 * k * x

    def eta(x):
        return x * (2 - x) + 0.3 * x

    def deta(x):
        return 2 - 2 * x + 0.3

    eps = 1e-5
    num = (
        V.functional(lag, lambda x: f(x) + eps * eta(x), lambda x: df(x) + eps * deta(x), 0, 2)
        - V.functional(lag, lambda x: f(x) - eps * eta(x), lambda x: df(x) - eps * deta(x), 0, 2)
    ) / (2 * eps)
    dj = V.first_variation(ly, lyp, f, df, eta, deta, 0, 2)
    assert dj == pytest.approx(num, rel=1e-4, abs=1e-6)
    # теорема 39: та сама похідна після інтегрування частинами (η(2) ≠ 0 — є крайовий доданок)
    assert V.first_variation_by_parts(ly, lyp, f, df, eta, 0, 2) == pytest.approx(
        dj, rel=1e-3, abs=1e-4
    )


# ── Теорема 40, лема Хаара ───────────────────────────────────────────────────────


def _l(x, y, yp):
    return yp**2 + y**2


def _ly(x, y, yp):
    return 2 * y


def _lyp(x, y, yp):
    return 2 * yp


def _f0(x):
    return np.sinh(x) / np.sinh(1)


def _df0(x):
    return np.cosh(x) / np.sinh(1)


def test_theorem40_euler_extremal():
    """L = y'² + y²: рівняння Ейлера y'' = y, екстремаль sh x/sh 1; δJ = 0 для будь-якої η(0) = η(1) = 0."""
    res = V.euler_residual(_ly, _lyp, _f0, _df0, 0, 1)
    assert np.max(np.abs(res[5:-5])) < 1e-5
    for x0, al in ((0.3, 0.2), (0.7, 0.25)):
        dj = V.first_variation(
            _ly,
            _lyp,
            _f0,
            _df0,
            lambda x, x0=x0, al=al: V.bump(x, x0, al),
            lambda x, x0=x0, al=al: V.dbump(x, x0, al),
            0,
            1,
        )
        assert abs(dj) < 1e-8
    # не-екстремаль y = x: δJ ≠ 0 на шапочці (лема Хаара «впіймає» Φ = 2x ≠ 0)
    dj = V.first_variation(
        _ly,
        _lyp,
        lambda x: x,
        lambda x: np.ones_like(x),
        lambda x: V.bump(x, 0.5, 0.2),
        lambda x: V.dbump(x, 0.5, 0.2),
        0,
        1,
    )
    assert dj > 1e-4


def test_extremal_is_minimum_here():
    """Для опуклого L екстремаль — мінімум: J(f₀ + εη) − J(f₀) = ε²∫(η'² + η²) > 0."""
    j0 = V.functional(_l, _f0, _df0, 0, 1)
    assert j0 == pytest.approx(1 / np.tanh(1), rel=1e-6)
    for eps in (-0.3, 0.1, 0.5):
        j = V.functional(
            _l,
            lambda x, e=eps: _f0(x) + e * V.bump(x, 0.5, 0.3),
            lambda x, e=eps: _df0(x) + e * V.dbump(x, 0.5, 0.3),
            0,
            1,
        )
        assert j > j0


def test_haar_lemma_needs_continuity():
    """Контрприклад на умову: Φ, що ≠ 0 лише в одній точці, дає ∫Φη = 0 для всіх η, хоча Φ ≢ 0.
    Для неперервної Φ > 0 біля x₀ шапочка (III, 11; 19) дає ∫Φη > 0."""
    x = np.linspace(0, 1, 100001)
    phi = np.zeros_like(x)
    phi[50000] = 1.0  # «дельта» в точці: інтеграл не бачить
    eta = V.bump(x, 0.5, 0.2)
    assert abs(np.trapezoid(phi * eta, x)) < 1e-4
    phi_c = np.exp(-((x - 0.5) ** 2) / 0.001)
    assert np.trapezoid(phi_c * eta, x) > 1e-6


def test_beltrami_first_integral():
    """(III, 11; 22): L без x ⇒ L − y'∂L/∂y' стале на екстремалі (ланцюгова лінія L = y√(1 + y'²))."""

    def lag(x, y, yp):
        return y * np.sqrt(1 + yp**2)

    def lyp(x, y, yp):
        return y * yp / np.sqrt(1 + yp**2)

    c = 0.7
    vals = V.beltrami(lag, lyp, lambda x: c * np.cosh(x / c), lambda x: np.sinh(x / c), -1, 1)
    assert np.ptp(vals) < 1e-10
    assert vals[0] == pytest.approx(c)


def test_corollary_subinterval():
    """Наслідок теореми 40: екстремаль на [a, b] — екстремаль на кожному [a₁, b₁] ⊂ [a, b]."""
    dj = V.first_variation(
        _ly,
        _lyp,
        _f0,
        _df0,
        lambda x: V.bump(x, 0.45, 0.1),
        lambda x: V.dbump(x, 0.45, 0.1),
        0.3,
        0.6,
    )
    assert abs(dj) < 1e-9


# ── Брахістохрона ────────────────────────────────────────────────────────────────


def test_brachistochrone_cycloid_beats_others():
    """Циклоїда через B швидша за пряму, дугу кола й параболу; час — u_B √(c/g)."""
    xb, zb = 2.0, 1.0
    c, ub = V.brachistochrone_through(xb, zb)
    assert np.allclose(V.cycloid(c, ub), (xb, zb))
    t_cyc = V.cycloid_time(c, ub)
    t_num = V.descent_time(lambda u: V.cycloid(c, u * ub))
    assert t_num == pytest.approx(t_cyc, rel=1e-4)
    t_line = V.descent_time(lambda s: (xb * s, zb * s))
    assert t_line == pytest.approx(np.sqrt(2 * (xb**2 + zb**2) / (V.G * zb)), rel=1e-4)
    t_par = V.descent_time(lambda s: (xb * s, zb * (2 * s - s * s)))
    t_quarter = V.descent_time(
        lambda s: (xb * (1 - np.cos(np.pi * s / 2)), zb * np.sin(np.pi * s / 2))
    )
    assert t_cyc < min(t_line, t_par, t_quarter)


def test_cycloid_satisfies_euler():
    """(III, 11; 23–24): уздовж циклоїди x'/√(1 + x'²) · 1/√(z) стале (x' = dx/dz)."""
    c = 0.8
    u = np.linspace(0.2, 2.8, 50)
    xp = (1 - np.cos(u)) / np.sin(u)  # dx/dz = (dx/du)/(dz/du)
    z = c * (1 - np.cos(u))
    vals = xp / np.sqrt(1 + xp**2) / np.sqrt(z)
    assert np.ptp(vals) < 1e-12
    assert vals[0] == pytest.approx(1 / np.sqrt(2 * c))


def test_brachistochrone_not_a_graph_over_z():
    """Зауваження 2° (с. 386): для пологого B циклоїда проходить нижче B і піднімається до нього
    (u_B > π), тож x не є функцією z — і все ж це розв'язок."""
    _, ub = V.brachistochrone_through(3.0, 0.5)
    assert ub > np.pi
    _, ub2 = V.brachistochrone_through(1.0, 1.0)
    assert ub2 < np.pi


def test_ritz_converges_to_cycloid():
    """Дискретний мінімізатор часу (у змінних z ↦ x) наближається до циклоїди."""
    c, ub = 1.0, np.pi / 2
    xb, zb = V.cycloid(c, ub)

    def lag(z, x, xp):
        return np.sqrt(1 + xp**2) / np.sqrt(2 * V.G * z)

    zz, xx = V.ritz_minimize(lag, 0.0, float(zb), 0.0, float(xb), 60)
    u = np.arccos(1 - zz / c)
    assert np.max(np.abs(xx - c * (u - np.sin(u)))) < 0.02


# ── Геодезичні ───────────────────────────────────────────────────────────────────


def test_cylinder_geodesics():
    """(III, 11; 40): геодезичні циліндра — гвинтові лінії; з A в B їх нескінченно багато,
    найкоротша відповідає «прямій» розгортці; з A в A — довжини 2πa|n|."""
    a = 1.5
    lengths = V.cylinder_geodesic_lengths(a, 0.8, 2.0, np.arange(-3, 4))
    assert np.argmin(lengths) == 3
    assert V.cylinder_geodesic_lengths(a, 0.0, 0.0, [2])[0] == pytest.approx(4 * np.pi * a)

    def metric(u):  # (φ, z) на циліндрі: ds² = a²dφ² + dz²
        return np.diag([a * a, 1.0])

    _, traj = V.geodesic(metric, [0, 0], [0.3, 0.5], 4.0, n=50)
    assert np.allclose(np.diff(traj[:, 0]) / np.diff(traj[:, 1]), 0.6)  # φ/z лінійне — гвинт


def test_clairaut_invariant():
    """(III, 11; 43–45): на поверхні обертання r cos Φ = r²φ'/|u'| стале уздовж геодезичної."""
    metric = V.revolution_metric(lambda r: 2 * r)  # параболоїд z = r²
    _, traj = V.geodesic(metric, [1.0, 0.0], [0.4, 0.8], 3.0, n=200)
    k = V.clairaut_invariant(metric, traj)
    assert np.ptp(k) < 1e-6
    assert np.min(traj[:, 0]) >= abs(k[0]) - 1e-6  # геодезична не опускається нижче r = |k|


def test_first_variation_of_length():
    """(III, 11; 87): для геодезичної δl = (t(B)|δB) − (t(A)|δA). Сфера: дуга великого кола."""

    def length_great(a, b):
        return np.arccos(np.clip(a @ b, -1, 1))

    a = np.array([1.0, 0, 0])
    b = np.array([0.0, np.cos(0.4), np.sin(0.4)])
    tb = (a - (a @ b) * b) * -1
    tb /= np.linalg.norm(tb)  # дотична до дуги в B, напрям — від A
    ta = b - (a @ b) * a
    ta /= np.linalg.norm(ta)
    db = np.array([0.1, -0.2, 0.3])
    db -= (db @ b) * b
    da = np.array([0.0, 0.3, -0.1])
    da -= (da @ a) * a
    eps = 1e-6

    def on_sphere(p):
        return p / np.linalg.norm(p)

    num = (
        length_great(on_sphere(a + eps * da), on_sphere(b + eps * db))
        - length_great(on_sphere(a - eps * da), on_sphere(b - eps * db))
    ) / (2 * eps)
    assert num == pytest.approx(tb @ db - ta @ da, rel=1e-6)


# ── Теорема 41: ізопериметрія ────────────────────────────────────────────────────


def test_isoperimetric_inequality():
    """(III, 11; 51): 4πS/l² ≤ 1; правильні n-кутники наближаються до 1; оптимізація при
    сталому периметрі дає правильний многокутник (дискретна теорема 41)."""
    rng = np.random.default_rng(3)
    for _ in range(20):
        p = rng.normal(size=(12, 2))
        assert V.isoperimetric_ratio(p) <= 1
    ratios = [
        V.isoperimetric_ratio(np.c_[np.cos(t), np.sin(t)])
        for t in (np.linspace(0, 2 * np.pi, n, endpoint=False) for n in (3, 6, 24, 200))
    ]
    assert np.all(np.diff(ratios) > 0) and ratios[-1] > 0.9998
    t = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    p0 = np.c_[1.6 * np.cos(t), 0.7 * np.sin(t)] + rng.normal(scale=0.05, size=(8, 2))
    p = V.maximize_polygon_area(p0, 6.0)
    sides = np.linalg.norm(np.roll(p, -1, axis=0) - p, axis=1)
    assert np.ptp(sides) < 1e-4
    assert V.isoperimetric_ratio(p) == pytest.approx(np.pi / (8 * np.tan(np.pi / 8)), rel=1e-6)


# ── Теорема 45: Гамільтон ────────────────────────────────────────────────────────


def test_theorem45_legendre_and_energy():
    """Маятник L = v²/2 + cos q: p = v, H = v²/2 − cos q = T + U (III, 11; 102); leapfrog тримає H."""

    def lag(q, v):
        return v * v / 2 + np.cos(q)

    p, h = V.legendre(lag, 0.7, 1.3)
    assert p == pytest.approx(1.3)
    assert h == pytest.approx(1.3**2 / 2 - np.cos(0.7))
    q, pp = V.leapfrog(np.sin, lambda p: p, 2.0, 0.0, 0.01, 5000)
    energy = pp**2 / 2 - np.cos(q)
    assert np.ptp(energy) < 1e-3
    # q' = ∂H/∂p, p' = −∂H/∂q відтворюють рівняння Лагранжа q'' = −sin q
    acc = np.gradient(np.gradient(q, 0.01), 0.01)
    assert np.max(np.abs(acc[5:-5] + np.sin(q[5:-5]))) < 1e-3


# ── Кратні інтеграли ─────────────────────────────────────────────────────────────


def test_dirichlet_harmonic_minimizes_energy():
    """(III, 11; 111–113): дискретний мінімізатор енергії Діріхле — гармонічна функція; при тих
    самих крайових даних енергія будь-якої іншої функції більша."""
    n = 41
    xs = np.linspace(0, 1, n)
    xx, yy = np.meshgrid(xs, xs, indexing="ij")
    exact = xx**2 - yy**2 + xx * yy  # гармонічна
    bnd = np.zeros((n, n))
    bnd[0, :], bnd[-1, :], bnd[:, 0], bnd[:, -1] = (
        exact[0, :],
        exact[-1, :],
        exact[:, 0],
        exact[:, -1],
    )
    u = V.dirichlet_solve(bnd)
    assert np.max(np.abs(u - exact)) < 1e-6
    h = xs[1] - xs[0]
    other = u + 0.2 * np.sin(np.pi * xx) * np.sin(np.pi * yy)
    assert V.dirichlet_energy(other, h) > V.dirichlet_energy(u, h)


def test_minimal_surface_equation():
    """(III, 11; 110): поверхня Шерка мінімальна (нев'язка 0), параболоїд — ні."""
    x, y = np.meshgrid(np.linspace(-1, 1, 9), np.linspace(-1, 1, 9))
    assert np.max(np.abs(V.minimal_surface_residual(V.scherk, x, y))) < 1e-4
    assert np.min(np.abs(V.minimal_surface_residual(lambda x, y: x**2 + y**2, x, y))) > 1


# ── Задачі ───────────────────────────────────────────────────────────────────────


def test_problem1_catenoid():
    """Задача 1: мильна плівка між кільцями радіуса R на відстані 2h. Два катеноїди при
    h/R < 0.6627, жодного далі; мінімум — «пологий», і він програє дискам Гольдшмідта при
    h/R > 0.528."""
    r = 1.0
    two = V.catenoid_params(r, 0.5)
    assert len(two) == 2
    shallow = max(two)
    assert V.catenoid_area(shallow, 0.5) < V.catenoid_area(min(two), 0.5)
    assert V.catenoid_area(shallow, 0.5) < 2 * np.pi * r**2  # катеноїд краще за два диски
    assert len(V.catenoid_params(r, 0.67)) == 0
    assert len(V.catenoid_params(r, V.CATENOID_CRITICAL - 1e-4)) == 2
    c = max(V.catenoid_params(r, 0.6))
    assert V.catenoid_area(c, 0.6) > 2 * np.pi * r**2  # існує, але не глобальний мінімум


def test_problem2_cone_geodesic():
    """Задача 2: геодезична на конусі з кутом розгортки θ = 2π sin α — відрізок на розгортці;
    довжина між точками (ρ₁, 0) і (ρ₂, φ) на конусі: √(ρ₁² + ρ₂² − 2ρ₁ρ₂ cos(φ sin α))."""
    alpha = np.pi / 6  # півкут при вершині
    rho1, rho2, phi = 1.0, 1.5, 2.0
    exact = np.sqrt(rho1**2 + rho2**2 - 2 * rho1 * rho2 * np.cos(phi * np.sin(alpha)))

    def lag(t, rho, drho):  # φ — параметр, ρ(φ) — відстань до вершини; ds² = dρ² + ρ² sin²α dφ²
        return np.sqrt(drho**2 + (rho * np.sin(alpha)) ** 2)

    _, rho = V.ritz_minimize(lag, 0.0, phi, rho1, rho2, 80)
    xs = np.linspace(0, phi, 81)
    length = np.sum(np.hypot(np.diff(rho), (rho[:-1] + rho[1:]) / 2 * np.sin(alpha) * np.diff(xs)))
    assert length == pytest.approx(exact, rel=1e-4)


def test_problem3_ritz_convergence():
    """Задача 3: метод Рітца для L = y'² + y², y(0) = 0, y(1) = 1: похибка O(h²), J → cth 1."""
    errs = []
    for n in (10, 20, 40):
        x, y = V.ritz_minimize(_l, 0, 1, 0, 1, n)
        errs.append(np.max(np.abs(y - _f0(x))))
    assert errs[0] / errs[1] > 3.2 and errs[1] / errs[2] > 3.2
