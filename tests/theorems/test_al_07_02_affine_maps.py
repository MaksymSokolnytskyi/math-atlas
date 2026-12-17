"""Вінберг, гл. 7 §2: афінні відображення — диференціал, композиція, ізоморфізми, барицентричні
комбінації, афінно-лінійні функції, GA(S) і Trans(S), гомотетії, теорема 1, просте відношення."""

from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import affine as A

N = 3
coef = st.floats(-3, 3, allow_nan=False)


def _rand_affine(rng, n=N, m=None):
    m = n if m is None else m
    return rng.normal(size=(m, n)), rng.normal(size=m)


def _gl(rng, n=N):
    while True:
        a = rng.normal(size=(n, n))
        if abs(np.linalg.det(a)) > 0.2:
            return a


@given(st.integers(0, 10**6))
@settings(max_examples=40, deadline=None)
def test_def1_differential_is_well_defined(seed):
    """(4)–(5): φ(pq) = f(p)f(q) для всіх p, q — φ не залежить від точки, в якій її обчислюємо."""
    rng = np.random.default_rng(seed)
    lin, b = _rand_affine(rng, 3, 2)

    def f(x):
        return lin @ x + b

    for _ in range(5):
        p, q = rng.normal(size=(2, 3))
        assert np.allclose(lin @ (q - p), f(q) - f(p))
    got_lin, _got_b = A.affine_from_points_map(f, 3, origin=rng.normal(size=3))
    assert np.allclose(got_lin, lin)


def test_def1_nonaffine_has_no_differential():
    """Контрприклад: f(x) = x² на прямій — «диференціал» f(p + x) − f(p) залежить від p."""

    def f(x):
        return x * x

    assert not np.isclose(f(0 + 1) - f(0), f(1 + 1) - f(1))
    assert not A.is_affine(lambda x: x**2, 1, np.random.default_rng(0))


@given(st.integers(0, 10**6))
@settings(max_examples=40, deadline=None)
def test_prop1_chain_rule(seed):
    """(8): d(gf) = dg · df, і gf афінне."""
    rng = np.random.default_rng(seed)
    f = A.affine_hom(rng.normal(size=(N, N)), rng.normal(size=N))
    g = A.affine_hom(rng.normal(size=(N, N)), rng.normal(size=N))
    gf = g @ f
    assert np.allclose(A.affine_split(gf)[0], A.affine_split(g)[0] @ A.affine_split(f)[0])
    x = rng.normal(size=(4, N))
    assert np.allclose(A.apply_hom(gf, x), A.apply_hom(g, A.apply_hom(f, x)))


def test_prop2_bijective_iff_differential_bijective():
    """Пропозиція 2: x ↦ φx + b біективне ⇔ φ біективне; при виродженому φ образ — площина меншої
    розмірності (наслідок: розмірність — повний інваріант)."""
    rng = np.random.default_rng(1)
    phi = np.array([[1.0, 2, 0], [2, 4, 0], [0, 0, 1]])  # ранг 2
    pts = rng.normal(size=(50, 3)) @ phi.T + np.array([1.0, -1, 2])
    assert A.affine_dim(pts) == 2
    ok = A.affine_hom(_gl(rng), rng.normal(size=3))
    assert A.affine_dim(A.apply_hom(ok, rng.normal(size=(10, 3)))) == 3


