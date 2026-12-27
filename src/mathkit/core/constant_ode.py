"""Лінійні рівняння зі сталими коефіцієнтами (Шварц, т. 2, гл. V §4): експонента (2), корені й многочлени
(23), (44), формула Гевісайда (59), обмеженість (теорема 21); стійкість схем, нормальні коливання."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np

Roots = Sequence[tuple[complex, int]]


def expm(a, scale: int = 0) -> np.ndarray:
    """exp A: ряд (2) для A/2^s і s піднесень до квадрата — (7) з λ = μ."""
    a = np.asarray(a)
    a = a.astype(complex if np.iscomplexobj(a) else float)
    norm = float(np.linalg.norm(a, 2)) if a.size else 0.0
    s = max(scale, math.ceil(math.log2(norm)) + 1 if norm > 0.5 else 0)
    b = a / 2**s
    out = term = np.eye(len(a), dtype=a.dtype)
    for m in range(1, 20):
        term = term @ b / m
        out = out + term
    for _ in range(s):
        out = out @ out
    return out


def poly_from_roots(roots: Roots) -> np.ndarray:
    """L(z) = ∏(z − r_j)^{p_j}, коефіцієнти від старшого."""
    return np.atleast_1d(np.poly([r for r, p in roots for _ in range(p)]))


def companion(coeffs: Sequence[complex]) -> np.ndarray:
    """Матриця системи для z^p + a_{p−1}z^{p−1} + … + a₀ (coeffs від старшого, coeffs[0] = 1)."""
    c = np.asarray(coeffs)
    p = len(c) - 1
    m = np.eye(p, k=1, dtype=c.dtype)
    m[-1] = -c[:0:-1]
    return m


def heaviside(roots: Roots) -> list[tuple[complex, int, complex]]:
    """(59): 1/L(Z) = Σ c_{jk}/(Z − r_j)^{k+1} → [(r_j, k, c_{jk})]. Для кожного кореня —
    ряд Тейлора функції 1/L_j біля r_j: c_{j, p_j−1−n} — його коефіцієнт при (Z − r_j)ⁿ."""
    out = []
    for j, (r, p) in enumerate(roots):
        s = np.zeros(p, complex)
        s[0] = 1
        for i, (q, m) in enumerate(roots):
            if i == j:
                continue
            d = r - q  # 1/(d + w) = Σ (−1)ⁿ wⁿ/d^{n+1}
            g = np.array([(-1) ** n / d ** (n + 1) for n in range(p)])
            for _ in range(m):
                s = np.convolve(s, g)[:p]
        out += [(r, k, complex(s[p - 1 - k])) for k in range(p)]
    return out


def impulse_response(roots: Roots) -> Callable[[np.ndarray], np.ndarray]:
    """η = η_{p−1}: Σ c_{jk} x^k/k! e^{r_j x} (теорема 20)."""
    terms = heaviside(roots)

    def eta(x):
        x = np.asarray(x, float)
        return sum(c * x**k / math.factorial(k) * np.exp(r * x) for r, k, c in terms)

    return eta


def basis_from_eta(derivs: Sequence[np.ndarray], coeffs: Sequence[complex], i: int) -> np.ndarray:
    """(49₂): η_i = η^{(p−1−i)} + a_{p−1}η^{(p−2−i)} + … + a_{i+1}η; derivs[k] = η^{(k)}."""
    p = len(coeffs) - 1
    return sum(coeffs[m] * derivs[p - 1 - i - m] for m in range(p - i))


# ── Стійкість: теорема 21 ──────────────────────────────────────────────────────────────────


def bounded_forward(a, tol: float = 1e-7) -> bool:
    """Чи обмежені при x → +∞ усі розв'язки y' = Ay: Re r ≤ 0, а для Re r = 0 корінь напівпростий."""
    a = np.asarray(a, complex)
    ev = np.linalg.eigvals(a)
    if ev.real.max() > tol:
        return False
    for r in ev[abs(ev.real) <= tol]:
        alg = int(np.sum(abs(ev - r) < 1e-5))
        geo = len(a) - np.linalg.matrix_rank(a - r * np.eye(len(a)), tol=1e-6)
        if geo < alg:
            return False
    return True


def hurwitz_minors(coeffs: Sequence[float]) -> list[float]:
    """Головні мінори матриці Гурвіца для a₀zⁿ + a₁zⁿ⁻¹ + … + a_n, a₀ > 0; усі > 0 ⇔ Re r < 0."""
    n = len(coeffs) - 1
    h = [
        [coeffs[2 * j - i + 1] if 0 <= 2 * j - i + 1 <= n else 0.0 for j in range(n)]
        for i in range(n)
    ]
    return [float(np.linalg.det(np.array(h)[:k, :k])) for k in range(1, n + 1)]


def is_hurwitz(coeffs: Sequence[float]) -> bool:
    return all(m > 0 for m in hurwitz_minors(coeffs))


# ── Коливання ──────────────────────────────────────────────────────────────────────────────


def normal_modes(k) -> tuple[np.ndarray, np.ndarray]:
    """x'' = −Kx, K симетрична додатна: частоти ω = √λ і стовпці — нормальні коливання."""
    lam, v = np.linalg.eigh(np.asarray(k, float))
    return np.sqrt(np.maximum(lam, 0)), v


def chain(n: int, periodic: bool = False) -> np.ndarray:
    """Матриця K ланцюжка n однакових мас на пружинах; кінці закріплені або замкнені в кільце."""
    k = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    if periodic:
        k[0, -1] -= 1
        k[-1, 0] -= 1
    return k


def gain(coeffs: Sequence[float], omega) -> np.ndarray:
    """|1/L(iω)| — амплітуда вимушених коливань під дією cos ωx."""
    return 1 / abs(np.polyval(coeffs, 1j * np.asarray(omega, float)))


def euler_path(a, y0, h: float, n: int, implicit: bool = False) -> np.ndarray:
    """Явна (y + hAy) або неявна ((I − hA)⁻¹y) схема Ейлера."""
    a = np.asarray(a, float)
    e = np.eye(len(a))
    step = np.linalg.inv(e - h * a) if implicit else e + h * a
    out = [np.asarray(y0, float)]
    for _ in range(n):
        out.append(step @ out[-1])
    return np.array(out)
