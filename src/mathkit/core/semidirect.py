"""Прямі й напівпрямі добутки (Вінберг, гл. 10 §1): правило (n₁, h₁)(n₂, h₂) = (n₁·α(h₁)n₂, h₁h₂),
групи ⟨a⟩ₙ ⋋ₖ ⟨b⟩ₘ, рух робота, симетрії ваг нейромережі, орнаменти з ковзним відбиттям."""

from __future__ import annotations

import itertools
import math
from collections import Counter
from collections.abc import Callable, Hashable, Sequence

import numpy as np

Pair = tuple[int, int]


def semidirect_op(mul_n: Callable, mul_h: Callable, act: Callable) -> Callable:
    """(4): множення пар (n, h); act(h, n) = α(h)n."""
    return lambda x, y: (mul_n(x[0], act(x[1], y[0])), mul_h(x[1], y[1]))


def cyclic_twists(n: int, m: int) -> list[int]:
    """Приклад 16: усі k mod n з k^m ≡ 1, тобто гомоморфізми ⟨b⟩ₘ → Aut ⟨a⟩ₙ."""
    return [k for k in range(1, max(n, 2)) if math.gcd(k, n) == 1 and pow(k, m, n) == 1 % n]


def cyclic_semidirect(n: int, m: int, k: int) -> tuple[list[Pair], Callable]:
    """⟨a⟩ₙ ⋋ₖ ⟨b⟩ₘ: пари (i, j) = aⁱbʲ з bab⁻¹ = aᵏ."""
    if pow(k, m, n) != 1 % n:
        raise ValueError("потрібно k^m = 1 mod n")

    def op(x: Pair, y: Pair) -> Pair:
        return (x[0] + pow(k, x[1], n) * y[0]) % n, (x[1] + y[1]) % m

    return list(itertools.product(range(n), range(m))), op


def twist_classes(n: int, m: int) -> set[frozenset[int]]:
    """Циклічні підгрупи ⟨k⟩ ⊂ ℤₙ*: заміна b → bˢ не змінює групи."""
    return {frozenset(pow(k, j, n) for j in range(m)) for k in cyclic_twists(n, m)}


def is_group(elements: Sequence[Hashable], op: Callable) -> bool:
    s = set(elements)
    if any(op(x, y) not in s for x in s for y in s):
        return False
    units = [e for e in s if all(op(e, x) == x == op(x, e) for x in s)]
    if len(units) != 1:
        return False
    if any(all(op(x, y) != units[0] for y in s) for x in s):
        return False
    return all(op(op(x, y), z) == op(x, op(y, z)) for x in s for y in s for z in s)


def order_profile(elements: Sequence[Hashable], op: Callable) -> Counter:
    """Скільки елементів кожного порядку — інваріант ізоморфізму."""
    e = next(x for x in elements if op(x, x) == x)
    out: Counter = Counter()
    for x in elements:
        y, k = x, 1
        while y != e:
            y, k = op(y, x), k + 1
        out[k] += 1
    return out


def automorphisms(
    elements: Sequence[Hashable], op: Callable, gens: Sequence[Hashable]
) -> list[dict]:
    """Aut G перебором образів твірних."""
    e = next(x for x in elements if op(x, x) == x)
    out = []
    for images in itertools.product(elements, repeat=len(gens)):
        table, queue, ok = {e: e}, [e], True
        while queue and ok:
            x = queue.pop()
            for g, h in zip(gens, images, strict=True):
                y, z = op(x, g), op(table[x], h)
                if y not in table:
                    table[y] = z
                    queue.append(y)
                elif table[y] != z:
                    ok = False
                    break
        if ok and len(set(table.values())) == len(elements) == len(table):
            out.append(table)
    return out


# ── Рухи площини: одометрія ─────────────────────────────────────────────────────────────────


def drive(turns: np.ndarray, steps: np.ndarray) -> np.ndarray:
    """Траєкторія добутку ∏(зсув на dᵢ уздовж курсу, поворот на φᵢ) у SE(2) = ℝ² ⋋ SO(2).
    turns, steps — масиви (…, n); повертає точки (…, n + 1, 2)."""
    heading = np.cumsum(turns, axis=-1) - turns
    z = np.cumsum(steps * np.exp(1j * heading), axis=-1)
    z = np.concatenate([np.zeros_like(z[..., :1]), z], axis=-1)
    return np.stack([z.real, z.imag], axis=-1)


