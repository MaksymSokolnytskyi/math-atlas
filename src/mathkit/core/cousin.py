"""Склеювання локального в глобальне: коцикли, розбиття одиниці, ∂̄-рівняння, розклад Хефера.

Застосування: звірка годинників, ціле число Черна, вітер за вихором і дивергенцією, інтегратор,
що точно зберігає енергію.
"""

from __future__ import annotations

from itertools import combinations, pairwise

import numpy as np

# ── коцикли ─────────────────────────────────────────────────────────────────────────────────


def smooth_step(t):
    """C∞-перехід від 0 (t ≤ 0) до 1 (t ≥ 1)."""
    t = np.clip(np.asarray(t, dtype=float), 0, 1)
    with np.errstate(divide="ignore", over="ignore"):
        a, b = np.exp(-1 / t), np.exp(-1 / (1 - t))
    return a / (a + b)


def partition(x, intervals) -> np.ndarray:
    """Розбиття одиниці, підпорядковане покриттю відрізками (сусідні перекриваються)."""
    e = np.ones((len(intervals), len(x)))
    for i, ((_, right), (left, _)) in enumerate(pairwise(intervals)):
        pad = 0.15 * (right - left)
        s = smooth_step((x - left - pad) / (right - left - 2 * pad))
        e[: i + 1] *= 1 - s
        e[i + 1 :] *= s
    return e


def corrections(x, intervals, pieces) -> np.ndarray:
    """h_α = Σ e_i h_{iα}, h_{iα} = f_i − f_α: тоді f_α + h_α не залежить від α."""
    e = partition(x, intervals)
    inside = np.array([(x > a) & (x < b) for a, b in intervals])
    out = np.full((len(pieces), len(x)), np.nan)
    for a, fa in enumerate(pieces):
        total = np.zeros(len(x))
        for i, fi in enumerate(pieces):
            both = inside[a] & inside[i]
            total[both] += e[i][both] * (fi(x[both]) - fa(x[both]))
        out[a] = np.where(inside[a], total, np.nan)
    return out


def triangles(edges) -> list[tuple[int, int, int]]:
    pairs = {tuple(sorted(e)) for e in edges}
    nodes = sorted({i for e in pairs for i in e})
    return [t for t in combinations(nodes, 3) if all(p in pairs for p in combinations(t, 2))]


def triangle_sums(measured: dict) -> dict:
    """h_ab + h_bc + h_ca для кожного трикутника; measured[(a, b)] = час b мінус час a, a < b."""
    return {
        (a, b, c): measured[a, b] + measured[b, c] - measured[a, c]
        for a, b, c in triangles(measured)
    }


def offsets(measured: dict) -> np.ndarray:
    """Найкращі зсуви t_i (t_0 = 0) за методом найменших квадратів."""
    n = 1 + max(map(max, measured))
    rows = np.zeros((len(measured), n))
    for k, (a, b) in enumerate(measured):
        rows[k, a], rows[k, b] = -1, 1
    t = np.linalg.lstsq(rows, np.array(list(measured.values())), rcond=None)[0]
    return t - t[0]


def suspect(measured: dict, tolerance: float) -> tuple[int, int]:
    """Зв'язок, у якого несправні всі трикутники (з кількох таких — той, у кого їх більше)."""
    bad = {t: abs(s) > tolerance for t, s in triangle_sums(measured).items()}
    share = {}
    for e in measured:
        own = [v for t, v in bad.items() if set(e) <= set(t)]
        share[e] = (float(np.mean(own)), len(own)) if own else (0.0, 0)
    return max(share, key=share.get)


# ── мультиплікативний коцикл ────────────────────────────────────────────────────────────────


def lower_state(m: float, kx, ky) -> np.ndarray:
    """Нижній власний вектор двозонної моделі sin kx σx + sin ky σy + (m + cos kx + cos ky) σz."""
    x, y, z = np.sin(kx), np.sin(ky), m + np.cos(kx) + np.cos(ky)
    h = np.stack([np.stack([z, x - 1j * y], -1), np.stack([x + 1j * y, -z], -1)], -2)
    return np.linalg.eigh(h)[1][..., 0]


def fluxes(m: float, points: int = 24, phases=None) -> np.ndarray:
    """Фаза обходу кожної клітинки зони Бріллюена, у (−π, π]."""
    k = 2 * np.pi * np.arange(points) / points - np.pi
    u = lower_state(m, *np.meshgrid(k, k, indexing="ij"))
    if phases is not None:
        u = u * phases[..., None]
    right, up = (np.sum(u.conj() * np.roll(u, -1, axis=a), axis=-1) for a in (0, 1))
    return np.angle(right * np.roll(up, -1, axis=0) * np.roll(right, -1, axis=1).conj() * up.conj())


def chern(m: float, points: int = 24) -> int:
    return round(fluxes(m, points).sum() / (2 * np.pi))


# ── ∂̄-рівняння ──────────────────────────────────────────────────────────────────────────────


def cauchy_transform(g: np.ndarray, step: float) -> np.ndarray:
    """f(z) = (1/π)∬ g(ζ) dσ/(z − ζ): розв'язок ∂f/∂z̄ = g, що спадає на нескінченності (вісь 0 — x)."""
    n, m = g.shape
    x, y = (np.concatenate([np.arange(k), np.arange(-k, 0)]) * step for k in (n, m))
    z = x[:, None] + 1j * y[None]
    z[0, 0] = 1
    kernel = step**2 / (np.pi * z)
    kernel[0, 0] = 0
    return np.fft.ifft2(np.fft.fft2(g, kernel.shape) * np.fft.fft2(kernel))[:n, :m]


def wind(divergence, vorticity, step: float) -> tuple[np.ndarray, np.ndarray]:
    """Швидкість (u, v): ∂(u − iv)/∂z̄ = ½(div − i·curl)."""
    f = cauchy_transform((divergence - 1j * vorticity) / 2, step)
    return f.real, -f.imag


# ── розклад Хефера як дискретний градієнт ───────────────────────────────────────────────────


def henon_heiles(z) -> float:
    a, b, p, q = z
    return (a * a + b * b + p * p + q * q) / 2 + a * a * b - b**3 / 3


def gradient(z) -> np.ndarray:
    a, b, p, q = z
    return np.array([a + 2 * a * b, b + a * a - b * b, p, q])


def hefer(z, w) -> np.ndarray:
    """P(w, z) = ∫₀¹ ∇H(z + s(w − z)) ds: тоді H(w) − H(z) = P·(w − z) точно (Сімпсон точний до степеня 3)."""
    return (gradient(z) + 4 * gradient((z + w) / 2) + gradient(w)) / 6


def rotate(g) -> np.ndarray:
    return np.array([g[2], g[3], -g[0], -g[1]])


def conserve(z, step: float, count: int) -> np.ndarray:
    """Неявна схема (w − z)/step = J·P(w, z)."""
    out = [np.asarray(z, dtype=float)]
    for _ in range(count):
        z = out[-1]
        w = z + step * rotate(gradient(z))
        for _ in range(60):
            new = z + step * rotate(hefer(z, w))
            done = np.abs(new - w).max() < 1e-15
            w = new
            if done:
                break
        out.append(w)
    return np.array(out)


def heun(z, step: float, count: int) -> np.ndarray:
    out = [np.asarray(z, dtype=float)]
    for _ in range(count):
        z = out[-1]
        a = rotate(gradient(z))
        z = z + step / 2 * (a + rotate(gradient(z + step * a)))
        if np.abs(z).max() > 5:
            break
        out.append(z)
    return np.array(out)
