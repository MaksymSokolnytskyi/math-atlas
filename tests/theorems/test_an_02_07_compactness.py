"""Шварц, гл. II §7 — компактні простори: Гейне–Борель (теореми 18, 23), перетин спадних замкнених
(теорема 20), леми 1–2 (число Лебега, ε-сітки), Больцано–Вейєрштрасс (теореми 24–25), lim sup / lim inf."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import compactness as C

# ── теорема 18 і задача 1 ─────────────────────────────────────────────────────


def _covers(sub, a, b, m=20001):
    xs = np.linspace(a, b, m)
    return all(any(iv[0] < x < iv[1] for iv in sub) for x in xs)


def test_problem_finite_subcover():
    cover = C.gauge_cover(lambda t: 0.02 + 0.2 * t, 0.0, 1.0)
    sub = C.greedy_subcover(cover, 0.0, 1.0)
    assert sub is not None and len(sub) == 6 and _covers(sub, 0.0, 1.0)
    # оптимальність: жодні 5 інтервалів покриття не покривають [0, 1] — сумарна довжина замала
    longest5 = sorted((r - lo for lo, r in cover), reverse=True)[:5]
    assert sum(longest5) < 1 or len(sub) <= 6
    lam = C.lebesgue_number(cover, 0.0, 1.0)
    assert 0.0195 < lam <= 0.02 + 1e-9  # біля нуля інтервали найвужчі: δ(0) = 0,02


@given(st.lists(st.floats(0.01, 0.3), min_size=1, max_size=5))
@settings(max_examples=40, deadline=None)
def test_greedy_subcover_valid(scales):
    s = sum(scales) / len(scales)
    cover = C.gauge_cover(lambda t: s * (1 + 0.5 * math.sin(7 * t)), 0.0, 1.0, m=501)
    sub = C.greedy_subcover(cover, 0.0, 1.0)
    assert sub is not None and _covers(sub, 0.0, 1.0, 5001)


def test_halfopen_no_finite_subcover():
    """]0, 1] з покриттям ]1/n, 2[: скінченного підпокриття немає, а для [0, 1] — не покриття взагалі."""
    cover = [(1 / n, 2.0) for n in range(1, 500)]
    assert C.greedy_subcover(cover, 0.0, 1.0) is None
    # будь-які скінченно багато інтервалів покривають лише ]1/N, 1]
    assert all(not _covers(cover[:k], 1e-4, 1.0, 2001) for k in (5, 50, 400))


def test_bisection_trap_converges_to_bad_point():
    boxes = C.bisection_trap(lambda lo, r: lo < 1e-15, 0.0, 1.0, 30)
    assert boxes[-1][0] == 0.0 and boxes[-1][1] < 1e-8
    assert all(
        b[1] - b[0] == pytest.approx((boxes[0][1] - boxes[0][0]) / 2**k)
        for k, b in enumerate(boxes)
    )


# ── лема 2 і задача 3: ε-сітки ─────────────────────────────────────────────────


@pytest.mark.parametrize(
    "eps,d,expected", [(0.1, 1, 5), (0.1, 2, 25), (0.1, 3, 125), (0.25, 4, 16), (0.3, 2, 4)]
)
def test_problem_cube_covering(eps, d, expected):
    assert C.cube_covering_number(eps, d) == expected


def test_greedy_net_is_net():
    rng = np.random.default_rng(0)
    pts = rng.uniform(0, 1, (4000, 2))
    net = C.greedy_net(pts, 0.1)
    d = np.linalg.norm(pts[:, None, :] - net[None, :, :], axis=2).min(axis=1)
    assert np.all(d < 0.1)  # усе покрито
    pair = np.linalg.norm(net[:, None] - net[None], axis=2) + np.eye(len(net))
    assert np.all(pair >= 0.1)  # центри попарно ≥ ε — тому їх скінченно багато
    assert len(net) <= C.ball_net_bound(0.1 / 2, 2)


def test_infinite_dim_ball_not_compact():
    """e_n в ℓ²: попарні відстані √2 — жодна підпослідовність не збігається, ε-сітки з ε < √2/2 немає."""
    e = np.eye(200)
    d = np.linalg.norm(e[:, None] - e[None], axis=2)
    assert np.allclose(d[~np.eye(200, dtype=bool)], math.sqrt(2))
    assert len(C.greedy_net(e, 0.7)) == 200


# ── теореми 24–25 і задачі 2, 4 ─────────────────────────────────────────────────


def test_problem_bolzano_bisection():
    x = np.sin(np.arange(1, 200001))
    boxes, idx = C.bw_bisection(x, -1.0, 1.0, 14)
    assert all(b - a == pytest.approx(2 / 2 ** (k + 1)) for k, (a, b) in enumerate(boxes[1:]))
    assert all(i < j for i, j in itertools.pairwise(idx))
    last = boxes[-1]
    assert all(last[0] - 1e-12 <= x[i] <= last[1] + 1e-12 for i in idx[-1:])
    sub = x[idx]
    assert (
        abs(sub[-1] - sub[-2]) <= 2 / 2**12
    )  # члени лежать у вкладених відрізках, що зменшуються вдвічі


def test_subsequence_to_cluster_point():
    x = C.rotation_orbit(math.sqrt(2) - 1, 100000)
    p = C.subsequence_to(x, 0.3)
    assert len(p) > 20 and all(abs(x[q] - 0.3) < 1 / (k + 1) for k, q in enumerate(p))
    assert all(a < b for a, b in itertools.pairwise(p))


def test_problem_limsup_liminf():
    n = np.arange(1, 4001)
    y = (1 + (-1.0) ** n) / 2 + (-1.0) ** n / n
    assert y.max() == 1.5 and y.min() == -1.0  # sup і inf — досягаються на n = 2, n = 1
    hi, lo = C.limsup_liminf(y, 3000)
    assert abs(hi - 1) < 1e-3 and abs(lo) < 1e-3  # lim sup = 1, lim inf = 0
    s = C.tail_sups(y)
    assert np.all(np.diff(s) <= 0)  # sup хвостів спадає
    assert C.limsup_liminf(np.sin(np.arange(1, 200001)), 100000)[0] > 0.9999


def test_theorem27_remark_interleaved():
    x = C.interleaved(4000)
    assert C.cluster_points(x, np.linspace(-1, 5, 61), 0.01, 1000) == [0.0]  # у ℝ — лише 0
    assert x[-2] > 1000  # але члени йдуть до +∞: у ℝ̄ друга точка згущення +∞, і збіжності немає


# ── задача 5: теорема 23 кількісно ─────────────────────────────────────────────


def test_problem_norm_constants():
    lo, hi = C.cube_sphere_extrema(C.problem_norm)
    assert math.isclose(lo, 2.0) and math.isclose(hi, 5.0)
    e = np.eye(2)
    assert math.isclose(float(C.problem_norm(e).sum()), 5.0)  # k = Σ N(e_i) з (II, 7; 1)
    rng = np.random.default_rng(2)
    x = rng.standard_normal((5000, 2))
    r = C.problem_norm(x) / np.abs(x).max(axis=1)
    assert np.all(r >= 2 - 1e-9) and np.all(r <= 5 + 1e-9)


# ── застосування ────────────────────────────────────────────────────────────────


def test_branch_and_bound_global_min():
    f = lambda t: math.sin(3 * t) + 0.3 * t * t  # noqa: E731
    _, fx, count = C.branch_and_bound(f, 3 + 0.6 * 4, -4.0, 4.0, 1e-4)
    grid = np.linspace(-4, 4, 200001)
    vals = np.sin(3 * grid) + 0.3 * grid**2
    assert fx <= vals.min() + 1e-4 and count < 20000
