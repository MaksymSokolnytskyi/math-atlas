"""Міра множин за Шварцом (гл. IV §3): зовнішня міра відкритої множини як sup μ(φ), внутрішня міра
компакта як inf μ(φ), псевдовимірність і вимірність; σ-алгебри на скінченній множині.

Множини на прямій — скінченні об'єднання проміжків ``(a, b, kind)``, kind ∈ {"open", "closed"};
міра — ``radon.Measure`` (атоми + густина p dx). Нескінченні конструкції (покриття раціональних
чисел, множина Віталі) — скінченними наближеннями з явною оцінкою.
"""

from __future__ import annotations

import itertools
from collections.abc import Callable, Hashable, Iterable, Sequence
from fractions import Fraction

import numpy as np

from mathkit.core.radon import Measure, TestFn, _quad

# ── проміжки ──────────────────────────────────────────────────────────────────


def merge_intervals(intervals: Iterable[tuple[float, float]]) -> list[tuple[float, float]]:
    """Об'єднання відрізків як список попарно неперетинних (за замиканням) [a, b], за зростанням."""
    out: list[list[float]] = []
    for a, b in sorted((float(a), float(b)) for a, b in intervals if b > a):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


def union_length(intervals: Iterable[tuple[float, float]]) -> float:
    """dx-міра об'єднання проміжків (кінці мають міру 0)."""
    return float(sum(b - a for a, b in merge_intervals(intervals)))


def _density_part(mu: Measure, a: float, b: float) -> float:
    if mu.density is None or b <= a:
        return 0.0
    return float(np.real(_quad(mu.density, a, b, mu.kinks)))


def outer_open(mu: Measure, intervals: Sequence[tuple[float, float]]) -> float:
    """μ*(O) для O = ∪ ]aᵢ, bᵢ[ і μ ≥ 0: атоми строго всередині + ∫_O p (IV, 3; 4), (IV, 3; 5)."""
    merged = _merge_open(intervals)
    atoms = sum(c for x, c in mu.atoms if any(a < x < b for a, b in merged))
    return float(np.real(atoms)) + sum(_density_part(mu, a, b) for a, b in merged)


def inner_compact(mu: Measure, intervals: Sequence[tuple[float, float]]) -> float:
    """μ_*(K) для K = ∪ [aᵢ, bᵢ]: атоми в K (разом із кінцями) + ∫_K p (IV, 3; 5₂), (IV, 3; 5₄)."""
    merged = merge_intervals(intervals)
    atoms = sum(c for x, c in mu.atoms if any(a <= x <= b for a, b in merged))
    return float(np.real(atoms)) + sum(_density_part(mu, a, b) for a, b in merged)


def _merge_open(intervals):
    """Об'єднання відкритих проміжків: ]a, b[ ∪ ]b, c[ ≠ ]a, c[ — точка b випадає."""
    out: list[list[float]] = []
    for a, b in sorted((float(a), float(b)) for a, b in intervals if b > a):
        if out and a < out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


def inside_plateau(a: float, b: float, delta: float) -> TestFn:
    """φ ∈ 𝒞(ℝ), 0 ≤ φ ≤ 1, носій у ]a, b[, φ = 1 на [a + 2δ, b − 2δ] — кандидат у sup для μ*(]a, b[)."""
    return TestFn((a + delta, a + 2 * delta, b - 2 * delta, b - delta), (0.0, 1.0, 1.0, 0.0))


def outside_plateau(a: float, b: float, delta: float) -> TestFn:
    """φ ≥ 0, φ = 1 на [a − δ, b + δ] ⊃ окіл [a, b], носій [a − 2δ, b + 2δ] — кандидат в inf для μ_*."""
    return TestFn((a - 2 * delta, a - delta, b + delta, b + 2 * delta), (0.0, 1.0, 1.0, 0.0))


def outer_open_approx(mu: Measure, a: float, b: float, deltas: Sequence[float]) -> list[float]:
    """μ(φ_δ) для φ_δ = inside_plateau: зростає до μ*(]a, b[) при δ ↓ 0 (означення на с. 490)."""
    return [float(np.real(mu(inside_plateau(a, b, d)))) for d in deltas]


def inner_compact_approx(mu: Measure, a: float, b: float, deltas: Sequence[float]) -> list[float]:
    """μ(φ_δ) для φ_δ = outside_plateau: спадає до μ_*([a, b]) при δ ↓ 0 (означення на с. 492)."""
    return [float(np.real(mu(outside_plateau(a, b, d)))) for d in deltas]


