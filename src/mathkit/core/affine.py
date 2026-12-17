"""Афінні й евклідові (ермітові) простори: барицентри, афінні відображення, гіперплощини,
Грам — Шмідт, Ріс, псевдоевклідові форми й закон інерції (Шварц, гл. III §1);
афінна група GAₙ, групи Галілея й Лоренца (Вінберг, гл. 4 §2); евклідів простір — Коші — Буняковський,
матриця Грама, проєкції, відстань до підпростору, об'єми паралелепіпедів, QR (Вінберг, гл. 5 §5);
площини, барицентричні координати, скінченні афінні геометрії (гл. 7 §1); афінні відображення,
гомотетії, просте відношення (гл. 7 §2)."""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction

import numpy as np

# ── Афінна структура ──────────────────────────────────────────────────────────


def barycenter(points, weights) -> np.ndarray:
    """G = O + (Σα)⁻¹ Σ αᵢ (Aᵢ − O); не залежить від O. Вимагає Σα ≠ 0."""
    p = np.asarray(points, float)
    w = np.asarray(weights, float)
    s = w.sum()
    if abs(s) < 1e-12:
        raise ValueError("сума мас дорівнює нулю — барицентр не означений")
    return (w[:, None] * p).sum(0) / s


def barycenter_from(origin, points, weights) -> np.ndarray:
    """Та сама формула з явним початком O — для перевірки незалежності від O."""
    o = np.asarray(origin, float)
    p = np.asarray(points, float)
    w = np.asarray(weights, float)
    return o + (w[:, None] * (p - o)).sum(0) / w.sum()


def affine_parts(u, dim: int) -> tuple[np.ndarray, np.ndarray]:
    """Для відображення u: ℝⁿ → ℝᵐ повертає (c, U) з u(x) = c + Ux, якщо u афінне:
    c = u(0), стовпці U = u(eⱼ) − u(0) — формула (III, 1; 4)."""
    c = np.asarray(u(np.zeros(dim)), float)
    cols = [np.asarray(u(e), float) - c for e in np.eye(dim)]
    return c, np.stack(cols, axis=-1)


def is_affine(u, dim: int, rng, trials: int = 20, tol: float = 1e-9) -> bool:
    """Перевірка (III, 1; 3): u(b) − u(a) = U(b − a) на випадкових парах точок."""
    _c, mat = affine_parts(u, dim)
    for _ in range(trials):
        a, b = rng.normal(size=(2, dim)) * 3
        if not np.allclose(np.asarray(u(b)) - np.asarray(u(a)), mat @ (b - a), atol=tol):
            return False
    return True


def affine_dim(points) -> int:
    """Розмірність афінної оболонки скінченної множини точок (−1 для порожньої)."""
    p = np.asarray(points, float)
    if len(p) == 0:
        return -1
    return int(np.linalg.matrix_rank(p[1:] - p[0], tol=1e-9)) if len(p) > 1 else 0


def hyperplane(c: float, w) -> tuple[np.ndarray, np.ndarray]:
    """Гіперплощина f(x) = c + ⟨w, x⟩ = 0: точка на ній і базис напрямку H⃗ = ker f₀.
    Як у доведенні теореми 2: e = w/|w|², c₀ = −c·e; H⃗ — ортогональне доповнення до w."""
    w = np.asarray(w, float)
    if not np.any(w):
        raise ValueError("стала функція — не гіперплощина")
    point = -c * w / (w @ w)
    _, _, vt = np.linalg.svd(w[None, :])
    return point, vt[1:]


# ── Щільна гіперплощина: ядро розривної форми P ↦ P(3) на многочленах ────────────


def dense_kernel_step(k: int) -> np.ndarray:
    """aₖ = (x/3)ᵏ: ‖aₖ‖_{C[0,1]} = 3⁻ᵏ → 0, а f₀(aₖ) = aₖ(3) = 1 (доведення теореми 2, 3°).
    Коефіцієнти від старшого (np.polyval)."""
    c = np.zeros(k + 1)
    c[0] = 3.0**-k
    return c


def project_to_kernel(p, k: int) -> np.ndarray:
    """xₖ = x − f(x)·aₖ ∈ H = {P : P(3) = 0}, ‖xₖ − x‖ = |P(3)|·3⁻ᵏ → 0."""
    p = np.asarray(p, float)
    a = dense_kernel_step(k)
    n = max(len(p), len(a))
    p = np.pad(p, (n - len(p), 0))
    a = np.pad(a, (n - len(a), 0))
    return p - np.polyval(p, 3.0) * a


# ── Скалярні добутки ─────────────────────────────────────────────────────────────


def form(g, x, y) -> complex:
    """(X|Y) = Σ g_ij X_i Ȳ_j  (III, 1; 21)."""
    return complex(np.asarray(x) @ np.asarray(g) @ np.conj(np.asarray(y)))


def discriminant_cs(g, x, y) -> float:
    """Дискримінант тричлена λ ↦ B(X + λY, X + λY) (дійсний випадок, III, 1; 12): ≤ 0 ⟺ КШ."""
    bxy = form(g, x, y).real
    return 4 * bxy**2 - 4 * form(g, x, x).real * form(g, y, y).real


