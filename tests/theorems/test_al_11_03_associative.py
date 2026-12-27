"""§11.3 Вінберга (с. 496–504): нільпотентність, слідова форма, будова напівпростих алгебр; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import associative as A


@settings(max_examples=25, deadline=None)
@given(st.integers(2, 7), st.integers(0, 10**6))
def test_thm1_products_vanish(n, seed):
    rng = np.random.default_rng(seed)
    product = np.eye(n)
    for k in range(n):
        assert k == n - 1 or np.abs(product).max() > 0
        product = product @ np.tril(rng.uniform(0.5, 1, (n, n)), -1)
    assert (product == 0).all()


def test_nilpotent_elements_need_not_form_an_ideal():
    e, f = np.array([[0, 1], [0, 0]]), np.array([[0, 0], [1, 0]])
    assert not (e @ e).any()
    assert not (f @ f).any()
    assert ((e + f) @ (e + f) == np.eye(2)).all()


def test_thm2_trace_form_and_radical():
    forms = {k: A.trace_form(A.left_regular(b)) for k, b in A.examples().items()}
    assert {k: A.signature(f) for k, f in forms.items()} == {
        "R4": (4, 0, 0),
        "M2": (3, 1, 0),
        "H": (1, 3, 0),
        "L": (1, 0, 3),
    }
    # трикутні матриці 2×2: ядро форми — матриці з нулями на діагоналі
    t = np.array([[[1, 0], [0, 0]], [[0, 1], [0, 0]], [[0, 0], [0, 1]]], float)
    form = A.trace_form(A.left_regular(t))
    assert A.signature(form) == (2, 0, 1)
    assert np.allclose(form[1], 0)


@settings(max_examples=30, deadline=None)
@given(
    st.lists(st.integers(-3, 3), min_size=0, max_size=4),
    st.lists(st.tuples(st.integers(-2, 2), st.integers(1, 3)), min_size=0, max_size=2),
)
def test_power_sum_matrix_counts_roots(real, pairs):
    if not real and not pairs:
        return
    roots = [complex(r) for r in real]
    for a, b in pairs:
        roots += [complex(a, b), complex(a, -b)]
    form = A.power_sums(np.poly(roots).real)
    scale = np.diag(1 / 3.0 ** np.arange(len(roots)))
    plus, minus, _ = A.signature(scale @ form @ scale, 1e-10)
    assert plus + minus == len(set(roots))
    assert minus == len(set(pairs))


def test_discriminant_is_the_determinant():
    # дискримінант = визначник (13)
    r = np.array([1.0, 2.0, 4.0])
    d = np.prod([(r[i] - r[j]) ** 2 for i in range(3) for j in range(i)])
    assert np.linalg.det(A.power_sums(np.poly(r))) == pytest.approx(d)


def test_thm4_5_structure_constants_of_a_generated_algebra():
    for n, blocks in {2: [3, 1], 3: [4, 2], 4: [5, 3, 1]}.items():
        spin = A.total_spin(n)
        assert len(A.generated(spin)) == sum(b * b for b in blocks) == math.comb(n + 3, 3)
        both = np.concatenate([spin, A.commutant(spin)])
        assert len(A.commutant(both)) == len(blocks)  # центр


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_dirac():
    g = A.dirac()
    for i in range(4):
        for j in range(4):
            assert np.allclose(g[i] @ g[j] + g[j] @ g[i], 2 * (i == j) * np.eye(4))
    assert [len(A.generated(g[:k])) for k in (1, 2, 3, 4)] == [2, 4, 8, 16]
    assert len(A.commutant(g)) == 1
    h = A.dirac_hamiltonian([0.3, 0.4, 0], 1.2)
    assert np.allclose(np.linalg.eigvalsh(h), [-1.3, -1.3, 1.3, 1.3])
    # без маси вистачає матриць Паулі, і є дві різні версії
    triple = A.PAULI[0] @ A.PAULI[1] @ A.PAULI[2]
    assert np.allclose(triple, 1j * np.eye(2))
    assert np.allclose(-triple, (-A.PAULI[0]) @ (-A.PAULI[1]) @ (-A.PAULI[2]))
    # інший набір 4×4 спряжений із цим: переплітальна матриця єдина з точністю до множника
    rng = np.random.default_rng(3)
    c = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    other = c @ g @ np.linalg.inv(c)
    rows = np.vstack(
        [np.kron(o, np.eye(4)) - np.kron(np.eye(4), m.T) for o, m in zip(other, g, strict=True)]
    )
    s = np.linalg.svd(rows, compute_uv=False)
    assert (s < 1e-9 * s.max()).sum() == 1


def test_task_shelter():
    b = A.sheltered_basis()
    assert np.allclose(b.conj().T @ b, np.eye(8))
    rng = np.random.default_rng(5)
    s = np.array([0.8, 0.6j])
    psi = A.encode(s, np.array([0.6, 0.8j]))
    target = A.bloch(np.outer(s, s.conj()))
    for _ in range(20):
        psi = A.collective(A.random_turn(rng), 3) @ psi
        assert np.allclose(A.bloch(A.logical(psi)), target)
    # блоки: чверть (4 стани) і дві однакові копії спіну ½
    j = b.conj().T @ A.total_spin(3) @ b
    assert np.allclose(j[:, :4, 4:], 0)
    assert np.allclose(j[:, 4:, 4:], [np.kron(p / 2, np.eye(2)) for p in A.PAULI])
    # для окремого спіну середнє за всіма поворотами стирає стан
    mean = np.mean(
        [
            A.bloch(np.outer(u @ s, (u @ s).conj()))
            for u in (A.random_turn(rng) for _ in range(4000))
        ],
        axis=0,
    )
    assert np.abs(mean).max() < 0.05


def test_task_equilibria():
    for k, plus, minus in ((0.1, 9, 0), (0.3, 9, 0), (0.4, 7, 2), (0.48, 7, 2), (0.6, 6, 3)):
        assert A.signature(A.well_form(k)) == (plus, minus, 0)
        p = A.equilibria(k)
        x, y = p.T
        assert np.abs(x**3 - x + k * (x - y)).max() < 1e-6
        assert np.abs(y**3 - y + k * (y - x)).max() < 1e-6
        assert (np.abs(p.imag).max(1) < 1e-6).sum() == plus - minus
    for k in (1 / 3, 1 / 2):
        assert abs(np.linalg.det(A.well_form(k))) < 1e-6
    p = A.equilibria(0.2).real
    split = p[np.abs(np.abs(p[:, 0]) - np.abs(p[:, 1])) > 1e-6]
    assert len(split) == 4
    assert np.allclose((split.sum(1)) ** 2, 1 - 3 * 0.2)
    assert np.allclose((split[:, 0] - split[:, 1]) ** 2, 1.2)


def test_task_doubling():
    assert A.doubling(A.recurrence(np.array([[0.95]]), 1000))[1] == 10
    a = 0.9 * np.array([[0.8, -0.6], [0.6, 0.8]])
    steps = 100
    total, rounds = A.doubling(A.recurrence(a, steps))
    assert rounds == 7
    u = np.random.default_rng(0).normal(size=(steps, 2))
    x, state = [], np.zeros(2)
    for v in u:
        state = a @ state + v
        x.append(state)
    assert np.allclose(total @ u.ravel(), np.ravel(x))
