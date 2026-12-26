"""Кратні інтеграли в ℝⁿ, об'єми й площі, заміна змінних (Шварц, гл. IV §10, с. 742–759).

Теорема 102 (IV, 10; 1): ∫_O f(x) dx = ∫_Ω f(ξ(t)) |det ξ'(t)| dt — чисельна перевірка
(`integral_box`, `change_of_variables`); контрприклад без бієктивності t ↦ t² (12) і формула з
кратністю ν(x) = #ξ⁻¹(x) (23₂); образ міри за лінійним відображенням |Δ| mes A (наслідки 5, 5₂),
межа mes ξ(A)/mes A → |det ξ'(a)| (наслідок 6); полярні (17) і сферичні (19)–(20) координати
з геометричним обчисленням якобіана; образ множини критичних точок (теорема 102₂).
Об'єми й n-площі: незалежність від ортонормованої системи (теорема 103), V² = det Грама (25)–(26),
тотожність Лагранжа (27)–(28), основа × висота (теорема 104), нерівність Адамара (28₂),
площа ортогональної проєкції гіперплощини (теорема 105). Задачі: об'єм еліпсоїда й n-кулі,
інтеграл Гаусса, площа трикутника в ℝ³."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable

import numpy as np
from scipy import integrate

from mathkit.core.derivatives import jacobian

Map = Callable[[np.ndarray], np.ndarray]

# ── Якобіан і заміна змінних (теорема 102) ─────────────────────────────────────────────────


def jac_det(xi: Map, t, h: float = 1e-6) -> float:
    """det ξ'(t) — якобіан (чисельна матриця Якобі)."""
    return float(np.linalg.det(np.atleast_2d(jacobian(xi, t, h))))


def integral_box(f: Callable, box, **kw) -> float:
    """∫ по прямокутнику box = [(a₁, b₁), …] (повторний інтеграл — Фубіні)."""
    val, _ = integrate.nquad(lambda *x: f(np.array(x)), box, opts=kw or {"limit": 100})
    return float(val)


def pulled_back(f: Callable, xi: Map, jac: Callable | None = None) -> Callable:
    """t ↦ f(ξ(t)) |det ξ'(t)| — підінтегральна функція правої частини (IV, 10; 1)."""
    if jac is None:
        return lambda t: f(np.asarray(xi(t))) * abs(jac_det(xi, t))
    return lambda t: f(np.asarray(xi(t))) * abs(jac(t))


def change_of_variables(f: Callable, xi: Map, box_t, jac: Callable | None = None) -> float:
    """Права частина (IV, 10; 1): ∫_Ω f(ξ(t)) |det ξ'(t)| dt для Ω = box_t."""
    return integral_box(pulled_back(f, xi, jac), box_t)


# ── Полярні й сферичні координати (16)–(20) ────────────────────────────────────────────────


def polar(m) -> np.ndarray:
    """(r, φ) ↦ (r cos φ, r sin φ) (IV, 10; 16)."""
    r, phi = m
    return np.array([r * math.cos(phi), r * math.sin(phi)])


def spherical(m) -> np.ndarray:
    """(r, θ, φ) ↦ (r sin θ cos φ, r sin θ sin φ, r cos θ) (IV, 10; 18)."""
    r, th, ph = m
    return np.array(
        [r * math.sin(th) * math.cos(ph), r * math.sin(th) * math.sin(ph), r * math.cos(th)]
    )


def spherical_frame(theta: float, phi: float) -> np.ndarray:
    """Ортонормований репер (i, j, k) у точці (θ, φ): радіальний, уздовж меридіана, уздовж
    паралелі (рядки)."""
    i = np.array(
        [math.sin(theta) * math.cos(phi), math.sin(theta) * math.sin(phi), math.cos(theta)]
    )
    j = np.array(
        [math.cos(theta) * math.cos(phi), math.cos(theta) * math.sin(phi), -math.sin(theta)]
    )
    k = np.array([-math.sin(phi), math.cos(phi), 0.0])
    return np.array([i, j, k])


