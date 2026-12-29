"""Кернфункція Бергмана: куля, бікруг, довільна область; план досліду, відновлення функції, тепло на платі, шлях усередині многокутника."""

from __future__ import annotations

import math

import numpy as np


def ball_kernel(z, w) -> complex:
    """Кернфункція одиничної кулі в $\\mathbb C^n$."""
    n = len(z)
    return math.factorial(n) / np.pi**n / (1 - np.dot(z, np.conj(w))) ** (n + 1)


def polydisc_kernel(z, w) -> complex:
    return np.prod(1 / (np.pi * (1 - np.asarray(z) * np.conj(w)) ** 2))


def metric(kernel, z, h: float = 1e-3) -> np.ndarray:
    """Матриця $g_{\\alpha\\beta}=\\partial_\\alpha\\bar\\partial_\\beta\\ln K$ різницями."""
    z = np.asarray(z, complex)
    n = len(z)
    f = lambda v: math.log(kernel(v, v).real)  # noqa: E731
    unit = np.eye(n)

    # друга похідна вздовж вектора ω, усереднена по обертаннях: ω g ω*
    def quadratic(w):
        return (f(z + h * w) + f(z - h * w) + f(z + 1j * h * w) + f(z - 1j * h * w) - 4 * f(z)) / (
            4 * h * h
        )

    g = np.zeros((n, n), complex)
    for a in range(n):
        for b in range(n):
            u, v = unit[a], unit[b]
            g[a, b] = sum(1j**k * quadratic(u + 1j**k * v) for k in range(4)) / 4
    return g


def invariant(kernel, z) -> float:
    """$\\det g/K$ — число, що не міняється при голоморфних ізоморфізмах."""
    return float(
        np.linalg.det(metric(kernel, z)).real
        / kernel(np.asarray(z, complex), np.asarray(z, complex)).real
    )


# Довільна зіркова область на площині


class Region:
    """Область $|z|<R(\\theta)$ і ортонормальні многочлени в ній (процес Арнольді)."""

    def __init__(self, radius, degree: int = 40, around: int = 400):
        s, w = np.polynomial.legendre.leggauss(degree + 2)
        t = 2 * np.pi * np.arange(around) / around
        edge = radius(t)
        r = (s[:, None] + 1) / 2 * edge
        self.radius, self.degree = radius, degree
        z = (r * np.exp(1j * t)).ravel()
        weight = (w[:, None] / 2 * edge * r * 2 * np.pi / around).ravel()
        self.area = float(weight.sum())
        self.start = 1 / np.sqrt(self.area)
        q = [np.full(len(z), self.start, complex)]
        self.recursion = np.zeros((degree + 1, degree), complex)
        for k in range(degree):
            v = z * q[k]
            for _ in range(2):  # повторна ортогоналізація
                c = np.array([np.sum(weight * v * np.conj(p)) for p in q])
                v = v - np.tensordot(c, np.array(q), 1)
                self.recursion[: k + 1, k] += c
            self.recursion[k + 1, k] = np.sqrt(np.sum(weight * np.abs(v) ** 2))
            q.append(v / self.recursion[k + 1, k])

    def basis(self, z) -> np.ndarray:
        z = np.asarray(z, complex)
        q = [np.full(z.shape, self.start, complex)]
        for k in range(self.degree):
            v = z * q[k] - sum(self.recursion[j, k] * q[j] for j in range(k + 1))
            q.append(v / self.recursion[k + 1, k])
        return np.array(q)

    def kernel(self, z, a: complex) -> np.ndarray:
        return np.tensordot(np.conj(self.basis(a)), self.basis(z), 1)

    def riemann(self, z, a: complex, nodes: int = 40) -> np.ndarray:
        """Відображення на круг з $f(a)=0$, $f'(a)>0$: інтеграл від $\\sqrt{\\pi/K(a,a)}\\,K(z,a)$ уздовж відрізка."""
        z = np.asarray(z, complex)
        s, w = np.polynomial.legendre.leggauss(nodes)
        path = a + np.multiply.outer((s + 1) / 2, z - a)
        return (
            np.sqrt(np.pi / self.kernel(a, a).real)
            * (z - a)
            * np.tensordot(w / 2, self.kernel(path, a), 1)
        )


# План досліду


def plan(features: np.ndarray, rounds: int = 4000) -> np.ndarray:
    """Частки вимірювань у точках-кандидатах, за яких найгірша похибка прогнозу найменша."""
    m, d = features.shape
    weight = np.full(m, 1 / m)
    for _ in range(rounds):
        weight = weight * spread(features, weight, features) / d
    return weight


def spread(features: np.ndarray, weight: np.ndarray, where: np.ndarray) -> np.ndarray:
    """$K(x)=v(x)M^{-1}v(x)^T$ — дисперсія прогнозу на одне вимірювання."""
    inverse = np.linalg.inv(features.T @ (features * weight[:, None]))
    return np.einsum("ij,jk,ik->i", where, inverse, where)


# Відновлення функції з гарантією


def recover(points, values, where, bound: float) -> tuple[np.ndarray, np.ndarray]:
    """Функція найменшої норми з даними значеннями в одиничному крузі та гарантована похибка, якщо $\\|f\\|\\le$ `bound`."""
    points, values, where = (np.asarray(v, complex) for v in (points, values, where))
    kernel = lambda z, w: 1 / (np.pi * (1 - np.multiply.outer(z, np.conj(w))) ** 2)  # noqa: E731
    gram, cross = kernel(points, points), kernel(where, points)
    solution = np.linalg.solve(gram, np.column_stack([values, cross.conj().T]))
    guess = cross @ solution[:, 0]
    room = bound**2 - (values.conj() @ solution[:, 0]).real
    left = (
        1 / (np.pi * (1 - np.abs(where) ** 2) ** 2)
        - np.einsum("ij,ji->i", cross, solution[:, 1:]).real
    )
    return guess, np.sqrt(np.maximum(room, 0) * np.maximum(left, 0))


# Шлях усередині многокутника


def hessian(a: np.ndarray, b: np.ndarray, x: np.ndarray) -> np.ndarray:
    """Метрика бар'єра $-\\sum\\ln(b-Ax)$ у точці $x$."""
    s = 1 / (b - a @ x)
    return a.T @ (a * s[:, None] ** 2)


def interior(a, b, cost, x, growth: float = 3.0, precision: float = 1e-6) -> np.ndarray:
    """Метод внутрішньої точки для $\\min\\,cx$, $Ax\\le b$: послідовність точок."""
    a, b, cost, x = (np.asarray(v, float) for v in (a, b, cost, x))
    path, t = [x], 1.0
    while len(b) / t > precision:
        t *= growth
        for _ in range(50):
            gradient = t * cost + a.T @ (1 / (b - a @ x))
            step = -np.linalg.solve(hessian(a, b, x), gradient)
            size = np.sqrt(-gradient @ step)
            x = x + step / (1 + size)
            path.append(x)
            if size < 0.3:
                break
    return np.array(path)