# ── підадитивність і розбиття одиниці (IV, 3; 2), (IV, 3; 3) ───────────────────


def subadditivity_split(
    phi: Callable, cover: Sequence[tuple[float, float]], xs: np.ndarray
) -> list[np.ndarray]:
    """Розклад φ = Σ αᵢφ за розбиттям одиниці, підпорядкованим відкритому покриттю ]aᵢ, bᵢ[
    носія φ (доведення (IV, 3; 2)). Повертає значення αᵢφ на сітці xs; Σ = φ на носії."""
    tents = []
    for a, b in cover:
        m, r = (a + b) / 2, (b - a) / 2
        tents.append(np.clip(1 - np.abs(xs - m) / r, 0, None))
    total = np.sum(tents, axis=0)
    ph = np.asarray(phi(xs), dtype=float)
    safe = np.where(total > 0, total, 1.0)
    return [np.where(total > 0, t / safe, 0.0) * ph for t in tents]


# ── нульова зовнішня міра зліченних множин: покриття ───────────────────────────


def rationals(n: int) -> list[Fraction]:
    """Перші раціональні числа з [0, 1] у порядку Кантора (знаменник, чисельник), без повторів."""
    seen: list[Fraction] = []
    q = 1
    while len(seen) < n:
        for p in range(q + 1):
            f = Fraction(p, q)
            if f not in seen:
                seen.append(f)
                if len(seen) == n:
                    break
        q += 1
    return seen


def countable_cover(points: Sequence[float], eps: float) -> list[tuple[float, float]]:
    """]xₙ − ε/2ⁿ⁺², xₙ + ε/2ⁿ⁺²[ — відкрите покриття з сумою довжин < ε (теорема 20, наслідок)."""
    return [
        (float(x) - eps / 2 ** (n + 2), float(x) + eps / 2 ** (n + 2)) for n, x in enumerate(points)
    ]


def jordan_outer(points: Sequence[float], n_cells: int, lo: float = 0.0, hi: float = 1.0) -> float:
    """Зовнішній «жорданів» об'єм на сітці з n_cells клітинок: сумарна довжина клітинок, що мають
    спільну точку з множиною. Для щільної множини прямує до hi − lo, а не до 0."""
    h = (hi - lo) / n_cells
    hit = set()
    for x in points:
        k = int((float(x) - lo) / h)
        hit.add(min(max(k, 0), n_cells - 1))
    return len(hit) * h


# ── неперервність міри: (IV, 3; 9) і контрприклад ─────────────────────────────


def cdf_from_measure(mu: Measure, x: float, lo: float) -> float:
    """F(x) = μ(]−∞, x]) для μ, зосередженої на [lo, +∞[: атоми ≤ x + ∫_lo^x p."""
    atoms = sum(c for a, c in mu.atoms if a <= x)
    return float(np.real(atoms)) + _density_part(mu, lo, x)


def cdf_left(mu: Measure, x: float, lo: float) -> float:
    """F(x−) = μ(]−∞, x[) — границя знизу; стрибок F(x) − F(x−) = маса атома в x."""
    atoms = sum(c for a, c in mu.atoms if a < x)
    return float(np.real(atoms)) + _density_part(mu, lo, x)


# ── множина Віталі: скінченний «знімок» орбіт ─────────────────────────────────


def rotation_orbit(x0: float, alpha: float, n: int) -> np.ndarray:
    """x0 + kα mod 2π, k = −n..n: клас еквівалентності x ~ y ⇔ y − x ∈ αℤ (с. 504)."""
    k = np.arange(-n, n + 1)
    return np.mod(x0 + k * alpha, 2 * np.pi)


def min_gap(points: np.ndarray, period: float = 2 * np.pi) -> float:
    """Найменша відстань між сусідніми точками на колі — для щільності орбіти."""
    p = np.sort(np.mod(points, period))
    gaps = np.diff(np.concatenate([p, [p[0] + period]]))
    return float(gaps.max())


# ── σ-алгебри на скінченній множині ───────────────────────────────────────────


