"""Зв'язність (Шварц, гл. II §9): зв'язні скінченні топології, бісекція з теореми про проміжні
значення, компоненти ε-зв'язності (single linkage), антиподальні точки на колі, перетин межі
вздовж шляху."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np
from scipy.sparse.csgraph import connected_components, minimum_spanning_tree
from scipy.spatial.distance import pdist, squareform

from mathkit.core.topologies import Topology, all_topologies

# ── скінченні топології ─────────────────────────────────────────────────────────


def is_connected(t: Topology, n: int) -> bool:
    """Зв'язний ⇔ немає відкрито-замкнених множин, крім ∅ і E."""
    full = frozenset(range(n))
    return all(not (u and u != full and (full - u) in t) for u in t)


def count_connected_topologies(n: int) -> int:
    return sum(is_connected(t, n) for t in all_topologies(n))


# ── теорема про проміжні значення ─────────────────────────────────────────────


def ivt_bisection(
    f: Callable[[float], float], a: float, b: float, y: float, tol: float
) -> tuple[float, int]:
    """Точка c ∈ [a, b] з f(c) = y (з точністю tol по x), якщо y між f(a) і f(b). Повертає (c, кроки)."""
    fa = f(a) - y
    if fa == 0:
        return a, 0
    steps = 0
    while b - a > tol:
        c = (a + b) / 2
        fc = f(c) - y
        if fc == 0:
            return c, steps
        if (fc > 0) == (fa > 0):
            a, fa = c, fc
        else:
            b = c
        steps += 1
    return (a + b) / 2, steps


def bisection_steps(length: float, tol: float) -> int:
    return math.ceil(math.log2(length / tol))


def antipodal_point(f: Callable[[float], float], tol: float = 1e-12) -> float:
    """θ ∈ [0, π] з f(θ) = f(θ + π) для неперервної 2π-періодичної f: g(θ) = f(θ) − f(θ + π)
    змінює знак на [0, π], бо g(π) = −g(0)."""
    g = lambda t: f(t) - f(t + math.pi)  # noqa: E731
    if g(0.0) == 0:
        return 0.0
    return ivt_bisection(g, 0.0, math.pi, 0.0, tol)[0]


# ── ε-зв'язність ───────────────────────────────────────────────────────────────


def eps_components(pts: np.ndarray, eps: float) -> tuple[int, np.ndarray]:
    """Компоненти графа «відстань ≤ ε» (ε-ланцюги): кількість і мітки."""
    d = squareform(pdist(pts))
    return connected_components(d <= eps, directed=False)


def merge_scales(pts: np.ndarray) -> np.ndarray:
    """Масштаби ε, на яких зливаються компоненти (ребра мінімального кістякового дерева, за зростанням) —
    це 0-вимірні «бари» персистентної гомології."""
    mst = minimum_spanning_tree(squareform(pdist(pts)))
    return np.sort(mst.data)


def two_circles(n: int, r1: float = 1.0, r2: float = 2.0) -> np.ndarray:
    t = 2 * np.pi * np.arange(n) / n
    return np.r_[np.c_[r1 * np.cos(t), r1 * np.sin(t)], np.c_[r2 * np.cos(t), r2 * np.sin(t)]]


def chord(r: float, n: int) -> float:
    """Хорда між сусідніми з n рівномірних точок кола радіуса r."""
    return 2 * r * math.sin(math.pi / n)


# ── шлях і межа ────────────────────────────────────────────────────────────────


def boundary_crossing(
    path: Callable[[float], np.ndarray],
    inside: Callable[[np.ndarray], bool],
    t0: float,
    t1: float,
    tol: float = 1e-12,
) -> float:
    """Теорема 36 конструктивно: path(t0) всередині, path(t1) ззовні — бісекцією знаходимо t*, де шлях
    перетинає межу (inside змінює значення)."""
    if not inside(path(t0)) or inside(path(t1)):
        raise ValueError("потрібно: початок усередині, кінець ззовні")
    while t1 - t0 > tol:
        c = (t0 + t1) / 2
        if inside(path(c)):
            t0 = c
        else:
            t1 = c
    return (t0 + t1) / 2


