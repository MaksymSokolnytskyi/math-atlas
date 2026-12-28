"""Многовиди: карти сфери й проєктивної площини, склеювання; комірки на Землі, п'ятикутник на шарнірах,
відновлення атрактора за одним датчиком, поворот як відповідь мережі."""

from __future__ import annotations

import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.ndimage import label
from scipy.spatial import cKDTree

# ── атласи ───────────────────────────────────────────────────────────────────────────────


def from_north(p) -> np.ndarray:
    """Стереографічна карта φ₁ на S² без північного полюса (проєкція на площину екватора)."""
    p = np.asarray(p, float)
    return p[..., :2] / (1 - p[..., 2:])


def from_south(p) -> np.ndarray:
    """Карта φ₂ на S² без південного полюса."""
    p = np.asarray(p, float)
    return p[..., :2] / (1 + p[..., 2:])


def to_sphere(u) -> np.ndarray:
    """φ₁⁻¹."""
    u = np.asarray(u, float)
    s = np.sum(u**2, axis=-1, keepdims=True)
    return np.concatenate([2 * u, s - 1], axis=-1) / (s + 1)


def inversion(u) -> np.ndarray:
    """Перехід φ₂∘φ₁⁻¹ : u ↦ u/|u|²."""
    u = np.asarray(u, float)
    return u / np.sum(u**2, axis=-1, keepdims=True)


def affine_change(y) -> np.ndarray:
    """Перехід φ₀₁ між афінними картами проєктивної площини: z₁ = 1/y₁, z₂ = y₂/y₁."""
    y = np.asarray(y, float)
    return np.stack([1 / y[..., 0], y[..., 1] / y[..., 0]], axis=-1)


# ── комірки на Землі ─────────────────────────────────────────────────────────────────────


def stretch(s, kind: str) -> tuple[np.ndarray, np.ndarray]:
    """Координата грані куба u(s), s ∈ [−1, 1], і u'(s): пряма, квадратична (бібліотека S2) або тангенс."""
    s = np.asarray(s, float)
    if kind == "tangent":
        return np.tan(np.pi * s / 4), np.pi / 4 / np.cos(np.pi * s / 4) ** 2
    if kind == "quadratic":
        return np.sign(s) * ((1 + abs(s)) ** 2 - 1) / 3, 2 * (1 + abs(s)) / 3
    return s, np.ones_like(s)


def face_density(s, t, kind: str = "straight") -> np.ndarray:
    """Площа на сфері, що припадає на одиницю площі карти (s, t) однієї грані куба."""
    (u, du), (v, dv) = stretch(s, kind), stretch(t, kind)
    return du * dv / (1 + u**2 + v**2) ** 1.5


