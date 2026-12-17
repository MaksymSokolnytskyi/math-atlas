"""Напівнеперервні знизу функції й інтеграл (Шварц, гл. IV §4, с. 551–561): характеристика
інтегровних функцій (теорема 39), середнє в опуклій множині (наслідок 4), внутрішнє наближення
н. н. знизу функції неперервними (теорема 39₂), зовнішнє наближення будь-якої — н. н. знизу
(теорема 39₃), напрямлені сім'ї (теорема 39₄); застосування — нерівність Єнсена і портманто.

Функції на ℝ задаються на сітці; відкриті множини — скінченні об'єднання інтервалів."""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np

Intervals = Sequence[tuple[float, float]]

# ── індикатори відкритих і замкнених множин ───────────────────────────────────


def indicator_open(intervals: Intervals, x: np.ndarray) -> np.ndarray:
    """χ_O для O = ⋃ ]a, b[ — напівнеперервна знизу."""
    out = np.zeros_like(x, dtype=float)
    for a, b in intervals:
        out = np.maximum(out, ((x > a) & (x < b)).astype(float))
    return out


def indicator_closed(intervals: Intervals, x: np.ndarray) -> np.ndarray:
    """χ_F для F = ⋃ [a, b] — напівнеперервна зверху."""
    out = np.zeros_like(x, dtype=float)
    for a, b in intervals:
        out = np.maximum(out, ((x >= a) & (x <= b)).astype(float))
    return out


def lsc_defect(values: np.ndarray, at: np.ndarray, x0_index: int) -> float:
    """liminf_(x→x₀) f(x) − f(x₀) за сусідами на сітці: ≥ 0 для н. н. знизу (у межах сітки)."""
    nb = [i for i in (x0_index - 1, x0_index + 1) if 0 <= i < len(values)]
    return float(min(values[i] for i in nb) - values[x0_index])


# ── теорема 39₂: н. н. знизу g ≥ 0 — супремум неперервних мінорант ──────────


def staircase(g: np.ndarray, top: float, n: int) -> np.ndarray:
    """g_n = Σ_(k=1)^(n−1) (M/n)·χ{g > kM/n}: g_n ≤ g, g − g_n ≤ M/n (для 0 ≤ g ≤ M)."""
    out = np.zeros_like(g, dtype=float)
    for k in range(1, n):
        out += (top / n) * (g > k * top / n)
    return out


def level_intervals(g: np.ndarray, x: np.ndarray, level: float) -> list[tuple[float, float]]:
    """Компоненти {g > level} на сітці як інтервали (для н. н. знизу g — відкрита множина)."""
    mask = g > level
    out, start = [], None
    for i, m in enumerate(mask):
        if m and start is None:
            start = i
        if not m and start is not None:
            out.append((float(x[start - 1]) if start else float(x[0]), float(x[i])))
            start = None
    if start is not None:
        out.append((float(x[start - 1]) if start else float(x[0]), float(x[-1])))
    return out


def trapezoid(intervals: Intervals, margin: float, x: np.ndarray) -> np.ndarray:
    """Неперервна φ, 0 ≤ φ ≤ χ_O, φ = 1 на [a + 2η, b − 2η]: μ(φ) ≥ μ(O) − 3η·(кількість)."""
    out = np.zeros_like(x, dtype=float)
    for a, b in intervals:
        if b - a <= 4 * margin:
            continue
        up = np.clip((x - a - margin) / margin, 0, 1)
        down = np.clip((b - margin - x) / margin, 0, 1)
        out = np.maximum(out, np.minimum(up, down))
    return out


def continuous_minorant(
    g: np.ndarray, x: np.ndarray, top: float, n: int, margin: float
) -> np.ndarray:
    """Побудова теореми 39₂: φ = Σ (M/n) φ_k, φ_k — неперервні «трапеції» всередині O_(k,n) = {g > kM/n}."""
    out = np.zeros_like(x, dtype=float)
    for k in range(1, n):
        out += (top / n) * trapezoid(level_intervals(g, x, k * top / n), margin, x)
    return out


# ── теорема 39₃: верхній інтеграл — інфімум інтегралів н. н. знизу мажорант ──