# ── приклади ───────────────────────────────────────────────────────────────────


def sin_inv_values(b: float, m: int = 200001) -> tuple[float, float]:
    """Мінімум і максимум sin(1/x) на ]0, b[ (на сітці): для будь-якого b > 0 майже −1 і 1."""
    x = np.geomspace(1e-6 * b, b, m)
    v = np.sin(1 / x)
    return float(v.min()), float(v.max())


def concatenate(
    p: Callable[[float], np.ndarray], q: Callable[[float], np.ndarray]
) -> Callable[[float], np.ndarray]:
    """Склеювання шляхів [0, 1] → E: спершу p з подвоєною швидкістю, потім q (p(1) = q(0))."""
    return lambda t: p(2 * t) if t <= 0.5 else q(2 * t - 1)


def lemniscate(t: Sequence[float] | np.ndarray, reverse: bool = False) -> np.ndarray:
    """Лемніската Бернуллі (параметризація Жероно-подібна): x = cos t/(1 + sin²t), y = sin t cos t/(1 + sin²t)."""
    t = np.asarray(t, dtype=float)
    if reverse:
        t = -t
    s = 1 + np.sin(t) ** 2
    return np.c_[np.cos(t) / s, np.sin(t) * np.cos(t) / s]


# ── §10: компоненти, критерії негомеоморфності ───────────────────────────────


def finite_components(t: Topology, n: int) -> list[frozenset]:
    """Компоненти скінченного простору: класи зв'язності графа «x ∈ U_y або y ∈ U_x»."""
    from mathkit.core.topologies import minimal_open

    u = [minimal_open(t, x) for x in range(n)]
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for x in range(n):
        for y in u[x]:
            parent[find(x)] = find(y)
    groups: dict[int, set[int]] = {}
    for x in range(n):
        groups.setdefault(find(x), set()).add(x)
    return sorted((frozenset(g) for g in groups.values()), key=min)


def level_components(
    f: Callable[[np.ndarray, np.ndarray], np.ndarray],
    box: tuple[float, float, float, float],
    c: float,
    m: int = 600,
) -> int:
    """Кількість компонент відкритої множини {f > c} у прямокутнику (на сітці, 4-зв'язність)."""
    from scipy.ndimage import label

    x0, x1, y0, y1 = box
    xs = np.linspace(x0, x1, m)
    ys = np.linspace(y0, y1, m)
    xx, yy = np.meshgrid(xs, ys)
    return int(label(f(xx, yy) > c)[1])


def _subdivide(
    edges: list[tuple[str, str]],
) -> tuple[dict[str, set[str]], list[str], list[list[str]]]:
    """Кожне ребро ділимо двома внутрішніми вершинами (петлі й кратні ребра стають простими)."""
    adj: dict[str, set[str]] = {}
    verts: list[str] = []
    inner: list[list[str]] = []

    def link(a, b):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)

    for k, (a, b) in enumerate(edges):
        for v in (a, b):
            if v not in verts:
                verts.append(v)
        p, q = f"e{k}p", f"e{k}q"
        link(a, p)
        link(p, q)
        link(q, b)
        inner.append([p, q])
    return adj, verts, inner


def _count_without(adj: dict[str, set[str]], removed: str) -> int:
    seen, count = {removed}, 0
    for s in adj:
        if s in seen:
            continue
        count += 1
        stack = [s]
        seen.add(s)
        while stack:
            v = stack.pop()
            for w in adj[v]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
    return count


