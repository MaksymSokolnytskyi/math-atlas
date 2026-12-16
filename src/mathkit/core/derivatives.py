"""Похідна відображення між (скінченновимірними) афінними просторами — чисельно (an.03.03).

Повна похідна f'(a) — лінійне відображення L з f(a+h) = f(a) + L·h + φ(h)‖h‖, φ(h) → 0.
Похідна вздовж вектора D_X f(a) — похідна t ↦ f(a + tX) у нулі; з повної похідної вона
виходить як L·X (теорема 8), а навпаки — ні: контрприклад Шварца (III, 3; 9).
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np

Map = Callable[[np.ndarray], np.ndarray]


def schwartz_example(x, y):
    """(III, 3; 9): x⁵ / ((y − x²)² + x⁸), 0 у початку координат.

    Має похідну вздовж кожного вектора в нулі, але розривна там: на параболі y = x² це 1/x³.
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    den = (y - x**2) ** 2 + x**8
    with np.errstate(divide="ignore", invalid="ignore"):
        out = np.where(den > 0, x**5 / np.where(den > 0, den, 1.0), 0.0)
    return out


def schwartz_directional_at_origin(vx: float, vy: float) -> float:
    """Точне значення D_{(X,Y)} f(0) для (III, 3; 9): 0 при Y ≠ 0, X при Y = 0."""
    return 0.0 if vy != 0 else float(vx)


def corner_example(x, y):
    """xy / (x² + y²), 0 у нулі: частинні похідні в нулі є (обидві 0), а функція розривна."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    den = x**2 + y**2
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(den > 0, x * y / np.where(den > 0, den, 1.0), 0.0)


def directional(f: Map, a, v, h: float = 1e-6) -> np.ndarray:
    """Центральна різниця для D_v f(a) = d/dt f(a + t v) при t = 0."""
    a = np.asarray(a, dtype=float)
    v = np.asarray(v, dtype=float)
    return (np.asarray(f(a + h * v)) - np.asarray(f(a - h * v))) / (2 * h)


def one_sided_directional(f: Map, a, v, t: float) -> np.ndarray:
    """Різницеве відношення (f(a + t v) − f(a)) / t із (III, 3; 4) — без граничного переходу."""
    a = np.asarray(a, dtype=float)
    v = np.asarray(v, dtype=float)
    return (np.asarray(f(a + t * v)) - np.asarray(f(a))) / t


def jacobian(f: Map, a, h: float = 1e-6) -> np.ndarray:
    """Матриця Якобі (III, 3; 8): стовпець j — ∂f/∂x_j (a) = D_{e_j} f(a)."""
    a = np.asarray(a, dtype=float)
    cols = [np.atleast_1d(directional(f, a, e, h)) for e in np.eye(a.size)]
    return np.stack(cols, axis=1)


def remainder(f: Map, a, lin: np.ndarray, h) -> float:
    """‖φ(h)‖ = ‖f(a+h) − f(a) − L h‖ / ‖h‖ із (III, 3; 13)."""
    a = np.asarray(a, dtype=float)
    h = np.asarray(h, dtype=float)
    r = np.atleast_1d(np.asarray(f(a + h)) - np.asarray(f(a))) - np.atleast_1d(lin @ h)
    return float(np.linalg.norm(r) / np.linalg.norm(h))


def worst_remainder(f: Map, a, lin: np.ndarray, radius: float, n_dirs: int = 720) -> float:
    """max ‖φ(h)‖ по колу ‖h‖ = radius (для ℝ²): L — похідна ⟺ це → 0 при radius → 0."""
    t = np.linspace(0, 2 * np.pi, n_dirs, endpoint=False)
    return max(remainder(f, a, lin, radius * np.array([np.cos(s), np.sin(s)])) for s in t)


def gradient(df: np.ndarray, metric: np.ndarray | None = None) -> np.ndarray:
    """Градієнт (III, 3; 20): єдиний Y з (X | Y)_G = f'(x)·X, тобто Y = G⁻¹ (рядок df)ᵀ.

    G = I — ортонормований базис: координати градієнта — частинні похідні (III, 3; 23).
    G = diag(ε_i) (узагальнений евклідів, напр. Мінковський) — координати ε_i ∂f/∂x_i (III, 3; 24).
    """
    df = np.asarray(df, dtype=float).ravel()
    g = np.eye(df.size) if metric is None else np.asarray(metric, dtype=float)
    return np.linalg.solve(g.T, df)


def tangent_plane(f: Callable, a: float, b: float, h: float = 1e-6) -> tuple[float, float, float]:
    """(c, p, q) для z − c = p (x − a) + q (y − b) — дотична площина (III, 3; 19₆)."""
    c = float(f(a, b))
    p = float((f(a + h, b) - f(a - h, b)) / (2 * h))
    q = float((f(a, b + h) - f(a, b - h)) / (2 * h))
    return c, p, q


def bilinear(b: np.ndarray, x1, x2) -> np.ndarray:
    """B(x1, x2) для тензора b форми (m, n1, n2): B(x1, x2)_i = Σ b_ijk x1_j x2_k."""
    return np.einsum("ijk,j,k->i", b, x1, x2)


def bilinear_derivative(b: np.ndarray, a1, a2) -> np.ndarray:
    """Матриця B'(a1, a2) з (III, 3; 35): (X1, X2) ↦ B(X1, a2) + B(a1, X2), форма (m, n1 + n2)."""
    d1 = np.einsum("ijk,k->ij", b, a2)
    d2 = np.einsum("ijk,j->ik", b, a1)
    return np.concatenate([d1, d2], axis=1)


