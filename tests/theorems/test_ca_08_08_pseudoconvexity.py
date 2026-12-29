"""Шабат, ч. 2, §8: форма й визначник Леві, плюрисубгармонічність, принцип неперервності; задачі про
затримки, квантову швидкість, межу передбачення та сідла."""

from itertools import pairwise, product

import numpy as np
import pytest

from mathkit.core import pseudoconvexity as P

A = np.array([[-0.5, -0.3], [0.4, 0.1]])
B = np.array([[[-0.4, -0.1], [0, -0.3]], [[0.2, -0.4], [-0.1, 0]]])


def test_taylor_coefficient():
    """φ(z) = 2Re L + Re K + H + o(|z|²): перед H стоїть 1, а не 1/2."""
    phi = lambda z: np.real(z[0]) + np.abs(z[0]) ** 2 + 3 * np.abs(z[1]) ** 2 + np.real(z[0] * z[1])  # noqa: E731
    g, h, k = P.wirtinger(phi, [0, 0])
    w = np.array([0.02 + 0.01j, -0.01 + 0.03j])
    series = 2 * (g @ w).real + (w @ k @ w).real + (w @ h @ w.conj()).real
    assert series == pytest.approx(phi(w), abs=1e-9)


def test_levi_examples():
    """Трубчаста область: −ψ″/16; область Гартогса: −ψΔ(ln ψ)/16 (у книзі 1/4)."""
    tube = lambda z: np.real(z[1]) - np.cos(np.real(z[0]))  # noqa: E731
    x = 0.4
    assert P.levi_determinant(tube, [x + 0.3j, np.cos(x) - 1j]) == pytest.approx(
        np.cos(x) / 16, rel=1e-4
    )
    psi = lambda z: np.exp(-0.3 * abs(z) ** 2) + 0.2 * np.real(z) ** 2  # noqa: E731
    a, h = 0.4 + 0.3j, 1e-3
    laplace = (
        sum(np.log(psi(a + d)) for d in (h, -h, 1j * h, -1j * h)) - 4 * np.log(psi(a))
    ) / h**2
    value = P.levi_determinant(lambda z: abs(z[1]) - psi(z[0]), [a, psi(a) * np.exp(0.7j)])
    assert value == pytest.approx(-psi(a) * laplace / 16, rel=1e-4)


def test_levi_on_tangent():
    ball = lambda z: np.sum(np.abs(z) ** 2) - 1  # noqa: E731
    assert P.levi_on_tangent(ball, [0.6, 0.8j]) == pytest.approx(1, abs=1e-5)
    assert P.levi_on_tangent(lambda z: -ball(z), [0.6, 0.8j]) == pytest.approx(-1, abs=1e-5)


def test_mean_value():
    """ln|f| плюрисубгармонічна; max(0, Re z₁) має локальний максимум на −Re z₁ > 0 і не є сталою."""
    f = lambda z: np.log(np.abs(z[0] ** 2 + z[1] - 0.3) + 1e-300)  # noqa: E731
    rng = np.random.default_rng(0)
    for _ in range(50):
        z, w = (rng.normal(size=(2, 2)) @ [1, 1j] for _ in range(2))
        assert f(z) <= P.circle_mean(f, z, w, 0.7) + 1e-2
    g = lambda z: max(0.0, np.real(z[0]))  # noqa: E731
    assert g(np.array([-1, 0])) == g(np.array([-1.3 + 0.2j, 0.1])) == 0 < g(np.array([1, 0]))


def test_distance_function():
    """−ln відстані до межі: у бікрузі мішана форма невід'ємна, у кулі без кулі — ні."""

    def bidisc(z):
        return -np.log(1 - np.abs(z).max())

    def shell(z):
        return -np.log(np.linalg.norm(z) - 0.5)

    assert np.linalg.eigvalsh(P.wirtinger(bidisc, [0.6 + 0.1j, 0.2])[1])[0] > -1e-6
    assert np.linalg.eigvalsh(P.wirtinger(shell, [0.5, 0.4j])[1])[0] < -0.1


def test_task_delays():
    assert P.radius(A + B[0] + B[1]) == pytest.approx(0.616, abs=1e-3)
    assert P.radius(P.with_delays(A, B, (0, 1))) > 1.02
    assert P.torus_radius(A, B).max() == pytest.approx(1.1, abs=0.01)
    quiet = 0.85 * B  # послаблені зв'язки: ρ < 1 на всьому торі
    assert P.torus_radius(A, quiet).max() < 1
    assert all(P.radius(P.with_delays(A, quiet, d)) < 1 for d in product(range(7), repeat=2))