def cut_signature(edges: list[tuple[str, str]]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Інваріант гомеоморфізму для скінченного графа (без вершин степеня 2): скільки компонент
    лишається після вилучення кожної вершини і внутрішньої точки кожного ребра (відсортовано)."""
    adj, verts, inner = _subdivide(edges)
    vs = tuple(sorted(_count_without(adj, v) for v in verts))
    es = tuple(sorted(_count_without(adj, e[0]) for e in inner))
    return vs, es


LETTERS: dict[str, list[tuple[str, str]]] = {
    "I": [("a", "b")],
    "T": [("c", "l"), ("c", "r"), ("c", "d")],
    "Y": [("c", "l"), ("c", "r"), ("c", "d")],
    "X": [("c", "a"), ("c", "b"), ("c", "d"), ("c", "e")],
    "O": [("v", "v")],
    "P": [("v", "v"), ("v", "d")],
    "8": [("v", "v"), ("v", "v")],
    "A": [("l", "u"), ("r", "u"), ("l", "r"), ("l", "a"), ("r", "b")],
}


def homeomorphism_classes_letters(
    letters: dict[str, list[tuple[str, str]]] = LETTERS,
) -> list[list[str]]:
    groups: dict[tuple, list[str]] = {}
    for name, edges in letters.items():
        groups.setdefault(cut_signature(edges), []).append(name)
    return sorted(groups.values())


def comb_path(p: tuple[float, float], q: tuple[float, float]) -> np.ndarray:
    """Простір Шварца: прямі y ∈ ℚ, паралельні Ox, і вісь Oy. Шлях з трьох відрізків: по
    горизонталі до осі, по осі, по горизонталі."""
    return np.array([p, (0.0, p[1]), (0.0, q[1]), q])


# ── §10: обернена до монотонної, метрики на ℝ̄ ─────────────────────────────────


def monotone_inverse(
    f: Callable[[float], float], y: float, a: float, b: float, tol: float = 1e-13
) -> float:
    """x ∈ [a, b] з f(x) = y для неперервної строго зростаючої f (бісекція — теорема 37 конструктивно)."""
    return ivt_bisection(f, a, b, y, tol)[0]


def kepler_E(mean_anomaly: float, e: float) -> float:
    """Рівняння Кеплера E − e·sin E = M (0 ≤ e < 1): ліва частина строго зростає, обернена неперервна."""
    k = math.floor(mean_anomaly / (2 * math.pi))
    m = mean_anomaly - 2 * math.pi * k
    return 2 * math.pi * k + monotone_inverse(lambda x: x - e * math.sin(x), m, 0.0, 2 * math.pi)


SQUASH: dict[str, tuple[Callable[[np.ndarray], np.ndarray], float]] = {
    "arctg": (np.arctan, math.pi / 2),
    "th": (np.tanh, 1.0),
    "x/(1+|x|)": (lambda x: x / (1 + np.abs(x)), 1.0),
}


def squash_ext(name: str, x: np.ndarray | float) -> np.ndarray:
    """f̃ на ℝ̄: f на ℝ і f̃(±∞) = ±sup f (II, 10; 2), (II, 10; 4), (II, 10; 5)."""
    f, s = SQUASH[name]
    x = np.asarray(x, dtype=float)
    with np.errstate(invalid="ignore"):
        v = f(np.where(np.isfinite(x), x, 0.0))
    return np.where(np.isposinf(x), s, np.where(np.isneginf(x), -s, v))


def squash_metric(name: str, x, y) -> np.ndarray:
    """d(x, y) = |f̃(x) − f̃(y)| (II, 10; 1)."""
    return np.abs(squash_ext(name, x) - squash_ext(name, y))


def ball_at_infinity(name: str, eps: float) -> float:
    """Куля радіуса ε навколо +∞ у метриці (II, 10; 1) — це ]A, +∞] з A = f⁻¹(sup f − ε)."""
    target = SQUASH[name][1] - eps
    if name == "arctg":
        return math.tan(target)
    if name == "th":
        return math.atanh(target)
    return target / (1 - target)


def pixel_components(mask: np.ndarray, diagonal: bool) -> int:
    """Кількість компонент двійкової маски: 4-сусідство (по сторонах) або 8-сусідство (і по кутах)."""
    from scipy.ndimage import label

    structure = np.ones((3, 3)) if diagonal else None
    return int(label(np.asarray(mask, dtype=bool), structure=structure)[1])


def checkerboard(n: int) -> np.ndarray:
    """Чорні клітинки шахівниці n × n (кут (0, 0) — чорний)."""
    i, j = np.indices((n, n))
    return (i + j) % 2 == 0
