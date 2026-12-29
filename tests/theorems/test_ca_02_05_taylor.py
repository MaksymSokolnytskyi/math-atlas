"""Шабат, ч. 1, §5: ряд Тейлора, нерівності Коші, радіус збіжності, поведінка на межі, Морера, порядок нуля,
теорема Вейєрштрасса, теорема Рунге; комета, полімер, розв'язувач, запис на диск."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import path_integrals as I
from mathkit.core import power_series as P
from mathkit.core.cauchy import circle, contour_integral

part = st.floats(-2, 2)
points = st.builds(complex, part, part)


def coefficients(f, a, r, count, n=256):
    """(3) п. 19: cₙ як інтеграл по колу радіуса r."""
    return np.fft.fft(f(a + r * circle(n)))[:count] / n / r ** np.arange(count)


# ── П. 19 ───────────────────────────────────────────────────────────────────────────────────


@given(points, st.floats(0.3, 1.5))
def test_taylor_coefficients_do_not_depend_on_the_radius(a, r):
    want = np.exp(a) / np.array([math.factorial(k) for k in range(8)])
    assert np.allclose(coefficients(np.exp, a, r, 8), want, atol=1e-9 * max(1, r**-8.0) * 10)


@given(st.lists(points, min_size=1, max_size=9), st.floats(0.3, 2))
def test_cauchy_inequalities(c, r):
    top = np.abs(np.polyval(c[::-1], r * circle(512))).max()
    assert all(abs(x) <= top / r**k * (1 + 1e-9) + 1e-9 for k, x in enumerate(c))


@pytest.mark.parametrize(
    ("root", "radius"), [(lambda n: 1 / n, math.inf), (lambda n: 1.0, 1), (lambda n: float(n), 0)]
)
def test_radii_of_the_three_examples(root, radius):
    value = 1 / root(1e9)
    assert value == pytest.approx(1) if radius == 1 else (value > 1e8 if radius else value < 1e-8)


def test_upper_limit_is_needed():
    # cₙ = 2ⁿ для парних n, 1 для непарних: звичайної границі немає, R = 1/2
    roots = [2.0 if n % 2 == 0 else 1.0 for n in range(1, 60)]
    assert max(roots[-10:]) == 2
    z = 0.49
    s = np.cumsum([((2.0 if n % 2 == 0 else 1.0) * z) ** n for n in range(3000)])
    assert s[-1] == pytest.approx(1 / (1 - 4 * z * z) + z / (1 - z * z))


def test_three_series_on_the_circle():
    n = np.arange(1, 200_001)
    for angle in (0.5, 2.0, math.pi):
        z = np.exp(1j * angle)
        s = np.cumsum(z**n / n)
        assert s[-1] == pytest.approx(-np.log(1 - z), abs=1e-4)
        assert abs(np.cumsum(z ** n[:5000])[-1] - np.cumsum(z ** n[:5000])[-2]) == pytest.approx(1)
    assert np.cumsum(1 / n)[-1] > 12  # у точці 1 — розбіжність
    assert (1 / n**2).sum() == pytest.approx(math.pi**2 / 6, abs=1e-5)


def test_derivative_of_the_dilogarithm_blows_up():
    # f(z) = Σ zⁿ/n² збігається на всьому колі, але f'(x) = −ln(1 − x)/x → ∞
    slopes = [-math.log(1 - x) / x for x in (0.9, 0.999, 0.999999)]
    assert slopes[0] < slopes[1] / 2 and slopes[2] > 13
    n = np.arange(1, 4000)
    assert (0.9 ** (n - 1) / n).sum() == pytest.approx(slopes[0])


# ── П. 20 ───────────────────────────────────────────────────────────────────────────────────


def test_morera_needs_continuity():
    spike = lambda z: (np.asarray(z) == 0.25).astype(complex)  # noqa: E731
    t = np.array([0, 1, 0.3 + 0.9j])
    assert I.around(spike, t) == 0
    assert I.around(np.abs, t) != 0  # неперервна, але не голоморфна — інтеграл це видає


# ── П. 21 ───────────────────────────────────────────────────────────────────────────────────


@given(st.integers(1, 5), points)
def test_order_of_a_zero(n, a):
    f = lambda z: (z - a) ** n * np.exp(z)  # noqa: E731
    assert P.zero_order(f, a) == n
    h = 1e-4 * np.exp(0.7j)
    assert abs(f(a + h) / h**n) == pytest.approx(abs(np.exp(a)), rel=1e-3)


def test_order_examples():
    assert P.zero_order(lambda z: np.sin(z) - z, 0) == 3
    assert P.zero_order(lambda z: 1 - np.cos(z), 0) == 2
    assert P.zero_order(lambda z: np.sin(1 / z), 1 / (3 * np.pi), 0.01) == 1


def test_smooth_real_functions_may_agree_and_split():
    f = lambda x: math.exp(-1 / x) if x > 0 else 0.0  # noqa: E731
    assert f(-1) == f(-0.1) == 0 and f(0.5) > 0.1
    w = np.exp(-1 / (0.01 * circle(8)))  # а в комплексній площині поруч із нулем вона необмежена
    assert np.abs(w).max() > 1e40 and np.abs(w).min() < 1e-40


# ── П. 22 ───────────────────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("a", [2.0 + 0j, 1.5 + 2j])
def test_weierstrass_series_differentiates_termwise(a):
    # ζ(z) = Σ n^{−z}: похідна з формули Коші для частинної суми = сума похідних
    n = np.arange(1, 400)
    f = lambda z: (n ** (-np.asarray(z)[..., None])).sum(-1)  # noqa: E731
    want = (-np.log(n) * n ** (-a)).sum()
    assert coefficients(f, a, 0.4, 2, 64)[1] == pytest.approx(want)


def test_real_uniform_limits_lose_derivatives():
    x = np.linspace(0, 1, 2001)
    for n in (10, 100):
        assert np.abs(np.sin(n * n * x) / n).max() <= 1 / n
        assert n * n * np.cos(0) / n == n


def test_moving_the_pole():
    # |a − a₀| < dist(a₀, K): дріб 1/(a − z) — ряд за степенями 1/(a₀ − z)
    k = 1 + 0.4 * circle(80)
    a0, a = -0.5 + 0j, 0.1 + 0.2j
    assert abs(a - a0) < np.abs(k - a0).min()
    total = sum((a0 - a) ** n / (a0 - k) ** (n + 1) for n in range(200))
    assert np.allclose(total, 1 / (a - k))


def test_runge_open_and_closed():
    t = np.linspace(-0.6 * np.pi, 0.6 * np.pi, 260)
    shape = np.concatenate([1.1 * np.exp(1j * t), 0.9 * np.exp(1j * t)])
    errors = [P.Fit(shape, 1 / shape, n).error for n in (10, 20, 40)]
    assert errors[0] > 3 * errors[1] > 9 * errors[2] and errors[2] < 0.01
    ring = circle(400)
    for n in (5, 40):
        assert P.Fit(ring, 1 / ring, n).error == pytest.approx(1)


@given(st.lists(points, min_size=1, max_size=8))
def test_no_polynomial_is_close_to_the_inverse_on_a_circle(c):
    z = circle(256)
    assert np.abs(1 / z - np.polyval(c, z)).max() >= 1 - 1e-9


def test_riemann_sum_of_the_cauchy_integral():
    z = 0.5 * circle(9)
    for count, error in ((8, 0.02), (32, 1e-8)):
        node = circle(count)
        g = (np.exp(node) * node / (node - z[:, None])).mean(-1)
        assert np.abs(g - np.exp(z)).max() < error


# ── Застосування й практичні задачі ─────────────────────────────────────────────────────────


def test_app_noise_grows_outside():
    n = 20
    assert 0.5**n == pytest.approx(9.5e-7, rel=0.01) and 0.9**n == pytest.approx(0.12, abs=0.002)


@pytest.mark.parametrize(("e", "steps"), [(0.5, 32), (0.9, 59), (0.967, 75)])
def test_task_comet(e, steps):
    t, z, v, r = P.kepler_orbit(e, 20)
    assert len(t) - 1 == steps
    assert abs(z[-1] - z[0]) < 2e-11
    energy = np.abs(v) ** 2 / 2 - 1 / np.abs(z)
    assert np.allclose(energy, -0.5, atol=1e-10)
    true = np.hypot(np.minimum(t, 2 * np.pi - t), P.kepler_singularity(e))
    assert (r > true).all() and (r < 1.5 * true).all()


def test_task_comet_numbers():
    tau = P.kepler_singularity(0.9)
    assert tau == pytest.approx(0.03126, abs=1e-5)
    e0 = 1j * math.acosh(1 / 0.9)  # ексцентрична аномалія, де r = 1 − e cos E = 0
    assert abs(1 - 0.9 * np.cos(e0)) < 1e-12 and e0 - 0.9 * np.sin(e0) == pytest.approx(1j * tau)
    assert 2 * math.e**2 * math.asinh(math.pi / tau) == pytest.approx(78.4, abs=0.1)
    assert 2 * math.pi / (tau / math.e**2) == pytest.approx(1485, abs=2)
    x = np.linspace(0.001, 0.999, 9999)
    assert x[np.argmax(x * np.log(x) ** 2)] == pytest.approx(math.exp(-2), abs=1e-3)

    def rk4(n):
        y = np.array([0.1, 1j * math.sqrt(19)], dtype=complex)
        h = 2 * math.pi / n
        f = lambda y: np.array([y[1], -y[0] / abs(y[0]) ** 3])  # noqa: E731
        for _ in range(n):
            a = f(y)
            b = f(y + h / 2 * a)
            c = f(y + h / 2 * b)
            y = y + h / 6 * (a + 2 * b + 2 * c + f(y + h * c))
        return abs(y[0] - 0.1)

    assert 1e-5 < rk4(4000) < 1e-4


def test_task_polymer():
    assert [P.count_walks(n) for n in range(11)] == list(P.WALKS[:11])
    c = P.WALKS
    assert all(c[m + n] <= c[m] * c[n] for m in range(11) for n in range(10))
    assert all(2**n <= c[n] <= 4 * 3 ** (n - 1) for n in range(1, 21))
    assert c[20] ** (1 / 20) == pytest.approx(2.803, abs=1e-3)
    mu, gamma = P.growth(c)
    assert mu[-1] == pytest.approx(2.638, abs=0.003)
    assert gamma[-1] == pytest.approx(43 / 32, abs=0.04)


def test_task_solver():
    n = 200
    t = (np.arange(n) + 0.5) / n
    disk = P.residuals(1 + 0.5 * np.exp(2j * np.pi * t), 30)
    assert disk[30] / disk[20] == pytest.approx(0.5**10, rel=1e-6)
    arc = P.residuals(np.exp(1.5j * np.pi * (t - 0.5)), 40)
    assert (arc[40] / arc[20]) ** (1 / 20) == pytest.approx(math.sin(3 * math.pi / 8), abs=0.005)
    assert (
        np.argmax(disk < 0.01) == 7
        and 50 < np.argmax(P.residuals(np.exp(1.5j * np.pi * (t - 0.5)), 70) < 0.01) < 62
    )
    assert np.allclose(P.residuals(np.exp(2j * np.pi * t), 60), 1)
    small = P.residuals(np.exp(2j * np.pi * np.arange(12) / 12), 12)
    assert np.allclose(small[:12], 1) and small[12] < 1e-12  # останній крок: відповідь одразу


def test_task_disc():
    def brute(low, high, n):
        total = 0
        for word in range(2**n):
            parts = format(word, f"0{n}b").split("1")
            total += all(len(p) <= high for p in parts) and all(len(p) >= low for p in parts[1:-1])
        return total

    assert [P.run_words(2, 10, n) for n in range(1, 14)] == [brute(2, 10, n) for n in range(1, 14)]
    assert P.run_words(2, 10, 13) == 183 and P.run_words(2, 10, 14) == 267
    r = P.run_radius(2, 10)
    assert r == pytest.approx(0.68691, abs=1e-5) and -math.log2(r) == pytest.approx(
        0.5418, abs=1e-4
    )
    assert P.run_words(2, 10, 61) / P.run_words(2, 10, 60) == pytest.approx(1 / r, rel=1e-6)
    assert 8 / 17 / -math.log2(r) == pytest.approx(0.869, abs=1e-3)
    assert 8 / 16 / -math.log2(r) == pytest.approx(0.923, abs=1e-3)


def test_exercises():
    c = coefficients(lambda z: 1 / (1 - z - z * z), 0, 0.4, 10, 512)
    assert np.allclose(c, [1, 1, 2, 3, 5, 8, 13, 21, 34, 55])
    assert P.series_radius([1, 1, 2, 3, 5, 8, 13, 21, 34, 55]) == pytest.approx(0.618, abs=0.04)
    assert P.zero_order(lambda z: np.exp(z * z) - 1 - z * z, 0) == 4
    n = np.arange(200)
    x = 0.7 * np.exp(0.4j)
    assert (n**2 * x**n).sum() == pytest.approx(x * (1 + x) / (1 - x) ** 3)
    assert contour_integral(
        lambda z: np.exp(z) / z**4, np.exp(2j * np.pi * np.linspace(0, 1, 800))
    ) == pytest.approx(2j * np.pi / 6)


def test_task_polymer_rejection():
    mu, gamma = P.growth(P.WALKS)
    scale = P.WALKS[20] / mu[-1] ** 20 / 20 ** (gamma[-1] - 1)
    assert scale == pytest.approx(1.3, abs=0.05)
    share = 0.75 * scale * (mu[-1] / 3) ** 100 * 100 ** (gamma[-1] - 1)
    assert share == pytest.approx(1.1e-5, rel=0.15)
    assert 0.75 * scale * (mu[-1] / 3) ** 200 * 200 ** (gamma[-1] - 1) < 1e-10
