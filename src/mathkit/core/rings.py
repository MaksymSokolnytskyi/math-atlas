"""Кільця й поля зі скінченними таблицями (Вінберг, гл. 1 §3) і кілька нескінченних моделей.

Кільце за Вінбергом — абелева група за додаванням з множенням, дистрибутивним з обох боків;
асоціативність, комутативність і одиниця — **додаткові** властивості. Тому `FiniteRing` перевіряє
їх окремо і, як `Magma`, повертає свідків порушень, а не просто False.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Hashable, Iterable
from dataclasses import dataclass
from fractions import Fraction

import numpy as np

from mathkit.core.structures import Magma


@dataclass(frozen=True)
class FiniteRing:
    """Скінченна множина з двома операціями, заданими таблицями."""

    add: Magma
    mul: Magma

    @classmethod
    def of(cls, elements: Iterable[Hashable], add: Callable, mul: Callable) -> FiniteRing:
        els = tuple(elements)
        return cls(Magma.of(els, add), Magma.of(els, mul))

    @property
    def elements(self) -> tuple[Hashable, ...]:
        return self.add.elements

    def __len__(self) -> int:
        return len(self.elements)

    # ── аксіоми ──
    @property
    def zero(self) -> Hashable | None:
        return self.add.identity()

    def neg(self, a: Hashable) -> Hashable:
        z = self.zero
        return next(b for b in self.elements if self.add(a, b) == z)

    def distributivity_witness(self) -> tuple[str, Hashable, Hashable, Hashable] | None:
        """('left', a, b, c), якщо a(b+c) ≠ ab+ac; ('right', …), якщо (a+b)c ≠ ac+bc."""
        A, M = self.add, self.mul
        for a, b, c in itertools.product(self.elements, repeat=3):
            if M(a, A(b, c)) != A(M(a, b), M(a, c)):
                return "left", a, b, c
            if M(A(a, b), c) != A(M(a, c), M(b, c)):
                return "right", a, b, c
        return None

    def is_ring(self) -> bool:
        """Означення 1: (K, +) — абелева група, множення дистрибутивне з обох боків."""
        a = self.add
        return a.commutative() and a.is_group() and self.distributivity_witness() is None

    def commutative(self) -> bool:
        return self.mul.commutative()

    def associative(self) -> bool:
        return self.mul.associative()

    @property
    def one(self) -> Hashable | None:
        return self.mul.identity()

    # ── оборотні й дільники нуля ──
    def units(self) -> list[Hashable]:
        e = self.one
        if e is None:
            return []
        return [
            a
            for a in self.elements
            if any(self.mul(a, b) == e == self.mul(b, a) for b in self.elements)
        ]

    def inverse(self, a: Hashable) -> Hashable | None:
        e = self.one
        return next((b for b in self.elements if self.mul(a, b) == e == self.mul(b, a)), None)

    def zero_divisors(self) -> list[Hashable]:
        """Ненульові a, для яких ab = 0 або ba = 0 при деякому ненульовому b."""
        z, M = self.zero, self.mul
        nz = [x for x in self.elements if x != z]
        return [a for a in nz if any(M(a, b) == z or M(b, a) == z for b in nz)]

    def nilpotents(self) -> list[Hashable]:
        out = []
        for a in self.elements:
            x = a
            for _ in range(len(self) + 1):
                if x == self.zero:
                    out.append(a)
                    break
                x = self.mul(x, a)
        return out

    def idempotents(self) -> list[Hashable]:
        return [a for a in self.elements if self.mul(a, a) == a]

    def is_domain(self) -> bool:
        """Комутативне асоціативне кільце з одиницею 1 ≠ 0 без дільників нуля."""
        return (
            self.is_ring() and self.commutative() and self.associative()
            and self.one is not None and self.one != self.zero and not self.zero_divisors()
        )  # fmt: skip

    def is_field(self) -> bool:
        """Означення 2: комутативне асоціативне кільце з одиницею, кожен ненульовий — оборотний;
        кільце з одного нуля полем не вважаємо (зауваження 3)."""
        if not (self.is_ring() and self.commutative() and self.associative()):
            return False
        e = self.one
        if e is None or e == self.zero:
            return False
        return len(self.units()) == len(self) - 1

    # ── підкільця ──
    def is_subring(self, subset: Iterable[Hashable]) -> bool:
        """Означення 3: підгрупа за додаванням, замкнена щодо множення."""
        s = set(subset)
        if self.zero not in s:
            return False
        return all(self.add(a, self.neg(b)) in s and self.mul(a, b) in s for a in s for b in s)

    def subrings(self) -> list[frozenset]:
        out = []
        z = self.zero
        others = [x for x in self.elements if x != z]
        for r in range(len(others) + 1):
            for c in itertools.combinations(others, r):
                s = frozenset((z, *c))
                if self.is_subring(s):
                    out.append(s)
        return out

    def is_subfield(self, subset: Iterable[Hashable]) -> bool:
        """Означення 4: підкільце, що містить 1 і обернені до своїх ненульових елементів."""
        s = set(subset)
        e = self.one
        return (
            self.is_subring(s) and e in s
            and all(self.inverse(a) in s for a in s if a != self.zero)
        )  # fmt: skip


# ── конкретні кільця ───────────────────────────────────────────────────────────


def zmod(n: int) -> FiniteRing:
    return FiniteRing.of(range(n), lambda a, b: (a + b) % n, lambda a, b: a * b % n)


def multiples_mod(d: int, n: int) -> FiniteRing:
    """dℤ/nℤ — підкільце ℤ/n (може не мати одиниці або мати свою, відмінну від 1)."""
    return FiniteRing.of(range(0, n, d), lambda a, b: (a + b) % n, lambda a, b: a * b % n)


def boolean_ring(x: Iterable[Hashable]) -> FiniteRing:
    """2^X з симетричною різницею й перетином (задача 1 Вінберга)."""
    xs = list(x)
    subsets = [frozenset(c) for r in range(len(xs) + 1) for c in itertools.combinations(xs, r)]
    return FiniteRing.of(subsets, lambda a, b: a ^ b, lambda a, b: a & b)


def gf4() -> FiniteRing:
    """Поле з 4 елементів: 𝔽₂[t]/(t² + t + 1); елемент a + bt кодуємо парою (a, b)."""

    def mul(p, q):
        a, b = p
        c, d = q
        # (a + bt)(c + dt) = ac + (ad + bc)t + bd t², t² = t + 1
        return ((a * c + b * d) % 2, (a * d + b * c + b * d) % 2)

    els = [(0, 0), (1, 0), (0, 1), (1, 1)]
    return FiniteRing.of(els, lambda p, q: ((p[0] + q[0]) % 2, (p[1] + q[1]) % 2), mul)


def mat2(n: int) -> FiniteRing:
    """2×2-матриці над ℤ/n (кортеж (a, b, c, d) — [[a, b], [c, d]])."""

    def mul(p, q):
        a, b, c, d = p
        e, f, g, h = q
        return ((a * e + b * g) % n, (a * f + b * h) % n, (c * e + d * g) % n, (c * f + d * h) % n)

    els = list(itertools.product(range(n), repeat=4))
    return FiniteRing.of(
        els, lambda p, q: tuple((x + y) % n for x, y in zip(p, q, strict=True)), mul
    )


def dual_add(p, q, n: int | None = None):
    s = (p[0] + q[0], p[1] + q[1])
    return s if n is None else (s[0] % n, s[1] % n)


def dual_mul(p, q, n: int | None = None):
    """(a + bε)(c + dε) = ac + (ad + bc)ε, бо ε² = 0."""
    s = (p[0] * q[0], p[0] * q[1] + p[1] * q[0])
    return s if n is None else (s[0] % n, s[1] % n)


def dual_mod(n: int) -> FiniteRing:
    """Дуальні числа над ℤ/n: a + bε, ε² = 0 (таблиця — лише для малих n)."""
    els = list(itertools.product(range(n), repeat=2))
    return FiniteRing.of(els, lambda p, q: dual_add(p, q, n), lambda p, q: dual_mul(p, q, n))


def dual_poly(coeffs, x):
    """Схема Горнера для c₀ + c₁x + … над дуальними числами: повертає (f(a), f'(a)) при x = a + ε."""
    acc = (0, 0)
    for c in reversed(coeffs):
        acc = dual_add(dual_mul(acc, x), (c, 0))
    return acc


def functions_ring(points: int, values: int) -> FiniteRing:
    """Функції з {0..points−1} у ℤ/values з поточковими операціями (приклад 3 Вінберга)."""
    els = list(itertools.product(range(values), repeat=points))

    def pw(op):
        return lambda f, g: tuple(op(a, b) % values for a, b in zip(f, g, strict=True))

    return FiniteRing.of(els, pw(lambda a, b: a + b), pw(lambda a, b: a * b))


# ── ℤ/n без таблиць: формули для задач ────────────────────────────────────────


def zmod_units(n: int) -> list[int]:
    return [a for a in range(1, n) if math.gcd(a, n) == 1] if n > 1 else []


def zmod_zero_divisors(n: int) -> list[int]:
    return [a for a in range(1, n) if math.gcd(a, n) > 1]


def zmod_idempotents(n: int) -> list[int]:
    return [a for a in range(n) if a * a % n == a]


def zmod_nilpotents(n: int) -> list[int]:
    """a нільпотентний ⇔ rad(n) | a."""
    r = radical(n)
    return list(range(0, n, r))


def prime_factors(n: int) -> list[int]:
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def radical(n: int) -> int:
    return math.prod(prime_factors(n)) if n > 1 else 1


def crt_idempotents(n: int) -> dict[frozenset[int], int]:
    """Ідемпотенти ℤ/n через КТЛ: для кожної множини S простих дільників — e ≡ 1 mod pᵏ (p ∈ S),
    e ≡ 0 mod pᵏ (p ∉ S)."""
    ps = prime_factors(n)
    powers = {}
    m = n
    for p in ps:
        k = 1
        while m % p == 0:
            m //= p
            k *= p
        powers[p] = k
    out = {}
    for r in range(len(ps) + 1):
        for s in itertools.combinations(ps, r):
            e = next(
                x
                for x in range(n)
                if all((x % powers[p]) == (1 if p in s else 0) % powers[p] for p in ps)
            )
            out[frozenset(s)] = e
    return out


# ── ℤ[√2]: одиниці й рівняння Пелля ──────────────────────────────────────────


def zsqrt2_mul(p: tuple[int, int], q: tuple[int, int]) -> tuple[int, int]:
    """(a + b√2)(c + d√2) = (ac + 2bd) + (ad + bc)√2."""
    a, b = p
    c, d = q
    return (a * c + 2 * b * d, a * d + b * c)


def zsqrt2_norm(p: tuple[int, int]) -> int:
    return p[0] ** 2 - 2 * p[1] ** 2


def zsqrt2_units(k: int) -> list[tuple[int, int]]:
    """±(1 + √2)ⁿ, |n| ≤ k."""
    pos, x = [(1, 0)], (1, 0)
    for _ in range(k):
        x = zsqrt2_mul(x, (1, 1))
        pos.append(x)
    neg, x = [], (1, 0)
    for _ in range(k):
        x = zsqrt2_mul(x, (-1, 1))
        neg.append(x)
    return neg[::-1] + pos


def qsqrt2_inverse(a: Fraction, b: Fraction) -> tuple[Fraction, Fraction]:
    """(a + b√2)⁻¹ = (a − b√2)/(a² − 2b²) у ℚ(√2)."""
    n = a * a - 2 * b * b
    return a / n, -b / n


# ── векторний добуток: антикомутативність і тотожність Якобі ──────────────────


def jacobi_sum(a, b, c) -> np.ndarray:
    a, b, c = (np.asarray(v, dtype=float) for v in (a, b, c))
    return np.cross(np.cross(a, b), c) + np.cross(np.cross(b, c), a) + np.cross(np.cross(c, a), b)


# ── «кільце» чисел з рухомою комою ─────────────────────────────────────────────


def float_failure_rates(n: int, rng: np.random.Generator, dtype=np.float32) -> dict[str, float]:
    """Частка трійок, на яких ламаються асоціативність додавання, множення й дистрибутивність."""
    x = (rng.standard_normal((3, n)) * 10.0 ** rng.integers(-3, 4, size=(3, n))).astype(dtype)
    a, b, c = x
    return {
        "add_assoc": float(np.mean((a + b) + c != a + (b + c))),
        "mul_assoc": float(np.mean((a * b) * c != a * (b * c))),
        "distrib": float(np.mean(a * (b + c) != a * b + a * c)),
    }


# ── дистрибутивність як економія ─────────────────────────────────────────────


def sum_of_products_naive(f: np.ndarray, g: np.ndarray) -> tuple[float, int]:
    """Σ_{i,j} f_i g_j «в лоб»: n·m множень і n·m − 1 додавань."""
    return float(sum(fi * gj for fi in f for gj in g)), 2 * len(f) * len(g) - 1


def sum_of_products_factored(f: np.ndarray, g: np.ndarray) -> tuple[float, int]:
    """(Σ f_i)(Σ g_j): дистрибутивність зводить до n + m − 1 операцій."""
    return float(np.sum(f) * np.sum(g)), len(f) + len(g) - 1
