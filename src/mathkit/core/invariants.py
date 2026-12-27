"""Інваріанти (Вінберг, §11.5): усереднення многочленів, ряд Молієна; енергія рідкого кристала,
гумова кулька, код Ґолея, конфігурації з однаковими відстанями."""

from __future__ import annotations

import itertools
import math
from collections import Counter

import numpy as np

# ── Многочлени як словники {показники: коефіцієнт} ──────────────────────────────────────────


def compose(f: dict, g: np.ndarray, tol: float = 1e-12) -> dict:
    """Многочлен x ↦ f(g x)."""
    n = g.shape[0]
    units = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    forms = [{units[j]: g[i, j] for j in range(n) if abs(g[i, j]) > tol} for i in range(n)]
    total: dict = {}
    for powers, c in f.items():
        term = {(0,) * n: c}
        for form, p in zip(forms, powers, strict=True):
            for _ in range(p):
                term = times(term, form)
        for k, v in term.items():
            total[k] = total.get(k, 0) + v
    return {k: v for k, v in total.items() if abs(v) > tol}


def times(f: dict, h: dict) -> dict:
    out: dict = {}
    for a, u in f.items():
        for b, v in h.items():
            k = tuple(x + y for x, y in zip(a, b, strict=True))
            out[k] = out.get(k, 0) + u * v
    return out


def reynolds(f: dict, group, tol: float = 1e-10) -> dict:
    """Оператор Рейнольдса (40): середнє f(g x) за групою."""
    total: dict = {}
    for g in group:
        for k, v in compose(f, np.asarray(g)).items():
            total[k] = total.get(k, 0) + v / len(group)
    return {k: v for k, v in total.items() if abs(v) > tol}


def evaluate(f: dict, x: np.ndarray) -> np.ndarray:
    x = np.asarray(x)
    return sum(c * np.prod(x ** np.array(k), axis=-1) for k, c in f.items())


def molien(group, top: int) -> np.ndarray:
    """dim K[V]^G у степенях 0…top: коефіцієнти середнього 1/det(E − t g)."""
    total = np.zeros(top + 1, complex)
    for g in group:
        c = np.poly(np.asarray(g))  # det(t − g) = Σ c_k t^{n−k}, тож det(E − t g) = Σ c_k t^k
        series = np.zeros(top + 1, complex)
        series[0] = 1
        for k in range(1, top + 1):
            m = min(k, len(c) - 1)
            series[k] = -np.dot(c[1 : m + 1], series[k - 1 :: -1][:m])
        total += series
    return np.round((total / len(group)).real, 6)


def dihedral(n: int) -> np.ndarray:
    """Симетрії правильного n-кутника."""
    t = 2 * np.pi * np.arange(n) / n
    turn = np.moveaxis(np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]), -1, 0)
    return np.concatenate([turn, turn @ np.diag([1.0, -1.0])])


# ── Рідкий кристал ──────────────────────────────────────────────────────────────────────────


def uniaxial(s) -> np.ndarray:
    """Безслідна симетрична матриця s·(n nᵀ − E/3)·3/2 уздовж осі z: власні числа −s/2, −s/2, s."""
    return np.multiply.outer(np.asarray(s, float), np.diag([-0.5, -0.5, 1.0]))


def landau(s, a: float, b: float = 1.0, c: float = 1.0) -> np.ndarray:
    """Енергія a s²/2 − b s³/3 + c s⁴/4: усі інваріанти до четвертого степеня."""
    s = np.asarray(s, float)
    return a * s**2 / 2 - b * s**3 / 3 + c * s**4 / 4


def order_parameter(a: float, b: float = 1.0, c: float = 1.0) -> float:
    """Точка найменшої енергії."""
    root = b * b - 4 * a * c
    if root < 0:
        return 0.0
    s = (b + math.sqrt(root)) / (2 * c)
    return s if landau(s, a, b, c) < 0 else 0.0


# ── Гумова кулька ───────────────────────────────────────────────────────────────────────────


def balloon_pressure(stretch, stiffening: float = 0.1) -> np.ndarray:
    """Тиск у кульці (в одиницях 2μ·товщина/радіус) за енергією Муні: W = (I₁ − 3) + κ(I₂ − 3)."""
    x = np.asarray(stretch, float)
    return (1 / x - x**-7) * (1 + stiffening * x**2)


def rubber_energy(stretches, stiffening: float = 0.1) -> np.ndarray:
    """Та сама енергія від трьох головних розтягів через інваріанти C = FᵀF."""
    c = np.asarray(stretches, float) ** 2
    i1 = c.sum(-1)
    i2 = c[..., 0] * c[..., 1] + c[..., 1] * c[..., 2] + c[..., 2] * c[..., 0]
    return (i1 - 3) / 2 + stiffening * (i2 - 3) / 2


