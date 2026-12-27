"""Алгебра Грассмана (Вінберг, гл. 8 §4): альтернування (57), зовнішній добуток (56), (60), плюккерові
координати (63) і співвідношення (64), зовнішні степені оператора, пфаффіан (71).

p-вектор — словник {i₁ < … < i_p: коефіцієнт при e_{i₁} ∧ … ∧ e_{i_p}}; кососиметричний тензор —
масив форми (n, …, n)."""

from __future__ import annotations

import math
from collections.abc import Iterator, Mapping, Sequence
from itertools import combinations, permutations

import numpy as np

Multivector = dict[tuple[int, ...], float]


def sign(idx: Sequence[int]) -> int:
    """sgn(i₁, …, i_p) = (−1)^{число інверсій}; 0, якщо є однакові."""
    if len(set(idx)) < len(idx):
        return 0
    return -1 if sum(a > b for a, b in combinations(idx, 2)) % 2 else 1


def alternate(t: np.ndarray) -> np.ndarray:
    """(57): Alt T = 1/p! Σ sgn(σ) T^σ."""
    p = np.ndim(t)
    return sum(sign(s) * np.transpose(t, s) for s in permutations(range(p))) / math.factorial(p)


def is_alternating(t: np.ndarray, tol: float = 1e-10) -> bool:
    """T^σ = sgn(σ) T; досить транспозицій сусідніх індексів."""
    return all(np.allclose(t, -np.swapaxes(t, k, k + 1), atol=tol) for k in range(np.ndim(t) - 1))


def basis(n: int, p: int) -> list[tuple[int, ...]]:
    """Набори i₁ < … < i_p — базис Λᵖ(V), dim V = n; їх C(n, p)."""
    return list(combinations(range(n), p))


def vector(x: Sequence[float]) -> Multivector:
    return {(i,): float(v) for i, v in enumerate(x) if v}


def wedge(*us: Mapping[tuple[int, ...], float]) -> Multivector:
    """(56): добуток в алгебрі Λ(V)."""
    out: Multivector = {(): 1.0}
    for v in us:
        new: Multivector = {}
        for a, x in out.items():
            for b, y in v.items():
                s = sign(a + b)
                if s:
                    key = tuple(sorted(a + b))
                    new[key] = new.get(key, 0.0) + s * x * y
        out = {k: c for k, c in new.items() if c != 0}
    return out


def plucker(a: np.ndarray) -> Multivector:
    """(63): координати a₁ ∧ … ∧ a_p — мінори порядку p матриці A (рядки — вектори)."""
    a = np.atleast_2d(np.asarray(a, dtype=float))
    p, n = a.shape
    return {idx: float(np.linalg.det(a[:, idx])) for idx in basis(n, p)}


def coordinate(mu: Mapping[tuple[int, ...], float], idx: Sequence[int]) -> float:
    """μ_{i₁…i_p} для довільних індексів: кососиметричне продовження (с. 366)."""
    s = sign(idx)
    return s * mu.get(tuple(sorted(idx)), 0.0) if s else 0.0


def plucker_defects(mu: Mapping[tuple[int, ...], float], n: int, p: int) -> list[float]:
    """Ліві частини співвідношень Плюккера (64) для i₁ < … < i_{p+1}, j₁ < … < j_{p−1}."""
    return [
        sum(
            (-1) ** (k + 1) * coordinate(mu, i[:k] + i[k + 1 :]) * coordinate(mu, (i[k], *j))
            for k in range(p + 1)
        )
        for i in combinations(range(n), p + 1)
        for j in combinations(range(n), p - 1)
    ]


def from_plucker(mu: Mapping[tuple[int, ...], float], n: int, p: int) -> np.ndarray:
    """Теорема 2: матриця p × n з мінорами μ. Опорний набір — найбільша за модулем координата."""
    piv = max(basis(n, p), key=lambda i: abs(mu.get(i, 0.0)))
    c = mu[piv]
    a = np.array(
        [[coordinate(mu, (*piv[:i], j, *piv[i + 1 :])) / c for j in range(n)] for i in range(p)]
    )
    a[0] *= c
    return a


def annihilator(w: Mapping[tuple[int, ...], float], n: int, tol: float = 1e-9) -> np.ndarray:
    """Базис (рядки) підпростору {x : x ∧ w = 0}; w ≠ 0 розкладний ⇔ його розмірність дорівнює p."""
    p = len(next(iter(w)))
    rows = basis(n, p + 1)
    m = np.zeros((max(1, len(rows)), n))
    for i in range(n):
        prod = wedge({(i,): 1.0}, w)
        for r, idx in enumerate(rows):
            m[r, i] = prod.get(idx, 0.0)
    _, s, vt = np.linalg.svd(m)
    scale = max(abs(v) for v in w.values())
    return vt[int((s > tol * scale).sum()) :]


