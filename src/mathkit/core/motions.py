"""Рухи евклідового афінного простору (Вінберг, гл. 7 §4, с. 302–309).

Рух — афінне перетворення f(x) = A x + t з ортогональним A. Тут: відстань від точки до площини
й між площинами (задача 1), відбиття відносно гіперплощини (приклад 1), розклад руху на відбиття
(задача 2), вісь руху (теорема 1) і найменше зміщення (задача 3), класифікація рухів прямої,
площини й простору, повороти площини і їх композиція (приклад 2, пропозиція 1, задача 4),
група симетрій многогранника і прапори (означення 3), класифікація елементів групи куба
(задача 5), псевдоевклідова площина: O₁,₁ (задача 6) і «третя ознака» (задача 7).
"""

from __future__ import annotations

import itertools
from collections.abc import Sequence

import numpy as np
from scipy.spatial import ConvexHull

TOL = 1e-9


# ── відстані ─────────────────────────────────────────────────────────────────────────────


def _orth(x: np.ndarray, basis: np.ndarray | None) -> np.ndarray:
    """ort_U x — ортогональна складова x щодо U = ⟨стовпці basis⟩."""
    x = np.asarray(x, dtype=float)
    if basis is None or np.size(basis) == 0:
        return x
    b = np.atleast_2d(np.asarray(basis, dtype=float))
    if b.shape[0] != x.size:
        b = b.T
    # базис може бути лінійно залежним (U₁ + U₂) — ортонормуємо через SVD
    u, s, _ = np.linalg.svd(b, full_matrices=False)
    q = u[:, s > TOL * max(1.0, s.max(initial=0.0))]
    return x - q @ (q.T @ x)


def distance_to_plane(p, p0, basis) -> float:
    """ρ(p, P) = |ort_U (p − p₀)| для площини P = p₀ + U (теорема 5.5.2)."""
    return float(np.linalg.norm(_orth(np.asarray(p, float) - np.asarray(p0, float), basis)))


def foot_of_perpendicular(p, p0, basis) -> np.ndarray:
    """Основа перпендикуляра q = p₀ + y, де p − p₀ = y + z, y ∈ U, z ∈ U^⊥."""
    x = np.asarray(p, float) - np.asarray(p0, float)
    return np.asarray(p0, float) + (x - _orth(x, basis))


def distance_between_planes(p1, basis1, p2, basis2) -> float:
    """Задача 1: ρ(P₁, P₂) = |ort_{U₁+U₂} (p₂ − p₁)|."""
    b1 = np.atleast_2d(np.asarray(basis1, float)).reshape(len(p1), -1)
    b2 = np.atleast_2d(np.asarray(basis2, float)).reshape(len(p1), -1)
    return distance_to_plane(p2, p1, np.hstack([b1, b2]))


# ── рухи ────────────────────────────────────────────────────────────────────────────────


def is_orthogonal(a, tol: float = 1e-8) -> bool:
    a = np.asarray(a, float)
    return bool(np.allclose(a.T @ a, np.eye(a.shape[0]), atol=tol))


def apply(a, t, x) -> np.ndarray:
    """f(x) = A x + t (x — точка або масив точок у рядках)."""
    x = np.asarray(x, float)
    return x @ np.asarray(a, float).T + np.asarray(t, float)


def compose(f, g) -> tuple[np.ndarray, np.ndarray]:
    """(f ∘ g)(x) = A_f (A_g x + t_g) + t_f."""
    (af, tf), (ag, tg) = f, g
    return np.asarray(af) @ np.asarray(ag), np.asarray(af) @ np.asarray(tg) + np.asarray(tf)


