"""Шварц, гл. III §4: теорема 11 (складена функція), наслідки 1–5, теорема 12 (похідна B(u₁, u₂)),
приклади (arctg u, ln u, добуток, степінь у ℒ(H;H), частка), заміна змінних: струна, полярні
координати, лапласіан у полярних координатах і радіальний лапласіан."""

from __future__ import annotations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import derivatives as D

small = st.floats(-1.2, 1.2, allow_nan=False)


def _f(p):  # ℝ² → ℝ³
    x, y = p
    return np.array([x * y, np.sin(x) + y, np.exp(0.3 * x * y)])


def _g(q):  # ℝ³ → ℝ²
    a, b, c = q
    return np.array([a * b + c**2, np.cos(a) * c])


# ── Теорема 11 і наслідок 2 ───────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(small, small)
def test_chain_rule_jacobian_product(x, y):
    """(III, 4; 1), (III, 4; 12–13): J_{g∘f}(a) = J_g(f(a)) · J_f(a)."""
    a = np.array([x, y])
    lhs = D.jacobian(lambda p: _g(_f(p)), a)
    rhs = D.chain_jacobian(D.jacobian(_g, _f(a)), D.jacobian(_f, a))
    assert np.allclose(lhs, rhs, atol=1e-6)


def test_chain_rule_remainder_estimate():
    """(III, 4; 6): залишок g∘f після лінійного g'(b)f'(a)dx — o(‖dx‖)."""
    a = np.array([0.4, -0.3])
    lin = D.chain_jacobian(D.jacobian(_g, _f(a)), D.jacobian(_f, a))
    h = lambda p: _g(_f(p))  # noqa: E731
    errs = [D.worst_remainder(h, a, lin, r, n_dirs=90) for r in [1e-1, 1e-2, 1e-3]]
    assert errs[0] > errs[1] > errs[2] and errs[2] < 1e-2


def test_corollary1_linear_after():
    """(III, 4; 10): (g ∘ f)' = g⃗ ∘ f' для неперервного афінного g. Зокрема (i sin)' = i cos."""
    rng = np.random.default_rng(0)
    m, b = rng.normal(size=(4, 3)), rng.normal(size=4)
    a = np.array([0.2, 0.7])
    assert np.allclose(D.jacobian(lambda p: m @ _f(p) + b, a), m @ D.jacobian(_f, a), atol=1e-6)
    t = 0.9
    d = (1j * np.sin(t + 1e-6) - 1j * np.sin(t - 1e-6)) / 2e-6
    assert d == pytest.approx(1j * np.cos(t), abs=1e-8)


def test_corollary3_jacobians_multiply():
    """(III, 4; 16₂): D(z)/D(x) = D(z)/D(y) · D(y)/D(x) для відображень ℝ² → ℝ² → ℝ²."""

    def f(p):
        return np.array([p[0] + p[1] ** 2, p[0] * p[1]])

    def g(q):
        return np.array([np.sin(q[0]) + q[1], q[0] - q[1] ** 3])

    a = np.array([0.5, 0.8])
    lhs = np.linalg.det(D.jacobian(lambda p: g(f(p)), a))
    rhs = np.linalg.det(D.jacobian(g, f(a))) * np.linalg.det(D.jacobian(f, a))
    assert lhs == pytest.approx(rhs, rel=1e-6)


@settings(max_examples=30, deadline=None)
@given(st.floats(0.3, 3), st.floats(-3, 3))
def test_corollary4_inverse(r, phi):
    """(III, 4; 17–18): (f⁻¹)'(b) = (f'(a))⁻¹; для полярних координат якобіан оберненої — 1/r."""

    def polar(p):
        return np.array([p[0] * np.cos(p[1]), p[0] * np.sin(p[1])])

    def inv(q):  # обернене до polar на околі (r, φ): гілка кута поблизу φ
        rr = np.hypot(q[0], q[1])
        ang = np.arctan2(q[1], q[0])
        ang = ang + 2 * np.pi * np.round((phi - ang) / (2 * np.pi))
        return np.array([rr, ang])

    a = np.array([r, phi])
    j = D.jacobian(polar, a)
    jinv = D.jacobian(inv, polar(a))
    assert np.allclose(jinv @ j, np.eye(2), atol=1e-6)
    assert np.linalg.det(jinv) == pytest.approx(1 / r, rel=1e-5)


# ── Приклади 1–3, теорема 12 ──────────────────────────────────────────────────────


def test_arctan_and_log():
    """(III, 4; 19–21): d(arctg u) = du/(1+u²), d(ln u) = du/u — для u: ℝ² → ℝ."""
    u = lambda p: p[0] ** 2 + np.exp(p[1])  # noqa: E731
    a = np.array([0.6, -0.4])
    du = D.jacobian(u, a)
    assert np.allclose(D.jacobian(lambda p: np.arctan(u(p)), a), du / (1 + u(a) ** 2), atol=1e-8)
    assert np.allclose(D.jacobian(lambda p: np.log(u(p)), a), du / u(a), atol=1e-8)


