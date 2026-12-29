"""Комплексні многовиди й форми: карти, гладкі шапочки, бістепінь, голоморфні форми та їхні періоди.

Застосування: мінімальні поверхні за Вейєрштрассом, рівні в потенціальній ямі, склеювання
місцевих моделей, корені випадкових многочленів.
"""

from __future__ import annotations

import numpy as np

# ── шапочки й розбиття одиниці ──────────────────────────────────────────────────────────────


def cap(x, r: float, big: float, nodes: int = 4001) -> np.ndarray:
    """Гладка функція: 1 при |x| ≤ r, 0 при |x| ≥ big (лема п. 11)."""
    s = np.linspace(0, 1, nodes)
    g = np.zeros(nodes)
    g[1:-1] = np.exp(-1 / s[1:-1] - 1 / (1 - s[1:-1]))
    fall = np.cumsum(g[::-1])[::-1]
    fall = fall / fall[0]
    return np.interp((np.abs(x) - r) / (big - r), s, fall, left=1.0, right=0.0)


def partition(x, centres, inner: float, outer: float) -> np.ndarray:
    """Розбиття одиниці для відрізків радіуса outer: рядок — функція e_i."""
    bumps = np.array([cap(np.asarray(x) - c, inner, outer) for c in centres])
    return bumps / bumps.sum(axis=0)


# ── бістепінь ───────────────────────────────────────────────────────────────────────────────


def split_types(a: float | complex, b: float | complex) -> tuple[complex, complex]:
    """Форма a·dx + b·dy як p·dz + q·dz̄."""
    return (a - 1j * b) / 2, (a + 1j * b) / 2


def real_jacobian(m) -> np.ndarray:
    """Дійсна матриця 2n×2n комплексно-лінійного відображення."""
    m = np.asarray(m)
    return np.block([[m.real, -m.imag], [m.imag, m.real]])


# ── мінімальні поверхні ─────────────────────────────────────────────────────────────────────


def film(z, angle: float = 0.0) -> np.ndarray:
    """X = Re e^{−iα}∫φ для φ = (sh ζ, −i·ch ζ, 1)dζ: при α = 0 катеноїд, при α = π/2 гелікоїд."""
    z = np.asarray(z)
    turn = np.exp(-1j * angle)
    return np.real(np.array([turn * np.cosh(z), -1j * turn * np.sinh(z), turn * z]))


def first_form(surface, u: float, v: float, h: float = 1e-5) -> np.ndarray:
    """Метрика E, F, G поверхні (u, v) ↦ R³."""
    a = (surface(u + h, v) - surface(u - h, v)) / (2 * h)
    b = (surface(u, v + h) - surface(u, v - h)) / (2 * h)
    return np.array([a @ a, a @ b, b @ b])


def mean_curvature(surface, u: float, v: float, h: float = 1e-3) -> float:
    a = (surface(u + h, v) - surface(u - h, v)) / (2 * h)
    b = (surface(u, v + h) - surface(u, v - h)) / (2 * h)
    n = np.cross(a, b)
    n = n / np.linalg.norm(n)
    c = surface(u, v)
    uu = (surface(u + h, v) - 2 * c + surface(u - h, v)) / h**2 @ n
    vv = (surface(u, v + h) - 2 * c + surface(u, v - h)) / h**2 @ n
    uv = (
        (
            surface(u + h, v + h)
            - surface(u + h, v - h)
            - surface(u - h, v + h)
            + surface(u - h, v - h)
        )
        / (4 * h * h)
        @ n
    )
    e, f, g = a @ a, a @ b, b @ b
    return float((e * vv - 2 * f * uv + g * uu) / (2 * (e * g - f * f)))


# ── рівняння Ріккаті у двох картах ──────────────────────────────────────────────────────────


def well(x, depth: float) -> np.ndarray:
    """Потенціальна яма −λ(λ+1)/ch²x; рівні −(λ − n)², n < λ."""
    return -depth * (depth + 1) / np.cosh(x) ** 2


