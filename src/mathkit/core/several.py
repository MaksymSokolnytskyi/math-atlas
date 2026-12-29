"""Голоморфність за кількома змінними: кратна формула Коші на остові, ряди, плюригармонічність, нарізна аналітичність;
розподіл місць, двовимірні спектри, перевірка таблиці многочлена, два регулятори."""

from __future__ import annotations

import math

import numpy as np

# ── похідні ──────────────────────────────────────────────────────────────────────────────────


def wirtinger(f, z, h: float = 1e-5):
    """Похідні ∂f/∂z_ν і ∂f/∂z̄_ν різницями."""
    z = np.asarray(z, dtype=complex)
    d, bar = [], []
    for e in np.eye(len(z)):
        fx = (f(z + h * e) - f(z - h * e)) / (2 * h)
        fy = (f(z + 1j * h * e) - f(z - 1j * h * e)) / (2 * h)
        d.append((fx - 1j * fy) / 2)
        bar.append((fx + 1j * fy) / 2)
    return np.array(d), np.array(bar)


def mixed_hessian(u, z, h: float = 1e-3) -> np.ndarray:
    """Матриця ∂²u/∂z̄_μ∂z_ν: нульова рівно для плюригармонічних функцій."""
    n = len(z)
    e = np.eye(n)
    out = np.zeros((n, n), dtype=complex)

    def second(a, b):
        return (
            u(z + h * (a + b)) - u(z + h * (a - b)) - u(z - h * (a - b)) + u(z - h * (a + b))
        ) / (4 * h * h)

    for m in range(n):
        for k in range(n):
            xx, yy = second(e[m], e[k]), second(1j * e[m], 1j * e[k])
            yx, xy = second(1j * e[m], e[k]), second(e[m], 1j * e[k])
            out[m, k] = (xx + yy + 1j * (yx - xy)) / 4
    return out


# ── остов ────────────────────────────────────────────────────────────────────────────────────


def skeleton(radii, count: int):
    """Сітка на остові полікруга з центром у нулі."""
    t = np.exp(2j * np.pi * np.arange(count) / count)
    return np.meshgrid(*(r * t for r in radii), indexing="ij")


def cauchy(f, z, radii, count: int = 64) -> complex:
    """Кратний інтеграл Коші по остову."""
    grid = skeleton(radii, count)
    weight = np.ones(grid[0].shape, dtype=complex)
    for q, w in zip(grid, z, strict=True):
        weight = weight * q / (q - w)
    return complex(np.mean(f(*grid) * weight))


def coefficients(f, radii, count: int) -> np.ndarray:
    """Коефіцієнти c_k степеневого ряду (k_ν < count) за значеннями на остові."""
    c = np.fft.fftn(f(*skeleton(radii, count))) / count ** len(radii)
    for axis, r in enumerate(radii):
        shape = [1] * len(radii)
        shape[axis] = count
        c = c / (r ** np.arange(count)).reshape(shape)
    return c


def poisson(data: np.ndarray, z) -> float:
    """Кратний інтеграл Пуассона по остову бікруга (data — значення на сітці)."""
    n = data.shape[0]
    t = np.exp(2j * np.pi * np.arange(n) / n)
    a, b = ((1 - abs(w) ** 2) / np.abs(t - w) ** 2 for w in z)
    return float((data * a[:, None] * b[None]).mean())


def quadrant_share(data: np.ndarray) -> float:
    """Частка енергії в гармоніках із різними знаками частот: 0 для крайових значень плюригармонічної функції."""
    c = np.abs(np.fft.fft2(data)) ** 2
    n = data.shape[0]
    k = np.fft.fftfreq(n, 1 / n)
    return float(c[np.multiply.outer(k, k) < 0].sum() / (c.sum() - c[0, 0]))


# ── місця ────────────────────────────────────────────────────────────────────────────────────


def district_chances(margins, swing: float = 0.0):
    """Шанси двох партій в округах: margins — перевага першої (логіт), swing — спільне зміщення в її бік."""
    m = np.asarray(margins) + swing
    third = 0.12  # шанс, що округ бере хтось третій
    p = (1 - third) / (1 + np.exp(-m))
    return p, 1 - third - p


