"""Тензори типу (p, q) у координатах і тензорна алгебра (Вінберг, гл. 8 §2, с. 346–353).

Тензор типу (p, q) на n-вимірному V — масив форми (n,)*(p + q): спершу p верхніх індексів, потім q
нижніх. Елемент T(V) — словник {слово: коефіцієнт}, слово (i₁, …, i_p) — це e_{i₁} ⊗ … ⊗ e_{i_p}."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from itertools import pairwise

import numpy as np

Word = tuple[int, ...]
Element = dict[Word, float]

# ── Координати й операції ──────────────────────────────────────────────────────────────────


def change_basis(t: np.ndarray, p: int, c: np.ndarray) -> np.ndarray:
    """Координати в базисі e'_j = Σ_i c_ij e_i: верхні індекси множаться на C⁻¹, нижні — на C."""
    ci = np.linalg.inv(c)
    for k in range(t.ndim):
        m = ci if k < p else c.T
        t = np.moveaxis(np.tensordot(m, t, axes=(1, k)), 0, k)
    return t


def multiply(t: np.ndarray, p: int, u: np.ndarray, r: int) -> np.ndarray:
    """T ⊗ U для типів (p, q) і (r, s): верхні індекси обох множників — наперед."""
    q, s = t.ndim - p, u.ndim - r
    w = np.multiply.outer(t, u)
    order = [*range(p), *range(p + q, p + q + r), *range(p, p + q)]
    return w.transpose([*order, *range(p + q + r, p + q + r + s)])


def contract(t: np.ndarray, p: int, i: int = 0, j: int = 0) -> np.ndarray:
    """Згортка за i-м верхнім і j-м нижнім індексами (нумерація з 0)."""
    if not (0 <= i < p and 0 <= j < t.ndim - p):
        raise ValueError("згортаємо лише верхній індекс з нижнім")
    return np.trace(t, axis1=i, axis2=p + j)


def lower(t: np.ndarray, p: int, g: np.ndarray) -> np.ndarray:
    """Спуск першого верхнього індексу: T̃_{j j₁…}^{i₂…} = g_{jk}T^{k i₂…}_{j₁…}; новий індекс — перший нижній."""
    return np.moveaxis(np.tensordot(g, t, axes=(1, 0)), 0, p - 1)


def raise_index(t: np.ndarray, p: int, g: np.ndarray) -> np.ndarray:
    """Підйом першого нижнього індексу (обернена операція): новий індекс — перший верхній."""
    return np.tensordot(np.linalg.inv(g), t, axes=(1, p))


def evaluate(t: np.ndarray, vectors: Sequence[np.ndarray]) -> float:
    """Значення q-лінійної функції — тензора типу (0, q) — на векторах."""
    for v in vectors:
        t = np.tensordot(v, t, axes=(0, 0))
    return float(t)


# ── Структурні сталі як тензор типу (1, 2) ─────────────────────────────────────────────────


def structure_tensor(mul: Callable[[np.ndarray, np.ndarray], np.ndarray], n: int) -> np.ndarray:
    """c^k_{ij}: e_i·e_j = Σ_k c^k_{ij}e_k."""
    e = np.eye(n)
    return np.stack([np.stack([mul(e[i], e[j]) for j in range(n)], 1) for i in range(n)], 1)


def trace_form(c: np.ndarray) -> np.ndarray:
    """B(a, b) = tr(L_a L_b): B_{ij} = c^k_{il}c^l_{jk}."""
    return np.einsum("kil,ljk->ij", c, c)


def quaternion_product(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    s = a[0] * b[0] - a[1:] @ b[1:]
    return np.concatenate([[s], a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:])])


def chain_cost(dims: Sequence[int], order: Sequence[int]) -> int:
    """Кількість множень добутку матриць розмірів dims[k]×dims[k+1]; order — які сусідні пари згортати."""
    d, cost = list(dims), 0
    for k in order:
        cost += d[k] * d[k + 1] * d[k + 2]
        del d[k + 1]
    return cost


# ── Тензорна алгебра T(V) ──────────────────────────────────────────────────────────────────


def add(a: Element, b: Element, s: float = 1) -> Element:
    out = dict(a)
    for w, c in b.items():
        out[w] = out.get(w, 0) + s * c
    return {w: c for w, c in out.items() if c != 0}


def mul(a: Element, b: Element, depth: int | None = None) -> Element:
    """Добуток у T(V): слова дописуються одне до одного; depth — обрізання за степенем."""
    out: Element = {}
    for u, x in a.items():
        for v, y in b.items():
            if depth is None or len(u) + len(v) <= depth:
                out[u + v] = out.get(u + v, 0) + x * y
    return {w: c for w, c in out.items() if c != 0}


def extend_to_algebra(f: Callable[[int], np.ndarray], a: Element) -> np.ndarray:
    """Єдиний гомоморфізм алгебр T(V) → M_k, що на базисних векторах дорівнює f(i)."""
    size = f(0).shape[0]
    total = np.zeros((size, size))
    for w, c in a.items():
        m = np.eye(size)
        for i in w:
            m = m @ f(i)
        total = total + c * m
    return total


# ── Сигнатура шляху ────────────────────────────────────────────────────────────────────────


def tensor_exp(x: Sequence[float], depth: int) -> Element:
    """exp(x) = Σ_{p≤depth} x^{⊗p}/p! у (доповненій) тензорній алгебрі."""
    v = {(i,): c for i, c in enumerate(x) if c != 0}
    term: Element = {(): 1}
    out = dict(term)
    for p in range(1, depth + 1):
        term = {w: c / p for w, c in mul(term, v, depth).items()}
        out = add(out, term)
    return out


def signature(points: np.ndarray, depth: int) -> Element:
    """Сигнатура ламаної: добуток exp(Δ₁) ⊗ exp(Δ₂) ⊗ … (тотожність Чена)."""
    out: Element = {(): 1}
    for a, b in pairwise(np.asarray(points, float)):
        out = mul(out, tensor_exp(b - a, depth), depth)
    return out


def levy_area(points: np.ndarray) -> float:
    """½(S₁₂ − S₂₁) — орієнтована площа між шляхом і хордою."""
    s = signature(points, 2)
    return 0.5 * (s.get((0, 1), 0) - s.get((1, 0), 0))
