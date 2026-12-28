"""Обмотка тора: замкнені й усюди щільні траєкторії, рівномірний розподіл, перші цифри степенів;
троянські астероїди, розклад нічних завдань, решітчасті клітини, перевірка звітності."""

from __future__ import annotations

import math
from itertools import product

import numpy as np

TAU = 2 * math.pi

# ── Тор ───────────────────────────────────────────────────────────────────────────────────


def winding(freq, t: np.ndarray, start=0.0) -> np.ndarray:
    """φ(t) = start + freq·t mod 2π; вісь часу — остання."""
    freq = np.asarray(freq, dtype=float)
    base = np.broadcast_to(np.asarray(start, dtype=float), freq.shape)
    return np.mod(base[:, None] + np.multiply.outer(freq, np.asarray(t, dtype=float)), TAU)


def doughnut(phi: np.ndarray, big: float = 1.0, small: float = 0.42) -> np.ndarray:
    """Точка поверхні бублика з довготою φ₁ і широтою φ₂."""
    r = big + small * np.cos(phi[1])
    return np.stack([r * np.cos(phi[0]), r * np.sin(phi[0]), small * np.sin(phi[1])])


def integer_relation(freq, bound: int, tol: float = 1e-9) -> tuple[int, ...] | None:
    """Найкоротший цілий вектор k ≠ 0, |kᵢ| ≤ bound, з k·freq = 0, або None."""
    best = None
    for k in product(range(-bound, bound + 1), repeat=len(freq)):
        first = next((v for v in k if v), 0)
        if first <= 0 or abs(float(np.dot(k, freq))) > tol:
            continue
        if best is None or sum(v * v for v in k) < sum(v * v for v in best):
            best = k
    return best


def rotation_orbit(alpha: float, n: int, start: float = 0.0) -> np.ndarray:
    """φ, φ + α, …: n точок кола (частки повного оберту)."""
    return np.mod(start + alpha * np.arange(n), 1.0)


def largest_gap(points: np.ndarray) -> float:
    p = np.sort(np.mod(points, 1.0))
    return float(np.max(np.diff(p, append=p[0] + 1)))


def character_average(freq, k, n: int) -> float:
    """|1/n Σ_{j<n} exp(2πi j k·freq)| — сума Вейля."""
    z = np.exp(2j * math.pi * np.arange(n) * float(np.dot(k, freq)))
    return float(abs(z.mean()))


def leading_digits(base: int, count: int) -> np.ndarray:
    """Скільки чисел base⁰, …, base^(count−1) починається з 1, …, 9 (точна арифметика)."""
    out, x = np.zeros(10, dtype=int), 1
    for _ in range(count):
        out[int(str(x)[0])] += 1
        x *= base
    return out[1:]


def benford(digit: int) -> float:
    return math.log10(1 + 1 / digit)


def power_starting_with(prefix: str, base: int = 2, limit: int = 100_000) -> int | None:
    """Найменше n, для якого baseⁿ починається з prefix."""
    lo, hi = math.log10(int(prefix)) % 1.0, math.log10(int(prefix) + 1) % 1.0
    step = math.log10(base)
    for n in range(limit):
        f = (n * step) % 1.0
        near = (lo - 1e-9 <= f < hi + 1e-9) if lo < hi else (f >= lo - 1e-9 or f < hi + 1e-9)
        if near and str(base**n).startswith(prefix):
            return n
    return None


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def trojan_matrix(mu: float) -> np.ndarray:
    """Лінеаризація в точці L₄ обмеженої задачі трьох тіл (обертова система, стан (x, y, ẋ, ẏ))."""
    cross = 3 * math.sqrt(3) / 4 * (1 - 2 * mu)
    return np.array(
        [[0, 0, 1, 0], [0, 0, 0, 1], [0.75, cross, 0, 2], [cross, 2.25, -2, 0]], dtype=float
    )


def trojan_frequencies(mu: float) -> tuple[float, float]:
    """(повільна, швидка) частоти біля L₄; ValueError, якщо μ(1 − μ) ≥ 1/27."""
    q = 27 * mu * (1 - mu)
    if q >= 1:
        raise ValueError("L₄ нестійка")
    root = math.sqrt(1 - q)
    return math.sqrt((1 - root) / 2), math.sqrt((1 + root) / 2)


def three_body(mu: float):
    """Рух легкого тіла в системі, що обертається з Сонцем (−μ, 0) і планетою (1 − μ, 0)."""

    def field(s):
        x, y, u, v = s
        a = ((x + mu) ** 2 + y**2) ** 1.5
        b = ((x - 1 + mu) ** 2 + y**2) ** 1.5
        return np.stack(
            [
                u,
                v,
                2 * v + x - (1 - mu) * (x + mu) / a - mu * (x - 1 + mu) / b,
                -2 * u + y - (1 - mu) * y / a - mu * y / b,
            ]
        )

    return field


def overlap_share(periods, lengths, starts, t: np.ndarray) -> float:
    """Частка моментів t, коли працюють усі завдання одразу."""
    on = np.ones(len(t), dtype=bool)
    for p, d, s in zip(periods, lengths, starts, strict=True):
        on &= np.mod(t - s, p) < d
    return float(on.mean())


def unique_range(scales, blur: float, top: float, step: float) -> float:
    """Найменша відстань, після якої всі фази x/λᵢ знову ближчі за blur до нуля (спершу мусять розійтися)."""
    x = np.arange(0, top, step)
    phase = np.abs(np.mod(np.divide.outer(x, np.asarray(scales, dtype=float)) + 0.5, 1.0) - 0.5)
    close = np.all(phase < blur, axis=1)
    left = int(np.argmin(close))
    back = np.flatnonzero(close[left:])
    return float(x[left + back[0]]) if len(back) else math.inf


def typical_range(
    modules: int, blur: float, rng, tries: int = 24, smallest: float = 30.0, ratio: float = 1.42
) -> float:
    """Геометричне середнє unique_range для модулів зі злегка зміненими масштабами smallest·ratioⁱ."""
    logs = []
    for _ in range(tries):
        scales = smallest * ratio ** np.arange(modules) * rng.uniform(0.95, 1.05, modules)
        logs.append(math.log(unique_range(scales, blur, 300_000.0, 2.0)))
    return math.exp(float(np.mean(logs)))


def digit_misfit(amounts: np.ndarray) -> tuple[np.ndarray, float]:
    """(частки перших цифр 1…9, χ² щодо закону lg(1 + 1/d); для чесних даних χ² ≈ 8 ± 4)."""
    x = np.abs(np.asarray(amounts, dtype=float))
    first = np.floor(x / 10.0 ** np.floor(np.log10(x)) + 1e-12).astype(int)
    seen = np.bincount(first, minlength=10)[1:10]
    want = np.array([benford(d) for d in range(1, 10)]) * len(x)
    return seen / len(x), float(np.sum((seen - want) ** 2 / want))