def gram_schmidt(vectors, g=None) -> np.ndarray:
    """Ортонормування за скалярним добутком (X|Y) = Xᵀ g Ȳ (індукція теореми 2₅:
    наступний вектор проєктуємо на ортогональне доповнення попередніх). Лінійно залежні
    вектори пропускаються."""
    v = np.asarray(vectors)
    dtype = complex if np.iscomplexobj(v) or (g is not None and np.iscomplexobj(g)) else float
    g = np.eye(v.shape[1], dtype=dtype) if g is None else np.asarray(g, dtype)
    out: list[np.ndarray] = []
    for x in v.astype(dtype):
        y = x.copy()
        for e in out:
            c = form(g, y, e)
            y = y - (c if dtype is complex else c.real) * e
        n2 = form(g, y, y).real
        if n2 > 1e-18:
            out.append(y / np.sqrt(n2))
    return np.array(out)


def gram(vectors, g=None) -> np.ndarray:
    """Матриця Грама (vᵢ|vⱼ)."""
    v = np.asarray(vectors)
    g = np.eye(v.shape[1]) if g is None else np.asarray(g)
    return v @ g @ np.conj(v).T


def riesz_vector(alpha, g) -> np.ndarray:
    """Теорема 2₄: Y з ⟨α, X⟩ = (X|Y) = Xᵀ g Ȳ для всіх X, тобто g Ȳ = α, Y = conj(g⁻¹α)."""
    return np.conj(np.linalg.solve(np.asarray(g), np.asarray(alpha)))


# ── Узагальнені (псевдоевклідові) простори ──────────────────────────────────────


def pseudo_orthonormal(g, rng=None) -> tuple[np.ndarray, np.ndarray]:
    """Конструкція теореми 2₆ для невиродженої ермітової форми g: повертає (базис, εᵢ).
    На кожному кроці шукаємо неізотропний вектор: серед базисних, їх сум і сум з i."""
    g = np.asarray(g, complex)
    n = g.shape[0]
    if abs(np.linalg.det(g)) < 1e-12:
        raise ValueError("форма вироджена")
    basis = list(np.eye(n, dtype=complex))  # базис поточного підпростору H
    out, eps = [], []
    while basis:
        cands = (
            basis
            + [a + b for a in basis for b in basis]
            + [a + 1j * b for a in basis for b in basis]
        )
        f = next(c for c in cands if abs(form(g, c, c)) > 1e-9)
        q = form(g, f, f).real
        e = f / np.sqrt(abs(q))
        out.append(e)
        eps.append(int(np.sign(q)))
        # H₁ = {X ∈ H : (X|e) = 0}: проєкція X ↦ X − (X|e)/(e|e) · e
        proj = [b - form(g, b, e) / form(g, e, e) * e for b in basis]
        _, sv, vt = np.linalg.svd(np.array(proj))
        r = int((sv > 1e-9).sum())  # dim H₁ = dim H − 1: рядки vt[:r] — базис H₁
        basis = list(vt[:r])
    return np.array(out), np.array(eps)


def inertia(g) -> tuple[int, int]:
    """(p, q) — числа додатних і від'ємних квадратів (закон інерції)."""
    w = np.linalg.eigvalsh(np.asarray(g))
    return int((w > 1e-12).sum()), int((w < -1e-12).sum())


MINKOWSKI = np.diag([1.0, 1.0, 1.0, -1.0])  # ε₁ = ε₂ = ε₃ = 1, ε₀ = −1 (с. 195)


def boost(v: float) -> np.ndarray:
    """Перетворення Лоренца вздовж x (c = 1) у координатах (x, t): зберігає x² − t²."""
    gam = 1 / np.sqrt(1 - v * v)
    return np.array([[gam, -gam * v], [-gam * v, gam]])


# ── Афінна група GAₙ = Trans · GLₙ і групи простору-часу (Вінберг, гл. 4 §2) ─


def affine_hom(a_lin, shift) -> np.ndarray:
    """t_a φ : x ↦ φx + a як матриця (n+1)×(n+1) [[φ, a], [0, 1]] (однорідні координати)."""
    a_lin = np.atleast_2d(np.asarray(a_lin, dtype=float))
    n = a_lin.shape[0]
    m = np.eye(n + 1)
    m[:n, :n] = a_lin
    m[:n, n] = np.asarray(shift, dtype=float)
    return m


def affine_split(m) -> tuple[np.ndarray, np.ndarray]:
    """Єдиний розклад f = t_a φ: (φ, a) з однорідної матриці."""
    m = np.asarray(m, dtype=float)
    n = m.shape[0] - 1
    return m[:n, :n].copy(), m[:n, n].copy()


def translation_hom(shift) -> np.ndarray:
    shift = np.asarray(shift, dtype=float)
    return affine_hom(np.eye(len(shift)), shift)


def apply_hom(m, points) -> np.ndarray:
    """Застосувати афінне перетворення до точок (рядки масиву)."""
    lin, shift = affine_split(m)
    return np.asarray(points, dtype=float) @ lin.T + shift


def affine_through(src, dst) -> np.ndarray:
    """Єдине афінне f з f(srcᵢ) = dstᵢ для n+1 афінно незалежних точок srcᵢ ∈ ℝⁿ (задача 1).

    φ = D_dst · D_src⁻¹, де стовпці D — вектори pᵢ − p₀; a = dst₀ − φ·src₀.
    """
    src = np.asarray(src, dtype=float)
    dst = np.asarray(dst, dtype=float)
    d_src = (src[1:] - src[0]).T
    d_dst = (dst[1:] - dst[0]).T
    if abs(np.linalg.det(d_src)) < 1e-12:
        raise ValueError("точки src афінно залежні: перетворення не визначене однозначно")
    lin = d_dst @ np.linalg.inv(d_src)
    return affine_hom(lin, dst[0] - lin @ src[0])