def log_derivative(potential, energy: float, span: float = 9.0, steps: int = 6000):
    """y = ψ'/ψ для −ψ'' + Vψ = Eψ: y' = V − E − y², а біля нескінченності w = 1/y, w' = 1 − (V − E)w².

    Повертає x, пари (карта, значення) і кількість проходів через нескінченність.
    """
    h = 2 * span / steps
    x = np.linspace(-span, span, steps + 1)
    value, far = np.sqrt(potential(-span) - energy), False
    if value > 1:
        value, far = 1 / value, True
    charts, values, passes = [far], [value], 0

    def slope(t, q, far):
        k = potential(t) - energy
        return 1 - k * q * q if far else k - q * q

    for t in x[:-1]:
        a = slope(t, value, far)
        b = slope(t + h / 2, value + h / 2 * a, far)
        c = slope(t + h / 2, value + h / 2 * b, far)
        d = slope(t + h, value + h * c, far)
        new = value + h / 6 * (a + 2 * b + 2 * c + d)
        passes += far and value < 0 <= new  # y пішов у −∞ і повернувся з +∞
        value = new
        if abs(value) > 1:
            value, far = 1 / value, not far
        charts.append(far)
        values.append(value)
    return x, np.array(charts), np.array(values), passes


def level(potential, number: int, low: float, high: float, steps: int = 40) -> float:
    """Рівень із даним номером (від 0): ділення навпіл за кількістю рівнів нижче E."""
    for _ in range(steps):
        mid = (low + high) / 2
        if log_derivative(potential, mid, steps=3000)[3] > number:
            high = mid
        else:
            low = mid
    return (low + high) / 2


# ── склеювання місцевих моделей ─────────────────────────────────────────────────────────────


def local_fits(f, centres, radius: float, degree: int, samples: int = 40):
    """Многочлен найменших квадратів на кожному відрізку [c − radius, c + radius]."""
    s = np.cos(np.pi * (np.arange(samples) + 0.5) / samples)
    return [
        np.polynomial.chebyshev.Chebyshev.fit(
            c + radius * s, f(c + radius * s), degree, domain=(c - radius, c + radius)
        )
        for c in centres
    ]


def glue(x, fits, centres, inner: float, outer: float) -> np.ndarray:
    """Σ e_i·u_i."""
    e = partition(x, centres, inner, outer)
    return sum(w * np.where(w > 0, p(x), 0.0) for w, p in zip(e, fits, strict=True))


def front(x) -> np.ndarray:
    """Профіль із різким фронтом біля 0.37 і плавним фоном."""
    return np.tanh((np.asarray(x) - 0.37) / 0.008) + 0.3 * np.sin(20 * np.asarray(x))


# ── корені випадкового многочлена ───────────────────────────────────────────────────────────


def expected_inside(weights, r) -> np.ndarray:
    """Середня кількість коренів Σ a_k √w_k z^k у крузі |z| < r: r²·K′(r²)/K(r²), K(s) = Σ w_k s^k."""
    r = np.atleast_1d(np.asarray(r, dtype=float))
    k = np.arange(len(weights))
    logs = np.log(weights) + 2 * k * np.log(r)[:, None]
    p = np.exp(logs - logs.max(axis=1, keepdims=True))
    return (k * p).sum(axis=1) / p.sum(axis=1)


def random_roots(weights, rng, count: int) -> np.ndarray:
    n = len(weights)
    out = []
    for _ in range(count):
        a = (rng.normal(size=n) + 1j * rng.normal(size=n)) * np.sqrt(weights)
        out.append(np.roots(a[::-1]))
    return np.concatenate(out)


def to_sphere(z) -> np.ndarray:
    s = np.abs(z) ** 2
    return np.array([2 * np.real(z), 2 * np.imag(z), s - 1]) / (1 + s)
