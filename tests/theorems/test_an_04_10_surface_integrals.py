"""Шварц, гл. IV §10 (с. 760–777): n-площа многовиду, тілесний кут, коплоща (теорема 108)."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import change_of_variables as C
from mathkit.core import surface_integrals as S

SPHERE = [(0, math.pi), (0, 2 * math.pi)]
TORUS = [(0, 2 * math.pi), (0, 2 * math.pi)]


def bump(u):
    return np.array([u[0], u[1], math.sin(u[0]) * u[1]])


def test_eq34_37_two_formulas_for_density():
    """D = √(EG − F²) = √(A² + B² + C²) (36), (37)."""
    rng = np.random.default_rng(1)
    for u in rng.uniform(-1, 1, size=(10, 2)):
        E, F, G = S.first_form(bump, u)
        d = S.area_density(bump, u)
        assert math.isclose(d, math.sqrt(E * G - F * F), rel_tol=1e-7)
        assert math.isclose(d, float(np.linalg.norm(S.normal_components(bump, u))), rel_tol=1e-7)


@settings(max_examples=10, deadline=None)
@given(st.floats(-0.4, 0.4), st.floats(0.5, 2.0))
def test_thm106_reparametrization(eps, scale):
    """Теорема 106: площа Ψ₂∘H на O₁ дорівнює площі Ψ₂ на O₂ = H(O₁)."""

    def H(u):  # дифеоморфізм [0,1]² на [0, scale] × [0, 1]
        return np.array([scale * u[0], u[1] + eps * u[1] * (1 - u[1])])

    a1 = S.surface_area(lambda u: bump(H(u)), [(0, 1), (0, 1)], order=8, panels=1)
    a2 = S.surface_area(bump, [(0, scale), (0, 1)], order=8, panels=1)
    assert math.isclose(a1, a2, rel_tol=1e-6)


def test_thm106_needs_injective_h():
    """Якщо H не бієктивне (u ↦ u² на ]−1, 1[), площа рахується двічі."""
    flat = lambda u: np.array([u[0], u[1], 0.0])  # noqa: E731
    twice = S.surface_area(lambda u: flat([u[0] ** 2, u[1]]), [(-1, 1), (0, 1)], panels=2)
    assert math.isclose(twice, 2.0, rel_tol=1e-8)
    assert math.isclose(S.surface_area(flat, [(0, 1), (0, 1)]), 1.0, rel_tol=1e-9)


def test_remark_38_2_multiplicity_counts_preimages_in_a():
    """(38₂): для A = ]0, 1[ і ξ(t) = t² на Ω = ]−1, 1[ кратність треба рахувати в A, а не в Ω."""
    lhs = S.surface_area(lambda t: np.array([t[0] ** 2]), [(0, 1)])
    assert math.isclose(lhs, 1.0, rel_tol=1e-9)
    nu_omega = C.multiplicity_1d(lambda t: t * t, 0.3, np.linspace(-1, 1, 1001))
    assert nu_omega == 2  # з ν по всій Ω права частина була б 2


@pytest.mark.parametrize("k", [0.5, 2.0, -3.0])
def test_cor1_similarity(k):
    """Подібність множить n-площу на |k|ⁿ."""
    box = [(0, 1), (0, 1)]
    a = S.surface_area(bump, box, panels=1)
    assert math.isclose(
        S.surface_area(lambda u: k * bump(u), box, panels=1), k * k * a, rel_tol=1e-7
    )


def test_eq40_41_sphere():
    """D(θ, φ) = R² sin θ, площа сфери 4πR²."""
    R = 1.7
    psi = S.sphere_chart(R)
    assert math.isclose(S.area_density(psi, [0.8, 2.0]), R * R * math.sin(0.8), rel_tol=1e-8)
    assert math.isclose(S.surface_area(psi, SPHERE), 4 * math.pi * R * R, rel_tol=1e-8)


def test_archimedes_zone():
    """Площа сферичного поясу залежить лише від висоти: 2πRh (Архімед)."""
    psi = S.sphere_chart(1.0)
    for z0, z1 in [(-1, -0.5), (0.1, 0.6), (0.5, 1)]:
        a = S.surface_area(psi, [(math.acos(z1), math.acos(z0)), (0, 2 * math.pi)])
        assert math.isclose(a, 2 * math.pi * (z1 - z0), rel_tol=1e-7)


def test_eq44_derivative_of_central_projection():
    """ξ'(M) збігається з чисельною похідною; радіальний напрям вироджується."""
    m = np.array([1.0, -2.0, 0.5])
    num = np.asarray(S.jacobian(lambda x: x / np.linalg.norm(x), m, 1e-5))
    assert np.allclose(num, S.central_projection_derivative(m), atol=1e-8)
    assert np.allclose(S.central_projection_derivative(m) @ m, 0)


def test_eq48_solid_angle_two_ways():
    """Формула (48) = площа центральної проєкції."""
    psi = S.graph_chart(lambda u: 1.5 + 0.3 * u[0] * u[1])
    box = [(-1, 1), (-0.5, 1)]
    a = S.solid_angle(psi, box, [0, 0, 0])
    b = S.solid_angle_by_projection(psi, box, [0, 0, 0])
    assert math.isclose(a, b, rel_tol=1e-6)


def test_solid_angle_cube_face():
    """Грань куба видно з центра під кутом 4π/6."""
    a = S.solid_angle(S.graph_chart(lambda u: 1.0), [(-1, 1), (-1, 1)], [0, 0, 0])
    assert math.isclose(a, 4 * math.pi / 6, rel_tol=1e-7)


def test_solid_angle_absolute_vs_signed():
    """Сфера навколо внутрішньої точки — 4π; ззовні абсолютний кут удвічі більший за видимий диск."""
    psi = S.sphere_chart(1.0)
    assert math.isclose(
        S.solid_angle(psi, SPHERE, [0.3, 0, 0.2], panels=4), 4 * math.pi, rel_tol=1e-6
    )
    d = 2.0
    cap = 2 * math.pi * (1 - math.sqrt(1 - 1 / d**2))
    out = S.solid_angle(psi, SPHERE, [0, 0, d], order=12, panels=12)
    assert math.isclose(out, 2 * cap, rel_tol=2e-3)


def test_thm108_coarea_quadratic():
    """Теорема 108 для h = x²/4 + y²: рівні — еліпси; f = e^{−h}(1 + x²)."""
    f = lambda x: math.exp(-(x[0] ** 2 / 4 + x[1] ** 2)) * (1 + x[0] ** 2)  # noqa: E731
    grad = lambda x: np.array([x[0] / 2, 2 * x[1]])  # noqa: E731

    def inner(w):
        r = math.sqrt(w)
        curve = lambda t: np.array([2 * r * math.cos(t[0]), r * math.sin(t[0])])  # noqa: E731
        return S.coarea_inner(f, grad, curve, (0, 2 * math.pi))

    pts, ws = S._gauss([(1e-9, 40.0)], 8, 12)
    rhs = sum(w * inner(p[0]) for p, w in zip(pts, ws, strict=True))
    lhs = C.integral_box(lambda x: f(x), [(-14, 14), (-7, 7)])
    # точно: ∫e^{−h} = 2π, ∫x²e^{−h} = 4π
    assert math.isclose(lhs, 6 * math.pi, rel_tol=1e-6)
    assert math.isclose(rhs, 6 * math.pi, rel_tol=1e-6)


def test_thm108_without_gradient_factor_fails():
    """Без множника 1/‖grad h‖ формула хибна: h = 2x на [0,1]²."""
    # w ∈ [0, 2], Σ_w — відрізок довжини 1: ∫dw∫dS = 2 ≠ 1 = площа
    with_factor = 2 * S.coarea_inner(
        lambda x: 1.0, lambda x: np.array([2.0, 0.0]), lambda t: np.array([0.3, t[0]]), (0, 1)
    )
    assert math.isclose(with_factor, 1.0, rel_tol=1e-9)


def test_cor2_sphere_areas_from_gaussian():
    """S_N = 2π^{N/2}/Γ(N/2) з (58) для f = e^{−t²}; список Шварца для N = 1…6."""
    listed = [2, 2 * math.pi, 4 * math.pi, 2 * math.pi**2, 8 * math.pi**2 / 3, math.pi**3]
    for N, s in enumerate(listed, start=1):
        assert math.isclose(C.sphere_area(N), s, rel_tol=1e-12)
        assert math.isclose(
            S.radial_integral(lambda t: math.exp(-t * t), N), math.pi ** (N / 2), rel_tol=1e-8
        )


def test_cor3_ball_volumes():
    """Об'єм кулі S_N R^N/N; список Шварца."""
    R = 1.3
    listed = [2, math.pi, 4 * math.pi / 3, math.pi**2 / 2, 8 * math.pi**2 / 15, math.pi**3 / 6]
    for N, c in enumerate(listed, start=1):
        assert math.isclose(S.radial_integral(lambda t: 1.0, N, R), c * R**N, rel_tol=1e-9)
        assert math.isclose(C.ball_volume(N) * R**N, c * R**N, rel_tol=1e-12)


@pytest.mark.parametrize("N", [1, 2, 3, 5])
def test_cor4_power_singularity(N):
    """∫_{ε<r<1} r^{−α} dx обмежений при ε → 0 ⇔ α < N."""

    def tail(alpha, eps):
        p = N - alpha
        return C.sphere_area(N) * (-math.log(eps) if p == 0 else (1 - eps**p) / p)

    assert tail(N - 0.5, 1e-12) < C.sphere_area(N) * 2.0001
    assert tail(N, 1e-12) > 27 * C.sphere_area(N)
    assert tail(N + 0.5, 1e-12) > 1e5


def test_lantern_formula_and_limits():
    """«Чобіт» Шварца: m = n → площа циліндра; m = n² → інша границя; m = n³ → ∞."""
    T = S.lantern_triangles(6, 7)
    direct = sum(C.triangle_area(*t) for t in T)
    assert len(T) == 2 * 6 * 7
    assert math.isclose(direct, S.lantern_area(6, 7), rel_tol=1e-10)
    assert np.allclose(np.hypot(T[..., 0], T[..., 1]), 1)  # усі вершини на циліндрі
    true = 2 * math.pi
    assert math.isclose(S.lantern_area(2000, 2000), true, rel_tol=1e-5)
    wrong = 2 * math.pi * math.sqrt(1 + math.pi**4 / 4)
    assert math.isclose(S.lantern_area(2000**2, 2000), wrong, rel_tol=1e-5)
    assert S.lantern_area(300**3, 300) > 1000


def test_problem_torus():
    """Задача: площа тора 4π²Rr."""
    a = S.surface_area(S.torus_chart(2.0, 0.7), TORUS)
    assert math.isclose(a, 4 * math.pi**2 * 2.0 * 0.7, rel_tol=1e-8)


def test_problem_paraboloid():
    """Задача: площа z = x² + y² над одиничним кругом = π(5√5 − 1)/6."""
    psi = lambda u: np.array([u[0] * math.cos(u[1]), u[0] * math.sin(u[1]), u[0] ** 2])  # noqa: E731
    a = S.surface_area(psi, [(0, 1), (0, 2 * math.pi)])
    assert math.isclose(a, math.pi * (5 * math.sqrt(5) - 1) / 6, rel_tol=1e-8)


def test_problem_viviani():
    """Задача (Вівіані): частина сфери x² + y² + z² = 1 всередині циліндра x² + y² = x має площу 2π − 4."""
    # у полярних координатах площини: dS = ρ dρ dφ / √(1 − ρ²), 0 < ρ < cos φ; дві половини z ≷ 0;
    # заміна ρ = cos φ · sin s прибирає особливість на межі
    pts, ws = S._gauss([(-math.pi / 2, math.pi / 2), (0, math.pi / 2)], 12, 6)
    total = 0.0
    for (ph, s), w in zip(pts, ws, strict=True):
        rho = math.cos(ph) * math.sin(s)
        total += w * rho / math.sqrt(1 - rho**2) * math.cos(ph) * math.cos(s)
    assert math.isclose(2 * total, 2 * math.pi - 4, rel_tol=1e-3)


def test_problem_newton_shell():
    """Задача (Ньютон): середнє 1/|x − p| по сфері радіуса R дорівнює 1/max(R, |p|)."""
    psi = S.sphere_chart(1.0)
    for p in (0.0, 0.5, 2.0):
        q = np.array([0, 0, p])
        v = S.surface_integral(lambda x, q=q: 1 / np.linalg.norm(x - q), psi, SPHERE)
        assert math.isclose(v / (4 * math.pi), 1 / max(1.0, p), rel_tol=1e-6)
