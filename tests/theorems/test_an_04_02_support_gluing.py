"""Шварц, гл. IV §2 (частина 3) — носій міри Радона (теореми 13, 13₂, 14, приклади 1–3,
теорема 15), продовження на функції з некомпактним носієм (теорема 16), склеювання мір
(теорема 17)."""

from __future__ import annotations

import math

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import radon as R

FAST = settings(max_examples=25, deadline=None)
GOLD = (math.sqrt(5) - 1) / 2


def _golden_atoms(n: int = 40):
    """aᵥ = {νθ}, cᵥ = 2^{-ν}: атоми щільні в [0, 1], Σ|cᵥ| = 1 − 2^{-n}."""
    return [((nu * GOLD) % 1.0, 2.0**-nu) for nu in range(1, n + 1)]


# ── теорема 13: міра, нульова на кожному Ωᵢ, нульова на об'єднанні ─────────


def test_theorem13_partition_decomposition():
    # φ з носієм в Ω₁ ∪ Ω₂ розкладаємо φ = α₁φ + α₂φ; μ(φ) = μ(α₁φ) + μ(α₂φ)
    from mathkit.core.partition_unity import Partition

    mu = R.lebesgue(np.cos) + R.dirac(0.3, 2.0) + R.dirac(1.7, -1.0)
    part = Partition(((-1.0, 1.0), (0.5, 3.0)))
    phi = R.TestFn((-0.5, 0.2, 1.0, 2.5), (0.0, 1.0, 0.4, 0.0))
    pieces = [
        R.apply_fn(
            mu,
            lambda x, i=i: part.alphas(np.atleast_1d(x))[i].reshape(np.shape(x)) * phi(x),
            -0.5,
            2.5,
            phi.xs,
        )
        for i in range(2)
    ]
    assert np.isclose(sum(pieces), mu(phi), atol=1e-7)


def test_theorem13_zero_on_pieces():
    # δ₀ нульова на ]−1, 0[ і на ]0, 1[, тож і на об'єднанні; але НЕ на ]−1, 1[ (0 не покрита)
    mu = R.dirac(0.0)
    assert mu(R.tent(-0.5, 0.4)) == 0 and mu(R.tent(0.5, 0.4)) == 0
    assert mu(R.tent(0.0, 0.5)) == 1


# ── теорема 13₂ ─────────────────────────────────────────────────


def test_theorem13_2_vanishing_on_support():
    # φ = 0 на supp μ = [−1, 1] (дотикається в 1), але не в околі носія: μ(φ) = 0
    mu = R.lebesgue(lambda x: np.maximum(0.0, 1 - np.abs(x)), kinks=(-1.0, 0.0, 1.0))
    phi = R.TestFn((1.0, 1.5, 2.0), (0.0, 1.0, 0.0))
    assert abs(mu(phi)) < 1e-12
    # дві функції, рівні на носії, дають однакові значення
    f1 = R.TestFn((-2.0, 0.0, 2.0), (0.0, 1.0, 0.0))

    def f2(x):
        return f1(x) + np.where(
            np.abs(x) > 1, 0.3 * np.sin(5 * (np.abs(x) - 1)) * (np.abs(x) < 2), 0
        )

    assert np.isclose(R.apply_fn(mu, f2, -2, 2, (-1.0, 1.0)), mu(f1), atol=1e-9)


@FAST
@given(st.lists(st.floats(-5, 5), min_size=1, max_size=6, unique=True), st.integers(0, 10**6))
def test_corollary_finite_support(points, seed):
    pts = sorted(points)
    gaps = np.diff(pts)
    r = (gaps.min() / 3) if len(pts) > 1 else 1.0
    if r < 1e-3:
        return
    rng = np.random.default_rng(seed)
    cs = rng.normal(size=len(pts))
    mu = R.atomic(pts, cs)
    rec = R.recover_atoms(mu, pts, r)
    assert np.allclose(rec, cs)
    # (27₄): μ(φ) = Σ cᵢ φ(aᵢ) для довільної φ
    xs = np.linspace(-6, 6, 25)
    phi = R.TestFn(tuple(xs), tuple(np.r_[0, rng.normal(size=23), 0]))
    assert np.isclose(mu(phi), sum(c * phi(a) for a, c in zip(pts, rec, strict=True)))


# ── теорема 14 і приклади 1–3 ───────────────────────────────────────


@FAST
@given(st.integers(1, 30), st.floats(1e-3, 0.2))
def test_example1_witness(j, outer):
    atoms = _golden_atoms(40)
    mu = R.atomic([a for a, _ in atoms], [c for _, c in atoms])
    phi, bound = R.atom_witness(atoms, j - 1, outer)
    lo, hi = phi.support
    assert hi - lo <= 2 * outer + 1e-12
    assert abs(mu(phi)) >= bound - 1e-15  # (29): |μ(φ)| ≥ ½|cⱼ|


