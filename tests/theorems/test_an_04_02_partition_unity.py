"""Шварц, гл. IV §2 (частина 2) — розбиття одиниці: леми 1–3, теорема 11, наслідки 1–8,
теорема 12 (продовження Тітце). Висновки — hypothesis; умови — контрприклади."""

from __future__ import annotations

import math

import numpy as np
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import partition_unity as P

FAST = settings(max_examples=30, deadline=None)


# ── лема 1: шапочки ─────────────────────────────────────────────────────────


@given(st.floats(0.1, 1.0), st.floats(-3, 3))
def test_lemma1_tent(eta, t):
    v = float(P.tent_F(abs(t), eta))
    assert 0 <= v <= 1 and (v == 0) == (abs(t) >= eta)
    assert float(P.tent_F(0.0, eta)) == eta > 0


def test_lemma1_tent_needs_eta_le_1():
    # (IV, 2; 22): F(0) = η, тож умова 0 ≤ F ≤ 1 вимагає η ≤ 1 (інакше ділимо на η)
    assert float(P.tent_F(0.0, 2.0)) == 2.0 > 1


def test_smooth_G_values():
    s = np.linspace(-2, 3, 1001)
    g = P.smooth_G(s, 1.2)
    assert np.all((0 <= g) & (g <= 1))
    assert np.all(g[s >= 1.44] == 0) and np.all(g[s < 1.44] > 0)
    assert float(P.smooth_G(0.0, 1.2)) == math.exp(-1 / 1.44)


def test_formula24_polynomials():
    ps = P.g_derivative_polys(4)
    # P₁ = −u², P₂ = u⁴ − 2u³, P₃ = −u⁶ + 6u⁵ − 6u⁴
    assert np.allclose(ps[1].coef, [0, 0, -1])
    assert np.allclose(ps[2].coef, [0, 0, 0, -2, 1])
    assert np.allclose(ps[3].coef, [0, 0, 0, 0, -6, 6, -1])


@FAST
@given(st.integers(1, 4), st.floats(0.5, 1.5), st.floats(-0.9, 0.95))
def test_formula24_matches_finite_differences(k, eta, frac):
    s = frac * eta * eta
    h = 1e-4 * eta * eta
    num = (P.smooth_G_derivative(s + h, eta, k - 1) - P.smooth_G_derivative(s - h, eta, k - 1)) / (
        2 * h
    )
    # біля межі носія (s → η²) вищі похідні великі, і центральна різниця має відносну похибку
    # ~10⁻⁴ (hypothesis: k = 3, η = 0.75, frac = 0.9375)
    assert np.isclose(P.smooth_G_derivative(s, eta, k), num, rtol=1e-3, atol=1e-8)


def test_G_flat_at_boundary():
    # усі похідні → 0 при s → η² зліва: G ∈ C^∞, а ряд Тейлора в η² нульовий
    eta = 1.0
    for k in range(6):
        vals = [abs(float(P.smooth_G_derivative(1 - d, eta, k))) for d in (1e-2, 3e-3, 1e-3)]
        assert vals[-1] < 1e-300 or vals[-1] < vals[0]
        assert vals[-1] < 1e-100


def test_lemma1_rn_bump_support():
    rng = np.random.default_rng(0)
    pts = rng.uniform(-2, 2, size=(4000, 2))
    a, eta = np.array([0.3, -0.2]), 0.7
    v = P.bump_rn(pts, a, eta)
    d = np.linalg.norm(pts - a, axis=1)
    assert np.all((v > 0) == (d < eta)) and np.all(v <= 1)
    assert float(P.bump_rn(a, a, eta)) > 0


def test_r_not_differentiable_r2_smooth():
    # r = d(a, x) не диференційовна в a (|t|), а r² — многочлен: тому γ₁ = G(r²), а не G(r)
    h = 1e-6
    assert (
        np.isclose((abs(h) - abs(-h)) / (2 * h), 0)
        and np.isclose(abs(h) / h, 1)
        and np.isclose(abs(-h) / -h, -1)
    )
    assert np.isclose(((h**2) - (-h) ** 2) / (2 * h), 0)


# ── теорема 11: розбиття одиниці ─────────────────────────────────────────────