@given(st.integers(0, 10**6), st.lists(coef, min_size=4, max_size=4))
@settings(max_examples=50, deadline=None)
def test_prop3_barycentric_combinations(seed, w):
    """Пропозиція 3: f(Σλᵢpᵢ) = Σλᵢf(pᵢ) для Σλᵢ = 1; для Σλᵢ ≠ 1 — хибно (контрприклад)."""
    rng = np.random.default_rng(seed)
    m = A.affine_hom(rng.normal(size=(N, N)), rng.normal(size=N) + 1)
    pts = rng.normal(size=(4, N))
    lam = np.array(w)
    lam = np.append(lam[:3], 1 - lam[:3].sum())
    lhs = A.apply_hom(m, (lam @ pts)[None])[0]
    assert np.allclose(lhs, lam @ A.apply_hom(m, pts), atol=1e-8)
    two = np.array([1.0, 1.0, 0.0, 0.0])  # Σ = 2: не барицентрична — не зберігається
    b = A.affine_split(m)[1]
    assert np.allclose(A.apply_hom(m, (two @ pts)[None])[0] - two @ A.apply_hom(m, pts), -b)


def test_prop3_centroid_and_mean():
    """Центр мас переходить у центр мас; у статистиці — середнє афінно еквіваріантне, а
    покоординатна медіана — ні."""
    rng = np.random.default_rng(3)
    pts = rng.normal(size=(101, 2)) ** 3
    m = A.affine_hom(np.array([[1.0, 1.5], [0.3, 1.0]]), [2.0, -1.0])
    assert A.mean_shift_equivariance(pts, m) < 1e-12
    assert A.median_equivariance_defect(pts, m) > 1e-3
    diag = A.affine_hom(np.diag([2.0, -3.0]), [1.0, 1.0])
    assert A.median_equivariance_defect(pts, diag) < 1e-12


def test_def2_level_sets_are_parallel_hyperplanes():
    """(9)–(11): рівні f = c афінно-лінійної f — паралельні гіперплощини з напрямком ker df."""
    a, b = np.array([1.0, -2.0, 0.5]), 3.0
    rng = np.random.default_rng(4)
    for c in (-1.0, 0.0, 2.5):
        x0 = a * (c - b) / (a @ a)
        assert np.isclose(a @ x0 + b, c)
        ker = A._null(a[None, :], 3)
        for t in rng.normal(size=(5, 2)):
            assert np.isclose(a @ (x0 + ker @ t) + b, c)


def test_def2_affine_linear_functions_form_n_plus_1_space():
    """Афінно-лінійні функції на ℝⁿ — (n + 1)-вимірний простір: значення на n + 1 афінно
    незалежних точках задають функцію однозначно і довільні."""
    n = 3
    pts = np.vstack([np.zeros(n), np.eye(n)])
    design = np.hstack([pts, np.ones((n + 1, 1))])
    assert np.linalg.matrix_rank(design) == n + 1


@given(st.integers(0, 10**6))
@settings(max_examples=30, deadline=None)
def test_prop4_barycentric_coordinates_are_affine_linear(seed):
    """Пропозиція 4: x ↦ (x₀, …, xₙ) — барицентричні координати — афінно-лінійні функції."""
    rng = np.random.default_rng(seed)
    simplex = rng.normal(size=(3, 2))
    if abs(A.signed_area(*simplex)) < 0.1:
        return
    p, q = rng.normal(size=(2, 2))
    t = rng.uniform(-2, 3)
    cp, cq = A.barycentric_coords(simplex, p), A.barycentric_coords(simplex, q)
    cm = A.barycentric_coords(simplex, (1 - t) * p + t * q)
    assert np.allclose(cm, (1 - t) * cp + t * cq, atol=1e-8)
    assert np.isclose(cp.sum(), 1)


@given(st.integers(0, 10**6))
@settings(max_examples=40, deadline=None)
def test_prop5_conjugating_translation(seed):
    """(12): f t_a f⁻¹ = t_{df(a)}; d: GA → GL — гомоморфізм з ядром Trans."""
    rng = np.random.default_rng(seed)
    f = A.affine_hom(_gl(rng), rng.normal(size=N))
    a = rng.normal(size=N)
    conj = f @ A.translation_hom(a) @ np.linalg.inv(f)
    assert np.allclose(conj, A.translation_hom(A.affine_split(f)[0] @ a))
    g = A.affine_hom(_gl(rng), rng.normal(size=N))
    assert np.allclose(A.affine_split(f @ g)[0], A.affine_split(f)[0] @ A.affine_split(g)[0])


