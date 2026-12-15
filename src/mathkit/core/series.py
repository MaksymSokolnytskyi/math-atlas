"""Ряди в нормованих просторах: абсолютна й безумовна збіжність, перестановки, підсумовування
блоками, добуток Коші, ряд Неймана, ознака Абеля (Шварц, гл. II §14)."""

from __future__ import annotations

import math
from collections.abc import Callable, Iterator

import numpy as np

# ── Перестановки умовно збіжного ряду (зауваження 1° до теореми 57, Ріман) ─────


def alt_harmonic(k: int) -> float:
    """Член (−1)^k / (k + 1), k = 0, 1, …: сума ln 2, ряд збігається умовно."""
    return (-1) ** k / (k + 1)


def riemann_rearrangement(target: float, n_terms: int) -> tuple[np.ndarray, np.ndarray]:
    """Перестановка ряду Σ(−1)^k/(k+1) до суми target (жадібно: додатні, поки не перевищимо,
    потім від'ємні, поки не опустимося нижче). Повертає (індекси k, часткові суми)."""
    pos = (2 * i for i in range(10**9))  # 1, 1/3, 1/5, …
    neg = (2 * i + 1 for i in range(10**9))  # −1/2, −1/4, …
    s, idx, sums = 0.0, [], []
    for _ in range(n_terms):
        k = next(pos) if s <= target else next(neg)
        s += alt_harmonic(k)
        idx.append(k)
        sums.append(s)
    return np.asarray(idx), np.asarray(sums)


def schwartz_divergent_rearrangement(n_terms: int) -> np.ndarray:
    """Конструкція Шварца (с. 132): додатні члени, поки сума не перевищить 1, один від'ємний,
    додатні до > 2, один від'ємний, … — часткові суми → +∞."""
    pos = (2 * i for i in range(10**9))
    neg = (2 * i + 1 for i in range(10**9))
    s, level, sums = 0.0, 1, []
    while len(sums) < n_terms:
        while s <= level and len(sums) < n_terms:
            s += alt_harmonic(next(pos))
            sums.append(s)
        if len(sums) < n_terms:
            s += alt_harmonic(next(neg))
            sums.append(s)
        level += 1
    return np.asarray(sums)


def pattern_rearrangement(p: int, q: int, blocks: int) -> float:
    """Сума після blocks блоків «p додатних, потім q від'ємних» членів Σ(−1)^k/(k+1).

    Границя — ln 2 + ½ ln(p/q).
    """
    pos = np.arange(p * blocks)
    neg = np.arange(q * blocks)
    return float(np.sum(1 / (2 * pos + 1)) - np.sum(1 / (2 * neg + 2)))


def pattern_limit(p: int, q: int) -> float:
    return math.log(2) + 0.5 * math.log(p / q)


# ── Безумовна збіжність без абсолютної: Σ e_n / n в ℓ² ─────────────────────────


def l2_tail_norm(n: int) -> float:
    """‖Σ_{k>n} e_k/k‖_2 = √(Σ_{k>n} 1/k²): хвіст прямує до 0 за будь-якого порядку."""
    k = np.arange(n + 1, 10**6)
    return float(np.sqrt(np.sum(1.0 / k**2)))


def dyadic_shuffle(levels: int, rng) -> np.ndarray:
    """Початок бієкції ℕ⁺ → ℕ⁺, що перемішує члени всередині блоків [2^j, 2^{j+1})."""
    return np.concatenate([rng.permutation(np.arange(2**j, 2 ** (j + 1))) for j in range(levels)])


def permuted_partial_norms(perm: np.ndarray) -> np.ndarray:
    """‖S − S_n‖_2 для часткових сум Σ_j e_{p_j}/p_j, де S = Σ_{k≥1} e_k/k (усі k ∈ ℕ⁺).

    Доданки ортогональні, тож ‖S − S_n‖² = π²/6 − Σ_{j≤n} 1/p_j².
    """
    w = 1.0 / np.asarray(perm, dtype=float) ** 2
    return np.sqrt(np.maximum(math.pi**2 / 6 - np.cumsum(w), 0.0))


