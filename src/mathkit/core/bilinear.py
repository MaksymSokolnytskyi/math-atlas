"""Білінійні й квадратичні функції (Вінберг, гл. 5 §4): матриця і заміна базису, ядро й ранг,
поляризація, ортогональне доповнення; ортогональний базис (теорема 1) і метод Грама — Шмідта / Якобі
через кутові мінори (теореми 2, 4); закон інерції і критерій Сильвестра; нормальний вигляд над 𝔽ₚ
(лема 1, теорема 5); симплектичний базис кососиметричної функції (теорема 6).

Вектори V = Kⁿ — стовпці координат; білінійна функція — матриця A, α(x, y) = XᵀAY (формула (9)).
Поле: p=None — ℚ (Fraction, точно), p просте непарне — 𝔽ₚ, як у :mod:`mathkit.core.gauss`."""

from __future__ import annotations

import itertools
from collections.abc import Callable, Sequence
from fractions import Fraction

import numpy as np

from mathkit.core import determinants as D
from mathkit.core import gauss as G

Vec = Sequence
Matrix = list[list]

# ── матриця, заміна базису, ядро ──────────────────────────────────────────────


def value(a: Sequence[Sequence], x: Vec, y: Vec, p: int | None = None):
    """α(x, y) = Σ aᵢⱼxᵢyⱼ = XᵀAY — формули (8)–(9)."""
    n = len(a)
    return G._norm(sum(x[i] * a[i][j] * y[j] for i in range(n) for j in range(n)), p)


def quadratic(a: Sequence[Sequence], x: Vec, p: int | None = None):
    """q(x) = α(x, x) = Σ aᵢⱼxᵢxⱼ — формула (12)."""
    return value(a, x, x, p)


def gram(alpha: Callable, basis: Sequence[Vec], p: int | None = None) -> Matrix:
    """Матриця білінійної функції в базисі: aᵢⱼ = α(eᵢ, eⱼ)."""
    return [[G._norm(alpha(u, v), p) for v in basis] for u in basis]


def change_basis(a: Sequence[Sequence], c: Sequence[Sequence], p: int | None = None) -> Matrix:
    """A′ = CᵀAC — формула (10); стовпці C — координати нового базису в старому."""
    return G.matmul(G.matmul(G.transpose(c), G.as_field(a, p), p), G.as_field(c, p), p)


def columns(vectors: Sequence[Vec]) -> Matrix:
    """Матриця, стовпці якої — дані вектори."""
    return G.transpose([list(v) for v in vectors])


def kernel(a: Sequence[Sequence], p: int | None = None) -> list[list]:
    """Ker α = {y : α(x, y) = 0 ∀x} = {y : AY = 0} — означення 2."""
    return G.null_space(a, p)


def rank(a: Sequence[Sequence], p: int | None = None) -> int:
    """rk α = rk A — не залежить від базису (формула (11): dim Ker α = n − rk A)."""
    return G.rank(a, p)


def is_symmetric(a: Sequence[Sequence], p: int | None = None) -> bool:
    n = len(a)
    return all(G._norm(a[i][j] - a[j][i], p) == 0 for i in range(n) for j in range(n))


def is_skew(a: Sequence[Sequence], p: int | None = None) -> bool:
    n = len(a)
    return all(G._norm(a[i][j] + a[j][i], p) == 0 for i in range(n) for j in range(n))


def symmetric_part(a: Sequence[Sequence]) -> Matrix:
    n = len(a)
    return [[Fraction(a[i][j] + a[j][i], 2) for j in range(n)] for i in range(n)]


