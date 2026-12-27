"""Вінберг, гл. 9 §6: нормалізація Нетер, теорема про нулі, розмірність, незвідні компоненти."""

import itertools
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import affine_varieties as V
from mathkit.core.mvpoly import mv_add, mv_eval, mv_mul, mv_pow, mv_scale, mv_sub, total_degree, var
from mathkit.core.noetherian import exact, groebner, in_ideal, in_radical

small = st.integers(-4, 4)
F = Fraction
X, Y, Z = (exact(var(i, 3)) for i in range(3))
ONE = exact({(0, 0, 0): 1})


@given(st.lists(small, min_size=6, max_size=6), small)
def test_thm2_shear_makes_monic(c, a):
    f = exact(dict(zip([(2, 0), (1, 1), (0, 2), (1, 0), (0, 1), (0, 0)], c, strict=True)))
    if not f or total_degree(f) < 2:
        return
    assert V.shear(f, [F(a)]).get((0, 2), 0) == V.top_value(f, [F(a)])


def test_thm2_nagata_over_finite_field():
    # над F₂ для f = xy(x + y) жоден зсув не годиться, а заміна Нагати — годиться
    f = {(2, 1): 1, (1, 2): 1}
    assert all(V.top_value(f, [a]) % 2 == 0 for a in (0, 1))
    g = V.nagata(f, 4)
    top = total_degree(g)
    assert g[(0, top)] % 2 == 1


def test_thm3_field_is_finite():
    # ℚ[x, 1/x] — скінченнопороджена, але не поле: x − 1 необоротний, бо є гомоморфізм x ↦ 1;
    # натомість ℚ[x]/(x² − 2) — поле, скінченне над ℚ
    rel = exact({(1, 1): 1, (0, 0): -1})
    assert groebner([rel, exact({(1, 0): 1, (0, 0): -1})]) != [exact({(0, 0): 1})]
    assert groebner([exact({(2,): 1, (0,): -2}), exact({(1,): 1, (0,): -1})]) == [exact({(0,): 1})]


def test_thm5_nullstellensatz():
    # x дорівнює нулю на многовиді {x² + y² = 1, y = 1}: у перетині з колом лише точка дотику
    gens = [exact({(2, 0): 1, (0, 2): 1, (0, 0): -1}), exact({(0, 1): 1, (0, 0): -1})]
    x = exact({(1, 0): 1})
    assert not in_ideal(x, gens)
    assert in_ideal(exact({(2, 0): 1}), gens)
    assert in_radical(x, gens)
    assert not in_radical(exact({(1, 0): 1, (0, 0): -1}), gens)


def test_ex_real_field_fails():
    # x² + y² + 1 не має дійсних нулів, але одиниця в ідеалі не лежить: є комплексна точка (i, 0)
    f = {(2, 0): 1, (0, 2): 1, (0, 0): 1}
    assert mv_eval(f, (1j, 0)) == 0
    assert groebner([exact(f)]) != [exact({(0, 0): 1})]
    assert all(V.certificate([exact(f)], d) is None for d in (2, 3, 4))


def test_thm6_components_give_zero_divisors():
    # на парі осей xy = 0 функції x та y ненульові, а добуток — нуль
    axes = [exact({(1, 1): 1})]
    x, y = exact({(1, 0): 1}), exact({(0, 1): 1})
    assert not in_radical(x, axes) and not in_radical(y, axes)
    assert in_ideal(mv_mul(x, y), axes)


@pytest.mark.parametrize("d", [1, 2, 3, 4, 5])
def test_def5_dimension_as_growth(d):
    t = np.linspace(0, 2 * np.pi, 400, endpoint=False)
    circle = np.stack([np.cos(t), np.sin(t)], axis=1)
    figure8 = np.stack([np.cos(t), np.sin(2 * t)], axis=1)
    assert V.hilbert_function(circle, d) == 2 * d + 1
    if d >= 4:
        assert V.hilbert_function(figure8, d) == 4 * d - 2  # степінь 4: 4d + 1 − 3
    cloud = np.random.default_rng(d).uniform(-1, 1, (400, 2))
    assert V.hilbert_function(cloud, d) == (d + 1) * (d + 2) // 2


def test_ex_spiral_is_dense():
    # спіраль — не алгебраїчна крива: жоден многочлен малого степеня на ній не зникає
    t = np.linspace(0.3, 6 * np.pi, 600)
    spiral = np.stack([t * np.cos(t), t * np.sin(t)], axis=1)
    for d in (1, 2, 3, 4, 5):
        assert V.hilbert_function(spiral, d) == (d + 1) * (d + 2) // 2


@given(st.floats(-3, 3), st.floats(-3, 3))
def test_task_hyperbola(a, x):
    # напрямок проєкції (a, 1): x = y₁ + a·y₂, y = y₂; рівняння xy = 1 стає a·y₂² + y₁·y₂ − 1 = 0
    g = V.shear({(1, 1): 1, (0, 0): -1}, [a])
    assert g.get((0, 2), 0) == a
    if abs(a) > 1e-3:
        roots = np.roots([a, x, -1])
        for y2 in roots:
            assert abs((x + a * y2) * y2 - 1) < 1e-6 * (1 + abs(y2) ** 2)


def test_task_twisted_cubic():
    f1, f2 = mv_sub(Y, mv_mul(X, X)), mv_sub(mv_mul(X, Z), mv_mul(Y, Y))
    # xz − y² = x(z − x³) − (y + x²)(y − x²)
    x3 = mv_mul(X, mv_mul(X, X))
    rhs = mv_sub(mv_mul(X, mv_sub(Z, x3)), mv_mul(mv_add(Y, mv_mul(X, X)), f1))
    assert f2 == rhs
    for t in (F(-2), F(1, 3), F(5)):
        for point in ((t, t**2, t**3), (F(0), F(0), t)):
            assert mv_eval(f1, point) == mv_eval(f2, point) == 0
    # третє рівняння відрізає пряму
    f3 = mv_sub(Z, mv_mul(X, Y))
    assert mv_eval(f3, (0, 0, 1)) != 0
    assert in_ideal(f2, [f1, f3])


