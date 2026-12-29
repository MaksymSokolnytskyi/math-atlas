"""Інтеграл уздовж шляху (Шабат, ч. 1, §4): поділ трикутника, первісна вздовж шляху, петля Похгаммера,
квадрати сітки біля кривої; прикладне — роторне вітрило, кільце датчиків струму, хвіст суми затримок,
робот на шнурі."""

from __future__ import annotations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

from mathkit.core.cauchy import contour_integral

# ── Лема про трикутник ──────────────────────────────────────────────────────────────────────


def quarter(t: np.ndarray) -> np.ndarray:
    """Чотири трикутники, на які ділять середні лінії; орієнтація та сама."""
    a, b, c = t
    p, q, r = (a + b) / 2, (b + c) / 2, (c + a) / 2
    return np.array([[a, p, r], [p, b, q], [r, q, c], [q, r, p]])


def around(f, t: np.ndarray, pieces: int = 40) -> complex:
    """∮ f dz по межі трикутника."""
    s = np.linspace(0, 1, pieces + 1)
    edges = [u + (v - u) * s for u, v in zip(t, np.roll(t, -1), strict=True)]
    return sum(contour_integral(f, e) for e in edges)


def descend(f, t: np.ndarray, depth: int) -> tuple[np.ndarray, np.ndarray]:
    """Вкладені трикутники з найбільшим |∮| на кожному кроці та самі інтеграли."""
    chain, values = [t], [around(f, t)]
    for _ in range(depth):
        parts = quarter(chain[-1])
        sums = [around(f, p) for p in parts]
        k = int(np.argmax(np.abs(sums)))
        chain.append(parts[k])
        values.append(sums[k])
    return np.array(chain), np.array(values)


# ── Шляхи ───────────────────────────────────────────────────────────────────────────────────


def loop(centre: complex, start: complex, n: int = 200, sign: int = 1) -> np.ndarray:
    """Повне коло навколо centre від точки start."""
    return centre + (start - centre) * np.exp(1j * sign * np.linspace(0, 2 * np.pi, n))


def pochhammer(a: complex, b: complex, n: int = 200) -> np.ndarray:
    """a·b·a⁻¹·b⁻¹: чотири кола з точки посередині; обхід навколо кожної точки — нуль."""
    m = (a + b) / 2
    return np.concatenate([loop(a, m, n), loop(b, m, n), loop(a, m, n, -1), loop(b, m, n, -1)])


def met_squares(points: np.ndarray, eps: float) -> np.ndarray:
    """Квадрати сітки з кроком eps, які зачіпає крива (точки мають іти густо)."""
    cells = np.stack([np.floor(points.real / eps), np.floor(points.imag / eps)], -1).astype(int)
    return np.unique(cells, axis=0)


# ── Роторне вітрило ─────────────────────────────────────────────────────────────────────────


def rotor_velocity(z, wind: float, circulation: float, radius: float) -> np.ndarray:
    """f′ = U(1 − R²/z²) + Γ/(2πiz): спряжена швидкість навколо циліндра."""
    z = np.asarray(z, dtype=complex)
    return wind * (1 - radius**2 / z**2) + circulation / (2j * np.pi * z)


def rotor_stream(z, wind: float, circulation: float, radius: float) -> np.ndarray:
    """Функція течії; на циліндрі дорівнює нулю."""
    z = np.asarray(z, dtype=complex)
    return (wind * (z + radius**2 / z)).imag - circulation / (2 * np.pi) * np.log(
        np.abs(z) / radius
    )


def blasius(f1, contour: np.ndarray, density: float) -> complex:
    """Сила X + iY на одиницю довжини тіла: X − iY = (iρ/2)∮ f′² dz."""
    return complex(np.conj(0.5j * density * contour_integral(lambda z: f1(z) ** 2, contour)))


def pressure_force(f1, radius: float, density: float, n: int = 2000) -> complex:
    """Та сама сила прямим підсумовуванням тиску −ρ|V|²/2 по колу."""
    z = radius * np.exp(2j * np.pi * np.arange(n) / n)
    p = -0.5 * density * np.abs(f1(z)) ** 2
    return complex(-(p * z / radius).mean() * 2 * np.pi * radius)


