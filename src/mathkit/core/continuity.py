"""Неперервні відображення й гомеоморфізми (Шварц, гл. II §3): явні гомеоморфізми, образи й
прообрази, неперервна бієкція з розривним оберненим, відкриті множини матриць."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

# ── явні гомеоморфізми ────────────────────────────────────────────────────────


def interval_to_line(t):
    """]0, 1[ → ℝ: t ↦ tan(π(t − 1/2))."""
    return np.tan(np.pi * (np.asarray(t, dtype=float) - 0.5))


def line_to_interval(x):
    return np.arctan(np.asarray(x, dtype=float)) / np.pi + 0.5


def disc_to_plane(p):
    """Відкритий одиничний круг → ℝ²: x ↦ x / (1 − |x|)."""
    p = np.asarray(p, dtype=float)
    r = np.linalg.norm(p, axis=-1, keepdims=True)
    return p / (1 - r)


def plane_to_disc(q):
    q = np.asarray(q, dtype=float)
    s = np.linalg.norm(q, axis=-1, keepdims=True)
    return q / (1 + s)


def disc_to_square(p):
    """Відкритий круг ‖x‖₂ < 1 → відкритий квадрат ‖x‖_∞ < 1: x ↦ x‖x‖₂/‖x‖_∞ (0 ↦ 0).
    Промені з нуля переходять у себе, а сфера ‖·‖₂ = r — у «сферу» ‖·‖_∞ = r."""
    p = np.asarray(p, dtype=float)
    r2 = np.linalg.norm(p, axis=-1, keepdims=True)
    rinf = np.max(np.abs(p), axis=-1, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        out = np.where(rinf > 0, p * r2 / np.where(rinf > 0, rinf, 1), 0.0)
    return out


def square_to_disc(q):
    q = np.asarray(q, dtype=float)
    r2 = np.linalg.norm(q, axis=-1, keepdims=True)
    rinf = np.max(np.abs(q), axis=-1, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(r2 > 0, q * rinf / np.where(r2 > 0, r2, 1), 0.0)


TRIANGLE = np.array([[0.0, 1.0], [-math.sqrt(3) / 2, -0.5], [math.sqrt(3) / 2, -0.5]])


def gauge(p, vertices=TRIANGLE):
    """Функціонал Мінковського опуклого многокутника з нулем усередині: μ(x) = inf{t > 0 : x ∈ tP}.
    Для кожного ребра з нормаллю n і відстанню h від нуля: μ(x) = max ⟨n, x⟩/h."""
    p = np.asarray(p, dtype=float)
    vals = []
    v = np.asarray(vertices, dtype=float)
    for i in range(len(v)):
        a, b = v[i], v[(i + 1) % len(v)]
        n = np.array([b[1] - a[1], a[0] - b[0]])
        n = n / np.linalg.norm(n)
        if n @ a < 0:
            n = -n
        vals.append((p @ n) / (n @ a))
    return np.max(np.stack(vals, axis=-1), axis=-1)


def disc_to_polygon(p, vertices=TRIANGLE):
    """Круг → внутрішність опуклого многокутника: x ↦ x‖x‖/μ(x) (радіальне «розтягування»)."""
    p = np.asarray(p, dtype=float)
    r = np.linalg.norm(p, axis=-1)
    mu = gauge(p, vertices)
    with np.errstate(invalid="ignore", divide="ignore"):
        k = np.where(mu > 0, r / np.where(mu > 0, mu, 1), 0.0)
    return p * k[..., None]


def polygon_to_disc(q, vertices=TRIANGLE):
    q = np.asarray(q, dtype=float)
    r = np.linalg.norm(q, axis=-1)
    mu = gauge(q, vertices)
    with np.errstate(invalid="ignore", divide="ignore"):
        k = np.where(r > 0, mu / np.where(r > 0, r, 1), 0.0)
    return q * k[..., None]


def above_to_halfplane(p):
    """{y > x²} → {y > 0}: (x, y) ↦ (x, y − x²) — «зсув уздовж вертикалей»."""
    p = np.asarray(p, dtype=float)
    return np.stack([p[..., 0], p[..., 1] - p[..., 0] ** 2], axis=-1)


def above_to_below(p):
    """{y > x²} → {y < x²}: (x, y) ↦ (x, 2x² − y) (дзеркало відносно параболи вздовж вертикалі)."""
    p = np.asarray(p, dtype=float)
    return np.stack([p[..., 0], 2 * p[..., 0] ** 2 - p[..., 1]], axis=-1)


# ── неперервна бієкція з розривним оберненим ──────────────────────────────────


def circle_param(t):
    """[0, 2π[ → S¹: t ↦ (cos t, sin t) — неперервна бієкція."""
    t = np.asarray(t, dtype=float)
    return np.stack([np.cos(t), np.sin(t)], axis=-1)


def circle_inverse(p):
    """S¹ → [0, 2π[: обернене — кут у [0, 2π[; розривне в (1, 0)."""
    p = np.asarray(p, dtype=float)
    return np.mod(np.arctan2(p[..., 1], p[..., 0]), 2 * np.pi)


def inverse_jump(delta: float) -> float:
    """Точки (cos δ, sin δ) і (cos δ, −sin δ) на відстані 2 sin δ, а їхні прообрази — на 2π − 2δ."""
    a = circle_inverse(circle_param(delta))
    b = circle_inverse(circle_param(2 * np.pi - delta))
    return float(abs(b - a))


# ── «вуса» з рис. 1 ───────────────────────────────────────────────────────────


def whisker_E(s):
    """E: коло радіуса 1 (s ∈ [0, 1[) і зовнішній відрізок від (0, 1) до (0, 2) (s ∈ [1, 2])."""
    s = np.asarray(s, dtype=float)
    ang = np.pi / 2 + 2 * np.pi * s
    circ = np.stack([np.cos(ang), np.sin(ang)], axis=-1)
    seg = np.stack([np.zeros_like(s), 1 + (s - 1)], axis=-1)
    return np.where((s < 1)[..., None], circ, seg)


def whisker_F(s):
    """F: те саме коло і внутрішній відрізок від (0, 1) до (0, 0)."""
    s = np.asarray(s, dtype=float)
    ang = np.pi / 2 + 2 * np.pi * s
    circ = np.stack([np.cos(ang), np.sin(ang)], axis=-1)
    seg = np.stack([np.zeros_like(s), 1 - (s - 1)], axis=-1)
    return np.where((s < 1)[..., None], circ, seg)


def e_to_f(p):
    """Гомеоморфізм E → F: на колі — тотожність, вус відбиваємо: (0, y) ↦ (0, 2 − y), y ∈ [1, 2]."""
    p = np.asarray(p, dtype=float)
    on_seg = (np.abs(p[..., 0]) < 1e-12) & (p[..., 1] >= 1 - 1e-12)
    out = p.copy()
    out[..., 1] = np.where(on_seg, 2 - p[..., 1], p[..., 1])
    return out


# ── образи не зберігаються ───────────────────────────────────────────────────


def image_bounds(f: Callable, a: float, b: float, n: int = 200001) -> tuple[float, float]:
    """Наближені inf і sup f на ]a, b[ (сітка без кінців)."""
    x = np.linspace(a, b, n)[1:-1]
    y = f(x)
    return float(np.min(y)), float(np.max(y))


def hyperbola_projection(xs):
    """Проєкція гіперболи xy = 1 на вісь x: точки (x, 1/x), x ≠ 0, ↦ x."""
    xs = np.asarray(xs, dtype=float)
    return xs[xs != 0]


# ── відкриті множини матриць ─────────────────────────────────────────────────


def gl_radius(a) -> float:
    """Відстань (спектральна норма) від A до найближчої виродженої матриці — σ_min(A)."""
    return float(np.linalg.svd(np.asarray(a, dtype=float), compute_uv=False)[-1])


def nearest_singular(a) -> np.ndarray:
    """A − σ_min u vᵀ — вироджена, на відстані σ_min (теорема Еккарта–Янга)."""
    u, s, vt = np.linalg.svd(np.asarray(a, dtype=float))
    return np.asarray(a, dtype=float) - s[-1] * np.outer(u[:, -1], vt[-1])


def spd_radius(a) -> float:
    """Для симетричної додатно означеної A: B симетрична, ‖B − A‖₂ < λ_min ⇒ B додатно означена."""
    return float(np.linalg.eigvalsh(np.asarray(a, dtype=float))[0])


def orthogonality_defect(q) -> float:
    q = np.asarray(q, dtype=float)
    return float(np.linalg.norm(q.T @ q - np.eye(q.shape[1])))


# ── застосування ─────────────────────────────────────────────────────────────


def backward_heat_amplification(k, t: float):
    """Обернене до e^{tΔ} на моді sin kx: множник e^{k² t} — неперервна бієкція з розривним оберненим."""
    return np.exp(np.asarray(k, dtype=float) ** 2 * t)


def angle_regression_error(theta_true, theta_pred) -> np.ndarray:
    """Помилка як кут на колі: min(|Δ|, 2π − |Δ|)."""
    d = np.abs(np.mod(np.asarray(theta_true) - np.asarray(theta_pred), 2 * np.pi))
    return np.minimum(d, 2 * np.pi - d)


def flow_1d(x0, velocity: Callable, t_end: float = 1.0, steps: int = 400) -> np.ndarray:
    """Траєкторії скалярного ОДР x' = v(x, t) (схема Хойна). Повертає масив (steps + 1, len(x0))."""
    x = np.asarray(x0, dtype=float).copy()
    dt = t_end / steps
    out = [x.copy()]
    for i in range(steps):
        t = i * dt
        k1 = velocity(x, t)
        k2 = velocity(x + dt * k1, t + dt)
        x = x + dt * (k1 + k2) / 2
        out.append(x.copy())
    return np.array(out)


def eta_for(f: Callable, a: float, eps: float, lo: float = 1e-12, hi: float = 10.0) -> float:
    """Найбільше η (бісекцією, на сітці) з |x − a| ≤ η ⇒ |f(x) − f(a)| ≤ ε."""
    fa = f(a)

    def ok(eta):
        xs = a + np.linspace(-eta, eta, 4001)
        return bool(np.all(np.abs(f(xs) - fa) <= eps))

    if not ok(lo):
        return 0.0
    if ok(hi):
        return hi
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo
