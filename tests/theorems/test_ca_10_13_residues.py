"""Шабат, ч. 2, §13: зачеплення, лишки Мартінеллі й Лере, логарифмічний лишок, сума лишків; ДНК, рівноваги, маятник, таблиці."""

import numpy as np
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import multivariable_residues as M

seeds = st.integers(0, 10_000)
quick = settings(max_examples=25, deadline=None)
circle = np.exp(2j * np.pi * np.arange(400) / 400)


def test_linking_number_is_symmetric():
    """с. 486: у ℝ³ знак при перестановці не міняється, хоч би що казала формула (−1)^{p(q−1)}."""
    a = np.column_stack([circle.real, circle.imag, 0 * circle.real])
    b = np.column_stack([1 + circle.real, 0 * circle.real, circle.imag])
    far = b + np.array([5, 0, 0])
    assert np.isclose(abs(M.linking(a, b)), 1, atol=1e-3)
    assert np.isclose(M.linking(a, b), M.linking(b, a))
    assert abs(M.linking(a, far)) < 1e-3


def test_example_with_two_planes():
    """с. 491–492: інтеграл −4π²/3, а індекс перетину тора з плівкою — мінус один."""
    value = M.torus_integral(lambda z, w: np.exp(z * w) / ((z - 2 * w) * (w - 2 * z)), (1, 1))
    assert np.isclose(value, -4 * np.pi**2 / 3)
    columns = [
        (2, 0, 1, 0),
        (1, 0, 2, 0),
        (0, 1, 0, 0),
        (0, 0, 0, 1),
    ]  # t₁, t₂, φ, ψ у координатах (x, y, u, v)
    assert np.linalg.det(np.array(columns, float).T) < 0
    inside = M.torus_integral(lambda z, w: np.exp(z * w) / ((z - 2 * w) * (w - 2 * z)), (1, 0.2))
    assert abs(inside) < 1e-10  # |z| > 2|w|: тор стягується, не зачепивши жодної площини


@quick
@given(seeds, st.integers(1, 4))
def test_one_plane_gives_zero(seed, power):
    """с. 490: ціла функція, поділена на степінь однієї лінійної, має нульовий інтеграл по тору."""
    rng = np.random.default_rng(seed)
    a, b = rng.uniform(1.5, 3), rng.uniform(-0.3, 0.3)
    f = lambda z, w: np.exp(z - w * z / 2) / (z - a * w + b) ** power  # noqa: E731
    assert abs(M.torus_integral(f, (1, 1), 256)) < 1e-6


@quick
@given(seeds)
def test_leray_formula(seed):
    """∬ g dz∧dw/(w − h(z)) по трубці навколо |z| = 1 на поверхні w = h(z) дорівнює 2πi∮ res."""
    rng = np.random.default_rng(seed)
    c = rng.normal(size=3) + 1j * rng.normal(size=3)
    h = lambda z: c[0] + c[1] * z  # noqa: E731
    g = lambda z, w: np.exp(w / 3) * (c[2] + 1 / z)  # noqa: E731
    e = np.exp(2j * np.pi * np.arange(64) / 64)
    z, u = np.meshgrid(e, 0.5 * e, indexing="ij")
    tube = np.sum(g(z, h(z) + u) / u * z * u) * (2j * np.pi / 64) ** 2
    residue = np.sum(g(e, h(e)) * e) * 2j * np.pi / 64
    assert np.isclose(tube, 2j * np.pi * residue)


def test_order_four():
    """с. 506: z₁² − z₂² = a, 2z₁z₂ = b має чотири розв'язки, і інтеграл (7) дає 4."""
    a, b = 0.3 + 0.1j, -0.2 + 0.4j
    s = np.roots([1, 0, -a, 0, -(b**2) / 4])
    assert len(s) == 4 and np.allclose(s**2 - (b / 2 / s) ** 2, a)
    # заміна u = z₁ + iz₂, v = z₁ − iz₂: f₁ + if₂ = u², f₁ − if₂ = v²
    n = M.torus_integral(lambda u, v: (2 * u) * (2 * v) / (u**2 * v**2), (1, 1)) / (2j * np.pi) ** 2
    assert np.isclose(n, 4)