FRAMES = [
    np.array(f, float)
    for f in (
        [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
        [[0, 1, 0], [-1, 0, 0], [0, 0, 1]],
        [[-1, 0, 0], [0, -1, 0], [0, 0, 1]],
        [[0, -1, 0], [1, 0, 0], [0, 0, 1]],
        [[0, 0, 1], [0, 1, 0], [-1, 0, 0]],
        [[0, 0, -1], [0, 1, 0], [1, 0, 0]],
    )
]


def face_point(face: int, s, t, kind: str = "tangent") -> np.ndarray:
    """Точка сфери за номером грані й координатами карти."""
    u, v = stretch(s, kind)[0], stretch(t, kind)[0]
    f = FRAMES[face]
    p = f[0] + np.asarray(u)[..., None] * f[1] + np.asarray(v)[..., None] * f[2]
    return p / np.linalg.norm(p, axis=-1, keepdims=True)


def cell(p, depth: int) -> tuple[int, int, int]:
    """Комірка точки: грань і номер квадрата на сітці 2^depth × 2^depth (карта з тангенсом)."""
    p = np.asarray(p, float)
    face = int(np.argmax([f[0] @ p for f in FRAMES]))
    f, n = FRAMES[face], 2**depth
    s, t = (math.atan(f[k] @ p / (f[0] @ p)) * 4 / math.pi for k in (1, 2))
    return face, min(n - 1, int((s + 1) / 2 * n)), min(n - 1, int((t + 1) / 2 * n))


# ── п'ятикутник ──────────────────────────────────────────────────────────────────────────


def gap(a, b) -> np.ndarray:
    """Відстань між кінцями двох ланок, прикріплених до сторони (0,0)–(1,0) під кутами a, b."""
    return np.hypot(1 + np.cos(b) - np.cos(a), np.sin(b) - np.sin(a))


def linkage(a: float, b: float, sheet: int = 1) -> np.ndarray:
    """П'ять вершин рівностороннього п'ятикутника на шарнірах (sheet = ±1 — куди зігнутий останній шарнір)."""
    p, q = np.array([math.cos(a), math.sin(a)]), np.array([1 + math.cos(b), math.sin(b)])
    d = q - p
    r = math.hypot(*d)
    top = (p + q) / 2 + sheet * math.sqrt(max(0.0, 1 - r * r / 4)) * np.array([-d[1], d[0]]) / r
    return np.array([[0, 0], p, top, q, [1, 0]])


def euler_number(n: int = 400) -> tuple[int, int, int]:
    """(скільки шматків у {gap > 2} на торі, скільки точок gap = 0, ейлерова характеристика простору конфігурацій)."""
    a, b = np.meshgrid(2 * np.pi * np.arange(n) / n, 2 * np.pi * np.arange(n) / n, indexing="ij")
    d = gap(a, b)

    def pieces(mask):
        lab, m = label(mask)
        root = list(range(m + 1))

        def find(i):
            while root[i] != i:
                i = root[i]
            return i

        for p, q in ((lab[0], lab[-1]), (lab[:, 0], lab[:, -1])):
            for i, j in zip(p, q, strict=True):
                if i and j:
                    root[find(i)] = find(j)
        return len({find(i) for i in range(1, m + 1)})

    holes, points = pieces(d > 2), pieces(d < 0.05)
    # область R = тор без holes дисків; у кожній точці gap = 0 вирізаємо диск; два аркуші склеєні по краях
    return holes, points, 2 * (0 - holes - points)


# ── один датчик ──────────────────────────────────────────────────────────────────────────


def record(count: int, step: float = 0.05, seed: int = 0) -> np.ndarray:
    """Траєкторія Лоренца (count × 3) після виходу на атрактор."""

    def rate(_, x):
        return [10 * (x[1] - x[0]), x[0] * (28 - x[2]) - x[1], x[0] * x[1] - 8 / 3 * x[2]]

    start = np.random.default_rng(seed).normal(0, 1, 3) + np.array([1, 1, 20])
    t = 20 + step * np.arange(count)
    return solve_ivp(rate, (0, t[-1]), start, t_eval=t, rtol=1e-6, atol=1e-6).y.T


def delays(x: np.ndarray, m: int, lag: int) -> np.ndarray:
    """Вектори (x(t), x(t − τ), …, x(t − (m−1)τ))."""
    n = len(x) - (m - 1) * lag
    return np.stack([x[(m - 1 - k) * lag : (m - 1 - k) * lag + n] for k in range(m)], axis=1)


def forecast_error(
    x: np.ndarray, m: int, lag: int, ahead: int, tests: int = 2000, k: int = 4
) -> float:
    """Прогноз за аналогами: k найближчих минулих станів; похибка у частках середнього відхилення."""
    past = delays(x, m, lag)
    now = np.arange(len(past) - ahead)
    target = x[(m - 1) * lag + ahead :][: len(now)]
    cut = len(now) - tests - 200
    _, j = cKDTree(past[:cut]).query(past[now[-tests:]], k=k)
    return float(np.sqrt(np.mean((target[:cut][j].mean(axis=1) - target[-tests:]) ** 2)) / x.std())


# ── поворот як відповідь ─────────────────────────────────────────────────────────────────


def random_rotations(n: int, seed: int = 0) -> np.ndarray:
    q = np.random.default_rng(seed).normal(size=(n, 4))
    return from_quaternion(q)


def from_quaternion(q) -> np.ndarray:
    w, x, y, z = np.moveaxis(
        np.asarray(q, float) / np.linalg.norm(q, axis=-1, keepdims=True), -1, 0
    )
    return np.stack(
        [
            np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)], -1),
            np.stack([2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)], -1),
            np.stack([2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)], -1),
        ],
        -2,
    )


