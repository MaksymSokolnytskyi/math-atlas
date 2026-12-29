"""Ряди Лорана й лишки (Шабат, §6): коефіцієнти на колі, ряд дробу в кожному кільці; відлуння і двобічний обернений
фільтр, рівень домішки в ланцюжку атомів, довжина черги, спектр частотної модуляції. Коефіцієнти на колі — `residues.laurent`."""

from __future__ import annotations

import math

import numpy as np

from mathkit.core.residues import laurent


def ring_series(poles, residues, radius: float, low: int, high: int) -> np.ndarray:
    """Коефіцієнти Лорана за степенями z суми Σ res/(z − pole) у кільці, де лежить коло |z| = radius."""
    n = np.arange(low, high + 1)
    out = np.zeros(len(n), dtype=complex)
    for p, c in zip(poles, residues, strict=True):
        side = n <= -1 if abs(p) < radius else n >= 0
        out[side] += (c if abs(p) < radius else -c) * complex(p) ** (-n[side] - 1.0)
    return out


# ── багатопроменевий сигнал ─────────────────────────────────────────────────────────────────


def two_sided_inverse(taps, ahead: int, behind: int, points: int = 4096) -> np.ndarray:
    """Ваги xₙ = Σ h[m]·y[n+m], m = −behind…ahead: ряд Лорана 1/H(z) у кільці навколо |z| = 1, H = Σ taps_k z^{−k}."""
    taps = np.asarray(taps, dtype=float)
    k = np.arange(len(taps))
    orders = np.arange(-behind, ahead + 1)
    return laurent(lambda z: 1 / (taps * z[:, None] ** -k).sum(-1), 0, 1.0, orders, points).real


def causal_inverse(taps, y) -> np.ndarray:
    """Розв'язує те саме рівняння рекурентно, лише з минулого: зовнішнє кільце."""
    x = np.zeros(len(y))
    for n in range(len(y)):
        x[n] = (y[n] - sum(taps[k] * x[n - k] for k in range(1, min(len(taps), n + 1)))) / taps[0]
    return x


# ── домішка в ланцюжку атомів ───────────────────────────────────────────────────────────────


def bound_level(strength: float) -> tuple[float, float]:
    """Рівень домішки E = √(4 + V²) (V > 0) і множник спадання хвильової функції z₀ = (E − V)/2."""
    energy = math.sqrt(4 + strength**2)
    return energy, (energy - strength) / 2


def chain(size: int, strength: float) -> np.ndarray:
    """Матриця ланцюжка з 2·size + 1 атомів: перескок 1, домішка V посередині."""
    h = np.diag(np.ones(2 * size), 1) + np.diag(np.ones(2 * size), -1)
    h[size, size] = strength
    return h


# ── черга ───────────────────────────────────────────────────────────────────────────────────


def queue_distribution(rate: float, batch: int, size: int = 2000) -> np.ndarray:
    """Стаціонарний розподіл черги Q' = max(Q − 1, 0) + A; A — пуассонова кількість пачок (rate) по batch запитів."""
    a = np.zeros(size)
    term = math.exp(-rate)
    for k in range(0, (size - 1) // batch + 1):
        a[k * batch] = term
        term *= rate / (k + 1)
    q = np.zeros(size)
    q[0] = 1 - rate * batch
    for n in range(size - 1):  # баланс: q_n = a_n q₀ + Σ_{j=1}^{n+1} a_{n+1−j} q_j
        q[n + 1] = (q[n] - a[n] * q[0] - (a[n:0:-1] * q[1 : n + 1]).sum()) / a[0]
        if q[n + 1] < 1e-14:
            q[n + 1] = 0
            break
    return q


def queue_pole(rate: float, batch: int) -> float:
    """Найближчий полюс твірної функції: корінь z = exp(rate·(z^batch − 1)), z > 1."""
    low, high = 1.0, 2.0
    g = lambda z: rate * (z**batch - 1) - math.log(z)  # noqa: E731
    while g(high) < 0:
        high *= 2
    low = (1 / (rate * batch)) ** (1 / batch)  # тут g найменша
    for _ in range(80):
        mid = (low + high) / 2
        low, high = (mid, high) if g(mid) < 0 else (low, mid)
    return low


def queue_tail(rate: float, batch: int, n) -> np.ndarray:
    """P(Q ≥ n) за одним лишком у найближчому полюсі."""
    z = queue_pole(rate, batch)
    return (
        (1 - rate * batch) * z / (rate * batch * z**batch - 1) * z ** (-np.asarray(n, dtype=float))
    )


# ── частотна модуляція ──────────────────────────────────────────────────────────────────────


def side_lines(index: float, top: int) -> np.ndarray:
    """J₀(β), …, J_top(β): коефіцієнти Лорана функції exp(β(z − 1/z)/2) — амплітуди ліній у спектрі ЧМ-сигналу."""
    return laurent(lambda z: np.exp(index * (z - 1 / z) / 2), 0, 1.0, range(top + 1), 512).real


def side_bound(index: float, n) -> np.ndarray:
    """Найкраща нерівність Коші для Jₙ(β), n > β: min_ρ exp(β(ρ − 1/ρ)/2)/ρⁿ."""
    n = np.asarray(n, dtype=float)
    r = (n + np.sqrt(n * n - index * index)) / index  # β(ρ + 1/ρ)/2 = n
    return np.exp(index * (r - 1 / r) / 2 - n * np.log(r))


def occupied(index: float, share: float) -> int:
    """Скільки бічних ліній з кожного боку потрібно, щоб зібрати таку частку потужності."""
    j = side_lines(index, int(index) + 60) ** 2
    power = j[0] + 2 * np.concatenate([[0], np.cumsum(j[1:])])
    return int(np.argmax(power >= share))