def division_ratio(a, b, c) -> float:
    """λ з c − a = λ(b − c): відношення, в якому c ділить відрізок ab (точки колінеарні)."""
    a, b, c = (np.asarray(x, dtype=float) for x in (a, b, c))
    u, w = c - a, b - c
    k = int(np.argmax(np.abs(w)))
    lam = u[k] / w[k]
    if not np.allclose(u, lam * w, atol=1e-9):
        raise ValueError("точки не колінеарні")
    return float(lam)


def signed_area(p, q, r) -> float:
    """Орієнтована площа трикутника pqr на площині."""
    (x1, y1), (x2, y2), (x3, y3) = p, q, r
    return 0.5 * ((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))


# Простір-час у порядку (x, y, z, t), c = 1; форма x² + y² + z² − t² — це MINKOWSKI вище.


def galilean_boost(v) -> np.ndarray:
    """Перетворення з H: (x, y, z, t) ↦ (x + at, y + bt, z + ct, t), v = (a, b, c)."""
    m = np.eye(4)
    m[:3, 3] = np.asarray(v, dtype=float)
    return m


def spatial(r) -> np.ndarray:
    """R ∈ O₃, що діє лише на просторові координати."""
    m = np.eye(4)
    m[:3, :3] = np.asarray(r, dtype=float)
    return m


def lorentz_z(a: float) -> np.ndarray:
    """Перетворення Лоренца з с. 166: (x, y, z, t) ↦ (x, y, z ch a + t sh a, z sh a + t ch a)."""
    ch, sh = np.cosh(a), np.sinh(a)
    m = np.eye(4)
    m[2:, 2:] = [[ch, sh], [sh, ch]]
    return m


def is_lorentz(m, tol: float = 1e-9) -> bool:
    """m ∈ O₃,₁ ⟺ mᵀ η m = η, η = diag(1, 1, 1, −1)."""
    m = np.asarray(m, dtype=float)
    return bool(np.allclose(m.T @ MINKOWSKI @ m, MINKOWSKI, atol=tol))


def interval(event) -> float:
    """x² + y² + z² − t² (квадрат інтервалу від початку)."""
    e = np.asarray(event, dtype=float)
    return float(e @ MINKOWSKI @ e)


def add_velocities(u: float, v: float) -> float:
    """Релятивістське додавання швидкостей (c = 1): th(α + β) з u = th α, v = th β."""
    return (u + v) / (1 + u * v)


# ── Евклідів простір (Вінберг, гл. 5 §5) ──────────────────────────────────────


def cauchy_bunyakovsky_gap(x, y, g=None) -> float:
    """|x|²|y|² − (x, y)² = det G(x, y) ≥ 0 (22): рівність ⇔ x, y пропорційні."""
    return float(np.linalg.det(gram([x, y], g).real))


def angle(x, y, g=None) -> float:
    """cos x̂y = (x, y)/(|x||y|) — коректно завдяки (22)."""
    gr = gram([x, y], g).real
    c = gr[0, 1] / np.sqrt(gr[0, 0] * gr[1, 1])
    return float(np.arccos(np.clip(c, -1.0, 1.0)))


def gram_det(vectors, g=None) -> float:
    """det G(a₁, …, a_k) ≥ 0, = 0 ⇔ a₁, …, a_k лінійно залежні (теорема 1)."""
    return float(np.linalg.det(gram(vectors, g).real))


def is_orthogonal_matrix(c, tol: float = 1e-9) -> bool:
    """CᵀC = E (25) ⇔ CCᵀ = E (26); тоді det C = ±1."""
    c = np.asarray(c, float)
    return bool(np.allclose(c.T @ c, np.eye(c.shape[1]), atol=tol))


def projection(x, basis, g=None) -> np.ndarray:
    """pr_U x для U = ⟨basis⟩ (довільний базис): розв'язуємо G λ = ((x, eᵢ)) і беремо Σ λᵢeᵢ.
    Для ортогонального базису це (29), для ортонормованого — (28)."""
    b = np.asarray(basis, float)
    gm = gram(b, g).real
    rhs = np.array([form(np.eye(b.shape[1]) if g is None else g, x, e).real for e in b])
    return np.linalg.solve(gm, rhs) @ b


def orth_part(x, basis, g=None) -> np.ndarray:
    """ort_U x = x − pr_U x ∈ U^⊥ (27)."""
    return np.asarray(x, float) - projection(x, basis, g)


def distance_to_subspace(x, basis, g=None) -> float:
    """ρ(x, U) = |ort_U x| (теорема 2)."""
    z = orth_part(x, basis, g)
    gg = np.eye(len(z)) if g is None else np.asarray(g)
    return float(np.sqrt(max(form(gg, z, z).real, 0.0)))


def distance_gram_formula(x, basis, g=None) -> float:
    """Теорема 3: ρ(x, U)² = det G(e₁, …, e_k, x) / det G(e₁, …, e_k)."""
    return float(np.sqrt(max(gram_det([*basis, x], g) / gram_det(basis, g), 0.0)))


