"""Міри Радона на прямій і функції обмеженої варіації (Шварц, гл. IV §9, с. 682–706).

Міра на прямій — сума атомів Σ cᵥ δ_(aᵥ) і густини p dx (`LineMeasure`), значення — скаляри або
вектори ℝᵈ. Символ ∫ₐᵇ dμ — за правилом (IV, 9; 1) на півінтервалах [a, b[, співвідношення Шаля
(теорема 81), невизначені інтеграли (теореми 82–83, функція Хевісайда (IV, 9; 5)), повна
варіація (IV, 9; 6) за розбиттями, адитивність (83₂), правильність (84), функція варіації і
неперервність (84₂, леми 1–2), суми за дрібними розбиттями (теорема 85), розклад Жордана
(теорема 86, (IV, 9; 20)–(21)) і формула для кусково монотонних функцій (IV, 9; 22).
Частина 2: варіація невизначеного інтеграла = ∫‖p‖ (теорема 87), похідна міра dM (теорема 88),
ліпшицевість ⇔ обмежена густина, довжина шляху, криволінійна абсциса, натуральна
параметризація (IV, 9; 37₃) і покриття кубами з теореми 88₂.
Частина 3: різницеві частки (теореми 89–90), довжина дуги C¹-шляху й дотична (40₂)–(40₇),
повторні первісні (41), формула Тейлора з інтегральним залишком (47)–(51), інтегрування
частинами (54)–(55)."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

import numpy as np
from scipy import integrate

EPS = 1e-9


# ── Міри на прямій і символ ∫ₐᵇ dμ ────────────────────────────────────────────────────────


@dataclass
class LineMeasure:
    """μ = Σ cᵥ δ_(aᵥ) + p(x) dx; cᵥ і p(x) — числа або вектори однакової довжини."""

    points: Sequence[float] = ()
    coeffs: Sequence = ()
    density: Callable | None = None
    kinks: Sequence[float] = field(default_factory=tuple)

    def _dens(self, a: float, b: float):
        if self.density is None or a >= b:
            return 0.0
        pts = [k for k in self.kinks if a < k < b]
        probe = np.atleast_1d(np.asarray(self.density(0.5 * (a + b)), dtype=float))
        out = []
        for i in range(len(probe)):

            def comp(x, i=i):
                return np.atleast_1d(np.asarray(self.density(x), dtype=float))[i]

            out.append(integrate.quad(comp, a, b, points=pts or None, limit=200)[0])
        res = np.array(out)
        return res[0] if res.shape == (1,) else res

    def interval(self, a: float, b: float, left_closed: bool = True, right_closed: bool = False):
        """μ(⟨a, b⟩) з вибором замкненості кінців (a ≤ b)."""
        total = self._dens(a, b)
        for x, c in zip(self.points, self.coeffs, strict=True):
            lo_ok = x >= a if left_closed else x > a
            hi_ok = x <= b if right_closed else x < b
            if lo_ok and hi_ok:
                total = total + np.asarray(c, dtype=float)
        return total

    def atom(self, c: float):
        """μ({c})."""
        return self.interval(c, c, left_closed=True, right_closed=True)


def chasles_integral(mu: LineMeasure, a: float, b: float):
    """(IV, 9; 1): ∫ₐᵇ dμ = μ([a, b[) при a < b, 0 при a = b, −μ([b, a[) при b < a."""
    if a < b:
        return mu.interval(a, b)
    if a == b:
        return 0.0 * np.asarray(mu.interval(a, a + 1.0))
    return -mu.interval(b, a)


def indefinite(mu: LineMeasure, c: float = 0.0, const=0.0) -> Callable:
    """Теорема 82: M(x) = const + ∫_c^x dμ — невизначений інтеграл (усі інші відрізняються
    сталою)."""

    def m(x):
        return const + chasles_integral(mu, c, x)

    return m


def heaviside(x):
    """(IV, 9; 5): Y(x) = 0 при x ≤ 0, 1 при x > 0 — невизначений інтеграл від δ."""
    return np.where(np.asarray(x) > 0, 1.0, 0.0)


def one_sided(m: Callable, c: float, side: int, h: float = 1e-7):
    """Наближення M(c ± 0) значенням у c ± h."""
    return np.asarray(m(c + side * h), dtype=float)


# ── Повна варіація ─────────────────────────────────────────────────────────────────────────


def _dist(u, v) -> float:
    return float(np.linalg.norm(np.atleast_1d(np.asarray(u, float) - np.asarray(v, float))))


def partition_sum(m: Callable, cuts: Sequence[float], dist: Callable = _dist) -> float:
    """(IV, 9; 6): Σ d(M(cᵢ), M(c_{i+1})) по розбиттю c₀ ≤ c₁ ≤ … ≤ cₙ."""
    vals = [m(c) for c in cuts]
    return sum(dist(u, v) for u, v in itertools.pairwise(vals))


def variation(
    m: Callable,
    a: float,
    b: float,
    n: int = 4001,
    extra: Sequence[float] = (),
    right_open: bool = False,
    dist: Callable = _dist,
) -> float:
    """V([a, b]; M) (або V([a, b[; M) при right_open) як сума по дрібному розбиттю, до якого
    додано особливі точки x і x ± h (стрибки) — уточнення розбиття лише збільшує суму."""
    h = 1e-9 * max(1.0, abs(b - a))
    pts = list(np.linspace(a, b, n))
    for x in extra:
        pts += [x - h, x, x + h]
    hi = b - h if right_open else b
    cuts = sorted({float(p) for p in pts if a <= p <= hi} | {a, hi})
    return partition_sum(m, cuts, dist)


def variation_function(
    m: Callable,
    c: float,
    xs: Sequence[float],
    n: int = 4001,
    extra: Sequence[float] = (),
    dist: Callable = _dist,
) -> np.ndarray:
    """(IV, 9; 20): V(x) = V([c, x]) при x > c, 0 при x = c, −V([x, c]) при x < c. Рахуємо
    накопиченою сумою на одному спільному розбитті (воно містить c, усі x і точки стрибків ± h),
    тож за теоремою 83₂ V(y) − V(x) = V([x, y]) і V зростає точно."""
    xs = np.asarray(xs, dtype=float)
    lo, hi = min(xs.min(), c), max(xs.max(), c)
    h = 1e-9 * max(1.0, hi - lo)
    pts = set(np.linspace(lo, hi, n)) | set(xs) | {c}
    for x in extra:
        pts |= {x - h, x, x + h}
    grid = np.array(sorted(p for p in pts if lo <= p <= hi))
    vals = [m(g) for g in grid]
    steps = [dist(u, v) for u, v in itertools.pairwise(vals)]
    cum = np.concatenate([[0.0], np.cumsum(steps)])
    at = dict(zip(grid.tolist(), cum, strict=True))
    return np.array([at[float(x)] - at[float(c)] for x in xs])


def lipschitz_bound(k: float, a: float, b: float) -> float:
    """Ліпшицева з константою k на [a, b] ⇒ V ≤ k(b − a)."""
    return k * (b - a)


def zigzag(x):
    """Зауваження с. 689: неперервна на [0, 1] функція з M(1/n) = (−1)ⁿ/n, лінійна між сусідніми
    1/n, M(0) = 0; повна варіація нескінченна."""
    x = np.atleast_1d(np.asarray(x, dtype=float))
    out = np.zeros_like(x)
    pos = x > 0
    xp = x[pos]
    n = np.floor(1.0 / xp)  # 1/(n+1) < x ≤ 1/n
    n = np.maximum(n, 1)
    lo, hi = 1.0 / (n + 1), 1.0 / n
    vlo, vhi = (-1.0) ** (n + 1) / (n + 1), (-1.0) ** n / n
    t = (xp - lo) / (hi - lo)
    out[pos] = vlo + t * (vhi - vlo)
    return out if out.size > 1 else out[0]


def zigzag_partial_variation(n: int) -> float:
    """Варіація зигзага по розбиттю 0 < 1/n < … < 1/2 < 1: Σ_{k<n} (1/k + 1/(k+1)) → ∞."""
    return float(sum(1.0 / k + 1.0 / (k + 1) for k in range(1, n)))


def jordan(m: Callable, c: float, xs: Sequence[float], **kw) -> tuple[np.ndarray, np.ndarray]:
    """Теорема 86: M = V − W, V і W = V − M зростають (IV, 9; 21)."""
    v = variation_function(m, c, xs, **kw)
    mv = np.array([float(m(x)) for x in xs])
    return v, v - mv


def piecewise_monotone_variation(m: Callable, breaks: Sequence[float], h: float = 1e-9) -> float:
    """(IV, 9; 22) для |a, b| = ]a, b[: Σ|M(a_{i+1} − 0) − M(aᵢ + 0)| + Σ_{внутр.}(|M(aᵢ) − M(aᵢ − 0)|
    + |M(aᵢ + 0) − M(aᵢ)|)."""
    total = 0.0
    for lo, hi in itertools.pairwise(breaks):
        total += abs(float(m(hi - h)) - float(m(lo + h)))
    for x in breaks[1:-1]:
        total += abs(float(m(x)) - float(m(x - h))) + abs(float(m(x + h)) - float(m(x)))
    return total


def fine_partition_sums(
    m: Callable,
    a: float,
    b: float,
    etas: Sequence[float],
    rng: np.random.Generator,
    trials: int = 20,
) -> list[float]:
    """Теорема 85: мінімум сум (IV, 9; 6) по випадкових розбиттях з кроком ≤ η, для кожного η."""
    out = []
    for eta in etas:
        best = np.inf
        for _ in range(trials):
            cuts = [a]
            while cuts[-1] < b:
                cuts.append(min(b, cuts[-1] + eta * rng.uniform(0.3, 1.0)))
            best = min(best, partition_sum(m, cuts))
        out.append(best)
    return out


# ── Частина 2 (с. 694–706): варіація невизначеного інтеграла, похідна міра, довжина шляху ──


def variation_of_density_integral(
    p: Callable, a: float, b: float, n: int = 4001
) -> tuple[float, float]:
    """Теорема 87 / наслідок (IV, 9; 35): для M(x) = ∫_c^x p dt маємо V([a, b]; M) = ∫ₐᵇ ‖p‖ dt.
    Повертає (V з сум по розбиттю, ∫‖p‖)."""
    xs = np.linspace(a, b, n)
    pv = np.array([np.atleast_1d(np.asarray(p(x), dtype=float)) for x in xs])
    # M у вузлах — кумулятивна трапеція; сума ‖ΔM‖ — нижня оцінка V, збігається при n → ∞
    dm = 0.5 * (pv[1:] + pv[:-1]) * np.diff(xs)[:, None]
    v_sum = float(np.linalg.norm(dm, axis=1).sum())
    norms = np.linalg.norm(pv, axis=1)
    integral = float(np.sum(0.5 * (norms[1:] + norms[:-1]) * np.diff(xs)))
    return v_sum, integral


def derivative_measure(m: Callable, a: float, b: float, n: int = 2001, jump_tol: float = 1e-6):
    """Теорема 88 (чисельно): для дійсної неперервної зліва BV-функції M на [a, b] відновлюємо
    «похідну міру» dM: атоми — стрибки M(c + 0) − M(c), решта — густина (різницеві частки).
    Повертає (точки атомів, маси атомів, сітка, густина на сітці)."""
    xs = np.linspace(a, b, n)
    h = 1e-9 * max(1.0, b - a)
    vals = np.array([float(m(x)) for x in xs])
    right = np.array([float(m(x + h)) for x in xs])
    jumps = right - vals
    atoms = np.flatnonzero(np.abs(jumps) > jump_tol)
    # густина на гладких шматках: центральні різниці від правих значень без стрибків
    dens = np.gradient(right - np.cumsum(np.where(np.abs(jumps) > jump_tol, jumps, 0.0)), xs)
    return xs[atoms], jumps[atoms], xs, dens


def lipschitz_density_bound(m: Callable, a: float, b: float, n: int = 4001) -> float:
    """Наслідок с. 701: M k-ліпшицева ⇔ dM = p dx з ‖p‖ ≤ k; повертає max ‖ΔM/Δx‖ — оцінку k."""
    xs = np.linspace(a, b, n)
    vals = np.array([np.atleast_1d(np.asarray(m(x), dtype=float)) for x in xs])
    return float(np.max(np.linalg.norm(np.diff(vals, axis=0), axis=1) / np.diff(xs)))


def path_length(m: Callable, a: float, b: float, n: int = 4001, dist: Callable = _dist) -> float:
    """Довжина шляху (с. 701–702) = повна варіація M на [a, b] (довжина вписаної ламаної)."""
    return variation(m, a, b, n=n, dist=dist)


def arc_length_function(m: Callable, ts: Sequence[float], c: float | None = None, n: int = 4001):
    """Криволінійна абсциса s(t) (с. 703, формула (IV, 9; 20)) з початком c (за замовчуванням —
    перша точка)."""
    ts = np.asarray(ts, dtype=float)
    return variation_function(m, ts[0] if c is None else c, ts, n=n)


def natural_parametrization(m: Callable, a: float, b: float, n: int = 4001):
    """M₀ з M(t) = M₀(s(t)) (с. 704): повертає (s-сітку, точки M₀(s)) для рівномірної сітки s.
    M₀ 1-ліпшицева: ‖M₀(s″) − M₀(s′)‖ ≤ |s″ − s′| (IV, 9; 37₃)."""
    ts = np.linspace(a, b, n)
    s = arc_length_function(m, ts, n=n)
    grid = np.linspace(0, s[-1], n)
    # t(σ) — обернена до s; на плато s (M стоїть) interp бере будь-яке t з плато — M там та сама
    t_of_s = np.interp(grid, s, ts)
    return grid, np.array([np.atleast_1d(np.asarray(m(t), dtype=float)) for t in t_of_s])


def chord_cover_volume(m: Callable, a: float, b: float, n_pieces: int, dim: int) -> float:
    """Теорема 88₂: кусок натурально параметризованої дуги довжини ℓ лежить у кубі (sup-норма)
    з ребром ℓ навколо середини; сума об'ємів ≤ η^{n−1}·L → 0. Повертає Σ ℓᵢⁿ для розбиття дуги
    на n_pieces рівних за довжиною частин."""
    total = path_length(m, a, b)
    piece = total / n_pieces
    return n_pieces * piece**dim


def straight_path_length(a_pt, b_pt) -> float:
    """Прямолінійний шлях A + t(B − A): Σ_Δ = ‖B − A‖ для будь-якого розбиття."""
    return float(np.linalg.norm(np.asarray(b_pt, float) - np.asarray(a_pt, float)))


def box_count_area(points, eps: float) -> float:
    """Міра образу «знизу»: кількість ε-кубиків сітки, що містять точки образу, × εⁿ (верхня
    оцінка міри образу щільної вибірки шляху)."""
    pts = np.asarray(points, dtype=float)
    cells = {tuple(c) for c in np.floor(pts / eps).astype(np.int64)}
    return len(cells) * eps ** pts.shape[1]


# ── Частина 3 (с. 706–720): первісні, формула Тейлора з інтегральним залишком, частинами ──


def _quad_vec(g: Callable, a: float, b: float, points=None) -> np.ndarray:
    """∫ₐᵇ g (векторні значення) — адаптивна квадратура scipy, з орієнтацією (a > b — мінус)."""
    if a == b:
        return np.zeros_like(np.atleast_1d(np.asarray(g(a), dtype=float)))
    val, _ = integrate.quad_vec(
        lambda x: np.atleast_1d(np.asarray(g(x), dtype=float)),
        min(a, b),
        max(a, b),
        points=points,
        epsabs=1e-12,
        epsrel=1e-10,
    )
    return val if a < b else -val


def difference_quotient(f_int: Callable, c: float, h: float):
    """(F(c + h) − F(c))/h — для теореми 89 (IV, 9; 38)."""
    return (np.asarray(f_int(c + h), dtype=float) - np.asarray(f_int(c), dtype=float)) / h


def quotient_bound(f: Callable, c: float, h: float, n: int = 401) -> float:
    """Права частина (IV, 9; 38₂): sup_{|x − c| ≤ |h|} ‖f(x) − f(c)‖ (на сітці)."""
    xs = np.linspace(c - abs(h), c + abs(h), n)
    fc = np.asarray(f(c), dtype=float)
    return float(max(np.linalg.norm(np.atleast_1d(np.asarray(f(x), dtype=float) - fc)) for x in xs))


def repeated_primitive(f: Callable, c: float, m: int, x: float):
    """Теорема 91 (IV, 9; 41): m-та первісна з нульовими похідними до (m − 1)-ї в c:
    F_m(x) = ∫_c^x (x − ξ)^{m−1}/(m − 1)! f(ξ) dξ."""
    fact = math.factorial(m - 1)
    return _quad_vec(lambda t: (x - t) ** (m - 1) / fact * np.asarray(f(t), dtype=float), c, x)


def iterated_primitive(f: Callable, c: float, m: int, xs: Sequence[float]) -> np.ndarray:
    """m послідовних інтегрувань ∫_c^x (на сітці xs з c = xs[0], трапеції) — для порівняння з (41)."""
    xs = np.asarray(xs, dtype=float)
    vals = np.array([np.atleast_1d(np.asarray(f(x), dtype=float)) for x in xs])
    for _ in range(m):
        inc = 0.5 * (vals[1:] + vals[:-1]) * np.diff(xs)[:, None]
        vals = np.vstack([np.zeros((1, vals.shape[1])), np.cumsum(inc, axis=0)])
    return vals


def taylor_integral(derivs: Sequence[Callable], c: float, x: float, m: int):
    """Наслідок 2 (IV, 9; 47): f(x) = Σ_{k≤m} (x − c)^k/k! f^{(k)}(c) + ∫_c^x (x − ξ)^m/m! f^{(m+1)}(ξ) dξ.
    derivs[k] — f^{(k)}, k = 0, …, m + 1. Повертає (многочлен Тейлора, залишок)."""
    poly = sum(
        (x - c) ** k / math.factorial(k) * np.asarray(derivs[k](c), dtype=float)
        for k in range(m + 1)
    )
    rem = _quad_vec(
        lambda t: (x - t) ** m / math.factorial(m) * np.asarray(derivs[m + 1](t), dtype=float), c, x
    )
    return np.asarray(poly, dtype=float), rem


def taylor_remainder_unit(derivs: Sequence[Callable], x: float, h: float, m: int):
    """(IV, 9; 48): залишок у формі h^{m+1} ∫₀¹ (1 − t)^m/m! f^{(m+1)}(x + th) dt."""
    return h ** (m + 1) * _quad_vec(
        lambda t: (
            (1 - t) ** m / math.factorial(m) * np.asarray(derivs[m + 1](x + t * h), dtype=float)
        ),
        0.0,
        1.0,
    )


def taylor_multivariate(f: Callable, grad_tensors: Callable, x, h, m: int):
    """Наслідок 3 (IV, 9; 49) для f: ℝⁿ → ℝ: f(x + h) = Σ_{k≤m} f^{(k)}(x)h^k/k! + ∫₀¹ (1 − t)^m/m! f^{(m+1)}(x + th)h^{m+1} dt.
    grad_tensors(y, k) повертає k-ту похідну, застосовану до h^k (число). Повертає (ліва, многочлен, залишок)."""
    x, h = np.asarray(x, dtype=float), np.asarray(h, dtype=float)
    poly = sum(grad_tensors(x, k, h) / math.factorial(k) for k in range(m + 1))
    rem = _quad_vec(
        lambda t: (1 - t) ** m / math.factorial(m) * grad_tensors(x + t * h, m + 1, h), 0.0, 1.0
    )
    return float(f(x + h)), float(poly), float(rem[0])


def lagrange_theta(
    derivs: Sequence[Callable], x: float, h: float, m: int, n: int = 20001
) -> float | None:
    """(IV, 9; 50): для дійсної f знайти θ ∈ ]0, 1[ з залишком = f^{(m+1)}(x + θh) h^{m+1}/(m + 1)!."""
    rem = float(taylor_remainder_unit(derivs, x, h, m)[0])
    ts = np.linspace(0, 1, n)[1:-1]
    vals = (
        np.array([float(np.asarray(derivs[m + 1](x + t * h))) for t in ts])
        * h ** (m + 1)
        / math.factorial(m + 1)
        - rem
    )
    idx = np.flatnonzero(np.sign(vals[1:]) != np.sign(vals[:-1]))
    if len(idx):
        return float(ts[idx[0]])
    k = int(np.argmin(np.abs(vals)))
    return float(ts[k]) if abs(vals[k]) < 1e-9 else None


def by_parts_c1(
    u: Callable,
    du: Callable,
    v: Callable,
    dv: Callable,
    a: float,
    b: float,
    bil: Callable | None = None,
):
    """Теорема 92, 1° (IV, 9; 54): ∫ₐᵇ B(u, v′) = B(u(b), v(b)) − B(u(a), v(a)) − ∫ₐᵇ B(u′, v).
    Повертає (ліва, права). B за замовчуванням — скалярний добуток."""
    bil = bil or (lambda p, q: np.dot(np.atleast_1d(p), np.atleast_1d(q)))
    lhs = _quad_vec(lambda x: bil(u(x), dv(x)), a, b)
    rhs = np.atleast_1d(bil(u(b), v(b)) - bil(u(a), v(a))) - _quad_vec(
        lambda x: bil(du(x), v(x)), a, b
    )
    return float(np.asarray(lhs).ravel()[0]), float(np.asarray(rhs).ravel()[0])


def _measure_integral(mu: LineMeasure, g: Callable, a: float, b: float) -> float:
    """∫_{[a,b[} g dμ для скалярної міри з атомами й густиною (півінтервал, як у (IV, 9; 1))."""
    total = 0.0
    for x, c in zip(mu.points, mu.coeffs, strict=True):
        if a <= x < b:
            total += float(np.asarray(c)) * float(g(x))
    if mu.density is not None:
        pts = [p for p in (*mu.points, *mu.kinks) if a < p < b] or None
        val, _ = integrate.quad(
            lambda x: float(g(x)) * float(mu.density(x)), a, b, points=pts, limit=400
        )
        total += val
    return total


def by_parts_measures(mu: LineMeasure, nu: LineMeasure, a: float, b: float) -> tuple[float, float]:
    """Теорема 92, 2° (IV, 9; 55) для скалярних мір і B(x, y) = xy:
    ∫ₐᵇ M dν = M(b)N(b) − M(a)N(a) − ∫ₐᵇ N dμ, M, N — невизначені інтеграли (неперервні зліва).
    Повертає (ліва, права); рівні, якщо у μ і ν немає спільних атомів у [a, b[."""
    m = indefinite(mu, a)
    n = indefinite(nu, a)
    lhs = _measure_integral(nu, lambda x: float(m(x)), a, b)
    rhs = (
        float(m(b)) * float(n(b))
        - float(m(a)) * float(n(a))
        - _measure_integral(mu, lambda x: float(n(x)), a, b)
    )
    return lhs, rhs


def arc_length_c1(dm: Callable, a: float, b: float) -> float:
    """Наслідок 2 теореми 89 (IV, 9; 40₂): s(b) − s(a) = ∫ₐᵇ ‖M′(t)‖ dt."""
    val, _ = integrate.quad(
        lambda t: float(np.linalg.norm(np.asarray(dm(t), dtype=float))), a, b, limit=400
    )
    return val


def unit_tangent(dm: Callable, t: float) -> np.ndarray:
    """(IV, 9; 40₃): M′(t)/‖M′(t)‖ = dM₀/ds."""
    v = np.asarray(dm(t), dtype=float)
    return v / np.linalg.norm(v)


def chord_arc_ratio(m: Callable, dm: Callable, t0: float, h: float) -> float:
    """(IV, 9; 40₇): |хорда| / |дуга| між t0 − h і t0 + h → 1 при h → 0 (якщо M′(t0) ≠ 0)."""
    chord = float(
        np.linalg.norm(np.asarray(m(t0 + h), dtype=float) - np.asarray(m(t0 - h), dtype=float))
    )
    return chord / arc_length_c1(dm, t0 - h, t0 + h)