def matrix_of_quadratic(coeffs: dict[tuple[int, int], object], n: int, p: int | None = None):
    """Симетрична матриця квадратичної функції Σ_{i≤j} cᵢⱼxᵢxⱼ: aᵢᵢ = cᵢᵢ, aᵢⱼ = aⱼᵢ = cᵢⱼ/2."""
    half = G._inv(2, p)
    a = [[G._norm(0, p) for _ in range(n)] for _ in range(n)]
    for (i, j), c in coeffs.items():
        if i == j:
            a[i][i] = G._norm(a[i][i] + c, p)
        else:
            a[i][j] = G._norm(a[i][j] + c * half, p)
            a[j][i] = G._norm(a[j][i] + c * half, p)
    return a


def polarize(q: Callable, x: Vec, y: Vec, p: int | None = None):
    """α(x, y) = ½[q(x + y) − q(x) − q(y)] — формула (13), потрібна char K ≠ 2."""
    s = [xi + yi for xi, yi in zip(x, y, strict=True)]
    return G._norm((q(s) - q(x) - q(y)) * G._inv(2, p), p)


# ── ортогональність ───────────────────────────────────────────────────────────


def orth_complement(a: Sequence[Sequence], u: Sequence[Vec], p: int | None = None) -> list[list]:
    """U^⊥ = {y : α(x, y) = 0 ∀x ∈ U} — означення 5; система (14): α(eᵢ, y) = 0 для базису U."""
    n = len(a)
    rows = [[sum(v[k] * a[k][j] for k in range(n)) for j in range(n)] for v in u]
    if not rows:
        return [[G._norm(int(i == j), p) for j in range(n)] for i in range(n)]
    return G.null_space(rows, p)


def restrict(a: Sequence[Sequence], u: Sequence[Vec], p: int | None = None) -> Matrix:
    """Матриця обмеження α|_U у базисі u — UᵀAU."""
    return change_basis(a, columns(u), p) if u else []


def is_nondegenerate_subspace(a, u: Sequence[Vec], p: int | None = None) -> bool:
    """Означення 6: α|_U невироджена ⇔ rk UᵀAU = dim U."""
    return not u or rank(restrict(a, u, p), p) == len(u)


def spans_direct_sum(a, u: Sequence[Vec], p: int | None = None) -> bool:
    """V = U ⊕ U^⊥ ⇔ базиси U і U^⊥ разом дають базис V (пропозиція 2)."""
    n = len(a)
    w = orth_complement(a, u, p)
    return len(u) + len(w) == n and G.rank([list(v) for v in u] + w, p) == n


def _independent(vectors: list[list], p: int | None) -> list[list]:
    """Максимальна лінійно незалежна підсистема (ведучі стовпці матриці зі стовпцями-векторами)."""
    if not vectors:
        return []
    return [vectors[i] for i in G.column_basis(columns(vectors), p)]


# ── теорема 1: ортогональний базис ────────────────────────────────────────────


def orthogonal_basis(a: Sequence[Sequence], p: int | None = None) -> list[list]:
    """Дослівно за доведенням теореми 1: якщо α ≢ 0 на W, беремо e з q(e) ≠ 0 (серед базисних або їх
    сум — за поляризацією (13) такий є) і переходимо до W ∩ ⟨e⟩^⊥ = проєкції w − α(w, e)/q(e)·e."""
    a = G.as_field(a, p)
    n = len(a)
    w = [[G._norm(int(i == j), p) for j in range(n)] for i in range(n)]
    out: list[list] = []
    while w:
        cands = w + [
            [x + y for x, y in zip(u, v, strict=True)] for u, v in itertools.combinations(w, 2)
        ]
        e = next((c for c in cands if quadratic(a, c, p) != 0), None)
        if e is None:  # α ≡ 0 на W — будь-який базис ортогональний
            out += w
            break
        e = [G._norm(x, p) for x in e]
        qe_inv = G._inv(quadratic(a, e, p), p)
        out.append(e)
        proj = [
            [G._norm(x - value(a, v, e, p) * qe_inv * y, p) for x, y in zip(v, e, strict=True)]
            for v in w
        ]
        w = _independent([v for v in proj if any(x != 0 for x in v)], p)
    return out


