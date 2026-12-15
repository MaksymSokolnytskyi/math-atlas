"""Лінійні й білінійні неперервні відображення, норма оператора, банахові алгебри (Шварц, гл. II §13).

Скінченновимірні простори — матриці numpy; функціональні простори C[0, 1] — значення на сітці.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable

import numpy as np

# ── Норми матриць як норми операторів (II, 13; 5) ──────────────────────────────


def lp(x: np.ndarray, p: float, axis: int = -1) -> np.ndarray:
    """ℓ^p-норма вздовж осі (p = np.inf — максимум модулів)."""
    return np.linalg.norm(x, ord=p, axis=axis)


def matrix_norm(a: np.ndarray, p: float) -> float:
    """Точна норма оператора (R^n, ℓ^p) → (R^m, ℓ^p) для p ∈ {1, 2, ∞}.

    p = 1: найбільша сума модулів у стовпці; p = ∞: у рядку; p = 2: найбільше сингулярне число.
    """
    a = np.asarray(a, dtype=float)
    if p == 1:
        return float(np.abs(a).sum(axis=0).max())
    if p == np.inf:
        return float(np.abs(a).sum(axis=1).max())
    if p == 2:
        return float(np.linalg.svd(a, compute_uv=False)[0])
    raise ValueError("точна формула лише для p ∈ {1, 2, ∞}")


def unit_sphere_2d(p: float, m: int = 4001) -> np.ndarray:
    """Точки одиничної сфери ℓ^p на площині (m × 2): напрямки кола, нормовані в ℓ^p."""
    th = np.linspace(0, 2 * np.pi, m)
    v = np.stack([np.cos(th), np.sin(th)], axis=1)
    return v / lp(v, p)[:, None]


def ratio_on_sphere(a: np.ndarray, p: float, q: float | None = None, m: int = 4001) -> np.ndarray:
    """‖Ax‖_q / ‖x‖_p на одиничній ℓ^p-сфері площини; максимум — норма оператора (II, 13; 5)."""
    q = p if q is None else q
    s = unit_sphere_2d(p, m)
    return lp(s @ np.asarray(a, dtype=float).T, q)


def sampled_norm(a: np.ndarray, p: float, q: float, rng, samples: int = 20000) -> float:
    """Оцінка знизу sup ‖Ax‖_q / ‖x‖_p випадковими напрямками (будь-яка розмірність)."""
    a = np.asarray(a, dtype=float)
    x = rng.standard_normal((samples, a.shape[1]))
    return float((lp(x @ a.T, q) / lp(x, p)).max())


# ── Розривна лінійна форма на многочленах (II, 13; 1–2) ─────────────────────────


def poly_sup01(coeffs: np.ndarray, m: int = 2001) -> float:
    """‖P‖ = max_{[0,1]} |P| (II, 13; 1); коефіцієнти — від старшого (np.polyval)."""
    t = np.linspace(0, 1, m)
    return float(np.abs(np.polyval(coeffs, t)).max())


def schwartz_polys(n: int) -> np.ndarray:
    """Коефіцієнти P_n(x) = (x/2)^n (II, 13; 2)."""
    c = np.zeros(n + 1)
    c[0] = 0.5**n
    return c


# ── Норма функціонала на C[0, 1], що не досягається ─────────────────────────────


def step_functional(f: Callable[[np.ndarray], np.ndarray], m: int = 200001) -> float:
    """φ(f) = ∫_0^{1/2} f − ∫_{1/2}^1 f (трапеції на сітці з вузлом 1/2)."""
    t = np.linspace(0, 1, m)
    y = f(t) * np.where(t <= 0.5, 1.0, -1.0)
    y[(m - 1) // 2] = 0.0  # у точці 1/2 вага стрибає; на інтеграл це не впливає
    return float(np.trapezoid(y, t))


def step_maximizer(n: int) -> Callable[[np.ndarray], np.ndarray]:
    """f_n: 1 до 1/2 − 1/n, −1 після 1/2 + 1/n, лінійна між ними; ‖f_n‖ = 1, φ(f_n) = 1 − 1/n."""
    return lambda t: np.clip(n * (0.5 - np.asarray(t)), -1.0, 1.0)


# ── Оператор Вольтерри V f(t) = ∫_0^t f ─────────────────────────────────────────


def volterra(f_vals: np.ndarray, t: np.ndarray) -> np.ndarray:
    """∫_0^t f на сітці (кумулятивні трапеції)."""
    out = np.zeros_like(f_vals, dtype=float)
    out[1:] = np.cumsum((f_vals[1:] + f_vals[:-1]) / 2 * np.diff(t))
    return out


def volterra_power_norm(n: int) -> float:
    """‖V^n‖ на (C[0,1], sup) = sup_t ∫_0^t (t−s)^{n−1}/(n−1)! ds = 1/n! (досягається на f ≡ 1)."""
    return 1.0 / math.factorial(n)


def volterra_matrix(m: int) -> np.ndarray:
    """Дискретизація V на рівномірній сітці з m вузлів (трапеції): матриця m × m."""
    h = 1.0 / (m - 1)
    v = np.tril(np.full((m, m), h))
    v[:, 0] = h / 2
    v[np.arange(m), np.arange(m)] = h / 2
    v[0, :] = 0.0
    return v


def kink_preimages(n: int) -> Callable[[np.ndarray], np.ndarray]:
    """f_n = clip(n(t − 1/2), −1, 1): V f_n → |t − 1/2| − 1/2 рівномірно, а границя не C¹."""
    return lambda t: np.clip(n * (np.asarray(t) - 0.5), -1.0, 1.0)


def kink_limit(t: np.ndarray) -> np.ndarray:
    return np.abs(t - 0.5) - 0.5


# ── Чисельне диференціювання: необмежений оператор d/dx ─────────────────────────


def fd_bound(h, m2: float, delta: float):
    """Оцінка похибки правої різниці з шумом |δ| ≤ delta: M h / 2 + 2 δ / h (M = sup |f''|)."""
    h = np.asarray(h, dtype=float)
    return m2 * h / 2 + 2 * delta / h


def fd_optimal(m2: float, delta: float) -> tuple[float, float]:
    """Оптимальний крок h* = 2√(δ/M) і найменша оцінка 2√(Mδ)."""
    return 2 * math.sqrt(delta / m2), 2 * math.sqrt(m2 * delta)


def fd_error(f, df, x: float, h, delta: float, *, adversarial: bool = True, rng=None):
    """Фактична похибка (f̃(x+h) − f̃(x))/h − f'(x), де f̃ = f + шум амплітуди delta.

    adversarial=True: шум ±δ того ж знака, що й похибка відсічення (найгірший випадок);
    інакше — рівномірний випадковий шум.
    """
    h = np.asarray(h, dtype=float)
    clean = (f(x + h) - f(x)) / h - df(x)
    if adversarial:
        return np.abs(clean) + 2 * delta / h
    e1, e0 = rng.uniform(-delta, delta, (2, *h.shape))
    return np.abs(clean + (e1 - e0) / h)


def derivative_amplification(omega) -> np.ndarray:
    """‖(δ sin ωt)'‖ / ‖δ sin ωt‖ = ω: на C¹ ⊂ C із sup-нормою d/dx необмежений."""
    return np.asarray(omega, dtype=float)


