"""n-площа параметричного многовиду й поверхневі інтеграли (Шварц, гл. IV §10, с. 760–777).

Густина площі D(u) = √det(∂Ψ/∂uᵢ | ∂Ψ/∂uⱼ) (29), площа ∫D du (30) та інтеграл ∫f dS (38);
величини A, B, C (34) та E, F, G (35) для поверхонь у ℝ³; карти сфери (39), тора, графіка;
тілесний кут (42)–(48) двома способами — за означенням (площа центральної проєкції) і за формулою
∫cos θ/r^{N−1} dS; коплоща (теорема 108): ∫f dx = ∫dw ∫_{h=w} f/‖grad h‖ dS для h у ℝ²;
радіальні інтеграли S_N ∫f(t)t^{N−1}dt (58). «Чобіт» Шварца — чому площу не можна означити
через вписані многогранники."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np
from scipy import integrate

from mathkit.core.change_of_variables import n_area, sphere_area
from mathkit.core.derivatives import jacobian

Chart = Callable[[np.ndarray], np.ndarray]
Box = list[tuple[float, float]]

# ── Густина площі й інтеграл по параметричному многовиду ────────────────────────────────────


def area_density(psi: Chart, u, h: float = 1e-5) -> float:
    """D(u) (29): n-площа паралелепіпеда на векторах ∂Ψ/∂uᵢ(u)."""
    return n_area(np.asarray(jacobian(psi, np.asarray(u, float), h)).T)


def _gauss(box: Box, order: int, panels: int) -> tuple[np.ndarray, np.ndarray]:
    """Вузли й ваги складеної квадратури Ґаусса — Лежандра на паралелепіпеді."""
    x, w = np.polynomial.legendre.leggauss(order)
    nodes, weights = [], []
    for a, b in box:
        edges = np.linspace(a, b, panels + 1)
        half = np.diff(edges)[:, None] / 2
        nodes.append((edges[:-1, None] + half * (1 + x)).ravel())
        weights.append((half * w).ravel())
    pts = np.stack([g.ravel() for g in np.meshgrid(*nodes, indexing="ij")], axis=1)
    ws = np.prod(np.stack([g.ravel() for g in np.meshgrid(*weights, indexing="ij")]), axis=0)
    return pts, ws


def surface_integral(
    f: Callable[[np.ndarray], float], psi: Chart, box: Box, order: int = 8, panels: int = 3
) -> float:
    """∫f dS = ∫f(Ψ(u)) D(u) du (38)."""
    pts, ws = _gauss(box, order, panels)
    return float(sum(w * f(psi(u)) * area_density(psi, u) for u, w in zip(pts, ws, strict=True)))


def surface_area(psi: Chart, box: Box, order: int = 8, panels: int = 3) -> float:
    """n-площа параметричного многовиду (30)."""
    return surface_integral(lambda _x: 1.0, psi, box, order, panels)


def normal_components(psi: Chart, u) -> np.ndarray:
    """(A, B, C) (34) — векторний добуток ∂Ψ/∂u × ∂Ψ/∂v."""
    J = np.asarray(jacobian(psi, np.asarray(u, float), 1e-5))
    return np.cross(J[:, 0], J[:, 1])


def first_form(psi: Chart, u) -> tuple[float, float, float]:
    """(E, F, G) (35) — коефіцієнти першої квадратичної форми."""
    J = np.asarray(jacobian(psi, np.asarray(u, float), 1e-5))
    return float(J[:, 0] @ J[:, 0]), float(J[:, 0] @ J[:, 1]), float(J[:, 1] @ J[:, 1])


# ── Карти ──────────────────────────────────────────────────────────────────────────────────


def sphere_chart(R: float = 1.0) -> Chart:
    """Сфера радіуса R у координатах (θ, φ) (39)."""

    def psi(u):
        th, ph = u
        return R * np.array(
            [math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)]
        )

    return psi


def torus_chart(R: float, r: float) -> Chart:
    """Тор: коло радіуса r, що обертається навколо осі z на відстані R > r."""

    def psi(u):
        a, b = u
        rho = R + r * math.cos(b)
        return np.array([rho * math.cos(a), rho * math.sin(a), r * math.sin(b)])

    return psi


def graph_chart(g: Callable[[np.ndarray], float]) -> Chart:
    """Графік z = g(x, y)."""
    return lambda u: np.array([u[0], u[1], g(u)])


# ── Тілесний кут ───────────────────────────────────────────────────────────────────────────


def solid_angle(psi: Chart, box: Box, center, order: int = 8, panels: int = 3) -> float:
    """∫cos θ/r^{N−1} dS (48) для гіперповерхні в ℝ³; θ — гострий кут між OM і нормаллю."""
    c = np.asarray(center, float)
    pts, ws = _gauss(box, order, panels)
    total = 0.0
    for u, w in zip(pts, ws, strict=True):
        m = psi(u) - c
        # cos θ · D(u) = |(OM/r | ∂Ψ/∂u × ∂Ψ/∂v)|
        total += w * abs(float(m @ normal_components(psi, u))) / float(np.linalg.norm(m)) ** 3
    return total


def solid_angle_by_projection(
    psi: Chart, box: Box, center, order: int = 8, panels: int = 3
) -> float:
    """Означення: площа параметричного многовиду ξ∘Ψ, ξ — проєкція на одиничну сферу."""
    c = np.asarray(center, float)

    def projected(u):
        m = psi(u) - c
        return m / np.linalg.norm(m)

    return surface_area(projected, box, order, panels)


def central_projection_derivative(m) -> np.ndarray:
    """ξ'(M) = (I − n nᵀ)/r для ξ(M) = M/‖M‖: проєкція на OM^⊥ і гомотетія 1/r (44)."""
    m = np.asarray(m, float)
    r = float(np.linalg.norm(m))
    return (np.eye(len(m)) - np.outer(m, m) / r**2) / r


