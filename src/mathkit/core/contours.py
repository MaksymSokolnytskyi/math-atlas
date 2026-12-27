"""Обчислення інтегралів лишками (Шварц VII, §5): раціональні дроби на прямій, множник e^{iαx},
степені на півосі; рухоме навантаження на балці, рівняння Абеля, обмін частинкою, модель Курамото."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np


def _simple_residues(p, q, factor: Callable) -> tuple[np.ndarray, np.ndarray]:
    a = np.roots(q).astype(complex)
    return a, np.polyval(p, a) / np.polyval(np.polyder(np.poly1d(q)), a) * factor(a)


def line_integral(p, q, alpha: float = 0.0, tol: float = 1e-9) -> complex:
    """Головне значення ∫ P/Q·e^{iαx} dx по ℝ (теореми 32 і 34); корені Q прості."""
    a, res = _simple_residues(p, q, lambda z: np.exp(1j * alpha * z))
    up, down = res[a.imag > tol].sum(), res[a.imag < -tol].sum()
    on = res[np.abs(a.imag) <= tol].sum()
    if alpha > 0:
        return 2j * np.pi * (up + on / 2)
    if alpha < 0:
        return -2j * np.pi * (down + on / 2)
    return 1j * np.pi * (up - down)


def power(z, alpha: complex, log_power: int = 0) -> np.ndarray:
    """z^α (ln z)^m, вітка 0 < arg z < 2π."""
    log = np.log(np.abs(z)) + 1j * np.mod(np.angle(z), 2 * np.pi)
    return np.exp(alpha * log) * log**log_power


def half_line_integral(p, q, alpha: complex) -> complex:
    """∫₀^∞ P/Q·x^α dx (теореми 35 і 36); корені Q прості й не лежать на x ≥ 0."""
    whole = abs(alpha - round(np.real(alpha))) < 1e-12
    total = _simple_residues(p, q, lambda z: power(z, alpha, int(whole)))[1].sum()
    return -total if whole else 2j * np.pi * total / (1 - np.exp(2j * np.pi * alpha))


# ── Рухоме навантаження ─────────────────────────────────────────────────────────────────────


def beam_poles(speed: float, damping: float = 0.0) -> np.ndarray:
    """Нулі k⁴ − 2c²k² − 2iγck + 1: хвилі, що стоять у системі поїзда."""
    return np.roots([1, 0, -2 * speed**2, -2j * damping * speed, 1])


def deflection(x, speed: float, damping: float = 0.0) -> np.ndarray:
    """Прогин рейки під зосередженою силою, що рухається праворуч зі швидкістю c (критична — 1)."""
    q = [1, 0, -2 * speed**2, -2j * damping * speed, 1]
    return np.array([line_integral([1], q, s or 1e-12).real / (2 * np.pi) for s in np.ravel(x)])


# ── Рівняння Абеля ──────────────────────────────────────────────────────────────────────────


def _arc_rule(count: int) -> tuple[np.ndarray, np.ndarray]:
    t, w = np.polynomial.legendre.leggauss(count)
    phi = (t + 1) * np.pi / 4
    return np.sin(phi) ** 2, w * np.pi / 4 * np.sin(phi)


def descent_time(slope: Callable, height, g: float = 9.81, count: int = 200) -> np.ndarray:
    """Час спуску з висоти h гіркою, у якої довжина дуги від дна має похідну slope(y) = ds/dy."""
    y, w = _arc_rule(count)
    h = np.atleast_1d(np.asarray(height, float))
    return 2 * np.sqrt(h / (2 * g)) * (slope(h[:, None] * y) @ w)


def arc_from_times(times: Callable, height, g: float = 9.81, count: int = 200) -> np.ndarray:
    """Обернена задача Абеля: довжина дуги до висоти H за часами спуску T(h)."""
    y, w = _arc_rule(count)
    h = np.atleast_1d(np.asarray(height, float))
    return 2 * np.sqrt(2 * g * h) / np.pi * (times(h[:, None] * y) @ w)


# ── Обмін частинкою ─────────────────────────────────────────────────────────────────────────


def exchange(r, mass: float) -> np.ndarray:
    """Потенціал поля маси m від точкового джерела: (2π)^{-3}∫ e^{ik·r}/(k²+m²) d³k через лишки."""
    r = np.asarray(r, float)
    flat = [line_integral([1, 0], [1, 0, mass**2], s).imag for s in r.ravel()]
    return np.reshape(flat, r.shape) / (4 * np.pi**2 * r)


# ── Модель Курамото ─────────────────────────────────────────────────────────────────────────


def cauchy_sample(count: int, width: float) -> np.ndarray:
    """Квантилі розподілу Коші ширини γ — «типова» вибірка без випадковості."""
    return width * np.tan(np.pi * ((np.arange(count) + 0.5) / count - 0.5))


def kuramoto(phases, frequencies, coupling: Callable, dt: float, steps: int) -> np.ndarray:
    """θ̇ = ω + K r sin(ψ − θ), r e^{iψ} — середнє e^{iθ}. Обертання точне, притягання — точний крок."""
    out = [np.asarray(phases, float)]
    for k in range(steps):
        t = out[-1] + frequencies * dt / 2
        z = np.exp(1j * t).mean()
        # притягання: θ̇ = K r sin(ψ−θ) розв'язується точно: tg((θ−ψ)/2) спадає як e^{−K r t}
        d = np.angle(np.exp(1j * (t - np.angle(z))))
        t = np.angle(z) + 2 * np.arctan(np.tan(d / 2) * np.exp(-coupling(k * dt) * abs(z) * dt))
        out.append(t + frequencies * dt / 2)
    return np.array(out)


def order_steady(coupling, width: float) -> np.ndarray:
    """Усталена злагодженість: 0 до порога K = 2γ і √(1 − 2γ/K) після нього."""
    return np.sqrt(np.clip(1 - 2 * width / np.asarray(coupling, float), 0, None))


def order_reduced(r0: float, coupling: Callable, width: float, dt: float, steps: int) -> np.ndarray:
    """ṙ = −γ r + K r (1 − r²)/2 — одне рівняння замість N (лишок у точці −iγ)."""
    out = [r0]
    for k in range(steps):
        r, c = out[-1], coupling(k * dt)
        for _ in range(4):
            mid = r + dt / 8 * (-width * r + c * r * (1 - r * r) / 2)
            r += dt / 4 * (-width * mid + c * mid * (1 - mid * mid) / 2)
        out.append(r)
    return np.array(out)


# ── Орбіта ──────────────────────────────────────────────────────────────────────────────────


def orbit(eccentricity: float, count: int, semiaxis: float = 1.0) -> np.ndarray:
    """count положень планети через рівні проміжки часу; фокус — у нулі (рівняння Кеплера)."""
    m = 2 * np.pi * np.arange(count) / count
    e = m + eccentricity * np.sin(m)
    for _ in range(50):
        e -= (e - eccentricity * np.sin(e) - m) / (1 - eccentricity * np.cos(e))
    b = np.sqrt(1 - eccentricity**2)
    return semiaxis * np.stack([np.cos(e) - eccentricity, b * np.sin(e)], -1)