def bilinear_increment_error(b: np.ndarray, a1, a2, dx1, dx2) -> np.ndarray:
    """ΔB − B(dx1, a2) − B(a1, dx2) — за (III, 3; 38) рівно B(dx1, dx2)."""
    db = bilinear(b, a1 + dx1, a2 + dx2) - bilinear(b, a1, a2)
    return db - bilinear(b, dx1, a2) - bilinear(b, a1, dx2)


def c1_norm(f_vals: np.ndarray, df_vals: np.ndarray) -> float:
    """|||f|||₁ = max(sup ‖f‖, sup ‖f'‖) із (III, 3; 41) — на сітці."""
    return float(max(np.max(np.abs(f_vals)), np.max(np.abs(df_vals))))


def real_jacobian_of_complex(g: Callable[[complex], complex], z: complex, h: float = 1e-6):
    """Матриця 2×2 похідної z ↦ g(z), розглянутої як відображення ℝ² → ℝ² (зауваження 1°)."""

    def f(p):
        w = g(complex(p[0], p[1]))
        return np.array([w.real, w.imag])

    return jacobian(f, np.array([z.real, z.imag]), h)


def is_complex_linear(m: np.ndarray, tol: float = 1e-6) -> bool:
    """ℝ-лінійне m: ℂ → ℂ є ℂ-лінійним ⟺ m = [[a, −b], [b, a]] (умови Коші — Рімана)."""
    return bool(abs(m[0, 0] - m[1, 1]) < tol and abs(m[0, 1] + m[1, 0]) < tol)


def contingent_directions(points: np.ndarray, base: np.ndarray, n_bins: int = 36) -> np.ndarray:
    """Напрями векторів AMₙ (кути, rad) для точок множини, що прямують до A = base.

    Повертає відсортовані кути з найближчої до A частини вибірки — дискретний слід
    векторної контингенції (с. 219): дотичні напрями — граничні точки цієї множини кутів.
    """
    d = np.asarray(points, dtype=float) - np.asarray(base, dtype=float)
    r = np.linalg.norm(d, axis=1)
    keep = (r > 0) & (r <= np.quantile(r[r > 0], 0.01))
    ang = np.arctan2(d[keep, 1], d[keep, 0])
    return np.unique(np.round(ang / (2 * np.pi / n_bins)) * (2 * np.pi / n_bins))