@given(st.integers(0, 10**6))
@settings(max_examples=40, deadline=None)
def test_13_14_decomposition_and_change_of_origin(seed):
    """(13): f = t_b φ однозначно; φ = df не залежить від початку, b — залежить: b′ = b + φ(a) − a."""
    rng = np.random.default_rng(seed)
    lin, b = _gl(rng), rng.normal(size=N)
    a = rng.normal(size=N)

    def f(x):
        return lin @ x + b

    # у системі з початком o′ = a: f(a + x) − a = φx + b′
    lin2, b2 = A.affine_from_points_map(lambda x: f(a + x) - a, N)
    assert np.allclose(lin2, lin)
    assert np.allclose(b2, A.shift_origin(lin, b, a))


def test_example2_homothety_characterization():
    """Приклад 2: df = λE, λ ≠ 1 ⇒ гомотетія з єдиним центром (розв'язок (1 − λ)x = b)."""
    m = A.affine_hom(2.5 * np.eye(2), [3.0, -1.5])
    kind, lam, c = A.classify_scalar(m)
    assert kind == "homothety" and lam == 2.5
    assert np.allclose(c, np.array([3.0, -1.5]) / (1 - 2.5))
    assert np.allclose(m, A.homothety(c, 2.5))
    assert A.classify_scalar(A.homothety([1, 2], -1.0))[0] == "homothety"  # центральна симетрія
    assert A.classify_scalar(A.translation_hom([1.0, 2.0]))[0] == "translation"
    assert A.fixed_point(A.translation_hom([1.0, 2.0])) is None


@pytest.mark.parametrize(
    ("l1", "l2"), [(2.0, 3.0), (-1.0, -1.0), (0.5, 2.0), (2.0, 0.5), (-2.0, 0.25)]
)
def test_task2_product_of_homotheties(l1, l2):
    """Задача 2: H(c₂, μ)H(c₁, λ) — гомотетія з коефіцієнтом λμ при λμ ≠ 1 (центр на прямій c₁c₂) і
    нетривіальний перенос при λμ = 1 (c₁ ≠ c₂); вектор переносу (1 − μ)(c₂ − c₁)."""
    c1, c2 = np.array([0.0, 0.0]), np.array([2.0, 1.0])
    m = A.homothety(c2, l2) @ A.homothety(c1, l1)
    kind, lam, data = A.classify_scalar(m)
    if np.isclose(l1 * l2, 1):
        assert kind == "translation"
        assert np.allclose(data, (1 - l2) * (c2 - c1)) and np.linalg.norm(data) > 0
    else:
        assert kind == "homothety" and np.isclose(lam, l1 * l2)
        assert abs(A._cross2(data - c1, c2 - c1)) < 1e-9  # центр на прямій c₁c₂


@given(st.integers(0, 10**6))
@settings(max_examples=30, deadline=None)
def test_thm1_unique_map_between_simplices(seed):
    """Теорема 1: для афінно незалежних p₀…pₙ і q₀…qₙ існує єдине f з f(pᵢ) = qᵢ; при
    залежних pᵢ — не існує або не єдине (контрприклад)."""
    rng = np.random.default_rng(seed)
    p, q = rng.normal(size=(2, N + 1, N))
    if abs(np.linalg.det((p[1:] - p[0]).T)) < 0.05:
        return
    m = A.affine_through(p, q)
    assert np.allclose(A.apply_hom(m, p), q)
    # єдиність: будь-яке інше g з тими самими образами збігається з m — різниця має нульовий df
    m2 = A.affine_through(p[[2, 0, 3, 1]], q[[2, 0, 3, 1]])
    assert np.allclose(m, m2)
    with pytest.raises(ValueError):
        A.affine_through(np.array([[0, 0], [1, 1], [2, 2]]), q[:3, :2])


