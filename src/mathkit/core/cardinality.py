"""Потужності: явні бієкції, діагональні аргументи, зліченність, континуум (Шварц, гл. I §5).

Усе, що в параграфі стверджується «існує бієкція», тут побудовано явно і перевіряється тестами:
спарювання Кантора ℕ×ℕ → ℕ, перелік раціональних (Калкін–Вілф), бієкція Бернштейна з двох
ін'єкцій, діагональ Кантора, канторова множина, алгебраїчні числа за висотою, криві Мортона й
Гільберта (ℝ² ↔ ℝ «на рівні цифр»).
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Hashable, Iterable, Iterator
from fractions import Fraction

import numpy as np

# ── ℕ × ℕ ≅ ℕ (с. 32) ───────────────────────────────────────────────────────


def cantor_pair(m: int, n: int) -> int:
    """Номер пари (m, n) при обході діагоналями m + n = const (с. 32): спершу (s, 0), …, (0, s)."""
    s = m + n
    return s * (s + 1) // 2 + n


def cantor_unpair(k: int) -> tuple[int, int]:
    """Обернене до cantor_pair: номер діагоналі s — найбільше з s(s+1)/2 ≤ k."""
    s = (math.isqrt(8 * k + 1) - 1) // 2
    n = k - s * (s + 1) // 2
    return s - n, n


# ── ℚ₊ зліченна: дерево Калкіна–Вілфа ───────────────────────────────────────


def calkin_wilf() -> Iterator[Fraction]:
    """1, 1/2, 2, 1/3, 3/2, 2/3, 3, … — кожне додатне раціональне рівно один раз (Ньюмен)."""
    x = Fraction(1)
    while True:
        yield x
        x = 1 / (2 * math.floor(x) - x + 1)


def calkin_wilf_path(q: Fraction) -> str:
    """Шлях від кореня 1/1 до q: L — до a/(a+b), R — до (a+b)/b (у дереві від кореня вниз)."""
    if q <= 0:
        raise ValueError("лише додатні раціональні")
    a, b = q.numerator, q.denominator
    steps: list[str] = []
    while (a, b) != (1, 1):
        if a < b:  # q = a/(a+b') — лівий син
            steps.append("L")
            b -= a
        else:  # q = (a'+b)/b — правий син
            steps.append("R")
            a -= b
    return "".join(reversed(steps))


def calkin_wilf_index(q: Fraction) -> int:
    """Номер q (з 1) у переліку calkin_wilf: двійковий запис = 1, далі шлях (L=0, R=1)."""
    return int("1" + calkin_wilf_path(q).replace("L", "0").replace("R", "1"), 2)


def calkin_wilf_nth(k: int) -> Fraction:
    """k-те раціональне (k ≥ 1) за двійковим записом k."""
    a, b = 1, 1
    for bit in bin(k)[3:]:
        if bit == "0":
            b = a + b
        else:
            a = a + b
    return Fraction(a, b)


# ── теорема Бернштейна: бієкція з двох ін'єкцій ──────────────────────────────


def bernstein(
    f: Callable[[Hashable], Hashable],
    g: Callable[[Hashable], Hashable],
    f_inv: Callable[[Hashable], Hashable | None],
    g_inv: Callable[[Hashable], Hashable | None],
    max_steps: int = 10_000,
) -> Callable[[Hashable], Hashable]:
    """h: A → B з ін'єкцій f: A → B і g: B → A (доведення ланцюгами).

    Йдемо від a назад: a ← g ← f ← … Якщо ланцюг обривається в A (у a немає g-прообразу) або
    нескінченний — h(a) = f(a); якщо обривається в B — h(a) = g⁻¹(a). f_inv / g_inv повертають
    прообраз або None. Нескінченний ланцюг розпізнаємо циклом або лімітом кроків.
    """

    def h(a: Hashable) -> Hashable:
        return f(a) if chain_type(a, f_inv, g_inv, max_steps) in ("A", "∞") else g_inv(a)

    return h


def chain_type(
    a: Hashable,
    f_inv: Callable[[Hashable], Hashable | None],
    g_inv: Callable[[Hashable], Hashable | None],
    max_steps: int = 10_000,
) -> str:
    """«A» — ланцюг обривається в A, «B» — в B, «∞» — нескінченний назад (або цикл)."""
    seen: set[tuple[str, Hashable]] = set()
    x, side = a, "A"
    for _ in range(max_steps):
        if (side, x) in seen:
            return "∞"
        seen.add((side, x))
        prev = g_inv(x) if side == "A" else f_inv(x)
        if prev is None:
            return side
        x, side = prev, ("B" if side == "A" else "A")
    return "∞"


def knaster_tarski_iterates(
    step: Callable[[frozenset], frozenset], start: frozenset = frozenset(), n: int = 20
) -> list[frozenset]:
    """∅ ⊂ φ(∅) ⊂ φ²(∅) ⊂ … для зростаючого φ на 𝔓(A) (§01.04: 𝔓(A) — повна ґратка)."""
    out = [start]
    for _ in range(n):
        out.append(step(out[-1]))
    return out


# ── діагональні аргументи ───────────────────────────────────────────────────


def cantor_diagonal_set(universe: Iterable[Hashable], f: Callable[[Hashable], set]) -> set:
    """Теорема 6: D = {x : x ∉ f(x)} не має прообразу під f."""
    return {x for x in universe if x not in f(x)}


def escape_digits(rows: list[str]) -> str:
    """Теорема 9: n-та цифра відрізняється від n-ї цифри n-го рядка і лежить у 1..8."""
    return "".join("2" if r[n] == "1" else "1" for n, r in enumerate(rows))


# ── функції множин: E^F, каррінг (теорема 4) ─────────────────────────────────


def all_maps(dom: list, cod: list) -> list[dict]:
    """E^F як список словників F → E."""
    return [dict(zip(dom, vals, strict=True)) for vals in itertools.product(cod, repeat=len(dom))]


def curry(f: dict, xs: list, ys: list) -> dict:
    """E^{F×G} → (E^F)^G: f ↦ (y ↦ f_y), f_y(x) = f(x, y)  — доведення (I, 5; 1)."""
    return {y: tuple(f[(x, y)] for x in xs) for y in ys}


def uncurry(c: dict, xs: list, ys: list) -> dict:
    return {(x, y): c[y][i] for i, x in enumerate(xs) for y in ys}


# ── канторова множина: континуум довжини нуль ────────────────────────────────


def cantor_intervals(level: int) -> list[tuple[Fraction, Fraction]]:
    """Відрізки рівня n: 2ⁿ відрізків довжини 3⁻ⁿ."""
    segs = [(Fraction(0), Fraction(1))]
    for _ in range(level):
        segs = [p for a, b in segs for p in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    return segs


def in_cantor(x: Fraction, max_steps: int = 200) -> bool:
    """Чи лежить раціональне x у канторовій множині: трійкові цифри без 1 (з циклом — точно)."""
    if not 0 <= x <= 1:
        return False
    seen: set[Fraction] = set()
    for _ in range(max_steps):
        if x in (0, 1) or x in seen:
            return True
        seen.add(x)
        if Fraction(1, 3) < x < Fraction(2, 3):
            return False
        x = 3 * x if x <= Fraction(1, 3) else 3 * x - 2
    return True


def cantor_function(x: float, depth: int = 40) -> float:
    """Канторова драбина: трійкові 0/2 → двійкові 0/1, до першої одиниці."""
    if x >= 1:
        return 1.0
    y, w = 0.0, 0.5
    for _ in range(depth):
        x *= 3
        d = int(x)
        x -= d
        if d == 1:
            return y + w
        y += w * (d // 2)
        w /= 2
    return y


def cantor_to_unit(digits: str) -> Fraction:
    """Сюр'єкція канторової множини на [0, 1]: трійкові 0/2 → двійкові 0/1 (скінченний префікс)."""
    return sum(
        (Fraction(int(d) // 2, 2 ** (k + 1)) for k, d in enumerate(digits)), start=Fraction(0)
    )


# ── алгебраїчні числа за висотою Кантора ─────────────────────────────────────


def _signed_compositions(length: int, budget: int) -> Iterator[tuple[int, ...]]:
    """Цілі набори довжини length ≥ 1 з Σ|cᵢ| = budget, у лексикографічному порядку."""
    if length == 1:
        yield from ((-budget,), (budget,)) if budget else ((0,),)
        return
    for c in range(-budget, budget + 1):
        for rest in _signed_compositions(length - 1, budget - abs(c)):
            yield (c, *rest)


def integer_polynomials(height: int) -> Iterator[tuple[int, ...]]:
    """Многочлени a_n x^n + … + a_0, a_n > 0, з висотою Кантора n + Σ|a_i| = height, n ≥ 1."""
    for n in range(1, height):
        budget = height - n
        for lead in range(1, budget + 1):
            for rest in _signed_compositions(n, budget - lead):
                yield (lead, *rest)


def algebraic_numbers(max_height: int, real_only: bool = False, tol: float = 1e-9) -> np.ndarray:
    """Усі корені многочленів висоти ≤ max_height (дублікати злиті з точністю tol)."""
    roots: list[complex] = []
    for h in range(2, max_height + 1):
        for p in integer_polynomials(h):
            roots.extend(np.roots(p))
    z = np.array(roots, dtype=complex)
    if real_only:
        z = z[np.abs(z.imag) < tol].real.astype(complex)
    key = np.round(z.real / tol) + 1j * np.round(z.imag / tol)
    _, idx = np.unique(key, return_index=True)
    out = z[np.sort(idx)]
    return out.real if real_only else out


# ── «ℝ² ≅ ℝ» на рівні цифр: криві Мортона й Гільберта ────────────────────────


def morton(x: int, y: int, bits: int) -> int:
    """Чергуємо біти x і y: (x, y) ↦ z — бієкція [0, 2^b)² → [0, 4^b) (Z-порядок)."""
    z = 0
    for i in range(bits):
        z |= ((x >> i) & 1) << (2 * i) | ((y >> i) & 1) << (2 * i + 1)
    return z


def hilbert_d2xy(order: int, d: int) -> tuple[int, int]:
    """Клітинка d-го кроку кривої Гільберта порядку order на сітці 2^order × 2^order."""
    x = y = 0
    t, s = d, 1
    while s < 2**order:
        rx = 1 & (t // 2)
        ry = 1 & (t ^ rx)
        if ry == 0:
            if rx == 1:
                x, y = s - 1 - x, s - 1 - y
            x, y = y, x
        x += s * rx
        y += s * ry
        t //= 4
        s *= 2
    return x, y


# ── числа Ліувілля ───────────────────────────────────────────────────────────


def liouville_partial(n: int, base: int = 10) -> Fraction:
    """L_n = Σ_{k=1}^{n} base^(−k!) — раціональне наближення з q_n = base^(n!)."""
    return sum((Fraction(1, base ** math.factorial(k)) for k in range(1, n + 1)), Fraction(0))


# ── задачі § ─────────────────────────────────────────────────────────────────


def halving_bijection(x: Fraction) -> Fraction:
    """Задача 1: бієкція Бернштейна для f(x) = x/2, g = id між [0,1] і [0,1[.

    h(x) = x/2 на {0} ∪ {2⁻ᵏ : k ≥ 0} (ланцюг обривається в A або цикл), інакше h(x) = x.
    """
    if x == 0:
        return Fraction(0)
    k = Fraction(1) / x
    if k.denominator == 1 and k.numerator & (k.numerator - 1) == 0:
        return x / 2
    return x


def ternary_digits(x: Fraction, n: int) -> list[int]:
    """Перші n трійкових цифр x ∈ [0, 1)."""
    out = []
    for _ in range(n):
        x *= 3
        d = int(x)
        out.append(d)
        x -= d
    return out


def cantor_sum_split(x: Fraction, n: int) -> tuple[Fraction, Fraction]:
    """Задача 3: x ∈ [0, 2) як a + b з a, b у канторовій множині (з точністю 3⁻ⁿ).

    y = x/2 має трійкові цифри tₖ; 2tₖ ∈ {0, 2, 4} = aₖ + bₖ з aₖ, bₖ ∈ {0, 2}.
    """
    a = b = Fraction(0)
    for k, t in enumerate(ternary_digits(x / 2, n), 1):
        ak, bk = {0: (0, 0), 1: (2, 0), 2: (2, 2)}[t]
        a += Fraction(ak, 3**k)
        b += Fraction(bk, 3**k)
    return a, b


def algebraic_reals_up_to(height: int) -> list[Fraction]:
    """Задача 4: усі дійсні алгебраїчні числа висоти ≤ height, які є раціональними — точно.

    (Для height ≤ 4 інших і немає; функція перевіряє раціональні корені p/q з p | a₀, q | aₙ.)
    """
    found: set[Fraction] = set()
    for h in range(2, height + 1):
        for coeffs in integer_polynomials(h):
            a0 = next(c for c in reversed(coeffs) if c != 0)
            lead = coeffs[0]
            zero_root = coeffs[-1] == 0
            if zero_root:
                found.add(Fraction(0))
            for p in _divisors(abs(a0)):
                for q in _divisors(lead):
                    for r in (Fraction(p, q), Fraction(-p, q)):
                        if sum(c * r ** (len(coeffs) - 1 - i) for i, c in enumerate(coeffs)) == 0:
                            found.add(r)
    return sorted(found)


def _divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def polynomial_count(height: int) -> int:
    """Скільки многочленів висоти рівно height (скінченно — ключ до зліченності)."""
    return sum(1 for _ in integer_polynomials(height))


def rational_jump_cdf(x: float | Fraction, n_terms: int = 2000) -> float:
    """Задача 5: F(x) = Σ_{k: q_k ≤ x} 2⁻ᵏ по раціональних q_k ∈ ]0, 1[ у порядку Калкіна–Вілфа.

    Монотонна, стрибок 2⁻ᵏ у кожному раціональному q_k — розривна в кожній раціональній точці.
    """
    total, k = 0.0, 0
    for q in itertools.islice(calkin_wilf(), 4 * n_terms):
        if q < 1:
            k += 1
            if q <= x:
                total += 2.0**-k
            if k >= n_terms:
                break
    return total


def rationals_in_unit(n: int) -> list[Fraction]:
    """Перші n раціональних з ]0, 1[ у порядку Калкіна–Вілфа (номери стрибків задачі 5)."""
    return list(itertools.islice((q for q in calkin_wilf() if q < 1), n))
