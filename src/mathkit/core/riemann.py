"""Інтеграл Рімана на прямій за Шварцем (гл. IV §1): ступінчасті функції з компактним носієм
і значеннями у векторному просторі, верхній інтеграл, апроксимуючі послідовності, суми
Коші — Рімана, середнє значення.

Ступінчаста функція — пара (точки розбиття c₀ < … < cₙ, значення v₀, …, v_{n−1} на ]cᵢ, c_{i+1}[);
поза [c₀, cₙ] вона дорівнює 0, значення в самих точках cᵢ інтеграл не враховує. Значення —
числа або numpy-масиви (елементи банахового простору ℝᵈ / матриці).
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from fractions import Fraction

import numpy as np


@dataclass(frozen=True)
class Step:
    """Ступінчаста функція з компактним носієм: значення vals[i] на ]cuts[i], cuts[i+1][."""

    cuts: tuple
    vals: tuple

    def __post_init__(self):
        assert len(self.vals) == len(self.cuts) - 1, "n + 1 точок і n значень"
        assert all(a < b for a, b in zip(self.cuts, self.cuts[1:], strict=False)), "точки зростають"

    def __call__(self, x):
        """Значення поза точками розбиття (у самих cᵢ повертаємо значення справа)."""
        if x < self.cuts[0] or x >= self.cuts[-1]:
            return 0 * self.vals[0]
        i = int(np.searchsorted(self.cuts, x, side="right")) - 1
        return self.vals[i]

    def refine(self, cuts: Sequence) -> Step:
        """Подрібнення: та сама функція на ширшому допустимому розбитті."""
        new = sorted(set(self.cuts) | set(cuts))
        zero = 0 * self.vals[0]
        vals = []
        for a, b in itertools.pairwise(new):
            m = (a + b) / 2
            vals.append(self(m) if self.cuts[0] <= m < self.cuts[-1] else zero)
        return Step(tuple(new), tuple(vals))


def step(cuts: Sequence, vals: Sequence) -> Step:
    return Step(tuple(cuts), tuple(vals))


def integral(f: Step):
    """(IV, 1; 4): ∫f = Σ (c_{i+1} − cᵢ) f(ξᵢ)."""
    return sum((b - a) * v for a, b, v in zip(f.cuts[:-1], f.cuts[1:], f.vals, strict=True))


def common(f: Step, g: Step) -> tuple[Step, Step]:
    """Спільне допустиме розбиття двох ступінчастих функцій."""
    cuts = sorted(set(f.cuts) | set(g.cuts))
    return f.refine(cuts), g.refine(cuts)


def add(f: Step, g: Step) -> Step:
    f, g = common(f, g)
    return Step(f.cuts, tuple(a + b for a, b in zip(f.vals, g.vals, strict=True)))


def scale(lam, f: Step) -> Step:
    return Step(f.cuts, tuple(lam * v for v in f.vals))


def apply(fn: Callable, f: Step) -> Step:
    """L∘f (теорема 6), ‖f‖ (теорема 5) тощо — поточково на значеннях."""
    return Step(f.cuts, tuple(fn(v) for v in f.vals))


def sup_norm(f: Step) -> float:
    return max(float(np.linalg.norm(v)) for v in f.vals)


# ── Верхні й нижні суми ─────────────────────────────────────────────────────────


def uniform_cuts(a, b, n: int) -> list:
    if isinstance(a, int | Fraction) and isinstance(b, int | Fraction):
        return [Fraction(a) + Fraction(b - a) * k / n for k in range(n + 1)]
    return [a + (b - a) * k / n for k in range(n + 1)]


def darboux(f: Callable, cuts: Sequence, sup_inf: Callable | None = None, samples: int = 64):
    """Верхня й нижня суми: Σ Δᵢ sup f і Σ Δᵢ inf f на [cᵢ, c_{i+1}].
    Ці суми — інтеграли ступінчастої мажоранти й міноранти з (IV, 1; 37). `sup_inf(a, b)` —
    точні sup і inf; без нього — оцінка вибіркою (для неперервних f)."""
    up = lo = 0
    for a, b in itertools.pairwise(cuts):
        if sup_inf is not None:
            s, i = sup_inf(a, b)
        else:
            ys = f(np.linspace(float(a), float(b), samples))
            s, i = float(np.max(ys)), float(np.min(ys))
        up += (b - a) * s
        lo += (b - a) * i
    return up, lo


def majorant(
    f: Callable, cuts: Sequence, sup_inf: Callable | None = None, samples: int = 64
) -> Step:
    """Ступінчаста мажоранта f₁ ≥ f з означення верхнього інтеграла (IV, 1; 8)."""
    vals = []
    for a, b in itertools.pairwise(cuts):
        if sup_inf is not None:
            vals.append(sup_inf(a, b)[0])
        else:
            vals.append(float(np.max(f(np.linspace(float(a), float(b), samples)))))
    return step(cuts, vals)


# Функція Діріхле χ_ℚ: на кожному невиродженому інтервалі sup = 1, inf = 0 (ℚ і ℝ∖ℚ щільні).
def dirichlet_sup_inf(a, b):
    return 1, 0


def thomae_sup_inf(a, b):
    """Функція Тома (1/q у p/q нескоротному, 0 в ірраціональних): на [a, b] sup = 1/q_min,
    де q_min — найменший знаменник раціонального числа з [a, b]; inf = 0."""
    a, b = Fraction(a), Fraction(b)
    q = 1
    while math.ceil(a * q) > b * q:
        q += 1
    return Fraction(1, q), 0


# ── Суми Коші — Рімана ──────────────────────────────────────────────────────────


def riemann_sum(
    f: Callable, cuts: Sequence, rule: str = "left", rng: np.random.Generator | None = None
):
    """Σ (c_{i+1} − cᵢ) f(ξᵢ) з ξᵢ ∈ [cᵢ, c_{i+1}] — ліві/праві/середні/випадкові точки.
    Для векторних f повертає вектор."""
    total = 0
    for a, b in itertools.pairwise(cuts):
        if rule == "left":
            xi = a
        elif rule == "right":
            xi = b
        elif rule == "mid":
            xi = (a + b) / 2
        elif rule == "random":
            xi = a + (b - a) * (rng or np.random.default_rng()).random()
        else:
            raise ValueError(rule)
        total = total + (b - a) * f(xi)
    return total


def random_partition(a: float, b: float, mesh: float, rng: np.random.Generator) -> list[float]:
    """Випадкове розбиття [a, b] з дрібністю ≤ mesh (теорема 10: довільні, не лише рівномірні)."""
    cuts = [a]
    while cuts[-1] < b:
        cuts.append(min(b, cuts[-1] + mesh * (0.2 + 0.8 * rng.random())))
    return cuts


def mesh(cuts: Sequence) -> float:
    return max(b - a for a, b in itertools.pairwise(cuts))


def mean_value(f: Callable, a: float, b: float, n: int):
    """(IV, 1; 40): 𝔐(f; [a, b]) = lim 1/(n+1) Σ_{k=0}^{n} f(a + k(b − a)/n)."""
    return sum(f(a + k * (b - a) / n) for k in range(n + 1)) / (n + 1)


# ── Ступінчасті наближення правильних функцій (теорема 8) ──────────────────────


def step_approximation(f: Callable, a: float, b: float, n: int) -> Step:
    """Рівномірне розбиття, значення f у середині кожного інтервалу. Для рівномірно неперервної
    f маємо ‖f − g‖_∞ ≤ ω_f((b − a)/(2n)) (наслідок 1 теореми 8)."""
    cuts = uniform_cuts(a, b, n)
    return step(cuts, [f((c + d) / 2) for c, d in itertools.pairwise(cuts)])


def sup_distance(f: Callable, g: Step, a: float, b: float, samples: int = 4001) -> float:
    xs = np.linspace(a, b, samples)[:-1]
    return max(float(np.linalg.norm(np.asarray(f(x)) - np.asarray(g(x)))) for x in xs)


def cutoff_approximation(f: Callable, jumps: Sequence[float], eta: float) -> Callable:
    """Доведення теореми 9: обнуляємо f на [cᵢ − η, cᵢ + η] навколо точок розриву, далі —
    ступінчасте наближення неперервної решти. Повертає функцію g."""

    def g(x):
        if any(abs(x - c) <= eta for c in jumps):
            return 0.0
        return f(x)

    return g