def test_task3_all_parallelepipeds_are_affinely_equal():
    """Задача 3: куб ↦ довільний паралелепіпед, вершини у вершини (бо f(p + Σεᵢeᵢ) = f(p) + Σεᵢφeᵢ)."""
    rng = np.random.default_rng(5)
    cube = np.array([[i, j, k] for i in (0, 1) for j in (0, 1) for k in (0, 1)], float)
    o, e = rng.normal(size=3), _gl(rng)
    par = o + cube @ e.T
    m = A.affine_through(cube[[0, 4, 2, 1]], par[[0, 4, 2, 1]])
    assert np.allclose(A.apply_hom(m, cube), par)


def _flat(p, *dirs):
    return np.asarray(p, float), np.column_stack(dirs).astype(float)


@pytest.mark.parametrize(
    ("f1", "f2", "g1", "g2", "ok"),
    [
        # дві прямі, що перетинаються ↦ дві прямі, що перетинаються
        (
            _flat([0, 0, 0], [1, 0, 0]),
            _flat([0, 0, 0], [0, 1, 0]),
            _flat([1, 1, 1], [1, 2, 0]),
            _flat([1, 1, 1], [0, 1, 3]),
            True,
        ),
        # мимобіжні ↦ мимобіжні
        (
            _flat([0, 0, 0], [1, 0, 0]),
            _flat([0, 0, 1], [0, 1, 0]),
            _flat([0, 0, 0], [1, 1, 0]),
            _flat([5, 0, 0], [0, 1, 1]),
            True,
        ),
        # паралельні ↦ паралельні
        (
            _flat([0, 0, 0], [1, 0, 0]),
            _flat([0, 1, 0], [1, 0, 0]),
            _flat([0, 0, 0], [1, 1, 1]),
            _flat([0, 0, 2], [2, 2, 2]),
            True,
        ),
        # площина й пряма, що її перетинає ↦ площина й пряма, що перетинає
        (
            _flat([0, 0, 0], [1, 0, 0], [0, 1, 0]),
            _flat([0, 0, 0], [1, 1, 1]),
            _flat([1, 0, 0], [0, 1, 0], [0, 0, 1]),
            _flat([0, 0, 0], [1, 0, 0]),
            True,
        ),
        # мимобіжні ↦ паралельні — неможливо (dim U₁ ∩ U₂ різні)
        (
            _flat([0, 0, 0], [1, 0, 0]),
            _flat([0, 0, 1], [0, 1, 0]),
            _flat([0, 0, 0], [1, 0, 0]),
            _flat([0, 1, 0], [1, 0, 0]),
            False,
        ),
        # прямі, що перетинаються ↦ мимобіжні — неможливо (порожність перетину)
        (
            _flat([0, 0, 0], [1, 0, 0]),
            _flat([0, 0, 0], [0, 1, 0]),
            _flat([0, 0, 0], [1, 0, 0]),
            _flat([0, 0, 1], [0, 1, 0]),
            False,
        ),
    ],
)
def test_task4_pairs_of_planes(f1, f2, g1, g2, ok):
    """Задача 4: пара площин переводиться в пару ⇔ збігаються dim Pᵢ, dim U₁ ∩ U₂ і порожність
    перетину."""
    m = A.map_plane_pair(f1, f2, g1, g2, 3)
    if not ok:
        assert m is None
        return
    assert abs(np.linalg.det(A.affine_split(m)[0])) > 1e-9
    assert A.maps_flat_onto(m, f1, g1) and A.maps_flat_onto(m, f2, g2)