def two_balloons(
    first: float, second: float, stiffening: float, dt: float, steps: int
) -> np.ndarray:
    """Кульки з'єднано трубкою: повітря тече від більшого тиску до меншого, об'єм λ³ зберігається."""
    v = np.array([first, second]) ** 3
    out = [v.copy()]
    for _ in range(steps):
        p = balloon_pressure(np.cbrt(v), stiffening)
        flow = dt * (p[0] - p[1])
        mid = balloon_pressure(np.cbrt(v + np.array([-flow, flow]) / 2), stiffening)
        flow = dt * (mid[0] - mid[1])
        v = v + np.array([-flow, flow])
        out.append(v.copy())
    return np.cbrt(np.array(out))


# ── Коди ────────────────────────────────────────────────────────────────────────────────────


def extended_code(n: int, generator: int) -> np.ndarray:
    """Циклічний код довжини n з многочленом-твірною (біти), доповнений перевіркою парності; усі слова."""
    degree = generator.bit_length() - 1
    words = np.zeros(1, dtype=np.int64)
    for k in range(n - degree):
        row = generator << k
        row |= (row.bit_count() & 1) << n
        words = np.concatenate([words, words ^ row])
    return words


HAMMING, GOLAY = (7, 0b1011), (23, 0b101011100011)


def weights(words) -> dict[int, int]:
    """Скільки кодових слів кожної ваги."""
    return dict(sorted(Counter(int(w).bit_count() for w in words).items()))


def code_symmetries() -> np.ndarray:
    """Група порядку 192, породжена тотожністю Мак-Вільямс і множенням y на i."""
    a = np.array([[1, 1], [1, -1]], complex) / math.sqrt(2)
    b = np.diag([1, 1j])
    found = [np.eye(2, dtype=complex)]
    seen = {tuple(np.round(found[0], 6).ravel() + 0)}
    for g in found:
        for s in (a, b):
            h = s @ g
            key = tuple(np.round(h, 6).ravel() + 0)
            if key not in seen:
                seen.add(key)
                found.append(h)
    return np.array(found)


def gleason(length: int, minimum: int) -> dict[int, int]:
    """Ваговий многочлен двічі парного самодвоїстого коду з найменшою вагою minimum — з самих інваріантів."""
    w8 = {(8, 0): 1, (4, 4): 14, (0, 8): 1}
    w24 = {(20, 4): 1, (16, 8): -4, (12, 12): 6, (8, 16): -4, (4, 20): 1}  # (xy)⁴(x⁴ − y⁴)⁴
    basis = []
    for k in range(length // 24 + 1):
        f = {(0, 0): 1}
        for _ in range((length - 24 * k) // 8):
            f = times(f, w8)
        for _ in range(k):
            f = times(f, w24)
        basis.append(f)
    result = dict(basis[0])
    for k, f in enumerate(basis[1:], 1):
        weight = 4 * k
        if weight < minimum:
            c = -result.get((length - weight, weight), 0)
            for key, v in f.items():
                result[key] = result.get(key, 0) + c * v
    return {k[1]: v for k, v in sorted(result.items(), key=lambda kv: kv[0][1]) if v}


# ── Однакові відстані ───────────────────────────────────────────────────────────────────────


def distances(points) -> np.ndarray:
    """Упорядкований список попарних відстаней."""
    p = np.asarray(points, float).reshape(len(points), -1)
    return np.sort([np.linalg.norm(a - b) for a, b in itertools.combinations(p, 2)])


def congruent(p, q, tol: float = 1e-9) -> bool:
    """Чи суміщаються набори точок рухом: перебір перенумерувань матриці відстаней."""
    p, q = (np.asarray(x, float).reshape(len(x), -1) for x in (p, q))
    dp, dq = (np.linalg.norm(x[:, None] - x[None], axis=-1) for x in (p, q))

    def extend(done: list[int]) -> bool:
        k = len(done)
        if k == len(p):
            return True
        for j in range(len(q)):
            if (
                j not in done
                and np.allclose(dq[j, done], dp[k, :k], atol=tol)
                and extend([*done, j])
            ):
                return True
        return False

    return extend([])


def triangles(points) -> np.ndarray:
    """Упорядкований список трійок сторін усіх трикутників — тричастинкові інваріанти."""
    p = np.asarray(points, float).reshape(len(points), -1)
    rows = [
        np.sort([np.linalg.norm(a - b) for a, b in itertools.combinations(t, 2)])
        for t in itertools.combinations(p, 3)
    ]
    rows = np.round(rows, 9)
    return rows[np.lexsort(rows.T[::-1])]


TWINS = (
    np.array([[0, 0], [0, 1], [0, 2], [1, 3]], float),
    np.array([[0, 0], [0, 1], [1, 1], [1, 3]], float),
)
