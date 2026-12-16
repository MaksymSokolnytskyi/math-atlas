"""Формула Тейлора й екстремуми (Шварц, III §7).

Тейлор через симетричні m-лінійні форми (III, 7; 1₂, 2, 10) і мультиіндекси (III, 7; 14),
поляризація (лема до теореми 21₂), формула Фаа ді Бруно (теорема 21₃), класифікація критичних
точок (теорема 24 і шість випадків для двох змінних).
"""

from __future__ import annotations

from collections.abc import Callable
from itertools import product
from math import factorial

import numpy as np

from mathkit.core.derivatives import multilinear_eval
from mathkit.core.multiindex import mfactorial, mpower


def taylor_poly(tensors: list[np.ndarray], h) -> float | np.ndarray:
    """Σ_{k=0}^m f^{(k)}(x)/k! · h^k, де tensors[k] — f^{(k)}(x) як k-вимірний масив (tensors[0] — f(x))."""
    h = np.asarray(h, dtype=float)
    return sum(multilinear_eval(t, *([h] * k)) / factorial(k) for k, t in enumerate(tensors))


def taylor_poly_multi(partials: dict[tuple, float], h) -> float:
    """Права частина (III, 7; 14): Σ_{|p| ≤ m} D^p f(x) · h^p / p!."""
    return float(sum(v * mpower(h, p) / mfactorial(p) for p, v in partials.items()))


def lagrange_bound(sup_norm: float, h_norm: float, m: int) -> float:
    """Оцінка (III, 7; 2): M‖h‖^{m+1}/(m+1)!."""
    return sup_norm * h_norm ** (m + 1) / factorial(m + 1)


def perms_with_repetition(p) -> int:
    """γ_p = k!/p! (III, 7; 15) — кількість відображень {1..k} → {1..n} з |j⁻¹(i)| = pᵢ."""
    return factorial(int(sum(p))) // mfactorial(p)


def count_maps(p) -> int:
    """γ_p прямим перебором відображень j: {1..k} → {1..n} (для перевірки (III, 7; 15))."""
    n, k = len(p), int(sum(p))
    target = tuple(int(x) for x in p)
    return sum(
        1 for j in product(range(n), repeat=k) if tuple(j.count(i) for i in range(n)) == target
    )


def polarize(form: Callable, vectors) -> float:
    """Відновлює A(X₁, …, X_k) за діагоналлю X ↦ A X^k (лема до теореми 21₂):
    A(X₁, …, X_k) = 1/(k! 2^k) Σ_{ε ∈ {±1}^k} ε₁…ε_k · A(Σ εᵢXᵢ)^k."""
    vs = [np.asarray(v, dtype=float) for v in vectors]
    k = len(vs)
    total = 0.0
    for eps in product((1, -1), repeat=k):
        total += float(np.prod(eps)) * form(sum(e * v for e, v in zip(eps, vs, strict=True)))
    return total / (factorial(k) * 2**k)


def faa_di_bruno(f_derivs: list[float], g_derivs: list[float], m: int) -> float:
    """h^{(m)}(a) для h = g∘f за (III, 7; 13₃).

    f_derivs[p] = f^{(p)}(a) (p ≥ 1, f_derivs[0] ігнорується), g_derivs[q] = g^{(q)}(f(a)).
    Сума по (k₁, …, k_m) з k₁ + 2k₂ + … + m·k_m = m.
    """
    total = 0.0

    def rec(i: int, rest: int, ks: list[int]):
        nonlocal total
        if i > m:
            if rest == 0:
                denom = 1
                term = g_derivs[sum(ks)]
                for p, kp in enumerate(ks, start=1):
                    denom *= factorial(kp) * factorial(p) ** kp
                    term *= f_derivs[p] ** kp
                total += factorial(m) // denom * term  # m!/denom — кількість розбиттів, ціле
            return
        for kp in range(rest // i + 1):
            rec(i + 1, rest - i * kp, [*ks, kp])

    rec(1, m, [])
    return total


def bell_terms(m: int) -> int:
    """Кількість доданків у (III, 7; 13₃) — число розбиттів m."""
    count = 0

    def rec(i: int, rest: int):
        nonlocal count
        if i > m:
            count += rest == 0
            return
        for kp in range(rest // i + 1):
            rec(i + 1, rest - i * kp)

    rec(1, m)
    return count


def classify_quadratic(hess: np.ndarray, tol: float = 1e-12) -> str:
    """Класифікація за формою f''(a)X² (теорема 24, m = 2):
    'max', 'min' (строгі), 'saddle', 'degenerate-max', 'degenerate-min', 'zero'."""
    w = np.linalg.eigvalsh(np.asarray(hess, dtype=float))
    if np.all(np.abs(w) <= tol):
        return "zero"
    if np.all(w < -tol):
        return "max"
    if np.all(w > tol):
        return "min"
    if np.any(w > tol) and np.any(w < -tol):
        return "saddle"
    return "degenerate-max" if np.all(w <= tol) else "degenerate-min"


def schwartz_case(r: float, s: float, t: float, tol: float = 1e-12) -> int:
    """Номер випадку 1–6 зі с. 291–292 для форми rX² + 2sXY + tY² (III, 7; 42)."""
    d = r * t - s * s
    if abs(r) <= tol and abs(s) <= tol and abs(t) <= tol:
        return 6
    if d > tol:
        return 1 if r < 0 else 2
    if d < -tol:
        return 3
    return 4 if (r < 0 or t < 0) else 5


def wild_example(x, m: int = 1):
    """f = x^{m+1} sin(1/x^{m+1}), f(0) = 0 — розклад (III, 7; 12₄) з L_k = 0 є, f'' у нулі — ні."""
    x = np.asarray(x, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(x == 0, 0.0, x ** (m + 1) * np.sin(1 / np.where(x == 0, 1, x) ** (m + 1)))


def wild_derivative(x, m: int = 1):
    """f'(x) = (m+1)x^m sin(1/x^{m+1}) − (m+1)/x · cos(1/x^{m+1}) при x ≠ 0, f'(0) = 0."""
    x = np.asarray(x, dtype=float)
    xs = np.where(x == 0, 1.0, x)
    u = 1 / xs ** (m + 1)
    val = (m + 1) * xs**m * np.sin(u) - (m + 1) / xs * np.cos(u)
    return np.where(x == 0, 0.0, val)
