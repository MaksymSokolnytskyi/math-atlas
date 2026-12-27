"""Арнольд, §6: симетрії, однорідні й квазіоднорідні рівняння, подібність, інтегрувальний множник; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import symmetries as W
from mathkit.core.ode import residual, rk4
from mathkit.core.pushforward import jacobian, push_vector

RNG = np.random.default_rng(6)


def test_euler_field_symmetries():
    a = np.array([[1.0, 2.0], [0.3, -1.0]])
    x = RNG.normal(size=2)
    assert np.allclose(push_vector(lambda q: a @ q, x, x), a @ x)

    def bent(q):
        return q + 0.2 * q @ q * np.array([1.0, 0.0])

    assert not np.allclose(push_vector(bent, x, x), bent(x), atol=1e-3)


def test_lemma_straightening_the_group():
    # розтяги: u = ln x, v = y/x; група діє зсувом u
    x, y, s = 1.3, 0.4, 0.7
    before, after = (math.log(x), y / x), (math.log(math.exp(s) * x), y / x)
    assert after == pytest.approx((before[0] + s, before[1]))


def test_problem2_and_3_homogeneous_equations():
    xs = np.linspace(1.2, 2.5, 8)
    assert residual(lambda x: -x / (math.log(x) + 1), lambda x, y: y / x + y**2 / x**2, xs) < 1e-6
    for c in (-0.6, 0.2):
        assert (
            residual(
                lambda x, c=c: W.homogeneous_curve(x, c), lambda x, y: 2 * y / x + y**2 / x**2, xs
            )
            < 1e-6
        )
    # гомотетія переводить розв'язок у розв'язок
    s = 0.4
    assert np.allclose(
        math.exp(s) * W.homogeneous_curve(xs, 0.2),
        W.homogeneous_curve(math.exp(s) * xs, 0.2 * math.exp(-s)),
    )


def test_euler_identity():
    def f(x, y):
        return x**3 * y - 2 * x**2 * y**2

    assert W.euler_field(f, (1, 1), (0.7, 1.3)) == pytest.approx(4 * f(0.7, 1.3))

    def g(x, y):
        return x**2 * y + y**4

    assert W.euler_field(g, (3 / 8, 1 / 4), (0.7, 1.3)) == pytest.approx(g(0.7, 1.3))
    assert W.newton_degree([(2, 1), (0, 4)], 3 / 8, 1 / 4) == {1.0}


def test_problem1_quasihomogeneous():
    # dy/dx = −x/y³, ваги 2 і 1: перший інтеграл 2x² + y⁴ має вагу 4
    def slope(x, y):
        return -x / y**3

    s = 0.3
    assert slope(math.exp(2 * s) * 0.5, math.exp(s) * 0.8) == pytest.approx(
        math.exp(-s) * slope(0.5, 0.8)
    )
    xs, y = rk4(lambda x, y: slope(x, y), 0, 1.0, 0.5, 400)
    assert 2 * xs[-1] ** 2 + y[-1, 0] ** 4 == pytest.approx(1, abs=1e-9)


def test_blow_up_resolves_the_cusp():
    # x² = y³: карта x = uy дає u² = y — гладку криву, що дотикається вклеєного кола
    s = np.linspace(-1, 1, 11)
    x, y = s**3, s**2
    keep = s != 0
    assert np.allclose((x[keep] / y[keep]) ** 2, y[keep])
    # поверхня Мебіуса: після півоберту та сама точка з протилежним знаком
    assert np.allclose(W.moebius(0.4, 0.3), W.moebius(-0.4, 0.3 + math.pi))


def test_theorem_derivatives_under_scaling():
    a, b, s, k = 2.0, 0.7, 0.4, 3
    p = np.poly1d([1.0, -2.0, 0.5, 1.0, 3.0])
    # Φ(x) = e^{βs} φ(e^{−αs} x)
    scaled = np.poly1d(
        [c * math.exp(b * s) * math.exp(-a * s * (4 - i)) for i, c in enumerate(p.coeffs)]
    )
    x = 0.8
    assert np.polyder(scaled, k)(math.exp(a * s) * x) == pytest.approx(
        math.exp((b - k * a) * s) * np.polyder(p, k)(x)
    )


def test_problems_similarity():
    assert W.power_period(1, 1) == pytest.approx(2 * math.pi, rel=1e-3)
    assert W.power_period(3, 1) == pytest.approx(W.power_period(1, 1))
    assert W.power_period(3, 3) == pytest.approx(W.power_period(1, 3) / 3)
    assert W.power_period(1, 3) == pytest.approx(7.416, abs=0.01)
    lam = 2.3
    t = np.linspace(0, 5, 20)
    assert np.allclose(W.orbit(lam, 0.6, lam**1.5 * t), lam * W.orbit(1.0, 0.6, t))
    assert W.freezing_depth(1.0, 365) == pytest.approx(0.052, abs=0.001)


def test_prop_lie_multiplier():
    # dy/dx = y/x + y²/x² ⇔ x² dy − (xy + y²) dx = 0; симетрія — розтяги
    def p(x, y):
        return x * y + y**2

    def q(x, y):
        return x**2

    mu = W.lie_multiplier(p, q, lambda x, y: x, lambda x, y: y)
    for x, y in ((1.2, 0.7), (2.0, -1.1)):
        assert abs(W.curl(p, q, mu, x, y)) < 1e-6
        assert abs(W.curl(p, q, lambda x, y: 1.0, x, y)) > 0.1


def test_problem_laplace_and_cardano():
    h = 1e-3

    def laplacian(f, x):
        return sum(f(x + h * e) + f(x - h * e) - 2 * f(x) for e in np.eye(len(x))) / h**2

    assert abs(laplacian(lambda x: -math.log(np.linalg.norm(x)), np.array([0.6, 0.9]))) < 1e-4
    assert abs(laplacian(lambda x: 1 / np.linalg.norm(x), np.array([0.6, 0.9, -0.4]))) < 1e-4
    root = min(np.roots([1, 0, -3, -0.02]), key=abs).real
    assert root == pytest.approx(-2 / 3 * 0.01, abs=1e-6)


def test_task_blast():
    energy = W.blast_energy(130, 0.025)
    assert energy == pytest.approx(7.43e13, rel=0.01)
    assert energy / W.KILOTON == pytest.approx(17.7, abs=0.2)
    # показник степеня за знімками від 1 до 62 мс: теорія дає 2/5
    slope = math.log(185.0 / 36.3) / math.log(62 / 0.94)
    assert slope == pytest.approx(0.39, abs=0.01)


def test_task_moon():
    earth, moon = W.walking_limit(0.9), W.walking_limit(0.9, 1.62)
    assert (earth, moon) == pytest.approx((2.10, 0.85), abs=0.01)
    assert W.walking_limit(3.0) == pytest.approx(3.84, abs=0.01)
    # маятник: x → λx, t → √λ t переводить розв'язок у розв'язок
    _, a = rk4(lambda _, z: np.array([z[1], 9.81 / 1.0 * math.sin(z[0])]), 0, [0.1, 0.5], 0.6, 600)
    _, b = rk4(lambda _, z: np.array([z[1], 9.81 / 4.0 * math.sin(z[0])]), 0, [0.1, 0.25], 1.2, 600)
    assert np.allclose(a[:, 0], b[:, 0], atol=1e-9)


def test_task_chirp():
    mass = W.chirp_mass(35, 150, 0.2)
    assert mass == pytest.approx(27, abs=0.5)
    assert 2**1.2 * mass == pytest.approx(62, abs=1)
    tau = np.array([0.3, 0.03])
    f = W.chirp_frequency(tau, 30)
    assert f[1] / f[0] == pytest.approx(10**0.375)
    assert W.chirp_mass(f[0], f[1], 0.27) == pytest.approx(30)
    # da/dt = −K/a³ має розв'язок a⁴ = a₀⁴ − 4Kt
    assert (
        residual(
            lambda t: (1 - 4 * 0.2 * t) ** 0.25, lambda t, a: -0.2 / a**3, np.linspace(0, 1, 6)
        )
        < 1e-6
    )


def test_task_weight_decay():
    rate, decay = 0.1, 0.01
    target = (rate / (2 * decay)) ** 0.25
    assert target == pytest.approx(1.495, abs=0.001)
    ends = []
    for start in (0.7, 4.0):
        norms, turns = W.normalized_training(rate, decay, start, 6000, np.random.default_rng(1))
        ends.append(norms[-2000:].mean())
        assert turns[-2000:].mean() == pytest.approx(math.sqrt(2 * rate * decay), rel=0.03)
    assert ends == pytest.approx([target, target], rel=0.02)
    # градієнт функції степеня 0 перпендикулярний до w і має степінь −1

    def loss(w):
        u = w / np.linalg.norm(w)
        return np.array([u[0] ** 3 - u[1] * u[2]])

    w = RNG.normal(size=3)
    g = jacobian(loss, w)[0]
    assert g @ w == pytest.approx(0, abs=1e-8)
    assert np.allclose(jacobian(loss, 2 * w)[0], g / 2, atol=1e-8)
