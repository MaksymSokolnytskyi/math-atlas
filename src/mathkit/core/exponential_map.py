"""Експоненційне відображення (Вінберг, гл. 12 §2) і його обернене.

* `log_series`, `power_limit` — логарифм рядом і границя g(1/n)ⁿ;
* `skew`, `turn` — вектор кутової швидкості як матриця і поворот exp;
* `plane_matrix`, `subgroup_curve` — зріз групи SL₂(ℝ) у вигляді однопорожнинного гіперболоїда;
* `generator` — матриця інтенсивностей марковського ланцюга, log P;
* `log_mean` — середнє додатно визначених матриць через логарифм;
* `apparent_turn` — який поворот бачить камера для фігури з симетрією порядку m.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np

from mathkit.core.constant_ode import expm


def log_series(g, terms: int = 200):
    """log g = Σ (−1)^{n−1}(g − E)ⁿ/n, коли ‖g − E‖ < 1."""
    x = np.asarray(g) - np.eye(len(g))
    out, power = np.zeros_like(x), np.eye(len(g))
    for n in range(1, terms + 1):
        power = power @ x
        out = out + (-1) ** (n - 1) * power / n
    return out


def power_limit(curve: Callable, n: int):
    """g(1/n)ⁿ — наближення до exp g′(0)."""
    return np.linalg.matrix_power(np.asarray(curve(1 / n)), n)


def skew(w):
    """Матриця X, для якої Xv = w × v."""
    x, y, z = w
    return np.array([[0.0, -z, y], [z, 0, -x], [-y, x, 0]])


def turn(w):
    return expm(skew(w))


def plane_matrix(p, q, s):
    """[[p + q, −s], [s, p − q]]: визначник p² − q² + s²."""
    return np.array([[p + q, -s], [s, p - q]])


def subgroup_curve(q: float, s: float, times):
    """exp t(qσ + sJ) у координатах (p, q, s); слід дорівнює 2p."""
    out = []
    for t in times:
        g = expm(t * plane_matrix(0.0, q, s))
        out.append((np.trace(g) / 2, (g[0, 0] - g[1, 1]) / 2, g[1, 0]))
    return np.array(out)


def generator(p):
    """log P для діагоналізовної матриці з додатними власними значеннями."""
    values, basis = np.linalg.eig(np.asarray(p, float))
    if np.any(values.real <= 0) or np.abs(values.imag).max() > 1e-12:
        raise ValueError("потрібні додатні власні значення")
    return (basis @ np.diag(np.log(values.real)) @ np.linalg.inv(basis)).real


def _symmetric(a, f: Callable):
    values, basis = np.linalg.eigh(a)
    return basis @ np.diag(f(values)) @ basis.T


def log_mean(a, b, t: float = 0.5):
    """exp((1 − t) log a + t log b) для додатно визначених a, b."""
    return _symmetric((1 - t) * _symmetric(a, np.log) + t * _symmetric(b, np.log), np.exp)


def apparent_turn(turns, order: int):
    """Частка оберту за кадр, яку видно: найближча до нуля з точністю до 1/order."""
    return (np.asarray(turns, float) + 0.5 / order) % (1 / order) - 0.5 / order


def survival(ratio, split: float = 2.5e-3, mixing: float = np.pi / 4):
    """Імовірність, що нейтрино не змінило сорту; ratio — L/E у км/ГеВ, split — різниця m² в еВ²."""
    phase = 2 * 1.267 * split
    h = np.array(
        [[-np.cos(2 * mixing), np.sin(2 * mixing)], [np.sin(2 * mixing), np.cos(2 * mixing)]]
    )
    values, basis = np.linalg.eigh(phase / 2 * h)
    waves = np.exp(-1j * np.multiply.outer(np.asarray(ratio, float), values))
    return np.abs((waves * basis[0] ** 2).sum(-1)) ** 2
