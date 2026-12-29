"""Аналітичні множини: дискримінант і гілки розв'язків; критична точка газу, рівні енергії, випадкові ознаки, звірка реплік."""

from __future__ import annotations

import numpy as np

# Кратні корені


def resultant(p, q) -> complex:
    """Результант — визначник Сильвестра; коефіцієнти від старшого до молодшого."""
    k, m = len(p) - 1, len(q) - 1
    rows = [[0] * i + list(p) + [0] * (m - 1 - i) for i in range(m)]
    rows += [[0] * i + list(q) + [0] * (k - 1 - i) for i in range(k)]
    return complex(np.linalg.det(np.array(rows, complex)))


def discriminant_form(p) -> complex:
    """Результант многочлена та його похідної."""
    return resultant(p, np.polyder(np.asarray(p)))


# Відображення (8): w₁ = z₁² − z₂², w₂ = 2z₁z₂


def square_map(z1, z2):
    return z1**2 - z2**2, 2 * z1 * z2


def preimages(w1, w2) -> np.ndarray:
    """Чотири прообрази: $z_1+iz_2$ і $z_1-iz_2$ — корені квадратні з $w_1\\pm iw_2$."""
    u, v = np.sqrt(complex(w1 + 1j * w2)), np.sqrt(complex(w1 - 1j * w2))
    return np.array([[(s * u + t * v) / 2, (s * u - t * v) / 2j] for s in (1, -1) for t in (1, -1)])


def follow(path) -> np.ndarray:
    """Прообрази вздовж шляху в просторі $w$, занумеровані неперервно."""
    out = [preimages(*path[0])]
    for w in path[1:]:
        fresh = preimages(*w)
        distance = np.abs(out[-1][:, None] - fresh[None]).sum(axis=2)
        out.append(fresh[distance.argmin(axis=1)])
    return np.array(out)


# Газ ван дер Ваальса у зведених змінних


def pressure(volume, temperature):
    return 8 * temperature / (3 * volume - 1) - 3 / volume**2


def volumes(p: float, temperature: float) -> np.ndarray:
    """Дійсні корені кубічного рівняння стану, більші за $\\frac13$."""
    roots = np.roots([3 * p, -(p + 8 * temperature), 9, -3])
    real = np.sort(roots[np.abs(roots.imag) < 1e-7].real)
    return real[real > 1 / 3]


def fold(volume):
    """Межа стійкості: температура й тиск, при яких два корені зливаються в заданому об'ємі."""
    return (3 * volume - 1) ** 2 / (4 * volume**3), (3 * volume - 2) / volume**3


# Рівні енергії


def levels(w1, w2):
    """Власні числа матриці $\\begin{pmatrix}w_1&w_2\\\\w_2&-w_1\\end{pmatrix}$."""
    r = np.sqrt(np.asarray(w1) ** 2 + np.asarray(w2) ** 2)
    return -r, r


def carry(angles) -> np.ndarray:
    """Власний вектор верхнього рівня, перенесений без стрибків уздовж кола параметрів."""
    out = []
    for t in angles:
        v = np.linalg.eigh(np.array([[np.cos(t), np.sin(t)], [np.sin(t), -np.cos(t)]]))[1][:, 1]
        out.append(v if not out or v @ out[-1] > 0 else -v)
    return np.array(out)


# Випадкові ознаки


def features(points: np.ndarray, width: int, act, rng) -> np.ndarray:
    """Виходи прихованого шару з випадковими вагами: рядок — точка, стовпець — нейрон."""
    return act(points @ rng.normal(size=(points.shape[1], width)) + rng.normal(size=width))


def relu(x):
    return np.maximum(x, 0)


# Звірка двох реплік: раціональна функція над полем лишків

PRIME = 2**31 - 1


def fingerprint(keys, points) -> list[int]:
    """Значення $\\prod_{a}(x-a)$ за модулем простого числа."""
    keys = np.asarray(sorted(keys), np.int64)
    out = []
    for x in points:
        factors = (x - keys) % PRIME
        while len(factors) > 1:
            if len(factors) % 2:
                factors = np.append(factors, 1)
            factors = factors[::2] * factors[1::2] % PRIME
        out.append(int(factors[0]) if len(factors) else 1)
    return out


def solve(rows: list[list[int]]) -> list[int]:
    """Розв'язок лінійної системи над полем лишків; вільні невідомі — нулі."""
    rows = [r[:] for r in rows]
    unknowns, pivots = len(rows[0]) - 1, []
    for c in range(unknowns):
        k = len(pivots)
        found = next((i for i in range(k, len(rows)) if rows[i][c]), None)
        if found is None:
            continue
        rows[k], rows[found] = rows[found], rows[k]
        scale = pow(rows[k][c], -1, PRIME)
        rows[k] = [v * scale % PRIME for v in rows[k]]
        for i, row in enumerate(rows):
            if i != k and row[c]:
                rows[i] = [(a - row[c] * b) % PRIME for a, b in zip(row, rows[k], strict=True)]
        pivots.append(c)
    out = [0] * unknowns
    for i, c in enumerate(pivots):
        out[c] = rows[i][-1]
    return out


def horner(coefficients, x: int) -> int:
    value = 0
    for c in coefficients:
        value = (value * x + c) % PRIME
    return value


def remainder(p, q) -> list[int]:
    """Остача від ділення на многочлен зі старшим коефіцієнтом 1."""
    p = list(p)
    while len(p) >= len(q):
        lead = p[0]
        p = [
            (a - lead * b) % PRIME
            for a, b in zip(p, list(q) + [0] * (len(p) - len(q)), strict=True)
        ][1:]
    while p and p[0] == 0:
        p = p[1:]
    return p


def common(p, q) -> list[int]:
    """Найбільший спільний дільник за алгоритмом Евкліда."""
    while q:
        scale = pow(q[0], -1, PRIME)
        q = [c * scale % PRIME for c in q]
        p, q = q, remainder(p, q)
    return p


def reconcile(mine, theirs, points, theirs_size: int, bound: int):
    """Які мої ключі зайві і яких бракує: за значеннями `theirs` чужого многочлена в `points`; `bound` — межа для кількості."""
    shift = len(mine) - theirs_size
    bound += (bound - shift) % 2
    up, down = (bound + shift) // 2, (bound - shift) // 2
    rows = []
    for x, a, b in zip(points, fingerprint(mine, points), theirs, strict=True):
        r = a * pow(b, -1, PRIME) % PRIME
        rows.append(
            [pow(x, k, PRIME) for k in range(up - 1, -1, -1)]
            + [-r * pow(x, k, PRIME) % PRIME for k in range(down - 1, -1, -1)]
            + [(r * pow(x, down, PRIME) - pow(x, up, PRIME)) % PRIME]
        )
    s = solve(rows)
    p, q = [1, *s[:up]], [1, *s[up:]]
    shared = common(p, q)
    extra = {k for k in mine if horner(p, k) == 0 and horner(shared, k) != 0}
    return extra, lambda key: horner(q, key) == 0 and horner(shared, key) != 0
