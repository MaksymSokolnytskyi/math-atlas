"""Степеневі ряди кількох змінних: підготовча теорема, спряжені радіуси, логарифмічна опуклість.

Застосування: багато однакових згладжувачів, кількість вирівнювань двох послідовностей,
ланцюжок підсилювачів (геометричне програмування), стійкість двовимірного рекурсивного фільтра.
"""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np

# ── підготовча теорема Вейєрштрасса ─────────────────────────────────────────────────────────


def power_sums(f, w, radius: float, top: int, nodes: int = 256) -> np.ndarray:
    """Σ_ν z_ν^μ, μ = 0…top, за нулями z ↦ f(w, z) у крузі |z| < radius: узагальнений принцип аргументу."""
    z = radius * np.exp(2j * np.pi * np.arange(nodes) / nodes)
    values = f(w, z)
    k = np.fft.fftfreq(nodes, 1 / nodes)
    slope = np.fft.ifft(1j * k * np.fft.fft(values))  # df/dt уздовж кола
    return np.array([np.mean(z**m * slope / (1j * values)) for m in range(top + 1)])


def weierstrass(f, w, radius: float, nodes: int = 256) -> np.ndarray:
    """Коефіцієнти многочлена Вейєрштрасса 1, c₁(w), …, c_k(w) — з сум степенів за тотожностями Ньютона."""
    k = round(power_sums(f, w, radius, 0, nodes)[0].real)
    s = power_sums(f, w, radius, k, nodes)
    c = np.zeros(k + 1, dtype=complex)
    c[0] = 1
    for m in range(1, k + 1):
        c[m] = -np.sum(c[:m] * s[m:0:-1]) / m
    return c


# ── область збіжності ───────────────────────────────────────────────────────────────────────


def in_log_hull(corners, point) -> bool:
    """Чи лежить (r₁, r₂) у логарифмічно опуклій оболонці об'єднання бікругів із радіусами corners."""
    from itertools import combinations_with_replacement

    a, p = np.log(np.asarray(corners, dtype=float)), np.log(np.asarray(point, dtype=float))
    t = np.linspace(0, 1, 2001)[:, None]
    return any(
        (((1 - t) * a[i] + t * a[j]) >= p - 1e-12).all(axis=1).any()
        for i, j in combinations_with_replacement(range(len(a)), 2)
    )


def conjugate_radii(count: int = 200):
    """Спряжені радіуси ряду 1/(1 − z₁ − z₂ − z₁z₂): r₁ + r₂ + r₁r₂ = 1."""
    x = np.linspace(1e-4, 1 - 1e-4, count)
    return x, (1 - x) / (1 + x)


# ── багато однакових згладжувачів ───────────────────────────────────────────────────────────


def cascade(x, keep: float, count: int) -> np.ndarray:
    """count разів поспіль y[t] = keep·y[t−1] + (1 − keep)·x[t]."""
    y = np.asarray(x, dtype=float)
    for _ in range(count):
        out, state = np.empty_like(y), 0.0
        for t, value in enumerate(y):
            state = keep * state + (1 - keep) * value
            out[t] = state
        y = out
    return y


def merged(keep: float, count: int) -> np.ndarray:
    """Коефіцієнти (z − keep)^count, кожен правильно округлений до float: однакові на всіх машинах."""
    a = Fraction(keep)
    return np.array([float(math.comb(count, k) * (-a) ** k) for k in range(count + 1)])


def true_poles(c, centre: float) -> np.ndarray:
    """Корені многочлена саме з цими float-коефіцієнтами, коли всі вони купчаться біля centre.

    np.roots додає тут власну похибку, більшу за шукане. Тому зсув z = centre + w робимо точно,
    у дробах, а корені шукаємо в масштабі w, де вони вже далекі один від одного.
    """
    a, q, shifted = Fraction(centre), [Fraction(float(v)) for v in c], []
    while q:
        row = [q[0]]
        for v in q[1:]:
            row.append(row[-1] * a + v)
        shifted.append(row.pop())  # коефіцієнт при наступному степені w
        q = row
    n = len(shifted) - 1
    scale = max(float(abs(v)) ** (1 / (n - k)) for k, v in enumerate(shifted[:-1]))
    if scale == 0:
        return np.full(n, centre, dtype=complex)
    return centre + scale * np.roots(
        [float(shifted[k]) / scale ** (n - k) for k in range(n, -1, -1)]
    )


def expanded(x, keep: float, count: int) -> np.ndarray:
    """Те саме одним рекурентним рівнянням порядку count: многочлен (z − keep)^count розкрито."""
    c = merged(keep, count)[1:]
    y = np.zeros(len(x) + count)
    for t, value in enumerate(x):
        y[t + count] = (1 - keep) ** count * value - c @ y[t : t + count][::-1]
    return y[count:]


# ── вирівнювання двох послідовностей ────────────────────────────────────────────────────────