# ── Теорема 58: «сітка» скінченних множин ───────────────────────────────────────


def finite_sum(values: dict[int, complex], k: set[int]) -> complex:
    return sum(values[i] for i in k)


def unconditional_witness(u: Callable[[int], float], s: float, eps: float, n_max: int) -> int:
    """Для абсолютно збіжного ряду: найменше n з Σ_{k>n}|u_k| ≤ eps, тобто J = {0..n} у (II, 14; 7)."""
    tail = np.cumsum([abs(u(k)) for k in range(n_max)][::-1])[::-1]
    ok = np.nonzero(tail <= eps)[0]
    return int(ok[0]) - 1 if len(ok) else -1


# ── Підсумовування блоками: Σ_{i∈ℤ} i з блоками {n, −n} ────────────────────────


def z_enumeration(kind: str, n: int) -> np.ndarray:
    """Часткові суми Σ_{i∈ℤ} i вздовж різних нумерацій ℤ: «пари» 0,1,−1,2,−2,… (обмежені),
    «два додатні — один від'ємний» (→ +∞)."""
    if kind == "pairs":
        seq = [0] + [s * k for k in range(1, n) for s in (1, -1)]
    elif kind == "two-one":
        pos, neg, seq = iter(range(1, 10**9)), iter(range(-1, -(10**9), -1)), [0]
        while len(seq) < n:
            seq += [next(pos), next(pos), next(neg)]
    else:
        raise ValueError(kind)
    return np.cumsum(seq[:n])


# ── Добуток Коші (теорема 61, (II, 14; 19)) ─────────────────────────────────────