def volume_inductive(vectors, g=None) -> float:
    """Означення 5: vol P(a₁, …, aₙ) = vol P(a₁, …, aₙ₋₁) · |ort_{⟨a₁…aₙ₋₁⟩} aₙ|, vol P(a) = |a|."""
    v = np.asarray(vectors, float)
    gg = np.eye(v.shape[1]) if g is None else np.asarray(g)
    vol = float(np.sqrt(form(gg, v[0], v[0]).real))
    for k in range(1, len(v)):
        vol *= distance_to_subspace(v[k], v[:k], g)
    return vol


def qr_gram_schmidt(a) -> tuple[np.ndarray, np.ndarray]:
    """Задача 2: A ∈ GLₙ(ℝ) ⇒ A = O·B, O ортогональна, B верхньотрикутна з додатною діагоналлю.
    Стовпці O — ортонормування стовпців A процесом (30); B = OᵀA."""
    a = np.asarray(a, float)
    o = gram_schmidt(a.T).T
    return o, np.triu(o.T @ a)


# точна арифметика: многочлени зі скалярним добутком (21) на [0, 1]


def poly_inner_01(p: Sequence, q: Sequence):
    """(p, q) = ∫₀¹ p q dx для многочленів-коефіцієнтів (p[i] при xⁱ): Σ pᵢqⱼ/(i + j + 1)."""
    return sum(
        Fraction(a) * Fraction(b) / (i + j + 1) for i, a in enumerate(p) for j, b in enumerate(q)
    )


def poly_gram_schmidt_01(n: int) -> list[list]:
    """Приклад 5: ортогоналізація 1, x, …, x^(n−1) за (21) — зсунуті многочлени Лежандра
    (зі старшим коефіцієнтом 1). Формула (30): f_k = e_k − Σ (e_k, f_i)/(f_i, f_i) f_i."""
    out: list[list] = []
    for k in range(n):
        e = [Fraction(0)] * k + [Fraction(1)]
        f = list(e)
        for fi in out:
            c = poly_inner_01(e, fi) / poly_inner_01(fi, fi)
            fi_ext = fi + [Fraction(0)] * (len(f) - len(fi))
            f = [a - c * b for a, b in zip(f, fi_ext, strict=True)]
        out.append(f)
    return out


def hilbert_gram(n: int) -> list[list]:
    """Матриця Грама базису 1, x, …, x^(n−1) у C₂[0, 1]: (eᵢ, eⱼ) = 1/(i + j − 1) (матриця Гільберта)."""
    return [[Fraction(1, i + j - 1) for j in range(1, n + 1)] for i in range(1, n + 1)]


# задача 1: двогранні кути тетраедра через матрицю Грама нормалей


def face_normals(vertices) -> tuple[np.ndarray, np.ndarray]:
    """Одиничні зовнішні нормалі nᵢ граней тетраедра (грань i — навпроти вершини i) і площі Sᵢ.
    Σ Sᵢnᵢ = 0 (сума векторних площ замкненої поверхні)."""
    v = np.asarray(vertices, float)
    normals, areas = [], []
    for i in range(4):
        a, b, c = (v[j] for j in range(4) if j != i)
        n = np.cross(b - a, c - a)
        if n @ (v[i] - a) > 0:
            n = -n
        areas.append(np.linalg.norm(n) / 2)
        normals.append(n / np.linalg.norm(n))
    return np.array(normals), np.array(areas)


def dihedral_angles(vertices) -> np.ndarray:
    """φᵢⱼ — двогранний кут при ребрі, спільному для граней i, j: cos φᵢⱼ = −(nᵢ, nⱼ)."""
    n, _ = face_normals(vertices)
    return np.arccos(np.clip(-(n @ n.T), -1.0, 1.0))


def normals_gram_det(vertices) -> float:
    """Чотири нормалі в ℝ³ залежні ⇒ det G(n₁, …, n₄) = 0 (теорема 1): зв'язок між шістьма
    двогранними кутами, де G має 1 на діагоналі і −cos φᵢⱼ поза нею."""
    n, _ = face_normals(vertices)
    return float(np.linalg.det(n @ n.T))


# ── Площини, барицентричні координати, скінченні афінні геометрії (Вінберг, гл. 7 §1) ──────────
# Площина P = p₀ + U задається парою (p₀, B), де стовпці B — базис напрямного підпростору U
# (B форми (n, 0) — точка).


def _basis(cols, n: int, tol: float = 1e-9) -> np.ndarray:
    """Ортонормований базис лінійної оболонки стовпців (n × r), r = ранг."""
    m = np.asarray(cols, float).reshape(n, -1)
    if m.shape[1] == 0:
        return np.zeros((n, 0))
    u, s, _vt = np.linalg.svd(m, full_matrices=False)
    return u[:, : int((s > tol * max(1.0, s[0])).sum())]


def _null(m, n: int, tol: float = 1e-9) -> np.ndarray:
    """Базис ядра матриці m (k × n) — стовпці (n × (n − rank))."""
    m = np.asarray(m, float).reshape(-1, n)
    if m.shape[0] == 0:
        return np.eye(n)
    _u, s, vt = np.linalg.svd(m)
    r = int((s > tol * max(1.0, s[0] if len(s) else 0.0)).sum())
    return vt[r:].T


def flat_through(points) -> tuple[np.ndarray, np.ndarray]:
    """Теорема 1: P = p₀ + ⟨p₀p₁, …, p₀pₖ⟩ — найменша площина через точки (aff M)."""
    p = np.asarray(points, float)
    return p[0], _basis((p[1:] - p[0]).T, p.shape[1])


