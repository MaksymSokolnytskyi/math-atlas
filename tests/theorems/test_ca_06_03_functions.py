"""Шабат, ч. 2, §3: єдиність, максимум і межа Шилова, підготовча теорема, спряжені радіуси, логарифмічна опуклість,
ряди Гартогса; багато згладжувачів, вирівнювання, ланцюжок каскадів, двовимірний фільтр."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import power_domains as D

unit = st.floats(-1, 1)


def _tangle(w, z):
    """Трикратний нуль за z при w = 0."""
    return np.exp(z) - 1 - z - z**2 / 2 - 0.4 * w * z - w / 6


# ── П. 6 ────────────────────────────────────────────────────────────────────────────────────


def test_zero_on_a_plane_and_on_the_real_plane():
    """z₁ − z̄₂ = 0 містить досить точок, z₂ = 0 — ні: ранг матриці одночленів у випадкових точках."""
    rng = np.random.default_rng(0)
    p = [(j, k) for j in range(4) for k in range(4) if j + k <= 3]
    z = rng.normal(size=60) + 1j * rng.normal(size=60)
    x, y = rng.normal(size=(2, 60))
    rank = lambda a, b: np.linalg.matrix_rank(np.array([a**j * b**k for j, k in p]).T)  # noqa: E731
    assert rank(x, y) == len(p) and rank(z, z.conj()) == len(p)
    assert rank(z, 0 * z) == 4


@settings(max_examples=30)
@given(st.lists(unit, min_size=6, max_size=6), st.floats(0.05, 0.99), st.floats(0.05, 0.99))
def test_maximum_grows_towards_the_corner(c, r, s):
    t = np.exp(2j * np.pi * np.arange(48) / 48)
    a, b = np.meshgrid(t, t)
    f = lambda a, b: np.abs(c[0] + c[1] * a + c[2] * b + c[3] * a * b + c[4] * a**2 + c[5] * b**2)  # noqa: E731
    fine = np.exp(2j * np.pi * np.arange(240) / 240)
    top = f(*np.meshgrid(fine, fine)).max()
    slack = sum(map(abs, c)) * 4 * np.pi / 240  # крок сітки
    assert f(r * a, s * b).max() <= top + slack


def test_peak_functions():
    rng = np.random.default_rng(1)
    q = rng.normal(size=(2, 3000)) + 1j * rng.normal(size=(2, 3000))
    q /= np.maximum(np.sqrt((np.abs(q) ** 2).sum(0)), 1)
    peak = np.array([0.6, 0.8j])
    assert np.abs(np.exp(peak.conj() @ q)).max() < math.e
    d = np.exp(2j * np.pi * rng.uniform(size=(2, 3000))) * rng.uniform(size=(2, 3000)) ** 0.1
    corner = np.exp([0.3j, 2j])
    assert np.abs(np.prod(1 + corner.conj()[:, None] * d, axis=0)).max() < 4


@settings(max_examples=40)
@given(st.floats(0, 0.6), st.floats(0, 6.28))
def test_weierstrass_preparation(r, t):
    w = r * np.exp(1j * t)
    c = D.weierstrass(_tangle, w, 2.2)
    assert len(c) == 4  # кількість нулів стала
    if r > 0.05:
        assert np.abs(_tangle(w, np.roots(c))).max() < 1e-8
    if r == 0:
        assert np.abs(c[1:]).max() < 1e-12


def test_coefficients_are_holomorphic_but_roots_are_not():
    t = np.exp(2j * np.pi * np.arange(64) / 64)
    c = np.array([D.weierstrass(_tangle, 0.5 * w, 2.2) for w in t])
    k = np.fft.fftfreq(64, 1 / 64)
    spectrum = np.abs(np.fft.fft(c, axis=0) / 64)
    assert (
        spectrum[k < 0].max() < 1e-10 and spectrum[0, 1:].max() < 1e-10
    )  # лише додатні степені, c_ν(0) = 0
    path = [np.roots(c[0])]
    for row in np.vstack([c, c[:1]]):
        r = list(np.roots(row))
        path.append(np.array([r.pop(int(np.argmin([abs(q - p) for q in r]))) for p in path[-1]]))
    assert np.abs(path[-1] - path[0]).max() > 1  # обхід переставив нулі


def test_generic_direction_is_needed():
    """f = z₁z₂ при z₁ = 0 тотожно нульова за z₂; після повороту осей — ні."""
    f = lambda a, b: a * b  # noqa: E731
    assert f(0, 0.7) == 0 and f(0.7 / 2**0.5, 0.7 / 2**0.5) != 0


# ── П. 7 ────────────────────────────────────────────────────────────────────────────────────


@given(st.integers(1, 60), st.integers(1, 60))
def test_conjugate_radii(n, m):
    x, y = D.balance(n, m)
    assert x + y + x * y == pytest.approx(1) and 0 < x < 1
    assert math.log(D.alignments(n, m)) <= D.growth(n, m)
    for q in (0.9 * x, min(1.1 * x, 0.99)):
        assert -n * math.log(q) - m * math.log((1 - q) / (1 + q)) >= D.growth(n, m) - 1e-9


def test_cauchy_hadamard():
    """lim sup |c_k r^k|^{1/|k|} = 1 на межі."""
    x, y = 0.3, 0.7 / 1.3
    top = [
        max(D.alignments(i, s - i) * x**i * y ** (s - i) for i in range(s + 1)) ** (1 / s)
        for s in (20, 80, 240)
    ]
    assert top[0] < top[1] < top[2] < 1 and top[2] > 0.98


@given(st.floats(0.05, 0.95), st.floats(0.05, 0.95), st.floats(0, 1))
def test_log_convexity(r, s, t):
    rim = lambda q: (1 - q) / (1 + q)  # noqa: E731
    a, b = r**t * s ** (1 - t), rim(r) ** t * rim(s) ** (1 - t)
    assert a + b + a * b <= 1 + 1e-12


def test_hull_of_two_bidiscs():
    corners = [(0.35, 0.9), (0.9, 0.35)]
    assert D.in_log_hull(corners, (0.55, 0.55)) and not D.in_log_hull(corners, (0.57, 0.57))
    assert 0.55**2 < 0.35 * 0.9 < 0.57**2


# ── П. 8 ────────────────────────────────────────────────────────────────────────────────────


def test_regrouping_enlarges_the_domain():
    """1/(1 − z₁ − z₂) у точці (−2, 1.5): кратний ряд розбігається, ряд Гартогса — ні."""
    a, b = -2.0, 1.5
    assert sum(b**m / (1 - a) ** (m + 1) for m in range(200)) == pytest.approx(1 / (1 - a - b))
    assert math.comb(60, 30) * abs(a) ** 30 * b**30 > 1e30


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_smoothers():
    largest = {}
    for count in (4, 10, 11, 12):
        poles = D.true_poles(D.merged(0.95, count), 0.95)
        assert abs(poles.mean() - 0.95) < 1e-13
        largest[count] = np.abs(poles).max()
    assert largest[4] == pytest.approx(0.9501, abs=1e-4)
    assert largest[10] == pytest.approx(0.985, abs=1e-3)
    assert largest[11] == pytest.approx(1.006, abs=1e-3)
    assert largest[12] == pytest.approx(1.033, abs=1e-3)
    x = np.ones(4000)
    assert D.cascade(x, 0.95, 12)[-1] == pytest.approx(1)
    assert D.expanded(x, 0.95, 4)[-1] == pytest.approx(1, abs=1e-8)
    assert np.abs(D.expanded(x, 0.95, 10)).max() < 2  # неточно, але без вибуху
    y = np.abs(D.expanded(x, 0.95, 12))
    assert y[500] > 1000
    # вихід росте саме з такою швидкістю, яку обіцяє найбільший полюс
    assert (y[3500:].max() / y[1500:2000].max()) ** (1 / 2000) == pytest.approx(
        largest[12], abs=1e-3
    )


def test_true_poles():
    assert np.allclose(
        np.sort(D.true_poles([1, -3, 2], 1.5)), [1, 2]
    )  # далекі корені — як звичайно
    assert np.array_equal(D.true_poles([1, -1, 0.25], 0.5), [0.5, 0.5])  # точно кратний корінь


def test_task_alignments():
    assert [D.alignments(n, n) for n in range(5)] == [1, 3, 13, 63, 321]
    assert math.log10(D.alignments(100, 100)) == pytest.approx(75.3, abs=0.05)
    assert D.growth(100, 100) / math.log(10) == pytest.approx(76.6, abs=0.05)
    rng = np.random.default_rng(0)

    def share(gap):
        return np.mean(
            [
                (np.diff(D.random_alignment(150, 150, rng, gap), axis=0).sum(1) == 2).sum() / 150
                for _ in range(8)
            ]
        )

    assert share(1.0) == pytest.approx(0.293, abs=0.04) and share(0.03) > 0.95


def test_task_gates():
    delay = {n: D.chain_delay(1000.0 ** (np.arange(1, n) / n), 1000.0) for n in range(1, 9)}
    assert (
        min(delay, key=delay.get) == 5
        and delay[1] == 1001
        and delay[5] == pytest.approx(24.9, abs=0.01)
    )
    wires = (3.0, 30.0, 3.0, 30.0)
    best = D.best_chain(4, 1000.0, wires)
    assert np.allclose(
        D.best_chain(4, 1000.0, wires, start=(500.0, 1.0, 300.0, 2.0)), best, rtol=1e-6
    )
    assert D.chain_delay(best, 1000.0, wires) == pytest.approx(33.53, abs=0.01)
    assert D.chain_delay(1000.0 ** (np.arange(1, 5) / 5), 1000.0, wires) == pytest.approx(
        36.1, abs=0.05
    )
    rng = np.random.default_rng(0)
    for _ in range(50):
        assert D.chain_delay(
            best * np.exp(0.3 * rng.normal(size=4)), 1000.0, wires
        ) >= D.chain_delay(best, 1000.0, wires)


@given(
    st.lists(st.floats(1, 900), min_size=3, max_size=3),
    st.lists(st.floats(1, 900), min_size=3, max_size=3),
)
def test_delay_is_convex_in_logarithms(p, q):
    p, q = np.array(p), np.array(q)
    value = lambda x: D.chain_delay(x, 1000.0, 5.0)  # noqa: E731
    assert value(np.sqrt(p * q)) <= (value(p) + value(q)) / 2 + 1e-9


@settings(max_examples=60, deadline=None)
@given(unit, unit, unit)
def test_task_filter(a, b, c):
    """Критерій чотирьох нерівностей проти прямої перевірки: корінь z₂ при |z₁| = 1."""
    margin = min(1 - c - abs(a + b), 1 + c - abs(a - b))
    if abs(margin) < 1e-3:
        return
    z = np.exp(2j * np.pi * np.arange(720) / 720)
    direct = abs(a) < 1 and (np.abs(b + c * z) < np.abs(1 - a * z)).all()
    assert D.is_stable(a, b, c) == bool(direct)


def test_filter_examples():
    assert (
        D.is_stable(0.6, 0.6, -0.36) and D.is_stable(0.45, 0.45, 0) and not D.is_stable(0.6, 0.6, 0)
    )
    h = D.impulse(0.6, 0.6, 0, 40)
    assert h[39, 0] < 1e-8 and h[39, 39] > 1e5
    assert h[10, 10] == pytest.approx(math.comb(20, 10) * 0.6**20)
    good = D.impulse(0.6, 0.6, -0.36, 60)
    assert good.sum() == pytest.approx(6.25) and 1 / D.smallest_on_torus(
        0.6, 0.6, -0.36
    ) == pytest.approx(6.25)
