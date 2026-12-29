"""Шабат, ч. 1, §11: автоморфізми, компактність, теорема Рімана (крок доведення, функція Гріна, пакування кіл);
квадратна лінія, задньокермовий велосипед, карта з монет, суміщення карт."""

import math

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st
from matplotlib.path import Path

from mathkit.core import riemann_map as R

inside = st.builds(lambda r, t: r * np.exp(1j * t), st.floats(0, 0.95), st.floats(0, 2 * math.pi))
ELL = np.array([-1 - 1j, 1 - 1j, 1, 0, 1j, -1 + 1j])
CENTRE = -0.45 - 0.45j
SQUARE = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j])


@pytest.fixture(scope="module")
def ell_map():
    return R.DiscMap(R.polygon_edge(ELL), CENTRE, 30, R.corner_poles(0, 1 + 1j, 1.0, 30))


# ── П. 36 ───────────────────────────────────────────────────────────────────────────────────


@given(inside, inside, st.floats(0, 6.28))
def test_three_parameters(a, b, alpha):
    move = lambda z: R.slide(np.exp(1j * alpha) * R.slide(z, a), -b)  # noqa: E731
    assert move(a) == pytest.approx(b, abs=1e-12)
    h = 1e-6 * (1 - abs(a))
    d = (move(a + h) - move(a - h)) / (2 * h)
    assert abs(np.angle(d * np.exp(-1j * alpha))) < 1e-5
    assert abs(move(np.exp(0.7j))) == pytest.approx(1)


@given(st.lists(inside, min_size=1, max_size=4), inside, inside)
def test_schwarz_pick(zeros, z, w):
    f = lambda q: np.prod([R.slide(q, a) for a in zeros])  # noqa: E731
    assert R.disc_distance(f(z), f(w)) <= R.disc_distance(z, w) + 1e-9
    if len(zeros) == 1:  # автоморфізм зберігає відстань
        assert R.disc_distance(f(z), f(w)) == pytest.approx(R.disc_distance(z, w), abs=1e-7)


# ── П. 37 ───────────────────────────────────────────────────────────────────────────────────


def test_bounded_inside_gives_convergence():
    z = 0.8 * np.exp(2j * np.pi * np.arange(200) / 200)
    assert np.abs(z**60).max() < 2e-6  # zⁿ → 0 усередині
    assert np.abs(np.exp(2j * np.pi * np.arange(200) / 200) ** 60).max() == pytest.approx(
        1
    )  # але не до краю
    x = np.linspace(
        0, 1, 2001
    )  # sin nx обмежені на прямій, але рівностепенева неперервність відсутня
    assert min(np.abs(np.sin(n * x) - np.sin(2 * n * x)).max() for n in (10, 40, 160)) > 1.5


def test_univalent_limit_may_be_constant():
    z = np.linspace(-0.9, 0.9, 50)
    assert np.abs(z / 1000).max() < 1e-3  # однолисті zₙ = z/n → 0


# ── П. 38 ───────────────────────────────────────────────────────────────────────────────────


@given(st.floats(0.01, 0.99))
def test_step_of_the_proof_stretches(b):
    gain = (1 + b) / (2 * math.sqrt(b))
    assert gain > 1
    root = lambda w: np.sqrt(R.slide(w, b) * -1 + 0j)  # noqa: E731
    h = lambda w: R.slide(root(w), root(0))  # noqa: E731
    e = 1e-6 * b
    assert abs(h(e) - h(-e)) / (2 * e) == pytest.approx(gain, rel=1e-5)


def test_iteration_approaches_the_riemann_map(ell_map):
    z = R.polygon_rays(ELL, CENTRE, 120, 300)
    size = np.abs(z).max() * 1.0001
    w, stretch, history = z / size, 1 / size, []
    for _ in range(150):
        w, gain = R.koebe_step(w)
        stretch *= gain
        history.append(stretch)
        assert gain > 1 and np.abs(w).max() < 1 + 1e-9
    assert (np.diff(history) > 0).all()
    assert ell_map.error < 1e-5 and 1 / stretch > ell_map.radius  # розтяг росте до найбільшого
    assert 1 / stretch == pytest.approx(ell_map.radius, rel=0.05)
    assert np.abs(w[:, 200] - ell_map(z[:, 200] + CENTRE)).max() < 0.05


def test_extremal_property(ell_map):
    rng = np.random.default_rng(0)
    best = 1 / ell_map.radius
    for _ in range(20):  # інші однолисті функції в круг розтягують центр менше
        a = 0.9 * math.sqrt(rng.uniform()) * np.exp(2j * np.pi * rng.uniform())
        assert (1 - abs(a) ** 2) * best < best or abs(a) < 1e-9
    assert 1 / np.abs(R.polygon_edge(ELL) - CENTRE).max() < best