@given(
    st.integers(0, 10**6), st.floats(-5, 5).filter(lambda c: abs(c) > 0.05 and abs(c + 1) > 0.05)
)
@settings(max_examples=40, deadline=None)
def test_simple_ratio_invariant(seed, c):
    """Просте відношення зберігається афінними перетвореннями, що не стягують пряму в точку; p₃ =
    μp₁ + λp₂ при c = λ/μ, λ + μ = 1; ∞ при p₂ = p₃."""
    rng = np.random.default_rng(seed)
    p1, p2 = rng.normal(size=(2, 2))
    lam, mu = c / (1 + c), 1 / (1 + c)
    p3 = mu * p1 + lam * p2
    assert np.isclose(A.simple_ratio(p1, p2, p3), c, rtol=1e-6)
    m = A.affine_hom(_gl(rng, 2), rng.normal(size=2))
    img = A.apply_hom(m, np.array([p1, p2, p3]))
    assert np.isclose(A.simple_ratio(*img), c, rtol=1e-6)
    assert A.simple_ratio(p1, p2, p2) == np.inf and A.simple_ratio(p1, p1, p1) is None


def test_simple_ratio_not_preserved_by_projective_maps():
    """Контрприклад: центральна проєкція x ↦ x/(1 + x) не афінна і змінює середину відрізка."""

    def g(x):
        return x / (1 + x)

    assert A.simple_ratio(0.0, 2.0, 1.0) == 1.0
    assert not np.isclose(A.simple_ratio(g(0.0), g(2.0), g(1.0)), 1.0)


def test_task5_ratio_under_permutations():
    """Задача 5: шість значень {c, 1/c, −(1+c), −1/(1+c), −(1+c)/c, −c/(1+c)}; найбільше — 6,
    найменше над ℝ — 3 (c ∈ {1, −2, −½}: середина відрізка), над ℂ — 2 (c = ω), над 𝔽₃ — 1."""
    by_perm = A.ratio_by_permutation(2.0)
    assert {round(v, 9) for v in by_perm.values()} == {round(float(v), 9) for v in A.ratio_orbit(2)}
    assert len(A.ratio_orbit(Fraction(2))) == 6
    sizes = {
        c: len(A.ratio_orbit(Fraction(c)))
        for c in (Fraction(1), Fraction(-2), Fraction(-1, 2), Fraction(3, 7))
    }
    assert sizes == {Fraction(1): 3, Fraction(-2): 3, Fraction(-1, 2): 3, Fraction(3, 7): 6}
    assert len(A.ratio_orbit(np.exp(2j * np.pi / 3))) == 2
    assert A.ratio_orbit(1, p=3) == {1}
    # над 𝔽₇: c з c² + c + 1 = 0 (c = 2, 4) дають орбіти розміру 2
    assert len(A.ratio_orbit(2, p=7)) == 2


def test_task6_triangle_from_ratios():
    """Задача 6: трикутник однозначно відновлюється за u, v, w і λ, μ, ν при λμν ≠ −1."""
    p, q, r = np.array([0.0, 0]), np.array([4.0, 0]), np.array([1.0, 3])
    lam, mu, nu = 2.0, 0.5, 3.0
    u, v, w = (q + lam * r) / (1 + lam), (r + mu * p) / (1 + mu), (p + nu * q) / (1 + nu)
    assert np.isclose(A.simple_ratio(q, r, u), lam)
    got = A.triangle_from_ratios(u, v, w, lam, mu, nu)
    assert all(np.allclose(a, b) for a, b in zip(got, (p, q, r), strict=True))
    # Менелай: λμν = −1 — u, v, w колінеарні, і трикутник не визначається
    assert A.triangle_from_ratios(u, v, w, 2.0, -1.0, 0.5) is None


# ── Задачі нотатки ────────────────────────────────────────────────────────────────


