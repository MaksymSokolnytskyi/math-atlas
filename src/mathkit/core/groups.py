"""Скінченні групи: перестановки (фактогрупи, Шварц гл. I §3) і абелеві групи ℤ/n, (ℤ/n)*, ℤ², ℝ
(Вінберг гл. 1 §2); групи перетворень, підгрупи, O₂, Dₙ (гл. 4 §1);
рівність фігур і транзитивність (гл. 4 §2); порядки, цикли, циклічні групи (гл. 4 §3);
системи твірних, граф Келі, SL₂(ℤ) = ⟨S, T⟩ (гл. 4 §4); суміжні класи, Лагранж, орбіти й
стабілізатори, нормальні підгрупи й фактогрупи, лема Бернсайда, синдромне декодування (гл. 4 §5);
гомоморфізми, ядро, теорема про гомоморфізм, знак, S₄ → S₃, обертання куба ≅ S₄ (гл. 4 §6).

Перестановка {0,…,n−1} — кортеж p, де p[i] — образ i. Добуток — композиція: (p·q)(i) = p(q(i)),
тобто спершу q, потім p, як і g∘f у §2.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Hashable, Iterable, Sequence
from fractions import Fraction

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


# ── групи перетворень і підгрупи (Вінберг, гл. 4 §1) ─────────────────────────


def two_row(top: Sequence[int], bottom: Sequence[int]) -> Perm:
    """Підстановка з двохрядкового запису (1-базового): top[k] ↦ bottom[k]. Порядок стовпчиків
    не важливий — тому кожна σ ∈ Sₙ має n! записів."""
    out = [0] * len(top)
    for i, j in zip(top, bottom, strict=True):
        out[i - 1] = j - 1
    return tuple(out)


def two_row_of(p: Perm) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Стандартний двохрядковий запис (верхній рядок 1, …, n)."""
    return tuple(range(1, len(p) + 1)), tuple(x + 1 for x in p)


def generate(gens: Iterable[Hashable], op, e: Hashable) -> frozenset:
    """Підгрупа, породжена gens у скінченній групі: замикання {e} ∪ gens щодо множення.

    Для скінченної групи обернені додавати не треба: a⁻¹ = a^{m−1}, де m — порядок a.
    """
    gens = list(gens)
    seen = {e}
    frontier = [e]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = op(x, g)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        frontier = nxt
    return frozenset(seen)


def poly_stabilizer(f, n: int) -> list[Perm]:
    """Sym f = {σ ∈ Sₙ : f(x_σ(1), …, x_σ(n)) = f} (приклад 8); f — словник з `mvpoly`."""
    from mathkit.core.mvpoly import mv_norm, permute

    g = mv_norm(f)
    return [s for s in symmetric_group(n) if mv_norm(permute(g, s)) == g]


def dihedral(n: int) -> frozenset[Perm]:
    """Dₙ як підстановки вершин 0, …, n−1 правильного n-кутника: поворот i ↦ i+1 і відбиття
    i ↦ −i (mod n) породжують 2n елементів (приклад 11)."""
    r = tuple((i + 1) % n for i in range(n))
    s = tuple((-i) % n for i in range(n))
    return generate([r, s], mul, identity(n))


def o2(alpha: float, det: int = 1) -> np.ndarray:
    """Елемент O₂: (3) поворот на α при det = 1, (4) відбиття відносно прямої під кутом α/2 при
    det = −1."""
    c, s = math.cos(alpha), math.sin(alpha)
    if det == 1:
        return np.array([[c, -s], [s, c]])
    return np.array([[c, s], [s, -c]])


def o2_params(m: np.ndarray, tol: float = 1e-9) -> tuple[float, int]:
    """Обернене до `o2`: (α, det) для ортогональної 2×2 матриці (виведення (2) ⇒ (3)/(4))."""
    m = np.asarray(m, dtype=float)
    if not np.allclose(m.T @ m, np.eye(2), atol=tol):
        raise ValueError("матриця не ортогональна")
    alpha = math.atan2(m[1, 0], m[0, 0])
    return alpha, round(np.linalg.det(m))


def is_orthogonal(m: np.ndarray, tol: float = 1e-9) -> bool:
    m = np.asarray(m, dtype=float)
    return bool(np.allclose(m.T @ m, np.eye(len(m)), atol=tol))


