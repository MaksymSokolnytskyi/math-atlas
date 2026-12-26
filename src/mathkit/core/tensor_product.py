"""Тензорний добуток векторних просторів (Вінберг, гл. 8 §1, с. 338–346).

Елемент z ∈ V ⊗ W у вибраних базисах — матриця координат (z_ij) (10); розкладні елементи x ⊗ y —
матриці рангу ≤ 1 (11). Універсальність (9): білінійне φ ↔ лінійне ψ на V ⊗ W. Мінімальний розклад
z = Σ v_k ⊗ w_k (14), ранг і зміна базисів. Ототожнення V* ⊗ W = Hom(V, W) (5)–(6), згортка (слід).
Добуток операторів (26), матриця Кронекера (27), формули (28)–(29), власні значення λ_i μ_j.
Тривалентні тензори: ранг множення комплексних чисел і множення матриць 2 × 2 (Штрассен)."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from functools import reduce

import numpy as np

EPS = 1e-9

# ── Елементи V ⊗ W ─────────────────────────────────────────────────────────────────────────


def tensor(*xs) -> np.ndarray:
    """x₁ ⊗ … ⊗ x_p: масив координат x₁[i₁]⋯x_p[i_p] (для p = 2 — матриця x yᵀ)."""
    return reduce(np.multiply.outer, [np.asarray(x) for x in xs])


def rank(z, tol: float = EPS) -> int:
    """Ранг матриці координат — найменша кількість розкладних доданків у (14)."""
    s = np.linalg.svd(np.atleast_2d(z), compute_uv=False)
    return int(np.sum(s > tol * max(1.0, float(s[0]))))


def is_decomposable(z, tol: float = EPS) -> bool:
    """z = x ⊗ y ⇔ rk(z_ij) ≤ 1."""
    return rank(z, tol) <= 1


def factor(z) -> tuple[np.ndarray, np.ndarray]:
    """(x, y) з x ⊗ y = z для розкладного z (задача 1: єдино з точністю до λ, λ⁻¹)."""
    z = np.asarray(z, dtype=float)
    if not is_decomposable(z):
        raise ValueError("елемент не розкладний: ранг > 1")
    i, j = np.unravel_index(int(np.argmax(np.abs(z))), z.shape)
    if z[i, j] == 0:
        return np.zeros(z.shape[0]), np.zeros(z.shape[1])
    return z[:, j].copy(), z[i, :] / z[i, j]


def minimal_decomposition(z) -> tuple[np.ndarray, np.ndarray]:
    """(14): рядки (v_k), (w_k), k = 1..r, лінійно незалежні, z = Σ v_k ⊗ w_k (через SVD)."""
    u, s, vt = np.linalg.svd(np.asarray(z, dtype=float), full_matrices=False)
    r = rank(z)
    return (u[:, :r] * s[:r]).T, vt[:r]


def assemble(vs, ws) -> np.ndarray:
    """Σ_k v_k ⊗ w_k."""
    return np.asarray(vs).T @ np.asarray(ws)


def change_bases(z, C, D) -> np.ndarray:
    """Координати z у нових базисах (e') = (e)C, (f') = (f)D: Z = C Z' Dᵀ."""
    return np.linalg.solve(C, np.linalg.solve(D, np.asarray(z).T).T)


# ── Універсальність ────────────────────────────────────────────────────────────────────────


def linearize(phi: Callable, *dims: int) -> np.ndarray:
    """Матриця ψ: V₁ ⊗ … ⊗ V_p → U з (20), задана на базисі: ψ(e_i ⊗ f_j ⊗ …) = φ(e_i, f_j, …)."""
    eyes = [np.eye(d) for d in dims]
    cols = [phi(*(E[i] for E, i in zip(eyes, idx, strict=True))) for idx in np.ndindex(*dims)]
    return np.array([np.atleast_1d(c) for c in cols]).T


# ── Hom(V, W) = V* ⊗ W ─────────────────────────────────────────────────────────────────────


