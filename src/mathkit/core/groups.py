"""Скінченні групи: перестановки (фактогрупи, Шварц гл. I §3) і абелеві групи ℤ/n, (ℤ/n)*, ℤ², ℝ
(Вінберг гл. 1 §2).

Перестановка {0,…,n−1} — кортеж p, де p[i] — образ i. Добуток — композиція: (p·q)(i) = p(q(i)),
тобто спершу q, потім p, як і g∘f у §2.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Iterable, Sequence

import numpy as np

Perm = tuple[int, ...]


def mul(p: Perm, q: Perm) -> Perm:
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p: Perm) -> Perm:
    out = [0] * len(p)
    for i, pi in enumerate(p):
        out[pi] = i
    return tuple(out)


def identity(n: int) -> Perm:
    return tuple(range(n))


def symmetric_group(n: int) -> list[Perm]:
    return list(itertools.permutations(range(n)))


def sign(p: Perm) -> int:
    return (-1) ** sum(p[i] > p[j] for i, j in itertools.combinations(range(len(p)), 2))


def is_subgroup(h: Iterable[Perm]) -> bool:
    hs = set(h)
    return bool(hs) and all(mul(a, inv(b)) in hs for a in hs for b in hs)


def is_normal(h: Iterable[Perm], g: Iterable[Perm]) -> bool:
    """Інваріантна (нормальна) підгрупа: a x a⁻¹ ∈ H для всіх a ∈ G, x ∈ H (виноска Шварца, с. 20)."""
    hs = set(h)
    return all(mul(mul(a, x), inv(a)) in hs for a in g for x in hs)


def right_coset(h: Iterable[Perm], x: Perm) -> frozenset:
    """Hx = {a x; a ∈ H} — клас x щодо «y ≡ x ⟺ y x⁻¹ ∈ H»."""
    return frozenset(mul(a, x) for a in h)


def left_coset(h: Iterable[Perm], x: Perm) -> frozenset:
    """xH = {x a; a ∈ H} — клас x щодо «y ≡ x ⟺ x⁻¹ y ∈ H»."""
    return frozenset(mul(x, a) for a in h)


# ── абелеві групи (Вінберг, гл. 1 §2): ℤ/n, (ℤ/n)*, підгрупи ℤ² і ℝ ─────────


def zmod_subgroups(n: int) -> dict[int, frozenset[int]]:
    """Підгрупи (ℤ/n, +): для кожного d | n — dℤ/nℤ = {0, d, 2d, …} порядку n/d. Інших немає
    (задача 1 у нотатці al.01.02)."""
    return {d: frozenset(range(0, n, d)) for d in range(1, n + 1) if n % d == 0}


def zmod_generated(n: int, a: int) -> frozenset[int]:
    """⟨a⟩ у ℤ/n — кратні a за модулем n; збігається з ⟨gcd(a, n)⟩."""
    return frozenset(k * a % n for k in range(n))


def add_order(a: int, n: int) -> int:
    """Порядок a в (ℤ/n, +): найменше k > 0 з k·a ≡ 0, тобто n / gcd(a, n)."""
    return n // math.gcd(a, n)


def euler_phi(n: int) -> int:
    return sum(1 for a in range(1, n + 1) if math.gcd(a, n) == 1)


def units(n: int) -> list[int]:
    """(ℤ/n)* — оборотні лишки; для n = 1 кільце нульове і група — {0}."""
    if n == 1:
        return [0]
    return [a for a in range(1, n) if math.gcd(a, n) == 1]


def mult_order(a: int, n: int) -> int:
    """Порядок a в (ℤ/n)*: найменше k > 0 з a^k ≡ 1 (mod n)."""
    if n == 1:
        return 1
    if math.gcd(a, n) != 1:
        raise ValueError(f"{a} не оборотний за модулем {n}")
    k, x = 1, a % n
    while x != 1:
        x = x * a % n
        k += 1
    return k


def units_cyclic(n: int) -> bool:
    """(ℤ/n)* ≅ (ℤ/φ(n), +) ⇔ є елемент порядку φ(n) (первісний корінь, *primitive root*)."""
    return any(mult_order(a, n) == euler_phi(n) for a in units(n))


def primitive_roots(n: int) -> list[int]:
    return [a for a in units(n) if mult_order(a, n) == euler_phi(n)]


def gauss_cyclic(n: int) -> bool:
    """Критерій Гаусса: (ℤ/n)* циклічна ⇔ n ∈ {1, 2, 4, p^k, 2p^k}, p — непарне просте."""
    if n in (1, 2, 4):
        return True
    m = n // 2 if n % 2 == 0 else n
    if m % 2 == 0 or m == 1:
        return False
    p = next(d for d in range(3, m + 1) if m % d == 0)  # найменший дільник — просте
    while m % p == 0:
        m //= p
    return m == 1


def lattice_hnf(vectors: Iterable[tuple[int, int]]) -> tuple[tuple[int, int], tuple[int, int]]:
    """Базис підгрупи B ⊂ ℤ², породженої векторами, у формі Ерміта (*Hermite normal form*):
    B = ℤ·(a, b) ⊕ ℤ·(0, d), a > 0, d > 0, 0 ≤ b < d. Вимагає, щоб B мала ранг 2.

    Алгоритм — Евклід над векторами: віднімаємо від одних векторів цілі кратні інших (це не змінює
    породжену підгрупу), доки перша координата не залишиться лише в одного.
    """
    vs = [list(v) for v in vectors if any(v)]
    while sum(1 for v in vs if v[0]) > 1:
        vs.sort(key=lambda v: (v[0] == 0, abs(v[0])))
        p = vs[0]
        for v in vs[1:]:
            if v[0]:
                q = v[0] // p[0]
                v[0] -= q * p[0]
                v[1] -= q * p[1]
    pivot = next((v for v in vs if v[0]), None)
    rest = [abs(v[1]) for v in vs if v is not pivot and not v[0]]
    d = math.gcd(*rest) if rest else 0
    if pivot is None or d == 0:
        raise ValueError("підгрупа не має рангу 2")
    a, b = pivot
    if a < 0:
        a, b = -a, -b
    return (a, b % d), (0, d)


def lattice_index(vectors: Sequence[tuple[int, int]]) -> int:
    """[ℤ² : B] = НСД усіх 2×2 мінорів породжувальних векторів (= a·d для форми Ерміта)."""
    return math.gcd(*(u[0] * v[1] - u[1] * v[0] for u, v in itertools.combinations(vectors, 2)))


def lattice_coset(v: tuple[int, int], hnf) -> tuple[int, int]:
    """Канонічний представник класу v + B: (x mod a, (y − ⌊x/a⌋·b) mod d)."""
    (a, b), (_, d) = hnf
    q, r = divmod(v[0], a)
    return r, (v[1] - q * b) % d


def in_lattice(v: tuple[int, int], hnf) -> bool:
    return lattice_coset(v, hnf) == (0, 0)


def fractional_orbit(alpha: float, n: int) -> np.ndarray:
    """{k·α mod 1 : k = 0 … n−1} — образ ℤ + αℤ на колі ℝ/ℤ."""
    return np.mod(np.arange(n) * alpha, 1.0)


def max_gap(points: np.ndarray) -> float:
    """Найбільший проміжок між сусідніми точками на колі довжини 1 (міра «щільності»)."""
    p = np.sort(np.mod(points, 1.0))
    return float(np.max(np.diff(np.concatenate([p, [p[0] + 1.0]]))))