def gl2_mod(p: int) -> list[tuple[int, int, int, int]]:
    """GL₂(𝔽_p) як четвірки (a, b, c, d) з ad − bc ≢ 0; їх (p² − 1)(p² − p)."""
    return [m for m in itertools.product(range(p), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % p]


def mat2_mul_mod(x, y, p: int) -> tuple[int, int, int, int]:
    a, b, c, d = x
    e, f, g, h = y
    return ((a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p)


# Задача 2 Вінберга (с. 158): таблиця множення на {А, Б, В, Г, Д, Е}; рядок — лівий множник.
PROBLEM2_ELEMENTS = "АБВГДЕ"
PROBLEM2_ROWS = ("ЕДГВБА", "ВГДЕАБ", "БАЕДГВ", "ДЕАБВГ", "ГВБАЕД", "АБВГДЕ")


def problem2_table() -> dict[tuple[str, str], str]:
    els = PROBLEM2_ELEMENTS
    return {(a, b): PROBLEM2_ROWS[i][j] for i, a in enumerate(els) for j, b in enumerate(els)}


def right_identity_and_inverses(elements: Sequence[Hashable], op) -> tuple | None:
    """Задача 3: пара (e, {a: a⁻¹}) з a·e = a і a·a⁻¹ = e для всіх a, якщо така є."""
    for e in elements:
        if all(op(a, e) == a for a in elements):
            inv_map = {}
            for a in elements:
                b = next((b for b in elements if op(a, b) == e), None)
                if b is None:
                    break
                inv_map[a] = b
            else:
                return e, inv_map
    return None


# ── група гомеоморфізмів відрізка (задача 1 Вінберга) ──────────────────────


def monotone_inverse(values: np.ndarray, grid: np.ndarray) -> np.ndarray:
    """f⁻¹ на сітці для строго зростаючої f, заданої значеннями на тій самій сітці."""
    return np.interp(grid, values, grid)


def compose_on_grid(f_vals: np.ndarray, g_vals: np.ndarray, grid: np.ndarray) -> np.ndarray:
    """(f∘g) на сітці: f задана значеннями, g — теж."""
    return np.interp(g_vals, grid, f_vals)


# ── Гл. 4 §2: рівність фігур щодо множини перетворень, транзитивність ───────


def image(p: Perm, figure: Iterable[int]) -> frozenset[int]:
    """φ(F) для підстановки φ і фігури F ⊂ {0, …, n−1}."""
    return frozenset(p[i] for i in figure)


def figure_relation(s: Iterable[Perm], n: int) -> set[tuple[frozenset, frozenset]]:
    """Відношення F₁ ~ F₂ ⟺ ∃φ ∈ S: φ(F₁) = F₂ на всіх фігурах F ⊂ {0, …, n−1}."""
    figs = [frozenset(c) for k in range(n + 1) for c in itertools.combinations(range(n), k)]
    return {(f, image(p, f)) for p in s for f in figs}


def relation_axioms(rel: set[tuple], n: int) -> dict[str, bool]:
    """Які з аксіом еквівалентності (рефлексивність, симетричність, транзитивність) виконано."""
    figs = [frozenset(c) for k in range(n + 1) for c in itertools.combinations(range(n), k)]
    succ: dict[frozenset, set[frozenset]] = {f: set() for f in figs}
    for a, b in rel:
        succ[a].add(b)
    return {
        "reflexive": all((f, f) in rel for f in figs),
        "symmetric": all((b, a) in rel for a, b in rel),
        "transitive": all((a, c) in rel for a, b in rel for c in succ[b]),
    }


def orbits(s: Iterable[Perm], n: int) -> list[frozenset[int]]:
    """Орбіти групи підстановок на {0, …, n−1} (для групи — класи «рівних точок»)."""
    s = list(s)
    left = set(range(n))
    out = []
    while left:
        x = min(left)
        orb = {p[x] for p in s} | {x}
        out.append(frozenset(orb))
        left -= orb
    return out


def is_transitive(s: Iterable[Perm], n: int) -> bool:
    """Означення 1 §2: для будь-яких x, y є φ ∈ S з φ(x) = y."""
    s = list(s)
    return all(any(p[x] == y for p in s) for x in range(n) for y in range(n))


# ── Гл. 4 §3: степені, порядки, циклічні групи ──────────────────────────────


def power(g: Hashable, k: int, op, e: Hashable, inverse) -> Hashable:
    """gᵏ для цілого k: g·…·g, e, g⁻¹·…·g⁻¹ — означення з с. 166."""
    base = g if k >= 0 else inverse(g)
    out = e
    for _ in range(abs(k)):
        out = op(out, base)
    return out


def element_order(g: Hashable, op, e: Hashable, limit: int = 10_000) -> int | None:
    """ord g: найменше m ≥ 1 з gᵐ = e; None, якщо такого немає до limit (ord g = ∞)."""
    x = g
    for m in range(1, limit + 1):
        if x == e:
            return m
        x = op(x, g)
    return None


def cyclic_subgroup(g: Hashable, op, e: Hashable, limit: int = 10_000) -> list:
    """⟨g⟩ = [e, g, g², …, gⁿ⁻¹] (8) для елемента скінченного порядку."""
    out, x = [e], g
    while x != e:
        out.append(x)
        x = op(x, g)
        if len(out) > limit:
            raise ValueError("порядок нескінченний або більший за limit")
    return out


def perm_cycles(p: Perm) -> list[tuple[int, ...]]:
    """Розклад підстановки в незалежні цикли довжини ≥ 2 (нерухомі точки опущено)."""
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen or p[i] == i:
            continue
        cyc, j = [], i
        while j not in seen:
            seen.add(j)
            cyc.append(j)
            j = p[j]
        out.append(tuple(cyc))
    return out


def cycle_perm(n: int, *cycles: Sequence[int]) -> Perm:
    """Підстановка {0, …, n−1} — добуток незалежних циклів (i₁ i₂ … i_p)."""
    p = list(range(n))
    for c in cycles:
        for a, b in zip(c, [*c[1:], c[0]], strict=True):
            p[a] = b
    return tuple(p)


def perm_order(p: Perm) -> int:
    """ord σ = НСК довжин незалежних циклів."""
    return math.lcm(*(len(c) for c in perm_cycles(p))) if perm_cycles(p) else 1


def partitions(n: int, max_part: int | None = None):
    """Усі розбиття n на доданки (незростаючі кортежі)."""
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, max_part), 0, -1):
        for rest in partitions(n - k, k):
            yield (k, *rest)


