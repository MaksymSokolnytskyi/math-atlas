"""Багатозначні аналітичні функції (Шабат, ч. 1, §8): вітки вздовж шляху, перестановки при обході, ряди Пюізо;
прикладне — фаза радарного знімка, критична точка рідини, світло крізь щілину, положення платформи."""

from __future__ import annotations

import math
from itertools import pairwise

import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order

# ── вітки вздовж шляху ──────────────────────────────────────────────────────────────────────


def follow(values, path: np.ndarray) -> np.ndarray:
    """values(z) — усі значення функції в точці. Рядок k — усі вітки в точці path[k], стовпець — одна вітка,
    продовжена неперервно (найближче значення; крок шляху має бути малим)."""
    rows = [np.asarray(values(path[0]), dtype=complex)]
    for z in path[1:]:
        new = np.asarray(values(z), dtype=complex)
        cost = np.abs(rows[-1][:, None] - new)
        rows.append(new[linear_sum_assignment(cost)[1]])
    return np.array(rows)


def monodromy(values, loop: np.ndarray) -> tuple[int, ...]:
    """Перестановка віток після обходу замкненого шляху: вітка k переходить у вітку p[k]."""
    rows = follow(values, loop)
    return tuple(int(np.abs(rows[0] - w).argmin()) for w in rows[-1])


def cycles(p: tuple[int, ...]) -> list[int]:
    """Довжини циклів перестановки — порядки розгалуження."""
    left, out = set(range(len(p))), []
    while left:
        k, size = left.pop(), 1
        while p[k] in left:
            k = p[k]
            left.remove(k)
            size += 1
        out.append(size)
    return sorted(out, reverse=True)


def circle(a: complex, r: float, start: float = 0.0, points: int = 400) -> np.ndarray:
    return a + r * np.exp(1j * (start + np.linspace(0, 2 * np.pi, points + 1)))


def nested_root(z: complex) -> np.ndarray:
    """Чотири значення √(1 + √z)."""
    s = np.sqrt(complex(z))
    a, b = np.sqrt(1 + s), np.sqrt(1 - s)
    return np.array([a, b, -b, -a])


def power_values(z: complex, a: complex, turns) -> np.ndarray:
    """z^a = e^{a Ln z}: значення для Ln z = ln z + 2πik."""
    return np.exp(a * (np.log(complex(z)) + 2j * np.pi * np.asarray(turns)))


# ── фаза радарного знімка ───────────────────────────────────────────────────────────────────


def wrap(phase):
    return np.angle(np.exp(1j * np.asarray(phase)))


def winding(phase: np.ndarray) -> np.ndarray:
    """Скільки разів фаза обертається навколо кожного квадратика 2×2 (0 або ±1)."""
    right, down = wrap(np.diff(phase, axis=1)), wrap(np.diff(phase, axis=0))
    return np.rint((right[:-1] + down[:, 1:] - right[1:] - down[:, :-1]) / (2 * np.pi)).astype(int)