def to_quaternion(r) -> np.ndarray:
    """Кватерніон з w ≥ 0 — неперервного вибору знака на всій SO(3) немає."""
    r = np.asarray(r, float)
    k = np.stack(
        [
            np.stack(
                [
                    r[..., 0, 0] - r[..., 1, 1] - r[..., 2, 2],
                    r[..., 0, 1] + r[..., 1, 0],
                    r[..., 0, 2] + r[..., 2, 0],
                    r[..., 2, 1] - r[..., 1, 2],
                ],
                -1,
            ),
            np.stack(
                [
                    r[..., 0, 1] + r[..., 1, 0],
                    r[..., 1, 1] - r[..., 0, 0] - r[..., 2, 2],
                    r[..., 1, 2] + r[..., 2, 1],
                    r[..., 0, 2] - r[..., 2, 0],
                ],
                -1,
            ),
            np.stack(
                [
                    r[..., 0, 2] + r[..., 2, 0],
                    r[..., 1, 2] + r[..., 2, 1],
                    r[..., 2, 2] - r[..., 0, 0] - r[..., 1, 1],
                    r[..., 1, 0] - r[..., 0, 1],
                ],
                -1,
            ),
            np.stack(
                [
                    r[..., 2, 1] - r[..., 1, 2],
                    r[..., 0, 2] - r[..., 2, 0],
                    r[..., 1, 0] - r[..., 0, 1],
                    r[..., 0, 0] + r[..., 1, 1] + r[..., 2, 2],
                ],
                -1,
            ),
        ],
        -2,
    )
    v = np.linalg.eigh(k)[1][..., -1]
    q = np.concatenate([v[..., 3:], v[..., :3]], -1)
    return q * np.where(q[..., :1] < 0, -1, 1)


def encode(r, kind: str) -> np.ndarray:
    r = np.asarray(r, float)
    if kind == "euler":
        return np.stack(
            [
                np.arctan2(r[..., 1, 0], r[..., 0, 0]),
                -np.arcsin(np.clip(r[..., 2, 0], -1, 1)),
                np.arctan2(r[..., 2, 1], r[..., 2, 2]),
            ],
            -1,
        )
    if kind == "quaternion":
        return to_quaternion(r)
    return np.concatenate([r[..., :, 0], r[..., :, 1]], -1)


def decode(c, kind: str) -> np.ndarray:
    c = np.asarray(c, float)
    if kind == "euler":
        (ca, cb, cc), (sa, sb, sc) = np.moveaxis(np.cos(c), -1, 0), np.moveaxis(np.sin(c), -1, 0)
        return np.stack(
            [
                np.stack([ca * cb, ca * sb * sc - sa * cc, ca * sb * cc + sa * sc], -1),
                np.stack([sa * cb, sa * sb * sc + ca * cc, sa * sb * cc - ca * sc], -1),
                np.stack([-sb, cb * sc, cb * cc], -1),
            ],
            -2,
        )
    if kind == "quaternion":
        return from_quaternion(c)
    a = c[..., :3] / np.linalg.norm(c[..., :3], axis=-1, keepdims=True)
    b = c[..., 3:] - np.sum(a * c[..., 3:], -1, keepdims=True) * a
    b /= np.linalg.norm(b, axis=-1, keepdims=True)
    return np.stack([a, b, np.cross(a, b)], -1)


def angle_between(p, q) -> np.ndarray:
    """Кут повороту між двома орієнтаціями, у градусах."""
    return np.degrees(np.arccos(np.clip((np.einsum("...ij,...ij->...", p, q) - 1) / 2, -1, 1)))


def observe(r) -> np.ndarray:
    """«Знімок»: 30 чисел, що гладко й нелінійно залежать від орієнтації."""
    a = np.random.default_rng(5).normal(0, 1.0, (30, 9))
    return np.tanh(np.asarray(r, float).reshape(-1, 9) @ a.T)


def learn(
    kind: str, train: int = 2000, tests: int = 4000, width: float = 3.0, ridge: float = 1e-3
) -> np.ndarray:
    """Гладка регресія (гауссове ядро) зі «знімка» в код повороту; повертає похибки в градусах."""
    a, b = random_rotations(train, 1), random_rotations(tests, 2)
    fa, fb = observe(a), observe(b)

    def kernel(p, q):
        return np.exp(
            -(np.sum(p**2, 1)[:, None] + np.sum(q**2, 1)[None] - 2 * p @ q.T) / (2 * width**2)
        )

    c = encode(a, kind)
    mean = c.mean(0)
    w = np.linalg.solve(kernel(fa, fa) + ridge * np.eye(train), c - mean)
    return angle_between(decode(kernel(fb, fa) @ w + mean, kind), b)