def lsc_majorant_of_step(
    steps: Sequence[tuple[float, float, float]], eps: float
) -> list[tuple[float, float, float]]:
    """Етажна g = Σ gᵢ χ_[aᵢ, bᵢ] ↦ h = Σ gᵢ χ_]aᵢ − η, bᵢ + η[ з η = ε/(2·N·M·2): h ≥ g, ∫h − ∫g ≤ ε/2."""
    n = len(steps)
    m = max(abs(v) for _, _, v in steps)
    eta = eps / (4 * n * m)
    return [(a - eta, b + eta, v) for a, b, v in steps]


def step_values(
    steps: Sequence[tuple[float, float, float]], x: np.ndarray, closed: bool
) -> np.ndarray:
    out = np.zeros_like(x, dtype=float)
    for a, b, v in steps:
        mask = (x >= a) & (x <= b) if closed else (x > a) & (x < b)
        out += v * mask
    return out


def step_integral(steps: Sequence[tuple[float, float, float]]) -> float:
    return float(sum(v * (b - a) for a, b, v in steps))


# ── теорема 39₄: напрямлені сім'ї ─────────────────────────────────────────────


def directed_open_family(points: Sequence[float], radius: float) -> list[list[tuple[float, float]]]:
    """f_F = χ(⋃_(p ∈ F) ]p − r, p + r[) для F = перші k точок: зростаюча (отже напрямлена) сім'я н. н. знизу."""
    return [[(p - radius, p + radius) for p in points[:k]] for k in range(1, len(points) + 1)]


def union_measure(intervals: Intervals) -> float:
    iv = sorted(intervals)
    total, cur_a, cur_b = 0.0, None, None
    for a, b in iv:
        if cur_b is None or a > cur_b:
            if cur_b is not None:
                total += cur_b - cur_a
            cur_a, cur_b = a, b
        else:
            cur_b = max(cur_b, b)
    if cur_b is not None:
        total += cur_b - cur_a
    return total


# ── наслідок 4: середнє в опуклій множині; Єнсен ─────────────────────────────


def mean_value(
    f: Callable[[np.ndarray], np.ndarray], a: float, b: float, n: int = 20001
) -> np.ndarray:
    """(1/μ(A)) ∫_A f dμ для A = [a, b], dx; f повертає масив (n, d)."""
    x = np.linspace(a, b, n)
    return f(x).mean(axis=0)


def in_convex_hull_2d(p: np.ndarray, pts: np.ndarray) -> bool:
    """p ∈ conv(pts) у ℝ²: через опуклу оболонку (монотонний ланцюг) і знаки векторних добутків."""
    pts = np.unique(np.round(pts, 12), axis=0)
    pts = pts[np.lexsort((pts[:, 1], pts[:, 0]))]

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for q in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], q) <= 0:
            lower.pop()
        lower.append(q)
    for q in pts[::-1]:
        while len(upper) >= 2 and cross(upper[-2], upper[-1], q) <= 0:
            upper.pop()
        upper.append(q)
    hull = lower[:-1] + upper[:-1]
    return all(cross(hull[i], hull[(i + 1) % len(hull)], p) >= -1e-12 for i in range(len(hull)))


def jensen_gap(
    phi: Callable[[np.ndarray], np.ndarray],
    f: Callable[[np.ndarray], np.ndarray],
    a: float,
    b: float,
) -> float:
    """mean φ(f) − φ(mean f) ≥ 0 для опуклої φ — наслідок 4 для надграфіка φ."""
    x = np.linspace(a, b, 20001)
    v = f(x)
    return float(phi(v).mean() - phi(np.array([v.mean()]))[0])


# ── задача: портманто ─────────────────────────────────────────────────────────


def dirac_integrals(f: Callable[[np.ndarray], np.ndarray], points: Sequence[float]) -> np.ndarray:
    """∫ f dδ_(xₙ) = f(xₙ)."""
    return f(np.asarray(points, dtype=float))


def arc_mean_exact(a: float) -> np.ndarray:
    """Середнє (cos 2πx, sin 2πx) по [0, a]: (sin 2πa, 1 − cos 2πa) / (2πa); норма |sin πa| / (πa)."""
    w = 2 * np.pi * a
    return np.array([np.sin(w), 1 - np.cos(w)]) / w