# ── Теорема про складену функцію (an.03.04) ──────────────────────────────────────


def chain_jacobian(jac_g_at_b: np.ndarray, jac_f_at_a: np.ndarray) -> np.ndarray:
    """(III, 4; 12): матриця Якобі g ∘ f у a — добуток матриць g у b = f(a) і f у a."""
    return np.asarray(jac_g_at_b) @ np.asarray(jac_f_at_a)


def power_differential(u: np.ndarray, du: np.ndarray, m: int) -> np.ndarray:
    """(III, 4; 35): d(u^m) = Σ_{k=0}^{m-1} u^k ∘ du ∘ u^{m-1-k} в алгебрі ℒ(H; H)."""
    mp = np.linalg.matrix_power
    return sum(mp(u, k) @ du @ mp(u, m - 1 - k) for k in range(m))


def chain_cost(dims: list[int], mode: str) -> int:
    """Кількість множень, щоб перемножити ланцюг матриць Якобі J_L ⋯ J_1 (J_k: dims[k-1] → dims[k]).

    mode="forward": справа наліво, (J_2 (J_1)) — як forward-mode автодиференціювання, що
    протягує n = dims[0] тангенсних векторів. mode="reverse": зліва направо — як backprop,
    що протягує m = dims[-1] котангенсних векторів.
    """
    n_in, n_out = dims[0], dims[-1]
    if mode == "forward":
        return sum(dims[k] * dims[k - 1] * n_in for k in range(1, len(dims)))
    if mode == "reverse":
        return sum(n_out * dims[k] * dims[k - 1] for k in range(1, len(dims)))
    raise ValueError(mode)


def polar_partials(gx: float, gy: float, r: float, phi: float) -> tuple[float, float]:
    """(III, 4; 54): ∂g*/∂r і ∂g*/∂φ через ∂g/∂x, ∂g/∂y у точці (r cos φ, r sin φ)."""
    c, s = np.cos(phi), np.sin(phi)
    return c * gx + s * gy, -r * s * gx + r * c * gy


def cartesian_from_polar(gr: float, gphi: float, r: float, phi: float) -> tuple[float, float]:
    """(III, 4; 56): ∂g/∂x, ∂g/∂y через ∂g*/∂r, ∂g*/∂φ (r ≠ 0, якобіан r ≠ 0)."""
    c, s = np.cos(phi), np.sin(phi)
    return c * gr - s / r * gphi, s * gr + c / r * gphi


def laplacian_fd(f: Callable, x, h: float = 1e-3) -> float:
    """Δf(x) = Σ ∂²f/∂x_i² (III, 4; 63) центральними різницями другого порядку."""
    x = np.asarray(x, dtype=float)
    f0 = f(x)
    return float(sum((f(x + h * e) - 2 * f0 + f(x - h * e)) / h**2 for e in np.eye(x.size)))


def polar_laplacian(g_r: float, g_rr: float, g_phiphi: float, r: float) -> float:
    """(III, 4; 66): Δg = ∂²g*/∂r² + (1/r) ∂g*/∂r + (1/r²) ∂²g*/∂φ²."""
    return g_rr + g_r / r + g_phiphi / r**2


def radial_laplacian(gp: float, gpp: float, r: float, n: int) -> float:
    """(III, 4; 71): для g(r), r = ‖x‖ у ℝⁿ: Δg = g'' + (n − 1)/r · g'."""
    return gpp + (n - 1) / r * gp


def dalembert(f: Callable, g: Callable, v: float) -> Callable:
    """(III, 4; 48): U(x, t) = f(x + vt) + g(x − vt) — загальний розв'язок рівняння струни."""
    return lambda x, t: f(x + v * t) + g(x - v * t)


