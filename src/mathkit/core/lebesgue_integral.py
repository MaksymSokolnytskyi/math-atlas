"""Інтеграл Лебега за Шварцом (гл. IV §3, с. 520–533): інтеграл етажної функції (IV, 3; 14),
верхній інтеграл через зрізки f_(M,K), нерівність Маркова (IV, 3; 19), суми Лебега («шари»),
лема 2 (етажна → неперервна з малою «поганою» множиною), побудова теореми 30 (покриття
околами → етажна функція → μ(φ)), L¹-наближення неперервними (теорема 32) і обрізання
важкого хвоста (MSE ≈ 1/M² + Var/n)."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence

import numpy as np

from mathkit.core.measure_sets import cdf_left
from mathkit.core.radon import Measure, TestFn, _quad

# ── (IV, 3; 14): інтеграл етажної функції ─────────────────────────────────────


def step_integral(values: Sequence, measures: Sequence[float]):
    """∫f dμ = Σ fᵢ μ(Xᵢ) — значення fᵢ можуть бути векторами (масиви однакової форми)."""
    return sum(
        (np.asarray(v) * m for v, m in zip(values, measures, strict=True)),
        start=0 * np.asarray(values[0]),
    )


def half_open_measure(mu: Measure, a: float, b: float, lo: float) -> float:
    """μ([a, b[) = F(b−) − F(a−) для міри, зосередженої на [lo, +∞[."""
    return cdf_left(mu, b, lo) - cdf_left(mu, a, lo)


# ── верхній інтеграл: зрізки f_(M,K) ──────────────────────────────────────────


def truncation(f: Callable, M: float, K: tuple[float, float]) -> Callable:
    """f_(M,K) = min(f, M) на K, 0 поза K — обмежена функція з компактним носієм."""
    a, b = K

    def g(x):
        x = np.asarray(x, dtype=float)
        with np.errstate(divide="ignore", invalid="ignore"):
            v = np.minimum(f(x), M)
        return np.where((x >= a) & (x <= b), np.nan_to_num(v, nan=M, posinf=M), 0.0)

    return g


def truncated_integrals(
    f: Callable, Ms: Sequence[float], Ks: Sequence[tuple[float, float]], points: Sequence = ()
) -> list[float]:
    """∫ f_(Mₙ,Kₙ) dx (квадратура по шматках) — неспадна послідовність, що прямує до ∫* f."""
    out = []
    for M, (a, b) in zip(Ms, Ks, strict=True):
        g = truncation(f, M, (a, b))
        out.append(float(np.real(_quad(lambda x, g=g: float(g(x)), a, b, points))))
    return out


def sqrt_truncated_exact(M: float) -> float:
    """∫₀¹ min(x^(−1/2), M) dx = 2 − 1/M (M ≥ 1): верхній інтеграл 2 = lim."""
    return 2 - 1 / M


def harmonic_truncated_exact(M: float) -> float:
    """∫₀¹ min(1/x, M) dx = 1 + ln M (M ≥ 1): → +∞, хоча 1/x скінченна всюди на ]0, 1]."""
    return 1 + math.log(M)


# ── теорема 26: нерівність Маркова ────────────────────────────────────────────


def markov_check(f_vals: np.ndarray, weights: np.ndarray, t: float) -> tuple[float, float]:
    """(t · μ{f ≥ t}, ∫ f) для етажної f ≥ 0 зі значеннями f_vals на множинах ваги weights."""
    f_vals, weights = np.asarray(f_vals, float), np.asarray(weights, float)
    return float(t * weights[f_vals >= t].sum()), float((f_vals * weights).sum())


def markov_extremal(t: float, total: float = 1.0) -> tuple[float, float]:
    """Екстремаль: f = t на множині міри total/t, 0 поза нею — рівність t μ{f ≥ t} = ∫ f."""
    return t, total / t


# ── суми Лебега: «горизонтальні шари» ─────────────────────────────────────────


def lebesgue_sums(
    f_vals: np.ndarray, weights: np.ndarray, levels: Sequence[float]
) -> tuple[float, float]:
    """Нижня й верхня суми Лебега Σ tₖ μ{tₖ ≤ f < tₖ₊₁} і Σ tₖ₊₁ μ{…} для 0 = t₀ < … < t_m,
    f < t_m. Різниця ≤ max Δt · μ(носія) — збіжність без жодної умови на неперервність f."""
    f_vals, weights = np.asarray(f_vals, float), np.asarray(weights, float)
    lo = hi = 0.0
    for t0, t1 in itertools.pairwise(levels):
        m = float(weights[(f_vals >= t0) & (f_vals < t1)].sum())
        lo += t0 * m
        hi += t1 * m
    return lo, hi


def layer_cake(survival: Callable, t_max: float, n: int = 4000) -> float:
    """∫ f dμ = ∫₀^∞ μ{f > t} dt — «пиріг шарів» (метод трапецій на [0, t_max])."""
    ts = np.linspace(0.0, t_max, n + 1)
    vals = np.array([survival(t) for t in ts])
    return float(np.sum((vals[1:] + vals[:-1]) / 2) * (t_max / n))


# ── лема 2: етажна → неперервна ───────────────────────────────────────────────


def ramp_continuous(cuts: Sequence[float], vals: Sequence[float], delta: float) -> TestFn:
    """Лема 2 на прямій з dx: ступінчаста g (vals на [cᵢ, cᵢ₊₁[, 0 поза [c₀, c_N]) →
    неперервна γ, що відрізняється від g лише на рампах сумарної довжини ≤ δ."""
    cuts = list(cuts)
    n_cuts = len(cuts)
    gap = min(b - a for a, b in itertools.pairwise(cuts))
    w = min(delta / (2 * n_cuts), gap / 3)
    levels = [0.0, *vals, 0.0]
    xs, ys = [], []
    for i, c in enumerate(cuts):
        xs += [c - w, c + w]
        ys += [levels[i], levels[i + 1]]
    return TestFn(tuple(xs), tuple(ys))


def step_eval(cuts: Sequence[float], vals: Sequence[float], x) -> np.ndarray:
    """Значення ступінчастої g = vals на [cᵢ, cᵢ₊₁[, 0 поза [c₀, c_N[."""
    x = np.asarray(x, dtype=float)
    idx = np.searchsorted(np.asarray(cuts), x, side="right") - 1
    v = np.asarray([*vals, 0.0])
    inside = (idx >= 0) & (idx < len(vals))
    return np.where(inside, v[np.clip(idx, 0, len(vals))], 0.0)


# ── теорема 30: покриття околами → етажна функція ─────────────────────────────


def cover_step(
    phi: Callable, a: float, b: float, eps: float, h0: float = 0.5
) -> tuple[list[tuple[float, float]], list[float]]:
    """Побудова Шварца для φ з носієм у [a, b]: центри a₁ < a₂ < … з кроком h, околи
    V_(aᵢ) = ]aᵢ − h, aᵢ + h[, де |φ(x) − φ(aᵢ)| ≤ ε; C₁ = V₁, Cᵢ = Vᵢ ∖ (V₁ ∪ … ∪ Vᵢ₋₁).
    Повертає ([(lo, hi)] для Cᵢ — напіввідкриті [lo, hi[, крім першого, відкритого) і φ(aᵢ).
    Крок h ділимо навпіл, доки коливання на кожному околі не стане ≤ ε (перевірка на сітці)."""
    h = h0
    while True:
        centres = np.arange(a, b + h, h)
        ok = True
        for c in centres:
            xs = np.linspace(c - h, c + h, 41)
            if np.max(np.abs(phi(xs) - phi(c))) > eps:
                ok = False
                break
        if ok:
            break
        h /= 2
    cells = [(float(centres[0] - h), float(centres[0] + h))]
    cells += [(float(c), float(c + h)) for c in centres[1:]]
    return cells, [float(phi(c)) for c in centres]


def cover_step_integral(mu: Measure, phi: Callable, a: float, b: float, eps: float) -> float:
    """Σ φ(aᵢ) μ(Cᵢ) — інтеграл етажної f_ε з теореми 30; → μ(φ) при ε → 0."""
    cells, vals = cover_step(phi, a, b, eps)
    lo = cells[0][0] - 1.0
    total = 0.0
    for k, ((c0, c1), v) in enumerate(zip(cells, vals, strict=True)):
        m = half_open_measure(mu, c0, c1, lo)
        if k == 0:  # перший окіл відкритий: без атома в лівому кінці
            m -= sum(float(np.real(c)) for p, c in mu.atoms if p == c0)
        total += v * m
    return total


# ── теорема 32: L¹ проти рівномірної відстані ────────────────────────────────


def l1_distance(f: Callable, g: Callable, a: float, b: float, points: Sequence = ()) -> float:
    """∫_a^b |f − g| dx."""
    return float(np.real(_quad(lambda x: abs(f(x) - g(x)), a, b, points)))


def indicator(a: float, b: float) -> Callable:
    return lambda x: np.where((np.asarray(x) >= a) & (np.asarray(x) <= b), 1.0, 0.0)


def sinc_abs_integral(n: int) -> float:
    """∫₀^(nπ) |sin x| / x dx — росте як (2/π) ln n: sin x / x не інтегровна за Лебегом."""
    return sum(
        float(np.real(_quad(lambda x: abs(math.sin(x)) / x if x else 1.0, k * math.pi,
                            (k + 1) * math.pi)))
        for k in range(n)
    )  # fmt: skip


def sinc_integral(n: int) -> float:
    """∫₀^(nπ) sin x / x dx → π/2 (невласний інтеграл Рімана)."""
    return sum(
        float(np.real(_quad(lambda x: math.sin(x) / x if x else 1.0, k * math.pi,
                            (k + 1) * math.pi)))
        for k in range(n)
    )  # fmt: skip


# ── задачі: обрізання важкого хвоста ──────────────────────────────────────────


def clipped_moments(M: float) -> tuple[float, float]:
    """Для f(x) = x^(−1/2), X ~ U(0, 1): (E min(f, M), E min(f, M)²) = (2 − 1/M, 1 + 2 ln M)."""
    return 2 - 1 / M, 1 + 2 * math.log(M)


def clipped_mse(M: float, n: int) -> float:
    """MSE оцінки Монте-Карло ∫₀¹ x^(−1/2) = 2 середнім min(f(Xᵢ), M): зсув² + дисперсія / n."""
    m1, m2 = clipped_moments(M)
    return (1 / M) ** 2 + (m2 - m1**2) / n


def best_clip(n: int, grid: Sequence[float] | None = None) -> float:
    """argmin_M clipped_mse(M, n) на сітці; теорія: M* ≈ √n."""
    grid = np.geomspace(1.0, 1e6, 4000) if grid is None else np.asarray(grid)
    return float(grid[np.argmin([clipped_mse(M, n) for M in grid])])
