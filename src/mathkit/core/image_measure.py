"""Образ міри при відображенні (Шварц, гл. IV §6): H*φ = φ ∘ H, Hμ(φ) = μ(H*φ) (IV, 6; 3–4);
власні відображення (теорема 55 і наслідок — «неперервність на нескінченності»); перенесення мас
Дірака Hδ_(a) = δ_(H(a)) (IV, 6; 21) зі злиттям і скороченням; густина образу через гілки оберненого
(IV, 6; 17₃) і її окремі випадки — зсув (24₄) і гомотетія d(x/k) = dx/|k| (28); транзитивність
K(Hμ) = (K∘H)μ (теорема 61). Задачі: χ²₁ як образ гауссіани при x ↦ x², метод оберненої функції
розподілу, монотонне перенесення T = F_ν⁻¹ ∘ F_μ (одновимірний оптимальний транспорт),
GROUP BY як образ зваженої лічильної міри, полярна заміна (Бокс — Мюллер)."""

from __future__ import annotations

import itertools
import math
from collections import defaultdict
from collections.abc import Callable, Sequence

import numpy as np
from scipy import integrate

# ── Функції: прообраз H*φ = φ ∘ H ──────────────────────────────────────────────


def pullback(h: Callable, phi: Callable) -> Callable:
    """H*φ = φ ∘ H (IV, 6; 3)."""
    return lambda x: phi(h(x))


def bump(c: float, r: float) -> Callable:
    """Неперервна «шапочка» з носієм [c − r, c + r] — пробна функція з 𝒞(ℝ)."""
    return lambda x: np.maximum(0.0, 1.0 - np.abs(np.asarray(x, dtype=float) - c) / r)


# ── Атомарні міри: перенесення мас (IV, 6; 21) ─────────────────────────────────


def image_atomic(atoms: dict, h: Callable, tol: float = 1e-12) -> dict:
    """Hμ для μ = Σ cᵥ δ_(aᵥ): маси переносяться в H(aᵥ); маси, що потрапили в одну точку,
    додаються, а нульові підсумки викидаються (носій образу може зменшитися)."""
    out: dict = defaultdict(complex)
    for a, c in atoms.items():
        out[h(a)] += c
    return {y: (c.real if not c.imag else c) for y, c in out.items() if abs(c) > tol}


def apply_atomic(atoms: dict, phi: Callable) -> complex:
    """μ(φ) = Σ cᵥ φ(aᵥ)."""
    return sum(c * phi(a) for a, c in atoms.items())


def norm_atomic(atoms: dict) -> float:
    """‖μ‖ = Σ |cᵥ| для атомарної міри."""
    return float(sum(abs(c) for c in atoms.values()))


def support_atomic(atoms: dict, tol: float = 1e-12) -> set:
    return {a for a, c in atoms.items() if abs(c) > tol}


def compose(k: Callable, h: Callable) -> Callable:
    return lambda x: k(h(x))


# ── Міри з густиною на ℝ ───────────────────────────────────────────────────────


def apply_density(p: Callable, phi: Callable, lo: float, hi: float, points=()) -> float:
    """∫ φ(x) p(x) dx на [lo, hi] (решта вважається нульовою)."""
    cuts = [lo, *sorted(t for t in points if lo < t < hi), hi]
    return float(
        sum(
            integrate.quad(lambda x: phi(x) * p(x), a, b, limit=200)[0]
            for a, b in itertools.pairwise(cuts)
        )
    )


def image_apply_density(p: Callable, h: Callable, phi: Callable, lo, hi, points=()) -> float:
    """Hμ(φ) = ∫ φ(H(x)) p(x) dx (IV, 6; 4) — означення образу, без жодної формули густини."""
    return apply_density(p, pullback(h, phi), lo, hi, points)


def image_density(p: Callable, branches: Sequence[tuple[Callable, Callable]]) -> Callable:
    """Густина образу p dx при H, що на кожній гілці оборотна: q(y) = Σ p(Gᵢ(y)) |Gᵢ′(y)|,
    Gᵢ = (H|гілка)⁻¹ (IV, 6; 17₃); гілки, що не покривають y, мають повертати nan."""

    def q(y):
        y = np.asarray(y, dtype=float)
        tot = np.zeros_like(y)
        for g, dg in branches:
            with np.errstate(invalid="ignore", divide="ignore"):
                v = p(g(y)) * np.abs(dg(y))
            tot = tot + np.where(np.isfinite(v), v, 0.0)
        return tot

    return q


def translate_density(p: Callable, h: float) -> Callable:
    """τ_h(p dx) = p(x − h) dx (IV, 6; 24₄)."""
    return lambda x: p(np.asarray(x, dtype=float) - h)


def dilate_density(p: Callable, k: float) -> Callable:
    """Образ p dx при x ↦ kx: p(x/k) dx/|k| (IV, 6; 28)."""
    return lambda x: p(np.asarray(x, dtype=float) / k) / abs(k)


