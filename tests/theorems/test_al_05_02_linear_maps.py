"""al.05.02: лінійні відображення — матриця, образ і ядро, теореми 1–2, добуток, приклади й задачі."""

import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import gauss as G
from mathkit.core import linear_maps as L

small = st.integers(-3, 3)


def matrices(m, n):
    return st.lists(st.lists(small, min_size=n, max_size=n), min_size=m, max_size=m)


# ── означення 1, матриця відображення ─────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(matrices(3, 4), st.lists(small, min_size=4, max_size=4))
def test_matrix_of_recovers_matrix_and_y_eq_ax(a, x):
    phi = lambda v: L.apply(a, v)  # noqa: E731
    std4 = [[int(i == j) for j in range(4)] for i in range(4)]
    std3 = [[int(i == j) for j in range(3)] for i in range(3)]
    assert L.matrix_of(phi, std4, std3) == [[Fraction(v) for v in row] for row in a]
    assert phi(x) == [sum(a[i][j] * x[j] for j in range(4)) for i in range(3)]


def test_matrix_in_other_bases():
    """Те саме φ у базисах e' і f' — інша матриця, але стовпці — координати образів."""
    a = [[1, 2], [3, 4]]
    phi = lambda v: L.apply(a, v)  # noqa: E731
    e = [[1, 1], [1, -1]]
    f = [[1, 0], [1, 1]]
    m = L.matrix_of(phi, e, f)
    for j, ej in enumerate(e):
        img = phi(ej)
        assert [sum(m[i][j] * f[i][k] for i in range(2)) for k in range(2)] == img


def test_linear_map_determined_by_basis_images():
    imgs = [[1, 0, 2], [0, 1, -1]]
    phi = L.from_images(imgs)
    assert phi([1, 0]) == [1, 0, 2] and phi([3, -2]) == [3, -2, 8]
    vs = [[1, 2], [0, -1], [3, 3]]
    assert L.is_linear_on(phi, vs, [2, -1, Fraction(1, 3)])
    assert not L.is_linear_on(lambda v: [v[0] * v[1]], vs, [2])


# ── образ, ядро, теореми 1–2 ──────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(st.integers(1, 4), st.integers(1, 5), st.data())
def test_theorems_1_2_rank_nullity(m, n, data):
    a = data.draw(matrices(m, n))
    r, k = L.rank_nullity(a)
    assert r == len(L.image_basis(a)) == G.rank(a)  # теорема 1
    assert r + k == n  # теорема 2
    for v in L.kernel_basis(a):
        assert L.apply(a, v) == [0] * m


@settings(max_examples=40, deadline=None)
@given(matrices(3, 5), st.sampled_from([None, 2, 3, 5]))
def test_theorem2_proof_images_of_complement_are_basis(a, p):
    a = G.as_field(a, p)
    ker, comp = L.adapted_kernel_basis(a, p)
    imgs = [L.apply(a, c, p) for c in comp]
    assert G.rank(imgs, p) == len(imgs) if imgs else True
    assert len(ker) + len(comp) == 5


def test_preimage_is_coset():
    a = [[1, 1, 0], [0, 1, 1]]
    part, ker = L.preimage(a, [2, 3])
    assert L.apply(a, part) == [2, 3] and len(ker) == 1
    for t in (-2, 0, 5):
        assert L.apply(a, [x + t * y for x, y in zip(part, ker[0], strict=True)]) == [2, 3]
    assert L.preimage([[1, 1], [1, 1]], [1, 2]) is None


def test_injective_iff_trivial_kernel():
    assert L.rank_nullity([[1, 0], [0, 1], [1, 1]]) == (2, 0)
    assert L.rank_nullity([[1, 2], [2, 4]]) == (1, 1)


# ── приклади 1–7, 9 ───────────────────────────────────────────────────────────


@settings(max_examples=50, deadline=None)
@given(st.floats(-6, 6), st.floats(-6, 6))
def test_example9_rotation_composition_addition_formulas(a, b):
    assert np.allclose(L.rotation(a) @ L.rotation(b), L.rotation(a + b))
    assert math.cos(a + b) == pytest.approx(
        math.cos(a) * math.cos(b) - math.sin(a) * math.sin(b), abs=1e-12
    )


def test_example5_projection_kernel_and_image():
    a = L.projection_e3_matrix()
    assert L.rank_nullity(a) == (2, 1)
    assert L.kernel_basis(a) == [[0, 0, 1]]


