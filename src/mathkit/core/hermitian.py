"""Півторалінійні (ермітові) функції та ермітові простори (Вінберг, гл. 5 §6).

Конвенція Вінберга (і mathlib): α(x, y) антилінійна за першим аргументом і лінійна за другим,
α(x, y) = Σ aᵢⱼ x̄ᵢ yⱼ = x*Ay (33). Зміна базису: A′ = C*AC (34), C* = C̄ᵀ.
Тут — матриці й перетворення, поляризація, нормальний вигляд і закон інерції (35), метод Якобі й
критерій Сильвестра, унітарні матриці, проєкція pr_U x = Σ (eᵢ, x)/(eᵢ, eᵢ) eᵢ (зверніть увагу на
порядок аргументів), ортогоналізація в ℂⁿ і в просторі тригонометричних многочленів.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence

import numpy as np
from scipy import integrate

# ── півторалінійні функції (с. 230–231) ───────────────────────────────────────


def star(a: np.ndarray) -> np.ndarray:
    """A* = Āᵀ."""
    return np.conj(np.asarray(a, dtype=complex)).T


def sesq(a: np.ndarray, x: np.ndarray, y: np.ndarray) -> complex:
    """α(x, y) = Σ aᵢⱼ x̄ᵢ yⱼ = x*Ay (33)."""
    x, y = np.asarray(x, dtype=complex), np.asarray(y, dtype=complex)
    return complex(np.conj(x) @ np.asarray(a, dtype=complex) @ y)


def form_matrix(alpha: Callable, basis: Sequence[np.ndarray]) -> np.ndarray:
    """aᵢⱼ = α(eᵢ, eⱼ)."""
    n = len(basis)
    return np.array([[alpha(basis[i], basis[j]) for j in range(n)] for i in range(n)], complex)


def change_basis(a: np.ndarray, c: np.ndarray) -> np.ndarray:
    """A′ = C*AC (34) для (e′) = (e)C."""
    return star(c) @ np.asarray(a, dtype=complex) @ np.asarray(c, dtype=complex)


def is_hermitian(a: np.ndarray, tol: float = 1e-10) -> bool:
    a = np.asarray(a, dtype=complex)
    return bool(np.allclose(a, star(a), atol=tol))


def is_skew_hermitian(a: np.ndarray, tol: float = 1e-10) -> bool:
    a = np.asarray(a, dtype=complex)
    return bool(np.allclose(a, -star(a), atol=tol))


def kernel_dim(a: np.ndarray, tol: float = 1e-10) -> int:
    """dim Ker α = n − rk A (α невироджена ⇔ det A ≠ 0)."""
    a = np.asarray(a, dtype=complex)
    return a.shape[0] - int(np.linalg.matrix_rank(a, tol=tol))


def polarization(q: Callable, x: np.ndarray, y: np.ndarray) -> complex:
    """Відновлення α з q (с. 231): Re α(x, y) = (q(x + y) − q(x) − q(y))/2,
    Im α(x, y) = −(q(x + iy) − q(x) − q(y))/2 (з тотожностей Вінберга)."""
    x, y = np.asarray(x, dtype=complex), np.asarray(y, dtype=complex)
    re = (q(x + y) - q(x) - q(y)) / 2
    im = -(q(x + 1j * y) - q(x) - q(y)) / 2
    return complex(re, im)


def symmetric_q_not_definite(b: np.ndarray, x: np.ndarray) -> tuple[complex, complex]:
    """Мотивація с. 230: для симетричної білінійної b на ℂⁿ q(ix) = −q(x), тож q не може бути
    додатно визначеною. Повертає (q(x), q(ix)) з q(x) = xᵀBx (без спряження)."""
    x = np.asarray(x, dtype=complex)
    b = np.asarray(b, dtype=complex)
    return complex(x @ b @ x), complex((1j * x) @ b @ (1j * x))


# ── нормальний вигляд, інерція, Якобі, Сильвестр (с. 231–232) ────────────────


def normal_form(a: np.ndarray, tol: float = 1e-10) -> tuple[np.ndarray, tuple[int, int]]:
    """C з C*AC = diag(1,…,1, −1,…,−1, 0,…,0) (35) і індекси інерції (k, l)."""
    a = np.asarray(a, dtype=complex)
    w, u = np.linalg.eigh(a)
    order = np.concatenate([np.flatnonzero(w > tol), np.flatnonzero(w < -tol)])
    order = np.concatenate([order, np.flatnonzero(np.abs(w) <= tol)])
    w, u = w[order], u[:, order]
    scale = np.array([1 / math.sqrt(abs(v)) if abs(v) > tol else 1.0 for v in w])
    c = u * scale
    k = int(np.sum(w > tol))
    neg = int(np.sum(w < -tol))
    return c, (k, neg)


def inertia(a: np.ndarray, tol: float = 1e-10) -> tuple[int, int]:
    """(k, l) — додатний і від'ємний індекси інерції ермітової функції."""
    return normal_form(a, tol)[1]