def landau(n: int) -> int:
    """Функція Ландау g(n) = max ord σ, σ ∈ Sₙ = max НСК розбиття n (задача 1 Вінберга).

    Досить довжин циклів pᵏ для різних простих p: це задача про рюкзак."""
    best = [1] * (n + 1)
    for p in range(2, n + 1):
        if any(p % d == 0 for d in range(2, math.isqrt(p) + 1)):
            continue
        for m in range(n, p - 1, -1):
            q = p
            while q <= m:
                best[m] = max(best[m], best[m - q] * q)
                q *= p
    return best[n]


def faro(n: int, out: bool = True) -> Perm:
    """Ідеальне тасування колоди з n (парне) карт: позиція i ↦ нова позиція.

    out-shuffle: верхня карта лишається зверху; in-shuffle: верхня карта стає другою.
    """
    half = n // 2
    new = [0] * n
    for i in range(n):
        top, j = divmod(i, half)  # top = 0 — верхня половина, j — номер у половині
        if out:
            new[i] = 2 * j + top
        else:
            new[i] = 2 * j + (1 - top)
    return tuple(new)


def int_matrix_order(m, limit: int = 24) -> int | None:
    """Порядок цілочисельної 2×2 матриці в GL₂(ℤ) (None, якщо > limit або ∞)."""
    m = np.asarray(m, dtype=np.int64)
    x = m.copy()
    for k in range(1, limit + 1):
        if np.array_equal(x, np.eye(2, dtype=np.int64)):
            return k
        x = x @ m
    return None


# ── Гл. 4 §4: системи твірних ────────────────────────────────────────────────


def transposition(n: int, i: int, j: int) -> Perm:
    return cycle_perm(n, (i, j))


def inversions(p: Perm) -> int:
    """Кількість інверсій у нижньому рядку (12): пари i < j з p[i] > p[j]."""
    return sum(p[i] > p[j] for i, j in itertools.combinations(range(len(p)), 2))


