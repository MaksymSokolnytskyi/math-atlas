"""Орієнтація многовидів (Шварц, гл. VI §5): лист Мебіуса, узгоджені обходи сіток, дві сторони
гіперповерхні, поля напрямків."""

from __future__ import annotations

import itertools
import math
from collections import defaultdict, deque
from collections.abc import Callable, Sequence

import numpy as np

Face = tuple[int, int, int]


def mobius_band(phi, rho, a: float = 1.0) -> np.ndarray:
    """(VI, 5; 4): середнє коло радіуса a, відрізок повертається на φ/2 від вертикалі."""
    phi, rho = np.broadcast_arrays(np.asarray(phi, float), np.asarray(rho, float))
    w = a - rho * np.sin(phi / 2)
    return np.array([w * np.cos(phi), w * np.sin(phi), rho * np.cos(phi / 2)])


def mobius_frame(phi: float, rho: float = 0.0, a: float = 1.0) -> tuple[np.ndarray, ...]:
    """∂M/∂φ, ∂M/∂ρ — формули (VI, 5; 5)–(6) — та одинична нормаль, їхній векторний добуток."""
    u = np.array([math.cos(phi), math.sin(phi), 0.0])
    du = np.array([-math.sin(phi), math.cos(phi), 0.0])
    e3 = np.array([0.0, 0.0, 1.0])
    c, s = math.cos(phi / 2), math.sin(phi / 2)
    d_rho = -s * u + c * e3
    d_phi = (a - rho * s) * du - rho / 2 * c * u - rho / 2 * s * e3
    normal = np.cross(d_phi, d_rho)
    return d_phi, d_rho, normal / np.linalg.norm(normal)


def torus(u, v, big: float = 2.0, small: float = 0.8) -> np.ndarray:
    w = big + small * np.cos(v)
    return np.array([w * np.cos(u), w * np.sin(u), small * np.sin(v)])


def klein_bottle(u, v, r: float = 2.2) -> np.ndarray:
    """Пляшка Клейна з самоперетином (вісімка, що робить пів оберту); (u + 2π, v) ~ (u, −v)."""
    w = r + np.cos(u / 2) * np.sin(v) - np.sin(u / 2) * np.sin(2 * v)
    return np.array(
        [w * np.cos(u), w * np.sin(u), np.sin(u / 2) * np.sin(v) + np.cos(u / 2) * np.sin(2 * v)]
    )


def glued_grid(
    m: int, n: int, *, close_v: bool = True, flip_u: bool = False, flip_v: bool = False
) -> tuple[list[Face], int]:
    """Прямокутник m × n, склеєний у поверхню з трикутників. Кінці за u склеєні завжди (flip_u — з
    перевертанням), за v — якщо close_v. Циліндр, лист Мебіуса, тор, пляшка Клейна, ℝP²."""
    parent = list(range((m + 1) * (n + 1)))

    def idx(i: int, j: int) -> int:
        return i * (n + 1) + j

    def find(k: int) -> int:
        while parent[k] != k:
            k = parent[k]
        return k

    for j in range(n + 1):
        parent[find(idx(m, j))] = find(idx(0, n - j if flip_u else j))
    if close_v:
        for i in range(m + 1):
            a, b = find(idx(i, n)), find(idx(m - i if flip_v else i, 0))
            parent[a] = b
    names: dict[int, int] = {}
    faces: list[Face] = []
    for i, j in itertools.product(range(m), range(n)):
        p = [idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)]
        q = [names.setdefault(find(k), len(names)) for k in p]
        if (i, j) in {(0, n - 1), (m - 1, 0)}:  # інша діагональ: інакше в ℝP² ребро подвоїлося б
            q = q[1:] + q[:1]
        faces += [(q[0], q[1], q[2]), (q[0], q[2], q[3])]
    return faces, len(names)


def euler_characteristic(faces: Sequence[Face]) -> int:
    edges = {frozenset((f[i], f[(i + 1) % 3])) for f in faces for i in range(3)}
    return len({v for f in faces for v in f}) - len(edges) + len(faces)


def orient_mesh(faces: Sequence[Face], start: int = 0) -> tuple[list[int], list[tuple], list[int]]:
    """Поширює обхід трикутника через спільні ребра (пошук у ширину). Сусіди узгоджені, якщо спільне
    ребро проходять у протилежних напрямках. Повертає знаки, ребра-конфлікти та порядок обходу."""
    around: dict[frozenset, list[tuple[int, int]]] = defaultdict(list)
    for k, f in enumerate(faces):
        for i in range(3):
            a, b = f[i], f[(i + 1) % 3]
            around[frozenset((a, b))].append((k, 1 if a < b else -1))
    near = defaultdict(list)
    for e, pair in around.items():
        if len(pair) == 2:
            (k, s), (q, t) = pair
            near[k].append((q, -s * t, e))
            near[q].append((k, -s * t, e))
    sign = [0] * len(faces)
    order: list[int] = []
    conflicts = set()
    for root in [start, *range(len(faces))]:
        if sign[root]:
            continue
        sign[root] = 1
        queue = deque([root])
        while queue:
            k = queue.popleft()
            order.append(k)
            for q, rel, e in near[k]:
                if not sign[q]:
                    sign[q] = sign[k] * rel
                    queue.append(q)
                elif sign[q] != sign[k] * rel:
                    conflicts.add(tuple(sorted(e)))
    return sign, sorted(conflicts), order


