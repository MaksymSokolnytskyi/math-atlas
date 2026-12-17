"""Афінні й евклідові (ермітові) простори: барицентри, афінні відображення, гіперплощини,
Грам — Шмідт, Ріс, псевдоевклідові форми й закон інерції (Шварц, гл. III §1);
афінна група GAₙ, групи Галілея й Лоренца (Вінберг, гл. 4 §2); евклідів простір — Коші — Буняковський,
матриця Грама, проєкції, відстань до підпростору, об'єми паралелепіпедів, QR (Вінберг, гл. 5 §5)."""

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