def transposition_word(p: Perm) -> list[tuple[int, int]]:
    """Теорема 1 (доведення Вінберга): τ₁, …, τₛ з σ = τ₁τ₂⋯τₛ.

    Множення зліва на (ij) міняє місцями i та j у нижньому рядку; ставимо 0 на місце 0, 1 на
    місце 1 і т. д. Тоді τₛ⋯τ₁σ = id, і σ = τ₁⋯τₛ (транспозиції самообернені).
    """
    cur = list(p)
    word = []
    for pos in range(len(cur)):
        if cur[pos] != pos:
            a, b = cur[pos], pos  # ліве множення на (a b) міняє значення a і b
            word.append((a, b))
            cur = [b if x == a else a if x == b else x for x in cur]
    return word


def adjacent_word(p: Perm) -> list[int]:
    """Задача 1: σ як добуток суміжних транспозицій sᵢ = (i i+1); довжина = кількість інверсій.

    Сортування бульбашкою нижнього рядка: кожен обмін сусідніх значень знищує рівно одну інверсію.
    Повертає i₁, …, iₖ з σ = s_{i₁}⋯s_{iₖ}.
    """
    cur = list(p)
    word: list[int] = []
    n = len(cur)
    changed = True
    while changed:
        changed = False
        for pos in range(n - 1):
            if cur[pos] > cur[pos + 1]:
                cur[pos], cur[pos + 1] = cur[pos + 1], cur[pos]  # σ ↦ σ·s_pos (обмін позицій)
                word.append(pos)
                changed = True
    return word[::-1]


def word_product(n: int, word: Sequence[int]) -> Perm:
    out = identity(n)
    for i in word:
        out = mul(out, transposition(n, i, i + 1))
    return out


def cayley_edges(elements: Iterable[Hashable], gens: Sequence[Hashable], op) -> list[tuple]:
    """Ребра графа Келі: x → x·s для s з системи твірних."""
    return [(x, op(x, s), k) for x in elements for k, s in enumerate(gens)]


def word_metric(gens: Sequence[Hashable], op, e: Hashable, inverse) -> dict:
    """Довжина найкоротшого слова в твірних (і їх обернених) для кожного елемента — BFS."""
    gs = list(gens) + [inverse(g) for g in gens]
    dist = {e: 0}
    frontier = [e]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gs:
                y = op(x, g)
                if y not in dist:
                    dist[y] = dist[x] + 1
                    nxt.append(y)
        frontier = nxt
    return dist


SL2_S = ((0, -1), (1, 0))
SL2_T = ((1, 1), (0, 1))
SL2_R = ((0, -1), (1, 1))  # задача 2 Вінберга: R = S·T


def mat2_mul(x, y):
    (a, b), (c, d) = x
    (e, f), (g, h) = y
    return ((a * e + b * g, a * f + b * h), (c * e + d * g, c * f + d * h))


def mat2_pow(x, k: int):
    """xᵏ для x ∈ SL₂(ℤ), k ∈ ℤ."""
    (a, b), (c, d) = x
    base = x if k >= 0 else ((d, -b), (-c, a))
    out = ((1, 0), (0, 1))
    for _ in range(abs(k)):
        out = mat2_mul(out, base)
    return out


def sl2z_word(m) -> list[tuple[str, int]]:
    """Розклад m ∈ SL₂(ℤ) у слово в S, T (алгоритм Евкліда на першому стовпці).

    Повертає список (символ, показник) з m = добуток у тому ж порядку. Крок: якщо |c| > 0,
    віднімаємо від a кратне c (Tᵏ зліва), потім міняємо рядки (S зліва); у кінці c = 0 і m = ±Tᵇ.
    """
    (a, b), (c, d) = m
    if a * d - b * c != 1:
        raise ValueError("det ≠ 1")
    left: list[tuple[str, int]] = []  # m = L₁ L₂ ⋯ Lₖ · m_rest
    cur = m
    while cur[1][0] != 0:
        (a, b), (c, d) = cur
        q = a // c
        if q:
            left.append(("T", q))
            cur = mat2_mul(mat2_pow(SL2_T, -q), cur)
        left.append(("S", 1))
        cur = mat2_mul(mat2_pow(SL2_S, -1), cur)
    (a, b), (c, d) = cur  # c = 0, a = d = ±1, cur = ±Tᵇᵃ
    if a == -1:
        left.append(("S", 2))  # S² = −E
        cur = mat2_mul(mat2_pow(SL2_S, -2), cur)
    if cur[0][1]:
        left.append(("T", cur[0][1]))
    return left


