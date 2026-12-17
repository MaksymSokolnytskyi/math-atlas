"""Опуклі множини й многогранники (Вінберг, гл. 7 §3): опуклі комбінації й оболонки, внутрішні
точки, опорні й відокремлювальні гіперплощини, крайні точки, H- і V-подання (Мінковський — Вейль),
грані, f-вектори (Ейлер, Штейніц), циклічні многогранники Гейла, лінійне програмування (теорема 6,
задачі про виробництво й перевезення, симплекс-метод)."""

from __future__ import annotations

import itertools
from math import comb

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull

TOL = 1e-9


# ── Опуклі комбінації й оболонки ────────────────────────────────────────────────────────


def convex_weights(points, x) -> np.ndarray | None:
    """Ваги λ ≥ 0, Σλ = 1 з Σλᵢpᵢ = x (LP), або None, якщо x ∉ conv{pᵢ}."""
    p = np.asarray(points, dtype=float)
    k = len(p)
    a_eq = np.vstack([p.T, np.ones(k)])
    b_eq = np.append(np.asarray(x, dtype=float), 1.0)
    res = linprog(np.zeros(k), A_eq=a_eq, b_eq=b_eq, bounds=[(0, None)] * k, method="highs")
    return res.x if res.status == 0 else None


def in_hull(points, x) -> bool:
    return convex_weights(points, x) is not None


def reduce_combination(points, weights) -> tuple[np.ndarray, np.ndarray]:
    """Крок доведення пропозиції 1: p = (1 − λₖ)p′ + λₖpₖ, p′ = Σ_{i<k} λᵢ/(1 − λₖ) pᵢ.
    Повертає (p′, λₖ) — опукла комбінація з меншим числом точок і коефіцієнт останньої."""
    p = np.asarray(points, dtype=float)
    w = np.asarray(weights, dtype=float)
    lk = w[-1]
    return (w[:-1] / (1 - lk)) @ p[:-1], lk


def caratheodory(points, x) -> tuple[np.ndarray, np.ndarray]:
    """Теорема Каратеодорі (вправа): x ∈ conv M у ℝⁿ — опукла комбінація ≤ n + 1 точок M.
    Повертає (індекси, ваги)."""
    p = np.asarray(points, dtype=float)
    w = convex_weights(p, x)
    if w is None:
        raise ValueError("точка поза оболонкою")
    idx = np.flatnonzero(w > TOL)
    w = w[idx]
    n = p.shape[1]
    while len(idx) > n + 1:
        # афінна залежність Σμᵢpᵢ = 0, Σμᵢ = 0, μ ≠ 0: ядро матриці [[pᵢ − p₀]]
        a = np.vstack([p[idx].T, np.ones(len(idx))])
        mu = np.linalg.svd(a)[2][-1]
        if mu.max() <= TOL:
            mu = -mu
        pos = mu > TOL
        t = np.min(w[pos] / mu[pos])
        w = w - t * mu
        keep = w > TOL
        idx, w = idx[keep], w[keep]
    return idx, w / w.sum()


def hull_vertices(points) -> np.ndarray:
    """Вершини (крайні точки) conv{pᵢ} у ℝⁿ, n ≥ 2, повнорозмірний випадок."""
    p = np.asarray(points, dtype=float)
    return p[ConvexHull(p).vertices]


def is_extreme(points, i: int) -> bool:
    """pᵢ — крайня точка conv{pⱼ} ⇔ pᵢ ∉ conv{pⱼ : j ≠ i} (пропозиція 6 і задача 4)."""
    p = np.asarray(points, dtype=float)
    others = np.delete(p, i, axis=0)
    return not in_hull(others, p[i])


# ── Внутрішні точки, опорні й відокремлювальні гіперплощини ─────────────────────────────


def h_rep_from_hull(points) -> tuple[np.ndarray, np.ndarray]:
    """H-подання повнорозмірного conv{pᵢ}: {x : Ax ≤ b} (рядки — опорні півпростори граней)."""
    eq = ConvexHull(np.asarray(points, dtype=float)).equations  # n·x + c ≤ 0
    a, b = eq[:, :-1], -eq[:, -1]
    # прибрати дублікати (симплексні трикутники однієї грані)
    keys = np.round(np.hstack([a, b[:, None]]), 9)
    _, uniq = np.unique(keys, axis=0, return_index=True)
    return a[np.sort(uniq)], b[np.sort(uniq)]


def is_interior(a, b, x, tol: float = 1e-9) -> bool:
    """x — внутрішня точка {Ax ≤ b} (повнорозмірний многогранник) ⇔ усі нерівності строгі."""
    return bool(np.all(np.asarray(a) @ np.asarray(x, float) < np.asarray(b) - tol))