@FAST
@given(st.integers(2, 12), st.floats(0.05, 1.0))
def test_theorem11_sum_one_and_supports(n, overlap):
    cover = P.uniform_cover(-2, 2, n, overlap)
    x = np.linspace(-2, 2, 3001)
    al = P.Partition(cover).alphas(x)
    assert np.allclose(al.sum(axis=0), 1.0)
    assert np.all((al >= 0) & (al <= 1))
    for (a, b), row in zip(cover, al, strict=True):
        assert np.all(row[(x <= a) | (x >= b)] == 0)  # носій αᵢ у ]aᵢ, bᵢ[ (замикання — у Ωᵢ)


def test_theorem11_locally_finite_infinite_cover():
    # нескінченне покриття ℝ інтервалами ]k − 1, k + 1[, k ∈ ℤ: в околі кожної точки ≤ 3 ненульових αₖ
    cover = tuple((k - 1.0, k + 1.0) for k in range(-50, 51))
    x = np.linspace(-20, 20, 4001)
    al = P.Partition(cover).alphas(x)
    assert np.allclose(al.sum(axis=0), 1.0)
    assert (al > 0).sum(axis=0).max() <= 2


def test_cover_needed():
    # якщо інтервали не покривають точку — розбиття одиниці неможливе
    part = P.Partition(((0.0, 1.0), (2.0, 3.0)))
    try:
        part.alphas(np.array([1.5]))
    except ValueError:
        return
    raise AssertionError


# ── лема 3: вичерпання ──────────────────────────────────────────────────────


def test_lemma3_shells():
    for n in range(0, 30):
        (k0, k1), (u0, u1) = P.exhaustion_shells(n)
        assert u0 < k0 and k1 < u1  # Kₙ ⊂ Uₙ
    # Kₙ покривають усе: кожне r ≥ 0 лежить у якомусь [n, n + 1]
    for r in np.linspace(0, 40, 401):
        assert any(k0 <= r <= k1 for k0, k1 in (P.exhaustion_shells(n)[0] for n in range(42)))
    # кожен компакт ‖x‖ ≤ R перетинає лише скінченно Ūₙ: n ≤ R + 1
    for radius in (0.5, 3.0, 17.2):
        assert P.shells_meeting(radius) == list(range(math.floor(radius + 1) + 1))


def test_lemma3_footnote_radius():
    # виноска с. 458 пише Uₙ = {n − 1 < ‖x‖ < n + 1}; але тоді Kₙ = {n ≤ ‖x‖ ≤ n + 1} ⊄ Uₙ
    # (точки ‖x‖ = n + 1). З означень Eₙ = C_{n+1} − C̊_{n−2} = {n − 1 ≤ ‖x‖ ≤ n + 2}
    (_k0, k1), (u0, u1) = P.exhaustion_shells(5)
    assert (u0, u1) == (4.0, 7.0)
    assert not (k1 < 5 + 1)  # з «n + 1» Kₙ не поміщався б у відкритий шар


# ── наслідки 1–2: Урисон ──────────────────────────────────────────────────


@FAST
@given(st.floats(-3, -1), st.floats(0.3, 1.5), st.floats(0.2, 1.0))
def test_corollary2_urysohn(a0, gap, margin):
    a = (a0, a0 + 1)
    b = (a[1] + gap, a[1] + gap + 1)
    assume(gap > margin)
    al = P.urysohn_1d([a], [b], margin)
    x = np.linspace(a0 - 2, b[1] + 2, 2001)
    v = al(x)
    assert np.all((v >= 0) & (v <= 1))
    near_a = (x >= a[0] - margin / 4) & (x <= a[1] + margin / 4)
    near_b = (x >= b[0] - margin / 4) & (x <= b[1] + margin / 4)
    assert np.allclose(v[near_a], 1) and np.allclose(v[near_b], 0)


def test_corollary6_normal_separation():
    # три неперетинні замкнені множини → G = Σ i·αᵢ, Vᵢ = {i − 1/2 < G < i + 1/2} — неперетинні околи
    sets = [(-3.0, -2.0), (0.0, 0.5), (2.0, 4.0)]
    margin = 0.6
    alphas = [P.urysohn_1d([s], [t for t in sets if t != s], margin) for s in sets]
    x = np.linspace(-5, 6, 4001)
    g = sum((i + 1) * al(x) for i, al in enumerate(alphas))
    for i, (lo, hi) in enumerate(sets, start=1):
        inside = (x >= lo) & (x <= hi)
        assert np.all(np.abs(g[inside] - i) < 0.5)
    vs = [(g > i - 0.5) & (g < i + 0.5) for i in (1, 2, 3)]
    assert not np.any(vs[0] & vs[1]) and not np.any(vs[1] & vs[2])