@settings(max_examples=10, deadline=None)
@given(st.floats(-0.6, 0.6), st.floats(-0.6, 0.6))
def test_green_map_of_a_square(x, y):
    f = R.DiscMap(R.polygon_edge(SQUARE), complex(x, y), 40)
    assert f.error < 1e-4
    assert np.abs(np.abs(f(R.polygon_edge(SQUARE, 37))) - 1).max() < 1e-3
    gap = 1 - max(abs(x), abs(y))
    assert gap <= f.radius <= 4 * gap  # теорема Кебе про чверть


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_square_line():
    f = R.DiscMap(R.polygon_edge(10 * SQUARE), 0, 40)
    assert f.radius == pytest.approx(10.787, abs=0.001)
    rod = f.radius * math.exp(-50 / 60)
    assert 2 * rod == pytest.approx(9.38, abs=0.01)
    ring = rod * np.exp(2j * np.pi * np.arange(90) / 90)
    level = -60 * np.log(np.abs(f(ring)))
    assert np.ptp(level) < 1.1 and level.mean() == pytest.approx(
        50, abs=0.05
    )  # круглий стрижень — майже лінія рівня
    assert 10 < f.radius < 10 * math.sqrt(2)


def test_task_bicycle():
    pole = math.sqrt(9.81)
    assert R.sensitivity_floor(pole, 5 / 0.5) == pytest.approx(1.91, abs=0.01)
    assert R.sensitivity_floor(pole, 2 / 0.5) > 8
    assert 0.5 * 3 * pole == pytest.approx(4.7, abs=0.01) and R.sensitivity_floor(
        pole, 3 * pole
    ) == pytest.approx(2)
    y = 1j * np.linspace(-200, 200, 4001)
    zero = 10.0
    floor = R.sensitivity_floor(pole, zero)
    ideal = floor * (y - pole) / (y + pole)  # найкраща S: стала за модулем на уявній осі
    assert np.allclose(np.abs(ideal), floor) and floor * (zero - pole) / (
        zero + pole
    ) == pytest.approx(1)


def test_task_coins(ell_map):
    path = Path(np.c_[ELL.real, ELL.imag])
    errors = []
    for step in (0.12, 0.05):
        c = R.Coins(lambda q: path.contains_point((q.real, q.imag)), step, CENTRE, 2.5)
        centre, size = c.circles()
        assert not np.isnan(c.points).any()
        assert (
            np.abs(np.abs(centre[c.inner :]) + size[c.inner :] - 1).max() < 1e-9
        )  # крайні торкаються кола
        gaps = np.abs(
            np.abs(centre[c.ring] - centre[: c.inner, None]) - size[c.ring] - size[: c.inner, None]
        )
        assert gaps.max() < 1e-6  # сусіди торкаються сусідів
        errors.append(
            math.sqrt((np.abs(c.points[: c.inner] - ell_map(c.spots[: c.inner])) ** 2).mean())
        )
    assert errors[1] < errors[0] < 0.03 and errors[1] < 0.02


@settings(max_examples=15, deadline=None)
@given(inside, st.floats(0, 6.28), st.integers(0, 1000))
def test_task_maps(a, turn, seed):
    assume(abs(a) < 0.8)
    rng = np.random.default_rng(seed)
    z = np.sqrt(rng.uniform(0.02, 0.75, 7)) * np.exp(2j * np.pi * rng.uniform(0, 1, 7))
    w = np.exp(1j * turn) * R.slide(z, a)
    a1, t1 = R.fit_automorphism(z, w)
    assert np.abs(np.exp(1j * t1) * R.slide(z, a1) - w).max() < 1e-5
    # двох міток з відстанню досить, щоб виявити, що карти не конформно однакові
    assert R.disc_distance(z[0], z[1]) == pytest.approx(R.disc_distance(w[0], w[1]), abs=1e-9)


def test_exercises():
    f = lambda z: (z * z - 1j) / (z * z + 1j)  # noqa: E731
    r, t = np.meshgrid(np.linspace(0.1, 9, 30), np.linspace(0.01, np.pi / 2 - 0.01, 30))
    assert (np.abs(f(r * np.exp(1j * t))) < 1).all() and abs(f(np.exp(1j * np.pi / 4))) < 1e-12
    e = 1e-6
    p = np.exp(1j * np.pi / 4)
    assert abs(f(p + e) - f(p - e)) / (2 * e) == pytest.approx(1, rel=1e-6)  # конформний радіус 1
    strip = lambda z: (np.exp(z) - 1) / (np.exp(z) + 1)  # noqa: E731
    assert abs(strip(e) - strip(-e)) / (2 * e) == pytest.approx(0.5) and abs(strip(3 + 1.57j)) < 1