# ── Білінійні форми (II, 13; 36), (II, 13; 39) ──────────────────────────────────


def bilinear_norm_inf(b: np.ndarray) -> tuple[float, tuple, tuple]:
    """‖u‖ для u(x, y) = xᵀ B y на (ℓ^∞)×(ℓ^∞): максимум по вершинах куба {±1}^n × {±1}^m.

    Білінійна форма лінійна по кожному аргументу, тож максимум |u| на кубі — у вершинах.
    Перебір експоненційний: задача NP-складна (MAX-CUT), див. нерівність Гротендіка.
    """
    b = np.asarray(b, dtype=float)
    best, arg = -1.0, ((), ())
    for x in itertools.product((-1.0, 1.0), repeat=b.shape[0]):
        # для фіксованого x найкращий y = sign(Bᵀx): max_y xᵀBy = ‖Bᵀx‖_1
        v = np.asarray(x) @ b
        val = float(np.abs(v).sum())
        if val > best:
            best, arg = val, (x, tuple(np.where(v >= 0, 1.0, -1.0)))
    return best, arg[0], arg[1]


def bilinear_norm_sampled(b: np.ndarray, rng, samples: int = 20000) -> float:
    """Оцінка знизу sup |xᵀBy| на одиничних кулях ℓ^∞ випадковими точками куба."""
    b = np.asarray(b, dtype=float)
    x = rng.uniform(-1, 1, (samples, b.shape[0]))
    y = rng.uniform(-1, 1, (samples, b.shape[1]))
    return float(np.abs(np.einsum("si,ij,sj->s", x, b, y)).max())