def spherical_partials(r: float, theta: float, phi: float) -> np.ndarray:
    """∂P/∂r = i, ∂P/∂θ = r j, ∂P/∂φ = r sin θ k (IV, 10; 19) — стовпці."""
    i, j, k = spherical_frame(theta, phi)
    return np.column_stack([i, r * j, r * math.sin(theta) * k])


def hyperspherical(m) -> np.ndarray:
    """Сферичні координати в ℝⁿ: (r, θ₁, …, θ_{n−2}, φ) ↦ x."""
    r, *angles = m
    n = len(angles) + 1
    x = np.empty(n)
    s = r
    for i, a in enumerate(angles[:-1]):
        x[i] = s * math.cos(a)
        s *= math.sin(a)
    x[n - 2] = s * math.cos(angles[-1])
    x[n - 1] = s * math.sin(angles[-1])
    return x


def hyperspherical_jacobian(m) -> float:
    """|det| = r^{n−1} sin^{n−2}θ₁ sin^{n−3}θ₂ ⋯ sin θ_{n−2}."""
    r, *angles = m
    n = len(angles) + 1
    out = r ** (n - 1)
    for i, a in enumerate(angles[:-1]):
        out *= math.sin(a) ** (n - 2 - i)
    return abs(out)


def ball_volume(n: int, r: float = 1.0) -> float:
    """ω_n rⁿ = π^{n/2} rⁿ / Γ(n/2 + 1)."""
    return math.pi ** (n / 2) * r**n / math.gamma(n / 2 + 1)


def ball_volume_recursive(n: int) -> float:
    """ω_n = ω_{n−2} · 2π/n (Фубіні + полярні координати в останніх двох змінних)."""
    if n == 0:
        return 1.0
    if n == 1:
        return 2.0
    return ball_volume_recursive(n - 2) * 2 * math.pi / n


def sphere_area(n: int) -> float:
    """Площа одиничної сфери S^{n−1} ⊂ ℝⁿ: n ω_n (похідна об'єму кулі за радіусом)."""
    return n * ball_volume(n)


def gaussian_integral_polar() -> float:
    """(∫e^{−x²}dx)² = ∫∫ e^{−r²} r dr dφ = π (IV, 10; 17)."""
    val, _ = integrate.quad(lambda r: math.exp(-r * r) * r, 0, math.inf)
    return 2 * math.pi * val


# ── Неін'єктивні відображення: (12), (13), (23₂) ───────────────────────────────────────────


def square_counterexample() -> tuple[float, float]:
    """(IV, 10; 12): ∫_{]−1,1[} 2|t| dt = 2, а ∫_{[0,1[} dx = 1 — t ↦ t² не бієкція."""
    lhs, _ = integrate.quad(lambda t: 2 * abs(t), -1, 1)
    return float(lhs), 1.0


def oriented_square() -> float:
    """(IV, 10; 13): ∫_{−1}^{1} 2t dt = ∫_1^1 dx = 0 (теорема 93 — без бієктивності)."""
    val, _ = integrate.quad(lambda t: 2 * t, -1, 1)
    return float(val)


def multiplicity_1d(xi: Callable, x: float, grid) -> int:
    """ν(x) = #ξ⁻¹({x}) для неперервної ξ на сітці (зміни знаку ξ − x)."""
    g = np.asarray([xi(t) - x for t in grid])
    return int(np.sum(np.sign(g[:-1]) * np.sign(g[1:]) < 0) + np.sum(g == 0))


def area_formula_1d(
    f: Callable, xi: Callable, dxi: Callable, a: float, b: float
) -> tuple[float, float]:
    """(IV, 10; 23₂) на прямій: ∫ f(ξ(t)) |ξ'(t)| dt  і  ∫ f(x) ν(x) dx."""
    rhs, _ = integrate.quad(lambda t: f(xi(t)) * abs(dxi(t)), a, b, limit=200)
    grid = np.linspace(a, b, 4001)
    vals = np.array([xi(t) for t in grid])
    lo, hi = float(vals.min()), float(vals.max())
    lhs, _ = integrate.quad(lambda x: f(x) * multiplicity_1d(xi, x, grid), lo, hi, limit=400)
    return float(rhs), float(lhs)


# ── Лінійні відображення: наслідки 5, 5₂; наслідок 6 ───────────────────────────────────────