def segment_interior_point(p, q, lam: float, r_ball: float) -> float:
    """Пропозиція 4 (рис. 4): якщо куля B(p, ρ) ⊂ M, то куля навколо r = λp + (1 − λ)q радіуса λρ
    теж у M (гомотетія з центром q і коефіцієнтом λ). Повертає радіус λρ."""
    return lam * r_ball


def supporting_hyperplanes_at(a, b, x, tol: float = 1e-9) -> np.ndarray:
    """Номери граней {Ax ≤ b}, активних у граничній точці x: кожна дає опорну гіперплощину
    (теорема 1); їх кілька — у вершині/ребрі (рис. 7), одна — у внутрішній точці грані."""
    return np.flatnonzero(np.abs(np.asarray(a) @ np.asarray(x, float) - np.asarray(b)) < tol)


def separating_hyperplane(points, q) -> tuple[np.ndarray, float] | None:
    """Теорема 2 (рис. 9): для q ∉ M = conv{pᵢ} — найближча точка r ∈ M, нормаль n = q − r і опорна
    гіперплощина n·x = c, c = max_M n·x; f(x) = n·x − c ≤ 0 на M, f(q) ≈ |q − r|² > 0.
    Повертає (n, c). None, якщо q ∈ M."""
    p = np.asarray(points, dtype=float)
    q = np.asarray(q, dtype=float)
    if in_hull(p, q):
        return None
    r = nearest_point(p, q)
    n = q - r
    # зсув — опорне значення max n·pᵢ: гіперплощина опорна до M (теорема 1), f ≤ 0 на M точно
    return n, float(np.max(p @ n))


def nearest_point(points, q, iters: int = 4000) -> np.ndarray:
    """Найближча до q точка conv{pᵢ} — алгоритм Франк — Вулфа з точним кроком."""
    p = np.asarray(points, dtype=float)
    q = np.asarray(q, dtype=float)
    x = p[np.argmin(np.linalg.norm(p - q, axis=1))].copy()
    for _ in range(iters):
        g = x - q
        s = p[np.argmin(p @ g)]
        d = s - x
        dd = d @ d
        if dd < 1e-30:
            break
        t = np.clip(-(g @ d) / dd, 0.0, 1.0)
        if t * np.sqrt(dd) < 1e-13:
            break
        x = x + t * d
    return x


# ── Мінковський — Вейль: H ↔ V ───────────────────────────────────────────────────────────


def vertices_from_h(a, b, tol: float = 1e-9) -> np.ndarray:
    """Вершини обмеженого {Ax ≤ b} ⊂ ℝⁿ (доведення теореми 4, п. 1): кожна вершина — єдина точка
    перетину n гіперплощин H_{fⱼ}, j ∈ J. Перебір n-підмножин нерівностей."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    n = a.shape[1]
    out = []
    for j in itertools.combinations(range(len(a)), n):
        aj = a[list(j)]
        if abs(np.linalg.det(aj)) < tol:
            continue
        x = np.linalg.solve(aj, b[list(j)])
        if np.all(a @ x <= b + 1e-7) and not any(np.allclose(x, y, atol=1e-7) for y in out):
            out.append(x)
    return np.array(out)


def h_from_vertices_dual(points) -> tuple[np.ndarray, np.ndarray]:
    """Доведення теореми 4, п. 2 (полярність): нерівності для M = conv{pᵢ} (aff M = ℝⁿ) — вершини
    обмеженого многогранника M* = {f : f(pᵢ) ≥ 0, Σf(pᵢ) = 1} в просторі афінно-лінійних функцій
    f(x) = c·x + c₀. Рівність прибираємо, виразивши c₀ = (1 − c·Σpᵢ)/k; тоді
    f(pᵢ) = c·(pᵢ − p̄) + 1/k ≥ 0, p̄ — центр ваги. Повертає (A, b) з M = {x : Ax ≤ b}."""
    p = np.asarray(points, dtype=float)
    k = len(p)
    centre = p.mean(axis=0)
    cs = vertices_from_h(-(p - centre), np.full(k, 1.0 / k))  # вершини M* (координата c)
    c0 = (1 - k * cs @ centre) / k
    return -cs, c0  # f(x) ≥ 0  ⇔  −c·x ≤ c₀


def faces_of_h(a, b, tol: float = 1e-9) -> dict[int, list[frozenset]]:
    """Теорема 5: грані обмеженого {Ax ≤ b} ⊂ ℝⁿ — M ∩ ⋂_{j∈J} H_{fⱼ}. Грань кодуємо множиною її
    вершин. Замість перебору всіх 2^m множин J беремо множини вершин на кожній H_{fⱼ} і замикаємо
    сім'ю відносно перетинів (J = ∅ дає сам M); результат той самий, бо перетин граней відповідає
    об'єднанню множин J. Групуємо за розмірністю афінної оболонки."""
    del tol
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    verts = vertices_from_h(a, b)
    act = np.abs(verts @ a.T - b) < 1e-7  # act[v, j]
    family = {frozenset(range(len(verts)))}
    frontier = {frozenset(np.flatnonzero(act[:, j])) for j in range(len(a))} - {frozenset()}
    family |= frontier
    while frontier:
        new = set()
        for f in frontier:
            for g in list(family):
                h = f & g
                if h and h not in family and h not in new:
                    new.add(h)
        family |= new
        frontier = new
    faces: dict[int, set] = {}
    for vs in family:
        pts = verts[sorted(vs)]
        d = int(np.linalg.matrix_rank(pts[1:] - pts[0], tol=1e-7)) if len(pts) > 1 else 0
        faces.setdefault(d, set()).add(vs)
    return {d: sorted(fs, key=sorted) for d, fs in sorted(faces.items())}