def seats(first, second, count: int | None = None) -> np.ndarray:
    """Спільний розподіл перемог двох партій в округах із різними шансами: коефіцієнти Π(1 − p − q + p z₁ + q z₂)."""
    p, q = np.asarray(first), np.asarray(second)
    count = count or len(p) + 1

    def product(z1, z2):
        out = np.ones(z1.shape, dtype=complex)
        for a, b in zip(p, q, strict=True):
            out = out * (1 - a - b + a * z1 + b * z2)
        return out

    return coefficients(product, (1, 1), count).real


def with_swing(margins, spread: float, nodes: int = 9) -> np.ndarray:
    """Те саме, усереднене за спільним нормальним відхиленням (квадратура Гаусса — Ерміта)."""
    x, w = np.polynomial.hermite_e.hermegauss(nodes)
    return sum(
        b * seats(*district_chances(margins, spread * a))
        for a, b in zip(x, w / w.sum(), strict=True)
    )


# ── двовимірний спектр ───────────────────────────────────────────────────────────────────────


def twisted(x, y) -> np.ndarray:
    """Дійсна частина 1/((1 + ix)(1 + iy)): форма лінії, якщо виміряно лише Re."""
    return (1 - x * y) / ((1 + x**2) * (1 + y**2))


def absorption(x, y) -> np.ndarray:
    """Чиста форма 1/((1 + x²)(1 + y²))."""
    return 1 / ((1 + x**2) * (1 + y**2))


# ── таблиця многочлена ───────────────────────────────────────────────────────────────────────


def lagrange(nodes, values, at, prime: int) -> list[int]:
    """Значення многочлена, заданого в nodes, у точках at (поле залишків)."""
    out = []
    for x in at:
        total = 0
        for i, xi in enumerate(nodes):
            num = den = 1
            for j, xj in enumerate(nodes):
                if j != i:
                    num = num * (x - xj) % prime
                    den = den * (xi - xj) % prime
            total = (total + values[i] * num * pow(den, -1, prime)) % prime
        out.append(total)
    return out


def extend_square(data: np.ndarray, prime: int) -> np.ndarray:
    """Квадрат k×k → 2k×2k: рядки й стовпці — значення многочленів степеня < k."""
    k = len(data)
    nodes, more = range(k), range(k, 2 * k)
    top = np.array(
        [[*row, *lagrange(nodes, row, more, prime)] for row in data.tolist()], dtype=np.int64
    )
    low = np.array(
        [lagrange(nodes, column, more, prime) for column in top.T.tolist()], dtype=np.int64
    ).T
    return np.vstack([top, low])


def repair(known: np.ndarray) -> np.ndarray:
    """Які клітинки зрештою відновлюються, якщо рядок чи стовпець із ≥ k відомими добудовується цілком."""
    known = known.copy()
    k = len(known) // 2
    while True:
        before = known.sum()
        known[known.sum(1) >= k] = True
        known[:, known.sum(0) >= k] = True
        if known.sum() == before:
            return known


def samples_needed(hidden: float, risk: float) -> int:
    """Скільки випадкових проб виявляє приховану частку hidden з імовірністю помилки ≤ risk."""
    return math.ceil(math.log(risk) / math.log(1 - hidden))


# ── два регулятори ───────────────────────────────────────────────────────────────────────────


def response(u, v, tilt: float = 0.9) -> np.ndarray:
    """Вихід реакції, %: витягнутий косий гребінь із вершиною 92 у нулі."""
    return 92 - 8 * (u**2 + 2 * tilt * u * v + v**2)


def one_at_a_time(start, cycles: int, tilt: float = 0.9) -> np.ndarray:
    """По черзі ставимо кожен регулятор у найкраще положення за сталого другого."""
    u, v = start
    path = [(u, v)]
    for _ in range(cycles):
        u = -tilt * v
        path.append((u, v))
        v = -tilt * u
        path.append((u, v))
    return np.array(path)


def fitted_top(points, values) -> np.ndarray:
    """Вершина квадратичної поверхні, підігнаної за всіма точками разом."""
    u, v = np.asarray(points, dtype=float).T
    c = np.linalg.lstsq(
        np.stack([np.ones_like(u), u, v, u * u, u * v, v * v], axis=1), values, rcond=None
    )[0]
    return np.linalg.solve([[2 * c[3], c[4]], [c[4], 2 * c[5]]], [-c[1], -c[2]])