def test_task_certificates():
    x, y = exact({(1, 0): 1}), exact({(0, 1): 1})
    one = exact({(0, 0): 1})
    circle = mv_sub(mv_add(mv_mul(x, x), mv_mul(y, y)), one)
    system = [circle, mv_sub(mv_add(x, y), one), mv_sub(x, y)]
    gs = V.certificate(system, 2)
    assert V.combination(system, gs) == one
    # пряма x + y = 2 не перетинає кола над ℝ, але комплексні точки є — сертифіката немає
    far = [circle, mv_sub(mv_add(x, y), mv_scale(one, 2))]
    assert V.certificate(far, 4) is None
    r = V.line_circle(2.0)
    assert np.allclose(r**2 + (2 - r) ** 2, 1) and np.all(np.abs(r.imag) > 0.1)
    # дійсний сертифікат: 1 + ½(x − y)² лежить в ідеалі, тож дійсних розв.язків немає
    lhs = mv_add(one, mv_scale(mv_pow(mv_sub(x, y), 2, 2), F(1, 2)))
    rhs = mv_sub(
        mv_scale(circle, 1),
        mv_scale(mv_mul(mv_add(mv_add(x, y), mv_scale(one, 2)), far[1]), F(1, 2)),
    )
    assert lhs == rhs


def test_task_kepler():
    rng = np.random.default_rng(1)
    pts = rng.normal(size=(5, 6))
    assert V.transcendence_degree(V.kepler_integrals, pts) == 5
    for s in pts:
        e, ang, a = np.split(V.kepler_integrals(s), [1, 4])
        assert abs(ang @ a) < 1e-9 * (1 + ang @ ang) * (1 + a @ a)
        assert np.isclose(a @ a, 1 + 2 * e[0] * (ang @ ang))
    times = np.linspace(0, 40, 801)
    start = [1.0, 0.0, 0.0, 1.2]
    pure, perturbed = V.orbit(start, times), V.orbit(start, times, delta=0.03)
    assert np.ptp(V.lrl_vector(pure), axis=0).max() < 1e-5
    assert np.ptp(V.lrl_vector(perturbed), axis=0).max() > 0.3
    # замкнена орбіта — крива степеня 2, збурена — ні
    assert V.hilbert_function(pure[:, :2], 3, 1e-6) == 7
    assert V.hilbert_function(perturbed[:, :2], 3, 1e-6) == 10


def test_task_hidden_class():
    rng = np.random.default_rng(2)
    expected = {1: 1, 2: 3, 3: 7, 4: 9}
    for n, dim in expected.items():
        pts = rng.uniform(0.15, 0.85, (4, 2 * n + 1))
        assert V.transcendence_degree(lambda s, n=n: V.hidden_class(s, n), pts) == dim
    # одна ознака без прихованого класу: незалежність — поверхня p00·p11 = p01·p10
    for a, b in itertools.product((0.2, 0.7), repeat=2):
        p = V.hidden_class([1.0, a, b, 0.5, 0.5], 2)
        assert np.isclose(p[0] * p[3], p[1] * p[2])


def test_prop3_exchange():
    # A = K[t², t³]: базисом трансцендентності є і t², і t³, і t² + t³ — завжди один елемент
    pts = np.random.default_rng(3).uniform(0.5, 2, (4, 1))
    maps = [lambda s: [s[0] ** 2], lambda s: [s[0] ** 3], lambda s: [s[0] ** 2, s[0] ** 3]]
    assert [V.transcendence_degree(m, pts) for m in maps] == [1, 1, 1]
    rel = mv_sub(mv_pow(exact({(1, 0): 1}), 3, 2), mv_pow(exact({(0, 1): 1}), 2, 2))
    assert all(mv_eval(rel, (F(t) ** 2, F(t) ** 3)) == 0 for t in range(-3, 4))


def test_thm7_smaller_dimension():
    # N = коло на сфері M: розмірності 1 < 2, це видно з росту функції Гільберта
    rng = np.random.default_rng(4)
    v = rng.normal(size=(500, 3))
    sphere = v / np.linalg.norm(v, axis=1)[:, None]
    t = np.linspace(0, 2 * np.pi, 200, endpoint=False)
    ring = np.stack([0.8 * np.cos(t), 0.8 * np.sin(t), 0 * t + 0.6], axis=1)
    assert [V.hilbert_function(sphere, d) for d in (1, 2, 3)] == [4, 9, 16]
    assert [V.hilbert_function(ring, d) for d in (1, 2, 3)] == [3, 5, 7]


def test_task_hidden_class_recovery():
    rng = np.random.default_rng(5)
    for _ in range(20):
        params = rng.uniform(0.1, 0.9, 7)
        params[0] = rng.uniform(0.1, 0.45)
        table = V.hidden_class(params, 3)
        if np.abs(params[1:4] - params[4:]).min() < 0.05:
            continue
        assert np.allclose(V.recover_hidden_class(table), params, atol=1e-7)
    # дві ознаки: різні параметри — однакові спостереження
    a = V.hidden_class([0.5, 0.8, 0.8, 0.2, 0.2], 2)
    b = V.hidden_class([0.5, 0.9, 0.725, 0.1, 0.275], 2)
    assert np.allclose(a, b)