def leading_minors(a: np.ndarray) -> list[float]:
    """Кутові мінори δ₁, …, δₙ ермітової матриці — дійсні, бо det A* = conj det A."""
    a = np.asarray(a, dtype=complex)
    return [float(np.real(np.linalg.det(a[:k, :k]))) for k in range(1, a.shape[0] + 1)]


def jacobi_inertia(a: np.ndarray) -> tuple[int, int]:
    """Метод Якобі: якщо всі δₖ ≠ 0, від'ємний індекс — кількість змін знака в 1, δ₁, …, δₙ."""
    d = [1.0, *leading_minors(a)]
    if any(abs(v) < 1e-12 for v in d):
        raise ValueError("є нульовий кутовий мінор")
    neg = sum(1 for u, v in itertools.pairwise(d) if u * v < 0)
    return len(d) - 1 - neg, neg


def sylvester_pd(a: np.ndarray) -> bool:
    """Критерій Сильвестра: ермітова q додатно визначена ⇔ усі δₖ > 0."""
    return all(v > 0 for v in leading_minors(a))


def gram_schmidt_jacobi(a: np.ndarray) -> np.ndarray:
    """Ортогоналізація базису відносно α (усі δₖ ≠ 0): C верхньотрикутна з одиницями на діагоналі,
    C*AC = diag(δ₁, δ₂/δ₁, …)."""
    a = np.asarray(a, dtype=complex)
    n = a.shape[0]
    c = np.eye(n, dtype=complex)
    for k in range(1, n):
        # fₖ = eₖ − Σ_{i<k} α(fᵢ, eₖ)/α(fᵢ, fᵢ) fᵢ
        for i in range(k):
            fi = c[:, i]
            coef = sesq(a, fi, np.eye(n)[:, k]) / sesq(a, fi, fi)
            c[:, k] -= coef * fi
    return c


# ── ермітів простір: ℂⁿ і функції на [0, 1] (с. 232–233) ─────────────────────


def inner(x: np.ndarray, y: np.ndarray) -> complex:
    """(x, y) = x̄₁y₁ + … + x̄ₙyₙ (приклад 1)."""
    return complex(np.vdot(np.asarray(x, dtype=complex), np.asarray(y, dtype=complex)))


def norm(x: np.ndarray) -> float:
    return math.sqrt(max(inner(x, x).real, 0.0))


def is_unitary(c: np.ndarray, tol: float = 1e-10) -> bool:
    """C*C = E (стовпці ортонормовані)."""
    c = np.asarray(c, dtype=complex)
    return bool(np.allclose(star(c) @ c, np.eye(c.shape[1]), atol=tol))


def unitary_rows(c: np.ndarray, tol: float = 1e-10) -> bool:
    """Другий спосіб задачі 1: CC* = E (рядки ортонормовані)."""
    c = np.asarray(c, dtype=complex)
    return bool(np.allclose(c @ star(c), np.eye(c.shape[0]), atol=tol))


def su2(a: complex, b: complex, phi: float = 0.0) -> np.ndarray:
    """Загальна унітарна 2×2: [[a, b], [−e^{iφ} b̄, e^{iφ} ā]] при |a|² + |b|² = 1; det = e^{iφ}."""
    e = complex(math.cos(phi), math.sin(phi))
    return np.array([[a, b], [-e * np.conj(b), e * np.conj(a)]], dtype=complex)