def test_radius_inside_the_polydisc():
    rng = np.random.default_rng(1)
    z = np.sqrt(rng.uniform(size=(3000, 2))) * np.exp(2j * np.pi * rng.uniform(size=(3000, 2)))
    inside = P.radius(A + z[:, 0, None, None] * B[0] + z[:, 1, None, None] * B[1]).max()
    assert inside <= P.torus_radius(A, B, 120).max() + 1e-3


def test_task_speed():
    psi = np.array([1, 0j])
    straight, tilted = (
        np.tensordot(n, P.PAULI, 1) / 2 for n in ((1, 0, 0), (np.sqrt(0.5), 0, np.sqrt(0.5)))
    )
    for h, spread in ((straight, 0.5), (tilted, np.sqrt(0.125))):
        assert P.fubini_study(psi, -1j * h @ psi) == pytest.approx(spread**2)
        for t in np.linspace(0, np.pi, 30):
            assert P.angle(psi, P.evolve(h, psi, [t])[0]) <= spread * t + 1e-7
    assert P.angle(psi, P.evolve(straight, psi, [np.pi])[0]) == pytest.approx(np.pi / 2)
    assert P.angle(psi, P.evolve(tilted, psi, [np.pi])[0]) == pytest.approx(np.pi / 4)


def test_fubini_study_is_the_levi_form():
    z, w = np.array([1 + 0.5j, -0.3j]), np.array([0.2, 1 - 1j])
    h = P.wirtinger(lambda q: np.log(np.sum(np.abs(q) ** 2)), z)[1]
    assert (w @ h @ w.conj()).real == pytest.approx(P.fubini_study(z, w), rel=1e-5)
    assert P.fubini_study(z, (2 - 3j) * z) == pytest.approx(0, abs=1e-12)


def test_task_forecast():
    s = P.spectrum(2 * np.pi * np.arange(4096) / 4096)
    bound = P.geometric_mean(s)
    errors = [P.prediction_error(s, range(1, p + 1)) for p in (0, 1, 2, 4, 8, 32)]
    assert errors[0] == pytest.approx(s.mean())
    assert all(a > b for a, b in pairwise(errors))
    assert bound < errors[-1] < 1.02 * bound


def test_forecast_in_two_dimensions():
    """Пікселі: межа правильна й для чверті площини, але досягає її лише півплощина."""
    s = P.grid_spectrum()
    bound = P.geometric_mean(s)
    quarter = [(i, j) for i in range(7) for j in range(7) if (i, j) != (0, 0)]
    half = [(i, j) for i in range(7) for j in range(-6, 7) if (i, j) > (0, 0)]
    a, b = P.prediction_error(s, quarter), P.prediction_error(s, half)
    assert bound < b < 1.01 * bound < 1.02 * bound < a


def test_task_saddles():
    indices = []
    for k in range(12):
        e = P.Energy(np.random.default_rng(k))
        points = e.critical_points(np.random.default_rng(k + 100), 25)
        indices += [int((np.linalg.eigvalsh(e.hessian(q)) < 0).sum()) for q in points]
    assert max(indices) <= 2 and {0, 1} <= set(indices)


def test_morse_count():
    """Мінімуми − сідла з одним напрямком + сідла з двома = 1 (ейлерова характеристика ℂ²)."""
    e = P.Energy(np.random.default_rng(0))
    points = e.critical_points(np.random.default_rng(100), 40)
    count = np.bincount([(np.linalg.eigvalsh(e.hessian(q)) < 0).sum() for q in points], minlength=3)
    assert count.tolist() == [4, 3, 0] and count[0] - count[1] + count[2] == 1


def test_radius_of_convergence_is_not_enough():
    """Ряд Σ z wᵐ: радіус збіжності за коефіцієнтами — 1 при z ≠ 0 і ∞ у самій точці z = 0."""

    def log_radius(z, order=20_000):  # −ln|g_m|/m, g_m = z
        return np.inf if z == 0 else -np.log(abs(z)) / order

    assert log_radius(0) == np.inf
    assert all(abs(log_radius(d)) < 1e-2 for d in (1e-9, 1e-30, 1e-60j))
