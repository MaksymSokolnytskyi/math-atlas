"""§VII.6 Шварца (с. 455–501): напівметрики, рівностепенева неперервність, Асколі, Бер, Монтель; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import function_families as F


def test_thm40_countable_family_gives_a_metric():
    rng = np.random.default_rng(0)
    x, y, z = rng.normal(size=(3, 200, 12)) * 3

    def d(a, b):
        partial = np.cumsum(np.abs(a - b), axis=-1)
        return (np.minimum(partial, 1) / 2.0 ** np.arange(12)).max(-1)

    assert np.all(d(x, z) <= d(x, y) + d(y, z) + 1e-12)
    # мала відстань ⇔ малі перші координати
    tail = x.copy()
    tail[:, 8:] += 100
    assert np.all(d(x, tail) <= 2.0**-8 + 1e-15)
    assert np.all(d(3 * x, 3 * y) < 3 * d(x, y) + 1e-9)


def test_thm45_dense_pointwise_implies_uniform():
    x = np.linspace(0, 1, 4001)
    limit = np.abs(x - 0.5)
    gaps = [np.abs(np.sqrt((x - 0.5) ** 2 + 1 / n**2) - limit).max() for n in (10, 100, 1000)]
    assert np.allclose(gaps, [0.1, 0.01, 0.001], rtol=1e-6)
    # без рівностепеневої неперервності: горб тікає, у кожній точці границя 0, а максимум 1
    bump = [np.maximum(0, 1 - np.abs(n * x - 1)) for n in (10, 100, 1000)]
    assert all(b.max() > 0.99 for b in bump)
    assert bump[2][400] == 0


def test_thm46_difference_quotients_are_unbounded():
    # φ_h: норма різницевого відношення дорівнює 2n
    n = 50
    x = np.linspace(0, 1, 10 * n + 1)
    phi = np.cos(np.pi * n * x)
    assert n * abs(phi[10] - phi[0]) == pytest.approx(2 * n)


def test_category_sum_of_lengths():
    for eps in (1, 0.5, 0.01):
        assert sum(eps / 2**n for n in range(200)) == pytest.approx(2 * eps)


def test_thm47_counterexample_sine():
    x = np.linspace(0, 2 * np.pi, 20001)
    rows = np.sin(np.arange(1, 40)[:, None] * x)
    gaps = [((rows[i] - rows[j]) ** 2).mean() for i in range(5) for j in range(i + 1, 39)]
    assert np.allclose(gaps, 1, atol=1e-3)


def test_cor6_montel():
    # обмежена сім'я в крузі рівностепенево неперервна на меншому: |f′| ≤ 1/(1 − r²)
    t = 0.6 * np.exp(1j * np.linspace(0, 2 * np.pi, 400))
    for a in (0.0, 0.5, 0.9, 0.99, 0.9999):
        w = ((t - a) / (1 - a * t)) ** 2
        dw = np.abs(np.diff(w)) / np.abs(np.diff(t))
        assert dw.max() <= 1 / (1 - 0.36) + 1e-6
    assert np.abs(w - 1).max() < 1e-3


def test_thm48_zeros_only_escape():
    def inside(c, r):
        return int((np.abs(np.roots(c)) <= r).sum())

    f = np.poly([1.0, 0.2, 0.2j])
    assert inside(f, 1.0 + 1e-12) == 3
    rng = np.random.default_rng(3)
    counts = [inside(f + 1e-4 * rng.normal(size=4), 1.0) for _ in range(60)]
    assert set(counts) == {2, 3}


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_bits():
    rng = np.random.default_rng(1)
    count, sub, eps = 80, 25, 0.1
    fine = np.arange(count * sub + 1) / sub
    for _ in range(20):
        slope = np.clip(np.cumsum(rng.normal(0, 0.3, count * sub)), -1, 1)
        f = np.concatenate([[0], np.cumsum(slope) * eps / sub])
        path = F.replay(F.follow(f[sub::sub], eps), eps)
        assert np.abs(np.interp(fine, np.arange(count + 1), path) - f).max() <= eps + 1e-12
    # різні коди — ламані на відстані 2ε
    a, b = np.ones(6), np.array([1, 1, -1, 1, 1, 1])
    assert np.abs(F.replay(a, eps) - F.replay(b, eps)).max() == pytest.approx(2 * eps)
    assert math.ceil(2 * 24 / 0.1) == 480


def test_task_courant():
    def corner(x):
        return np.maximum(0, 1 - 4 * np.abs(x % 1 - 0.5))

    def smooth(x):
        return np.exp(np.cos(2 * np.pi * x))

    def error(shape, ratio, n):
        x = np.arange(n) / n
        steps = round(0.5 * n / ratio)
        return np.abs(F.upwind(shape(x), ratio, steps) - shape(x - steps * ratio / n)).max()

    assert error(smooth, 1.25, 100) < error(smooth, 1.25, 50) < 0.16
    assert error(corner, 1.25, 100) > 1e4 > 40 > error(corner, 1.25, 50) > 30
    assert error(corner, 0.8, 400) < error(corner, 0.8, 100) < 0.1
    # похибка округлення теж росте
    assert error(smooth, 1.25, 400) > 1e6
    zigzag = (-1.0) ** np.arange(40)
    assert np.abs(F.upwind(zigzag, 1.25, 30)).max() == pytest.approx(F.upwind_norm(1.25, 30))
    assert F.upwind_norm(0.8, 1000) == pytest.approx(1)


def test_task_basins():
    roots, _ = F.newton_basin(np.array([2.0, -1 + 1j, -1 - 1j, 1e-3]))
    assert roots[:3].tolist() == [0, 1, 2]
    # біля точки межі — усі три корені в як завгодно малому крузі
    centre = -(0.5 ** (1 / 3))
    for r in (1e-1, 1e-3, 1e-4):
        around = F.newton_basin(centre + r * np.exp(1j * np.linspace(0, 2 * np.pi, 300)))[0]
        assert {0, 1, 2} <= set(around.tolist())
    rng = np.random.default_rng(0)
    share = [F.uncertain_share(e, 20000, rng) for e in (1e-2, 1e-4)]
    power = math.log(share[0] / share[1]) / math.log(100)
    assert power == pytest.approx(0.55, abs=0.05)
    assert 2 ** (1 / 0.55) == pytest.approx(3.5, abs=0.05)


def test_task_littlewood():
    z = np.abs(F.sign_roots(12))
    assert z.min() > 0.5
    assert z.max() < 2
    for r in (0.6, 0.7, 0.8, 0.9):
        assert (z <= r).sum(1).max() <= F.zeros_bound(r)
    assert F.zeros_bound(0.8) == pytest.approx(17.4, abs=0.1)
    big = np.abs(np.roots(np.random.default_rng(0).choice([-1.0, 1.0], 401)))
    near = (big > 0.9) & (big < 1 / 0.9)
    assert (~near).sum() <= 2 * F.zeros_bound(0.9)
    assert near.mean() > 0.95
