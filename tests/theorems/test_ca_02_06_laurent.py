"""Шабат, ч. 1, §6: ряди Лорана в кільцях, зв'язок із рядами Фур'є, типи особливих точок, теорема Сохоцького,
лишки й повна сума лишків, лема Жордана; задачі автора; відлуння, домішка, черга, частотна модуляція."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import laurent as L
from mathkit.core import power_series as P
from mathkit.core.cauchy import circle, contour_integral
from mathkit.core.residues import laurent, residue

part = st.floats(-2, 2)
points = st.builds(complex, part, part)
RING = np.exp(1j * np.linspace(0, 2 * np.pi, 1441))


# ── П. 23 ───────────────────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("radius", [0.3, 0.8, 1.2, 1.8, 2.5, 9.0])
def test_three_rings_of_the_example(radius):
    n = np.arange(-6, 7)
    f = lambda z: 1 / ((z - 1) * (z - 2))  # noqa: E731
    if radius < 1:
        want = np.where(n >= 0, 1 - 0.5 ** (n + 1.0), 0)
    elif radius < 2:
        want = np.where(n < 0, -1, -(0.5 ** (n + 1.0)))
    else:
        want = np.where(n < 0, 0.5 ** (n + 1.0) - 1, 0)
    assert np.allclose(laurent(f, 0, radius, n, 2048), want, atol=1e-8)
    assert np.allclose(L.ring_series([1, 2], [-1, 1], radius, -6, 6), want)


@given(st.floats(0.6, 1.7), st.integers(-6, 6))
def test_cauchy_inequalities_in_a_ring(rho, n):
    f = lambda z: np.exp(z) + np.exp(1 / z)  # noqa: E731
    top = np.abs(f(rho * circle(400))).max()
    assert abs(laurent(f, 0, 1.0, [n])[0]) <= top / rho**n * (1 + 1e-9)


@given(st.floats(-0.9, 0.9).filter(lambda a: abs(a) > 0.05))
def test_fourier_series_is_a_laurent_series(a):
    t = 2 * np.pi * np.arange(1024) / 1024
    signal = a * np.sin(t) / (1 - 2 * a * np.cos(t) + a * a)
    n = np.arange(1, 9)
    assert np.allclose(2 * (signal * np.sin(n[:, None] * t)).mean(-1), a**n, atol=1e-9)
    f = lambda z: (1 / (1 - a * z) - 1 / (1 - a / z)) / 2j  # noqa: E731
    assert np.allclose(f(np.exp(1j * t)), signal)


def test_a_jump_leaves_no_ring():
    t = 2 * np.pi * (np.arange(200_000) + 0.5) / 200_000
    n = np.arange(1, 40)
    b = [2 * ((np.pi - t) / 2 * np.sin(k * t)).mean() for k in n]
    assert np.allclose(b, 1 / n, atol=1e-6)
    assert (1 / n[-1]) ** (1 / n[-1]) > 0.9  # корінь n-го степеня прямує до 1


# ── П. 24 ───────────────────────────────────────────────────────────────────────────────────


def test_types_by_limits():
    z = 1e-3 * circle(12)
    assert np.allclose(np.sin(z) / z, 1, atol=1e-6)
    assert np.abs(1 / z**2).min() > 1e5
    w = np.exp(1 / z)
    assert np.abs(w).max() > 1e300 and np.abs(w).min() < 1e-300


def test_types_by_principal_parts():
    n = np.arange(-6, 0)
    assert np.allclose(laurent(lambda z: np.sin(z) / z, 0, 1.0, n), 0, atol=1e-12)
    pole = laurent(lambda z: np.cos(z) / z**3, 0, 1.0, n)
    assert np.allclose(pole, [0, 0, 0, 1, 0, -0.5], atol=1e-12)
    full = laurent(lambda z: np.exp(1 / z), 0, 1.0, n)
    assert np.allclose(full, [1 / math.factorial(-k) for k in n])


@given(points.filter(lambda a: abs(a) > 0.05), st.integers(5, 400))
def test_sokhotski_for_the_exponential(a, k):
    z = 1 / (np.log(a) + 2j * np.pi * k)  # e^{1/z} = a в як завгодно малих точках
    assert abs(z) < 1 / (6 * k - 6) and np.exp(1 / z) == pytest.approx(a, rel=1e-9)


def test_natural_boundary():
    def f(z, terms=60):
        total = 0
        for _ in range(terms):
            total, z = total + z, z * z
        return total

    x = np.array([0.9, 0.999, 0.99999])
    for k in (1, 3, 5):  # уздовж радіусів до двійкових точок e^{2πik/8}
        v = np.abs(f(x * np.exp(2j * np.pi * k / 8)))
        assert v[0] < v[1] < v[2] and v[2] > 10
    z = 0.8 * np.exp(0.3j)
    assert f(z) == pytest.approx(z + f(z * z))


def test_rational_function_from_its_principal_parts():
    f = lambda z: (z**4 + 1) / ((z - 1) ** 2 * (z + 2))  # noqa: E731
    a = laurent(f, 1, 0.5, [-2, -1])
    b = residue(f, -2, 0.5)
    c = laurent(f, 0, 5, [0, 1], 512)
    for z in (0.3j, 4 + 1j):
        assert f(z) == pytest.approx(
            a[0] / (z - 1) ** 2 + a[1] / (z - 1) + b / (z + 2) + c[0] + c[1] * z
        )


# ── П. 25 ───────────────────────────────────────────────────────────────────────────────────


def test_residue_formulas():
    assert residue(lambda z: np.exp(z) / np.sin(z), 0, 0.5) == pytest.approx(1)  # φ(a)/ψ'(a)
    assert residue(lambda z: np.exp(2 * z) / z**3, 0, 0.5) == pytest.approx(2)  # (e^{2z})''/2
    assert residue(lambda z: np.sin(z) / z, 0, 0.5) == pytest.approx(0, abs=1e-12)


@given(st.lists(points, min_size=2, max_size=4), points)
def test_all_residues_sum_to_zero(poles, c):
    gaps = [abs(p - q) for i, p in enumerate(poles) for q in poles[:i]]
    if min(gaps) < 0.3:
        return
    f = lambda z: (z + c) / np.prod([z - p for p in poles], axis=0)  # noqa: E731
    inside = sum((p + c) / np.prod([p - q for q in poles if q != p]) for p in poles)
    assert inside == pytest.approx(1 if len(poles) == 2 else 0, abs=1e-8)
    assert contour_integral(f, 9 * RING) / (2j * np.pi) == pytest.approx(inside, abs=1e-6)


def test_eight_double_poles():
    f = lambda z: 1 / (z**8 + 1) ** 2  # noqa: E731
    assert abs(contour_integral(f, 2 * RING)) < 1e-12
    roots = np.exp(1j * np.pi * (2 * np.arange(8) + 1) / 8)
    assert abs(residue(f, roots[0], 0.1)) > 0.05
    assert abs(sum(residue(f, a, 0.1) for a in roots)) < 1e-10


@pytest.mark.parametrize("t", [-2.0, -0.5, 0.0, 0.5, 2.0])
def test_final_integral(t):
    if t:
        u = np.linspace(-0.5, 0.5, 200_001)[1:-1]  # x = tg πu, вага 1/(1 + x²) стає сталою
        value = np.pi * (np.exp(1j * t * np.tan(np.pi * u))).mean()
        assert value == pytest.approx(np.pi * math.exp(-abs(t)), abs=2e-3)
    assert 2j * np.pi * residue(
        lambda z: np.exp(1j * abs(t) * z) / (1 + z * z), 1j, 0.5
    ) == pytest.approx(np.pi * math.exp(-abs(t)))


@given(st.floats(0.1, 5), st.floats(1, 60))
def test_jordan_lemma(rate, radius):
    s = np.linspace(0, np.pi, 4001)
    values = np.exp(-rate * radius * np.sin(s))
    assert (np.sin(s[:2001]) >= 2 / np.pi * s[:2001] - 1e-12).all()
    integral = radius * values.mean() * np.pi
    assert integral <= np.pi / rate * (1 + 1e-3) + radius * 1e-3


# ── Задачі автора ───────────────────────────────────────────────────────────────────────────


@given(st.lists(points, min_size=2, max_size=6))
def test_author_5_zero_free_disk(c):
    c = np.round(c, 3)
    if abs(c[0]) < 0.05 or max(map(abs, c[1:])) < 0.05:
        return
    top = np.abs(np.polyval(c[::-1], circle(600))).max()
    roots = np.roots(c[::-1])
    assert (np.abs(roots) >= abs(c[0]) / (abs(c[0]) + top) * (1 - 1e-6)).all()


def test_author_11_and_13():
    f = lambda z, n: 0.5**n * np.exp(z / 2)  # noqa: E731  # n-та похідна e^{z/2}
    assert sum(f(0, n) for n in range(60)) == pytest.approx(2)
    root = np.roots([-2, 6, -7, 1])  # 2(1 − τ)³ = 1 + τ
    tau = root[np.abs(root.imag) < 1e-9].real[0]
    assert tau == pytest.approx(0.1648, abs=1e-4)
    slope = lambda z: 2 - (1 + z) / (1 - z) ** 3  # noqa: E731  # похідна 2z − z/(1 − z)²
    assert slope(tau) == pytest.approx(0, abs=1e-9)
    assert np.abs(slope(0.99 * tau * circle(200))).min() > 0


# ── Практичні задачі ────────────────────────────────────────────────────────────────────────


def test_task_echo():
    h = L.two_sided_inverse([1, 2.5, 1], 6, 6)
    m = np.arange(-6, 7)
    want = np.where(m > 0, -4 / 3 * (-0.5) ** np.abs(m), -1 / 3 * (-0.5) ** np.abs(m))
    assert np.allclose(h, want)
    assert (L.two_sided_inverse([1, 2.5, 1], 40, 40) ** 2).sum() == pytest.approx(20 / 27)
    rng = np.random.default_rng(3)
    x = rng.choice([-1.0, 1.0], 300)
    y = np.convolve(x, [1, 2.5, 1])[:300] + 0.05 * rng.standard_normal(300)
    guess = np.array([(h * y[n - 6 : n + 7]).sum() for n in range(6, 294)])
    assert (np.sign(guess) == x[6:294]).all()
    assert abs(L.causal_inverse([1, 2.5, 1], y)[30] - x[30]) > 1e5


@given(st.floats(0.3, 4))
def test_task_impurity(strength):
    energy, z = L.bound_level(strength)
    n = np.arange(0, 5)
    green = laurent(lambda w: 1 / (energy - w - 1 / w), 0, 1.0, n, 4096)
    assert np.allclose(green, z**n / math.sqrt(energy**2 - 4), rtol=1e-6)
    assert strength * green[0].real == pytest.approx(1)
    level, state = np.linalg.eigh(L.chain(60, strength))
    assert level[-1] == pytest.approx(energy, abs=1e-6) and level[-2] < 2
    assert abs(state[61, -1] / state[60, -1]) == pytest.approx(z, abs=1e-6)


@pytest.mark.parametrize(
    ("rate", "batch", "pole", "buffer"), [(0.8, 1, 1.53855, 49), (0.16, 5, 1.08999, 240)]
)
def test_task_queue(rate, batch, pole, buffer):
    z = L.queue_pole(rate, batch)
    assert z == pytest.approx(pole, abs=1e-5) and z == pytest.approx(
        math.exp(rate * (z**batch - 1))
    )
    q = L.queue_distribution(rate, batch)
    assert q.sum() == pytest.approx(1)
    tail = q[::-1].cumsum()[::-1]
    assert tail[30] == pytest.approx(float(L.queue_tail(rate, batch, 30)), rel=1e-3)
    assert L.queue_tail(rate, batch, buffer) < 1e-9 < L.queue_tail(rate, batch, buffer - 1)


def test_task_radio():
    j = L.side_lines(5, 40)
    n = np.arange(41)
    series = [
        sum(
            (-1) ** m / (math.factorial(m) * math.factorial(m + k)) * 2.5 ** (2 * m + k)
            for m in range(40)
        )
        for k in n
    ]
    assert np.allclose(j, series, atol=1e-12)
    assert j[0] ** 2 + 2 * (j[1:] ** 2).sum() == pytest.approx(1)
    assert [L.occupied(b, 0.98) for b in (1, 5, 20)] == [2, 6, 21]
    assert j[0] ** 2 + 2 * (j[1:7] ** 2).sum() == pytest.approx(0.9936, abs=1e-4)
    assert (np.abs(j[6:]) <= L.side_bound(5, n[6:]) + 1e-14).all()
    t = np.linspace(0, 2 * np.pi, 50)
    z = np.exp(1j * t)
    total = j[0] + sum(j[k] * (z**k + (-1) ** k * z ** (-k)) for k in range(1, 41))
    assert np.allclose(total, np.exp(5j * np.sin(t)))


def test_exercises():
    assert np.allclose(
        laurent(lambda z: z**2 * np.exp(1 / z), 0, 1.0, [2, 1, 0, -1, -2]),
        [1, 1, 1 / 2, 1 / 6, 1 / 24],
    )
    assert residue(lambda z: 1 / (z * (1 - np.cos(z))), 0, 1) == pytest.approx(1 / 6)
    assert contour_integral(lambda z: z**9 / (z**10 - 1), 2 * RING) == pytest.approx(2j * np.pi)
    t = 2 * np.pi * np.arange(400) / 400
    assert (1 / (5 - 4 * np.cos(t))).mean() * 2 * np.pi == pytest.approx(2 * np.pi / 3)
    assert P.zero_order(lambda z: 1 - np.cos(z), 0) == 2