def exterior_power(a, p: int) -> np.ndarray:
    """Матриця оператора Λᵖ𝒜 у базисі e_{i₁} ∧ … ∧ e_{i_p}: мінори порядку p (compound matrix)."""
    a = np.asarray(a)
    idx = basis(a.shape[0], p)
    if p == 0:
        return np.ones((1, 1))
    return np.array([[np.linalg.det(a[np.ix_(r, c)]) for c in idx] for r in idx])


def wedge_forms(alpha: np.ndarray, beta: np.ndarray) -> np.ndarray:
    """(60): α ∧ β = Alt(α ⊗ β) для кососиметричних функцій, заданих масивами."""
    return alternate(np.multiply.outer(alpha, beta))


def interior(
    x: Mapping[tuple[int, ...], float], alpha: Mapping[tuple[int, ...], float]
) -> Multivector:
    """Задача 3: φ(x₁ ∧ … ∧ x_p, α₁ ∧ … ∧ α_q) у базисах {eᵢ}, {εᵢ}."""
    out: Multivector = {}
    for i, a in x.items():
        for j, b in alpha.items():
            if set(i) <= set(j):
                rest = tuple(k for k in j if k not in i)
                out[rest] = out.get(rest, 0.0) + sign(i + rest) * a * b
    return {k: c for k, c in out.items() if c != 0}


def matchings(items: Sequence[int]) -> Iterator[tuple[tuple[int, int], ...]]:
    """Розбиття множини на пари; їх (2m − 1)!!."""
    if not items:
        yield ()
        return
    a, rest = items[0], items[1:]
    for k, b in enumerate(rest):
        for m in matchings((*rest[:k], *rest[k + 1 :])):
            yield ((a, b), *m)


def pfaffian_sum(a) -> float:
    """(71): сума за розбиттями на пари."""
    a = np.asarray(a)
    return sum(
        sign([i for pair in m for i in pair]) * math.prod(a[i, j] for i, j in m)
        for m in matchings(tuple(range(len(a))))
    )


def pfaffian(a) -> float:
    """Пфаффіан за O(n³): кососиметричний метод Гаусса, теорема 3 1)."""
    a = np.array(a, dtype=float)
    n, out = len(a), 1.0
    if n % 2:
        return 0.0
    for k in range(0, n, 2):
        j = k + 1 + int(np.argmax(abs(a[k, k + 1 :])))
        if a[k, j] == 0:
            return 0.0
        if j != k + 1:
            a[[k + 1, j]] = a[[j, k + 1]]
            a[:, [k + 1, j]] = a[:, [j, k + 1]]
            out = -out
        c = a[k, k + 1]
        out *= c
        u, v = a[k, k + 2 :], a[k + 1, k + 2 :]
        a[k + 2 :, k + 2 :] -= (np.outer(u, v) - np.outer(v, u)) / c
    return out


def kasteleyn(rows: int, cols: int) -> np.ndarray:
    """Кососиметрична матриця ґратки rows × cols: горизонтальні ребра зорієнтовані праворуч,
    вертикальні — вниз у парних стовпцях і вгору в непарних. |pf| — кількість покриттів доміно."""
    n = rows * cols
    k = np.zeros((n, n))
    for r in range(rows):
        for c in range(cols):
            v = r * cols + c
            if c + 1 < cols:
                k[v, v + 1], k[v + 1, v] = 1, -1
            if r + 1 < rows:
                s = 1 if c % 2 == 0 else -1
                k[v, v + cols], k[v + cols, v] = s, -s
    return k


def dpp_sample(kernel: np.ndarray, rng: np.random.Generator) -> list[int]:
    """Вибірка S з імовірністю det L_S / det(E + L) (детермінантний процес): випадковий набір
    власних векторів, тоді точки по одній — квадрати координат розкладного полівектора."""
    lam, u = np.linalg.eigh(kernel)
    v = u[:, rng.random(len(lam)) < lam / (1 + lam)]
    out: list[int] = []
    while v.shape[1]:
        w = np.sum(v**2, axis=1)
        i = int(rng.choice(len(w), p=w / w.sum()))
        out.append(i)
        j = int(np.argmax(abs(v[i])))
        rest = np.delete(v - np.outer(v[:, j], v[i] / v[i, j]), j, axis=1)
        v = np.linalg.qr(rest)[0] if rest.shape[1] else rest
    return sorted(out)