def diagonal(a: Sequence[Sequence], basis: Sequence[Vec], p: int | None = None) -> list:
    """Діагональ матриці α у базисі (для ортогонального — формули (15)–(16): aᵢ = q(eᵢ))."""
    return [quadratic(a, v, p) for v in basis]


def is_orthogonal_basis(a, basis: Sequence[Vec], p: int | None = None) -> bool:
    m = restrict(a, basis, p)
    k = len(basis)
    return G.rank(columns(basis), p) == len(a) and all(
        m[i][j] == 0 for i in range(k) for j in range(k) if i != j
    )


# ── теореми 2 і 4: кутові мінори, Грам — Шмідт, Якобі ────────────────────────


def corner_minors(a: Sequence[Sequence], p: int | None = None) -> list:
    """δ₀ = 1, δₖ = det Aₖ (лівий верхній кут порядку k)."""
    n = len(a)
    return [G._norm(1, p)] + [D.det_gauss([row[:k] for row in a[:k]], p) for k in range(1, n + 1)]


def jacobi_basis(a: Sequence[Sequence], p: int | None = None) -> list[list]:
    """Теорема 2: fₖ = eₖ + Σ_{i<k} λᵢfᵢ, λᵢ = −α(eₖ, fᵢ)/q(fᵢ) — процес Грама — Шмідта.
    Потрібно δ₁, …, δₙ ≠ 0 (тоді q(fᵢ) = δᵢ/δᵢ₋₁ ≠ 0)."""
    a = G.as_field(a, p)
    n = len(a)
    fs: list[list] = []
    for k in range(n):
        f = [G._norm(int(i == k), p) for i in range(n)]
        ek = list(f)
        for fi in fs:
            qi = quadratic(a, fi, p)
            if qi == 0:
                raise ValueError("кутовий мінор дорівнює нулю")
            lam = G._norm(-value(a, ek, fi, p) * G._inv(qi, p), p)
            f = [G._norm(x + lam * y, p) for x, y in zip(f, fi, strict=True)]
        fs.append(f)
    return fs


def sign_changes(seq: Sequence) -> int:
    """Кількість змін знака в послідовності (нулі пропускаємо)."""
    s = [x for x in seq if x != 0]
    return sum(1 for u, v in itertools.pairwise(s) if (u > 0) != (v > 0))


def jacobi_inertia(a: Sequence[Sequence]) -> tuple[int, int]:
    """Теорема 4: при δₖ ≠ 0 від'ємний індекс = число змін знака в 1, δ₁, …, δₙ (20)."""
    d = corner_minors(a)
    if any(x == 0 for x in d):
        raise ValueError("метод Якобі потребує δₖ ≠ 0")
    l_ = sign_changes(d)
    return len(a) - l_, l_


def inertia(a: Sequence[Sequence]) -> tuple[int, int]:
    """(k, l) — додатний і від'ємний індекси інерції, точно: знаки діагоналі в ортогональному базисі."""
    d = diagonal(a, orthogonal_basis(a))
    return sum(1 for x in d if x > 0), sum(1 for x in d if x < 0)


def inertia_numeric(a) -> tuple[int, int]:
    """Те саме через власні числа (незалежна перевірка закону інерції)."""
    w = np.linalg.eigvalsh(np.asarray(a, dtype=float))
    return int((w > 1e-9).sum()), int((w < -1e-9).sum())


def is_positive_definite_sylvester(a: Sequence[Sequence]) -> bool:
    """Критерій Сильвестра: q > 0 ⇔ усі кутові мінори δ₁, …, δₙ > 0."""
    return all(x > 0 for x in corner_minors(a)[1:])


def positive_subspace(a: Sequence[Sequence]) -> list[list]:
    """Теорема 3: ⟨e₁, …, eₖ⟩ — базисні вектори з q(eᵢ) > 0 в ортогональному базисі; dim = k."""
    b = orthogonal_basis(a)
    return [v for v in b if quadratic(a, v) > 0]


