"""Шварц, гл. III §5: теорема 13A (рівність для дійсних функцій), контрприклад e^{2πix}, теорема 13
(нерівність) і її лема, зауваження до леми, наслідки 1–3, теорема 14, теорема 15 (неперервні частинні
похідні ⇒ C¹)."""

from __future__ import annotations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import derivatives as D

# ── Теорема 13A і контрприклад ────────────────────────────────────────────────────


def test_theorem13a_theta_exists():
    """(III, 5; 0): для дійсної f на ℝ² є θ ∈ ]0, 1[ з f(x+h) − f(x) = f'(x+θh)·h."""

    def f(p):
        return np.sin(p[0]) * p[1] + p[0] ** 2

    def df(p):
        return np.array([np.cos(p[0]) * p[1] + 2 * p[0], np.sin(p[0])])

    for x, h in [([0.1, 0.4], [1.0, 0.7]), ([-0.5, 1.0], [0.8, -1.3])]:
        th = D.mvt_thetas(f, df, x, h)
        assert len(th) >= 1 and all(0 < t < 1 for t in th)


def test_complex_mvt_fails():
    """e^{2πix} на [0, 1]: f(1) = f(0), але f'(x) = 2πi e^{2πix} ≠ 0 — рівність Лагранжа хибна;
    нерівність ‖f(1) − f(0)‖ = 0 ≤ 2π — правильна."""
    x = np.linspace(0, 1, 1001)
    fp = 2j * np.pi * np.exp(2j * np.pi * x)
    assert np.allclose(np.abs(fp), 2 * np.pi)
    assert abs(np.exp(2j * np.pi) - 1) < 1e-12


# ── Теорема 13 і лема ─────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10_000))
def test_theorem13_inequality(seed):
    """(III, 5; 1): ‖f(x+h) − f(x)‖ ≤ M‖h‖ для f: ℝ² → ℝ³ з M = sup ‖f'‖ на відрізку."""
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(3, 2))
    w = rng.normal(size=2)

    def f(p):
        return np.tanh(a @ p) + np.sin(w @ p)

    def df(p):
        return (1 - np.tanh(a @ p) ** 2)[:, None] * a + np.cos(w @ p) * np.ones((3, 1)) * w

    x, h = rng.normal(size=2), rng.normal(size=2)
    assert D.mvt_ratio(f, df, x, h, n=401) <= 1 + 1e-6


def test_lemma_curve_vs_scalar():
    """Лема (III, 5; 2–3): ‖f'(t)‖ ≤ g'(t) ⇒ ‖f(1) − f(0)‖ ≤ g(1) − g(0). Гвинтова лінія:
    ‖f'‖ = √(1 + (2π)²) = g' — пройдений шлях обмежує переміщення."""
    t = np.linspace(0, 1, 2001)
    f = np.c_[np.cos(2 * np.pi * t), np.sin(2 * np.pi * t), t]
    speed = np.sqrt(1 + (2 * np.pi) ** 2)
    g = speed * t
    assert np.linalg.norm(f[-1] - f[0]) <= g[-1] - g[0]
    # A_ε з доведення містить увесь [0, 1] — максимум β = 1
    inc = np.linalg.norm(f - f[0], axis=1)
    assert D.lemma_set(inc, g, t, 1e-3).all()


def test_lemma_strict_remark2():
    """Зауваження 2°: якщо хоч в одній точці ‖f'(c)‖ < g'(c), нерівність строга."""
    t = np.linspace(0, 1, 2001)
    f = np.c_[np.cos(np.pi * t), np.sin(np.pi * t)]  # півколо, ‖f'‖ = π
    g = np.pi * t  # рівність ‖f'‖ = g' всюди, але переміщення — хорда
    assert np.linalg.norm(f[-1] - f[0]) == pytest.approx(2.0)
    assert np.linalg.norm(f[-1] - f[0]) < g[-1] - g[0]


def test_remark4_rolle_right_derivative():
    """Зауваження 4°: для неперервної f з f(0) = f(1) і правою похідною є c₁ з f'₊(c₁) ≤ 0 і c₂ з
    f'₊(c₂) ≥ 0 (на прикладі «намету» 1 − |2x − 1| з однобічними похідними)."""
    x = np.linspace(0.001, 0.999, 999)
    right = np.where(x < 0.5, 2.0, -2.0)  # f'₊ = 2 при x < 1/2, −2 при x ≥ 1/2
    assert (right <= 0).any() and (right >= 0).any()


# ── Наслідки 1–3 ──────────────────────────────────────────────────────────────────


def test_corollary1_linear_correction():
    """(III, 5; 8): ‖f(x+h) − f(x) − Lh‖ ≤ ω‖h‖, ω = sup ‖f'(ξ) − L‖, L = f'(x)."""

    def f(p):
        return np.array([np.sin(p[0]) * p[1], np.exp(p[0] - p[1])])

    def df(p):
        return np.array(
            [[np.cos(p[0]) * p[1], np.sin(p[0])], [np.exp(p[0] - p[1]), -np.exp(p[0] - p[1])]]
        )

    x, h = np.array([0.3, 0.2]), np.array([0.2, -0.15])
    lin = df(x)
    ts = np.linspace(0, 1, 401)[1:-1]
    omega = max(np.linalg.norm(df(x + t * h) - lin, 2) for t in ts)
    lhs = np.linalg.norm(f(x + h) - f(x) - lin @ h)
    assert lhs <= omega * np.linalg.norm(h) + 1e-12