def wave_residual(u: Callable, x: float, t: float, v: float, h: float = 1e-3) -> float:
    """∂²U/∂x² − (1/v²) ∂²U/∂t² (III, 4; 37) центральними різницями."""
    uxx = (u(x + h, t) - 2 * u(x, t) + u(x - h, t)) / h**2
    utt = (u(x, t + h) - 2 * u(x, t) + u(x, t - h)) / h**2
    return float(uxx - utt / v**2)


def mixed_xi_eta(u: Callable, x: float, t: float, v: float, h: float = 1e-3) -> float:
    """∂²U*/∂ξ∂η у точці (x + vt, x − vt), де U*(ξ, η) = U((ξ+η)/2, (ξ−η)/(2v)) (III, 4; 41)."""

    def ustar(xi, eta):
        return u((xi + eta) / 2, (xi - eta) / (2 * v))

    xi, eta = x + v * t, x - v * t
    return float(
        (
            ustar(xi + h, eta + h)
            - ustar(xi + h, eta - h)
            - ustar(xi - h, eta + h)
            + ustar(xi - h, eta - h)
        )
        / (4 * h**2)
    )


# ── Формула скінченних приростів (an.03.05) ──────────────────────────────────────


def mvt_ratio(f: Map, df: Callable, x, h, n: int = 2001) -> float:
    """‖f(x+h) − f(x)‖ / (M‖h‖), M = sup_{]x, x+h[} ‖f'‖ — за теоремою 13 це ≤ 1.

    df(p) повертає матрицю f'(p); норма — операторна (спектральна).
    """
    x, h = np.asarray(x, dtype=float), np.asarray(h, dtype=float)
    ts = np.linspace(0, 1, n)[1:-1]
    m = max(np.linalg.norm(np.atleast_2d(df(x + t * h)), 2) for t in ts)
    inc = np.linalg.norm(np.atleast_1d(np.asarray(f(x + h)) - np.asarray(f(x))))
    return float(inc / (m * np.linalg.norm(h)))


def mvt_thetas(f: Callable, df: Callable, x, h, n: int = 20001) -> np.ndarray:
    """Усі θ ∈ ]0, 1[ (на сітці) з f(x+h) − f(x) = f'(x+θh)·h для дійсної f (теорема 13A)."""
    x, h = np.asarray(x, dtype=float), np.asarray(h, dtype=float)
    target = float(f(x + h) - f(x))
    ts = np.linspace(0, 1, n)[1:-1]
    vals = np.array([float(np.asarray(df(x + t * h)) @ h) for t in ts]) - target
    idx = np.nonzero(np.sign(vals[:-1]) != np.sign(vals[1:]))[0]
    return ts[idx]


def lemma_set(fnorm_inc: np.ndarray, g: np.ndarray, x: np.ndarray, eps: float) -> np.ndarray:
    """A_ε з доведення леми (III, 5; 4): точки, де ‖f(x) − f(0)‖ ≤ g(x) − g(0) + εx + ε."""
    return fnorm_inc <= g - g[0] + eps * x + eps


def slit_angle(x, y):
    """Кут φ ∈ ]−π, π[ на площині з розрізом уздовж від'ємної півосі: ‖φ'‖ = 1/r, а φ не ліпшицева."""
    return np.arctan2(y, x)


def uniform_remainder(f: Callable, df: Callable, xs: np.ndarray, h: float) -> float:
    """sup_x |f(x+h) − f(x) − f'(x)h| / |h| на сітці xs (наслідок 3)."""
    return float(np.max(np.abs(f(xs + h) - f(xs) - df(xs) * h)) / abs(h))


# ── Похідні вищих порядків (an.03.06) ───────────────────────────────────────────


