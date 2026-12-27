"""Орієнтація і форма об'єму (Шварц, т. 2, гл. VI §2): класи базисів, дійсна матриця комплексного оператора,
(N−p)-форма системи p векторів, векторний добуток N−1 векторів, поведінка під відбиттям."""

from __future__ import annotations

import itertools
import math
from collections.abc import Sequence

import numpy as np

from mathkit.core.groups import sign


def orientation(basis, reference=None) -> int:
    """+1, якщо базис (рядки) того ж класу, що й reference (або канонічний), інакше −1."""
    b = np.asarray(basis, float)
    d = np.linalg.det(b if reference is None else b @ np.linalg.inv(np.asarray(reference, float)))
    return int(np.sign(d))


def realification(a) -> np.ndarray:
    """Матриця комплексного оператора в дійсному базисі e₁, ie₁, …, e_n, ie_n (теорема 10)."""
    a = np.atleast_2d(np.asarray(a, complex))
    n = len(a)
    out = np.zeros((2 * n, 2 * n))
    out[::2, ::2], out[1::2, 1::2] = a.real, a.real
    out[::2, 1::2], out[1::2, ::2] = -a.imag, a.imag
    return out


def mixed(*xs) -> float:
    """Мішаний добуток N векторів ℝᴺ — значення фундаментальної форми."""
    return float(np.linalg.det(np.asarray(xs, float)))


def alpha(xs: Sequence, n: int) -> dict[tuple[int, ...], float]:
    """(VI, 2; 9): коефіцієнти (N−p)-форми Y ↦ ξ(Y₁, …, Y_{N−p}, X₁, …, X_p) при ξ_K, K зростаючий."""
    xs = np.asarray(xs, float).reshape(-1, n)
    e = np.eye(n)
    return {
        k: float(np.linalg.det(np.vstack([e[list(k)].reshape(-1, n), xs])))
        for k in itertools.combinations(range(n), n - len(xs))
    }


def alpha_sign(j: Sequence[int], n: int) -> int:
    """(VI, 2; 11): знак ± — сигнатура перестановки (K, J), K — доповнення J."""
    k = [i for i in range(n) if i not in j]
    return sign([*k, *j])


def vector_product(*xs) -> np.ndarray:
    """(VI, 2; 16): Z_j = (−1)^{j−1} · мінор без j-го стовпця для N−1 векторів ℝᴺ."""
    x = np.asarray(xs, float)
    n = x.shape[1]
    if len(x) != n - 1:
        raise ValueError("потрібно N − 1 векторів")
    return np.array(
        [(-1) ** j * (np.linalg.det(np.delete(x, j, axis=1)) if n > 1 else 1.0) for j in range(n)]
    )


def parallelepiped(xs) -> float:
    """p-вимірний об'єм: √det Грама."""
    x = np.asarray(xs, float)
    return math.sqrt(max(0.0, np.linalg.det(x @ x.T)))


def cofactor(a) -> np.ndarray:
    """det A · A^{−T}: так перетворюються векторні добутки (нормалі)."""
    a = np.asarray(a, float)
    return np.linalg.det(a) * np.linalg.inv(a).T


def mirror(normal) -> np.ndarray:
    """Відбиття в гіперплощині, ортогональній до normal."""
    v = np.asarray(normal, float)
    return np.eye(len(v)) - 2 * np.outer(v, v) / (v @ v)


def mobius(u, v, r: float = 1.0) -> np.ndarray:
    """Стрічка Мебіуса: u — кут уздовж, v — поперечна координата."""
    u, v = np.broadcast_arrays(np.asarray(u, float), np.asarray(v, float))
    w = r + v * np.cos(u / 2)
    return np.array([w * np.cos(u), w * np.sin(u), v * np.sin(u / 2)])