def flat_dim(flat) -> int:
    return int(flat[1].shape[1])


def on_flat(flat, x, tol: float = 1e-8) -> bool:
    """x ∈ p₀ + U ⇔ p₀x ∈ U."""
    p0, b = flat
    b = _basis(b, len(p0))
    d = np.asarray(x, float) - p0
    return bool(np.linalg.norm(d - b @ (b.T @ d)) < tol * max(1.0, np.linalg.norm(d)))


def flat_from_system(a, rhs) -> tuple[np.ndarray, np.ndarray] | None:
    """Множина розв'язків Ax = b (2) — площина p₀ + Ker A (теорема 2.1.3), або None, якщо система
    несумісна."""
    a = np.asarray(a, float)
    rhs = np.asarray(rhs, float)
    n = a.shape[1]
    p0, *_ = np.linalg.lstsq(a, rhs, rcond=None)
    if not np.allclose(a @ p0, rhs, atol=1e-8):
        return None
    return p0, _null(a, n)


def system_from_flat(flat) -> tuple[np.ndarray, np.ndarray]:
    """Теорема 2: рівняння площини. Рядки A — базис анулятора U (теорема 5.3.4), b = A p₀;
    рівнянь рівно n − dim U."""
    p0, b = flat
    n = len(p0)
    a = _null(b.T, n).T if b.shape[1] else np.eye(n)
    return a, a @ p0


def flats_intersect(f1, f2) -> bool:
    """Теорема 3: P₁ ∩ P₂ ≠ ∅ ⇔ p₁p₂ ∈ U₁ + U₂."""
    (p1, b1), (p2, b2) = f1, f2
    n = len(p1)
    return on_flat((np.zeros(n), _basis(np.hstack([b1, b2]), n)), p2 - p1)


def flat_intersection(f1, f2):
    """P₁ ∩ P₂ = p₀ + (U₁ ∩ U₂) або None. p₀ = p₁ + B₁s з p₁ + B₁s = p₂ + B₂t."""
    (p1, b1), (p2, b2) = f1, f2
    if not flats_intersect(f1, f2):
        return None
    m = np.hstack([b1, -b2])
    st, *_ = np.linalg.lstsq(m, p2 - p1, rcond=None)
    p0 = p1 + b1 @ st[: b1.shape[1]]
    n = len(p1)
    # U₁ ∩ U₂ = B₁ · (перші координати ядра [B₁ | −B₂])
    ker = _null(m, m.shape[1]) if m.shape[1] else np.zeros((0, 0))
    common = b1 @ ker[: b1.shape[1]] if ker.size else np.zeros((n, 0))
    return p0, _basis(common, n)


def subspace_sum_dim(b1, b2) -> int:
    n = b1.shape[0]
    return _basis(np.hstack([b1, b2]), n).shape[1]


def relative_position(f1, f2) -> str:
    """'intersect' / 'parallel' (U₁ ⊂ U₂ або U₂ ⊂ U₁, без спільних точок) / 'skew'
    (P₁ ∩ P₂ = ∅, U₁ ∩ U₂ = 0) / 'other' (не перетинаються, але мають спільний напрям)."""
    (_p1, b1), (_p2, b2) = f1, f2
    if flats_intersect(f1, f2):
        return "intersect"
    d1, d2, ds = b1.shape[1], b2.shape[1], subspace_sum_dim(b1, b2)
    if ds == max(d1, d2):
        return "parallel"
    if ds == d1 + d2:
        return "skew"
    return "other"


def dim_aff_union(f1, f2) -> int:
    """Задача 2: dim aff(P₁ ∪ P₂) = dim(U₁ + U₂), якщо P₁ ∩ P₂ ≠ ∅, інакше dim(U₁ + U₂) + 1."""
    (_p1, b1), (_p2, b2) = f1, f2
    return subspace_sum_dim(b1, b2) + (0 if flats_intersect(f1, f2) else 1)


def barycentric_combination(points, weights, origin=None) -> np.ndarray:
    """Σ λᵢpᵢ при Σλᵢ = 1: точка o + Σ λᵢ·opᵢ — не залежить від o."""
    w = np.asarray(weights, float)
    if abs(w.sum() - 1) > 1e-9:
        raise ValueError("барицентрична комбінація вимагає Σλᵢ = 1")
    p = np.asarray(points, float)
    o = np.zeros(p.shape[1]) if origin is None else np.asarray(origin, float)
    return o + (w[:, None] * (p - o)).sum(0)


def centroid(points) -> np.ndarray:
    """center(p₁, …, pₖ) = (1/k)(p₁ + … + pₖ)."""
    return np.asarray(points, float).mean(0)


def affinely_independent(points, tol: float = 1e-9) -> bool:
    """p₀, …, pₖ афінно незалежні ⇔ p₀p₁, …, p₀pₖ лінійно незалежні ⇔ rank [pᵢ | 1] = k + 1."""
    p = np.asarray(points, float)
    aug = np.hstack([p, np.ones((len(p), 1))])
    return int(np.linalg.matrix_rank(aug, tol=tol)) == len(p)