def sigma_algebra(
    universe: Iterable[Hashable], family: Iterable[Iterable[Hashable]]
) -> set[frozenset]:
    """Найменша σ-алгебра частин скінченної X, що містить family (с. 505): замикання відносно
    доповнення й об'єднання (на скінченній X зліченні операції зводяться до скінченних)."""
    x = frozenset(universe)
    sets = {frozenset(s) for s in family} | {frozenset(), x}
    while True:
        new = {x - s for s in sets} | {a | b for a, b in itertools.combinations(sets, 2)}
        if new <= sets:
            return sets
        sets |= new


def atoms(sigma: set[frozenset]) -> list[frozenset]:
    """Атоми скінченної σ-алгебри: мінімальні непорожні множини. Вони розбивають X, і
    кожен елемент σ-алгебри — об'єднання атомів, тож |σ| = 2^(кількість атомів)."""
    nonempty = [s for s in sigma if s]
    return sorted(
        (s for s in nonempty if not any(t < s for t in nonempty)), key=lambda s: sorted(map(str, s))
    )


def is_sigma_algebra(universe: Iterable[Hashable], sets: Iterable[Iterable[Hashable]]) -> bool:
    x = frozenset(universe)
    s = {frozenset(a) for a in sets}
    return all(x - a in s for a in s) and all(a | b in s and a & b in s for a in s for b in s)


def borel_finite(points: Iterable[Hashable], opens: Iterable[Iterable[Hashable]]) -> set[frozenset]:
    """Борелівська σ-алгебра скінченного топологічного простору — породжена відкритими."""
    return sigma_algebra(points, opens)


def finite_measure_of(weights: dict, s: Iterable[Hashable]) -> float:
    """Атомарна міра Σ cᵥ δ_(aᵥ) на скінченній X: усі множини вимірні, μ(A) = Σ_{aᵥ∈A} cᵥ (IV, 3; 10)."""
    return float(sum(weights.get(a, 0.0) for a in s))


# ── продовження без додатності (гл. IV §4, с. 578–590) ────────────────────────


def monotone_closure(
    universe: Iterable[Hashable], family: Iterable[Iterable[Hashable]]
) -> set[frozenset]:
    """Найменша сім'я частин скінченної X, що містить family і стійка відносно різниці вкладених
    (B ⊂ A ⇒ A − B), об'єднання зростаючих і перетину спадних послідовностей (лема 1, с. 580).
    На скінченній X монотонні границі стабілізуються, тож лишається тільки різниця вкладених."""
    _ = frozenset(universe)
    sets = {frozenset(s) for s in family}
    while True:
        new = {a - b for a in sets for b in sets if b <= a}
        if new <= sets:
            return sets
        sets |= new


def is_pi_system(family: Iterable[Iterable[Hashable]]) -> bool:
    """Сім'я стійка відносно перетину двох множин (як відкриті множини топології)."""
    s = {frozenset(a) for a in family}
    return all(a & b in s for a in s for b in s)


def finite_topology(
    universe: Iterable[Hashable], base: Iterable[Iterable[Hashable]]
) -> set[frozenset]:
    """Топологія на скінченній X, породжена передбазою: скінченні перетини, потім об'єднання."""
    x = frozenset(universe)
    sets = {frozenset(b) for b in base} | {x}
    while True:
        new = {a & b for a in sets for b in sets}
        if new <= sets:
            break
        sets |= new
    while True:
        new = {a | b for a in sets for b in sets}
        if new <= sets:
            break
        sets |= new
    return sets | {frozenset()}


def positive_part(weights: dict, s: Iterable[Hashable]) -> float:
    """μ⁺(A) для атомарної дійсної μ = Σ cᵥδ(aᵥ): сума додатних cᵥ в A (теорема 18)."""
    return float(sum(max(weights.get(a, 0.0), 0.0) for a in s))


def negative_part(weights: dict, s: Iterable[Hashable]) -> float:
    return float(sum(max(-weights.get(a, 0.0), 0.0) for a in s))


def sup_over_subsets(weights: dict, s: Iterable[Hashable]) -> float:
    """sup_{B⊂A} μ(B) повним перебором підмножин — права частина (IV, 4; 64)."""
    items = list(s)
    best = 0.0
    for r in range(len(items) + 1):
        for sub in itertools.combinations(items, r):
            best = max(best, finite_measure_of(weights, sub))
    return best


def hahn_decomposition(weights: dict) -> tuple[frozenset, frozenset]:
    """Теорема 50₅ для атомарної міри: X⁺ = {cᵥ ≥ 0}, X⁻ = {cᵥ < 0}."""
    plus = frozenset(a for a, c in weights.items() if c >= 0)
    return plus, frozenset(weights) - plus