def gauss_pdf(x, m: float = 0.0, s: float = 1.0):
    x = np.asarray(x, dtype=float)
    return np.exp(-((x - m) ** 2) / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def chi2_1_pdf(y):
    """Густина χ²₁: e^{−y/2}/√(2πy) при y > 0."""
    y = np.asarray(y, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(y > 0, np.exp(-y / 2) / np.sqrt(2 * math.pi * np.abs(y)), 0.0)


def square_branches() -> list[tuple[Callable, Callable]]:
    """Гілки оберненого до x ↦ x²: ±√y, похідні ±1/(2√y); поза y > 0 — nan."""

    def root(sign):
        def g(y):
            y = np.asarray(y, dtype=float)
            return np.where(y > 0, sign * np.sqrt(np.abs(y)), np.nan)

        def dg(y):
            y = np.asarray(y, dtype=float)
            with np.errstate(divide="ignore"):
                return np.where(y > 0, sign / (2 * np.sqrt(np.abs(y))), np.nan)

        return g, dg

    return [root(1.0), root(-1.0)]


# ── Власні відображення (теорема 55 і наслідок) ────────────────────────────────


def preimage_radius(h: Callable, r: float, grid: np.ndarray) -> float:
    """sup{|x| : x ∈ grid, |H(x)| ≤ R} — для власного H на ℝ скінченне і не залежить від того,
    наскільки далеко сягає сітка; для невласного досягає краю сітки."""
    vals = np.abs(h(grid))
    inside = grid[vals <= r]
    return float(np.max(np.abs(inside))) if inside.size else 0.0


def escapes(h: Callable, xs: np.ndarray) -> bool:
    """Чи «неограниченно удаляется» образ послідовності: |H(xₙ)| строго росте на хвості і
    перевищує будь-яку з перших величин — числовий замінник lim |H(xₙ)| = +∞."""
    v = np.abs(h(np.asarray(xs, dtype=float)))
    tail = v[len(v) // 2 :]
    return bool(np.all(np.diff(tail) > 0) and tail[-1] > 1e3 * max(1.0, v[0]))


# ── Задачі ─────────────────────────────────────────────────────────────────────


def exp_quantile(u, lam: float = 1.0):
    """F⁻¹ для Exp(λ): −ln(1 − u)/λ — переносить рівномірну міру на ]0, 1[ в Exp(λ)."""
    return -np.log1p(-np.asarray(u, dtype=float)) / lam


def empirical_cdf(sample: np.ndarray, t) -> np.ndarray:
    s = np.sort(np.asarray(sample, dtype=float))
    return np.searchsorted(s, np.asarray(t, dtype=float), side="right") / s.size


def monotone_transport(cdf_mu: Callable, quantile_nu: Callable) -> Callable:
    """T = F_ν⁻¹ ∘ F_μ — неспадне відображення з Tμ = ν (одновимірний оптимальний транспорт)."""
    return lambda x: quantile_nu(cdf_mu(np.asarray(x, dtype=float)))


def normal_cdf(x):
    from scipy.special import ndtr

    return ndtr(np.asarray(x, dtype=float))


def group_by_sum(rows: Sequence[tuple], key: Callable) -> dict:
    """SELECT key, SUM(w) … GROUP BY key — образ міри Σ wᵢ δ_(rᵢ) при rᵢ ↦ key(rᵢ)."""
    return image_atomic(_merge_rows(rows), key, tol=0.0)


def _merge_rows(rows):
    out: dict = defaultdict(float)
    for r, w in rows:
        out[r] += w
    return dict(out)


def box_muller(u1, u2) -> tuple[np.ndarray, np.ndarray]:
    """(u₁, u₂) ↦ √(−2 ln u₁)(cos 2πu₂, sin 2πu₂): образ рівномірної міри на ]0, 1[² — стандартна
    гауссіана на ℝ² (полярна заміна + обернена функція розподілу радіуса)."""
    r = np.sqrt(-2 * np.log(np.asarray(u1, dtype=float)))
    t = 2 * math.pi * np.asarray(u2, dtype=float)
    return r * np.cos(t), r * np.sin(t)


def rayleigh_pdf(r):
    """Густина |X| для X ~ N(0, I₂): r e^{−r²/2}, r ≥ 0 — образ гауссіани при x ↦ |x|."""
    r = np.asarray(r, dtype=float)
    return np.where(r >= 0, r * np.exp(-(r**2) / 2), 0.0)


def mass_function(atoms: dict, lo: float, hi: float) -> complex:
    """μ([lo, hi]) для атомарної міри — щоб перевіряти Hμ(B) = μ(H⁻¹(B))."""
    return sum(c for a, c in atoms.items() if lo <= a <= hi)