def normal_form_real(a) -> tuple[np.ndarray, np.ndarray]:
    """Нормальний вигляд (19) над ℝ: C із CᵀAC = diag(1, …, 1, −1, …, −1, 0, …, 0)."""
    b = orthogonal_basis(a)
    d = [float(x) for x in diagonal(a, b)]
    order = sorted(range(len(b)), key=lambda i: 0 if d[i] > 0 else 1 if d[i] < 0 else 2)
    cols = [np.array(b[i], dtype=float) / (np.sqrt(abs(d[i])) if d[i] else 1.0) for i in order]
    c = np.column_stack(cols)
    return c, c.T @ np.asarray(a, dtype=float) @ c


# ── приклади 3–4, задача 2: форма tr XY ───────────────────────────────────────


def trace_form(n: int) -> Matrix:
    """Матриця α(X, Y) = tr XY на Lₙ(K) у базисі матричних одиниць E_ij (у порядку (i, j)):
    tr E_ij E_kl = [j = k][i = l]."""
    idx = [(i, j) for i in range(n) for j in range(n)]
    return [[Fraction(int(j == k and i == m)) for (k, m) in idx] for (i, j) in idx]


def trace_form_signature(n: int) -> tuple[int, int]:
    """Задача 2: сигнатура tr XY на Lₙ(ℝ) — (n(n+1)/2, n(n−1)/2)."""
    return n * (n + 1) // 2, n * (n - 1) // 2


DET2 = [[Fraction(0), Fraction(1)], [Fraction(-1), Fraction(0)]]  # приклад 4: det (x; y) на K²


# ── 𝔽ₚ: лема 1, теорема 5, задача 3 ───────────────────────────────────────────


