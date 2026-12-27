"""Форми й топологія (Шварц, т. 2, гл. VI §8): форма «тілесний кут», індекс циклу, степінь відображення;
прикладне — число Черна двозонного кристала, вихори, відокремлення коренів, торичний код."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence

import numpy as np

# ── Індекс циклу відносно точки ─────────────────────────────────────────────────────────────


def sphere_area(n: int) -> float:
    """S_N — площа одиничної сфери в N-вимірному просторі."""
    return 2 * math.pi ** (n / 2) / math.gamma(n / 2)


def solid_angle(x: np.ndarray, vectors: np.ndarray) -> float:
    """ω₀(x)(X₁, …, X_{N−1}) = det(x, X₁, …, X_{N−1}) / |x|^N — формула (51)."""
    x = np.asarray(x, float)
    return float(np.linalg.det(np.vstack([x, vectors])) / np.linalg.norm(x) ** len(x))


def curve_index(points: np.ndarray, a: Sequence[float] = (0.0, 0.0)) -> int:
    """Індекс замкненої ламаної на площині: сума приростів полярного кута, поділена на 2π."""
    z = (points[:, 0] - a[0]) + 1j * (points[:, 1] - a[1])
    return round(float(np.angle(np.roll(z, -1) / z).sum()) / (2 * np.pi))


def triangle_angles(tri: np.ndarray) -> np.ndarray:
    """Тілесні кути зі знаком, під якими з початку координат видно трикутники (…, 3, 3)."""
    a, b, c = (tri[..., k, :] for k in range(3))
    la, lb, lc = (np.linalg.norm(v, axis=-1) for v in (a, b, c))
    top = np.einsum("...i,...i", a, np.cross(b, c))
    dot = lambda u, v: np.einsum("...i,...i", u, v)  # noqa: E731
    return 2 * np.arctan2(top, la * lb * lc + dot(a, b) * lc + dot(a, c) * lb + dot(b, c) * la)


def grid_triangles(p: np.ndarray, closed: tuple[bool, bool] = (True, True)) -> np.ndarray:
    """Трикутники параметричної поверхні p[i, j]; closed — чи склеєні краї."""
    q = np.concatenate([p, p[:1]]) if closed[0] else p
    q = np.concatenate([q, q[:, :1]], axis=1) if closed[1] else q
    a, b, c, d = q[:-1, :-1], q[1:, :-1], q[1:, 1:], q[:-1, 1:]
    return np.concatenate(
        [np.stack([a, b, c], 2).reshape(-1, 3, 3), np.stack([a, c, d], 2).reshape(-1, 3, 3)]
    )


def surface_index(triangles: np.ndarray, a: Sequence[float] = (0, 0, 0)) -> float:
    """Індекс замкненої поверхні: видимий тілесний кут, поділений на 4π (не округлюємо)."""
    return float(triangle_angles(triangles - np.asarray(a, float)).sum() / (4 * np.pi))


def ray_index(points: np.ndarray, a: Sequence[float], angle: float = 0.3) -> int:
    """Наслідок 1 теореми 63: рахуємо зі знаком перетини променя з кривою."""
    turn = np.exp(-1j * angle)
    z = ((points[:, 0] - a[0]) + 1j * (points[:, 1] - a[1])) * turn
    w = np.roll(z, -1)
    up, down = (z.imag < 0) & (w.imag >= 0), (z.imag >= 0) & (w.imag < 0)
    step = np.where(w.imag == z.imag, 1, w.imag - z.imag)
    x = z.real - z.imag * (w.real - z.real) / step
    return int(np.sum(up & (x > 0)) - np.sum(down & (x > 0)))


# ── Степінь відображення й корені ───────────────────────────────────────────────────────────


def box_degree(f: Callable, box: Sequence[float], n: int = 60) -> int:
    """Степінь f: R² → R² у нулі на прямокутнику (x₀, x₁, y₀, y₁) — індекс образу межі."""
    x0, x1, y0, y1 = box
    s = np.linspace(0, 1, n, endpoint=False)
    x = np.concatenate([x0 + s * (x1 - x0), np.full(n, x1), x1 - s * (x1 - x0), np.full(n, x0)])
    y = np.concatenate([np.full(n, y0), y0 + s * (y1 - y0), np.full(n, y1), y1 - s * (y1 - y0)])
    return curve_index(np.stack(f(x, y), axis=1))


def isolate_zeros(f: Callable, box: Sequence[float], lipschitz: float, depth: int):
    """Ділимо квадрат начетверо. Викидаємо клітинку, якщо |f(центр)| > L·радіус: там коренів немає.

    Повертає (викинуті, лишені) — клітинки з їхніми степенями для лишених."""
    out, alive = [], [tuple(box)]
    for _ in range(depth):
        fresh = []
        for x0, x1, y0, y1 in alive:
            xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
            for c in ((x0, xm, y0, ym), (xm, x1, y0, ym), (x0, xm, ym, y1), (xm, x1, ym, y1)):
                centre = np.hypot(*f(np.array((c[0] + c[1]) / 2), np.array((c[2] + c[3]) / 2)))
                radius = np.hypot(c[1] - c[0], c[3] - c[2]) / 2
                (out if centre > lipschitz * radius else fresh).append(c)
        alive = fresh
    return out, [(c, box_degree(f, c)) for c in alive]


def waves(x, y, a: float = 1.6, k: float = 1.5):
    """Приклад із багатьма коренями обох знаків: y = a sin kx, x = a sin ky."""
    return y - a * np.sin(k * x), x - a * np.sin(k * y)


# ── Поле на сфері ───────────────────────────────────────────────────────────────────────────


def tangent_field(matrix: np.ndarray, shift: np.ndarray) -> Callable:
    """x ↦ дотична частина вектора Ax + b у точках x одиничної сфери."""

    def field(x: np.ndarray) -> np.ndarray:
        v = x @ matrix.T + shift
        return v - np.sum(v * x, axis=-1, keepdims=True) * x

    return field


def _frame(p: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Дотичні e₁, e₂ з e₁ × e₂ = p."""
    e = np.cross(p, np.eye(3)[int(np.argmin(np.abs(p)))])
    e /= np.linalg.norm(e)
    return e, np.cross(p, e)


