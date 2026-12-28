"""Оречевлення й комплексифікація: блокові матриці, спряження, розклад дійсного оператора площини на az + bz̄;
обертове поле мотора, гравітаційна лінза, похідна через уявний крок, дзеркальна частота приймача."""

from __future__ import annotations

import cmath
import math
from collections.abc import Callable, Sequence

import numpy as np

# ── Оречевлення ─────────────────────────────────────────────────────────────────────────


def realify(a: np.ndarray) -> np.ndarray:
    """Матриця ᴿA у базисі e₁,…,eₙ, ie₁,…,ieₙ."""
    a = np.asarray(a, dtype=complex)
    return np.block([[a.real, -a.imag], [a.imag, a.real]])


def realify_vector(z: np.ndarray) -> np.ndarray:
    z = np.asarray(z, dtype=complex)
    return np.concatenate([z.real, z.imag])


def structure(n: int) -> np.ndarray:
    """Множення на i після оречевлення; I² = −E."""
    return realify(1j * np.eye(n))


def is_complex_linear(m: np.ndarray, tol: float = 1e-9) -> bool:
    """Дійсний оператор ℝ²ⁿ — оречевлення комплексного ⇔ він комутує з I."""
    i = structure(len(m) // 2)
    return bool(np.abs(m @ i - i @ m).max() <= tol)


def split(m: np.ndarray) -> tuple[complex, complex]:
    """Дійсний оператор площини як az + bz̄."""
    (p, q), (r, s) = np.asarray(m, dtype=float)
    return complex(p + s, r - q) / 2, complex(p - s, r + q) / 2


def join(a: complex, b: complex) -> np.ndarray:
    """Матриця відображення z ↦ az + bz̄."""
    one, i = a + b, 1j * (a - b)
    return np.array([[one.real, i.real], [one.imag, i.imag]])


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def coil_field(currents: Sequence[np.ndarray]) -> np.ndarray:
    """Сумарне поле котушок, рівномірно розставлених по колу."""
    n = len(currents)
    return sum(c * cmath.exp(2j * math.pi * k / n) for k, c in enumerate(currents))


def phase_currents(t: np.ndarray, n: int = 3, order: int = 1) -> list[np.ndarray]:
    """Струми cos(t − 2πk/n); order = −1 — дві фази поміняно місцями."""
    return [np.cos(t - order * 2 * math.pi * k / n) for k in range(n)]


def lens(kappa: float, shear: complex) -> tuple[complex, complex]:
    """Зображення → джерело: (1 − κ)z − γz̄."""
    return complex(1 - kappa), -complex(shear)


def ellipticity(m: np.ndarray) -> complex:
    """(a − b)/(a + b)·e^{2iφ} для еліпса — образу кола під дією m."""
    u, s, _ = np.linalg.svd(m)
    axis = complex(*u[:, 0])
    return (s[0] - s[1]) / (s[0] + s[1]) * axis**2


def complex_step(f: Callable, x: float, h: float = 1e-20) -> float:
    return f(complex(x, h)).imag / h


def receiver(gain: float, skew: float) -> tuple[complex, complex]:
    """Квадратурний приймач: канал Q має підсилення gain і похибку фази skew."""
    w = gain * cmath.exp(1j * skew)
    return (1 + w.conjugate()) / 2, (1 - w) / 2


def image_rejection(gain: float, skew: float) -> float:
    """дБ: у скільки разів слабша дзеркальна частота."""
    a, b = receiver(gain, skew)
    return 20 * math.log10(abs(a) / abs(b))