# ── наслідок 3: функція зі значеннями eᵢ біля Fᵢ ─────────────────────────


def test_corollary3_sup_norm_is_max():
    e = [np.array([1.0, 0.0]), np.array([0.0, 2.0]), np.array([-1.5, 1.5])]
    sets = [(-3.0, -2.0), (0.0, 0.5), (2.0, 4.0)]
    alphas = [P.urysohn_1d([s], [t for t in sets if t != s], 0.6) for s in sets]
    x = np.linspace(-5, 6, 3001)
    tot = sum(al(x) for al in alphas)
    # (25) вимагає Σαᵢ = 1: нормуємо (у теоремі 11 це вже так)
    f = sum(np.outer(al(x) / tot, ei) for al, ei in zip(alphas, e, strict=True))
    norms = np.linalg.norm(f, axis=1)
    assert norms.max() <= max(np.linalg.norm(ei) for ei in e) + 1e-12
    assert np.isclose(norms.max(), max(np.linalg.norm(ei) for ei in e))


# ── наслідок 4: склеювання ───────────────────────────────────────────────


def test_corollary4_glued_extension():
    # F = {0} ∪ [1, 2]; g = 5 у 0, g(t) = t² на [1, 2]; локальні продовження: G₀ ≡ 5, G₁(t) = t²
    local = [((-0.4, 0.4), lambda t: 5 + 0 * t), ((0.6, 2.4), lambda t: t * t)]
    f_set = [(0.0, 0.0), (1.0, 2.0)]
    x = np.linspace(-1, 3, 40001)
    G = P.glue_extension(local, f_set, x)
    on_f = (np.abs(x) < 1e-12) | ((x >= 1) & (x <= 2))
    exact = np.where(np.abs(x) < 1e-12, 5.0, x * x)
    assert np.allclose(G[on_f], exact[on_f])
    # неперервність: стрибки між сусідніми вузлами сітки малі
    assert np.max(np.abs(np.diff(G))) < 0.05


def test_corollary4_needs_complement_term():
    # без α₀ для ∁F (лише Σβ_a G_a / Σβ_a) G стрибає на межі V_a — розрив
    local = [((-0.4, 0.4), lambda t: 5 + 0 * t)]
    x = np.linspace(-1, 1, 20001)
    be = P.Partition(tuple(iv for iv, _ in local)).betas(x)[0]
    naive = np.where(be > 0, 5.0, 0.0)
    assert np.max(np.abs(np.diff(naive))) == 5.0


# ── наслідок 8: розкладні функції ───────────────────────────────────────


@FAST
@given(st.integers(10, 60), st.floats(0.6, 0.95))
def test_corollary8_decomposable(n, frac):
    def f(t):
        t = np.asarray(t, dtype=float)
        inside = np.abs(t) < 1
        return np.stack([np.sin(np.pi * t) ** 2 * inside, np.cos(t) * inside * (1 - t * t)], -1)

    centres = np.linspace(-1, 1, n)
    r = frac * 2.0 / (n - 1) * 1.5
    x = np.linspace(-1.5, 1.5, 1501)
    fe = P.decomposable_approx(f, (-1.0, 1.0), centres, r, x)
    # ε = найбільше коливання f на Vᵢ
    eps = 0.0
    for c in centres:
        loc = x[np.abs(x - c) < r]
        if len(loc):
            eps = max(eps, float(np.max(np.linalg.norm(f(loc) - f(c), axis=1))))
    assert np.max(np.linalg.norm(fe - f(x), axis=1)) <= eps + 1e-9
    # і | ‖f‖ − Σ‖gᵢ‖φᵢ | ≤ ε: та сама побудова для скалярної ‖f‖
    fn = P.decomposable_approx(lambda t: np.linalg.norm(f(t), axis=-1), (-1.0, 1.0), centres, r, x)[
        :, 0
    ]
    assert np.max(np.abs(np.linalg.norm(f(x), axis=1) - fn)) <= eps + 1e-9