def f_vector(a, b) -> list[int]:
    """(a₀, a₁, …, a_{n−1}) — кількості k-вимірних граней (без самого многогранника)."""
    fs = faces_of_h(a, b)
    n = np.asarray(a).shape[1]
    return [len(fs.get(k, [])) for k in range(n)]


def f_vector_3d(points) -> tuple[int, int, int]:
    """f-вектор conv{pᵢ} ⊂ ℝ³ напряму з ConvexHull (без Ейлера): грані — різні площини фасет,
    ребра — пари вершин, що лежать на двох різних площинах і є ребром трикутника тріангуляції."""
    p = np.asarray(points, dtype=float)
    h = ConvexHull(p)
    planes = np.unique(np.round(h.equations, 9), axis=0)
    edges = set()
    for simplex in h.simplices:
        for i, j in itertools.combinations(sorted(simplex), 2):
            on = np.abs(planes[:, :3] @ p[i] + planes[:, 3]) < 1e-7
            on &= np.abs(planes[:, :3] @ p[j] + planes[:, 3]) < 1e-7
            if on.sum() >= 2:
                edges.add((i, j))
    return len(h.vertices), len(edges), len(planes)


def cube_h(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Паралелепіпед (куб) 0 ≤ xᵢ ≤ 1 (приклади 2–3)."""
    a = np.vstack([np.eye(n), -np.eye(n)])
    b = np.concatenate([np.ones(n), np.zeros(n)])
    return a, b


def simplex_h(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Стандартний симплекс xᵢ ≥ 0, Σxᵢ ≤ 1 у ℝⁿ (приклад 1)."""
    a = np.vstack([-np.eye(n), np.ones((1, n))])
    b = np.append(np.zeros(n), 1.0)
    return a, b


def simplex_face_count(n: int, k: int) -> int:
    """Задача 3: k-грані n-симплекса — опуклі оболонки k + 1 вершин: C(n + 1, k + 1)."""
    return comb(n + 1, k + 1)


def cube_face_count(n: int, k: int) -> int:
    """Приклад 3: k-грань куба — вибір n − k координат, рівних 0 або 1: C(n, k)·2^{n−k}."""
    return comb(n, k) * 2 ** (n - k)


def steinitz_ok(f0: int, f1: int, f2: int) -> bool:
    """Теорема Штейніца у формі Вінберга: (a₀, a₁, a₂) — f-вектор тривимірного многогранника ⇔
    a₀ − a₁ + a₂ = 2 і 4 ≤ a₀, a₂ ≤ 2a₁/3."""
    return f0 - f1 + f2 == 2 and 4 <= f0 and 4 <= f2 and 3 * f0 <= 2 * f1 and 3 * f2 <= 2 * f1


def steinitz_ok_classic(f0: int, f1: int, f2: int) -> bool:
    """Та сама умова у класичній формі: a₀ ≤ 2a₂ − 4, a₂ ≤ 2a₀ − 4 (за Ейлера — еквівалентна)."""
    return f0 - f1 + f2 == 2 and 4 <= f0 <= 2 * f2 - 4 and 4 <= f2 <= 2 * f0 - 4


def moment_curve(ts, d: int = 4) -> np.ndarray:
    """Точки (t, t², …, t^d) — вершини циліндричного многогранника Гейла."""
    t = np.asarray(ts, dtype=float)
    return np.column_stack([t**k for k in range(1, d + 1)])


def is_edge(points, i: int, j: int) -> bool:
    """[pᵢ, pⱼ] — ребро conv{p} ⇔ є афінно-лінійна f з f(pᵢ) = f(pⱼ) = 0 і f(p_k) ≥ 1 для
    решти (LP на допустимість; масштаб 1 замість > 0)."""
    p = np.asarray(points, dtype=float)
    k, n = p.shape
    others = [m for m in range(k) if m not in (i, j)]
    # змінні (c, c₀): c·p + c₀
    a_eq = np.array([np.append(p[i], 1.0), np.append(p[j], 1.0)])
    a_ub = -np.hstack([p[others], np.ones((len(others), 1))])
    res = linprog(
        np.zeros(n + 1),
        A_ub=a_ub,
        b_ub=-np.ones(len(others)),
        A_eq=a_eq,
        b_eq=np.zeros(2),
        bounds=[(None, None)] * (n + 1),
        method="highs",
    )
    return res.status == 0


def gale_neighborly(ts) -> bool:
    """Гейл: для точок моментної кривої в ℝ⁴ кожна пара — ребро (2-сусідній многогранник)."""
    p = moment_curve(ts, 4)
    return all(is_edge(p, i, j) for i, j in itertools.combinations(range(len(p)), 2))


# ── Лінійне програмування ────────────────────────────────────────────────────────────────


def lp_max_vertex(a, b, c) -> tuple[float, np.ndarray]:
    """Теорема 6: max c·x на обмеженому {Ax ≤ b} — перебором вершин."""
    verts = vertices_from_h(a, b)
    vals = verts @ np.asarray(c, dtype=float)
    i = int(np.argmax(vals))
    return float(vals[i]), verts[i]


def lp_max_scipy(a, b, c) -> tuple[float, np.ndarray]:
    res = linprog(
        -np.asarray(c, float), A_ub=a, b_ub=b, bounds=[(None, None)] * len(c), method="highs"
    )
    return float(-res.fun), res.x


def production_plan(a, b, c) -> tuple[float, np.ndarray]:
    """Приклад 4: max Σcⱼxⱼ при Σⱼaᵢⱼxⱼ ≤ bᵢ, xⱼ ≥ 0."""
    a = np.asarray(a, dtype=float)
    n = a.shape[1]
    big_a = np.vstack([a, -np.eye(n)])
    big_b = np.concatenate([np.asarray(b, float), np.zeros(n)])
    return lp_max_vertex(big_a, big_b, c)


def transport_plan(supply, demand, cost) -> tuple[float, np.ndarray]:
    """Приклад 5: min Σcᵢⱼxᵢⱼ при Σⱼxᵢⱼ = aᵢ, Σᵢxᵢⱼ = bⱼ, x ≥ 0 (Σa = Σb)."""
    sa, db = np.asarray(supply, float), np.asarray(demand, float)
    m, n = len(sa), len(db)
    a_eq = np.zeros((m + n, m * n))
    for i in range(m):
        a_eq[i, i * n : (i + 1) * n] = 1
    for j in range(n):
        a_eq[m + j, j::n] = 1
    res = linprog(
        np.asarray(cost, float).ravel(),
        A_eq=a_eq,
        b_eq=np.concatenate([sa, db]),
        bounds=[(0, None)] * (m * n),
        method="highs",
    )
    return float(res.fun), res.x.reshape(m, n)


def simplex_walk(a, b, c, start) -> list[np.ndarray]:
    """Симплекс-метод «по ребрах» (рис. 10) для обмеженого невиродженого {Ax ≤ b}: з вершини
    переходимо в сусідню (спільні n − 1 активних нерівностей) з найбільшим приростом c·x, поки
    можна."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    c = np.asarray(c, dtype=float)
    verts = vertices_from_h(a, b)
    n = a.shape[1]
    act = [frozenset(np.flatnonzero(np.abs(a @ v - b) < 1e-7)) for v in verts]
    cur = int(np.argmin(np.linalg.norm(verts - np.asarray(start, float), axis=1)))
    path = [verts[cur]]
    while True:
        nbrs = [k for k in range(len(verts)) if k != cur and len(act[k] & act[cur]) >= n - 1]
        better = [k for k in nbrs if verts[k] @ c > verts[cur] @ c + 1e-12]
        if not better:
            return path
        cur = max(better, key=lambda k: verts[k] @ c)
        path.append(verts[cur])


def cube_section_faces(n: int) -> dict[int, int]:
    """Задача 2: переріз куба [0, 1]ⁿ гіперплощиною Σxᵢ = n/2 — многогранник у ній; кількість його
    k-граней. Вершини — точки з n/2 одиницями (n парне) або середини ребер (n непарне)."""
    a, b = cube_h(n)
    # у координатах гіперплощини: x = x₀ + B y, B — ортонормований базис {Σxᵢ = 0}
    x0 = np.full(n, 0.5)
    basis = np.linalg.svd(np.ones((1, n)))[2][1:].T
    a2, b2 = a @ basis, b - a @ x0
    fv = f_vector(a2, b2)
    return {k: fv[k] for k in range(len(fv))}
