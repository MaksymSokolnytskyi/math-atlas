"""Варіаційне числення (Шварц, III §11).

Функціонал J(f) = ∫ L(x, f, f') dx і його перша варіація (теореми 38–39), рівняння Ейлера,
шапочка з леми Хаара (III, 11; 19), брахістохрона-циклоїда, дискретний метод Рітца,
геодезичні на поверхнях (рівняння через символи Крістофеля, теорема Клеро), ізопериметрична
задача для многокутників, перетворення Лежандра й симплектичний інтегратор (теорема 45),
задача Діріхле на сітці, рівняння мінімальних поверхонь (III, 11; 110), катеноїд.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from scipy import integrate, optimize

G = 9.81


# ── Функціонал і перша варіація ───────────────────────────────────────────────────


def functional(
    lag: Callable, f: Callable, df: Callable, a: float, b: float, n: int = 4001
) -> float:
    """J(f) = ∫_a^b L(x, f(x), f'(x)) dx (III, 11; 3), формула трапецій."""
    x = np.linspace(a, b, n)
    return float(np.trapezoid(lag(x, f(x), df(x)), x))


def first_variation(
    lag_y: Callable, lag_yp: Callable, f, df, eta, deta, a: float, b: float, n: int = 4001
) -> float:
    """δJ = ∫ (∂L/∂y·η + ∂L/∂y'·η') dx (III, 11; 6)."""
    x = np.linspace(a, b, n)
    y, yp = f(x), df(x)
    return float(np.trapezoid(lag_y(x, y, yp) * eta(x) + lag_yp(x, y, yp) * deta(x), x))


def first_variation_by_parts(lag_y, lag_yp, f, df, eta, a, b, n: int = 4001) -> float:
    """δJ = [∂L/∂y'·η]_a^b + ∫ (∂L/∂y − d/dx ∂L/∂y')·η dx (III, 11; 13), d/dx — чисельно."""
    x = np.linspace(a, b, n)
    y, yp = f(x), df(x)
    p = lag_yp(x, y, yp)
    euler = lag_y(x, y, yp) - np.gradient(p, x, edge_order=2)
    boundary = p[-1] * eta(x[-1]) - p[0] * eta(x[0])
    return float(boundary + np.trapezoid(euler * eta(x), x))


def euler_residual(lag_y, lag_yp, f, df, a, b, n: int = 2001) -> np.ndarray:
    """Ліва частина рівняння Ейлера ∂L/∂y − d/dx(∂L/∂y') (III, 11; 16) на сітці."""
    x = np.linspace(a, b, n)
    y, yp = f(x), df(x)
    return lag_y(x, y, yp) - np.gradient(lag_yp(x, y, yp), x, edge_order=2)


def bump(x, x0: float, alpha: float) -> np.ndarray:
    """φ з (III, 11; 19): (α² − (x − x₀)²)² на ]x₀ − α, x₀ + α[ і 0 поза ним (клас C¹)."""
    x = np.asarray(x, dtype=float)
    return np.where(np.abs(x - x0) < alpha, (alpha**2 - (x - x0) ** 2) ** 2, 0.0)


def dbump(x, x0: float, alpha: float) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    return np.where(np.abs(x - x0) < alpha, -4 * (x - x0) * (alpha**2 - (x - x0) ** 2), 0.0)


def beltrami(lag, lag_yp, f, df, a, b, n: int = 2001) -> np.ndarray:
    """Перший інтеграл L − y'·∂L/∂y' (III, 11; 22) для L без x — сталий на екстремалі."""
    x = np.linspace(a, b, n)
    y, yp = f(x), df(x)
    return lag(x, y, yp) - yp * lag_yp(x, y, yp)


# ── Метод Рітца (дискретизація) ───────────────────────────────────────────────────


def ritz_minimize(
    lag: Callable,
    a: float,
    b: float,
    alpha: float,
    beta: float,
    n: int,
    y0: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Мінімізує дискретний J: y на рівномірній сітці з n відрізків, y' — різниці, L — у серединах.

    Повертає (x, y). Крайові умови y(a) = α, y(b) = β (III, 11; 3).
    """
    x = np.linspace(a, b, n + 1)
    h = (b - a) / n
    xm = (x[:-1] + x[1:]) / 2

    def full(inner):
        return np.r_[alpha, inner, beta]

    def j(inner):
        y = full(inner)
        return float(np.sum(lag(xm, (y[:-1] + y[1:]) / 2, np.diff(y) / h)) * h)

    start = np.linspace(alpha, beta, n + 1)[1:-1] if y0 is None else y0
    res = optimize.minimize(
        j,
        start,
        method="L-BFGS-B",
        options={"maxiter": 50000, "maxfun": 10**7, "ftol": 1e-15, "gtol": 1e-11},
    )
    return x, full(res.x)


# ── Брахістохрона ─────────────────────────────────────────────────────────────────


def cycloid(c: float, u) -> tuple[np.ndarray, np.ndarray]:
    """(III, 11; 27) з A у початку координат: x = c(u − sin u), z = c(1 − cos u), z — вниз."""
    u = np.asarray(u, dtype=float)
    return c * (u - np.sin(u)), c * (1 - np.cos(u))


def brachistochrone_through(xb: float, zb: float) -> tuple[float, float]:
    """Параметри (c, u_B) циклоїди з вершиною в A = 0, що проходить через B = (x_B, z_B), x_B > 0.

    (u − sin u)/(1 − cos u) = x_B/z_B — монотонне по u ∈ (0, 2π), корінь — бісекцією; це
    побудова Шварца з гомотетією (рис. 10, с. 385).
    """
    ratio = xb / zb

    def eq(u):
        return (u - np.sin(u)) / (1 - np.cos(u)) - ratio

    ub = optimize.brentq(eq, 1e-4, 2 * np.pi - 1e-4)
    return zb / (1 - np.cos(ub)), ub


def cycloid_time(c: float, ub: float, g: float = G) -> float:
    """Час спуску по циклоїді від вершини до параметра u_B: t = u_B √(c/g)."""
    return ub * np.sqrt(c / g)


def descent_time(curve: Callable, t1: float = 1.0, g: float = G) -> float:
    """Час спуску з нульовою початковою швидкістю по кривій τ ↦ (x(τ), z(τ)), τ ∈ [0, t1],
    z(0) = 0, z > 0 далі (вісь z — вниз): t = ∫ ds / √(2 g z) (III, 11; 2, 28)."""

    def integrand(tau):
        h = 1e-7
        x1, z1 = curve(tau + h)
        x0, z0 = curve(max(tau - h, 0.0))
        ds = np.hypot(x1 - x0, z1 - z0) / (tau + h - max(tau - h, 0.0))
        _, z = curve(tau)
        return ds / np.sqrt(2 * g * max(z, 1e-300))

    val, _ = integrate.quad(integrand, 0.0, t1, limit=400)
    return float(val)


# ── Геодезичні ────────────────────────────────────────────────────────────────────


def christoffel(metric: Callable, u: np.ndarray, h: float = 1e-5) -> np.ndarray:
    """Γ^k_ij(u) = ½ g^{kl}(∂_i g_jl + ∂_j g_il − ∂_l g_ij) для метрики g(u) (III, 11; 35)."""
    u = np.asarray(u, dtype=float)
    n = len(u)
    dg = np.zeros((n, n, n))  # dg[l, i, j] = ∂_l g_ij
    for k in range(n):
        e = np.zeros(n)
        e[k] = h
        dg[k] = (metric(u + e) - metric(u - e)) / (2 * h)
    ginv = np.linalg.inv(metric(u))
    # t[l, i, j] = ∂_i g_jl + ∂_j g_il − ∂_l g_ij
    t = np.einsum("ijl->lij", dg) + np.einsum("jil->lij", dg) - dg
    return 0.5 * np.einsum("kl,lij->kij", ginv, t)


def geodesic(
    metric: Callable, u0, v0, t_end: float, n: int = 2000
) -> tuple[np.ndarray, np.ndarray]:
    """Інтегрує u'' = −Γ(u)(u', u') — рівняння Ейлера (III, 11; 36) у натуральному параметрі."""
    u0 = np.asarray(u0, dtype=float)
    v0 = np.asarray(v0, dtype=float)
    d = len(u0)

    def rhs(_, s):
        u, v = s[:d], s[d:]
        gam = christoffel(metric, u)
        return np.r_[v, -np.einsum("kij,i,j->k", gam, v, v)]

    ts = np.linspace(0, t_end, n)
    sol = integrate.solve_ivp(rhs, (0, t_end), np.r_[u0, v0], t_eval=ts, rtol=1e-10, atol=1e-12)
    return sol.t, sol.y.T


def revolution_metric(dprofile: Callable) -> Callable:
    """Метрика поверхні обертання z = F(r) у координатах (r, φ): ds² = (1 + F'²)dr² + r²dφ² (III, 11; 41)."""

    def g(u):
        r = u[0]
        return np.array([[1 + dprofile(r) ** 2, 0.0], [0.0, r * r]])

    return g


def clairaut_invariant(metric: Callable, traj: np.ndarray) -> np.ndarray:
    """r cos Φ = r² φ'/|u'|_g (III, 11; 43–45) уздовж траєкторії (u, u') у координатах (r, φ)."""
    out = []
    for s in traj:
        u, v = s[:2], s[2:]
        speed = np.sqrt(v @ metric(u) @ v)
        out.append(u[0] ** 2 * v[1] / speed)
    return np.array(out)


def cylinder_geodesic_lengths(a: float, dphi: float, dz: float, ns) -> np.ndarray:
    """Довжини геодезичних A → B на циліндрі радіуса a: образи відрізків A₀B_n (III, 11; 40)."""
    ns = np.asarray(ns)
    return np.hypot(a * dphi + 2 * np.pi * a * ns, dz)


# ── Ізопериметрична задача ────────────────────────────────────────────────────────


def polygon_area(p: np.ndarray) -> float:
    """Орієнтована площа многокутника (формула шнурівки)."""
    x, y = p[:, 0], p[:, 1]
    return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def polygon_perimeter(p: np.ndarray) -> float:
    return float(np.sum(np.linalg.norm(np.roll(p, -1, axis=0) - p, axis=1)))


def isoperimetric_ratio(p: np.ndarray) -> float:
    """4πS / l² ≤ 1 (III, 11; 51); рівність — лише для кола."""
    return 4 * np.pi * abs(polygon_area(p)) / polygon_perimeter(p) ** 2


def maximize_polygon_area(p0: np.ndarray, length: float) -> np.ndarray:
    """max S при сталому периметрі l — дискретна теорема 41 (SLSQP з в'яззю)."""
    n = len(p0)

    def neg_area(z):
        return -polygon_area(z.reshape(n, 2))

    cons = {"type": "eq", "fun": lambda z: polygon_perimeter(z.reshape(n, 2)) - length}
    res = optimize.minimize(
        neg_area,
        p0.ravel(),
        constraints=[cons],
        method="SLSQP",
        options={"maxiter": 5000, "ftol": 1e-14},
    )
    return res.x.reshape(n, 2)


# ── Гамільтон ─────────────────────────────────────────────────────────────────────


def legendre(lag: Callable, q: float, v: float, h: float = 1e-6) -> tuple[float, float]:
    """p = ∂L/∂q' (III, 11; 89), H = p q' − L (III, 11; 90) — чисельно."""
    p = (lag(q, v + h) - lag(q, v - h)) / (2 * h)
    return p, p * v - lag(q, v)


def leapfrog(
    dh_dq: Callable, dh_dp: Callable, q0, p0, dt: float, n: int
) -> tuple[np.ndarray, np.ndarray]:
    """Симплектичний інтегратор рівнянь Гамільтона q' = ∂H/∂p, p' = −∂H/∂q (III, 11; 93)."""
    q = np.empty(n + 1)
    p = np.empty(n + 1)
    q[0], p[0] = q0, p0
    for k in range(n):
        ph = p[k] - 0.5 * dt * dh_dq(q[k])
        q[k + 1] = q[k] + dt * dh_dp(ph)
        p[k + 1] = ph - 0.5 * dt * dh_dq(q[k + 1])
    return q, p


# ── Кратні інтеграли ──────────────────────────────────────────────────────────────


def dirichlet_solve(boundary: np.ndarray, iters: int = 20000, tol: float = 1e-10) -> np.ndarray:
    """Дискретна задача Діріхле: внутрішні значення — середнє чотирьох сусідів (Δu = 0, (III, 11; 113)).

    `boundary` — масив, де заповнено краї; внутрішність ітерується методом Гаусса — Зейделя з
    надрелаксацією.
    """
    u = boundary.astype(float).copy()
    n = u.shape[0]
    omega = 2 / (1 + np.sin(np.pi / n))
    for _ in range(iters):
        old = u[1:-1, 1:-1].copy()
        for parity in (0, 1):
            ii, jj = np.meshgrid(np.arange(1, n - 1), np.arange(1, u.shape[1] - 1), indexing="ij")
            mask = (ii + jj) % 2 == parity
            avg = 0.25 * (u[:-2, 1:-1] + u[2:, 1:-1] + u[1:-1, :-2] + u[1:-1, 2:])
            inner = u[1:-1, 1:-1]
            inner[mask] = inner[mask] + omega * (avg[mask] - inner[mask])
        if np.max(np.abs(u[1:-1, 1:-1] - old)) < tol:
            break
    return u


def dirichlet_energy(u: np.ndarray, h: float) -> float:
    """Дискретний інтеграл Діріхле ∫|∇u|² (III, 11; 111)."""
    gx = np.diff(u, axis=0) / h
    gy = np.diff(u, axis=1) / h
    return float((np.sum(gx**2) + np.sum(gy**2)) * h * h)


def minimal_surface_residual(z: Callable, x, y, h: float = 1e-4) -> np.ndarray:
    """(r + t)(1 + p² + q²) − (r p² + 2 s p q + t q²) (III, 11; 110), похідні — різницями."""
    p = (z(x + h, y) - z(x - h, y)) / (2 * h)
    q = (z(x, y + h) - z(x, y - h)) / (2 * h)
    r = (z(x + h, y) - 2 * z(x, y) + z(x - h, y)) / h**2
    t = (z(x, y + h) - 2 * z(x, y) + z(x, y - h)) / h**2
    s = (z(x + h, y + h) - z(x + h, y - h) - z(x - h, y + h) + z(x - h, y - h)) / (4 * h * h)
    return (r + t) * (1 + p**2 + q**2) - (r * p**2 + 2 * s * p * q + t * q**2)


def scherk(x, y):
    """Поверхня Шерка z = ln cos y − ln cos x — мінімальна."""
    return np.log(np.cos(y)) - np.log(np.cos(x))


def catenoid_params(radius: float, half_gap: float) -> list[float]:
    """Розв'язки c рівняння R = c·ch(h/c): катеноїди y = c·ch(x/c) між кільцями радіуса R на x = ±h.

    Два розв'язки при h/R < 0.6627…, один на межі, жодного далі (задача 1).
    """

    def eq(c):
        return c * np.cosh(half_gap / c) - radius

    cs = np.geomspace(half_gap / 50, radius, 4000)
    vals = np.array([eq(c) for c in cs])
    roots = []
    for k in np.where(np.sign(vals[:-1]) != np.sign(vals[1:]))[0]:
        roots.append(optimize.brentq(eq, cs[k], cs[k + 1]))
    return roots


def catenoid_area(c: float, half_gap: float) -> float:
    """Площа катеноїда 2π∫ y√(1 + y'²) dx = π c (2h + c·sh(2h/c))."""
    return float(np.pi * c * (2 * half_gap + c * np.sinh(2 * half_gap / c)))


CATENOID_CRITICAL = 0.6627434193491818  # max h/R, при якому катеноїд існує
