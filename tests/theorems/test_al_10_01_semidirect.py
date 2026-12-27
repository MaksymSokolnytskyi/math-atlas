"""Вінберг, гл. 10 §1: прямі й напівпрямі добутки, автоморфізми, групи ⟨a⟩ₙ ⋋ₖ ⟨b⟩ₘ."""

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import groups as G
from mathkit.core import semidirect as S


def product_set(a, b):
    return [G.mul(x, y) for x in a for y in b]


def test_prop1_direct_product():
    # ℤ₆ = ℤ₂ × ℤ₃, але S₃ = A₃ ⋋ ℤ₂ — не прямий: ℤ₂ не нормальна
    s3 = G.symmetric_group(3)
    a3 = [p for p in s3 if G.sign(p) == 1]
    z2 = [G.identity(3), G.transposition(3, 0, 1)]
    assert sorted(product_set(a3, z2)) == sorted(s3)
    assert G.is_normal(a3, s3) and not G.is_normal(z2, s3)
    assert any(G.mul(x, y) != G.mul(y, x) for x in a3 for y in z2)


@given(st.integers(1, 5), st.integers(0, 10**6))
@settings(max_examples=30)
def test_ex3_gl_plus(n, seed):
    a = np.random.default_rng(seed).normal(size=(n, n))
    d = np.linalg.det(a)
    if d < 0:
        a[0] *= -1
        d = -d
    lam = d ** (1 / n)
    assert np.linalg.det(a / lam) == pytest.approx(1)
    # уся GLₙ(ℝ): при непарному n корінь існує завжди, при парному −E ∈ SLₙ
    assert (np.linalg.det(-np.eye(n)) > 0) == (n % 2 == 0)


def test_ex9_aut_s3():
    s3 = G.symmetric_group(3)
    gens = [G.transposition(3, 0, 1), G.transposition(3, 1, 2)]
    auts = S.automorphisms(s3, G.mul, gens)
    inner = {tuple(G.mul(G.mul(g, x), G.inv(g)) for x in s3) for g in s3}
    assert len(auts) == 6 and {tuple(f[x] for x in s3) for f in auts} == inner


@pytest.mark.parametrize("n", [5, 8, 9, 12])
def test_ex10_aut_zn(n):
    auts = S.automorphisms(range(n), lambda x, y: (x + y) % n, [1])
    assert sorted(f[1] for f in auts) == sorted(G.units(n))
    assert all(f[x] == f[1] * x % n for f in auts for x in range(n))


def test_ex11_12_symmetric():
    s4 = G.symmetric_group(4)
    v4 = [p for p in s4 if G.sign(p) == 1 and G.mul(p, p) == G.identity(4)]
    fix = [p for p in s4 if p[3] == 3]
    assert len(v4) == 4 and G.is_normal(v4, s4)
    assert sorted(product_set(v4, fix)) == sorted(s4)
    a4 = [p for p in s4 if G.sign(p) == 1]
    assert sorted(product_set(a4, [G.identity(4), G.transposition(4, 0, 1)])) == sorted(s4)


@pytest.mark.parametrize(("n", "m"), [(7, 3), (5, 4), (6, 2), (8, 2), (9, 3)])
def test_ex16_is_group(n, m):
    for k in S.cyclic_twists(n, m):
        elements, op = S.cyclic_semidirect(n, m, k)
        assert S.is_group(elements, op)
        a, b, back = (1, 0), (0, 1), (0, m - 1)
        assert op(op(b, a), back) == (k % n, 0)


def test_ex16_counts():
    assert S.cyclic_twists(7, 5) == [1]
    assert len(S.twist_classes(11, 5)) == 2 and len(S.cyclic_twists(11, 5)) == 5
    # D₆ і ℤ₆ × ℤ₂ розрізняються порядками елементів
    direct = S.order_profile(*S.cyclic_semidirect(6, 2, 1))
    dihedral = S.order_profile(*S.cyclic_semidirect(6, 2, 5))
    assert direct[2] == 3 and dihedral[2] == 7
    with pytest.raises(ValueError, match="k\\^m"):
        S.cyclic_semidirect(7, 3, 3)


def test_ex14_affine_rule():
    # матриці [[A, t], [0, 1]] множаться за правилом (4)
    rng = np.random.default_rng(1)
    op = S.semidirect_op(np.add, np.matmul, np.matmul)
    x, y = [(rng.normal(size=2), rng.normal(size=(2, 2))) for _ in range(2)]

    def lift(p):
        return np.block([[p[1], p[0][:, None]], [np.zeros((1, 2)), np.eye(1)]])

    assert np.allclose(lift(op(x, y)), lift(x) @ lift(y))