def test_theorem12_scalar_and_cross():
    """(III, 4; 32): (u|v)' = (u'|v) + (u|v'), (u∧v)' = u'∧v + u∧v'; (III, 4; 34) — мішаний добуток."""

    def u(t):
        return np.array([np.cos(t), np.sin(2 * t), t**2])

    def v(t):
        return np.array([t, np.exp(-t), 1 + t])

    def w(t):
        return np.array([1.0, t**3, np.sin(t)])

    def d(fun, t, h=1e-6):
        return (fun(t + h) - fun(t - h)) / (2 * h)

    t = 0.7
    assert d(lambda s: u(s) @ v(s), t) == pytest.approx(d(u, t) @ v(t) + u(t) @ d(v, t), abs=1e-7)
    assert np.allclose(
        d(lambda s: np.cross(u(s), v(s)), t),
        np.cross(d(u, t), v(t)) + np.cross(u(t), d(v, t)),
        atol=1e-7,
    )
    triple = lambda s: np.linalg.det(np.array([u(s), v(s), w(s)]))  # noqa: E731
    rhs = sum(
        np.linalg.det(np.array([d(f, t) if k == i else g(t) for k, g in enumerate([u, v, w])]))
        for i, f in enumerate([u, v, w])
    )
    assert d(triple, t) == pytest.approx(rhs, abs=1e-6)


@settings(max_examples=25, deadline=None)
@given(st.integers(0, 10_000), st.integers(2, 5))
def test_power_rule_noncommutative(seed, m):
    """(III, 4; 35): d(u^m) = du·u^{m−1} + u·du·u^{m−2} + … + u^{m−1}·du — не m·u^{m−1}·du."""
    rng = np.random.default_rng(seed)
    u, du = rng.normal(size=(3, 3)) / 2, rng.normal(size=(3, 3))
    eps = 1e-6
    mp = np.linalg.matrix_power
    numeric = (mp(u + eps * du, m) - mp(u - eps * du, m)) / (2 * eps)
    assert np.allclose(numeric, D.power_differential(u, du, m), atol=1e-5)
    # якщо u і du комутують (напр. du = u), формула стає класичною m u^{m−1} du
    assert np.allclose(D.power_differential(u, u, m), m * mp(u, m - 1) @ u)


def test_power_rule_naive_fails():
    """Наївне m·u^{m−1}·du хибне, коли u і du не комутують."""
    u = np.array([[0.0, 1.0], [0.0, 0.0]])
    du = np.array([[0.0, 0.0], [1.0, 0.0]])
    assert not np.allclose(D.power_differential(u, du, 2), 2 * u @ du)


def test_quotient_rule():
    """(III, 4; 36): d(u/v) = (v du − dv u)/v² для u: E → F⃗, v: E → ℝ, v ≠ 0."""
    u = lambda p: np.array([p[0] * p[1], np.sin(p[0])])  # noqa: E731
    v = lambda p: 2 + np.cos(p[1]) * p[0]  # noqa: E731
    a = np.array([0.3, 1.1])
    lhs = D.jacobian(lambda p: u(p) / v(p), a)
    du, dv = D.jacobian(u, a), D.jacobian(v, a)
    rhs = (v(a) * du - np.outer(u(a), dv)) / v(a) ** 2
    assert np.allclose(lhs, rhs, atol=1e-7)


# ── Заміна змінних: струна ────────────────────────────────────────────────────────


@settings(max_examples=25, deadline=None)
@given(st.floats(-2, 2), st.floats(-2, 2), st.floats(0.5, 3))
def test_dalembert_solves_wave(x, t, v):
    """(III, 4; 48): U = f(x+vt) + g(x−vt) задовольняє (III, 4; 37) для двічі диференційовних f, g."""
    u = D.dalembert(lambda s: np.exp(-(s**2)), lambda s: np.sin(2 * s) * s, v)
    assert abs(D.wave_residual(u, x, t, v, h=1e-3)) < 1e-4 * (1 + v**2) * 50


@settings(max_examples=25, deadline=None)
@given(st.floats(-1.5, 1.5), st.floats(-1.5, 1.5), st.floats(0.5, 2))
def test_wave_change_of_variables(x, t, v):
    """(III, 4; 46): ∂²U/∂x² − (1/v²)∂²U/∂t² = 4 ∂²U*/∂ξ∂η у (x+vt, x−vt) — для будь-якого U."""
    u = lambda x_, t_: np.sin(x_ * t_) + x_**3 * np.cos(t_)  # noqa: E731
    lhs = D.wave_residual(u, x, t, v, h=1e-3)
    rhs = 4 * D.mixed_xi_eta(u, x, t, v, h=1e-3)
    assert lhs == pytest.approx(rhs, abs=2e-3 * (1 + 1 / v**2) * 10)


