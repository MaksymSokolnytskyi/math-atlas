"""Додаток Шварца (с. 502–521): збіжність ряду й інтеграла Фур'є; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import fourier_convergence as F

GRID = np.arange(4096) / 4096


def _tent(x):
    return 1 - 4 * np.abs((x + 0.5) % 1 - 0.5)


def _square(x):
    return np.where(x % 1 < 0.5, 1.0, -1.0) * (x % 0.5 != 0)


def test_thm1_riemann_lebesgue():
    x = (np.arange(200_000) + 0.5) / 200_000
    f = 1 / np.sqrt(x)  # інтегровна, але необмежена
    values = [abs((f * np.exp(-2j * np.pi * lam * x)).mean()) for lam in (1, 10, 100, 1000)]
    assert values == sorted(values, reverse=True)
    assert values[-1] < 0.03


def test_dirichlet_kernel():
    t = np.linspace(-0.49, 0.49, 101)
    direct = sum(np.exp(2j * np.pi * k * t) for k in range(-7, 8))
    assert np.allclose(F.dirichlet(7, t), direct)
    assert F.dirichlet(7, GRID).mean() == pytest.approx(1)


def test_thm3_midpoint_at_a_jump():
    f = np.where(GRID < 0.5, 1.0, 0.0)
    f[0] = f[2048] = 0.5
    s = F.partial_sum(f, 200)
    assert s[0] == pytest.approx(0.5, abs=1e-9)
    assert s[1024] == pytest.approx(1, abs=5e-3)


def test_cor2_uniform_convergence():
    gaps = [np.abs(F.partial_sum(_tent(GRID), n) - _tent(GRID)).max() for n in (5, 50, 500)]
    assert gaps[1] < gaps[0] / 8
    assert gaps[2] < gaps[1] / 8


def test_remark_2_one_sided_series_diverges():
    # c_{2l+1} = 2/((2l+1)iπ): половини ряду в нулі ростуть як ln, симетрична сума — нуль
    c = F.coefficients(_square(GRID), 401)
    assert abs(c.sum()) < 1e-9
    half = [abs(F.coefficients(_square(GRID), n)[n:].sum()) for n in (25, 100, 400)]
    assert np.allclose(np.diff(half), math.log(4) / math.pi, rtol=0.05)


def test_thm5_localization():
    x = GRID - 0.5
    f = np.abs(x)
    g = np.where(np.abs(x) < 0.2, np.abs(x), 3.0)
    middle = np.abs(x) < 0.1
    gaps = [np.abs(F.partial_sum(f - g, n))[middle].max() for n in (10, 40, 160)]
    assert gaps[0] > 2.5 * gaps[1] > 6 * gaps[2]


def test_sine_integral():
    # формула (18) через (5) для сталої функції: ∫ sin x/x = π/2
    n = 4000
    t = (np.arange(400_000) + 0.5) / 800_000
    j = (np.sin((2 * n + 1) * np.pi * t) / t).mean() * 0.5
    assert j == pytest.approx(math.pi / 2, abs=1e-3)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_spikes():
    corners = [(math.cos(a), math.sin(a)) for a in np.arange(6) * np.pi / 3 + np.pi / 6]
    area = 1.5 * math.sqrt(3)
    assert abs(F.polygon_transform(corners, 1e-4, 0)) == pytest.approx(area, rel=1e-3)

    def crest(transform, k, angle):
        ks = k + np.linspace(0, 8, 400)
        return np.abs(transform(ks * math.cos(angle), ks * math.sin(angle))).max()

    def hexagon(kx, ky):
        return F.polygon_transform(corners, kx, ky)

    for angle, power, shape in (
        (0, 1, hexagon),
        (math.pi / 6, 2, hexagon),
        (0.3, 1.5, lambda a, b: F.disc_transform(1, a, b)),
    ):
        drop = crest(shape, 100, angle) / crest(shape, 1600, angle)
        assert math.log(drop) / math.log(16) == pytest.approx(power, abs=0.08)


def test_task_string():
    b = F.pluck(1 / 7, 14)
    assert abs(b[6]) < 1e-15
    assert abs(b[13]) < 1e-15
    x = np.linspace(0, 1, 200)
    p = 0.3
    assert np.allclose(F.string(x, 0, p, 4000), np.minimum(x / p, (1 - x) / (1 - p)), atol=2e-3)
    assert np.allclose(F.string(x, 1, p), -F.string(1 - x, 0, p))
    assert F.energy_share(0.5, 5) == pytest.approx(1 - (1 + 1 / 9) * 8 / math.pi**2, abs=1e-5)
    assert F.energy_share(0.05, 5) == pytest.approx(0.60, abs=0.01)
    assert F.energy_share(0.5, 5) == pytest.approx(0.10, abs=0.002)


def test_task_tone():
    n = 4096
    t = np.arange(n) / n
    for name, weight in (("box", np.ones(n)), ("hann", 2 * np.sin(np.pi * t) ** 2)):
        for d in (0.5, 3.5, 10.5):
            direct = abs((weight * np.exp(2j * np.pi * d * t)).mean())
            assert direct == pytest.approx(float(F.line_response(d, name)), rel=2e-3)
    assert float(F.line_response(10.5)) == pytest.approx(0.030, abs=1e-3)
    assert float(F.line_response(10.5, "hann")) == pytest.approx(2.8e-4, rel=0.02)


def test_task_lebesgue():
    for n in (10, 1000, 100_000):
        assert F.lebesgue_constant(n) == pytest.approx(
            4 / math.pi**2 * math.log(n) + 1.2703, abs=0.03
        )
    assert math.exp((10 - 1.2703) * math.pi**2 / 4) == pytest.approx(2.3e9, rel=0.02)
    # найгірша функція: знак ядра
    sign = np.sign(F.dirichlet(20, GRID))
    assert F.partial_sum(sign, 20)[0] == pytest.approx(F.lebesgue_constant(20), rel=0.01)