def product_gap(n: int, a: float = 1.0, b: float = 1.0) -> tuple[float, float]:
    """Контрприклад до рівномірної неперервності xy: X_n=(na, nb), Y_n=((n+1/n)a, (n+1/n)b).

    Повертає (‖X_n − Y_n‖_∞, |u(X_n) − u(Y_n)|) для u(x, y) = xy: перше → 0, друге → 2|ab|.
    """
    s = n + 1 / n
    return max(abs(a), abs(b)) / n, abs(n * n - s * s) * abs(a * b)


# ── Багатолінійні відображення: «каррування» = розгортка тензора (II, 13; 43) ────


def trilinear(t: np.ndarray, x, y, z) -> float:
    return float(np.einsum("ijk,i,j,k->", t, x, y, z))


def curry_first(t: np.ndarray, x) -> np.ndarray:
    """U(x) ∈ L₂(F, G; K): матриця білінійної форми (y, z) ↦ u(x, y, z)."""
    return np.einsum("ijk,i->jk", t, x)


def unfold(t: np.ndarray, mode: int) -> np.ndarray:
    """Розгортка (matricization) тензора по осі mode: елемент L(E_mode; L(решта; K))."""
    return np.moveaxis(t, mode, 0).reshape(t.shape[mode], -1)


# ── Застосування: згортка (BIBO), ліпшицевість мереж, банахові алгебри ─────────


def conv_inf_norm(h: np.ndarray) -> float:
    """Норма згортки x ↦ h * x на ℓ^∞ (BIBO-стійкість) дорівнює ‖h‖_1."""
    return float(np.abs(h).sum())


def conv_worst_input(h: np.ndarray, n: int) -> np.ndarray:
    """Вхід ±1, на якому |(h * x)[n−1]| = ‖h‖_1: x[n−1−k] = sign h[k]."""
    x = np.ones(n)
    k = np.arange(len(h))
    x[n - 1 - k] = np.where(h >= 0, 1.0, -1.0)
    return x


def random_net(widths: list[int], rng, gain: float = 1.0) -> list[np.ndarray]:
    return [
        gain * rng.standard_normal((widths[i + 1], widths[i])) / math.sqrt(widths[i])
        for i in range(len(widths) - 1)
    ]


def lipschitz_bound(ws: list[np.ndarray]) -> float:
    """∏ ‖W_i‖_2 — оцінка сталої Ліпшиця мережі з 1-ліпшицевими активаціями ((II, 13; 7))."""
    return float(np.prod([matrix_norm(w, 2) for w in ws]))


def net_jacobian(ws: list[np.ndarray], x: np.ndarray) -> np.ndarray:
    """Якобіан x ↦ W_L tanh(… tanh(W_1 x)) (останній шар лінійний)."""
    j = np.eye(len(x))
    h = x
    for i, w in enumerate(ws):
        z = w @ h
        if i < len(ws) - 1:
            d = 1 - np.tanh(z) ** 2
            j = (d[:, None] * w) @ j
            h = np.tanh(z)
        else:
            j = w @ j
    return j


def lipschitz_estimate(ws: list[np.ndarray], rng, samples: int = 300) -> float:
    """Оцінка знизу max_x ‖J(x)‖_2 випадковими точками — справжня стала Ліпшиця не менша."""
    dim = ws[0].shape[1]
    return max(matrix_norm(net_jacobian(ws, rng.standard_normal(dim)), 2) for _ in range(samples))


def gelfand_sequence(a: np.ndarray, n_max: int, p: float = 2) -> np.ndarray:
    """‖A^n‖^{1/n}, n = 1..n_max: у банаховій алгебрі прямує до спектрального радіуса."""
    a = np.asarray(a, dtype=float)
    out, pw = [], np.eye(len(a))
    for n in range(1, n_max + 1):
        pw = pw @ a
        out.append(matrix_norm(pw, p) ** (1 / n))
    return np.asarray(out)