def test_forced_wave_constant_rhs():
    """Вправа (III, 4; 49) з g ≡ c: 4 U*_{ξη} = c ⇒ U = cξη/4 = c(x² − v²t²)/4."""
    c, v = 3.0, 1.7
    u = lambda x, t: c * (x**2 - v**2 * t**2) / 4  # noqa: E731
    for x, t in [(0.3, 0.2), (-1.0, 0.5), (2.0, -1.0)]:
        assert D.wave_residual(u, x, t, v) == pytest.approx(c, abs=1e-5)


# ── Полярні координати, лапласіан ─────────────────────────────────────────────────


def _g2(x, y):
    return x**2 * y + np.sin(y) * x


def test_polar_partials_roundtrip():
    """(III, 4; 54) і (III, 4; 56) взаємно обернені при r ≠ 0."""
    r, phi = 1.3, 0.8
    x, y = r * np.cos(phi), r * np.sin(phi)
    h = 1e-6
    gx = (_g2(x + h, y) - _g2(x - h, y)) / (2 * h)
    gy = (_g2(x, y + h) - _g2(x, y - h)) / (2 * h)
    gs = lambda rr, pp: _g2(rr * np.cos(pp), rr * np.sin(pp))  # noqa: E731
    gr_num = (gs(r + h, phi) - gs(r - h, phi)) / (2 * h)
    gphi_num = (gs(r, phi + h) - gs(r, phi - h)) / (2 * h)
    gr, gphi = D.polar_partials(gx, gy, r, phi)
    assert (gr, gphi) == pytest.approx((gr_num, gphi_num), abs=1e-6)
    assert D.cartesian_from_polar(gr, gphi, r, phi) == pytest.approx((gx, gy), abs=1e-9)


def test_polar_laplacian():
    """(III, 4; 66): для g = x³ − 3xy² = r³ cos 3φ маємо Δ = 6r·c + 3r·c − 9r·c = 0 (c = cos 3φ) —
    гармонічна; для g = x²y: Δ = 2y."""
    r, phi = 1.4, 0.6
    # r³ cos 3φ: g_r = 3r² c, g_rr = 6r c, g_φφ = −9 r³ c
    c = np.cos(3 * phi)
    assert D.polar_laplacian(3 * r**2 * c, 6 * r * c, -9 * r**3 * c, r) == pytest.approx(
        0, abs=1e-12
    )
    # x²y = r³ cos²φ sin φ: окремо числено
    g = lambda p: p[0] ** 2 * p[1]  # noqa: E731
    x, y = r * np.cos(phi), r * np.sin(phi)
    assert D.laplacian_fd(g, [x, y]) == pytest.approx(2 * y, abs=1e-6)


@pytest.mark.parametrize("n", [1, 2, 3, 5])
def test_radial_laplacian(n):
    """(III, 4; 71): Δg(r) = g'' + (n−1)/r g'. Для g = e^{−r²}: (4r² − 2n) e^{−r²}."""
    rng = np.random.default_rng(n)
    x = rng.normal(size=n)
    r = np.linalg.norm(x)
    gp, gpp = -2 * r * np.exp(-(r**2)), (4 * r**2 - 2) * np.exp(-(r**2))
    expected = (4 * r**2 - 2 * n) * np.exp(-(r**2))
    assert D.radial_laplacian(gp, gpp, r, n) == pytest.approx(expected, rel=1e-12)
    numeric = D.laplacian_fd(lambda p: np.exp(-(p @ p)), x, h=1e-3)
    assert numeric == pytest.approx(expected, abs=1e-5)


def test_fundamental_solutions_harmonic():
    """g = ln r (n = 2) і g = r^{2−n} (n ≥ 3) гармонічні поза нулем за (III, 4; 71)."""
    r = 1.7
    assert D.radial_laplacian(1 / r, -1 / r**2, r, 2) == pytest.approx(0, abs=1e-12)
    for n in [3, 4, 7]:
        k = 2 - n
        gp, gpp = k * r ** (k - 1), k * (k - 1) * r ** (k - 2)
        assert D.radial_laplacian(gp, gpp, r, n) == pytest.approx(0, abs=1e-12)


# ── Автодиференціювання як порядок множення в ланцюговому правилі ─────────────────


def test_chain_cost_forward_vs_reverse():
    """Для втрат ℝⁿ → ℝ (m = 1) зворотний порядок дешевший у n разів; для ℝ → ℝᵐ — навпаки."""
    dims = [1000, 256, 256, 1]
    assert D.chain_cost(dims, "reverse") * 1000 == D.chain_cost(dims, "forward")
    dims2 = [1, 64, 64, 500]
    assert D.chain_cost(dims2, "forward") * 500 == D.chain_cost(dims2, "reverse")