def is_completely(weights: dict, s: Iterable[Hashable], sign: int) -> bool:
    """μ(A) ≫ 0 (sign = 1), ≪ 0 (sign = −1) чи вполне нульова (sign = 0) на A: знак μ(B) для всіх B ⊂ A.
    Для атомарної міри досить перевірити одноточкові B."""
    vals = [weights.get(a, 0.0) for a in s]
    if sign > 0:
        return all(v >= 0 for v in vals)
    if sign < 0:
        return all(v <= 0 for v in vals)
    return all(v == 0 for v in vals)


def hahn_construction(
    weights: dict, n_steps: int, rng: np.random.Generator
) -> tuple[list[frozenset], list[frozenset], frozenset]:
    """Доведення теореми 50₅ на атомарній мірі: випадкові Aₙ ⊂ K з μ(Aₙ) ≥ μ⁺(K) − 2⁻ⁿ (до X⁺
    додаємо від'ємні атоми і викидаємо додатні, поки бюджет 2⁻ⁿ дозволяє), Bₙ = ∪_{p≥n} A_p,
    K⁺ = ∩ Bₙ (обчислено на скінченному відрізку послідовності)."""
    plus, _ = hahn_decomposition(weights)
    sets = []
    for n in range(n_steps):
        budget = 2.0**-n
        a = set(plus)
        keys = sorted(weights, key=str)
        for i in rng.permutation(len(keys)):
            atom = keys[i]
            c = abs(weights[atom])
            if c <= budget and rng.random() < 0.5:
                budget -= c
                if atom in plus:
                    a.discard(atom)
                else:
                    a.add(atom)
        sets.append(frozenset(a))
    tails = [frozenset().union(*sets[n:]) for n in range(n_steps)]
    k_plus = frozenset.intersection(*tails)
    return sets, tails, k_plus


def hahn_eps_choice(eps: float, mu_plus_a: float) -> tuple[float, float]:
    """Вибір η, δ у доведенні (IV, 4; 64), с. 586: η = ε/(2μ⁺(A)), δ = ε/[2(1 + 1/η)];
    тоді δ + ημ⁺(A) + δ/η = ε."""
    eta = eps / (2 * mu_plus_a)
    delta = eps / (2 * (1 + 1 / eta))
    return eta, delta


def inf_atomic(w1: dict, w2: dict) -> dict:
    """inf(μ, ν) для атомарних μ, ν ≥ 0: поатомний мінімум (с. 481)."""
    return {a: min(w1.get(a, 0.0), w2.get(a, 0.0)) for a in set(w1) | set(w2)}


def are_disjoint_atomic(w1: dict, w2: dict) -> bool:
    """μ ⊥ ν ⇔ inf(μ, ν) = 0 ⇔ атоми з ненульовою вагою не спільні (наслідок теореми 50₅)."""
    return all(v == 0 for v in inf_atomic(w1, w2).values())


def density_hahn_set(
    f: Callable, a: float, b: float, n: int = 20001
) -> tuple[np.ndarray, np.ndarray]:
    """Міра μ = f dx на [a, b]: X⁺ = {f ≥ 0} на сітці; повертає сітку і маску X⁺."""
    x = np.linspace(a, b, n)
    return x, np.asarray(f(x)) >= 0


def density_parts(f: Callable, a: float, b: float) -> tuple[float, float]:
    """(μ⁺([a, b]), μ⁻([a, b])) для μ = f dx: ∫f⁺, ∫f⁻."""
    pos = _quad(lambda x: np.maximum(f(x), 0.0), a, b)
    neg = _quad(lambda x: np.maximum(-f(x), 0.0), a, b)
    return float(np.real(pos)), float(np.real(neg))


def best_interval_union(f: Callable, a: float, b: float, n: int = 2000) -> float:
    """sup μ(B) по B — об'єднаннях клітинок сітки: набирає клітинки з ∫f > 0. Прямує до ∫f⁺
    (рівність (IV, 4; 64) для μ = f dx)."""
    edges = np.linspace(a, b, n + 1)
    total = 0.0
    for lo, hi in itertools.pairwise(edges):
        v = float(np.real(_quad(f, lo, hi)))
        total += max(v, 0.0)
    return total