def test_rouche_on_the_skeleton_needs_coordinates():
    """с. 507: |f| > |g| лише на остові Γ не досить: f = (z₁, z₂), g = (−1.2, 0)."""
    skeleton = np.array([1.0, 1.0])
    assert np.linalg.norm(skeleton) > 1.2

    def count(shift):
        return M.torus_integral(lambda z, w: 1 / ((z - shift) * w), (1, 1), 512) / (2j * np.pi) ** 2

    assert np.isclose(count(0), 1) and abs(count(1.2)) < 1e-6


@quick
@given(st.integers(-4, 4))
def test_task_strands(turns):
    assume(turns != 0)
    a, b = M.strands(2 * turns)
    assert np.isclose(M.linking(a, b), -turns, atol=1e-2)


@quick
@given(seeds)
def test_task_equilibria(seed):
    rng = np.random.default_rng(seed)
    points = rng.uniform(-2, 2, (4, 2))
    triple = lambda i, j, k: np.linalg.det([points[j] - points[i], points[k] - points[i]])  # noqa: E731
    sides = [triple(1, 2, 3), triple(0, 2, 3), triple(0, 1, 3), triple(0, 1, 2)]
    mix = rng.normal(size=(2, 2))
    assume(min(map(abs, sides)) > 0.15 and abs(np.linalg.det(mix)) > 0.1)
    field = M.through([tuple(p) for p in points], mix)
    j = np.array([np.linalg.det(M.jacobian(field, p)) for p in points])
    size = np.abs(1 / j).max()
    assert abs(np.sum(1 / j)) < 1e-6 * size and np.all(np.abs(points.T @ (1 / j)) < 1e-6 * size)
    saddles = int(np.sum(j < 0))
    inner = [
        k
        for k in range(4)
        if len(
            {
                np.sign(triple(*[i if i != a else k for i in others]))
                for others in [[i for i in range(4) if i != k]]
                for a in others
            }
        )
        == 1
    ]
    if inner:
        assert saddles in (1, 3) and np.sum(np.sign(j) == np.sign(j[inner[0]])) == 1
    else:
        assert saddles == 2


def test_task_pendulum():
    for e in (-0.95, -0.3, 0.4, 0.9):
        slope = (M.area(e + 1e-4) - M.area(e - 1e-4)) / 2e-4
        assert np.isclose(slope, M.period(e), rtol=1e-5)
    assert np.isclose(M.period(-0.99999), 2 * np.pi, atol=1e-3)
    q, p = M.motion(0.87, 48).T
    assert np.allclose(p**2 / 2 - np.cos(q), 0.87, atol=1e-5)
    assert np.mean(np.abs(q) > 2) > 0.45  # половину часу маятник далі ніж 2 радіани від низу


@quick
@given(st.lists(st.integers(0, 5), min_size=2, max_size=3), seeds)
def test_task_tables(rows, seed):
    rng = np.random.default_rng(seed)
    hidden = np.array([rng.multinomial(r, [0.5, 0.3, 0.2]) for r in rows])
    columns = [int(c) for c in hidden.sum(axis=0)]
    brute = 0
    options = [list(M.splits(r, 3)) for r in rows[:-1]]
    for first in options[0]:
        for second in options[1] if len(options) > 1 else [(0, 0, 0)]:
            brute += min(np.array(columns) - first - second) >= 0
    assert M.tables(rows, columns) == brute


def test_task_tables_numbers():
    assert M.tables((5, 4, 3), (6, 3, 3)) == 79 == M.cell((5, 4, 3), (6, 3, 3)).sum()
    assert M.cell((5, 4, 3), (6, 3, 3), (2,)).tolist() == [2, 4, 6, 7]
    assert M.tables((20, 15, 12, 9), (18, 16, 14, 8)) == 25_443_941