def zero_index(field: Callable, p: np.ndarray, radius: float = 0.05, n: int = 200) -> int:
    """Індекс нуля дотичного поля: скільки обертів робить поле за обхід навколо p."""
    e1, e2 = _frame(p)
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)[:, None]
    x = p + radius * (np.cos(t) * e1 + np.sin(t) * e2)
    v = field(x / np.linalg.norm(x, axis=1)[:, None])
    return curve_index(np.stack([v @ e1, v @ e2], axis=1))


def sphere_zeros(field: Callable, rng, tries: int = 400) -> list[np.ndarray]:
    """Нулі дотичного поля: метод Ньютона з випадкових точок."""
    found: list[np.ndarray] = []
    for p in rng.normal(size=(tries, 3)):
        p = p / np.linalg.norm(p)
        for _ in range(40):
            e1, e2 = _frame(p)
            h = 1e-6
            v = field(p)
            cols = []
            for e in (e1, e2):
                q = (p + h * e) / np.linalg.norm(p + h * e)
                w = (field(q) - v) / h
                cols.append([w @ e1, w @ e2])
            jac = np.array(cols).T
            if abs(np.linalg.det(jac)) < 1e-9:
                break
            s = np.linalg.solve(jac, -np.array([v @ e1, v @ e2]))
            s *= min(1, 0.3 / max(np.linalg.norm(s), 1e-12))
            p = p + s[0] * e1 + s[1] * e2
            p /= np.linalg.norm(p)
        if np.linalg.norm(field(p)) < 1e-9 and all(np.linalg.norm(p - q) > 1e-4 for q in found):
            found.append(p)
    return found


def skyrmion(x, y, helicity: float = 0.0, size: float = 1.0) -> np.ndarray:
    """Намагніченість n(x, y): у центрі вниз, далеко вгору — стереографічна проєкція."""
    r2 = x**2 + y**2
    w = 2 * size / (r2 + size**2)
    c, s = math.cos(helicity), math.sin(helicity)
    return np.stack(
        [w * (c * x - s * y), w * (s * x + c * y), (r2 - size**2) / (r2 + size**2)], axis=-1
    )


# ── Двозонний кристал ───────────────────────────────────────────────────────────────────────


def bloch_surface(n: int = 48) -> np.ndarray:
    """Образ тора імпульсів: (sin k₁, sin k₂, cos k₁ + cos k₂)."""
    k = np.linspace(-np.pi, np.pi, n, endpoint=False) + np.pi / n * 0.61
    a, b = np.meshgrid(k, k, indexing="ij")
    return np.stack([np.sin(a), np.sin(b), np.cos(a) + np.cos(b)], axis=-1)


def chern(m: float, n: int = 48) -> float:
    """Число Черна H(k) = d(k)·σ, d = (sin k₁, sin k₂, m + cos k₁ + cos k₂) — індекс поверхні в точці (0, 0, −m)."""
    return surface_index(grid_triangles(bloch_surface(n)), (0, 0, -m))


