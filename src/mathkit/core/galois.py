"""Розширення Галуа (Вінберг, гл. 10 §6): орбіти Фробеніуса, автоморфізми кругових полів;
прикладне — центрифуга, період 3 у динаміці x² − 2, розпізнавання групи Галуа, код БЧХ."""

from __future__ import annotations

import itertools
import math
from collections import Counter
from collections.abc import Iterable, Sequence

import numpy as np

# ── Кругові поля ────────────────────────────────────────────────────────────────────────────


def units(n: int) -> list[int]:
    """Лишки, взаємно прості з n: автоморфізми ε ↦ εᵏ поля Q(e^{2πi/n})."""
    return [k for k in range(1, n + 1) if math.gcd(k, n) == 1]


def root_sum(places: Iterable[int], n: int, k: float = 1) -> complex:
    """Σ ε^{kj} за j з places."""
    return complex(np.exp(2j * np.pi * k * np.array(list(places), dtype=float) / n).sum())


def cyclotomic(n: int) -> list[int]:
    """Коефіцієнти мінімального многочлена числа e^{2πi/n} над Q, від молодшого."""
    out = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            out = _divide(out, cyclotomic(d))
    return out


def _divide(f: Sequence[int], g: Sequence[int]) -> list[int]:
    f, out = list(f), [0] * (len(f) - len(g) + 1)
    for i in range(len(out) - 1, -1, -1):
        out[i] = f[i + len(g) - 1] // g[-1]
        for j, c in enumerate(g):
            f[i + j] -= out[i] * c
    assert not any(f)
    return out


def is_balanced(places: Iterable[int], n: int) -> bool:
    """Точно: Σ xʲ ділиться на круговий многочлен."""
    f, g = [0] * n, cyclotomic(n)
    for j in places:
        f[j % n] += 1
    for i in range(n - len(g), -1, -1):
        c = f[i + len(g) - 1]
        for j, a in enumerate(g):
            f[i + j] -= c * a
    return not any(f)


def balanced_counts(n: int) -> set[int]:
    """Скільки однакових пробірок можна врівноважити в роторі на n гнізд (повний перебір)."""
    z = np.exp(2j * np.pi * np.arange(n) / n)
    sums = np.zeros(1, complex)
    for w in z:  # біт j номера підмножини — гніздо j
        sums = np.concatenate([sums, sums + w])
    good = np.flatnonzero(abs(sums) < 1e-9)
    return {int(k).bit_count() for k in good}


def prime_divisors(n: int) -> list[int]:
    return [p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p))]


def semigroup(primes: Sequence[int], limit: int) -> set[int]:
    """Усі суми невід'ємних кратних простих чисел, не більші за limit."""
    out = {0}
    for k in range(1, limit + 1):
        if any(k - p in out for p in primes):
            out.add(k)
    return out


# ── Динаміка x ↦ x² − 2 ─────────────────────────────────────────────────────────────────────


def step(x):
    return x * x - 2


def cycles(period: int) -> list[list[float]]:
    """Цикли точного періоду: x = 2cos θ, а θ ↦ 2θ."""
    out, seen = [], set()
    for m in (2**period - 1, 2**period + 1):
        for k in range(m):
            orbit = [2 * math.cos(2 * math.pi * k * 2**j / m) for j in range(period)]
            key = tuple(sorted(round(x, 9) for x in orbit))
            if len(set(key)) == period and key not in seen:
                seen.add(key)
                out.append(orbit)
    return out


# ── Розклад за простими модулями ────────────────────────────────────────────────────────────