# ── Коплоща й радіальні інтеграли ───────────────────────────────────────────────────────────


def coarea_inner(
    f: Callable[[np.ndarray], float],
    grad_h: Callable[[np.ndarray], np.ndarray],
    curve: Chart,
    interval: tuple[float, float],
) -> float:
    """∫_{Σ_w} f/‖grad h‖ dS, де Σ_w — крива {h = w} у ℝ² з параметризацією curve."""

    def g(t):
        x = curve(np.array([t]))
        return f(x) / float(np.linalg.norm(grad_h(x))) * area_density(curve, [t])

    return integrate.quad(g, *interval, limit=200)[0]


def radial_integral(f: Callable[[float], float], N: int, upper: float = math.inf) -> float:
    """∫_{r<upper} f(r) dx = S_N ∫₀^upper f(t) t^{N−1} dt (58)."""
    return sphere_area(N) * integrate.quad(lambda t: f(t) * t ** (N - 1), 0, upper, limit=200)[0]


# ── «Чобіт» Шварца ─────────────────────────────────────────────────────────────────────────


def lantern_triangles(m: int, n: int, R: float = 1.0, H: float = 1.0) -> np.ndarray:
    """Вписаний у циліндр многогранник: m поясів, n вершин на колі, сусідні пояси зсунуті на π/n."""

    def p(i, j):
        a = 2 * math.pi * (j + 0.5 * (i % 2)) / n
        return [R * math.cos(a), R * math.sin(a), H * i / m]

    tris = []
    for i in range(m):
        s = i % 2
        for j in range(n):
            tris.append([p(i, j), p(i, j + 1), p(i + 1, j + s)])
            tris.append([p(i + 1, j + s), p(i + 1, j + s - 1), p(i, j)])
    return np.array(tris)


def lantern_area(m: int, n: int, R: float = 1.0, H: float = 1.0) -> float:
    """Площа «чобота»: 2mn · R sin(π/n) · √((H/m)² + R²(1 − cos(π/n))²)."""
    a = math.pi / n
    return 2 * m * n * R * math.sin(a) * math.hypot(H / m, R * (1 - math.cos(a)))