def eval_sl2_word(word: Sequence[tuple[str, int]]):
    out = ((1, 0), (0, 1))
    for sym, k in word:
        out = mat2_mul(out, mat2_pow(SL2_S if sym == "S" else SL2_T, k))
    return out


# ── гл. 4 §5: суміжні класи, Лагранж, орбіти, нормальні підгрупи ─────────────


def cosets(g: Iterable[Hashable], h: Iterable[Hashable], op, side: str = "left") -> list[frozenset]:
    """Розбиття G на ліві (gH, умова (13) g₁⁻¹g₂ ∈ H) або праві (Hg, умова (14)) суміжні класи."""
    hs = list(h)
    out: list[frozenset] = []
    seen: set = set()
    for x in g:
        if x in seen:
            continue
        c = frozenset(op(x, a) for a in hs) if side == "left" else frozenset(op(a, x) for a in hs)
        out.append(c)
        seen |= c
    return out


def index(g: Iterable[Hashable], h: Iterable[Hashable]) -> int:
    """|G : H| = |G| / |H| для скінченної G (теорема Лагранжа)."""
    return len(set(g)) // len(set(h))


def is_normal_op(h: Iterable[Hashable], g: Iterable[Hashable], op, inverse) -> bool:
    """(17): g H g⁻¹ = H для всіх g ∈ G."""
    hs = set(h)
    return all(op(op(a, x), inverse(a)) in hs for a in g for x in hs)


def quotient_table(g: Sequence[Hashable], h: Iterable[Hashable], op) -> dict | None:
    """Таблиця множення в G/H: (g₁H)(g₂H) = g₁g₂H, або None, якщо вона некоректна
    (результат залежить від представників — теорема 3)."""
    cl = cosets(g, h, op)
    where = {x: i for i, c in enumerate(cl) for x in c}
    table: dict[tuple[int, int], int] = {}
    for x in g:
        for y in g:
            key, val = (where[x], where[y]), where[op(x, y)]
            if table.setdefault(key, val) != val:
                return None
    return table


def orbit(x: Hashable, gens_or_group: Iterable, act) -> frozenset:
    """Орбіта Gx: замикання {x} щодо дій act(g, ·) елементів (твірних) групи."""
    gs = list(gens_or_group)
    seen, frontier = {x}, [x]
    while frontier:
        y = frontier.pop()
        for g in gs:
            z = act(g, y)
            if z not in seen:
                seen.add(z)
                frontier.append(z)
    return frozenset(seen)


def stabilizer(x: Hashable, group: Iterable, act) -> list:
    """G_x = {g ∈ G : gx = x}."""
    return [g for g in group if act(g, x) == x]


def act_perm(p: Perm, i: int) -> int:
    return p[i]


def burnside_count(group: Sequence, points: Sequence, act) -> Fraction:
    """Лема Бернсайда: кількість орбіт = (1/|G|) Σ_g |Fix(g)|."""
    fixed = sum(sum(1 for x in points if act(g, x) == x) for g in group)
    return Fraction(fixed, len(group))


def colourings(n: int, k: int) -> list[tuple[int, ...]]:
    return list(itertools.product(range(k), repeat=n))


def act_on_colouring(p: Perm, c: tuple[int, ...]) -> tuple[int, ...]:
    """(σc)(i) = c(σ⁻¹(i)): фарба вершини i переїжджає у вершину σ(i)."""
    out = [0] * len(c)
    for i, ci in enumerate(c):
        out[p[i]] = ci
    return tuple(out)


def orbit_representatives(group: Sequence[Perm], items: Iterable[tuple]) -> list[tuple]:
    """Канонічні (лексикографічно найменші) представники орбіт."""
    reps: set[tuple] = set()
    for c in items:
        reps.add(min(act_on_colouring(g, c) for g in group))
    return sorted(reps)


