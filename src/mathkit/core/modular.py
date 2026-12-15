"""Кільця лишків (Вінберг, гл. 1 §5): узгодженість еквівалентності з операцією, ℤₙ, оборотність,
характеристика, біном у характеристиці p, квадратні рівняння в ℤₚ; застосування — швидке
піднесення до степеня, китайська теорема про лишки, контрольні цифри, генератори псевдовипадкових
чисел, криптографія на «іграшкових» параметрах.

Кільцеві таблиці (`FiniteRing`, `zmod_units` тощо) — у `core/rings.py`; тут — арифметика без таблиць.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Hashable, Iterable

import numpy as np

# ── Узгодженість відношення з операцією (с. 29) ────────────────────────────────


def compatibility_witness(
    elements: Iterable[Hashable],
    equiv: Callable[[Hashable, Hashable], bool],
    op: Callable[[Hashable, Hashable], Hashable],
) -> tuple | None:
    """Шукає (a, a', b, b') з a ~ a', b ~ b', але a*b ≁ a'*b'. None — узгоджене на цій вибірці."""
    xs = list(elements)
    for a, a2 in itertools.product(xs, repeat=2):
        if not equiv(a, a2):
            continue
        for b, b2 in itertools.product(xs, repeat=2):
            if equiv(b, b2) and not equiv(op(a, b), op(a2, b2)):
                return a, a2, b, b2
    return None


def residue_class(a: int, n: int, lo: int, hi: int) -> list[int]:
    """Елементи класу [a]ₙ на відрізку [lo, hi]."""
    r = a % n
    start = lo + (r - lo) % n
    return list(range(start, hi + 1, n))


# ── Оборотність: розширений алгоритм Евкліда ───────────────────────────────────


def ext_gcd(a: int, b: int) -> tuple[int, int, int]:
    """(d, x, y): d = gcd(a, b) = a x + b y."""
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q, a, b = a // b, b, a % b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0


def inverse_mod(a: int, n: int) -> int:
    """[a]⁻¹ у ℤₙ; ValueError, якщо gcd(a, n) ≠ 1 (задача 1)."""
    d, x, _ = ext_gcd(a % n, n)
    if d != 1:
        raise ValueError(f"[{a}] не оборотний у Z_{n}: gcd = {d}")
    return x % n


def multiples_row(a: int, n: int) -> list[int]:
    """Рядок (7) доведення теореми 1: [0], [a], [2a], …, [(n−1)a]."""
    return [(k * a) % n for k in range(n)]


def solve_linear(a: int, b: int, n: int) -> list[int]:
    """Усі x ∈ ℤₙ з a x ≡ b (mod n): розв'язків gcd(a, n), якщо gcd | b, і нуль інакше."""
    d = math.gcd(a, n)
    if b % d:
        return []
    m = n // d
    x0 = (b // d) * inverse_mod(a // d, m) % m
    return [x0 + k * m for k in range(d)]


# ── Степені: приклад 7, порядок, теореми Ферма і Ейлера ────────────────────────


def pow_steps(a: int, e: int, n: int) -> list[tuple[int, int]]:
    """Швидке піднесення до степеня справа наліво: [(показник, aᵖᵒᵏᵃᶻⁿᶦᵏ mod n)] для 1, 2, 4, …"""
    out, k, base = [], 1, a % n
    while k <= e:
        out.append((k, base))
        base = base * base % n
        k *= 2
    return out


def pow_mod(a: int, e: int, n: int) -> tuple[int, int]:
    """(aᵉ mod n, кількість множень) — двійкове піднесення до степеня."""
    result, base, mults = 1 % n, a % n, 0
    while e:
        if e & 1:
            result = result * base % n
            mults += 1
        e >>= 1
        if e:
            base = base * base % n
            mults += 1
    return result, mults


def order(a: int, n: int) -> int:
    """Найменше k ≥ 1 з aᵏ ≡ 1 (mod n); gcd(a, n) має бути 1."""
    if math.gcd(a, n) != 1:
        raise ValueError("порядок визначений лише для оборотних")
    k, x = 1, a % n
    while x != 1 % n:
        x = x * a % n
        k += 1
    return k


def totient(n: int) -> int:
    return sum(math.gcd(k, n) == 1 for k in range(1, n + 1))


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def wilson(n: int) -> int:
    """(n − 1)! mod n: −1 для простих (Вільсон), 0 для складених n > 4."""
    f = 1
    for k in range(2, n):
        f = f * k % n
    return f


# ── Характеристика (с. 32–33) ───────────────────────────────────────────────────


def characteristic(add: Callable[[int, int], int], one: int, zero: int, limit: int = 10_000) -> int:
    """Найменше n з 1 + … + 1 (n разів) = 0; 0, якщо до `limit` такого немає."""
    s = one
    for n in range(1, limit + 1):
        if s == zero:
            return n
        s = add(s, one)
    return 0


def pascal_mod(rows: int, p: int) -> np.ndarray:
    """Трикутник Паскаля C(n, k) mod p, n < rows (нижній трикутник масиву)."""
    t = np.zeros((rows, rows), dtype=np.int64)
    t[:, 0] = 1
    for n in range(1, rows):
        t[n, 1 : n + 1] = (t[n - 1, :n] + t[n - 1, 1 : n + 1]) % p
    return t


def freshman_dream_holds(p: int) -> bool:
    """(a + b)ᵖ = aᵖ + bᵖ для всіх a, b ∈ ℤₚ."""
    return all(
        pow(a + b, p, p) == (pow(a, p, p) + pow(b, p, p)) % p
        for a, b in itertools.product(range(p), repeat=2)
    )


# ── Квадратні рівняння в ℤₚ (приклад 8) ────────────────────────────────────────


def sqrt_mod(a: int, p: int) -> list[int]:
    """Усі x з x² ≡ a (mod p), перебором (для навчальних p)."""
    return [x for x in range(p) if (x * x - a) % p == 0]


def quadratic_residues(p: int) -> list[int]:
    return sorted({x * x % p for x in range(1, p)})


def solve_quadratic(a: int, b: int, c: int, p: int) -> list[int]:
    """Корені a x² + b x + c у ℤₚ, p > 2 простe, a ≢ 0: (−b ± √D)/(2a)."""
    if p == 2 or a % p == 0:
        raise ValueError("формула потребує p ≠ 2 і a ≠ 0")
    d = (b * b - 4 * a * c) % p
    inv2a = inverse_mod(2 * a, p)
    return sorted({(-b + s) * inv2a % p for s in sqrt_mod(d, p)})


# ── Китайська теорема про лишки ─────────────────────────────────────────────────


def crt(residues: list[int], moduli: list[int]) -> tuple[int, int]:
    """x ≡ rᵢ (mod mᵢ) для попарно взаємно простих mᵢ → (x mod M, M)."""
    x, m = 0, 1
    for r, mi in zip(residues, moduli, strict=True):
        if math.gcd(m, mi) != 1:
            raise ValueError("модулі мають бути попарно взаємно прості")
        t = (r - x) * inverse_mod(m, mi) % mi
        x, m = x + m * t, m * mi
    return x % m, m


# ── Застосування ────────────────────────────────────────────────────────────────


def luhn_valid(number: str) -> bool:
    """Контрольна цифра банківських карток: сума в ℤ₁₀ з подвоєнням кожної другої цифри справа."""
    total = 0
    for i, ch in enumerate(reversed(number)):
        d = int(ch)
        if i % 2:
            d = d * 2 - 9 if d * 2 > 9 else d * 2
        total += d
    return total % 10 == 0


def isbn10_check(digits9: str) -> str:
    """Контрольна цифра ISBN-10: Σ (10 − i) dᵢ + d₁₀ ≡ 0 (mod 11); 10 пишуть як X."""
    s = sum((10 - i) * int(d) for i, d in enumerate(digits9))
    c = (-s) % 11
    return "X" if c == 10 else str(c)


def isbn10_detects(digits9: str) -> tuple[bool, bool]:
    """(ловить усі заміни однієї цифри, ловить усі перестановки сусідніх) — так, бо 11 просте."""
    full = digits9 + isbn10_check(digits9)
    vals = [10 if ch == "X" else int(ch) for ch in full]

    def ok(v):
        return sum((10 - i) * d for i, d in enumerate(v)) % 11 == 0

    single = all(
        not ok([*vals[:i], d, *vals[i + 1 :]])
        for i in range(10)
        for d in range(11 if i == 9 else 10)
        if d != vals[i]
    )
    swaps = all(
        not ok([*vals[:i], vals[i + 1], vals[i], *vals[i + 2 :]])
        for i in range(9)
        if vals[i] != vals[i + 1]
    )
    return single, swaps


def lcg(seed: int, a: int, c: int, m: int, count: int) -> np.ndarray:
    """Лінійний конгруентний генератор x_{k+1} = a x_k + c (mod m)."""
    out = np.empty(count, dtype=np.int64)
    x = seed
    for k in range(count):
        x = (a * x + c) % m
        out[k] = x
    return out


def randu(seed: int, count: int) -> np.ndarray:
    """RANDU (IBM, 1960-ті): a = 65539, m = 2³¹ — трійки лежать на 15 площинах, бо a² ≡ 6a − 9."""
    return lcg(seed, 65539, 0, 2**31, count)


def lcg_period(a: int, c: int, m: int, seed: int = 0) -> int:
    seen: dict[int, int] = {}
    x, k = seed, 0
    while x not in seen:
        seen[x] = k
        x = (a * x + c) % m
        k += 1
    return k - seen[x]


def diffie_hellman(p: int, g: int, a: int, b: int) -> tuple[int, int, int, int]:
    """(A, B, спільний ключ у Аліси, спільний ключ у Боба) на іграшкових параметрах."""
    big_a, big_b = pow(g, a, p), pow(g, b, p)
    return big_a, big_b, pow(big_b, a, p), pow(big_a, b, p)


def rsa_keys(p: int, q: int, e: int) -> tuple[int, int]:
    """(n, d): d = e⁻¹ mod φ(n) = (p − 1)(q − 1)."""
    return p * q, inverse_mod(e, (p - 1) * (q - 1))


def wraparound(x: np.ndarray, bits: int = 8) -> np.ndarray:
    """Знакове ціле на `bits` бітах — представник класу в ℤ_{2^bits} з [−2^{bits−1}, 2^{bits−1})."""
    m = 1 << bits
    return (np.asarray(x, dtype=np.int64) + m // 2) % m - m // 2