def reflection(e, c: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
    """Приклад 1: відбиття r_H відносно H = {x : (e, x) = c}: p = q + λe ↦ q − λe."""
    e = np.asarray(e, float)
    e = e / np.linalg.norm(e)
    a = np.eye(e.size) - 2 * np.outer(e, e)
    return a, 2 * c * e


def bisector(p, q) -> tuple[np.ndarray, float]:
    """Гіперплощина серединних перпендикулярів до pq: (e, x) = c, e = (q − p)/|q − p|."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    e = (q - p) / np.linalg.norm(q - p)
    return e, float(e @ (p + q) / 2)


def as_reflections(a, t, tol: float = 1e-9) -> list[tuple[np.ndarray, float]]:
    """Задача 2: рух — добуток не більш ніж n + 1 відбиттів. Повертає дзеркала (e, c) так, що
    f = r₁ ∘ r₂ ∘ … ∘ r_k. Алгоритм: g = f; для точок 0, e₁, …, eₙ по черзі, якщо g(pᵢ) ≠ pᵢ,
    g ← r ∘ g, де r — відбиття в серединному перпендикулярі; r фіксує p₀, …, p_{i−1}."""
    a, t = np.asarray(a, float), np.asarray(t, float)
    n = a.shape[0]
    pts = [np.zeros(n), *np.eye(n)]
    g = (a, t)
    mirrors: list[tuple[np.ndarray, float]] = []
    for p in pts:
        gp = apply(*g, p)
        if np.linalg.norm(gp - p) > tol:
            e, c = bisector(gp, p)
            g = compose(reflection(e, c), g)
            mirrors.append((e, c))
    # r_k ∘ … ∘ r_1 ∘ f = id ⇒ f = r_1 ∘ … ∘ r_k
    return mirrors


def product_of_reflections(mirrors, n: int) -> tuple[np.ndarray, np.ndarray]:
    f = (np.eye(n), np.zeros(n))
    for e, c in mirrors:
        f = compose(f, reflection(e, c))
    return f


def fixed_subspace(a, tol: float = 1e-8) -> np.ndarray:
    """U = ker(A − E) — стовпці ортонормованого базису."""
    a = np.asarray(a, float)
    _, s, vt = np.linalg.svd(a - np.eye(a.shape[0]))
    return vt[s < tol].T


def motion_axis(a, t) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Теорема 1: вісь P = p + U руху f(x) = A x + t і вектор b ∈ U з f|_P = зсув на b.
    q = 0, a = f(q) − q = t = b + d (b ∈ U, d ∈ U^⊥), (A − E)c = d з c ∈ U^⊥, p = q − c."""
    a, t = np.asarray(a, float), np.asarray(t, float)
    n = a.shape[0]
    u = fixed_subspace(a)
    b = u @ (u.T @ t) if u.size else np.zeros(n)
    d = t - b
    # розв'язок (A − E)c = d на U^⊥: найменша норма розв'язку лежить в im(A−E)^T = U^⊥
    c = np.linalg.lstsq(a - np.eye(n), d, rcond=None)[0]
    c = c - (u @ (u.T @ c) if u.size else 0)
    p = -c
    return p, u, b


def min_displacement(a, t, rng: np.random.Generator, trials: int = 2000) -> tuple[float, float]:
    """Задача 3: min |f(x) − x| = |b| досягається на осі. Повертає (|b|, мінімум по випадкових
    точках і точках осі)."""
    p, _u, b = motion_axis(a, t)
    n = len(p)
    xs = rng.normal(scale=3.0, size=(trials, n))
    disp = np.linalg.norm(apply(a, t, xs) - xs, axis=1)
    return float(np.linalg.norm(b)), float(disp.min())


def classify(a, t) -> str:
    """Тип руху прямої, площини чи простору за віссю (с. 305–306)."""
    a, t = np.asarray(a, float), np.asarray(t, float)
    n = a.shape[0]
    _, u, b = motion_axis(a, t)
    k = u.shape[1] if u.size else 0
    moving = np.linalg.norm(b) > 1e-9
    proper = np.linalg.det(a) > 0
    if k == n:
        return "translation" if moving else "identity"
    if n == 1:
        return "point reflection"
    if n == 2:
        if k == 1:
            return "glide reflection" if moving else "reflection"
        return "rotation"
    if n == 3:
        if k == 2:
            return "glide reflection" if moving else "reflection"
        if k == 1:
            return "screw motion" if moving else "rotation"
        return "rotoreflection"
    return ("proper" if proper else "improper") + f" motion, dim axis {k}"


# ── повороти площини ─────────────────────────────────────────────────────────────────────


def rot2(angle: float) -> np.ndarray:
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, -s], [s, c]])


def rotation_about(p, angle: float) -> tuple[np.ndarray, np.ndarray]:
    """s_{p,α}: x ↦ p + R_α (x − p)."""
    p = np.asarray(p, float)
    r = rot2(angle)
    return r, p - r @ p


def rotation_center(a, t) -> np.ndarray:
    """Нерухома точка повороту (A ≠ E): (E − A) c = t."""
    return np.linalg.solve(np.eye(2) - np.asarray(a, float), np.asarray(t, float))


