"""Гармонічні й субгармонічні функції: ядро Пуассона, задача Діріхле на сітці, гармонічна міра, мажоранти;
ріст дендритів, безшовна вставка, обертове сідло, електроди на голові."""

from __future__ import annotations

import math

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

# ── круг ─────────────────────────────────────────────────────────────────────────────────────


def poisson_kernel(t, r, phi) -> np.ndarray:
    """P(e^{it}, re^{iφ}) = (1 − r²)/(2π(1 − 2r cos(t − φ) + r²))."""
    return (1 - r**2) / (2 * np.pi * (1 - 2 * r * np.cos(np.asarray(t) - phi) + r**2))


def extend(values, z) -> np.ndarray:
    """Гармонічне продовження в круг значень у рівновіддалених точках кола (через ряд Фур'є)."""
    c = np.fft.rfft(np.asarray(values, dtype=float)) / len(values)
    c[1:] *= 2
    if len(values) % 2 == 0:
        c[-1] /= 2
    z = np.asarray(z, dtype=complex)
    out = np.zeros(z.shape, dtype=complex)
    for q in c[::-1]:
        out = out * z + q
    return out.real


def circle_mean(f, z, r: float, n: int = 2000) -> float:
    """Середнє за колом."""
    t = 2 * np.pi * (np.arange(n) + 0.5) / n
    return float(np.mean(f(z + r * np.exp(1j * t))))


# ── сітка ────────────────────────────────────────────────────────────────────────────────────