def barycentric_coords(simplex, x) -> np.ndarray:
    """Барицентричні координати (x₀, …, xₙ) точки x відносно p₀, …, pₙ (афінно незалежних,
    n = dim S): p₀x = Σ_{i≥1} xᵢ p₀pᵢ, x₀ = 1 − Σ_{i≥1} xᵢ."""
    s = np.asarray(simplex, float)
    d = (s[1:] - s[0]).T
    rest = np.linalg.solve(d, np.asarray(x, float) - s[0])
    return np.concatenate([[1 - rest.sum()], rest])


def divide(p, q, lam: float, mu: float) -> np.ndarray:
    """Точка, що ділить pq у відношенні λ : μ (від p): r = (μp + λq)/(λ + μ), pr = (λ/μ)·rq."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    return (mu * p + lam * q) / (lam + mu)


def _cross2(a, b) -> float:
    return float(a[0] * b[1] - a[1] * b[0])


def _line_meet(a, b, c, d):
    """Точка перетину прямих ab і cd на площині (None, якщо паралельні)."""
    m = np.column_stack([b - a, c - d])
    if abs(np.linalg.det(m)) < 1e-12:
        return None
    s, _t = np.linalg.solve(m, c - a)
    return a + s * (b - a)


def ceva_points(p, q, r, lam: float, mu: float, nu: float):
    """u ∈ qr, v ∈ rp, w ∈ pq ділять сторони у відношеннях λ:1, μ:1, ν:1 (приклад 1)."""
    p, q, r = (np.asarray(t, float) for t in (p, q, r))
    return divide(q, r, lam, 1), divide(r, p, mu, 1), divide(p, q, nu, 1)


def cevians_concurrent(p, q, r, lam, mu, nu, tol: float = 1e-9) -> bool:
    """Теорема Чеви: pu, qv, rw перетинаються в одній точці ⇔ λμν = 1."""
    p, q, r = (np.asarray(t, float) for t in (p, q, r))
    u, v, w = ceva_points(p, q, r, lam, mu, nu)
    x = _line_meet(p, u, q, v)
    if x is None:
        return False
    return abs(_cross2(w - r, x - r)) < tol * max(
        1.0, np.linalg.norm(w - r) * np.linalg.norm(x - r)
    )


def menelaus_collinear(p, q, r, lam, mu, nu, tol: float = 1e-9) -> bool:
    """Теорема Менелая (задача 6): u, v, w на одній прямій ⇔ λμν = −1 (знакові відношення)."""
    u, v, w = ceva_points(p, q, r, lam, mu, nu)
    return abs(_cross2(v - u, w - u)) < tol * max(
        1.0, np.linalg.norm(v - u) * np.linalg.norm(w - u)
    )


# скінченні афінні простори 𝔽_q^n (q просте): теорема 4 і зауваження 1


def fq_points(q: int, n: int) -> list[tuple[int, ...]]:
    from itertools import product

    return list(product(range(q), repeat=n))


def fq_line(p, u, q: int) -> frozenset:
    """Пряма p + 𝔽_q·u."""
    return frozenset(tuple((a + t * b) % q for a, b in zip(p, u, strict=True)) for t in range(q))


def fq_span(vectors, q: int, n: int) -> frozenset:
    """Лінійна оболонка векторів над 𝔽_q (перебором)."""
    span = {tuple([0] * n)}
    for v in vectors:
        span = {
            tuple((a + t * b) % q for a, b in zip(s, v, strict=True))
            for s in span
            for t in range(q)
        }
    return frozenset(span)


def fq_flats(q: int, n: int) -> set[frozenset]:
    """Усі площини p₀ + U в 𝔽_q^n (перебір підпросторів як оболонок наборів векторів)."""
    from itertools import combinations

    pts = fq_points(q, n)
    subspaces = {frozenset({tuple([0] * n)})}
    for k in range(1, n + 1):
        for vs in combinations(pts[1:], k):
            subspaces.add(fq_span(vs, q, n))
    return {
        frozenset(tuple((a + b) % q for a, b in zip(p, u, strict=True)) for u in sub)
        for sub in subspaces
        for p in pts
    }


def is_line_closed(subset, q: int) -> bool:
    """Умова теореми 4: разом з будь-якими двома різними точками містить пряму через них."""
    s = set(subset)
    for p in s:
        for r in s:
            if p != r:
                u = tuple((b - a) % q for a, b in zip(p, r, strict=True))
                if not fq_line(p, u, q) <= s:
                    return False
    return True


def gaussian_binomial(n: int, k: int, q: int) -> int:
    """[n k]_q — кількість k-вимірних підпросторів у 𝔽_q^n."""
    num = den = 1
    for i in range(k):
        num *= q ** (n - i) - 1
        den *= q ** (i + 1) - 1
    return num // den


def count_k_flats(n: int, k: int, q: int) -> int:
    """Кількість k-вимірних площин в 𝔽_q^n: q^(n−k)·[n k]_q (кожен U має q^(n−k) зсувів)."""
    return q ** (n - k) * gaussian_binomial(n, k, q)


def is_set_triple(a, b, c) -> bool:
    """Гра SET: три карти з 𝔽₃⁴ утворюють «сет» ⇔ a + b + c = 0 по кожній ознаці ⇔ вони на прямій
    (над 𝔽₃ c = −a − b — третя точка прямої ab, бо 2 = −1)."""
    return all((x + y + z) % 3 == 0 for x, y, z in zip(a, b, c, strict=True))


# ── Афінні відображення, гомотетії, просте відношення (Вінберг, гл. 7 §2) ─────────────────────


def affine_from_points_map(f, n: int, origin=None) -> tuple[np.ndarray, np.ndarray]:
    """Диференціал φ = df і зсув b = f(o) для f: ℝⁿ → ℝᵐ, заданої як функція (формули (5)–(6)):
    φ(eⱼ) = f(o + eⱼ) − f(o). Перевірки афінності не робить — див. `is_affine`."""
    o = np.zeros(n) if origin is None else np.asarray(origin, dtype=float)
    b = np.asarray(f(o), dtype=float)
    cols = [np.asarray(f(o + e), dtype=float) - b for e in np.eye(n)]
    return np.column_stack(cols), b


def shift_origin(lin, b, a) -> np.ndarray:
    """Задача 1, (14): при переході до початку o′ = o + a зсув b стає b′ = b + φ(a) − a."""
    lin = np.asarray(lin, dtype=float)
    return (
        np.asarray(b, dtype=float) + lin @ np.asarray(a, dtype=float) - np.asarray(a, dtype=float)
    )


def homothety(center, lam: float) -> np.ndarray:
    """Гомотетія f(o + x) = o + λx як однорідна матриця."""
    c = np.asarray(center, dtype=float)
    n = len(c)
    return affine_hom(lam * np.eye(n), (1 - lam) * c)


def fixed_point(m, tol: float = 1e-12) -> np.ndarray | None:
    """Нерухома точка афінного перетворення: розв'язок (E − φ)x = b; None, якщо E − φ вироджене."""
    lin, b = affine_split(m)
    a = np.eye(len(b)) - lin
    if abs(np.linalg.det(a)) < tol:
        return None
    return np.linalg.solve(a, b)


