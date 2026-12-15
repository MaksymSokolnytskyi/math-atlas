"""Логіка першого порядку на скінченних моделях: квантори, заперечення (теорема 12 Шварца),
порядок кванторів, сколемізація; модулі неперервності δ*(a, ε) для задач §01.06.

Формула в передваренній формі (*prenex form*) — це список кванторів з обмеженнями
(«∀x, що задовольняє S») і матриця P. Заперечення за теоремою 12: ∀ ↔ ∃, P → ¬P, а обмеження S
**лишаються як були** — саме тут найчастіше помиляються.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass, field
from fractions import Fraction

Env = dict[str, object]
Pred = Callable[[Env], bool]


def implies(a: bool, b: bool) -> bool:
    """Матеріальна імплікація A ⇒ B: хибна лише при A істинному і B хибному."""
    return (not a) or b


def iff(a: bool, b: bool) -> bool:
    return a == b


@dataclass(frozen=True)
class Quant:
    """Квантор: kind ∈ {"forall", "exists"}, змінна, область, обмеження S (необов'язкове)."""

    kind: str
    var: str
    domain: Sequence[object]
    such_that: Pred | None = None

    def flipped(self) -> Quant:
        return Quant("exists" if self.kind == "forall" else "forall", self.var, self.domain,
                     self.such_that)  # fmt: skip


@dataclass(frozen=True)
class Prenex:
    """(Q₁x₁, S₁)(Q₂x₂, S₂)…: P — формула з кванторами попереду."""

    quants: tuple[Quant, ...]
    matrix: Pred
    negated: bool = field(default=False)

    def holds(self, env: Env | None = None) -> bool:
        env = dict(env or {})
        value = _eval(self.quants, self.matrix, env)
        return not value if self.negated else value


def _eval(quants: Sequence[Quant], matrix: Pred, env: Env) -> bool:
    if not quants:
        return bool(matrix(env))
    q, rest = quants[0], quants[1:]
    results = []
    for x in q.domain:
        env2 = {**env, q.var: x}
        if q.such_that is not None and not q.such_that(env2):
            continue  # «∀x, що задовольняє S» = ∀x (S ⇒ …); «∃x, що задовольняє S» = ∃x (S ∧ …)
        results.append(_eval(rest, matrix, env2))
    return all(results) if q.kind == "forall" else any(results)


def negate(phi: Prenex) -> Prenex:
    """Теорема 12: замінити кожен ∀ на ∃ і навпаки, P — на ¬P; обмеження S не чіпати."""
    m = phi.matrix
    return Prenex(tuple(q.flipped() for q in phi.quants), lambda env: not m(env))


def negate_wrong(phi: Prenex) -> Prenex:
    """Типова помилка: заперечити ще й обмеження («∃x, що НЕ задовольняє S»). Для контрприкладів."""
    m = phi.matrix

    def bad(q: Quant) -> Quant:
        s = q.such_that
        return Quant(q.flipped().kind, q.var, q.domain,
                     None if s is None else (lambda env, s=s: not s(env)))  # fmt: skip

    return Prenex(tuple(bad(q) for q in phi.quants), lambda env: not m(env))


def forall_exists(rel: Sequence[Sequence[bool]]) -> bool:
    """∀x ∃y R(x, y): у кожному рядку матриці є одиниця."""
    return all(any(row) for row in rel)


def exists_forall(rel: Sequence[Sequence[bool]]) -> bool:
    """∃y ∀x R(x, y): є стовпець з самих одиниць. X вважаємо непорожньою (рядків ≥ 1)."""
    return any(all(row[j] for row in rel) for j in range(len(rel[0])))


def skolem(rel: Sequence[Sequence[bool]]) -> list[int] | None:
    """Сколемівська функція φ: X → Y з R(x, φ(x)) — існує ⇔ ∀x ∃y R. Беремо найменше y."""
    phi = []
    for row in rel:
        js = [j for j, v in enumerate(row) if v]
        if not js:
            return None
        phi.append(js[0])
    return phi


def all_relations(m: int, n: int) -> Iterable[tuple[tuple[bool, ...], ...]]:
    for bits in itertools.product((False, True), repeat=m * n):
        yield tuple(tuple(bits[i * n : (i + 1) * n]) for i in range(m))


def count_forall_exists(m: int, n: int) -> int:
    """Кількість R ⊂ X × Y (|X| = m, |Y| = n), для яких ∀x ∃y R: (2ⁿ − 1)^m."""
    return (2**n - 1) ** m


def count_exists_forall(m: int, n: int) -> int:
    """Кількість R, для яких ∃y ∀x R (є повний стовпець): включення–виключення за множиною
    повних стовпців, Σ_{k≥1} (−1)^{k+1} C(n, k) 2^{m(n−k)}."""
    return sum((-1) ** (k + 1) * math.comb(n, k) * 2 ** (m * (n - k)) for k in range(1, n + 1))


def gap_probability(n: int) -> Fraction:
    """P(∀∃ істинне, а ∃∀ хибне) для випадкового R ⊂ [n] × [n] (кожна пара — з імовірністю 1/2)."""
    total = 2 ** (n * n)
    both = count_exists_forall(n, n)  # ∃∀ ⇒ ∀∃ (при непорожньому X), тож ∃∀ ⊂ ∀∃
    return Fraction(count_forall_exists(n, n) - both, total)


# ── модулі неперервності: найбільше η для даних a, ε ─────────────────────────────


def delta_square(a: float, eps: float) -> float:
    """f(x) = x² на ℝ: sup η з |x − a| ≤ η ⇒ |x² − a²| ≤ ε дорівнює ε / (√(a² + ε) + |a|)."""
    return eps / (math.sqrt(a * a + eps) + abs(a))


def delta_reciprocal(a: float, eps: float) -> float:
    """f(x) = 1/x на ]0, +∞[: найбільше η дорівнює ε a² / (1 + ε a) (обмежує лівий бік)."""
    return eps * a * a / (1 + eps * a)


def delta_sqrt(a: float, eps: float) -> float:
    """f(x) = √x на [0, +∞[: 2ε√a − ε² при √a > ε, інакше 2ε√a + ε² (лівий бік обрізає 0)."""
    r = math.sqrt(a)
    return 2 * eps * r - eps * eps if r > eps else 2 * eps * r + eps * eps


def best_delta_numeric(
    f: Callable[[float], float], a: float, eps: float, lo: float, hi: float,
    eta_max: float = 10.0, grid: int = 4001, iters: int = 50,
) -> float:  # fmt: skip
    """Чисельно: sup η ≤ eta_max з max_{|x−a|≤η, x∈[lo,hi]} |f(x) − f(a)| ≤ ε (бісекція по η)."""
    fa = f(a)

    def ok(eta: float) -> bool:
        xs = [a + eta * (2 * k / (grid - 1) - 1) for k in range(grid)]
        return all(abs(f(x) - fa) <= eps * (1 + 1e-12) for x in xs if lo <= x <= hi)

    if ok(eta_max):
        return eta_max
    left, right = 0.0, eta_max
    for _ in range(iters):
        mid = (left + right) / 2
        left, right = (mid, right) if ok(mid) else (left, mid)
    return left


# ── функція Тома (Рімана) ───────────────────────────────────────────────────────


def thomae(x: Fraction | float) -> Fraction:
    """t(p/q) = 1/q для нескоротного p/q (q ≥ 1), t(ірраціонального) = 0. Float вважаємо ірраціональним."""
    if isinstance(x, Fraction):
        return Fraction(1, x.denominator)
    return Fraction(0)


def thomae_eta(a: float, eps: float) -> float:
    """Для ірраціонального a: sup η, при якому |x − a| ≤ η ⇒ t(x) ≤ ε.
    Заважають лише раціональні p/q з 1/q > ε, тобто q < 1/ε; η* = відстань до найближчого з них."""
    qmax = math.ceil(1 / eps) - 1
    best = math.inf
    for q in range(1, qmax + 1):
        p = math.floor(a * q)
        for pp in (p, p + 1):
            best = min(best, abs(a - pp / q))
    return best


def thomae_bad_points(eps: float, lo: float = 0.0, hi: float = 1.0) -> list[Fraction]:
    """Раціональні p/q ∈ [lo, hi] з t > ε — їх скінченно багато (q < 1/ε)."""
    qmax = math.ceil(1 / eps) - 1
    pts = {Fraction(p, q) for q in range(1, qmax + 1)
           for p in range(math.floor(lo * q), math.ceil(hi * q) + 1)}  # fmt: skip
    return sorted(x for x in pts if lo <= x <= hi)


# ── (I, 6; 4): ланцюги кроку η ────────────────────────────────────────────────


def chain_components(points: Iterable[float], eta: float) -> list[list[float]]:
    """Розбиття скінченної множини точок прямої на η-ланцюги: сусіди на відстані ≤ η — в одному.
    Функція з (I, 6; 4) (з цим η) стала на кожному ланцюгу, а на різних може бути різною."""
    xs = sorted(points)
    comps: list[list[float]] = []
    for x in xs:
        if comps and x - comps[-1][-1] <= eta:
            comps[-1].append(x)
        else:
            comps.append([x])
    return comps


def max_gap(points: Iterable[float]) -> float:
    xs = sorted(points)
    return max((b - a for a, b in itertools.pairwise(xs)), default=0.0)


# ── xⁿ на [0, 1[: поточкова, але не рівномірна збіжність ─────────────────────────


def power_n_for(x: float, eps: float) -> int:
    """Найменше N, з якого xⁿ ≤ ε при всіх n ≥ N (0 ≤ x < 1): N залежить від x — квантор ∃N після ∀x."""
    if x == 0 or x <= eps:
        return 1
    return math.ceil(math.log(eps) / math.log(x))


def power_witness(n: int) -> float:
    """Точка x_n = 2^{−1/n} ∈ [0, 1[, де xⁿ = 1/2: свідок заперечення рівномірної збіжності при ε = 1/4."""
    return 2 ** (-1 / n)