def cuts(turns: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """З'єднує точки +1 і −1 найкоротшими парами (зайві — з краєм). Повертає заборонені переходи
    між сусідами вправо й униз."""
    rows, cols = turns.shape
    right, down = np.zeros((rows + 1, cols), dtype=bool), np.zeros((rows, cols + 1), dtype=bool)
    plus, minus = np.argwhere(turns > 0), np.argwhere(turns < 0)

    def edge(p):
        return min(
            (p[0] + 1, (-1, p[1])),
            (rows - p[0], (rows, p[1])),
            (p[1] + 1, (p[0], -1)),
            (cols - p[1], (p[0], cols)),
        )

    far = 10**6
    cost = np.full((len(plus) + len(minus),) * 2, 0.0)
    if len(plus) and len(minus):
        cost[: len(plus), : len(minus)] = np.abs(plus[:, None] - minus[None]).sum(-1)
    cost[: len(plus), len(minus) :] = (
        np.where(np.eye(len(plus), dtype=bool), [[edge(p)[0]] for p in plus], far)
        if len(plus)
        else 0
    )
    cost[len(plus) :, : len(minus)] = (
        np.where(np.eye(len(minus), dtype=bool), [edge(p)[0] for p in minus], far)
        if len(minus)
        else 0
    )
    for i, j in zip(*linear_sum_assignment(cost), strict=True):
        if i < len(plus):
            a, b = plus[i], (minus[j] if j < len(minus) else edge(plus[i])[1])
        elif j < len(minus):
            a, b = minus[j], edge(minus[j])[1]
        else:
            continue
        for r in range(
            min(a[0], b[0]) + 1, max(a[0], b[0]) + 1
        ):  # рух по вертикалі перетинає перехід управо
            right[r, a[1]] ^= True
        for c in range(min(a[1], b[1]) + 1, max(a[1], b[1]) + 1):
            down[b[0], c] ^= True
    return right, down


def unwrap(phase: np.ndarray, blocked=None) -> np.ndarray:
    """Вітка фази: обходимо пікселі сусід за сусідом, не перетинаючи розрізів."""
    rows, cols = phase.shape
    right, down = (
        blocked
        if blocked is not None
        else (np.zeros((rows, cols - 1), bool), np.zeros((rows - 1, cols), bool))
    )
    ids = np.arange(rows * cols).reshape(rows, cols)
    a = np.concatenate([ids[:, :-1][~right], ids[:-1][~down]])
    b = np.concatenate([ids[:, 1:][~right], ids[1:][~down]])
    graph = csr_matrix((np.ones(2 * len(a)), (np.r_[a, b], np.r_[b, a])), shape=(rows * cols,) * 2)
    order, parent = breadth_first_order(graph, 0)
    flat, out = phase.ravel(), np.full(rows * cols, np.nan)
    out[0] = flat[0]
    for k in order[1:]:
        out[k] = out[parent[k]] + wrap(flat[k] - flat[parent[k]])
    return out.reshape(rows, cols)


# ── критична точка ──────────────────────────────────────────────────────────────────────────


def pressure(v, t):
    """Рівняння ван дер Ваальса в частках критичних величин."""
    return 8 * t / (3 * v - 1) - 3 / v**2


def volumes(p: complex, t: complex) -> np.ndarray:
    """Три значення об'єму за тиском і температурою: 3p v³ − (p + 8t) v² + 9v − 3 = 0."""
    return np.roots([3 * p, -(p + 8 * t), 9, -3])


def spinodal(t: float) -> np.ndarray:
    """Точки розгалуження v(p) при сталій температурі: корені dp/dv = 0 з v > 1/3 або комплексні; повертає тиски."""
    v = np.roots([4 * t, -9, 6, -1])
    v = v[np.abs(v) > 1 / 3]
    return pressure(v, t)


def boiling(t: float) -> tuple[float, float, float]:
    """Тиск кипіння за правилом Максвелла і два об'єми: рідини й пари."""
    low, high = sorted(spinodal(t).real)
    low = max(low, 1e-9)
    for _ in range(80):
        p = (low + high) / 2
        v = np.sort(volumes(p, t).real)
        area = (
            8 * t / 3 * math.log((3 * v[2] - 1) / (3 * v[0] - 1))
            + 3 / v[2]
            - 3 / v[0]
            - p * (v[2] - v[0])
        )
        low, high = (p, high) if area > 0 else (low, p)
    return p, v[0], v[2]


# ── світло крізь щілину ─────────────────────────────────────────────────────────────────────


def passed(gap, index: float, angle: float, wavelength: float, sign: int = 1):
    """Частка світла (поляризація s), що проходить зі скла в скло через повітряну щілину. sign — яку вітку
    √(1 − n² sin²θ) взято всередині щілини: відповідь від неї не залежить."""
    k = 2 * np.pi / wavelength
    outside = k * index * math.cos(angle)
    inside = sign * k * np.sqrt(complex(1 - (index * math.sin(angle)) ** 2))
    x = inside * np.asarray(gap)
    amplitude = np.cos(x) - 0.5j * (outside / inside + inside / outside) * np.sin(x)
    return 1 / np.abs(amplitude) ** 2


# ── платформа на трьох ногах ────────────────────────────────────────────────────────────────


class Platform:
    """Плоска платформа: кріплення base[i] і joint[i] з'єднано ногами. Невідомі (z, z*, u, u*): z + u·joint —
    положення шарніра; у дійсних положеннях z* і u* — спряжені числа, |u| = 1."""

    def __init__(self, base, joint):
        self.base, self.joint = np.asarray(base, dtype=complex), np.asarray(joint, dtype=complex)

    def squares(self, x: np.ndarray) -> np.ndarray:
        z, zs, u, us = x
        return (z + u * self.joint - self.base) * (zs + us * self.joint.conj() - self.base.conj())

    def pose(self, z: complex, angle: float) -> np.ndarray:
        u = np.exp(1j * angle)
        return np.array([z, np.conj(z), u, np.conj(u)])

    def newton(self, x: np.ndarray, squares: np.ndarray, steps: int = 6) -> np.ndarray:
        for _ in range(steps):
            z, zs, u, us = x
            left, right = (
                z + u * self.joint - self.base,
                zs + us * self.joint.conj() - self.base.conj(),
            )
            f = np.append(left * right - squares, u * us - 1)
            jac = np.zeros((4, 4), dtype=complex)
            jac[:3] = np.column_stack([right, left, right * self.joint, left * self.joint.conj()])
            jac[3] = [0, 0, us, u]
            x = x - np.linalg.solve(jac, f)
        return x

    def track(self, x: np.ndarray, corners: np.ndarray, steps: int = 120) -> np.ndarray:
        """Продовжує розв'язок уздовж ламаної в просторі квадратів довжин."""
        for a, b in pairwise(corners):
            for s in np.linspace(0, 1, steps + 1)[1:]:
                x = self.newton(x, a + s * (b - a), 3)
        return x

    def all_poses(self, x: np.ndarray, rng, loops: int = 25) -> tuple[np.ndarray, list[int]]:
        """З одного відомого положення — всі: обходимо випадкові петлі довжин. Повертає також, скільки
        розв'язків відомо після кожної петлі."""
        target = self.squares(x)
        found, counts = [self.newton(x, target)], [1]
        size = np.abs(target).max()
        for _ in range(loops):
            corners = target + size * (
                rng.standard_normal((2, 3)) + 1j * rng.standard_normal((2, 3))
            )
            loop = np.array([target, *corners, target])
            for old in list(found):
                new = self.newton(self.track(old, loop), target)
                good = np.abs(self.squares(new) - target).max() < 1e-8 * size
                if good and min(np.abs(new - y).max() for y in found) > 1e-6:
                    found.append(new)
            counts.append(len(found))
        return np.array(found), counts

    @staticmethod
    def is_real(x: np.ndarray) -> bool:
        return abs(x[1] - np.conj(x[0])) < 1e-6 and abs(x[3] - np.conj(x[2])) < 1e-6