def classify_scalar(m, tol: float = 1e-9) -> tuple[str, np.ndarray | float, np.ndarray | None]:
    """Приклад 2: df = λE. λ ≠ 1 → ('homothety', λ, центр); λ = 1 → ('translation', 1, вектор);
    інакше ('other', ...)."""
    lin, b = affine_split(m)
    lam = lin[0, 0]
    if not np.allclose(lin, lam * np.eye(len(b)), atol=tol):
        return "other", np.nan, None
    if abs(lam - 1) < tol:
        return "translation", 1.0, b
    return "homothety", float(lam), fixed_point(m)


def simple_ratio(p1, p2, p3):
    """Просте відношення (p₁, p₂, p₃) = c: p₁p₃ = c·p₃p₂; ∞ при p₁ ≠ p₂ = p₃; None при p₁ = p₂ = p₃.
    Числа (int, Fraction, float) — точки прямої; масиви — колінеарні точки простору."""
    if np.ndim(p1) == 0:
        if p2 == p3:
            return None if p1 == p2 else np.inf
        return (p3 - p1) / (p2 - p3)
    a, b, c = (np.asarray(x, dtype=float) for x in (p1, p2, p3))
    if np.allclose(b, c):
        return None if np.allclose(a, b) else np.inf
    return division_ratio(a, b, c)


def ratio_orbit(c, p: int | None = None) -> set:
    """Задача 5: значення простого відношення при всіх 6 перестановках трьох різних точок
    (p₁, p₂, p₃) = c: {c, 1/c, −(1+c), −1/(1+c), −(1+c)/c, −c/(1+c)}. Над 𝔽_p — p простий."""
    if p is None:
        c = Fraction(c) if not isinstance(c, complex) else c
        vals = [c, 1 / c, -(1 + c), -1 / (1 + c), -(1 + c) / c, -c / (1 + c)]
        if isinstance(c, complex):
            return {complex(round(v.real, 12), round(v.imag, 12)) for v in vals}
        return set(vals)

    def inv(x):
        return pow(x % p, p - 2, p)

    c %= p
    vals = [c, inv(c), -(1 + c), -inv(1 + c), -(1 + c) * inv(c), -c * inv(1 + c)]
    return {v % p for v in vals}


def ratio_by_permutation(c: float) -> dict:
    """Ті самі шість значень, але чесно: точки 0, 1, t = c/(1 + c) на прямій і всі перестановки."""
    import itertools

    pts = (0.0, 1.0, c / (1 + c))
    return {
        perm: simple_ratio(*(pts[i] for i in perm)) for perm in itertools.permutations(range(3))
    }


def triangle_from_ratios(u, v, w, lam: float, mu: float, nu: float):
    """Задача 6: трикутник pqr за точками u ∈ qr, v ∈ rp, w ∈ pq, що ділять сторони у відношеннях
    λ:1, μ:1, ν:1 (тобто (q, r, u) = λ, (r, p, v) = μ, (p, q, w) = ν). Гомотетії H_u = (u, −λ): r ↦ q,
    H_v = (v, −μ): p ↦ r, H_w = (w, −ν): q ↦ p, тож q — нерухома точка H_u H_v H_w (коефіцієнт
    −λμν). Розв'язок єдиний при λμν ≠ −1; інакше (Менелай) — None."""
    h = homothety(u, -lam) @ homothety(v, -mu) @ homothety(w, -nu)
    q = fixed_point(h)
    if q is None:
        return None
    p = apply_hom(homothety(w, -nu), q[None])[0]
    r = apply_hom(homothety(v, -mu), p[None])[0]
    return p, q, r


