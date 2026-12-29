"""Оболонки голоморфності: труби, найменша супергармонічна мажоранта, точки як мультиплікативні функціонали.

Застосування: спадання сигналу в ґратці, оптимальна зупинка, поза камери за трьома мітками,
що розрізняє графова нейромережа.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations_with_replacement

import numpy as np

# ── ґратка з утратами ───────────────────────────────────────────────────────────────────────


def visits(loss: float, size: int = 512) -> np.ndarray:
    """Середня кількість появ блукача в кожному вузлі; loss — імовірність зникнути на кожному кроці."""
    t = 2 * np.pi * np.arange(size) / size
    a, b = np.meshgrid(t, t, indexing="ij")
    return np.fft.ifft2(1 / (1 - (1 - loss) * (np.cos(a) + np.cos(b)) / 2)).real


def rate(direction, loss: float, points: int = 20001) -> float:
    """max x·n на опуклій множині ch x₁ + ch x₂ ≤ 2/(1 − loss): швидкість спадання в напрямі n."""
    c = 2 / (1 - loss)
    x = np.linspace(-np.arccosh(c - 1), np.arccosh(c - 1), points)
    y = np.arccosh(np.maximum(c - np.cosh(x), 1))
    return float(np.max(direction[0] * x + abs(direction[1]) * y))


def amoeba(loss: float, x, angles: int = 721):
    """Для кожного x = ln|z| — межі ln|w| ≥ 0 на кривій ½(z + 1/z) + ½(w + 1/w) = 2/(1 − loss)."""
    z = np.exp(np.asarray(x)[:, None] + 1j * np.linspace(0, 2 * np.pi, angles))
    half = 2 / (1 - loss) - (z + 1 / z) / 2
    y = np.abs(np.arccosh(half).real)
    return y.min(axis=1), y.max(axis=1)


# ── найменша супергармонічна мажоранта ──────────────────────────────────────────────────────


def majorant(reward: np.ndarray, sweeps: int = 20000, tol: float = 1e-10) -> np.ndarray:
    """Найменша V ≥ reward, що не менша за середнє чотирьох сусідів; на краю V = reward."""
    v = reward.astype(float).copy()
    parity = np.add.outer(*map(np.arange, v.shape)) % 2
    inner = np.zeros(v.shape, dtype=bool)
    inner[1:-1, 1:-1] = True
    omega = 2 / (1 + np.sin(np.pi / (max(v.shape) - 1)))
    for _ in range(sweeps):
        old = v.copy()
        for color in (0, 1):
            mean = np.zeros_like(v)
            mean[1:-1, 1:-1] = (v[2:, 1:-1] + v[:-2, 1:-1] + v[1:-1, 2:] + v[1:-1, :-2]) / 4
            mask = inner & (parity == color)
            v[mask] = np.maximum(reward[mask], v[mask] + omega * (mean[mask] - v[mask]))
        if np.abs(v - old).max() < tol:
            break
    return v


def two_hills(size: int = 41) -> np.ndarray:
    """Виграш на дошці: висока вузька гора й нижча широка."""
    t = np.linspace(-1, 1, size)
    x, y = np.meshgrid(t, t, indexing="ij")
    high = np.exp(-((x + 0.45) ** 2 + (y + 0.3) ** 2) / 0.02)
    low = 0.55 * np.exp(-((x - 0.45) ** 2 + (y - 0.35) ** 2) / 0.08)
    out = np.maximum(high, low)
    out[[0, -1]] = out[:, [0, -1]] = 0
    return out


def play(reward, stop, start, rng, games: int) -> float:
    """Середній виграш, якщо зупинятися лише в клітинках stop."""
    p = np.tile(start, (games, 1))
    steps = np.array([[1, 0], [-1, 0], [0, 1], [0, -1]])
    alive = np.ones(games, dtype=bool)
    while alive.any():
        alive &= ~stop[p[:, 0], p[:, 1]]
        p[alive] += steps[rng.integers(4, size=alive.sum())]
    return float(reward[p[:, 0], p[:, 1]].mean())


# ── точки як функціонали ────────────────────────────────────────────────────────────────────


def exponents(variables: int, degree: int) -> list[tuple[int, ...]]:
    """Одночлени степеня ≤ degree, за зростанням степеня."""
    out = []
    for d in range(degree + 1):
        for c in combinations_with_replacement(range(variables), d):
            out.append(tuple(c.count(i) for i in range(variables)))
    return out


def common_zeros(system: list[dict], degree: int, rng) -> np.ndarray:
    """Спільні нулі многочленів: мультиплікативні серед функціоналів, що нищать ідеал."""
    n = len(next(iter(system[0])))
    index = {e: i for i, e in enumerate(exponents(n, degree))}
    rows = []
    for p in system:
        d = max(map(sum, p))
        for shift in exponents(n, degree - d):
            row = np.zeros(len(index))
            for e, c in p.items():
                row[index[tuple(np.add(e, shift))]] = c
            rows.append(row / np.linalg.norm(row))
    _, s, vt = np.linalg.svd(np.array(rows))
    rank = int((s > 1e-9 * s[0]).sum())
    kernel = vt[rank:].T  # стовпці — функціонали на многочленах степеня ≤ degree
    low = exponents(n, degree - 1)
    mix = rng.normal(size=n)
    shifted = sum(
        m * kernel[[index[tuple(np.add(e, u))] for e in low]]
        for m, u in zip(mix, np.eye(n, dtype=int), strict=True)
    )
    vectors = np.linalg.eig(np.linalg.pinv(kernel[: len(low)]) @ shifted)[1]
    values = kernel @ vectors
    return (values[1 : n + 1] / values[0]).T


def camera_system(sides, cosines) -> list[dict]:
    """s_i² + s_j² − 2 s_i s_j cos γ_ij = d_ij² для трьох міток."""
    out = []
    for (i, j), d, c in zip(((0, 1), (0, 2), (1, 2)), sides, cosines, strict=True):
        e = np.eye(3, dtype=int)
        out.append(
            {
                tuple(2 * e[i]): 1.0,
                tuple(2 * e[j]): 1.0,
                tuple(e[i] + e[j]): -2 * c,
                (0, 0, 0): -(d**2),
            }
        )
    return out


def view(camera, marks):
    """Відстані до міток і косинуси кутів між напрямами на них."""
    v = np.asarray(marks) - camera
    s = np.linalg.norm(v, axis=1)
    u = v / s[:, None]
    return s, np.array([u[0] @ u[1], u[0] @ u[2], u[1] @ u[2]])


def locate(distances, marks) -> np.ndarray:
    """Точка над площиною z = 0 за відстанями до трьох міток у ній."""
    m = np.asarray(marks)[:, :2]
    rhs = (distances[0] ** 2 - distances[1:] ** 2 + (m[1:] ** 2).sum(1) - (m[0] ** 2).sum()) / 2
    xy = np.linalg.solve(m[1:] - m[0], rhs)
    return np.array([*xy, np.sqrt(max(distances[0] ** 2 - ((xy - m[0]) ** 2).sum(), 0))])


# ── що бачить графова мережа ────────────────────────────────────────────────────────────────


def adjacency(edges, size: int = 10) -> np.ndarray:
    a = np.zeros((size, size), dtype=int)
    for i, j in edges:
        a[i, j] = a[j, i] = 1
    return a


DECALIN = [(i, (i + 1) % 10) for i in range(10)] + [(0, 5)]
BICYCLOPENTYL = (
    [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 1) % 5) for i in range(5)] + [(0, 5)]
)


def refine(a, start=None, rounds: int | None = None) -> list:
    """Уточнення кольорів: новий колір — старий разом із набором кольорів сусідів."""
    color = [0] * len(a) if start is None else list(start)
    for _ in range(len(a) if rounds is None else rounds):
        color = [
            (color[i], tuple(sorted(color[j] for j in np.flatnonzero(a[i])))) for i in range(len(a))
        ]
        names = {c: k for k, c in enumerate(sorted(set(color), key=repr))}
        color = [names[c] for c in color] if rounds is None else color
    return color


def message_passing(a, rng, layers: int = 4, width: int = 8) -> np.ndarray:
    """Випадкова мережа з передаванням повідомлень; вихід — сума по вершинах."""
    x = np.ones((len(a), width))
    for _ in range(layers):
        x = np.tanh(
            x @ rng.normal(size=(width, width)) + a @ x @ rng.normal(size=(width, width)) / 3
        )
    return x.sum(axis=0)


def closed_walks(a, length: int) -> np.ndarray:
    return np.diag(np.linalg.matrix_power(a, length))


def histogram(colors) -> Counter:
    return Counter(colors)