def test_corollary2_needs_convexity():
    """Наслідок 2 і виноска «опуклість суттєва»: на площині з розрізом φ = arg має ‖φ'‖ = 1/r ≤ 1
    при r ≥ 1, але точки (−1, ±ε) близькі, а кути відрізняються майже на 2π."""
    eps = 1e-6
    a, b = D.slit_angle(-1.0, eps), D.slit_angle(-1.0, -eps)
    assert abs(a - b) > 6.28
    assert abs(a - b) / (2 * eps) > 1e6  # жодна стала Ліпшиця не підходить
    # а на опуклій частині (півплощина x > 0, r ≥ 1) |Δφ| ≤ 1·|Δp|
    rng = np.random.default_rng(0)
    for _ in range(200):
        p, q = rng.uniform([1, -3], [4, 3], size=(2, 2))
        dphi = abs(D.slit_angle(*p) - D.slit_angle(*q))
        assert dphi <= np.linalg.norm(p - q) + 1e-12


def test_corollary3_uniform_differentiability():
    """Наслідок 3: якщо f' рівномірно неперервна, залишок → 0 рівномірно (sin); для x³ на ℝ
    (f' = 3x² не рівномірно неперервна) — ні."""
    xs = np.linspace(-50, 50, 20001)
    sin_r = [D.uniform_remainder(np.sin, np.cos, xs, h) for h in [1e-1, 1e-2, 1e-3]]
    assert sin_r[2] < sin_r[1] < sin_r[0] and sin_r[2] < 1e-3
    cube = [D.uniform_remainder(lambda x: x**3, lambda x: 3 * x**2, xs, h) for h in [1e-1, 1e-2]]
    assert cube[1] > 1.0  # ≈ 3·50·h — не прямує до нуля рівномірно на всій прямій


# ── Теорема 14 ────────────────────────────────────────────────────────────────────


def test_theorem14_limit_of_derivatives():
    """f(x) = x|x|: поза нулем f'(x) = 2|x| → 0 ⇒ f'(0) = 0 (теорема 14)."""
    h = np.array([1e-2, 1e-4, -1e-4])
    assert np.allclose((h * np.abs(h)) / h, np.abs(h))  # різницеве відношення = |h| → 0


def test_theorem14_not_necessary():
    """Обернене хибне: x² sin(1/x) диференційовна в 0 (f'(0) = 0), хоча f'(x) границі не має."""
    h = np.array([1e-3, 1e-5])
    assert np.all(np.abs(h**2 * np.sin(1 / h) / h) <= np.abs(h))
    xs = 1 / (np.pi * np.arange(1000, 1010))  # cos(1/x) = ±1 по черзі
    fp = 2 * xs * np.sin(1 / xs) - np.cos(1 / xs)
    assert fp.max() > 0.9 and fp.min() < -0.9


# ── Теорема 15 ────────────────────────────────────────────────────────────────────


def test_theorem15_continuous_partials():
    """Неперервні частинні ⇒ повна похідна: залишок (III, 5; 15) → 0 для f = x²y + sin(xy)."""

    def f(p):
        return p[0] ** 2 * p[1] + np.sin(p[0] * p[1])

    a = np.array([0.7, -0.4])
    lin = D.jacobian(f, a)
    errs = [D.worst_remainder(f, a, lin, r, n_dirs=120) for r in [1e-1, 1e-2, 1e-3]]
    assert errs[0] > errs[1] > errs[2]


def test_theorem15_partials_discontinuous_in_counterexample():
    """У (III, 3; 9) частинні є всюди, але ∂f/∂x розривна в нулі (інакше за теоремою 15 була б
    повна похідна)."""
    f = lambda p: D.schwartz_example(p[0], p[1])  # noqa: E731
    near = [D.jacobian(f, [x, x**2], h=1e-9)[0, 0] for x in [1e-1, 3e-2, 1e-2]]
    assert abs(near[-1]) > 1e3  # ∂f/∂x на параболі ≈ −3/x⁴, а в нулі ∂f/∂x = 1


def test_theorem15_remark1_one_partial_enough():
    """Зауваження 1°: досить неперервності ∂f/∂y і лише існування ∂f/∂x. f = g(x) + y, де
    g(x) = x² sin(1/x): ∂f/∂x розривна в 0, але f диференційовна в 0 з f'(0) = (0, 1)."""

    def f(p):
        x, y = p
        gx = x**2 * np.sin(1 / x) if x != 0 else 0.0
        return gx + y

    lin = np.array([[0.0, 1.0]])
    errs = [D.worst_remainder(f, [0.0, 0.0], lin, r, n_dirs=90) for r in [1e-2, 1e-3, 1e-4]]
    assert errs[-1] < 1e-3