def composition_center(p, alpha: float, q, beta: float) -> np.ndarray:
    """Задача 4: центр r повороту s_{p,α} s_{q,β} (α + β ∉ 2πℤ) побудовою. Поворот на θ — добуток
    двох відбиттів у прямих під кутом θ/2. Нехай n = pq; тоді s_{q,β} = r_n r_{L₁}, де L₁ — пряма
    через q, повернута від n на −β/2, і s_{p,α} = r_{L₂} r_n, L₂ — через p, повернута на +α/2.
    Отже, s_{p,α} s_{q,β} = r_{L₂} r_{L₁}, і r = L₁ ∩ L₂ (пропозиція 1)."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    u = rot2(alpha / 2) @ d  # напрям L₂ (через p)
    v = rot2(-beta / 2) @ d  # напрям L₁ (через q)
    s = np.linalg.solve(np.column_stack([u, -v]), q - p)
    return p + s[0] * u


def triangle_angles(p, q, r) -> tuple[float, float, float]:
    def ang(x, y, z):
        u, v = np.asarray(y, float) - x, np.asarray(z, float) - x
        return float(np.arccos(np.clip(u @ v / np.linalg.norm(u) / np.linalg.norm(v), -1, 1)))

    p, q, r = (np.asarray(x, float) for x in (p, q, r))
    return ang(p, q, r), ang(q, r, p), ang(r, p, q)


def proposition1_product(p, q, r) -> tuple[np.ndarray, np.ndarray]:
    """Пропозиція 1: s_{p,2α} s_{q,2β} s_{r,2γ} для трикутника pqr з кутами α, β, γ. Повороти
    додатні (проти годинникової стрілки), якщо обхід p → q → r теж проти годинникової, інакше
    кути беруться з мінусом: s_{p,2α} = r_m r_n — поворот на подвоєний кут від n = pq до m = pr."""
    p, q, r = (np.asarray(x, float) for x in (p, q, r))
    al, be, ga = triangle_angles(p, q, r)
    u, v = q - p, r - p
    orient = np.sign(u[0] * v[1] - u[1] * v[0])  # +1 — проти годинникової
    sgn = orient
    f = rotation_about(p, sgn * 2 * al)
    f = compose(f, rotation_about(q, sgn * 2 * be))
    return compose(f, rotation_about(r, sgn * 2 * ga))


# ── групи симетрій многогранників ────────────────────────────────────────────────────────


def platonic(name: str) -> np.ndarray:
    """Вершини правильних многогранників з центром у 0."""
    phi = (1 + 5**0.5) / 2
    if name == "tetrahedron":
        return np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
    if name == "cube":
        return np.array(list(itertools.product([-1, 1], repeat=3)), float)
    if name == "octahedron":
        return np.vstack([np.eye(3), -np.eye(3)])
    if name == "icosahedron":
        pts = []
        for s1, s2 in itertools.product([-1, 1], repeat=2):
            pts += [(0, s1, s2 * phi), (s1, s2 * phi, 0), (s2 * phi, 0, s1)]
        return np.array(pts, float)
    if name == "dodecahedron":
        pts = [list(v) for v in itertools.product([-1, 1], repeat=3)]
        for s1, s2 in itertools.product([-1, 1], repeat=2):
            pts += [(0, s1 / phi, s2 * phi), (s1 / phi, s2 * phi, 0), (s2 * phi, 0, s1 / phi)]
        return np.array(pts, float)
    raise ValueError(name)


def _vertex_index(points: np.ndarray, tol: float = 1e-6) -> dict:
    return {tuple(np.round(v / tol).astype(np.int64)): i for i, v in enumerate(points)}


def symmetry_group(vertices, tol: float = 1e-6) -> list[np.ndarray]:
    """Sym M для опуклого многогранника з вершинами vertices: усі ортогональні A (центр ваги в 0)
    з A·{вершини} = {вершини}. Рух визначається образами трьох незалежних вершин."""
    v = np.asarray(vertices, float)
    v = v - v.mean(axis=0)
    n = v.shape[1]
    base_idx: list[int] = []
    for i in range(len(v)):
        if np.linalg.matrix_rank(v[[*base_idx, i]], tol=1e-8) == len(base_idx) + 1:
            base_idx.append(i)
        if len(base_idx) == n:
            break
    base = v[base_idx]
    gram = base @ base.T
    keyset = {tuple(np.round(x / tol).astype(np.int64)) for x in v}
    group = []
    for img in itertools.permutations(range(len(v)), n):
        w = v[list(img)]
        if not np.allclose(w @ w.T, gram, atol=1e-6):
            continue
        a = np.linalg.solve(base, w).T  # A base_i = w_i
        if not is_orthogonal(a, 1e-6):
            continue
        moved = v @ a.T
        if {tuple(np.round(x / tol).astype(np.int64)) for x in moved} == keyset:
            group.append(a)
    return group


def faces_3d(vertices, tol: float = 1e-7) -> list[frozenset[int]]:
    """Грані (двовимірні) опуклого многогранника в ℝ³: злиття компланарних трикутників оболонки."""
    v = np.asarray(vertices, float)
    hull = ConvexHull(v)
    faces: dict[tuple, set[int]] = {}
    for eq, simplex in zip(hull.equations, hull.simplices, strict=True):
        key = tuple(np.round(eq / tol).astype(np.int64))
        faces.setdefault(key, set()).update(int(i) for i in simplex)
    return [frozenset(f) for f in faces.values()]


def flags_3d(vertices) -> int:
    """Кількість прапорів {F₀ ⊂ F₁ ⊂ F₂}: Σ_граней (число ребер грані)·2."""
    total = 0
    for face in faces_3d(vertices):
        total += 2 * len(face)  # у многокутника ребер стільки ж, скільки вершин
    return total


def rotation_axis_angle(a) -> tuple[str, float]:
    """Тип ортогонального оператора ℝ³: ('rotation', кут) для det = 1, ('rotoreflection', кут)
    для det = −1 (кут повороту в композиції з відбиттям; π — центральна симетрія, 0 —
    відбиття)."""
    a = np.asarray(a, float)
    det = np.linalg.det(a)
    m = a if det > 0 else -a
    cos = np.clip((np.trace(m) - 1) / 2, -1, 1)
    ang = float(np.arccos(cos))
    if det > 0:
        return "rotation", ang
    # −A — поворот на θ; A = −R_θ = R_{θ+π}·(відбиття) ⇒ кут дзеркального повороту π − θ
    return "rotoreflection", float(np.pi - ang)


def cube_class_counts() -> dict[tuple[str, int], int]:
    """Задача 5: класи елементів Sym(куб) за (тип, кут у градусах)."""
    counts: dict[tuple[str, int], int] = {}
    for a in symmetry_group(platonic("cube")):
        kind, ang = rotation_axis_angle(a)
        key = (kind, round(np.degrees(ang)))
        counts[key] = counts.get(key, 0) + 1
    return counts


# ── псевдоевклідова площина ──────────────────────────────────────────────────────────────


def o11(t: float, swap: bool = False) -> np.ndarray:
    """Задача 6: у координатах, де q(x) = x₁x₂, O₁,₁ = {diag(t, 1/t)} ∪ {[[0, t], [1/t, 0]]},
    t ≠ 0 (чотири компоненти за знаками t і swap)."""
    if swap:
        return np.array([[0.0, t], [1.0 / t, 0.0]])
    return np.array([[t, 0.0], [0.0, 1.0 / t]])


def preserves_form(a, g, tol: float = 1e-8) -> bool:
    a, g = np.asarray(a, float), np.asarray(g, float)
    return bool(np.allclose(a.T @ g @ a, g, atol=tol))


G_NULL = np.array([[0.0, 0.5], [0.5, 0.0]])  # q(x) = x₁x₂
G_11 = np.diag([1.0, -1.0])  # q(x) = x₁² − x₂²


def o11_decompose(a, g=G_NULL, tol: float = 1e-8) -> tuple[float, bool]:
    """Зворотне до o11: для A ∈ O(V, q), q = x₁x₂, повертає (t, swap)."""
    a = np.asarray(a, float)
    if not preserves_form(a, g, tol):
        raise ValueError("not in O_{1,1}")
    if abs(a[0, 1]) < tol and abs(a[1, 0]) < tol:
        return float(a[0, 0]), False
    return float(a[0, 1]), True


def sss_motion(tri1: Sequence, tri2: Sequence, g) -> tuple[np.ndarray, np.ndarray]:
    """Задача 7 («третя ознака» на псевдоевклідовій площині): якщо q(сторін) збігаються і
    трикутник невироджений, то рух f з f(трикутник₁) = трикутник₂: лінійна частина переводить
    x = b − a, y = c − a в x′, y′ (матриці Грама рівні за поляризацією)."""
    a1, b1, c1 = (np.asarray(p, float) for p in tri1)
    a2, b2, c2 = (np.asarray(p, float) for p in tri2)
    x1 = np.column_stack([b1 - a1, c1 - a1])
    x2 = np.column_stack([b2 - a2, c2 - a2])
    lin = x2 @ np.linalg.inv(x1)
    return lin, a2 - lin @ a1


def q_sides(tri, g) -> tuple[float, float, float]:
    a, b, c = (np.asarray(p, float) for p in tri)
    g = np.asarray(g, float)

    def q(v):
        return float(v @ g @ v)

    return q(b - a), q(c - b), q(a - c)
