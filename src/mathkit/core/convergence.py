"""Граничні теореми інтеграла Лебега за Шварцом (гл. IV §4, с. 534–551): Єгоров (рівномірна
збіжність поза малою множиною), Лузін, мажорована збіжність, монотонна збіжність («теорема Фату»
Шварца), почленне інтегрування рядів (теорема 37) і підпослідовність, що збігається м. в.
(теорема 38); контрприклади: «біжуча сходинка», «голка» n^α 1_(0,1/n], «друкарська машинка»."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np
from scipy import integrate

# ── теорема 33 (Єгоров) на прикладі xⁿ ────────────────────────────────────────


def egorov_power(delta: float, n: int) -> float:
    """sup |xⁿ − 0| на K_δ = [0, 1 − δ]: (1 − δ)ⁿ → 0 — рівномірна збіжність поза множиною
    міри δ. На всьому [0, 1[ sup = 1 для кожного n."""
    return (1 - delta) ** n


def egorov_index(delta: float, eps: float) -> int:
    """Найменше n, з якого (1 − δ)ⁿ ≤ ε: n ≥ ln ε / ln(1 − δ)."""
    return math.ceil(math.log(eps) / math.log(1 - delta))


def egorov_bad_set(fs: Sequence[np.ndarray], f: np.ndarray, eps: float, m: int) -> np.ndarray:
    """𝒜_(m,ε) = ⋃_(n≥m) {|fₙ − f| > ε} на сітці (булева маска)."""
    bad = np.zeros_like(f, dtype=bool)
    for fn in fs[m:]:
        bad |= np.abs(fn - f) > eps
    return bad


# ── контрприклади до теореми Лебега ───────────────────────────────────────────


def spike(alpha: float, n: int) -> Callable:
    """fₙ = n^α на ]0, 1/n], 0 поза ним (IV, 4; 11): → 0 поточково, ∫ fₙ = n^(α−1)."""
    return lambda x: np.where(
        (np.asarray(x) > 0) & (np.asarray(x) <= 1 / n), float(n) ** alpha, 0.0
    )


def spike_integral(alpha: float, n: int) -> float:
    return float(n) ** (alpha - 1)


def spike_envelope_integral(alpha: float, terms: int) -> float:
    """∫₀¹ [1/x]^α dx = Σ_k k^α (1/k − 1/(k+1)) — найменша спільна мажоранта (IV, 4; 12);
    часткова сума ряду, що збігається ⇔ α < 1."""
    k = np.arange(1, terms + 1, dtype=float)
    return float(np.sum(k**alpha * (1 / k - 1 / (k + 1))))


def moving_step(n: int) -> Callable:
    """fₙ = 1_[n, ∞[ (IV, 4; 2): → 0 поточково, але ∫* fₙ = ∞; рівномірної збіжності поза
    множиною скінченної міри немає."""
    return lambda x: np.where(np.asarray(x) >= n, 1.0, 0.0)


# ── «друкарська машинка» (зауваження до теореми 38) ──────────────────────────


def harmonic_arcs(n_max: int) -> list[tuple[float, float]]:
    """Дуги [aₙ, aₙ₊₁] на колі довжини 1 (Шварц — 2π з dθ; тут нормуємо), aₙ = Hₙ = 1 + … + 1/n."""
    out, a = [], 1.0
    for n in range(1, n_max + 1):
        b = a + 1 / (n + 1)
        out.append((a, b))
        a = b
    return out


def on_arc(x: float, arc: tuple[float, float]) -> bool:
    """x ∈ [a, b] на колі ℝ/ℤ (дуга довжини < 1)."""
    a, b = arc
    t = (x - a) % 1.0
    return t <= (b - a) + 1e-15


def typewriter_hits(x: float, n_max: int) -> list[int]:
    """Номери n ≤ n_max, для яких fₙ(x) = 1 — їх нескінченно багато (Σ 1/n = ∞)."""
    return [n for n, arc in enumerate(harmonic_arcs(n_max), start=1) if on_arc(x, arc)]


def typewriter_subsequence(c: float, n_max: int) -> list[int]:
    """Підпослідовність p₁ < p₂ < …, для якої дуга [a_p, a_(p+1)] містить c: тоді
    f_(p_k)(x) → 0 для кожного x ≠ c (теорема 38)."""
    return typewriter_hits(c, n_max)


# ── теорема 37: ряд з Σ ∫ |uₙ| < ∞ ────────────────────────────────────────────


def rational_spikes(points: Sequence[float], x: np.ndarray, power: float = 0.5) -> np.ndarray:
    """S_m(x) = Σ_(n<m) 2^(−n) |x − rₙ|^(−power): кожен доданок має ∫₀¹ ≤ 2^(−n) · 2/(1−power)·…,
    ряд інтегралів збігається ⇒ S < ∞ м. в., хоча S = ∞ у кожному rₙ і необмежена на кожному
    інтервалі."""
    s = np.zeros_like(x, dtype=float)
    for n, r in enumerate(points):
        with np.errstate(divide="ignore"):
            s += 2.0**-n * np.abs(x - r) ** -power
    return s


def spike_term_integral(r: float, power: float = 0.5) -> float:
    """∫₀¹ |x − r|^(−p) dx = (r^(1−p) + (1−r)^(1−p)) / (1 − p) ≤ 2^p/(1 − p)."""
    q = 1 - power
    return (r**q + (1 - r) ** q) / q


# ── теорема 36 і наслідки: ряди з додатними членами ───────────────────────────


def dilog_series(terms: int) -> float:
    """∫₀¹ −ln(1 − x)/x dx = Σ ∫₀¹ x^(n−1)/n dx = Σ 1/n² (наслідок 4: перестановка Σ і ∫)."""
    n = np.arange(1, terms + 1, dtype=float)
    return float(np.sum(1 / n**2))


def dilog_quad() -> float:
    return integrate.quad(lambda x: -math.log1p(-x) / x if x else 1.0, 0, 1, limit=200)[0]


# ── задачі: диференціювання під знаком інтеграла ──────────────────────────────


def gauss_fourier(t: float) -> float:
    """F(t) = ∫ e^(−x²) cos(tx) dx (квадратура)."""
    return integrate.quad(lambda x: math.exp(-x * x) * math.cos(t * x), -np.inf, np.inf)[0]


def gauss_fourier_derivative(t: float) -> float:
    """F'(t) = −∫ x e^(−x²) sin(tx) dx — похідна під знаком інтеграла (мажоранта |x| e^(−x²))."""
    return -integrate.quad(lambda x: x * math.exp(-x * x) * math.sin(t * x), -np.inf, np.inf)[0]


def gauss_fourier_exact(t: float) -> float:
    """Розв'язок F' = −(t/2) F, F(0) = √π: F(t) = √π e^(−t²/4)."""
    return math.sqrt(math.pi) * math.exp(-t * t / 4)


def threshold_loss_grads(theta: float, h: float, xs: np.ndarray) -> tuple[float, float, float]:
    """ℓ(θ, x) = 1[x < θ], x ~ U(0, 1): E ℓ = θ, тож ∇E = 1, але ∂ℓ/∂θ = 0 м. в. і E ∇ℓ = 0.
    Повертає (різницеве ∇E за вибіркою, E поточкової похідної, sup різницевого відношення = 1/h).
    Різницеві відношення (ℓ(θ+h, x) − ℓ(θ, x))/h = (1/h)·1[θ ≤ x < θ+h] не мають спільної
    інтегровної мажоранти — теорема Лебега не застосовна."""
    q = ((xs < theta + h).astype(float) - (xs < theta).astype(float)) / h
    return float(q.mean()), 0.0, float(q.max())