def ribbon(m: float, k: float, width: int = 24) -> tuple[np.ndarray, np.ndarray]:
    """Рівні енергії стрічки скінченної ширини і частка кожного стану біля нижнього краю."""
    sx, sy = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]])
    sz = np.diag([1.0 + 0j, -1])
    hop = np.eye(width, k=1)
    h = np.kron(np.eye(width), math.sin(k) * sx + (m + math.cos(k)) * sz)
    step = np.kron(hop, (sz - 1j * sy) / 2)
    e, v = np.linalg.eigh(h + step + step.conj().T)
    weight = (np.abs(v) ** 2).reshape(width, 2, -1).sum(axis=1)
    return e, weight[: width // 4].sum(axis=0)


# ── Вихори ──────────────────────────────────────────────────────────────────────────────────


def random_wave(rng, n: int = 220, waves_count: int = 40, k: float = 9.0) -> np.ndarray:
    """Комплексне поле — сума плоских хвиль випадкових напрямків і фаз на квадраті [0, 1]²."""
    s = np.linspace(0, 1, n)
    x, y = np.meshgrid(s, s)
    psi = np.zeros((n, n), complex)
    for a, phase, amp in zip(
        rng.uniform(0, 2 * np.pi, waves_count),
        rng.uniform(0, 2 * np.pi, waves_count),
        rng.rayleigh(size=waves_count),
        strict=True,
    ):
        kk = 2 * np.pi * k * rng.uniform(0.2, 0.6)
        psi += amp * np.exp(1j * (kk * (np.cos(a) * x + np.sin(a) * y) + phase))
    return psi / np.sqrt(waves_count)


def vortices(psi: np.ndarray) -> np.ndarray:
    """Заряд кожної клітинки сітки: оберт фази за її обхід."""
    turn = lambda a, b: np.angle(b / a)  # noqa: E731
    a, b, c, d = psi[:-1, :-1], psi[:-1, 1:], psi[1:, 1:], psi[1:, :-1]
    return np.rint((turn(a, b) + turn(b, c) + turn(c, d) + turn(d, a)) / (2 * np.pi)).astype(int)


def rim_winding(psi: np.ndarray) -> int:
    """Оберт фази вздовж межі квадрата."""
    z = np.concatenate([psi[0, :-1], psi[:-1, -1], psi[-1, :0:-1], psi[:0:-1, 0]])
    return round(float(np.angle(np.roll(z, -1) / z).sum()) / (2 * np.pi))


# ── Гомологія над Z₂ і торичний код ─────────────────────────────────────────────────────────


def rank2(m: np.ndarray) -> int:
    """Ранг матриці над полем із двох елементів."""
    m, r = (np.asarray(m) % 2).astype(bool), 0
    for c in range(m.shape[1]):
        rows = np.nonzero(m[r:, c])[0]
        if not len(rows):
            continue
        m[[r, r + rows[0]]] = m[[r + rows[0], r]]
        others = np.nonzero(m[:, c])[0]
        m[others[others != r]] ^= m[r]
        r += 1
        if r == len(m):
            break
    return r


def torus_boundaries(n: int) -> tuple[np.ndarray, np.ndarray]:
    """∂₁ (вершини × ребра) і ∂₂ (ребра × грані) квадратної сітки n × n на торі.

    Ребро (0, i, j) веде з (i, j) у (i+1, j), ребро (1, i, j) — у (i, j+1)."""
    v = lambda i, j: (i % n) * n + j % n  # noqa: E731
    e = lambda s, i, j: s * n * n + v(i, j)  # noqa: E731
    d1, d2 = np.zeros((n * n, 2 * n * n), int), np.zeros((2 * n * n, n * n), int)
    for i, j in itertools.product(range(n), repeat=2):
        d1[[v(i, j), v(i + 1, j)], e(0, i, j)] += 1
        d1[[v(i, j), v(i, j + 1)], e(1, i, j)] += 1
        d2[[e(0, i, j), e(1, i + 1, j), e(0, i, j + 1), e(1, i, j)], v(i, j)] += 1
    return d1 % 2, d2 % 2


def holonomy(chain: np.ndarray, n: int) -> tuple[int, int]:
    """Клас Z₂-циклу на торі: скільки разів (mod 2) він перетинає два розрізи."""
    a = chain[: n * n].reshape(n, n)
    b = chain[n * n :].reshape(n, n)
    return int(a[0].sum() % 2), int(b[:, 0].sum() % 2)


def shortest_loop(n: int) -> int:
    """Найменша кількість ребер у циклі, що не є межею (перебором у ширину на накритті)."""
    best = n * n
    for s in ((1, 0), (0, 1), (1, 1)):
        start = (0, 0, 0, 0)
        seen, layer, steps = {start}, [start], 0
        goal = (0, 0, *s)
        while goal not in seen:
            steps += 1
            fresh = []
            for i, j, p, q in layer:
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    a, b = i + di, j + dj
                    node = (a % n, b % n, p ^ (a // n % 2), q ^ (b // n % 2))
                    if node not in seen:
                        seen.add(node)
                        fresh.append(node)
            layer = fresh
        best = min(best, steps)
    return best