def projection(x: np.ndarray, orth_basis: Sequence[np.ndarray]) -> np.ndarray:
    """pr_U x = Σ (eᵢ, x)/(eᵢ, eᵢ) eᵢ для ортогонального базису U."""
    x = np.asarray(x, dtype=complex)
    out = np.zeros_like(x)
    for e in orth_basis:
        e = np.asarray(e, dtype=complex)
        out = out + inner(e, x) / inner(e, e) * e
    return out


def projection_wrong_order(x: np.ndarray, orth_basis: Sequence[np.ndarray]) -> np.ndarray:
    """«Наївна» формула (29) з (x, eᵢ) — дає спряжені коефіцієнти, тобто не проєкцію."""
    x = np.asarray(x, dtype=complex)
    out = np.zeros_like(x)
    for e in orth_basis:
        e = np.asarray(e, dtype=complex)
        out = out + inner(x, e) / inner(e, e) * e
    return out


def gram_schmidt(vectors: Sequence[np.ndarray]) -> list[np.ndarray]:
    """fₖ = eₖ − pr_{⟨f₁..fₖ₋₁⟩} eₖ у ℂⁿ (ортогональний, не нормований)."""
    out: list[np.ndarray] = []
    for v in vectors:
        v = np.asarray(v, dtype=complex)
        out.append(v - projection(v, out) if out else v.copy())
    return out


def realify(x: np.ndarray) -> np.ndarray:
    """ℂⁿ → ℝ²ⁿ: (Re x, Im x)."""
    x = np.asarray(x, dtype=complex)
    return np.concatenate([x.real, x.imag])


def symplectic_part(x: np.ndarray, y: np.ndarray) -> float:
    """Im (x, y) — кососиметрична дійсна форма на ℝ²ⁿ (Re (x, y) — евклідів добуток)."""
    return inner(x, y).imag


def fourier_coefficient(f: Callable, k: int) -> complex:
    """(e_k, f) = ∫₀¹ e^{−2πikx} f(x) dx для ортонормованих e_k = e^{2πikx} у прикладі 2."""
    re = integrate.quad(lambda x: f(x) * math.cos(2 * math.pi * k * x), 0, 1, limit=200)[0]
    im = -integrate.quad(lambda x: f(x) * math.sin(2 * math.pi * k * x), 0, 1, limit=200)[0]
    return complex(re, im)


def fourier_distance_sq(f: Callable, n: int) -> float:
    """ρ(f, T_N)² = |f|² − Σ_{|k|≤N} |(e_k, f)|² (теорема 5.2 у ермітовому просторі)."""
    nf = integrate.quad(lambda x: abs(f(x)) ** 2, 0, 1, limit=200)[0]
    return nf - sum(abs(fourier_coefficient(f, k)) ** 2 for k in range(-n, n + 1))


def pauli() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """σₓ, σ_y, σ_z — ермітові й унітарні."""
    return (
        np.array([[0, 1], [1, 0]], complex),
        np.array([[0, -1j], [1j, 0]], complex),
        np.array([[1, 0], [0, -1]], complex),
    )


def bloch_vector(psi: np.ndarray) -> np.ndarray:
    """Стан кубіта ψ = (a, b) ∈ ℂ², |ψ| = 1 ↦ (2 Re āb, 2 Im āb, |a|² − |b|²) ∈ S²."""
    a, b = np.asarray(psi, dtype=complex) / norm(psi)
    ab = np.conj(a) * b
    return np.array([2 * ab.real, 2 * ab.imag, abs(a) ** 2 - abs(b) ** 2])


def transition_probability(psi: np.ndarray, phi: np.ndarray) -> float:
    """|(ψ, φ)|² для нормованих станів = (1 + ⟨b_ψ, b_φ⟩)/2 (через вектори Блоха)."""
    return abs(inner(psi, phi)) ** 2 / (norm(psi) ** 2 * norm(phi) ** 2)


def rz(theta: float) -> np.ndarray:
    """Унітарний гейт exp(−iθσ_z/2) — поворот сфери Блоха на θ навколо осі z."""
    return np.diag(
        [
            complex(math.cos(theta / 2), -math.sin(theta / 2)),
            complex(math.cos(theta / 2), math.sin(theta / 2)),
        ]
    )