def as_map(alpha, y) -> np.ndarray:
    """(5): матриця відображення (α ⊗ y)(x) = α(x) y."""
    return np.outer(np.asarray(y), np.asarray(alpha))


def contraction(terms: Sequence[tuple]) -> float:
    """Згортка V* ⊗ V → K, α ⊗ x ↦ α(x), на Σ α_k ⊗ x_k — слід відповідного оператора."""
    return float(sum(np.dot(a, x) for a, x in terms))


# ── Добуток операторів ─────────────────────────────────────────────────────────────────────


def kronecker(A, B) -> np.ndarray:
    """(27): блокова матриця (a_ij B) — матриця 𝒜 ⊗ ℬ у базисі e₁⊗f₁, e₁⊗f₂, …"""
    A, B = np.asarray(A), np.asarray(B)
    return np.block([[a * B for a in row] for row in A])


def apply_product(A, B, Z) -> np.ndarray:
    """(𝒜 ⊗ ℬ)z без побудови великої матриці: Z ↦ A Z Bᵀ."""
    return np.asarray(A) @ np.asarray(Z) @ np.asarray(B).T


def kronecker_sum(A, B) -> np.ndarray:
    """A ⊗ E + E ⊗ B: власні значення λ_i + μ_j (дискретний лапласіан на прямокутнику)."""
    A, B = np.asarray(A), np.asarray(B)
    return kronecker(A, np.eye(len(B))) + kronecker(np.eye(len(A)), B)


def laplacian_1d(n: int) -> np.ndarray:
    """−u'' на (0, 1) з нулями на кінцях, n внутрішніх вузлів."""
    h = 1 / (n + 1)
    return (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) / h**2


# ── Три множники ───────────────────────────────────────────────────────────────────────────


def complex_mult_tensor() -> np.ndarray:
    """T[i, j, k]: k-та координата добутку e_i e_j у базисі {1, i} алгебри ℂ над ℝ."""
    T = np.zeros((2, 2, 2))
    T[0, 0, 0] = T[0, 1, 1] = T[1, 0, 1] = 1
    T[1, 1, 0] = -1
    return T


def gauss_three_products() -> list[tuple]:
    """Σ α_k ⊗ β_k ⊗ c_k = множення в ℂ із трьома дійсними множеннями."""
    return [((1, 0), (1, 0), (1, -1)), ((0, 1), (0, 1), (-1, -1)), ((1, 1), (1, 1), (0, 1))]


def matmul_tensor(n: int = 2) -> np.ndarray:
    """Тензор множення матриць n × n: (E_ij, E_jk) ↦ E_ik."""
    T = np.zeros((n * n,) * 3)
    for i, j, k in np.ndindex(n, n, n):
        T[n * i + j, n * j + k, n * i + k] = 1
    return T


def strassen() -> list[tuple]:
    """Сім розкладних доданків для множення матриць 2 × 2 (координати a₁₁, a₁₂, a₂₁, a₂₂)."""
    return [
        ((1, 0, 0, 1), (1, 0, 0, 1), (1, 0, 0, 1)),
        ((0, 0, 1, 1), (1, 0, 0, 0), (0, 0, 1, -1)),
        ((1, 0, 0, 0), (0, 1, 0, -1), (0, 1, 0, 1)),
        ((0, 0, 0, 1), (-1, 0, 1, 0), (1, 0, 1, 0)),
        ((1, 1, 0, 0), (0, 0, 0, 1), (-1, 1, 0, 0)),
        ((-1, 0, 1, 0), (1, 1, 0, 0), (0, 0, 0, 1)),
        ((0, 1, 0, -1), (0, 0, 1, 1), (1, 0, 0, 0)),
    ]


def sum_of_tensors(terms: Sequence[tuple]) -> np.ndarray:
    """Σ_k x_k ⊗ y_k ⊗ …"""
    return sum(tensor(*t) for t in terms)