def mc_measure(indicator: Callable, box, n: int, rng) -> float:
    """Монте-Карло: mes A ≈ mes(box) · частка точок box в A."""
    box = np.asarray(box, float)
    pts = rng.uniform(box[:, 0], box[:, 1], size=(n, len(box)))
    vol = float(np.prod(box[:, 1] - box[:, 0]))
    return vol * float(np.mean([indicator(p) for p in pts]))


def linear_image_indicator(M, indicator: Callable) -> Callable:
    """1_{ξ(A)}(x) = 1_A(ξ⁻¹x) для оборотної M."""
    Minv = np.linalg.inv(np.asarray(M, float))
    return lambda x: indicator(Minv @ x)


def bounding_box(M, box) -> np.ndarray:
    """Прямокутник, що містить M(box)."""
    corners = np.array(list(itertools.product(*np.asarray(box, float))))
    img = corners @ np.asarray(M, float).T
    return np.column_stack([img.min(axis=0), img.max(axis=0)])


def parallelepiped_volume(X) -> float:
    """Наслідок 5₂: mes P(X₁, …, X_n) = |det(X_ij)|."""
    return abs(float(np.linalg.det(np.asarray(X, float))))


def in_parallelepiped(X, a=None) -> Callable:
    """Індикатор {a + Σ tᵢXᵢ : tᵢ ∈ [0, 1]} (X — рядки)."""
    Xt = np.asarray(X, float).T
    a = np.zeros(Xt.shape[0]) if a is None else np.asarray(a, float)
    inv = np.linalg.inv(Xt)
    return lambda x: bool(np.all((c := inv @ (np.asarray(x) - a)) >= 0) and np.all(c <= 1))


def ratio_to_jacobian(xi: Map, a, r: float, jac: Callable | None = None, n: int = 2) -> float:
    """Наслідок 6: mes ξ(A)/mes A = (1/mes A) ∫_A |det ξ'(t)| dt для A = куб [a − r, a + r]ⁿ."""
    a = np.asarray(a, float)
    box = [(ai - r, ai + r) for ai in a]
    f = (lambda t: abs(jac_det(xi, t))) if jac is None else (lambda t: abs(jac(t)))
    return integral_box(f, box) / (2 * r) ** len(a)


def ratio_error_bound(jac: Callable, a, r: float, k: int = 21) -> float:
    """(IV, 10; 15): sup_{t∈A} ||det ξ'(t)| − |det ξ'(a)|| на сітці куба."""
    a = np.asarray(a, float)
    axes = [np.linspace(ai - r, ai + r, k) for ai in a]
    j0 = abs(jac(a))
    return max(abs(abs(jac(np.array(t))) - j0) for t in itertools.product(*axes))


# ── Теорема 102₂: образ множини критичних точок ────────────────────────────────────────────


def cusp_map(t) -> np.ndarray:
    """Збірка Вітні: (x, y) ↦ (x, y³ + x y); det ξ' = 3y² + x."""
    x, y = t
    return np.array([x, y**3 + x * y])


def cusp_jacobian(t) -> float:
    return 3 * t[1] ** 2 + t[0]


def cusp_critical_image(ys) -> np.ndarray:
    """Образ критичної кривої x = −3y²: (−3y², −2y³) — крива з вістрям, міра 0."""
    ys = np.asarray(ys, float)
    return np.column_stack([-3 * ys**2, -2 * ys**3])


def cusp_preimage_count(u: float, v: float) -> int:
    """Кількість дійсних коренів y³ + u y − v = 0 — ν(u, v) для збірки (1 або 3 поза кривою)."""
    roots = np.roots([1.0, 0.0, u, -v])
    return int(np.sum(np.abs(roots.imag) < 1e-9))


def image_cover_measure(points, eps: float) -> float:
    """Верхня оцінка міри множини точок: сума площ квадратиків сітки кроку eps, що її
    покривають. Для кривої ~ eps → 0."""
    cells = {tuple(np.floor(np.asarray(p) / eps).astype(int)) for p in points}
    return len(cells) * eps ** np.asarray(points).shape[1]


# ── Об'єми в евклідовому просторі: теореми 103–105 ─────────────────────────────────────────