# ── Кільце датчиків ─────────────────────────────────────────────────────────────────────────


def wire_field(z, currents, places) -> np.ndarray:
    """Σ I/(z − z_j): поле B_y + iB_x прямих дротів у одиницях μ₀/2π."""
    z = np.asarray(z, dtype=complex)[..., None]
    return (np.asarray(currents) / (z - np.asarray(places))).sum(-1)


def moments(values: np.ndarray, nodes: np.ndarray, count: int = 4) -> np.ndarray:
    """s_k = (1/2πi)∮ z^k F dz за рівновіддаленими датчиками; без сторонніх полів це Σ I z_j^k."""
    return np.array([(nodes ** (k + 1) * values).mean() for k in range(count)])


def two_wires(s: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(струми, місця) двох дротів за моментами s₀…s₃."""
    p, q = np.linalg.solve([[s[1], -s[0]], [s[2], -s[1]]], [s[2], s[3]])  # z² − pz + q
    places = np.roots([1, -p, q])
    return np.linalg.solve(np.vander(places, 2, increasing=True).T, s[:2]), places


# ── Хвіст розподілу ─────────────────────────────────────────────────────────────────────────


def log_transform(s, means) -> np.ndarray:
    """ln E e^{sT} для суми незалежних показникових часів."""
    return -np.log(1 - np.asarray(s, dtype=complex)[..., None] * np.asarray(means)).sum(-1)


def tail_integrand(s, t: float, means) -> np.ndarray:
    return np.exp(log_transform(s, means) - np.asarray(s) * t) / s


def saddle(t: float, means) -> float:
    """Точка на (0, 1/max), де підінтегральна функція на дійсній осі найменша."""
    means = np.asarray(means, dtype=float)
    lo, hi = 0.0, 1 / means.max()
    for _ in range(200):
        s = (lo + hi) / 2
        up = (means / (1 - s * means)).sum() - t - 1 / s > 0
        lo, hi = (lo, s) if up else (s, hi)
    return (lo + hi) / 2


def tail(t: float, means, shift: float, step: float, count: int) -> float:
    """P(T > t) = (1/2πi)∫ E e^{sT} e^{−st} ds/s уздовж Re s = shift; трапеції, 2·count + 1 точок."""
    s = shift + 1j * step * np.arange(-count, count + 1)
    return float(tail_integrand(s, t, means).sum().real * step / (2 * np.pi))


def tail_exact(t: float, means) -> float:
    means = np.asarray(means, dtype=float)
    weight = [np.prod([m / (m - k) for k in means if k != m]) for m in means]
    return float(np.dot(weight, np.exp(-t / means)))


# ── Робот на шнурі ──────────────────────────────────────────────────────────────────────────


class Cover:
    """Сітка вільних місць разом із числом обходів навколо кожної перешкоди.

    Обхід рахуємо за перетинами променя, що йде від перешкоди вгору: стрибок аргументу ln(z − ζ)."""

    def __init__(self, size, step, blocks, turns: int = 1):
        self.step, self.turns = step, turns
        nx, ny = (round(v / step) + 1 for v in size)
        x, y = np.meshgrid(np.arange(nx) * step, np.arange(ny) * step, indexing="ij")
        self.z = (x + 1j * y).ravel()
        self.shape = (nx, ny)
        free = np.ones(nx * ny, dtype=bool)
        for x0, x1, y0, y1 in blocks:
            free &= ~((x.ravel() > x0) & (x.ravel() < x1) & (y.ravel() > y0) & (y.ravel() < y1))
        self.free, self.blocks = free, blocks
        self.layers = (2 * turns + 1,) * len(blocks)
        self.total = nx * ny * int(np.prod(self.layers))
        self._edges()

    def _edges(self):
        nx, ny = self.shape
        ids = np.arange(nx * ny).reshape(nx, ny)
        moves = [
            (1, 0),
            (0, 1),
            (1, 1),
            (1, -1),
            (2, 1),
            (1, 2),
            (2, -1),
            (1, -2),
            (3, 1),
            (1, 3),
            (3, -1),
            (1, -3),
        ]
        moves += [(3, 2), (2, 3), (3, -2), (2, -3)]
        rows, cols, data = [], [], []
        layer = np.array(np.unravel_index(np.arange(int(np.prod(self.layers))), self.layers)).T
        for dx, dy in moves:
            u = ids[: nx - dx, max(0, -dy) : ny - max(0, dy)].ravel()
            v = ids[dx:, max(0, dy) : ny + min(0, dy)].ravel()
            ok = self.free[u] & self.free[v]
            for s in np.linspace(0, 1, 2 * max(abs(dx), abs(dy)) + 1)[
                1:-1
            ]:  # відрізок не ріже перешкод
                p = self.z[u] + s * (self.z[v] - self.z[u])
                for x0, x1, y0, y1 in self.blocks:
                    ok &= ~((p.real > x0) & (p.real < x1) & (p.imag > y0) & (p.imag < y1))
            u, v = u[ok], v[ok]
            jump = np.zeros((len(u), len(self.blocks)), dtype=int)
            for j, (x0, x1, y0, y1) in enumerate(self.blocks):
                cx, cy = (x0 + x1) / 2 + 1e-6, (y0 + y1) / 2
                above = (self.z[u].imag + self.z[v].imag) / 2 > cy
                jump[:, j] = -(above & (self.z[u].real < cx) & (self.z[v].real > cx)).astype(int)
            size = np.abs(self.z[v] - self.z[u])
            for m in layer:
                to = m + jump
                inside = ((to >= 0) & (to <= 2 * self.turns)).all(1)
                rows.append(self._id(u[inside], np.broadcast_to(m, (inside.sum(), len(m)))))
                cols.append(self._id(v[inside], to[inside]))
                data.append(size[inside])
        r, c, d = map(np.concatenate, (rows, cols, data))
        self.graph = csr_matrix((np.r_[d, d], (np.r_[r, c], np.r_[c, r])), shape=(self.total,) * 2)

    def _id(self, place, layer):
        code = np.ravel_multi_index(tuple(np.asarray(layer).T), self.layers)
        return code * len(self.z) + place

    def node(self, z: complex, winding=None) -> int:
        ny = self.shape[1]
        place = round(z.real / self.step) * ny + round(z.imag / self.step)
        winding = np.zeros(len(self.blocks), dtype=int) if winding is None else np.asarray(winding)
        return int(self._id(np.array([place]), (winding + self.turns)[None])[0])

    def winding(self, node: int) -> tuple[int, ...]:
        return tuple(
            int(k) - self.turns for k in np.unravel_index(node // len(self.z), self.layers)
        )

    def distances(self, start: int, allowed=None):
        graph = self.graph
        if allowed is not None:
            keep = csr_matrix(
                (allowed.astype(float), (np.arange(self.total),) * 2), shape=graph.shape
            )
            graph = keep @ graph @ keep
            graph.eliminate_zeros()
        return dijkstra(graph, indices=start, return_predecessors=True)

    def path(self, before: np.ndarray, end: int) -> np.ndarray:
        out = [end]
        while before[out[-1]] >= 0:
            out.append(before[out[-1]])
        return self.z[np.array(out[::-1]) % len(self.z)]

    def tighten(self, path: np.ndarray) -> np.ndarray:
        """Натягує шнур: зрізає зайві злами сітки, не змінюючи боку обходу."""
        centres = [complex((a + b) / 2, (c + d) / 2) for a, b, c, d in self.blocks]
        out, i = [path[0]], 0
        while i < len(path) - 1:
            for j in range(len(path) - 1, i, -1):
                p = path[i] + np.linspace(0, 1, 60) * (path[j] - path[i])
                hit = any(
                    ((p.real > a) & (p.real < b) & (p.imag > c) & (p.imag < d)).any()
                    for a, b, c, d in self.blocks
                )
                if j == i + 1 or (
                    not hit
                    and all(
                        abs(turning(p, w) - turning(path[i : j + 1], w)) < 1e-6 for w in centres
                    )
                ):
                    break
            out.append(path[j])
            i = j
        return np.array(out)


def turning(path: np.ndarray, about: complex) -> float:
    """Im ∫ dz/(z − about) уздовж ламаної: повний кут повороту навколо точки."""
    w = np.asarray(path) - about
    return float(np.angle(w[1:] / w[:-1]).sum())
