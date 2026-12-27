"""Вінберг, гл. 12 §3: комутатор, приєднане представлення, SU₂ → SO₃; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import lie_brackets as B
from mathkit.core.constant_ode import expm
from mathkit.core.exponential_map import skew, turn

SO3 = [skew(e) for e in np.eye(3)]
SU2 = [
    np.array([[1j, 0], [0, -1j]]),
    np.array([[0, 1], [-1, 0]], complex),
    np.array([[0, 1j], [1j, 0]]),
]
SL2 = [np.array(m, float) for m in ([[1, 0], [0, -1]], [[0, 1], [0, 0]], [[0, 0], [1, 0]])]


def _random(seed, n=3):
    return np.random.default_rng(seed).normal(size=(n, n))


def test_prop1_group_commutator_is_second_order():
    a, b = _random(0), _random(1)
    gaps = []
    for t in (1e-2, 1e-3):
        g = B.group_commutator(expm(t * a), expm(t * b))
        gaps.append(np.abs((g - np.eye(3)) / t**2 - B.bracket(a, b)).max())
    assert gaps[1] < gaps[0] / 8


def test_thm1_examples():
    a, b = _random(2), _random(3)
    assert np.trace(B.bracket(a, b)) == pytest.approx(0)
    p, q = a - a.T, b - b.T
    assert np.allclose(B.bracket(p, q), -B.bracket(p, q).T)
    # симетричні матриці не замкнені: їхній комутатор кососиметричний
    s = B.bracket(a + a.T, b + b.T)
    assert np.allclose(s, -s.T)
    assert np.abs(s).max() > 0.1


def test_jacobi():
    a, b, c = _random(4), _random(5), _random(6)
    x = B.bracket
    assert np.allclose(x(x(a, b), c) + x(x(b, c), a) + x(x(c, a), b), 0)


def test_example3_cross_product():
    u, v = np.array([1.0, -2, 0.5]), np.array([0.3, 0.7, -1.1])
    assert np.allclose(B.bracket(skew(u), skew(v)), skew(np.cross(u, v)))
    assert np.allclose(B.ad(skew(u), SO3), skew(u))


def test_adjoint_is_a_representation():
    g, h = expm(skew([0.4, 1, -0.2])), expm(skew([-1.0, 0.3, 0.8]))
    assert np.allclose(B.adjoint(g @ h, SO3), B.adjoint(g, SO3) @ B.adjoint(h, SO3))
    a = skew([0.5, -0.1, 0.9])
    assert np.allclose(B.adjoint(expm(a), SO3), expm(B.ad(a, SO3)))


def test_problem4_nested_brackets():
    a, x = 0.5 * _random(7), _random(8)
    total, term = np.zeros((3, 3)), x
    for k in range(1, 40):
        total, term = total + term, B.bracket(a, term) / k
    assert np.allclose(expm(a) @ x @ expm(-a), total)


def test_example4_su2_covers_so3():
    rng = np.random.default_rng(9)
    for _ in range(5):
        c = rng.normal(size=3)
        g = expm(sum(x * e for x, e in zip(c, SU2, strict=True)))
        image = B.adjoint(g, SU2)
        assert np.allclose(image.imag, 0)
        assert np.allclose(image @ image.T, np.eye(3))
        assert np.linalg.det(image).real == pytest.approx(1)
        assert np.allclose(B.adjoint(-g, SU2), image)
    # повний оберт у просторі — це −E в SU₂
    assert np.allclose(expm(np.pi * SU2[0]), -np.eye(2))
    assert np.allclose(B.adjoint(expm(np.pi * SU2[0]), SU2), np.eye(3))


def test_problem6_sl2_preserves_a_form():
    form = np.array([[1, 0, 0], [0, 0, 0.5], [0, 0.5, 0]])
    g = expm(np.array([[0.3, 1.2], [-0.4, -0.3]]))
    a = B.adjoint(g, SL2)
    assert np.allclose(a.T @ form @ a, form)
    assert np.linalg.det(a) == pytest.approx(1)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_coning():
    tilt = math.radians(1)
    t = np.arange(2000) / 2000 / 50
    assert np.abs(np.mean([B.wobble(x, tilt, 50) for x in t], axis=0)).max() < 1e-9

    def drift(rate):
        return math.degrees(B.rotation_vector(B.gyro_track(tilt, 50, 1, rate))[2])

    assert drift(4000) == pytest.approx(2.74, abs=0.01)
    assert math.degrees(math.pi * 50 * tilt**2) == pytest.approx(2.74, abs=0.01)
    assert drift(100) == pytest.approx(0, abs=1e-6)
    assert drift(200) == pytest.approx(1.745, abs=1e-3)
    assert drift(1000) == pytest.approx(2.70, abs=0.01)


def test_task_ball():
    def loop(a):
        return B.rotation_vector(B.roll([(0, 0), (a, 0), (a, a), (0, a), (0, 0)]))

    assert loop(0.05)[2] == pytest.approx(-(0.05**2), rel=0.01)
    assert np.degrees(loop(0.5)).round(1).tolist() == [3.4, 3.4, -13.2]
    # дужки двох керувань породжують усі п'ять вимірів (координати + поворот)
    first, second = skew([0, 1, 0]), skew([-1, 0, 0])
    third = B.bracket(first, second)
    layers = [
        (1, 0, first),
        (0, 1, second),
        (0, 0, third),
        (0, 0, B.bracket(first, third)),
        (0, 0, B.bracket(second, third)),
    ]
    rows = [[x, y, *np.ravel(m)] for x, y, m in layers]
    assert np.linalg.matrix_rank(rows) == 5


def test_task_belt():
    for phase in np.linspace(0, 2 * np.pi, 9):
        assert np.allclose(B.belt(phase, 1), np.eye(3))
        assert np.allclose(B.belt(phase, 0), turn([0, 0, 2 * phase]))
    for s in np.linspace(0, 1, 7):
        assert np.allclose(B.belt(0, s), B.belt(2 * np.pi, s))
    # у SU₂ шлях «один оберт» іде від E до −E, «два» — замкнений
    assert np.allclose(expm(2 * np.pi * SU2[0]), np.eye(2))


def test_task_thomas():
    assert math.degrees(abs(B.wigner_angle((0.5, 0), (0, 0.5)))) == pytest.approx(8.21, abs=0.01)
    assert math.degrees(abs(B.wigner_angle((0.9, 0), (0, 0.9)))) == pytest.approx(42.9, abs=0.05)
    assert abs(B.wigner_angle((0.01, 0), (0, 0.01))) == pytest.approx(0.01**2 / 2, rel=1e-3)
    assert B.wigner_angle((0.3, 0), (0.6, 0)) == pytest.approx(0, abs=1e-12)
    kx = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], float)
    ky = np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]], float)
    j = np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], float)
    assert np.allclose(B.bracket(kx, ky), -j)
    split = (1 / 137.036) ** 4 * 510_998.95 / 32
    assert split / 4.135667e-15 / 1e9 == pytest.approx(10.95, abs=0.01)


def test_task_foucault():
    for latitude in (90, 50.45, 30, 0):
        lat = math.radians(latitude)
        points, plane = B.pendulum(lat)
        north = np.array([-math.sin(lat), 0, math.cos(lat)])
        east = np.array([0, 1, 0])
        turned = math.degrees(math.atan2(plane[-1] @ east, plane[-1] @ north))
        # за годинниковою стрілкою; проти неї — площа шапки 360°·(1 − sin φ)
        assert (turned - 360 * math.sin(lat) + 180) % 360 == pytest.approx(180, abs=0.01)
        assert np.allclose(np.einsum("ij,ij->i", points, plane), 0)
    rate = 360 * math.sin(math.radians(50.45)) / 23.934
    assert rate == pytest.approx(11.6, abs=0.01)
    assert 360 / rate == pytest.approx(31.0, abs=0.05)