@FAST
@given(st.floats(0.0, 1.0), st.floats(0.01, 0.2))
def test_atomic_support_is_whole_interval(a, r):
    # атоми щільні в [0, 1] ⇒ supp μ = [0, 1]: біля будь-якої точки є φ з μ(φ) ≠ 0
    atoms = _golden_atoms(400)
    mu = R.atomic([x for x, _ in atoms], [c for _, c in atoms])
    j = min(
        range(len(atoms)),
        key=lambda i: abs(atoms[i][0] - a) if abs(atoms[i][0] - a) < r / 2 else 9 + i,
    )
    assert abs(atoms[j][0] - a) < r / 2
    phi, bound = R.atom_witness(atoms, j, r / 2)
    lo, hi = phi.support
    assert a - r < lo and hi < a + r
    assert abs(mu(phi)) >= bound - 1e-300 and abs(mu(phi)) > 0


def test_atomic_support_outside():
    atoms = _golden_atoms(40)
    mu = R.atomic([x for x, _ in atoms], [c for _, c in atoms])
    assert mu(R.tent(-0.5, 0.4)) == 0 and mu(R.tent(1.5, 0.4)) == 0


def test_example2_continuous_density_lower_bound():
    # (32): p(a) ≠ 0, ‖p(x) − p(a)‖ ≤ ½‖p(a)‖ на ω ⇒ |∫pφ| ≥ ½|p(a)|∫φ для φ ≥ 0 з носієм в ω
    def p(x):
        return np.cos(3 * np.asarray(x))

    a = 0.2
    pa = p(a)
    w = 0.05  # на ]a − w, a + w[ відхилення ≤ ½|p(a)|
    xs = np.linspace(a - w, a + w, 101)
    assert np.max(np.abs(p(xs) - pa)) <= abs(pa) / 2
    phi = R.tent(a, w)
    val = R.lebesgue(p)(phi)
    assert abs(val) >= abs(pa) / 2 * w - 1e-12  # ∫φ = w


def test_example2_remark_discontinuous_density():
    # p = 0 скрізь, крім точки a: supp p = {a}, але p dx = 0 і носій міри порожній
    a = 0.37
    mu = R.lebesgue(lambda x: np.where(np.asarray(x) == a, 1.0, 0.0))
    for r in (0.5, 0.1, 0.01):
        assert mu(R.tent(a, r)) == 0


def test_example3_atoms_plus_density():
    # μ = δ₀ + p dx, p = (x − 2)₊ ∧ 1: supp μ = {0} ∪ [2, ∞[
    mu = R.dirac(0.0, 1.0) + R.lebesgue(
        lambda x: np.clip(np.asarray(x) - 2, 0, 1), kinks=(2.0, 3.0)
    )
    assert abs(mu(R.tent(0.0, 0.05))) >= 1 - 0.25  # (≥ ¼|c_j| за Шварцем; тут більше)
    assert mu(R.tent(1.0, 0.9)) == 0
    assert mu(R.tent(2.5, 0.1)) > 0


def test_footnote_p472_vector_atoms_norm():
    # Ê = ℝⁿ з p-нормою, μ = Σ e_ν δ(a_ν): ‖μ‖ = n^{1/p} < n = Σ‖e_ν‖ (n ≥ 2)
    for n in (2, 3, 5):
        for p in (2.0, 3.0, np.inf):
            # sup по |φ| ≤ 1 від ‖(φ(a₁), …, φ(aₙ))‖_p досягається при φ = 1
            vals = np.ones(n)
            norm = np.linalg.norm(vals, ord=p)
            assert np.isclose(norm, n ** (1 / p) if np.isfinite(p) else 1.0)
            assert norm < n


# ── теорема 16: продовження (33) ──────────────────────────────────


@FAST
@given(st.floats(0.02, 1.0), st.floats(0.02, 1.0))
def test_theorem16_independent_of_alpha(d1, d2):
    # μ = dx на A = [0, ∞[, φ = eˣ(1 − x)₊ з носієм B = ]−∞, 1]; K = A ∩ B = [0, 1]
    mu = R.lebesgue(lambda x: (np.asarray(x) >= 0) * 1.0, kinks=(0.0,))

    def phi(x):
        x = np.asarray(x, dtype=float)
        return np.exp(x) * np.maximum(0.0, 1 - x)

    v1 = R.extend_apply(mu, phi, (0.0, 1.0), d1, (0.0, 1.0))
    v2 = R.extend_apply(mu, phi, (0.0, 1.0), d2, (0.0, 1.0))
    assert np.isclose(v1, v2, atol=1e-9) and np.isclose(v1, math.e - 2, atol=1e-9)


def test_theorem16_needs_compact_intersection():
    # A ∩ B = [0, ∞[ некомпактне: μ = dx на [0, ∞[, φ ≡ 1 — μ(αφ) залежить від α і → ∞
    mu = R.lebesgue(lambda x: (np.asarray(x) >= 0) * 1.0, kinks=(0.0,))
    vals = [
        R.extend_apply(
            mu, lambda x: np.ones_like(np.asarray(x, dtype=float)), (0.0, L), 0.5, (0.0,)
        )
        for L in (1, 5, 25)
    ]
    assert vals[0] < vals[1] < vals[2] and vals[2] > 25