def peano_example(x, y):
    """f = xy(x² − y²)/(x² + y²), f(0) = 0: ∂_y(∂_x f)(0) = −1, але ∂_x(∂_y f)(0) = 1."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    r2 = x**2 + y**2
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(r2 == 0, 0.0, x * y * (x**2 - y**2) / np.where(r2 == 0, 1.0, r2))


def peano_partials(x, y):
    """Точні (∂f/∂x, ∂f/∂y) прикладу Пеано; у нулі обидві дорівнюють 0."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    r2 = x**2 + y**2
    safe = np.where(r2 == 0, 1.0, r2)
    fx = y * (x**4 + 4 * x**2 * y**2 - y**4) / safe**2
    fy = x * (x**4 - 4 * x**2 * y**2 - y**4) / safe**2
    return np.where(r2 == 0, 0.0, fx), np.where(r2 == 0, 0.0, fy)


def hessian(f: Callable, a, h: float = 1e-4) -> np.ndarray:
    """Гессіан дійсної f у точці a центральними різницями (симетричний, якщо f ∈ C²)."""
    a = np.asarray(a, dtype=float)
    n = a.size
    e = np.eye(n) * h
    hess = np.empty((n, n))
    for i in range(n):
        for j in range(n):
            hess[i, j] = (
                f(a + e[i] + e[j]) - f(a + e[i] - e[j]) - f(a - e[i] + e[j]) + f(a - e[i] - e[j])
            ) / (4 * h * h)
    return hess


def second_difference(f: Callable, a, x, y, t: float):
    """A/t² з доведення теореми 16 (III, 6; 5₂): симетричне за X, Y і → f''(a)(X, Y)."""
    a, x, y = (np.asarray(v, dtype=float) for v in (a, x, y))
    return (f(a + t * (x + y)) - f(a + t * x) - f(a + t * y) + f(a)) / t**2


def multilinear_eval(tensor: np.ndarray, *vectors) -> np.ndarray:
    """f^{(m)}(a)(X₁, …, X_m) = Σ ∂^m f/∂x_{j₁}…∂x_{j_m} · X_{1,j₁}…X_{m,j_m} (III, 6; 25)."""
    out = np.asarray(tensor, dtype=float)
    for v in vectors:
        out = np.tensordot(out, np.asarray(v, dtype=float), axes=([0], [0]))
    return out


def symmetrize(tensor: np.ndarray) -> np.ndarray:
    """Симетризація m-лінійної форми: середнє по всіх перестановках осей (III, 6; 21)."""
    from itertools import permutations

    t = np.asarray(tensor, dtype=float)
    perms = list(permutations(range(t.ndim)))
    return sum(np.transpose(t, p) for p in perms) / len(perms)


def monomial_derivative(tensor: np.ndarray, x, k: int) -> np.ndarray:
    """k-та похідна «одночлена» x ↦ L xᵐ для симетричного L (III, 6; 22₂):
    m(m−1)…(m−k+1)·L_{m−k} x^{m−k} ∈ L_k — тензор порядку k."""
    t = symmetrize(tensor)
    m = t.ndim
    coef = float(np.prod(np.arange(m - k + 1, m + 1))) if k > 0 else 1.0
    out = t
    for _ in range(m - k):
        out = np.tensordot(out, np.asarray(x, dtype=float), axes=([0], [0]))
    return coef * out


def comp_second(dg, d2g, df, d2f, xv, yv):
    """h''(x)(X, Y) = g''(f(x))(f'X, f'Y) + g'(f(x))(f''(x)(X, Y)) (III, 6; 38).

    Аргументи — значення в потрібних точках: dg (k×m), d2g (k×m×m), df (m×n), d2f (m×n×n).
    """
    fx, fy = df @ xv, df @ yv
    return multilinear_eval(d2g.transpose(1, 2, 0), fx, fy) + dg @ multilinear_eval(
        d2f.transpose(1, 2, 0), xv, yv
    )


def cm_norm(derivs: list[np.ndarray]) -> float:
    """|||f|||_m = sup_{x, k ≤ m} ‖f^{(k)}(x)‖ (III, 6; 27₂) за вибірками похідних 0..m."""
    return float(max(np.max(np.abs(d)) for d in derivs))