def apply_signs(faces: Sequence[Face], sign: Sequence[int]) -> list[Face]:
    return [f if s > 0 else (f[0], f[2], f[1]) for f, s in zip(faces, sign, strict=True)]


def signed_volume(points: np.ndarray, faces: Sequence[Face]) -> float:
    """Σ det(A, B, C)/6: додатний, якщо нормалі обходу дивляться назовні."""
    p = np.asarray(points, float)
    return float(sum(np.linalg.det(p[list(f)]) for f in faces) / 6)


def icosphere(level: int = 1) -> tuple[np.ndarray, list[Face]]:
    """Ікосаедр, поділений level разів і спроєктований на сферу."""
    g = (1 + math.sqrt(5)) / 2
    pts = [(0, s, t * g) for s in (-1, 1) for t in (-1, 1)]
    pts = [np.roll(p, k) for k in range(3) for p in pts]
    p = [np.asarray(q, float) / math.hypot(1, g) for q in pts]
    side = min(np.linalg.norm(p[0] - q) for q in p[1:]) * 1.01
    faces = [
        t
        for t in itertools.combinations(range(12), 3)
        if all(np.linalg.norm(p[a] - p[b]) < side for a, b in itertools.combinations(t, 2))
    ]
    for _ in range(level):
        mid: dict[tuple, int] = {}

        def middle(a: int, b: int, mid: dict = mid) -> int:
            key = (min(a, b), max(a, b))
            if key not in mid:
                q = p[a] + p[b]
                p.append(q / np.linalg.norm(q))
                mid[key] = len(p) - 1
            return mid[key]

        new = []
        for a, b, c in faces:
            x, y, z = middle(a, b), middle(b, c), middle(a, c)
            new += [(a, x, z), (x, b, y), (z, y, c), (x, y, z)]
        faces = new
    return np.array(p), faces


def crossings(point: Sequence[float], polygon: np.ndarray, direction=(1.0, 0.0)) -> np.ndarray:
    """Параметри t > 0, за яких промінь point + t·direction перетинає замкнену ламану."""
    d = np.asarray(direction, float)
    a = np.asarray(polygon, float) - np.asarray(point, float)
    b = np.roll(a, -1, axis=0)
    side = a[:, 0] * d[1] - a[:, 1] * d[0]
    other = b[:, 0] * d[1] - b[:, 1] * d[0]
    hit = (side > 0) != (other > 0)
    s = side[hit] / (side[hit] - other[hit])
    t = (a[hit] + s[:, None] * (b[hit] - a[hit])) @ d / (d @ d)
    return np.sort(t[t > 0])


def is_inside(point: Sequence[float], polygon: np.ndarray, direction=(1.0, 0.0)) -> bool:
    """Правило парності: непарна кількість перетинів променя — точка всередині."""
    return len(crossings(point, polygon, direction)) % 2 == 1


def eigen_direction(a: float, b: float) -> np.ndarray:
    """Одиничний власний вектор матриці [[a, b], [b, −a]] для більшого власного значення √(a² + b²).
    Знак вибрано так, що перша координата невід'ємна, — і цей вибір має розрив."""
    t = math.atan2(b, a) / 2
    return np.array([math.cos(t), math.sin(t)])


def carry_vector(path: Callable, steps: int = 400) -> tuple[np.ndarray, int]:
    """Неперервно несе власний вектор уздовж замкненого шляху t ∈ [0, 1] ↦ (a, b). Повертає вектори
    та знак, із яким вектор повернувся."""
    out = [eigen_direction(*path(0.0))]
    for t in np.linspace(0, 1, steps + 1)[1:]:
        v = eigen_direction(*path(t))
        out.append(v if v @ out[-1] > 0 else -v)
    return np.array(out), int(np.sign(out[0] @ out[-1]))


def antipode_sign(n: int) -> int:
    """Чи зберігає x ↦ −x орієнтацію сфери Sⁿ: знак базису (−ν, −U) відносно (−ν, U′) у точці −x."""
    rng = np.random.default_rng(n)
    x = rng.normal(size=n + 1)
    basis = np.column_stack([x, rng.normal(size=(n + 1, n))])  # (вихідна нормаль, дотичні) в x
    image = -basis  # образ: нормаль −x — теж вихідна, у точці −x
    return int(np.sign(np.linalg.det(image) * np.linalg.det(basis)))