def cube_group(rotations_only: bool = False) -> list[np.ndarray]:
    """Група симетрій куба [−1, 1]³: усі 3×3 матриці підстановок зі знаками (48), або
    лише з det = 1 (24 обертання)."""
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            m = np.zeros((3, 3), dtype=int)
            for i, (j, sg) in enumerate(zip(perm, signs, strict=True)):
                m[i, j] = sg
            if rotations_only and round(np.linalg.det(m)) != 1:
                continue
            out.append(m)
    return out


def cube_cells() -> dict[str, list[frozenset]]:
    """Вершини, ребра, грані куба [−1, 1]³ як множини вершин."""
    verts = [tuple(v) for v in itertools.product((-1, 1), repeat=3)]
    edges = [
        frozenset((u, v))
        for u, v in itertools.combinations(verts, 2)
        if sum(a != b for a, b in zip(u, v, strict=True)) == 1
    ]
    faces = [frozenset(v for v in verts if v[i] == s) for i in range(3) for s in (-1, 1)]
    return {"vertices": [frozenset([v]) for v in verts], "edges": edges, "faces": faces}


def act_matrix_on_cell(m: np.ndarray, cell: frozenset) -> frozenset:
    return frozenset(tuple(int(t) for t in m @ np.array(v)) for v in cell)


def matrix_key(m: np.ndarray) -> tuple:
    return tuple(int(t) for t in np.asarray(m).ravel())


# ── задачі: RSA і синдромне декодування ─────────────────────────────────