def cauchy_product(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """w_n = Σ_{k≤n} a_k b_{n−k}."""
    n = min(len(a), len(b))
    return np.array([np.dot(a[: k + 1], b[k::-1]) for k in range(n)])


def mertens_counterexample(n: int) -> np.ndarray:
    """a_k = (−1)^k/√(k+1) збігається умовно; його добуток Коші з собою має |w_n| ≥ 1 → ряд розбіжний."""
    k = np.arange(n)
    a = (-1.0) ** k / np.sqrt(k + 1)
    return cauchy_product(a, a)


def expm_series(a: np.ndarray, terms: int = 40) -> np.ndarray:
    """e^A = Σ A^n / n! — абсолютно збіжний ряд у банаховій алгебрі."""
    out, pw = np.eye(len(a)), np.eye(len(a))
    for n in range(1, terms):
        pw = pw @ a / n
        out = out + pw
    return out


def expm_cauchy_terms(a: np.ndarray, b: np.ndarray, n: int) -> tuple[np.ndarray, np.ndarray]:
    """n-й член добутку Коші e^A·e^B: Σ_k A^k B^{n−k}/(k!(n−k)!) і (A+B)^n/n! для порівняння."""
    w = sum(
        np.linalg.matrix_power(a, k)
        @ np.linalg.matrix_power(b, n - k)
        / (math.factorial(k) * math.factorial(n - k))
        for k in range(n + 1)
    )
    return w, np.linalg.matrix_power(a + b, n) / math.factorial(n)


# ── Ряд Неймана й оборотні оператори (теорема 62) ───────────────────────────────


def neumann_inverse(v: np.ndarray, terms: int) -> np.ndarray:
    """Часткова сума I − v + v² − … ± v^{terms−1} ряду (II, 14; 22) для (I + v)^{-1}."""
    out, pw = np.eye(len(v)), np.eye(len(v))
    for _ in range(1, terms):
        pw = -pw @ v
        out = out + pw
    return out


def neumann_tail_bound(norm_v: float, terms: int) -> float:
    """‖(I+v)^{-1} − Σ_{k<terms}(−v)^k‖ ≤ ‖v‖^terms / (1 − ‖v‖)."""
    return norm_v**terms / (1 - norm_v)


def inverse_perturbation_bound(norm_inv: float, norm_v: float) -> float:
    """‖(u+v)^{-1}‖ ≤ 1 / (‖u^{-1}‖^{-1} − ‖v‖) з теореми 62."""
    return 1.0 / (1.0 / norm_inv - norm_v)


def inf_norm(a: np.ndarray) -> float:
    return float(np.abs(a).sum(axis=1).max())


def sharp_singular_perturbation(a: np.ndarray) -> np.ndarray:
    """E з ‖E‖_∞ = 1/‖A^{-1}‖_∞ і A + E виродженою: радіус у теоремі 62 точний."""
    inv = np.linalg.inv(a)
    i = int(np.argmax(np.abs(inv).sum(axis=1)))
    z = np.sign(inv[i])
    z[z == 0] = 1.0
    x = inv @ z
    w = np.zeros(len(a))
    w[i] = 1.0
    return -np.outer(z, w) / (w @ x)


# ── Поглинальні ланцюги Маркова: фундаментальна матриця (I − Q)^{-1} ───────────


def gamblers_ruin_q(n: int, p: float = 0.5) -> np.ndarray:
    """Перехідна матриця між станами 1..n−1 (0 і n поглинальні)."""
    q = np.zeros((n - 1, n - 1))
    for i in range(n - 1):
        if i + 1 < n - 1:
            q[i, i + 1] = p
        if i - 1 >= 0:
            q[i, i - 1] = 1 - p
    return q


def expected_duration_series(q: np.ndarray, terms: int) -> np.ndarray:
    """Σ_{k<terms} Q^k 1 — очікувана кількість кроків до поглинання (часткова сума Неймана)."""
    out, v = np.zeros(len(q)), np.ones(len(q))
    for _ in range(terms):
        out = out + v
        v = q @ v
    return out


# ── Ознака Абеля / Діріхле (теорема 63) ────────────────────────────────────────


def total_variation(u: np.ndarray) -> float:
    """Σ ‖u_{n+1} − u_n‖ — повна варіація (II, 14; 28) (скінченна частина)."""
    d = np.diff(u, axis=0)
    return float(np.sum(np.abs(d)) if d.ndim == 1 else np.sum(np.linalg.norm(d, axis=1)))


def jordan_decomposition(u: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """u_n = a_n − b_n з неспадними a, b (виноска на с. 143)."""
    d = np.diff(u)
    a = np.concatenate([[max(u[0], 0)], max(u[0], 0) + np.cumsum(np.maximum(d, 0))])
    b = np.concatenate([[max(-u[0], 0)], max(-u[0], 0) + np.cumsum(np.maximum(-d, 0))])
    return a, b


def dirichlet_partial_sums(theta: float, n: int) -> np.ndarray:
    """Часткові суми Σ_{k=1}^n sin(kθ)/k; для 0 < θ < 2π границя (π − θ)/2."""
    k = np.arange(1, n + 1)
    return np.cumsum(np.sin(k * theta) / k)


def dirichlet_limit(theta: float) -> float:
    t = math.fmod(theta, 2 * math.pi)
    return 0.0 if t == 0 else (math.pi - t) / 2


def dirichlet_remainder_bound(theta: float, n: int) -> float:
    """|R_n| ≤ U_{n+1} V: для u_k = 1/k маємо U_{n+1} = 1/(n+1), V ≤ 2/|e^{iθ} − 1| = 1/|sin(θ/2)|."""
    return 1.0 / ((n + 1) * abs(math.sin(theta / 2)))


def alternating_remainder(u: Callable[[int], float], n: int) -> tuple[float, float]:
    """(|R_n|, u_{n+1}) для Σ(−1)^k u_k — оцінка (II, 14; 38)."""
    terms = np.array([(-1) ** k * u(k) for k in range(200_000)])
    s = terms.sum()
    return float(abs(s - terms[: n + 1].sum())), float(u(n + 1))


def geometric_bounded_sums(theta: float, m: int, n: int) -> float:
    """|σ_{m,n}| = |Σ_{k=m}^n e^{ikθ}| — обмежене при θ ∉ 2πℤ, (II, 14; 39–40)."""
    k = np.arange(m, n + 1)
    return float(abs(np.exp(1j * k * theta).sum()))


def iter_blocks(values: np.ndarray, sizes: list[int]) -> Iterator[np.ndarray]:
    start = 0
    for s in sizes:
        yield values[start : start + s]
        start += s
