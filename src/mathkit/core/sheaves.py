"""Когомології покриттів і пучків: оператор $\\delta$, дірки, розгортка фази, неможливі фігури, ейлерів інтеграл."""

from __future__ import annotations

from itertools import combinations, pairwise

import numpy as np

TURN = 2 * np.pi


def coboundary(lower, upper) -> np.ndarray:
    """Матриця $\\delta$: коланцюги на симплексах `lower` → на `upper` (симплекси — зростаючі кортежі)."""
    index = {s: k for k, s in enumerate(lower)}
    d = np.zeros((len(upper), len(lower)))
    for row, s in enumerate(upper):
        for v in range(len(s)):
            d[row, index[s[:v] + s[v + 1 :]]] = (-1) ** v
    return d


def cliques(n: int, linked) -> tuple[list, list, list]:
    """Вершини, ребра й трикутники графа: усе, що можна дізнатися, знаючи лише сусідів."""
    edges = [e for e in combinations(range(n), 2) if linked(*e)]
    near = set(edges)
    triangles = [
        (a, b, c) for a, b in edges for c in range(b + 1, n) if (a, c) in near and (b, c) in near
    ]
    return [(k,) for k in range(n)], edges, triangles


def betti(vertices, edges, triangles) -> tuple[int, int]:
    """$\\dim H^0$ і $\\dim H^1$ з дійсними коефіцієнтами."""
    r0 = np.linalg.matrix_rank(coboundary(vertices, edges)) if edges else 0
    r1 = np.linalg.matrix_rank(coboundary(edges, triangles)) if triangles else 0
    return len(vertices) - r0, len(edges) - r0 - r1


def harmonic(vertices, edges, triangles) -> np.ndarray:
    """Базис коциклів, ортогональних до кограниць: по одному на кожну дірку."""
    d0, d1 = coboundary(vertices, edges), coboundary(edges, triangles)
    values, vectors = np.linalg.eigh(d0 @ d0.T + d1.T @ d1)
    return vectors[:, values < 1e-8].T


# Розгортка фази: послідовність 0 → ℤ → ℝ → коло → 0


def wrap(x):
    """Кут за модулем $2\\pi$ у $[-\\pi,\\pi)$."""
    return (np.asarray(x) + np.pi) % TURN - np.pi