# ── Музика ──────────────────────────────────────────────────────────────────────────────────

NOTES = ("C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B")


def note_torus(x: int) -> Pair:
    """ℤ₁₂ ≅ ℤ₃ × ℤ₄."""
    return x % 3, x % 4


def triads() -> dict[str, frozenset[int]]:
    out = {}
    for r in range(12):
        out[NOTES[r]] = frozenset({r, (r + 4) % 12, (r + 7) % 12})
        out[NOTES[r] + "m"] = frozenset({r, (r + 3) % 12, (r + 7) % 12})
    return out


# ── Симетрії ваг ────────────────────────────────────────────────────────────────────────────

Theta = tuple[np.ndarray, np.ndarray, np.ndarray]  # (w, b, v): f(x) = Σ vᵢ tanh(wᵢx + bᵢ)


def net(theta: Theta, x: np.ndarray) -> np.ndarray:
    w, b, v = theta
    return np.tanh(np.multiply.outer(x, w) + b) @ v


def act_weights(perm: Sequence[int], signs: Sequence[int], theta: Theta) -> Theta:
    """Дія {±1}ⁿ ⋋ Sₙ: переставити нейрони, тоді змінити знаки."""
    p, s = np.asarray(perm), np.asarray(signs)
    return tuple(s * part[p] for part in theta)


def canonical(theta: Theta) -> Theta:
    """Представник орбіти: усі v > 0, нейрони впорядковано за b."""
    s = np.sign(theta[2])
    p = np.argsort(theta[1] * s)
    return act_weights(p, s[p], theta)


def train_net(x: np.ndarray, y: np.ndarray, n: int, seed: int = 0, steps: int = 6000) -> Theta:
    """Мережа з n нейронами, повний градієнт, Adam."""
    rng = np.random.default_rng(seed)
    t = np.concatenate([rng.normal(size=n) * 2, rng.normal(size=n), rng.normal(size=n)])
    m = u = np.zeros_like(t)
    for k in range(1, steps + 1):
        w, b, v = t[:n], t[n : 2 * n], t[2 * n :]
        h = np.tanh(np.multiply.outer(x, w) + b)
        r = 2 * (h @ v - y) / len(x)
        back = r[:, None] * v * (1 - h * h)
        g = np.concatenate([x @ back, back.sum(axis=0), r @ h])
        m, u = 0.9 * m + 0.1 * g, 0.999 * u + 0.001 * g * g
        t = t - 0.01 * m / (1 - 0.9**k) / (np.sqrt(u / (1 - 0.999**k)) + 1e-8)
    return t[:n], t[n : 2 * n], t[2 * n :]


def loss(theta: Theta, x: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean((net(theta, x) - y) ** 2))


def blend(weights: Sequence[float], thetas: Sequence[Theta]) -> Theta:
    return tuple(sum(c * t[i] for c, t in zip(weights, thetas, strict=True)) for i in range(3))


# ── Орнаменти ───────────────────────────────────────────────────────────────────────────────


def strip_motif() -> np.ndarray:
    """Несиметричний мотив: точки контуру (прапорець)."""
    return np.array([[0, 0.06], [0, 0.4], [0.3, 0.29], [0.05, 0.2], [0.05, 0.06]])


def wallpaper(kind: str, motif: np.ndarray, nx: int, ny: int) -> list[tuple[np.ndarray, int]]:
    """pm: відбиття y → −y; pg: ковзне відбиття (x, y) → (x + ½, −y). Копії мотиву та їхня парність."""
    shift = {"pm": 0.0, "pg": 0.5}[kind]
    out = []
    for i, j in itertools.product(range(nx), range(ny)):
        out.append((np.add(motif, (i, j)), 0))
        out.append((motif * (1, -1) + (i + shift, j), 1))
    return out


def glide_square(m: int, n: int) -> Pair:
    """Квадрат елемента (x, y) → (x + ½ + m, −y + n) — завжди ненульовий зсув."""
    del n  # друга координата скорочується: −(−y + n) + n = y
    return 2 * m + 1, 0
