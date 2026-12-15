"""Метрики й норми (Шварц, гл. II §1): перевірка аксіом на скінченних вибірках, ℓᵖ-норми,
дискретна метрика, метрики виду φ(|x − y|) і |F(x) − F(y)|, нерівність Коші — Буняковського — Шварца,
код Геммінга, пошук з опорними точками (pivot pruning).
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Iterable, Sequence

import numpy as np

Metric = Callable[[object, object], float]


# ── аксіоми (II, 1; 1) на скінченній множині ────────────────────────────────────


def metric_violation(
    points: Sequence[object], d: Metric, tol: float = 1e-12
) -> tuple[str, tuple] | None:
    """Перше порушення аксіом (II, 1; 1) на заданих точках або None.
    Повертає ("symmetry" | "positivity" | "triangle", точки)."""
    for x, y in itertools.product(points, repeat=2):
        dxy = d(x, y)
        if abs(dxy - d(y, x)) > tol:
            return "symmetry", (x, y)
        if (x == y and abs(dxy) > tol) or (x != y and dxy <= tol) or dxy < -tol:
            return "positivity", (x, y)
    for x, y, z in itertools.product(points, repeat=3):
        if d(x, z) > d(x, y) + d(y, z) + tol:
            return "triangle", (x, y, z)
    return None


def phi_metric(phi: Callable[[float], float]) -> Metric:
    """d(x, y) = φ(|x − y|) на ℝ. Метрика, якщо φ(0) = 0, φ > 0 на ]0, ∞[, φ неспадна і
    субадитивна: φ(s + t) ≤ φ(s) + φ(t) (досить угнутості)."""
    return lambda x, y: phi(abs(x - y))


def transport_metric(F: Callable[[float], float]) -> Metric:
    """Приклад 2° Шварца: d(x, y) = |F(x) − F(y)|; метрика ⇔ F ін'єктивна (напр., строго монотонна)."""
    return lambda x, y: abs(F(x) - F(y))


def discrete(x: object, y: object) -> float:
    """Приклад 4°: d(x, y) = 1 при x ≠ y, 0 при x = y."""
    return 0.0 if x == y else 1.0


def sphere(points: Iterable[object], d: Metric, a: object, r: float) -> list[object]:
    return [x for x in points if d(a, x) == r]


def open_ball(points: Iterable[object], d: Metric, a: object, r: float) -> list[object]:
    """B₀(a, R) у позначеннях Шварца: d(a, x) < R."""
    return [x for x in points if d(a, x) < r]


def closed_ball(points: Iterable[object], d: Metric, a: object, r: float) -> list[object]:
    """B(a, R) у позначеннях Шварца: d(a, x) ≤ R."""
    return [x for x in points if d(a, x) <= r]


# ── норми ℓᵖ ───────────────────────────────────────────────────────────────────


def lp_norm(x: Sequence[complex] | np.ndarray, p: float) -> float:
    """‖x‖_p = (Σ|xᵢ|ᵖ)^{1/p}; p = inf — max|xᵢ|. Для 0 < p < 1 це не норма (немає опуклості)."""
    a = np.abs(np.asarray(x, dtype=complex))
    if math.isinf(p):
        return float(a.max(initial=0.0))
    return float(np.sum(a**p) ** (1 / p))


def lp_ball_area(p: float) -> float:
    """Площа одиничної кулі ℓᵖ у ℝ²: 4 Γ(1 + 1/p)² / Γ(1 + 2/p); p = inf — 4."""
    if math.isinf(p):
        return 4.0
    return 4 * math.gamma(1 + 1 / p) ** 2 / math.gamma(1 + 2 / p)


def lp_ball_area_quad(p: float, n: int = 200_000) -> float:
    """Та сама площа квадратурою: 4 ∫₀¹ (1 − xᵖ)^{1/p} dx (середні точки)."""
    x = (np.arange(n) + 0.5) / n
    return float(4 * np.mean((1 - x**p) ** (1 / p)))


def lp_triangle_defect(p: float) -> float:
    """‖e₁ + e₂‖_p − (‖e₁‖_p + ‖e₂‖_p) = 2^{1/p} − 2: > 0 рівно при p < 1."""
    return 2 ** (1 / p) - 2


def equivalence_constants(p: float, q: float, n: int) -> tuple[float, float]:
    """Найкращі c, C з c‖x‖_q ≤ ‖x‖_p ≤ C‖x‖_q на ℝⁿ.
    При p ≤ q: c = 1 (x = e₁), C = n^{1/p − 1/q} (x = (1, …, 1)); при p > q — навпаки."""
    ip = 0.0 if math.isinf(p) else 1 / p
    iq = 0.0 if math.isinf(q) else 1 / q
    if ip >= iq:  # p ≤ q
        return 1.0, n ** (ip - iq)
    return n ** (ip - iq), 1.0


# ── Коші — Буняковський — Шварц ──────────────────────────────────────────────


def lagrange_gap(a: Sequence[float], b: Sequence[float]) -> float:
    """Тотожність Лагранжа: (Σaᵢ²)(Σbᵢ²) − (Σaᵢbᵢ)² = Σ_{i<j} (aᵢbⱼ − aⱼbᵢ)² ≥ 0."""
    return float(
        sum((a[i] * b[j] - a[j] * b[i]) ** 2 for i, j in itertools.combinations(range(len(a)), 2))
    )


def weighted_min_on_hyperplane(w: Sequence[float]) -> tuple[float, list[float]]:
    """min Σ wᵢ xᵢ² за умови Σ xᵢ = 1 (wᵢ > 0). З КБШ: (Σxᵢ)² ≤ (Σwᵢxᵢ²)(Σ1/wᵢ),
    тож мінімум 1/Σ(1/wᵢ), досягається при xᵢ ∝ 1/wᵢ."""
    s = sum(1 / t for t in w)
    return 1 / s, [(1 / t) / s for t in w]


# ── метрика Геммінга і коди ──────────────────────────────────────────────────


def hamming(u: Sequence[int], v: Sequence[int]) -> int:
    return sum(a != b for a, b in zip(u, v, strict=True))


def hamming_ball_volume(n: int, t: int) -> int:
    """Кількість слів на відстані ≤ t від даного: Σ_{k≤t} C(n, k)."""
    return sum(math.comb(n, k) for k in range(t + 1))


def hamming_74() -> list[tuple[int, ...]]:
    """Код Геммінга [7, 4]: 16 кодових слів, перевірна матриця — стовпці 1..7 у двійковому записі."""
    words = []
    for bits in itertools.product((0, 1), repeat=7):
        syn = 0
        for i, b in enumerate(bits, start=1):
            if b:
                syn ^= i
        if syn == 0:
            words.append(bits)
    return words


def min_distance(code: Sequence[Sequence[int]]) -> int:
    return min(hamming(u, v) for u, v in itertools.combinations(code, 2))


def decode_nearest(code: Sequence[Sequence[int]], w: Sequence[int]) -> tuple[int, ...]:
    return tuple(min(code, key=lambda c: hamming(c, w)))


# ── пошук з опорними точками ─────────────────────────────────────────────────


def pivot_survivors(
    q: np.ndarray, r: float, pivot: np.ndarray, objects: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Запит «усі o з d(q, o) ≤ r». За (II, 1; 2) d(q, o) ≥ |d(q, p) − d(p, o)|, тож o з
    |d(q, p) − d(p, o)| > r відкидаємо без обчислення d(q, o). Повертає (маска кандидатів, маска відповіді)."""
    dqp = float(np.linalg.norm(q - pivot))
    dpo = np.linalg.norm(objects - pivot, axis=1)
    cand = np.abs(dqp - dpo) <= r
    hits = np.linalg.norm(objects - q, axis=1) <= r
    return cand, hits


# ── висока розмірність ──────────────────────────────────────────────────────


def distance_contrast(n: int, m: int, rng: np.random.Generator) -> float:
    """(max − min)/min відстаней від випадкової точки до m випадкових точок куба [0,1]ⁿ → 0 при n → ∞."""
    pts = rng.random((m, n))
    q = rng.random(n)
    d = np.linalg.norm(pts - q, axis=1)
    return float((d.max() - d.min()) / d.min())