def steps(phase: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Найкоротші різниці фаз між сусідніми пікселями (уздовж рядків і стовпців)."""
    return wrap(np.diff(phase, axis=0)), wrap(np.diff(phase, axis=1))


def residues(phase: np.ndarray) -> np.ndarray:
    """Цілий 2-коцикл: сума кроків навколо кожної клітинки, поділена на $2\\pi$."""
    a, b = steps(phase)
    return np.rint((a[:, :-1] + b[1:, :] - a[:, 1:] - b[:-1, :]) / TURN).astype(int)


def corrections(residue: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Цілі $k$ на ребрах з $\\delta k=-$`residue` і найменшою сумою $|k|$: задача про потік, її розв'язки самі цілі."""
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix, hstack

    m, n = residue.shape
    a, b = (
        np.arange(m * (n + 1)).reshape(m, n + 1),
        np.arange((m + 1) * n).reshape(m + 1, n) + m * (n + 1),
    )
    columns = np.concatenate([a[:, :-1].ravel(), b[1:].ravel(), a[:, 1:].ravel(), b[:-1].ravel()])
    signs = np.repeat([1.0, 1.0, -1.0, -1.0], m * n)
    size = a.size + b.size
    d = coo_matrix((signs, (np.tile(np.arange(m * n), 4), columns)), shape=(m * n, size)).tocsr()
    found = linprog(
        np.ones(2 * size), A_eq=hstack([d, -d]).tocsr(), b_eq=-residue.ravel(), method="highs-ds"
    )
    k = np.rint(found.x[:size] - found.x[size:]).astype(int)
    return k[: a.size].reshape(a.shape), k[a.size :].reshape(b.shape)


def integrate(a: np.ndarray, b: np.ndarray, start: float = 0.0) -> np.ndarray:
    """Функція за своїми різницями: спершу вниз першим стовпцем, далі рядками."""
    first = start + np.concatenate([[0.0], np.cumsum(a[:, 0])])
    return first[:, None] + np.concatenate(
        [np.zeros((len(first), 1)), np.cumsum(b, axis=1)], axis=1
    )


def unwrap(phase: np.ndarray) -> np.ndarray:
    a, b = steps(phase)
    p, q = corrections(residues(phase))
    return integrate(a + TURN * p, b + TURN * q, phase[0, 0])


# Неможливий трикутник


def bars(n: int = 5) -> np.ndarray:
    """Кубики трьох взаємно перпендикулярних брусів; кінець не зустрічається з початком."""
    e = np.eye(3, dtype=int)
    corners = [0 * e[0], n * e[0], n * (e[0] + e[1])]
    return np.array([c + k * e[i] for i, c in enumerate(corners) for k in range(n)])


def gap(points: np.ndarray, view: np.ndarray) -> tuple[float, float]:
    """Відстань між кінцями ланцюга на рисунку та вздовж променя зору."""
    view = np.asarray(view, float) / np.linalg.norm(view)
    d = points[-1] - points[0]
    along = float(d @ view)
    return float(np.linalg.norm(d - along * view)), along


def depth_cocycle(corners: np.ndarray, view) -> np.ndarray:
    """Глибина, яку додає кожен брус замкненої ламаної; сума нульова тоді й лише тоді, коли ланцюг справді замкнено."""
    view = np.asarray(view, float) / np.linalg.norm(view)
    return np.array([(q - p) @ view for p, q in pairwise(corners)])


# Підрахунок без повторів


def cell_counts(members: np.ndarray) -> tuple[np.ndarray, ...]:
    """Скільки цілей чують вузол, пара сусідніх вузлів (двох напрямів) і квадрат. `members` — (ціль, рядок, стовпець)."""
    m = members.astype(bool)
    return (
        m.sum(0),
        (m[:, 1:] & m[:, :-1]).sum(0),
        (m[:, :, 1:] & m[:, :, :-1]).sum(0),
        (m[:, 1:, 1:] & m[:, 1:, :-1] & m[:, :-1, 1:] & m[:, :-1, :-1]).sum(0),
    )


def distinct(nodes, down, right, squares) -> int:
    """Вузли − ребра + квадрати: кожна ціль зі слідом без дірок дає рівно одиницю."""
    return int(np.sum(nodes) - np.sum(down) - np.sum(right) + np.sum(squares))


def from_nodes(nodes: np.ndarray) -> tuple[np.ndarray, ...]:
    """Груба заміна: спільних — не більше за найменше з чисел у вузлах."""
    down, right = np.minimum(nodes[1:], nodes[:-1]), np.minimum(nodes[:, 1:], nodes[:, :-1])
    return nodes, down, right, np.minimum(down[:, 1:], down[:, :-1])


# Дані для задач


def quake(n=64, seed=0):
    """Зсув ґрунту з розломом, озеро (сама луна води — шум) і згорнута фаза радара."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:n, 0:n] / (n - 1) * 2 - 1
    c, s = np.cos(0.45), np.sin(0.45)
    u, v = (x + 0.12) * c + (y + 0.1) * s, -(x + 0.12) * s + (y + 0.1) * c
    height = (
        6 * np.sign(v) * np.sqrt(np.clip(1 - (u / 0.42) ** 2, 0, None)) * np.exp(-np.abs(v) / 0.4)
        + 3 * x
        + 2 * y
    )
    lake = np.hypot((x - 0.62) / 0.24, (y + 0.55) / 0.2) < 1
    noise = np.where(
        lake, rng.uniform(-np.pi, np.pi, height.shape), rng.normal(0, 0.25, height.shape)
    )
    return height, lake, wrap(height + noise)


def network(broken: bool, seed=0):
    rng = np.random.default_rng(seed)
    p = np.array([(i, j) for i in range(9) for j in range(6)], float) + rng.uniform(
        -0.22, 0.22, (54, 2)
    )
    if broken:
        p = p[np.hypot(p[:, 0] - 5.5, p[:, 1] - 2.5) >= 1.6]
    return p, cliques(len(p), lambda a, b: np.hypot(*(p[a] - p[b])) < 1.75)


def crowd(rng, people=16, shape=(9, 14)):
    """Кола чутності телефонів і вузли, які їх чують."""
    y, x = np.mgrid[0 : shape[0], 0 : shape[1]]
    centre = rng.uniform((1.5, 1.5), (shape[1] - 2.5, shape[0] - 2.5), (people, 2))
    radius = rng.uniform(1.1, 2.4, people)
    return (
        centre,
        radius,
        np.array([np.hypot(x - p, y - q) < r for (p, q), r in zip(centre, radius, strict=True)]),
    )
