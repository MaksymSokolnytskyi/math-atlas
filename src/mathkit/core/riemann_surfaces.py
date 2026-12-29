"""Ріманові поверхні (Шабат, ч. 1, §9): рід за перестановками листів, двократний період еліптичного синуса,
конформний тор; прикладне — тінь екрана (Зоммерфельд), маятник в уявному часі, мозаїка на торі, клітини-ґратки."""

from __future__ import annotations

import math

import numpy as np
from scipy.special import ellipj, ellipk, erfc

# ── листи й рід ─────────────────────────────────────────────────────────────────────────────


def cycle_count(p) -> int:
    seen, count = set(), 0
    for k in range(len(p)):
        if k not in seen:
            count += 1
            while k not in seen:
                seen.add(k)
                k = p[k]
    return count


def connected(perms) -> bool:
    """Чи з кожного листа можна перейти на кожен."""
    reached, front = {0}, [0]
    while front:
        k = front.pop()
        for p in perms:
            if p[k] not in reached:
                reached.add(p[k])
                front.append(p[k])
    return len(reached) == len(perms[0])


def genus(perms) -> int:
    """Рід поверхні за перестановками листів в усіх точках розгалуження (разом із нескінченністю):
    2 − 2g = 2n − Σ (n − кількість циклів)."""
    n = len(perms[0])
    if not connected(perms):
        raise ValueError("поверхня розпадається на частини")
    euler = 2 * n - sum(n - cycle_count(p) for p in perms)
    return (2 - euler) // 2


# ── тінь екрана ─────────────────────────────────────────────────────────────────────────────


def sheet_wave(k: float, r, angle):
    """Хвиля на двократній поверхні з точкою розгалуження на краю екрана: розв'язок рівняння Гельмгольца
    з періодом 4π за кутом; на першому листі це плоска хвиля з напрямку angle = 0 плюс дифракція."""
    s = np.sqrt(2 * k * np.asarray(r)) * np.cos(np.asarray(angle) / 2)
    return np.exp(-1j * k * r * np.cos(angle)) * erfc(-np.exp(-0.25j * np.pi) * s) / 2


def behind_screen(k: float, r, angle, source: float):
    """Поле біля твердого екрана (промінь angle = 0; простір 0 < angle < 2π), хвиля приходить з напрямку source."""
    return sheet_wave(k, r, angle - source) + sheet_wave(k, r, angle + source)


# ── маятник ─────────────────────────────────────────────────────────────────────────────────


def pendulum_periods(amplitude: float) -> tuple[float, float]:
    """Дійсний період і модуль уявного (час — в одиницях √(l/g))."""
    m = math.sin(amplitude / 2) ** 2
    return 4 * ellipk(m), 4 * ellipk(1 - m)


def jacobi_sn(z, m: float) -> np.ndarray:
    """sn(x + iy | m) через дійсні функції."""
    z = np.asarray(z, dtype=complex)
    s, c, d, _ = ellipj(z.real, m)
    s1, c1, d1, _ = ellipj(z.imag, 1 - m)
    return (s * d1 + 1j * c * d * s1 * c1) / (c1**2 + m * s**2 * s1**2)


# ── тор ─────────────────────────────────────────────────────────────────────────────────────


def torus_height(big: float, small: float, psi) -> np.ndarray:
    """η(ψ) = ∫₀^ψ r dt/(R + r cos t), ψ ∈ [−π, π]: разом із ξ = φ дає конформну карту тора."""
    psi, root = np.asarray(psi, dtype=float), math.sqrt(big**2 - small**2)
    return (
        2
        * small
        / root
        * np.arctan2(
            math.sqrt(big - small) * np.sin(psi / 2), math.sqrt(big + small) * np.cos(psi / 2)
        )
    )


def torus_angle(big: float, small: float, eta) -> np.ndarray:
    """Обернена функція ψ(η)."""
    root = math.sqrt(big**2 - small**2)
    a = np.asarray(eta, dtype=float) * root / (2 * small)
    return 2 * np.arctan2(math.sqrt(big + small) * np.sin(a), math.sqrt(big - small) * np.cos(a))


def torus_point(big: float, small: float, phi, psi) -> np.ndarray:
    rho = big + small * np.cos(psi)
    return np.stack([rho * np.cos(phi), rho * np.sin(phi), small * np.sin(psi)], -1)


# ── клітини-ґратки ──────────────────────────────────────────────────────────────────────────

HEX = np.array([1, np.exp(1j * np.pi / 3)])


def phases(z, scale: float) -> np.ndarray:
    """Координати точки на торі C/Λ, Λ — шестикутна ґратка з кроком scale; кожна в [0, 1)."""
    z = np.asarray(z) / scale
    b = z.imag / HEX[1].imag
    return np.stack([z.real - b * HEX[1].real, b], -1) % 1


def decode(seen: np.ndarray, scales, places: np.ndarray) -> complex:
    """Місце з places, фази якого найближчі до побачених (по одному рядку на модуль)."""
    cost = 0.0
    for row, scale in zip(seen, scales, strict=True):
        cost = cost + (1 - np.cos(2 * np.pi * (phases(places, scale) - row))).sum(-1)
    return places[cost.argmin()]