def test_task_wallpaper():
    # у pg квадрат елемента поза T — ненульовий зсув, тож доповнення немає; у pm є відбиття
    assert all(S.glide_square(m, n) != (0, 0) for m in range(-5, 5) for n in range(-5, 5))
    for m, n in itertools.product(range(-3, 4), repeat=2):
        g = lambda p, m=m, n=n: (p[0] + 0.5 + m, -p[1] + n)  # noqa: E731
        x, y = g(g((0.3, 0.7)))
        assert (x - 0.3, y - 0.7) == pytest.approx(S.glide_square(m, n))
    assert len(S.wallpaper("pg", S.strip_motif(), 3, 2)) == 12


def test_task_music():
    # ℤ₁₂ ≅ ℤ₃ × ℤ₄: ізоморфізм додавання
    assert len({S.note_torus(x) for x in range(12)}) == 12
    for x, y in itertools.product(range(12), repeat=2):
        a, b = S.note_torus(x), S.note_torus(y)
        assert S.note_torus((x + y) % 12) == ((a[0] + b[0]) % 3, (a[1] + b[1]) % 4)
    assert S.cyclic_twists(12, 2) == [1, 5, 7, 11] == G.units(12)
    chords = set(S.triads().values())
    assert len(chords) == 24
    group = [(t, k) for t in range(12) for k in (1, 11)]
    start = S.triads()["C"]
    images = [frozenset((k * x + t) % 12 for x in start) for t, k in group]
    assert set(images) == chords and len(images) == 24
    # x → 7x переводить хроматичну гаму в квінтове коло, а тризвуки — ні
    assert [7 * x % 12 for x in range(12)][:4] == [0, 7, 2, 9]
    assert frozenset(7 * x % 12 for x in start) not in chords


def test_task_robot():
    eps, n = math.radians(0.1), 100
    path = S.drive(np.full(n, eps), np.ones(n))
    assert path[-1, 1] == pytest.approx(eps * n * (n - 1) / 2, rel=0.01)
    rng = np.random.default_rng(0)
    ends = S.drive(rng.normal(size=(20000, n)) * eps, np.ones((20000, n)))[:, -1]
    k = np.arange(1, n)
    assert np.std(ends[:, 1]) == pytest.approx(eps * math.sqrt((k**2).sum()), rel=0.03)
    # закон множення: другий відрізок повертається першим поворотом
    turns, steps = rng.normal(size=6), rng.normal(size=6)
    whole = S.drive(turns, steps)[-1]
    first, rest = S.drive(turns[:2], steps[:2])[-1], S.drive(turns[2:], steps[2:])[-1]
    a = turns[:2].sum()
    r = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    assert np.allclose(whole, first + r @ rest)


@given(st.integers(0, 10**6))
@settings(max_examples=25)
def test_task_network_symmetry(seed):
    rng = np.random.default_rng(seed)
    theta = tuple(rng.normal(size=6) for _ in range(3))
    p, s = rng.permutation(6), rng.choice([-1, 1], size=6)
    other = S.act_weights(p, s, theta)
    x = np.linspace(-3, 3, 41)
    assert np.allclose(S.net(theta, x), S.net(other, x))
    assert all(
        np.allclose(a, b) for a, b in zip(S.canonical(theta), S.canonical(other), strict=True)
    )
    # закон напівпрямого добутку: (s, p)(s′, p′) = (s · s′∘p, p′∘p)
    q, r = rng.permutation(6), rng.choice([-1, 1], size=6)
    twice = S.act_weights(p, s, S.act_weights(q, r, theta))
    once = S.act_weights(q[p], s * r[p], theta)
    assert all(np.allclose(a, b) for a, b in zip(twice, once, strict=True))


def test_task_network_barrier():
    x = np.linspace(-2, 2, 81)
    y = np.sin(3 * x)
    theta = S.train_net(x, y, 5)
    other = S.act_weights([1, 2, 3, 4, 0], [1, -1, 1, 1, -1], theta)
    base = S.loss(theta, x, y)
    assert base < 1e-3 and S.loss(other, x, y) == pytest.approx(base)
    assert S.loss(S.blend([0.5, 0.5], [theta, other]), x, y) > 100 * base
    assert 2**8 * math.factorial(8) == 10_321_920


def test_task_order_21():
    assert S.cyclic_twists(7, 3) == [1, 2, 4] and S.twist_classes(7, 3) == {
        frozenset({1}),
        frozenset({1, 2, 4}),
    }
    elements, op = S.cyclic_semidirect(7, 3, 2)
    assert S.order_profile(elements, op) == {1: 1, 3: 14, 7: 6}
    assert S.order_profile(*S.cyclic_semidirect(7, 3, 1)) == {1: 1, 3: 2, 7: 6, 21: 12}
    # група дій x → 2ʲx + i зберігає сім трійок {1, 2, 4} + i — площину Фано
    lines = {frozenset((q + i) % 7 for q in (1, 2, 4)) for i in range(7)}
    assert all(
        frozenset((pow(2, j, 7) * x + i) % 7 for x in line) in lines
        for i, j in elements
        for line in lines
    )
    assert all(len(a & b) == 1 for a, b in itertools.combinations(lines, 2))