class Dirichlet:
    """Задача Діріхле на сітці: у вузлах inside — рівняння Лапласа, решта значень задано."""

    def __init__(self, inside: np.ndarray):
        assert not (
            inside[0].any() or inside[-1].any() or inside[:, 0].any() or inside[:, -1].any()
        )
        self.inside = inside
        self.index = np.full(inside.shape, -1)
        self.index[inside] = np.arange(inside.sum())
        n = int(inside.sum())
        i, j = np.nonzero(inside)
        self.neighbours = [(i + a, j + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        rows, cols = [np.arange(n)], [np.arange(n)]
        data = [np.full(n, 4.0)]
        for p in self.neighbours:
            k = self.index[p]
            ok = k >= 0
            rows.append(np.flatnonzero(ok))
            cols.append(k[ok])
            data.append(np.full(ok.sum(), -1.0))
        self.solver = splu(
            coo_matrix(
                (np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)
            ).tocsc()
        )

    def solve(self, border: np.ndarray, source: np.ndarray | None = None) -> np.ndarray:
        """Значення border поза inside; source — права частина (сума сусідів мінус 4u) в inside."""
        rhs = np.zeros(int(self.inside.sum()))
        for p in self.neighbours:
            outside = self.index[p] < 0
            rhs[outside] += border[p][outside]
        if source is not None:
            rhs -= source[self.inside]
        out = np.array(border, dtype=float)
        out[self.inside] = self.solver.solve(rhs)
        return out


def laplacian(u: np.ndarray) -> np.ndarray:
    out = np.zeros_like(u, dtype=float)
    out[1:-1, 1:-1] = u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1]
    return out


def paste(patch: np.ndarray, picture: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Безшовна вставка: лапласіан — з patch, межові значення — з picture."""
    return Dirichlet(mask).solve(picture, laplacian(patch.astype(float)))


# ── ріст ─────────────────────────────────────────────────────────────────────────────────────


def groove_reach(depth: float) -> float:
    """Імовірність дійти посередині щілини на глибину depth (у її ширинах), не торкнувшись стінок: (4/π)·arctg e^{−πd}."""
    return 4 / math.pi * math.atan(math.exp(-math.pi * depth))


def aggregate(particles: int, seed: int, size: int = 201) -> np.ndarray:
    """Дифузійний ріст: частинка блукає, поки не торкнеться кластера. Повертає номер частинки в клітинці."""
    rng = np.random.default_rng(seed)
    grid = np.zeros((size + 2, size + 2), dtype=int)
    c = size // 2 + 1
    grid[c, c] = 1
    reach = 1.0
    moves = np.array([(1, 0), (-1, 0), (0, 1), (0, -1)])
    for number in range(2, particles + 2):
        start = reach + 3
        while True:
            a = rng.uniform(0, 2 * math.pi)
            x, y = start * math.cos(a), start * math.sin(a)
            stuck = False
            while True:
                r = math.hypot(x, y)
                if (
                    r > 1.0001 * start
                ):  # точний стрибок назад на коло: розподіл виходу — ядро Пуассона
                    q = start / r
                    t = 2 * math.atan((1 - q) / (1 + q) * math.tan(math.pi * (rng.uniform() - 0.5)))
                    a = math.atan2(y, x) + t
                    x, y = start * math.cos(a), start * math.sin(a)
                    continue
                i, j = c + round(x), c + round(y)
                gap = r - reach
                if gap > 4:  # вільний круг навколо точки — крок одразу на його край
                    a = rng.uniform(0, 2 * math.pi)
                    x, y = x + (gap - 2) * math.cos(a), y + (gap - 2) * math.sin(a)
                    continue
                if grid[i + 1, j] or grid[i - 1, j] or grid[i, j + 1] or grid[i, j - 1]:
                    stuck = grid[i, j] == 0
                    break
                k = moves[rng.integers(4)]
                x, y = i - c + int(k[0]), j - c + int(k[1])
            if stuck:
                break
        grid[i, j] = number
        reach = max(reach, math.hypot(i - c, j - c))
        if reach > size / 2 - 6:
            break
    return grid[1:-1, 1:-1]


# ── мітки на графі ───────────────────────────────────────────────────────────────────────────


def spread_labels(
    points: np.ndarray, known: np.ndarray, labels: np.ndarray, near: int = 8
) -> np.ndarray:
    """Гармонічна функція на графі найближчих сусідів: у помічених точках задано, в решті — середнє сусідів."""
    n = len(points)
    d = np.hypot(*(points[:, None] - points).transpose(2, 0, 1))
    order = np.argsort(d, axis=1)[:, 1 : near + 1]
    w = np.zeros((n, n))
    w[np.repeat(np.arange(n), near), order.ravel()] = 1
    w = np.maximum(w, w.T)
    free = np.setdiff1d(np.arange(n), known)
    lap = np.diag(w.sum(1)) - w
    out = np.zeros(n)
    out[known] = labels
    out[free] = np.linalg.solve(lap[np.ix_(free, free)], w[np.ix_(free, known)] @ labels)
    return out


# ── обертове сідло ───────────────────────────────────────────────────────────────────────────


def saddle_matrix(spin: float) -> np.ndarray:
    """Рух на сідлі u = (x² − y²)/2, що обертається з кутовою швидкістю spin (у системі сідла)."""
    w = spin
    return np.array(
        [[0, 0, 1, 0], [0, 0, 0, 1], [w * w - 1, 0, 0, 2 * w], [0, w * w + 1, -2 * w, 0]],
        dtype=float,
    )


def saddle_path(spin: float, start, times) -> np.ndarray:
    """Траєкторія в нерухомій системі."""
    values, vectors = np.linalg.eig(saddle_matrix(spin))
    c = np.linalg.solve(vectors, np.asarray(start, dtype=complex))
    q = (vectors[:2] @ (c[:, None] * np.exp(np.outer(values, times)))).real
    return (q[0] + 1j * q[1]) * np.exp(1j * spin * np.asarray(times))


# ── електроди ────────────────────────────────────────────────────────────────────────────────


def visible_modes(ratio: float, noise: float) -> int:
    """Найвища гармоніка, що після ослаблення ratioⁿ ще не потонула в шумі."""
    return int(math.log(noise) / math.log(ratio))


def lift(values, ratio: float, modes: int) -> np.ndarray:
    """Продовження всередину: гармоніка n множиться на ratio^{−n}, вищі за modes відкидаємо."""
    c = np.fft.rfft(values)
    n = np.arange(len(c))
    return np.fft.irfft(
        np.where(n <= modes, c * ratio ** -np.minimum(n, modes).astype(float), 0), len(values)
    )