def _adapted_frame(f1, f2, n: int, tol: float = 1e-9):
    """Початок і базис ℝⁿ, пристосовані до пари площин (P₁, P₂) (задача 4): o ∈ P₁ ∩ P₂ (або o ∈ P₁ і
    додатковий вектор p₁p₂); базис — W = U₁ ∩ U₂, доповнення до U₁, до U₂, [p₁p₂], решта ℝⁿ."""
    (p1, u1), (p2, u2) = f1, f2
    b1, b2 = _basis(u1, n), _basis(u2, n)
    w = _null(np.hstack([b1, -b2]), b1.shape[1] + b2.shape[1])
    w_vecs = b1 @ w[: b1.shape[1]] if w.size else np.zeros((n, 0))
    w_vecs = _basis(w_vecs, n)

    def extend(base, extra):
        cur = base
        for v in extra.T:
            cand = np.column_stack([cur, v])
            if np.linalg.matrix_rank(cand, tol=tol) > cur.shape[1]:
                cur = cand
        return cur

    a1 = extend(w_vecs, b1)
    a12 = extend(a1, b2)
    meet = flat_intersection(f1, f2)
    if meet is not None:
        o = meet[0]
        frame = a12
    else:
        o = np.asarray(p1, dtype=float)
        frame = np.column_stack([a12, np.asarray(p2, float) - np.asarray(p1, float)])
    full = extend(frame, np.eye(n))
    return o, full, (w_vecs.shape[1], a1.shape[1], a12.shape[1], frame.shape[1])


def map_plane_pair(f1, f2, g1, g2, n: int):
    """Задача 4: f ∈ GA(ℝⁿ) з f(P₁) = P₁′, f(P₂) = P₂′, якщо dim Pᵢ = dim Pᵢ′, dim U₁ ∩ U₂ =
    dim U₁′ ∩ U₂′ і перетини одночасно порожні чи ні; інакше None. Повертає однорідну матрицю."""
    o, e, sig = _adapted_frame(f1, f2, n)
    o2, e2, sig2 = _adapted_frame(g1, g2, n)
    if sig != sig2 or flat_dim(f1) != flat_dim(g1) or flat_dim(f2) != flat_dim(g2):
        return None
    if (flat_intersection(f1, f2) is None) != (flat_intersection(g1, g2) is None):
        return None
    # P₁ = o + ⟨W, доповнення до U₁⟩, P₂ = o (+ p₁p₂) + ⟨W, доповнення до U₂⟩ — рамки узгоджені
    lin = e2 @ np.linalg.inv(e)
    return affine_hom(lin, o2 - lin @ o)


def maps_flat_onto(m, f, g, tol: float = 1e-8) -> bool:
    """f(P) = P′: образ точки P лежить на P′, а df(U) = U′ (рівні ранги U′, df(U) і U′ + df(U))."""
    lin, b = affine_split(m)
    p, u = f
    _q, w = g
    img_u = lin @ np.asarray(u, float).reshape(len(b), -1)
    w = np.asarray(w, float).reshape(len(b), -1)
    r = np.linalg.matrix_rank
    same = r(img_u, tol=tol) == r(w, tol=tol) == r(np.hstack([w, img_u]), tol=tol)
    return bool(same and on_flat(g, np.asarray(p, float) @ lin.T + b, tol))


def mean_shift_equivariance(points, m) -> float:
    """Пропозиція 3 у статистиці: центр мас афінно еквіваріантний, ‖f(x̄) − mean f(xᵢ)‖."""
    pts = np.asarray(points, dtype=float)
    return float(
        np.linalg.norm(apply_hom(m, pts.mean(axis=0)[None])[0] - apply_hom(m, pts).mean(axis=0))
    )


def median_equivariance_defect(points, m) -> float:
    """Покоординатна медіана НЕ афінно еквіваріантна (лише щодо зсувів і діагональних розтягів)."""
    pts = np.asarray(points, dtype=float)
    return float(
        np.linalg.norm(
            apply_hom(m, np.median(pts, axis=0)[None])[0] - np.median(apply_hom(m, pts), axis=0)
        )
    )


def central_symmetry(center) -> np.ndarray:
    """Центральна симетрія — гомотетія з коефіцієнтом −1."""
    return homothety(center, -1.0)


def element_integral_linear(vertices, coeffs) -> float:
    """∫_T (c·x + c₀) dA по трикутнику T через афінну заміну з еталонного трикутника: якобіан
    сталий (|det df| = 2·площа), а середнє афінно-лінійної функції — її значення в центрі мас."""
    v = np.asarray(vertices, dtype=float)
    area = abs(signed_area(*v))
    c = np.asarray(coeffs, dtype=float)
    return float(area * (c[:-1] @ v.mean(axis=0) + c[-1]))


def newton_path(grad, hess, x0, steps: int) -> np.ndarray:
    """Метод Ньютона x ↦ x − H(x)⁻¹∇f(x) — афінно інваріантний."""
    xs = [np.asarray(x0, dtype=float)]
    for _ in range(steps):
        x = xs[-1]
        xs.append(x - np.linalg.solve(hess(x), grad(x)))
    return np.array(xs)


def gd_path(grad, x0, lr: float, steps: int) -> np.ndarray:
    """Градієнтний спуск x ↦ x − η∇f(x) — інваріантний лише щодо рухів (ортогональних замін)."""
    xs = [np.asarray(x0, dtype=float)]
    for _ in range(steps):
        xs.append(xs[-1] - lr * grad(xs[-1]))
    return np.array(xs)