def test_corollary8_rank_finite():
    # значення f_ε лежать у span{f(aᵢ)} — функція скінченного рангу
    def f(t):
        return (
            np.stack([np.asarray(t), np.asarray(t) ** 2, np.asarray(t) ** 3], -1)
            * (np.abs(np.asarray(t)) < 1)[..., None]
        )

    centres = [-0.5, 0.0, 0.5]
    x = np.linspace(-1.5, 1.5, 301)
    fe = P.decomposable_approx(f, (-1.0, 1.0), centres, 0.6, x)
    assert np.linalg.matrix_rank(fe, tol=1e-9) <= len(centres)


# ── теорема 12: Тітце ───────────────────────────────────────────────────


@given(
    st.lists(
        st.tuples(st.floats(-10, 10), st.floats(-5, 5)),
        min_size=2,
        max_size=12,
        unique_by=lambda t: round(t[0], 4),
    )
)
def test_theorem12_sup_inf_preserved_1d(pairs):
    ys, gs = zip(*pairs, strict=True)
    G = P.tietze_extend_1d(ys, gs)
    x = np.linspace(-20, 20, 4001)
    assert np.isclose(G(np.array(ys)), np.array(gs)).all()
    assert np.max(G(x)) <= max(gs) + 1e-12 and np.min(G(x)) >= min(gs) - 1e-12


@FAST
@given(st.integers(0, 10**6))
def test_theorem12_vector_metric(seed):
    rng = np.random.default_rng(seed)
    ys = rng.uniform(-1, 1, size=(8, 2))
    gs = rng.normal(size=(8, 3))
    x = rng.uniform(-3, 3, size=(500, 2))
    G = P.dugundji_extend_metric(ys, gs, x)
    assert np.allclose(P.dugundji_extend_metric(ys, gs, ys), gs)
    assert np.linalg.norm(G, axis=1).max() <= np.linalg.norm(gs, axis=1).max() + 1e-9


def test_theorem12_closed_needed():
    # Y не замкнена: Y = ]0, 1], g(y) = sin(1/y) неперервна на Y, але продовження в 0 неможливе
    ys = 1 / np.linspace(1, 400, 4000)
    gs = np.sin(1 / ys)
    near0 = gs[ys < 0.01]
    assert near0.max() > 0.99 and near0.min() < -0.99  # немає границі в 0


# ── задачі ──────────────────────────────────────────────────────────


@given(st.integers(8, 512))
def test_task_hann_cola(n):
    # вікна Ганна з кроком n/2 — розбиття одиниці на [n/2, кінець − n/2]
    t = np.linspace(n / 2, 10 * n, 3001)
    s = P.hann_shift_sum(t, n, n / 2, range(0, 22))
    assert np.allclose(s, 1.0)


def test_task_hann_wrong_hop():
    # крок n/3 — сума стала (1,5), але не 1; крок 0,4n — сума коливається: не COLA
    n = 64
    t = np.linspace(n, 8 * n, 2001)
    assert np.allclose(P.hann_shift_sum(t, n, n / 3, range(0, 40)), 1.5)
    s = P.hann_shift_sum(t, n, 0.4 * n, range(0, 40))
    assert s.max() - s.min() > 0.05


@FAST
@given(st.integers(3, 12), st.floats(1e-3, 0.1))
def test_task_pu_blend_error(m, eps):
    # локальні наближення з похибкою ≤ εᵢ ⇒ склеєне має похибку ≤ max εᵢ
    f = np.sin
    cover = P.uniform_cover(0, 2 * np.pi, m, 0.4)
    rng = np.random.default_rng(m)
    errs = rng.uniform(0, eps, size=m)
    local = []
    for (a, b), e in zip(cover, errs, strict=True):
        c = (a + b) / 2

        def g(x, c=c, e=e):
            # дотичний многочлен Тейлора 3-го степеня + зсув на ±e (локально точне до e)
            d = x - c
            return np.sin(c) + np.cos(c) * d - np.sin(c) * d**2 / 2 - np.cos(c) * d**3 / 6 + e

        local.append(((a, b), g))
    x = np.linspace(0, 2 * np.pi, 2001)
    blended = P.pu_blend(local, x)
    # локальна похибка на своєму інтервалі: Тейлор + e
    loc_err = []
    for (a, b), g in local:
        xs = np.linspace(max(a, 0), min(b, 2 * np.pi), 400)
        loc_err.append(np.max(np.abs(g(xs) - f(xs))))
    assert np.max(np.abs(blended - f(x))) <= max(loc_err) + 1e-12