def test_example7_derivative_kernel_constants_image_lower_degree():
    d = L.derivative_matrix(4)
    assert L.kernel_basis(d) == [[1, 0, 0, 0, 0]]
    assert L.rank_nullity(d) == (4, 1)
    # x⁴ + 3x ↦ 4x³ + 3
    assert L.apply(d, [0, 3, 0, 0, 1]) == [3, 0, 0, 4, 0]
    # D⁵ = 0 на многочленах степеня ≤ 4
    m = G.as_field(d)
    for _ in range(4):
        m = G.matmul(m, G.as_field(d))
    assert all(v == 0 for row in m for v in row)


# ── приклад 8: тетраедр ───────────────────────────────────────────────────────


def test_example8_tetrahedron_surjective_kernel_2():
    a = L.tetra_matrix()
    assert L.rank_nullity(a) == (4, 2)
    for face in range(4):
        f = L.tetra_delta_explicit(face)
        assert L.apply(a, f) == [int(i == face) for i in range(4)]
        assert L.apply(a, L.tetra_delta_preimage(face)) == [int(i == face) for i in range(4)]
    cyc = L.tetra_cycle_functions()
    assert all(L.apply(a, c) == [0, 0, 0, 0] for c in cyc)
    assert G.rank(cyc) == 2 and [x + y + z for x, y, z in zip(*cyc, strict=True)] != [0] * 6


@pytest.mark.parametrize("p", [2, 3, 5, 7])
def test_task1_tetrahedron_char_p(p):
    """Задача 1: при char K = 2 dim Ker φ = 3 (кограничний оператор симплекса над 𝔽₂)."""
    r, k = L.rank_nullity(L.tetra_matrix(), p)
    assert (r, k) == ((3, 3) if p == 2 else (4, 2))


# ── задачі ────────────────────────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(
    st.integers(1, 4),
    st.integers(1, 4),
    st.integers(1, 4),
    st.data(),
    st.sampled_from([None, 2, 3]),
)
def test_task2_rank_of_product(m, n, k, data, p):
    a = data.draw(matrices(m, n))
    b = data.draw(matrices(n, k))
    rab, ra, rb = L.product_rank_bounds(a, b, p)
    assert rab <= min(ra, rb)


def test_task2_nondegenerate_factor_preserves_rank():
    a = [[1, 2, 3], [2, 4, 6]]
    c = [[2, 1], [1, 1]]  # невироджена
    assert L.product_rank_bounds(c, a)[0] == G.rank(a) == 1


def test_task_incidence_rank_components():
    edges = [(0, 1), (1, 2), (2, 0), (3, 4), (5, 6), (6, 7)]
    n = 9  # вершина 8 ізольована
    d = L.incidence_matrix(n, edges)
    c = L.components(n, edges)
    assert c == 4
    r, k = L.rank_nullity(d)
    assert (r, k) == (n - c, c)


def test_task_exp_trig_derivative_rotation_scaling():
    a, b = -0.3, 2.0
    m = L.exp_trig_derivative(a, b)
    xs = np.linspace(0, 1, 5)
    h = 1e-6
    for x in xs:
        c = lambda t: math.exp(a * t) * math.cos(b * t)  # noqa: E731
        s = lambda t: math.exp(a * t) * math.sin(b * t)  # noqa: E731
        dc = (c(x + h) - c(x - h)) / (2 * h)
        ds = (s(x + h) - s(x - h)) / (2 * h)
        # стовпці матриці — координати похідних базисних функцій
        assert dc == pytest.approx(m[0, 0] * c(x) + m[1, 0] * s(x), abs=1e-6)
        assert ds == pytest.approx(m[0, 1] * c(x) + m[1, 1] * s(x), abs=1e-6)
    assert np.allclose(m, math.hypot(a, b) * L.rotation(math.atan2(-b, a)))


def test_task_linear_bottleneck():
    rng = np.random.default_rng(0)
    assert L.bottleneck_rank([10, 3, 10], rng) == (3, 3)
    assert L.bottleneck_rank([8, 16, 2, 16, 8], rng) == (2, 2)


@pytest.mark.parametrize("alpha", [0.3, 1.1, 2.5])
def test_exercise3_rotation_in_other_basis(alpha):
    c, s = math.cos(alpha), math.sin(alpha)
    e = [[1, 0], [1, 1]]  # e'₁ = e₁, e'₂ = e₁ + e₂
    m = L.matrix_of(lambda v: (L.rotation(alpha) @ np.array(v, dtype=float)).tolist(), e, e)
    expected = [[c - s, -2 * s], [s, s + c]]
    assert np.allclose(np.array(m, dtype=float), expected)
    assert np.trace(np.array(m, dtype=float)) == pytest.approx(2 * c)
    assert np.linalg.det(np.array(m, dtype=float)) == pytest.approx(1.0)