def primes_up_to(limit: int) -> list[int]:
    sieve = np.ones(limit + 1, bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = False
    return np.flatnonzero(sieve).tolist()


def _mod(f: list[int], g: Sequence[int], p: int) -> list[int]:
    f = [c % p for c in f]
    lead = pow(g[-1], -1, p)
    while len(f) >= len(g):
        c = f[-1] * lead % p
        if c:
            shift = len(f) - len(g)
            for i, a in enumerate(g):
                f[shift + i] = (f[shift + i] - c * a) % p
        f.pop()
    while f and f[-1] == 0:
        f.pop()
    return f


def _mulmod(a: Sequence[int], b: Sequence[int], g: Sequence[int], p: int) -> list[int]:
    out = [0] * max(len(a) + len(b) - 1, 0)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return _mod(out, g, p)


def _gcd(a: list[int], b: list[int], p: int) -> list[int]:
    while b:
        a, b = b, _mod(a, b, p)
    return a


def factor_type(f: Sequence[int], p: int) -> tuple[int, ...] | None:
    """Степені незвідних множників f за модулем p (f — від молодшого); None, якщо є кратні."""
    f = _mod([*f], [0] * len(f) + [1], p)
    diff = [i * c % p for i, c in enumerate(f)][1:]
    while diff and diff[-1] == 0:
        diff.pop()
    if not diff or len(_gcd(f, diff, p)) > 1:
        return None
    out, x, d = [], [0, 1], 0
    x = _mod(x, f, p)
    while len(f) > 1:
        d += 1
        if 2 * d > len(f) - 1:
            out.append(len(f) - 1)
            break
        base, power, e = x, [1], p  # x ← xᵖ mod f: крок Фробеніуса
        while e:
            if e & 1:
                power = _mulmod(power, base, f, p)
            base = _mulmod(base, base, f, p)
            e >>= 1
        x = power
        diff = [*x] + [0] * max(0, 2 - len(x))
        diff[1] = (diff[1] - 1) % p
        while diff and diff[-1] == 0:
            diff.pop()
        g = _gcd(f, diff, p) if diff else f
        k = len(g) - 1
        if k:
            out += [d] * (k // d)
            f = _quotient(f, g, p)
            x = _mod(x, f, p) if len(f) > 1 else []
    return tuple(sorted(out, reverse=True))


def _quotient(f: Sequence[int], g: Sequence[int], p: int) -> list[int]:
    f, lead, out = list(f), pow(g[-1], -1, p), []
    while len(f) >= len(g):
        c = f[-1] * lead % p
        out.append(c)
        for i, a in enumerate(g):
            f[len(f) - len(g) + i] = (f[len(f) - len(g) + i] - c * a) % p
        f.pop()
    return out[::-1]


def type_frequencies(f: Sequence[int], limit: int) -> Counter:
    """Скільки простих p ≤ limit дають кожен тип розкладу."""
    return Counter(t for p in primes_up_to(limit) if (t := factor_type(f, p)) is not None)


# ── Код БЧХ довжини 15 ──────────────────────────────────────────────────────────────────────

EXP = [1]  # степені α у полі з 16 елементів, α⁴ = α + 1; біти — координати
for _ in range(14):
    _x = EXP[-1] << 1
    EXP.append(_x ^ 0b10011 if _x & 16 else _x)
LOG = {x: k for k, x in enumerate(EXP)}


def frobenius_orbits(n: int, q: int = 2) -> list[list[int]]:
    """Орбіти множення на q серед показників 0…n−1: корені однакових мінімальних многочленів."""
    out, seen = [], set()
    for k in range(n):
        if k in seen:
            continue
        orbit = [k]
        while (j := orbit[-1] * q % n) != k:
            orbit.append(j)
        seen.update(orbit)
        out.append(orbit)
    return out


def minimal_poly(orbit: Iterable[int]) -> list[int]:
    """∏ (x − αᵏ) за k з орбіти; коефіцієнти — від молодшого."""
    f = [1]
    for k in orbit:
        g = [0, *f]
        for i, c in enumerate(f):
            if c:
                g[i] ^= EXP[(LOG[c] + k) % 15]
        f = g
    return f


def bch_generator() -> list[int]:
    """Многочлен найменшого степеня з коренями α, α², α³, α⁴."""
    a, b = minimal_poly([1, 2, 4, 8]), minimal_poly([3, 6, 12, 9])
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] ^= x & y
    return out


def bch_encode(bits: Sequence[int]) -> list[int]:
    out = [0] * 15
    for i, b in enumerate(bits):
        if b:
            for j, c in enumerate(bch_generator()):
                out[i + j] ^= c
    return out


def syndrome(word: Sequence[int], k: int) -> int:
    """Значення слова-многочлена в αᵏ."""
    s = 0
    for j, b in enumerate(word):
        if b:
            s ^= EXP[j * k % 15]
    return s


def bch_correct(word: Sequence[int]) -> list[int]:
    """Виправити до двох помилок за значеннями в α і α³."""
    s1, s3 = syndrome(word, 1), syndrome(word, 3)
    for size in range(3):
        for places in itertools.combinations(range(15), size):
            a = b = 0
            for j in places:
                a, b = a ^ EXP[j], b ^ EXP[3 * j % 15]
            if (a, b) == (s1, s3):
                return [c ^ (j in places) for j, c in enumerate(word)]
    raise ValueError("більше двох помилок")