def test_total_mass():
    # повна маса μ(1) для міри з компактним носієм: Σ2^{-ν}δ_{1/ν} + (1 − |x|)₊dx → 1 + 1
    atoms = [(1 / nu, 2.0**-nu) for nu in range(1, 60)]
    mu = R.atomic([a for a, _ in atoms], [c for _, c in atoms]) + R.lebesgue(
        lambda x: np.maximum(0, 1 - np.abs(x)), kinks=(-1.0, 0.0, 1.0)
    )
    one = lambda x: np.ones_like(np.asarray(x, dtype=float))  # noqa: E731
    assert np.isclose(R.extend_apply(mu, one, (-1.0, 1.0), 0.3, (-1.0, 0.0, 1.0)), 2.0, atol=1e-9)
    # «повний заряд» δ_a − δ_b дорівнює нулю
    assert R.extend_apply(R.dirac(0.0) - R.dirac(1.0), one, (0.0, 1.0), 0.2) == 0


def test_theorem16_estimate():
    mu = R.lebesgue(
        lambda x: np.sin(np.asarray(x)) * (np.abs(np.asarray(x)) <= 2), kinks=(-2.0, 2.0)
    )

    def phi(x):
        return np.cos(np.asarray(x, dtype=float)) * 3

    v = R.extend_apply(mu, phi, (-2.0, 2.0), 0.4, (-2.0, 2.0))
    norm = R.norm_formula(mu, -3, 3)
    assert abs(v) <= norm * 3 + 1e-9


# ── теорема 17: склеювання мір ─────────────────────────────────────


def _local_pair():
    return [
        ((-5.0, 1.0), R.lebesgue() + R.dirac(0.0)),
        ((0.0, 5.0), R.lebesgue() + R.dirac(2.0)),
    ]


def _phi(x):
    x = np.asarray(x, dtype=float)
    return np.maximum(0.0, 1 - (x - 1) ** 2 / 9)


def test_theorem17_gluing_matches_global():
    glued = R.glue_measures(_local_pair(), _phi, -2.0, 4.0)
    # глобальна міра dx + δ₀ + δ₂: ∫φ = 4, φ(0) = φ(2) = 8/9
    assert np.isclose(glued, 4 + 16 / 9, atol=1e-6)


@FAST
@given(st.floats(0.3, 0.9), st.floats(0.1, 0.7))
def test_theorem17_independent_of_partition(b1, a2):
    # інше покриття з тими самими мірами на перетині — той самий результат
    if a2 >= b1:
        a2, b1 = b1 - 0.05, a2 + 0.05
    local = [
        ((-5.0, 1.0 + b1), R.lebesgue() + R.dirac(0.0)),
        ((a2, 5.0), R.lebesgue() + R.dirac(2.0)),
    ]
    assert np.isclose(R.glue_measures(local, _phi, -2.0, 4.0), 4 + 16 / 9, atol=1e-6)


def test_theorem17_needs_agreement_on_overlaps():
    # μ₁ = dx, μ₂ = 2dx — на перетині ]0, 1[ не рівні: результат залежить від розбиття
    v1 = R.glue_measures(
        [((-5.0, 1.0), R.lebesgue()), ((0.0, 5.0), 2 * R.lebesgue())], _phi, -2.0, 4.0
    )
    v2 = R.glue_measures(
        [((-5.0, 1.6), R.lebesgue()), ((0.0, 5.0), 2 * R.lebesgue())], _phi, -2.0, 4.0
    )
    assert abs(v1 - v2) > 0.05


def test_task_sharded_aggregation():
    # задача 7: події на шардах S₁ = ]−∞, 6[, S₂ = ]4, ∞[ з реплікацією на перетині
    events = [(0.5, 10.0), (2.0, 3.0), (4.5, 7.0), (5.2, 1.0), (5.9, 4.0), (8.0, 6.0)]
    shard1 = R.atomic([t for t, _ in events if t < 6], [v for t, v in events if t < 6])
    shard2 = R.atomic([t for t, _ in events if t > 4], [v for t, v in events if t > 4])
    one = lambda x: np.ones_like(np.asarray(x, dtype=float))  # noqa: E731
    total = sum(v for _, v in events)
    naive = shard1(R.TestFn((-1, 0, 10, 11), (0, 1, 1, 0))) + shard2(
        R.TestFn((-1, 0, 10, 11), (0, 1, 1, 0))
    )
    assert np.isclose(naive, total + 7 + 1 + 4)  # подвійний облік реплік
    glued = R.glue_measures([((-20.0, 6.0), shard1), ((4.0, 20.0), shard2)], one, -1.0, 11.0)
    assert np.isclose(glued, total)
