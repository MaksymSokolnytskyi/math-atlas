"""Добутки просторів (Шварц, гл. II §6): метрики на добутку, топологія добутку скінченних просторів,
тор і мінімальний образ, ℝ^ℕ з координатною збіжністю, роздільна неперервність, топологічні групи."""

from __future__ import annotations

import numpy as np

from mathkit.core import topologies as T

# ── метрики на добутку ─────────────────────────────────────────────────────────


def product_metrics(d1, d2) -> dict[str, np.ndarray]:
    """max(d₁, d₂) (II, 6; 1), d₁ + d₂ і √(d₁² + d₂²): max ≤ евклідова ≤ сума ≤ 2·max."""
    d1, d2 = np.asarray(d1, dtype=float), np.asarray(d2, dtype=float)
    return {"max": np.maximum(d1, d2), "sum": d1 + d2, "euclid": np.hypot(d1, d2)}


def circle_dist(a, b, period: float = 2 * np.pi):
    """Відстань на колі довжини period: min(|Δ|, period − |Δ|)."""
    d = np.abs(np.asarray(a, dtype=float) - np.asarray(b, dtype=float)) % period
    return np.minimum(d, period - d)


def torus_dist(p, q, period: float = 2 * np.pi, kind: str = "euclid"):
    """Метрика на торі (S¹)ⁿ як добутку кіл: max / sum / euclid від координатних відстаней."""
    d = circle_dist(np.asarray(p), np.asarray(q), period)
    if kind == "max":
        return d.max(axis=-1)
    if kind == "sum":
        return d.sum(axis=-1)
    return np.sqrt((d**2).sum(axis=-1))


def minimum_image(delta, box: float):
    """Конвенція мінімального образу в молекулярній динаміці: зсув Δ зводимо до [−L/2, L/2]."""
    delta = np.asarray(delta, dtype=float)
    return delta - box * np.round(delta / box)


# ── ℝ^ℕ ─────────────────────────────────────────────────────────────────────────


def sequence_metric(x, y, terms: int | None = None) -> float:
    """ρ(x, y) = Σ 2^{−k} min(|x_k − y_k|, 1) — метрика координатної збіжності на ℝ^ℕ (k від 1)."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    n = len(x) if terms is None else terms
    k = np.arange(1, n + 1)
    return float(np.sum(2.0**-k * np.minimum(np.abs(x[:n] - y[:n]), 1)))


def unit_vector(n: int, length: int) -> np.ndarray:
    e = np.zeros(length)
    e[n - 1] = 1.0
    return e


# ── роздільна неперервність ─────────────────────────────────────────────────────


def schwartz_fn(x, y):
    """(II, 6; 3): f(x, y) = xy/(x² + y²), f(0, 0) = 0 — роздільно неперервна, але не неперервна."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    den = x**2 + y**2
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den == 0, 0.0, x * y / np.where(den == 0, 1, den))


def unbounded_fn(x, y):
    """f(x, y) = xy/(x⁴ + y²), f(0, 0) = 0 — роздільно неперервна, а на y = x² дорівнює 1/(2x)."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    den = x**4 + y**2
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den == 0, 0.0, x * y / np.where(den == 0, 1, den))


def sup_on_ball(f, r: float, m: int = 801) -> float:
    """max |f| на сітці в крузі радіуса r (чисельно)."""
    t = np.linspace(-r, r, m)
    x, y = np.meshgrid(t, t)
    mask = x**2 + y**2 <= r * r
    return float(np.max(np.abs(f(x[mask], y[mask]))))


# ── топологічні групи: GL_n ─────────────────────────────────────────────────────


def inverse_perturbation(a, e) -> tuple[float, float]:
    """(‖(A + E)⁻¹ − A⁻¹‖₂, оцінка ‖A⁻¹‖²‖E‖ / (1 − ‖A⁻¹‖‖E‖)) — неперервність інверсії в GL_n."""
    a, e = np.asarray(a, dtype=float), np.asarray(e, dtype=float)
    ai = np.linalg.inv(a)
    na, ne = np.linalg.norm(ai, 2), np.linalg.norm(e, 2)
    if na * ne >= 1:
        return float("nan"), float("inf")
    err = np.linalg.norm(np.linalg.inv(a + e) - ai, 2)
    return float(err), float(na**2 * ne / (1 - na * ne))


def scalar_mult_bound(lam: float, x, alpha: float, a) -> tuple[float, float]:
    """(II, 6; 2): ‖λx − αa‖ ≤ |λ − α|‖x‖ + |α|‖x − a‖ — (ліва частина, права частина)."""
    x, a = np.asarray(x, dtype=float), np.asarray(a, dtype=float)
    lhs = np.linalg.norm(lam * x - alpha * a)
    rhs = abs(lam - alpha) * np.linalg.norm(x) + abs(alpha) * np.linalg.norm(x - a)
    return float(lhs), float(rhs)


# ── добуток скінченних топологій ───────────────────────────────────────────────


def product_topology(t1: frozenset, n1: int, t2: frozenset, n2: int) -> frozenset:
    """Топологія добутку на {0..n1−1} × {0..n2−1} (пара (i, j) ↦ i·n2 + j): об'єднання «відкритих
    прямокутників» U × V. На скінченній множині найменший окіл точки (i, j) — U_i × U_j, а відкриті —
    рівно множини, що з кожною точкою містять її найменший окіл."""
    mins = [
        frozenset(a * n2 + b for a in T.minimal_open(t1, i) for b in T.minimal_open(t2, j))
        for i in range(n1)
        for j in range(n2)
    ]
    n = n1 * n2
    opens = set()
    for mask in range(1 << n):
        s = frozenset(k for k in range(n) if mask >> k & 1)
        if all(mins[k] <= s for k in s):
            opens.add(s)
    return frozenset(opens)


def diagonal(n: int) -> frozenset:
    return frozenset(i * n + i for i in range(n))


def closure(t: frozenset, n_points: int, s: frozenset) -> frozenset:
    full = frozenset(range(n_points))
    closed = [full - u for u in t]
    out = full
    for c in closed:
        if s <= c:
            out = out & c
    return out


def diagonal_closed(t: frozenset, n: int) -> bool:
    """Δ ⊂ E × E замкнена ⇔ E гаусдорфів."""
    p = product_topology(t, n, t, n)
    return closure(p, n * n, diagonal(n)) == diagonal(n)