def alignments(n: int, m: int) -> int:
    """Кількість вирівнювань послідовностей довжин n і m (числа Деланнуа)."""
    row = [1] * (m + 1)
    for _ in range(n):
        new = [1]
        for j in range(1, m + 1):
            new.append(new[-1] + row[j] + row[j - 1])
        row = new
    return row[m]


def balance(n: float, m: float) -> tuple[float, float]:
    """Точка межі r₁ + r₂ + r₁r₂ = 1 з найменшою оцінкою r₁^{−n} r₂^{−m}."""
    d = np.hypot(n, m)
    return (d - m) / n, (d - n) / m


def growth(n: float, m: float) -> float:
    """Логарифм оцінки Коші min r₁^{−n} r₂^{−m}."""
    x, y = balance(n, m)
    return -n * np.log(x) - m * np.log(y)


def random_alignment(n: int, m: int, rng, gap: float = 1.0, pair: float = 1.0) -> np.ndarray:
    """Випадкове вирівнювання з вагами gap за пропуск і pair за пару: шлях від (0, 0) до (n, m)."""
    z = np.zeros((n + 1, m + 1))
    z[0, :] = gap ** np.arange(m + 1)
    for i in range(1, n + 1):
        z[i, 0] = gap * z[i - 1, 0]
        for j in range(1, m + 1):
            z[i, j] = gap * (z[i - 1, j] + z[i, j - 1]) + pair * z[i - 1, j - 1]
    path, i, j = [(n, m)], n, m
    while i or j:
        up = gap * z[i - 1, j] if i else 0.0
        left = gap * z[i, j - 1] if j else 0.0
        both = pair * z[i - 1, j - 1] if i and j else 0.0
        pick = rng.uniform() * (up + left + both)
        if pick < up:
            i -= 1
        elif pick < up + left:
            j -= 1
        else:
            i, j = i - 1, j - 1
        path.append((i, j))
    return np.array(path[::-1])


# ── ланцюжок підсилювачів ───────────────────────────────────────────────────────────────────


def chain_delay(sizes, load: float, wires=0.0, own: float = 1.0) -> float:
    """Затримка ланцюжка: кожен каскад розміру x несе наступний розміру y та дріт w — час own + (y + w)/x."""
    x = np.concatenate([[1.0], sizes, [load]])
    w = np.concatenate([np.broadcast_to(wires, len(sizes)), [0.0]])
    return float(np.sum(own + (x[1:] + w) / x[:-1]))


def best_chain(count: int, load: float, wires=0.0, start=None, steps: int = 60) -> np.ndarray:
    """Найкращі розміри count проміжних каскадів: метод Ньютона в логарифмах, де задача опукла."""
    w = np.broadcast_to(np.asarray(wires, dtype=float), count)
    q = np.log(start) if start is not None else np.linspace(0, np.log(load), count + 2)[1:-1]
    q = np.array(q, dtype=float)

    def parts(q):
        full = np.concatenate([[0.0], q, [np.log(load)]])
        step = np.exp(full[1:] - full[:-1])
        wire = w * np.exp(-full[:-2])
        return step, wire

    def total(q):
        step, wire = parts(q)
        return step.sum() + wire.sum()

    for _ in range(steps):
        step, wire = parts(q)
        drain = np.concatenate([wire[1:], [0.0]])  # дріт за каскадом j навантажує сам каскад j
        grad = step[:-1] - step[1:] - drain
        hess = (
            np.diag(step[:-1] + step[1:] + drain) - np.diag(step[1:-1], 1) - np.diag(step[1:-1], -1)
        )
        move = np.linalg.solve(hess, grad)
        size = 1.0
        while total(q - size * move) > total(q) - 1e-4 * size * grad @ move and size > 1e-10:
            size /= 2
        q = q - size * move
        if np.abs(grad).max() < 1e-11:
            break
    return np.exp(q)


# ── двовимірний рекурсивний фільтр ──────────────────────────────────────────────────────────


def impulse(a: float, b: float, c: float, size: int) -> np.ndarray:
    """Відгук на один піксель: y[m,n] = x[m,n] + a·y[m−1,n] + b·y[m,n−1] + c·y[m−1,n−1]."""
    y = np.zeros((size, size))
    y[0, 0] = 1
    for m in range(size):
        for n in range(size):
            if m:
                y[m, n] += a * y[m - 1, n]
            if n:
                y[m, n] += b * y[m, n - 1]
            if m and n:
                y[m, n] += c * y[m - 1, n - 1]
    return y


def is_stable(a: float, b: float, c: float) -> bool:
    """Знаменник 1 − a·z₁ − b·z₂ − c·z₁z₂ не має нулів у замкненому бікрузі."""
    return abs(a + b) < 1 - c and abs(a - b) < 1 + c


def smallest_on_torus(a: float, b: float, c: float, nodes: int = 400) -> float:
    z = np.exp(2j * np.pi * np.arange(nodes) / nodes)
    return float(np.abs(1 - a * z[:, None] - b * z - c * np.multiply.outer(z, z)).min())
