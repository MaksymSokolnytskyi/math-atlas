"""Елементарні функції як відображення (Шабат, ч. 1, §3, пп. 11–13 і задачі): функція Жуковського, експонента,
синус і тангенс; числа з i² = +1; перестановка умовно збіжного комплексного ряду."""

from __future__ import annotations

import numpy as np


def zhukovsky(z) -> np.ndarray:
    return (z + 1 / z) / 2


def zhukovsky_outer(w) -> np.ndarray:
    """Обернена гілка: зовнішність відрізка [−1, 1] → |z| > 1."""
    w = np.asarray(w, dtype=complex)
    root = np.sqrt(w - 1) * np.sqrt(w + 1)
    z = w + root
    return np.where(np.abs(z) < 1, w - root, z)


def unroll(z, s: float) -> np.ndarray:
    """(e^{sz} − 1)/s: при s → 0 тотожне відображення, при s = 1 — e^z − 1."""
    return (
        np.expm1(s * np.asarray(z, dtype=complex)) / s if s > 1e-9 else np.asarray(z, dtype=complex)
    )


# ── Числа x + iy з i² = +1 (задача 1): у координатах p = x + y, q = x − y множення покомпонентне ─


def split_pair(z) -> tuple[np.ndarray, np.ndarray]:
    z = np.asarray(z, dtype=complex)
    return z.real + z.imag, z.real - z.imag


def split_join(p, q) -> np.ndarray:
    return (np.asarray(p) + q) / 2 + 1j * (np.asarray(p) - q) / 2


def split_product(z, w) -> np.ndarray:
    (a, b), (c, d) = split_pair(z), split_pair(w)
    return split_join(a * c, b * d)


def split_modulus(z) -> np.ndarray:
    p, q = split_pair(z)
    return np.sqrt(np.abs(p * q))


def split_lift(f, z) -> np.ndarray:
    """Функція дійсної змінної, застосована до обох координат: e^{*z}, sin* z, z∗z."""
    p, q = split_pair(z)
    return split_join(f(p), f(q))


# ── Перестановка ряду (задача 9) ────────────────────────────────────────────────────────────


def heavy_subset(terms: np.ndarray) -> np.ndarray:
    """Позначає члени, майже напрямлені вздовж додатної осі: блоками з Σ Re ≈ 1 у щораз вужчих кутах 1/k²."""
    chosen = np.zeros(len(terms), dtype=bool)
    k, total = 1, 0.0
    for n, a in enumerate(terms):
        if a.real > 0 and abs(a.imag) <= a.real / k**2:
            chosen[n] = True
            total += a.real
            if total >= 1:
                k, total = k + 1, 0.0
    return chosen


def rearrange_to(terms: np.ndarray, target: float, count: int) -> np.ndarray:
    """Часткові суми перестановки, чия дійсна частина прямує до target; уявна — до уявної частини суми ряду."""
    mask = heavy_subset(terms)
    push, rest = iter(terms[mask]), iter(terms[~mask])
    out, total = [], 0j
    for _ in range(count):
        total += next(push) if total.real <= target else next(rest)
        out.append(total)
    return np.array(out)


def curve_turning(f1, f2, r: float, t) -> np.ndarray:
    """1 + Re(z f″/f′) на колі |z| = r: швидкість повороту дотичної до образу кола (задача 5)."""
    z = r * np.exp(1j * np.asarray(t))
    return 1 + (z * f2(z) / f1(z)).real


def chain(*steps):
    """Композиція зліва направо."""

    def run(z):
        for step in steps:
            z = step(z)
        return z

    return run


def sine_steps():
    """sin z = Жуковський(−i·e^{iz}), п. 13."""
    return (lambda z: 1j * z, np.exp, lambda z: z / 1j, zhukovsky)


def tangent_steps():
    """tg z = −i(e^{2iz} − 1)/(e^{2iz} + 1)."""
    return (lambda z: 2j * z, np.exp, lambda z: -1j * (z - 1) / (z + 1))