def is_square_mod(a: int, p: int) -> bool:
    """a ∈ (𝔽ₚ*)² ⇔ a^((p−1)/2) = 1 (критерій Ейлера)."""
    return pow(a % p, (p - 1) // 2, p) == 1


def nonresidue(p: int) -> int:
    """Фіксований квадратичний невичет ε — найменший."""
    return next(e for e in range(2, p) if not is_square_mod(e, p))


def sqrt_mod(a: int, p: int) -> int:
    return next(x for x in range(p) if x * x % p == a % p)


def represent_one(a1: int, a2: int, p: int) -> tuple[int, int]:
    """Лема 1: a₁x₁² = 1 − a₂x₂² — обидві частини набувають (p+1)/2 значень, а (p+1)/2 + (p+1)/2 > p."""
    left = {(a1 * x * x) % p: x for x in range(p)}
    for x2 in range(p):
        r = (1 - a2 * x2 * x2) % p
        if r in left:
            return left[r], x2
    raise AssertionError("неможливо за лемою 1")


def normal_form_mod_p(a: Sequence[Sequence], p: int) -> tuple[list[list], list[int]]:
    """Теорема 5 і задача 3: базис, у якому q = x₁² + … + x²_{r−1} + d·x_r², d ∈ {1, ε}.
    Діагоналізуємо (теорема 1), потім попарно (d_i, d_{i+1}) → (1, d_i d_{i+1}) за лемою 1."""
    b = orthogonal_basis(a, p)
    d = diagonal(a, b, p)
    nz = [i for i in range(len(b)) if d[i] != 0]
    zero = [b[i] for i in range(len(b)) if d[i] == 0]
    vs = [b[i] for i in nz]
    ds = [d[i] for i in nz]
    for i in range(len(vs) - 1):
        x1, x2 = represent_one(ds[i], ds[i + 1], p)
        v = [(x1 * s + x2 * t) % p for s, t in zip(vs[i], vs[i + 1], strict=True)]
        w = [
            (-x2 * ds[i + 1] * s + x1 * ds[i] * t) % p
            for s, t in zip(vs[i], vs[i + 1], strict=True)
        ]
        vs[i], vs[i + 1] = v, w
        ds[i], ds[i + 1] = 1, ds[i] * ds[i + 1] % p
    if vs:
        last = ds[-1]
        target = 1 if is_square_mod(last, p) else nonresidue(p)
        s = sqrt_mod(last * pow(target, -1, p), p)  # last = target · s²
        inv = pow(s, -1, p)
        vs[-1] = [x * inv % p for x in vs[-1]]
        ds[-1] = target
    return vs + zero, ds + [0] * len(zero)


def discriminant_class(a: Sequence[Sequence], p: int) -> str:
    """Теорема 5: det невиродженої частини — квадратичний лишок чи невичет (інваріант)."""
    _, ds = normal_form_mod_p(a, p)
    nz = [x for x in ds if x]
    prod = 1
    for x in nz:
        prod = prod * x % p
    return "square" if is_square_mod(prod, p) else "nonsquare"


def count_values(a: Sequence[Sequence], c: int, p: int) -> int:
    """Кількість розв'язків q(x) = c у 𝔽ₚⁿ перебором."""
    n = len(a)
    return sum(1 for x in itertools.product(range(p), repeat=n) if quadratic(a, x, p) == c % p)


def conic_points(a: Sequence[Sequence], p: int, c: int = 1) -> list[tuple[int, int]]:
    """Точки «кола» q(x) = c у 𝔽ₚ² (рисунок до задачі 3)."""
    return [x for x in itertools.product(range(p), repeat=2) if quadratic(a, x, p) == c % p]


# ── теорема 6: симплектичний базис ────────────────────────────────────────────


def symplectic_basis(a: Sequence[Sequence], p: int | None = None) -> list[list]:
    """Доведення теореми 6: e₁, e₂ з α(e₁, e₂) = 1, далі W ∩ ⟨e₁, e₂⟩^⊥ — проєкції
    v ↦ v + α(e₂, v)e₁ − α(e₁, v)e₂; коли α ≡ 0 на W — дописуємо базис W."""
    a = G.as_field(a, p)
    n = len(a)
    w = [[G._norm(int(i == j), p) for j in range(n)] for i in range(n)]
    out: list[list] = []
    while w:
        pair = next(
            ((u, v) for u, v in itertools.combinations(w, 2) if value(a, u, v, p) != 0), None
        )
        if pair is None:
            out += w
            break
        e1, e2 = pair
        c = G._inv(value(a, e1, e2, p), p)
        e2 = [G._norm(c * x, p) for x in e2]
        out += [e1, e2]
        proj = []
        for v in w:
            s, t = value(a, e2, v, p), value(a, e1, v, p)
            pv = [G._norm(x + s * y - t * z, p) for x, y, z in zip(v, e1, e2, strict=True)]
            if any(x != 0 for x in pv):
                proj.append(pv)
        w = _independent(proj, p)
    return out


def symplectic_canonical(n: int, m: int) -> Matrix:
    """Матриця в симплектичному базисі: m блоків (0 1; −1 0), решта — нулі."""
    a = [[Fraction(0)] * n for _ in range(n)]
    for k in range(m):
        a[2 * k][2 * k + 1] = Fraction(1)
        a[2 * k + 1][2 * k] = Fraction(-1)
    return a


def pfaffian(a: Sequence[Sequence]):
    """Пфаффіан кососиметричної матриці (розклад за першим рядком); det A = Pf(A)²."""
    n = len(a)
    if n == 0:
        return Fraction(1)
    if n % 2:
        return Fraction(0)
    total = Fraction(0)
    for j in range(1, n):
        rest = [k for k in range(n) if k not in (0, j)]
        sub = [[a[r][c] for c in rest] for r in rest]
        total += (-1) ** (j + 1) * Fraction(a[0][j]) * pfaffian(sub)
    return total