def rsa_keys(p: int, q: int, e: int) -> tuple[int, int, int]:
    """(n, e, d): n = pq, d = e⁻¹ mod φ(n)."""
    n, phi = p * q, (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        raise ValueError("e не взаємно просте з φ(n)")
    return n, e, pow(e, -1, phi)


HAMMING_H = np.array(
    [[1, 0, 1, 0, 1, 0, 1], [0, 1, 1, 0, 0, 1, 1], [0, 0, 0, 1, 1, 1, 1]], dtype=int
)  # стовпець j — двійковий запис j + 1


def hamming_code() -> list[tuple[int, ...]]:
    """Код Геммінга [7, 4]: ядро H над 𝔽₂ — підгрупа порядку 16 у (𝔽₂⁷, +)."""
    return [
        v for v in itertools.product((0, 1), repeat=7) if not (HAMMING_H @ np.array(v) % 2).any()
    ]


def syndrome(v: Sequence[int]) -> tuple[int, ...]:
    """Синдром Hv: однаковий на суміжному класі v + C (це гомоморфізм з ядром C)."""
    return tuple(int(t) for t in HAMMING_H @ np.array(v) % 2)


def syndrome_decode(v: Sequence[int]) -> tuple[int, ...]:
    """Віднімаємо лідера класу: для Геммінга синдром — двійковий номер позиції помилки."""
    s = syndrome(v)
    pos = s[0] + 2 * s[1] + 4 * s[2]
    w = list(v)
    if pos:
        w[pos - 1] ^= 1
    return tuple(w)


# ── гл. 4 §6: гомоморфізми, ядро, образ, теорема про гомоморфізм ───────────


def is_homomorphism(f, g: Iterable[Hashable], op_g, op_h) -> bool:
    """f(ab) = f(a) f(b) для всіх a, b ∈ G."""
    gs = list(g)
    return all(f(op_g(a, b)) == op_h(f(a), f(b)) for a in gs for b in gs)


def kernel(f, g: Iterable[Hashable], e_h: Hashable) -> list:
    return [a for a in g if f(a) == e_h]


def hom_image(f, g: Iterable[Hashable]) -> frozenset:
    """Im f = {f(a) : a ∈ G}."""
    return frozenset(f(a) for a in g)


def first_iso_map(f, g: Sequence[Hashable], op_g, e_h: Hashable) -> dict:
    """Теорема 1: φ: Im f → G/Ker f, h = f(g) ↦ g·Ker f. Повертає словник h ↦ клас (frozenset);
    ValueError, якщо прообраз h не є одним класом (не може статися для гомоморфізму)."""
    ker = kernel(f, g, e_h)
    out: dict = {}
    for a in g:
        cls = frozenset(op_g(a, k) for k in ker)
        h = f(a)
        if out.setdefault(h, cls) != cls:
            raise ValueError("прообраз не є суміжним класом ядра")
    fibres = {h: frozenset(a for a in g if f(a) == h) for h in out}
    if fibres != out:
        raise ValueError("прообраз не є суміжним класом ядра")
    return out


def sign_by_cycles(p: Perm) -> int:
    """Задача 1: sgn σ = (−1)^{m − s}, m — кількість переставлюваних символів, s — циклів."""
    cyc = [c for c in perm_cycles(p) if len(c) > 1]
    m = sum(len(c) for c in cyc)
    return (-1) ** (m - len(cyc))


KLEIN_V4: tuple[Perm, ...] = ((0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0))
PAIRINGS: tuple[frozenset, ...] = (
    frozenset({frozenset({0, 1}), frozenset({2, 3})}),
    frozenset({frozenset({0, 2}), frozenset({1, 3})}),
    frozenset({frozenset({0, 3}), frozenset({1, 2})}),
)  # многочлени (18): x₁x₂ + x₃x₄, x₁x₃ + x₂x₄, x₁x₄ + x₂x₃


def s4_to_s3(p: Perm) -> Perm:
    """Приклад 15: дія S₄ на три розбиття {1, 2, 3, 4} на пари (многочлени (18))."""
    img = []
    for pr in PAIRINGS:
        moved = frozenset(frozenset(p[i] for i in pair) for pair in pr)
        img.append(PAIRINGS.index(moved))
    return tuple(img)


CUBE_DIAGONALS: tuple[tuple[int, int, int], ...] = ((1, 1, 1), (-1, 1, 1), (-1, -1, 1), (1, -1, 1))


def diagonal_perm(m: np.ndarray) -> Perm:
    """Приклад 19: обертання куба → підстановка 4 великих діагоналей (діагональ = ±v)."""
    out = []
    for v in CUBE_DIAGONALS:
        w = tuple(int(t) for t in m @ np.array(v))
        neg = tuple(-t for t in w)
        out.append(next(j for j, u in enumerate(CUBE_DIAGONALS) if u in (w, neg)))
    return tuple(out)


def rotation_axis_type(m: np.ndarray) -> str:
    """Тип обертання куба: тотожне, навколо осі граней (90° чи 180°), вершин (120°), ребер (180°)."""
    tr = round(float(np.trace(m)))
    if tr == 3:
        return "id"
    if tr == 1:
        return "face90"
    if tr == 0:
        return "vertex120"
    # tr = −1: обертання на π; вісь — власний вектор з λ = 1
    w, v = np.linalg.eig(m)
    axis = np.real(v[:, np.argmin(abs(w - 1))])
    nz = int(np.sum(abs(axis) > 1e-9))
    return "face180" if nz == 1 else "edge180"


TETRAHEDRON: frozenset = frozenset({(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)})


def tetrahedron_group() -> list[np.ndarray]:
    """Симетрії правильного тетраедра — симетрії куба, що зберігають вписаний тетраедр (24)."""
    return [
        m
        for m in cube_group()
        if frozenset(tuple(int(t) for t in m @ np.array(v)) for v in TETRAHEDRON) == TETRAHEDRON
    ]


def gl2_order(p: int) -> int:
    """|GL₂(ℤ_p)| = (p² − 1)(p² − p): перший стовпець ≠ 0, другий — не кратний першому."""
    return (p * p - 1) * (p * p - p)


def sl2_order(p: int) -> int:
    """|SL₂(ℤ_p)| = |GL₂|/(p − 1): ядро сюр'єкції det: GL₂ → ℤ_p*."""
    return gl2_order(p) // (p - 1)


def act_mat2_on_vector(m, v: tuple[int, int], p: int) -> tuple[int, int]:
    a, b, c, d = m
    return ((a * v[0] + b * v[1]) % p, (c * v[0] + d * v[1]) % p)


def zn_characters(n: int, k: int) -> np.ndarray:
    """χ_k(x) = e^{2πikx/n}: гомоморфізм ℤ_n → 𝕋 (усі вони такі)."""
    return np.exp(2j * np.pi * k * np.arange(n) / n)


def orientation(*mats: np.ndarray) -> int:
    """Приклади 16–17: ε = sgn ∘ det — гомоморфізм GLₙ(ℝ) → {±1}; ε(AB) = ε(A)ε(B)."""
    out = 1
    for m in mats:
        out *= 1 if np.linalg.det(m) > 0 else -1
    return out
