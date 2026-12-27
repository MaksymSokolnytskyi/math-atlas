"""Лінійні диференціальні рівняння y' = A(x)·y + B(x) (Шварц, т. 2, гл. V §3): резольвента (17)–(20),
варіація сталих (27), рівняння порядку p (41), рівняння у варіаціях (44), монодромія."""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np

from mathkit.core.ode import rk4

MatrixFn = Callable[[float], np.ndarray]


def resolvent(a: MatrixFn, x: float, xi: float, n: int = 400) -> np.ndarray:
    """R(x, ξ): ∂R/∂x = A(x)R, R(ξ, ξ) = I (теорема 12)."""
    d = len(np.atleast_2d(a(xi)))
    return resolvent_path(a, xi, x, n)[1][-1] if x != xi else np.eye(d)


def resolvent_path(a: MatrixFn, xi: float, x: float, n: int = 400) -> tuple[np.ndarray, np.ndarray]:
    """Сітка t від ξ до x і R(t, ξ) у її вузлах."""
    d = len(np.atleast_2d(a(xi)))
    ts, y = rk4(lambda t, r: (a(t) @ r.reshape(d, d)).ravel(), xi, np.eye(d).ravel(), x, n)
    return ts, y.reshape(-1, d, d)


def companion(coeffs: Sequence[Callable[[float], float]]) -> MatrixFn:
    """(6): матриця системи для y⁽ᵖ⁾ = A₀y + A₁y' + … + A_{p−1}y⁽ᵖ⁻¹⁾."""
    p = len(coeffs)

    def a(x):
        m = np.eye(p, k=1)
        m[-1] = [c(x) for c in coeffs]
        return m

    return a


def green(coeffs: Sequence[Callable[[float], float]], x: float, xi: float, n: int = 200) -> float:
    """η_{p−1}(x, ξ): розв'язок однорідного рівняння з даними 0, …, 0, 1 у точці ξ."""
    return float(resolvent(companion(coeffs), x, xi, n)[0, -1])


def variation_of_constants(
    a: MatrixFn, b: Callable, x0: float, y0, x: float, n: int = 400
) -> np.ndarray:
    """(27) за формулою Сімпсона; R(x, ξ) = R(x, x₀)R(ξ, x₀)⁻¹ (теорема 11). n парне."""
    ts, r = resolvent_path(a, x0, x, n)
    c = np.array([np.linalg.solve(m, np.atleast_1d(b(t))) for t, m in zip(ts, r, strict=True)])
    w = np.ones(n + 1)
    w[1:-1:2], w[2:-1:2] = 4, 2
    return r[-1] @ (np.atleast_1d(y0) + (x - x0) / (3 * n) * (w @ c))


def peano_baker(a: MatrixFn, x0: float, x: float, terms: int, n: int = 400) -> np.ndarray:
    """I + ∫A + ∫A∫A + … — послідовні наближення теореми 1 для рівняння R' = AR."""
    ts = np.linspace(x0, x, n + 1)
    vals = np.array([a(t) for t in ts])
    d, h = vals.shape[1], (x - x0) / n
    term = np.broadcast_to(np.eye(d), vals.shape).copy()
    total = term.copy()
    for _ in range(terms):
        g = vals @ term
        term = np.concatenate([np.zeros((1, d, d)), np.cumsum((g[1:] + g[:-1]) * h / 2, axis=0)])
        total = total + term
    return total[-1]


def liouville(a: MatrixFn, x0: float, x: float, n: int = 400) -> float:
    """exp ∫ tr A — визначник резольвенти (формула Ліувілля — Остроградського)."""
    ts = np.linspace(x0, x, n + 1)
    v = np.array([np.trace(np.atleast_2d(a(t))) for t in ts])
    return float(np.exp(np.sum((v[1:] + v[:-1]) / 2) * (x - x0) / n))


def mathieu_trace(delta, eps, n: int = 160) -> np.ndarray:
    """Слід монодромії для y'' = −(δ + ε cos x) y за період 2π (масиви δ, ε одночасно)."""
    delta, eps = np.broadcast_arrays(np.asarray(delta, float), np.asarray(eps, float))
    z = np.zeros((2, 2, *delta.shape))
    z[0, 0] = z[1, 1] = 1
    h = 2 * np.pi / n

    def f(x, u):
        return np.stack([u[1], -(delta + eps * np.cos(x)) * u[0]])

    for k in range(n):
        x = k * h
        k1 = f(x, z)
        k2 = f(x + h / 2, z + h / 2 * k1)
        k3 = f(x + h / 2, z + h / 2 * k2)
        k4 = f(x + h, z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return z[0, 0] + z[1, 1]


def sensitivity(
    field: Callable, dy: Callable, dlam: Callable, x0: float, y0, z0, x: float, n: int = 400
):
    """(44)–(45): розв'язок f і g = ∂f/∂λ для скалярного λ; z0 = g(x₀). Повертає (сітка, f, g)."""
    y0, z0 = np.atleast_1d(y0).astype(float), np.atleast_1d(z0).astype(float)
    m = len(y0)

    def joint(t, w):
        y, g = w[:m], w[m:]
        return np.concatenate(
            [np.atleast_1d(field(t, y)), np.atleast_2d(dy(t, y)) @ g + np.atleast_1d(dlam(t, y))]
        )

    ts, w = rk4(joint, x0, np.concatenate([y0, z0]), x, n)
    return ts, w[:, :m], w[:, m:]


def adjoint_gradient(
    field: Callable, dy: Callable, dtheta: Callable, y0, end_grad: Callable, x: float, n: int = 400
):
    """Градієнт ℓ(y(x)) за θ: a' = −(∂L/∂y)ᵀa назад від a(x) = ∇ℓ, dℓ/dθ = ∫(∂L/∂θ)ᵀa.
    Розв'язок y зберігається на вдвічі дрібнішій сітці, щоб RK4 назад бачив середини кроків."""
    ts, ys = rk4(field, 0.0, y0, x, 2 * n)
    a = np.atleast_1d(end_grad(ys[-1])).astype(float)
    h = x / n
    jac = [np.atleast_2d(dy(t, y)).T for t, y in zip(ts, ys, strict=True)]
    par = [np.atleast_2d(dtheta(t, y)).T for t, y in zip(ts, ys, strict=True)]
    grad = np.zeros(par[0].shape[0])
    for k in range(2 * n, 0, -2):
        k1 = jac[k] @ a
        k2 = jac[k - 1] @ (a + h / 2 * k1)
        k3 = jac[k - 1] @ (a + h / 2 * k2)
        k4 = jac[k - 2] @ (a + h * k3)
        new = a + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        mid = (a + new) / 2 + h / 8 * (k1 - jac[k - 2] @ new)  # ермітова середина, похибка h⁴
        grad += h / 6 * (par[k] @ a + 4 * par[k - 1] @ mid + par[k - 2] @ new)
        a = new
    return grad


def rabi_probability(t, omega: float, detuning: float) -> np.ndarray:
    """Імовірність переходу дворівневої системи: Ω²/(Ω² + Δ²) · sin²(√(Ω² + Δ²) t/2)."""
    w = np.hypot(omega, detuning)
    return (omega / w) ** 2 * np.sin(w * np.asarray(t, float) / 2) ** 2
