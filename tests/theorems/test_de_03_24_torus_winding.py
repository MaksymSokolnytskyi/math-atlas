"""Арнольд, §24: намотка тора, щільність, рівномірний розподіл, перші цифри; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import torus_winding as W
from mathkit.core.trajectories import trajectory

GOLD = (math.sqrt(5) - 1) / 2


def test_rational_relations():
    # приклад автора: √2 і √8 раціонально залежні, √6 і √8 — ні
    assert W.integer_relation([math.sqrt(2), math.sqrt(8)], 5) == (2, -1)
    assert W.integer_relation([math.sqrt(6), math.sqrt(8)], 60) is None
    assert W.integer_relation([1, math.sqrt(2), math.sqrt(3)], 12) is None


@given(st.integers(1, 9), st.integers(1, 9))
def test_rational_winding_is_closed(p, q):
    period = 2 * math.pi / math.gcd(p, q)
    a = W.winding([p, q], np.array([0.4]), [0.3, 1.1])
    b = W.winding([p, q], np.array([0.4 + period]), [0.3, 1.1])
    assert np.allclose(np.exp(1j * a), np.exp(1j * b))


def test_irrational_orbit_fills_the_circle():
    gaps = [W.largest_gap(W.rotation_orbit(GOLD, n)) for n in (10, 100, 1000)]
    assert gaps[0] > 5 * gaps[1] > 25 * gaps[2]
    assert gaps[2] < 2e-3
    # раціональний кут: прогалина не зменшується
    assert W.largest_gap(W.rotation_orbit(3 / 7, 1000)) == pytest.approx(1 / 7)


@given(st.integers(2, 400))
def test_pigeonhole_step(k):
    # серед перших k + 1 точок є дві, ближчі за 1/k
    p = np.sort(W.rotation_orbit(math.sqrt(2), k + 1))
    assert np.min(np.diff(p, append=p[0] + 1)) < 1 / k


def test_weyl_sums():
    for k in ((1, 0), (2, -3), (5, 4)):
        s = [W.character_average([math.sqrt(2), math.sqrt(3)], k, n) for n in (100, 10_000)]
        z = np.exp(2j * math.pi * np.dot(k, [math.sqrt(2), math.sqrt(3)]))
        assert s[0] <= 2 / (100 * abs(z - 1)) + 1e-12
        assert s[1] <= 2 / (10_000 * abs(z - 1)) + 1e-12
    # майже резонанс: 5√2 + 4√3 = 13.9993, усереднення дуже повільне
    assert W.character_average([math.sqrt(2), math.sqrt(3)], (5, 4), 100) > 0.99
    # частка часу в прямокутнику = його площа
    phi = W.winding([1, math.sqrt(2)], np.linspace(0, 40_000, 400_001))
    inside = np.mean((phi[0] < 1.5) & (phi[1] > 4))
    assert inside == pytest.approx(1.5 * (2 * math.pi - 4) / (2 * math.pi) ** 2, abs=2e-3)


def test_first_digits_of_powers():
    # задачі с. 224–225
    assert W.power_starting_with("7") == 46
    assert W.power_starting_with("8") == 3
    assert W.power_starting_with("2028") is not None
    d = W.leading_digits(2, 3000) / 3000
    assert np.allclose(d, [W.benford(k) for k in range(1, 10)], atol=2e-3)
    assert W.benford(7) / W.benford(8) == pytest.approx(1.134, abs=1e-3)
    short = W.leading_digits(2, 46)
    assert short[6] == 0
    assert short[7] == 5
    three = W.leading_digits(3, 3000) / 3000
    assert np.allclose(three, d, atol=3e-3)


def test_supremum_is_two_but_not_attained():
    t = 2 * math.pi * np.arange(1, 200_000)
    s = np.cos(t) + np.sin(math.sqrt(2) * t)
    assert 2 - 1e-9 < s.max() < 2


def test_task_trojans():
    for mu in (9.537e-4, 0.01215, 0.03):
        slow, fast = W.trojan_frequencies(mu)
        w = np.linalg.eigvals(W.trojan_matrix(mu))
        assert np.abs(w.real).max() < 1e-9
        assert np.allclose(np.sort(np.abs(w.imag)), [slow, slow, fast, fast])
    assert np.linalg.eigvals(W.trojan_matrix(0.05)).real.max() > 0.1
    assert (1 - math.sqrt(23 / 27)) / 2 == pytest.approx(0.0385, abs=1e-4)
    slow, fast = W.trojan_frequencies(9.537e-4)
    assert 11.862 / slow == pytest.approx(147.4, abs=0.1)
    assert 11.862 / fast == pytest.approx(11.90, abs=0.01)
    # нелінійно: зсув на 4° за орбітою лишається поруч і повертається через ~148 років
    mu, a = 9.537e-4, math.radians(64)
    rest = np.array([0.5 - mu, math.sqrt(3) / 2, 0, 0])
    assert np.allclose(W.three_body(mu)(rest), 0, atol=1e-12)
    start = np.array([math.cos(a) - mu, math.sin(a), 0, 0])
    t = np.linspace(0, 2 * math.pi * 40, 4001)
    p = trajectory(W.three_body(mu), start, t, 12)
    angle = np.degrees(np.arctan2(p[1], p[0] + mu))
    assert 50 < angle.min() < 60 < angle.max() < 66


@given(st.integers(1, 12), st.integers(1, 12), st.integers(2, 10), st.data())
def test_task_schedule_can_be_separated(m, n, g, data):
    # періоди gm і gn; якщо d₁ + d₂ ≤ g, старти 0 і d₁ не перетинаються ніколи
    d1 = data.draw(st.integers(1, g - 1))
    d2 = data.draw(st.integers(1, g - d1))
    t = np.arange(0, 2 * g * m * n)
    assert not np.any((t % (g * m) < d1) & ((t - d1) % (g * n) < d2))


def test_task_schedule_drifting():
    t = np.arange(0, 60 * 24 * 365, 0.5)
    periods = [60 + 12.3, 45 + 10.1, 180 + 25.7]
    share = [W.overlap_share(periods[:2], [12.3, 10.1], s, t) for s in ([0, 0], [0, 30], [17, 3])]
    p = 12.3 / 72.3 * 10.1 / 55.1
    assert np.allclose(share, p, rtol=0.03)
    assert p == pytest.approx(0.031, abs=0.001)
    triple = W.overlap_share(periods, [12.3, 10.1, 25.7], [0, 20, 40], t)
    assert triple == pytest.approx(p * 25.7 / 205.7, rel=0.1)
    # узгоджені періоди: можна розвести, а можна й ні
    assert W.overlap_share([60, 45], [8, 7], [0, 8], t) == 0
    assert W.overlap_share([60, 45], [8, 7], [0, 0], t) > 0.03


def test_task_grid_cells():
    rng = np.random.default_rng(3)
    reach = [W.typical_range(m, 0.1, rng) for m in (1, 2, 3, 4, 5)]
    assert reach[0] < 40
    growth = np.diff(np.log(reach))
    assert np.all(growth > 0.5)
    assert W.unique_range([40, 57], 0.1, 1e4, 0.5) == pytest.approx(116, abs=2)
    assert W.unique_range([40, 57, 81], 0.1, 1e4, 0.5) == pytest.approx(396, abs=2)


def test_task_audit():
    rng = np.random.default_rng(0)
    honest = np.exp(rng.normal(7, 2.0, 2000))
    invented = rng.integers(100, 1000, 2000)
    assert W.digit_misfit(honest)[1] < 20
    assert W.digit_misfit(invented)[1] > 300
    # масштаб нічого не міняє
    assert W.digit_misfit(honest * 41.3)[1] < 20