def gram_matrix(X) -> np.ndarray:
    """((Xᵢ|Xⱼ)) для рядків X."""
    X = np.asarray(X, float)
    return X @ X.T


def n_area(X) -> float:
    """(IV, 10; 25)–(26): S = √det((Xᵢ|Xⱼ)) — n-площа n-паралелепіпеда в ℝᴺ, n ≤ N.
    Рахуємо як добуток сингулярних чисел X (той самий √det XXᵀ, але без втрати точності біля 0)."""
    X = np.atleast_2d(np.asarray(X, float))
    if X.shape[0] > X.shape[1]:
        return 0.0
    return float(np.prod(np.linalg.svd(X, compute_uv=False)))


def lagrange_sum(X, Y) -> float:
    """(IV, 10; 28): Σ_{i<j} (XᵢYⱼ − XⱼYᵢ)² — сума квадратів площ проєкцій на координатні площини."""
    X, Y = np.asarray(X, float), np.asarray(Y, float)
    return float(
        sum((X[i] * Y[j] - X[j] * Y[i]) ** 2 for i, j in itertools.combinations(range(len(X)), 2))
    )


def cauchy_binet_sum(X) -> float:
    """Σ_I (det X_I)² по n-мінорах (n×N матриця X) — узагальнення (28) на n-площі."""
    X = np.asarray(X, float)
    n, N = X.shape
    return float(
        sum(np.linalg.det(X[:, list(c)]) ** 2 for c in itertools.combinations(range(N), n))
    )


def base_and_height(X) -> tuple[float, float]:
    """Теорема 104: ((n−1)-площа основи X₁..X_{n−1}, довжина висоти — ортогональної до основи
    складової Xₙ)."""
    X = np.asarray(X, float)
    base = X[:-1]
    if len(base) == 0:
        return 1.0, float(np.linalg.norm(X[-1]))
    coef, *_ = np.linalg.lstsq(base.T, X[-1], rcond=None)
    height = X[-1] - base.T @ coef
    return n_area(base), float(np.linalg.norm(height))


def hadamard_bound(M) -> float:
    """(IV, 10; 28₂): ∏ᵢ √(Σⱼ Xᵢⱼ²) — добуток довжин рядків."""
    M = np.asarray(M)
    return float(np.prod(np.linalg.norm(M, axis=1)))


def random_orthonormal_frame(N: int, rng) -> np.ndarray:
    """Випадкова ортогональна матриця (QR гауссової)."""
    q, r = np.linalg.qr(rng.normal(size=(N, N)))
    return q * np.sign(np.diag(r))


def frame_change(a, E, b, F) -> tuple[np.ndarray, np.ndarray]:
    """(IV, 10; 24): yᵢ = aᵢ + Σ mᵢⱼ xⱼ, aᵢ = (a − b | fᵢ), mᵢⱼ = (eⱼ | fᵢ) (E, F — рядки-орти)."""
    E, F = np.asarray(E, float), np.asarray(F, float)
    return F @ (np.asarray(a, float) - np.asarray(b, float)), F @ E.T


def projection_area_factor(nF, nG) -> float:
    """Теорема 105: cos гострого кута між гіперплощинами = |(n_F | n_G)| для одиничних нормалей."""
    nF, nG = np.asarray(nF, float), np.asarray(nG, float)
    return abs(float(nF @ nG)) / (np.linalg.norm(nF) * np.linalg.norm(nG))


def project_onto_hyperplane(points, nG) -> np.ndarray:
    """Ортогональна проєкція точок на гіперплощину G = nG^⊥ (через 0)."""
    n = np.asarray(nG, float) / np.linalg.norm(nG)
    P = np.asarray(points, float)
    return P - np.outer(P @ n, n)


def triangle_area(p, q, s) -> float:
    """Площа трикутника в ℝᴺ: ½ √det Грама ребер."""
    p, q, s = (np.asarray(v, float) for v in (p, q, s))
    return 0.5 * n_area([q - p, s - p])


def ellipsoid_volume(a: float, b: float, c: float) -> float:
    """Наслідок 5: образ одиничної кулі при diag(a, b, c) — (4/3)π|abc|."""
    return 4 / 3 * math.pi * abs(a * b * c)