def test_problem1_map_center_and_area():
    """Задача 1: f з (0,0), (1,0), (0,1) ↦ (1,1), (3,2), (2,4): φ = [[2, 1], [1, 3]], b = (1, 1),
    нерухома точка (−1, 0), площі множаться на det φ = 5."""
    m = A.affine_through([[0, 0], [1, 0], [0, 1]], [[1, 1], [3, 2], [2, 4]])
    lin, b = A.affine_split(m)
    assert np.allclose(lin, [[2, 1], [1, 3]]) and np.allclose(b, [1, 1])
    assert np.allclose(A.fixed_point(m), [-1, 0])
    tri = np.array([[0.3, 0.1], [2.0, 0.5], [0.7, 1.9]])
    img = A.apply_hom(m, tri)
    assert np.isclose(A.signed_area(*img), 5 * A.signed_area(*tri))


def test_problem2_fem_element_integral():
    """Задача 2: ∫_T x dA по T = (1,0), (4,1), (2,3): площа 4, центр мас (7/3, 4/3) ⇒ 28/3;
    звірка — квадратура по еталонному трикутнику з якобіаном |det df|."""
    tri = np.array([[1.0, 0.0], [4.0, 1.0], [2.0, 3.0]])
    assert np.isclose(A.element_integral_linear(tri, [1.0, 0.0, 0.0]), 28 / 3)
    # чисельно: x = p₀ + φ(ξ), ξ ∈ еталонний трикутник, dA = |det φ| dξ
    phi = np.column_stack([tri[1] - tri[0], tri[2] - tri[0]])
    rng = np.random.default_rng(0)
    xi = rng.uniform(size=(200_000, 2))
    xi = xi[xi.sum(axis=1) <= 1]
    x = tri[0] + xi @ phi.T
    est = abs(np.linalg.det(phi)) * 0.5 * x[:, 0].mean()
    assert np.isclose(est, 28 / 3, rtol=5e-3)


@given(st.integers(0, 10**6))
@settings(max_examples=30, deadline=None)
def test_problem3_three_central_symmetries(seed):
    """Задача 3: S_c S_b S_a = S_{a − b + c}; S_b S_a = t_{2(b − a)}."""
    rng = np.random.default_rng(seed)
    a, b, c = rng.normal(size=(3, 2))
    sa, sb, sc = (A.central_symmetry(p) for p in (a, b, c))
    assert np.allclose(sc @ sb @ sa, A.central_symmetry(a - b + c))
    assert np.allclose(sb @ sa, A.translation_hom(2 * (b - a)))


def test_problem4_newton_is_affine_invariant():
    """Задача 4: при заміні x = Py + q ітерації Ньютона для g(y) = f(Py + q) переходять в ітерації
    для f, а градієнтного спуску — ні (лише при ортогональному P)."""

    def f_grad(x):
        return np.array([4 * x[0] ** 3 + x[1], x[0] + 2 * x[1]])

    def f_hess(x):
        return np.array([[12 * x[0] ** 2, 1.0], [1.0, 2.0]])

    p = np.array([[3.0, 1.0], [0.5, 0.2]])
    q = np.array([1.0, -2.0])

    def g_grad(y):
        return p.T @ f_grad(p @ y + q)

    def g_hess(y):
        return p.T @ f_hess(p @ y + q) @ p

    y0 = np.array([0.4, 0.7])
    ys = A.newton_path(g_grad, g_hess, y0, 6)
    xs = A.newton_path(f_grad, f_hess, p @ y0 + q, 6)
    assert np.allclose(ys @ p.T + q, xs, atol=1e-9)
    yg = A.gd_path(g_grad, y0, 0.01, 6)
    xg = A.gd_path(f_grad, p @ y0 + q, 0.01, 6)
    assert np.linalg.norm(yg @ p.T + q - xg) > 1e-2
    # ортогональна заміна: градієнтний спуск теж еквіваріантний
    rot = np.array([[0.6, -0.8], [0.8, 0.6]])

    def r_grad(y):
        return rot.T @ f_grad(rot @ y + q)

    yr = A.gd_path(r_grad, y0, 0.01, 6)
    xr = A.gd_path(f_grad, rot @ y0 + q, 0.01, 6)
    assert np.allclose(yr @ rot.T + q, xr)
