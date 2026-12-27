"""Шварц, т. 2, гл. VI §5: орієнтація многовидів, лист Мебіуса, дві сторони гіперповерхні."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import manifold_orientation as W
from mathkit.core import manifolds as M
from mathkit.core import orientation as R

angle = st.floats(-10, 10)
coord = st.floats(-2, 2)


def _det(f, x, h=1e-6):
    x = np.asarray(x, float)
    return np.linalg.det(np.array([(f(x + e) - f(x - e)) / (2 * h) for e in np.eye(len(x)) * h]).T)


@given(coord, coord)
def test_thm21_stereographic_atlas(a, b):
    # перехід між двома стереографічними картами — інверсія, якобіан −1/|u|⁴: карти не узгоджені;
    # відбиття однієї координати це виправляє
    if a * a + b * b < 0.05:
        return
    d = _det(M.stereo_transition, [a, b])
    assert d == pytest.approx(-1 / (a * a + b * b) ** 2, rel=1e-4)
    assert _det(lambda u: M.stereo_transition(u * [-1, 1]), [a, b]) > 0


@given(st.floats(0.1, 3), angle, st.floats(0.1, 3), angle)
def test_thm20_sign_is_locally_constant(r, p, s, q):
    # θ₂ = θ₁·sign det Φ′₂₁ для полярних і декартових координат: якобіан r > 0 скрізь
    def polar(u):
        return np.array([u[0] * math.cos(u[1]), u[0] * math.sin(u[1])])

    assert np.sign(_det(polar, [r, p])) == np.sign(_det(polar, [s, q])) == 1


@given(angle, st.floats(-0.6, 0.6))
def test_eq5_6_mobius_chart(phi, rho):
    h = 1e-6
    d_phi, d_rho, nu = W.mobius_frame(phi, rho)
    num = (W.mobius_band(phi + h, rho) - W.mobius_band(phi - h, rho)) / (2 * h)
    assert np.allclose(d_phi, num, atol=1e-6)
    assert abs(d_phi @ d_rho) < 1e-12 and np.isclose(d_rho @ d_rho, 1)
    assert np.linalg.matrix_rank(np.array([d_phi, d_rho, nu])) == 3
    assert np.allclose(W.mobius_band(phi + 2 * math.pi, -rho), W.mobius_band(phi, rho))


@given(angle)
def test_thm23_mobius_not_orientable(phi):
    before, after = W.mobius_frame(phi), W.mobius_frame(phi + 2 * math.pi)
    assert np.allclose(before[0], after[0]) and np.allclose(before[1], -after[1])
    assert np.allclose(before[2], -after[2])
    assert np.allclose(before[2], W.mobius_frame(phi + 4 * math.pi)[2])


@given(st.lists(st.complex_numbers(max_magnitude=3), min_size=4, max_size=4))
def test_thm24_complex_manifolds(z):
    a = np.array(z).reshape(2, 2)
    d = np.linalg.det(R.realification(a))
    assert d == pytest.approx(abs(np.linalg.det(a)) ** 2, abs=1e-6 * (1 + abs(d)))


@given(st.floats(0, 6.28), coord, coord)
def test_thm29_entering_vectors(t, vx, vy):
    # еліпс f = x²/4 + y² − 1; область f < 0. Вектор виходить ⇔ f′(x)·X > 0
    def f(p):
        return p[0] ** 2 / 4 + p[1] ** 2 - 1

    x = np.array([2 * math.cos(t), math.sin(t)])
    v = np.array([vx, vy])
    slope = np.array([x[0] / 2, 2 * x[1]]) @ v
    if abs(slope) < 1e-2:
        return
    assert np.sign(f(x + 1e-4 * v)) == np.sign(slope)


@pytest.mark.parametrize("n", [2, 3, 4, 5])
def test_thm30_coordinate_hyperplanes(n):
    # дотичному базису e₁,…,ê_k,…,e_N відповідає трансверсальний вектор (−1)^{k−1} e_k
    for k in range(n):
        tangent = [e for j, e in enumerate(np.eye(n)) if j != k]
        sign = np.sign(np.linalg.det(np.array([np.eye(n)[k], *tangent])))
        assert sign == (-1) ** k
        assert np.allclose(R.vector_product(*tangent), (-1) ** k * np.eye(n)[k])


def test_ex_meshes():
    cases = {
        "cylinder": ({"close_v": False}, 0, True),
        "mobius": ({"close_v": False, "flip_u": True}, 0, False),
        "torus": ({}, 0, True),
        "klein": ({"flip_u": True}, 0, False),
        "projective": ({"flip_u": True, "flip_v": True}, 1, False),
    }
    for options, chi, orientable in cases.values():
        faces, count = W.glued_grid(7, 6, **options)
        assert count == len({v for f in faces for v in f})
        assert W.euler_characteristic(faces) == chi
        assert (not W.orient_mesh(faces)[1]) == orientable


def test_task_mesh():
    pts, faces = W.icosphere(2)
    assert W.euler_characteristic(faces) == 2
    rng = np.random.default_rng(0)
    mixed = [f if rng.random() < 0.5 else (f[0], f[2], f[1]) for f in faces]
    sign, conflicts, order = W.orient_mesh(mixed)
    assert not conflicts and len(order) == len(faces)
    fixed = W.apply_signs(mixed, sign)
    if W.signed_volume(pts, fixed) < 0:
        fixed = [(a, c, b) for a, b, c in fixed]
    volume = W.signed_volume(pts, fixed)
    shift = np.array([5, 0, 0])
    assert 3.9 < volume < 4 * math.pi / 3
    for a, b, c in fixed:
        normal = np.cross(pts[b] - pts[a], pts[c] - pts[a])
        assert normal @ (pts[a] + pts[b] + pts[c]) > 0
    # об'єм не залежить від початку координат, а для переплутаних граней — залежить
    assert W.signed_volume(pts + shift, fixed) == pytest.approx(volume)
    assert abs(W.signed_volume(pts + shift, mixed) - W.signed_volume(pts, mixed)) > 0.1


def _blob(n=400):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    r = 1 + 0.45 * np.cos(5 * t) + 0.2 * np.sin(2 * t)
    return np.stack([r * np.cos(t), r * np.sin(t)], axis=1)


@given(st.floats(-1.8, 1.8), st.floats(-1.8, 1.8), st.floats(0, 6.28))
def test_task_parity(x, y, angle_):
    r, t = math.hypot(x, y), math.atan2(y, x)
    edge = 1 + 0.45 * math.cos(5 * t) + 0.2 * math.sin(2 * t)
    if abs(r - edge) < 0.02 or r < 1e-3:
        return
    d = (math.cos(angle_), math.sin(angle_))
    assert W.is_inside((x, y), _blob(), d) == (r < edge)


def test_task_cut():
    # після розрізу вздовж середнього кола нормаль повертається за два оберти й більше не перевертається
    phi = np.linspace(0, 4 * math.pi, 400)
    piece = W.mobius_band(phi, 0.3)
    assert np.allclose(piece[:, 0], piece[:, -1])
    assert np.linalg.norm(piece[:, 0] - piece[:, 200]) > 0.5
    start, end = W.mobius_frame(0, 0.3), W.mobius_frame(4 * math.pi, 0.3)
    assert np.allclose(start[2], end[2])
    # сітка: лист із непарною кількістю смуг без середньої — одна зв'язна орієнтовна частина
    faces, _ = W.glued_grid(12, 5, close_v=False, flip_u=True)
    rest = [f for k, f in enumerate(faces) if (k // 2) % 5 != 2]
    _, conflicts, order = W.orient_mesh(rest)
    reached = _component(rest)
    assert reached == len(rest) == len(order) and not conflicts
    # розріз на третині ширини: дві частини — вузький лист Мебіуса та довга двобічна смуга
    middle = [f for k, f in enumerate(faces) if (k // 2) % 5 == 2]
    assert W.orient_mesh(middle)[1]


def _component(faces):
    seen, stack = {0}, [0]
    edges = [{frozenset((f[i], f[(i + 1) % 3])) for i in range(3)} for f in faces]
    while stack:
        k = stack.pop()
        for q in range(len(faces)):
            if q not in seen and edges[k] & edges[q]:
                seen.add(q)
                stack.append(q)
    return len(seen)


@given(st.floats(0.3, 2), st.floats(0, 6.28))
def test_task_eigenvectors(r, phase):
    def loop(center):
        return lambda t: (
            center + r * math.cos(2 * math.pi * t + phase),
            r * math.sin(2 * math.pi * t + phase),
        )

    assert W.carry_vector(loop(0.0))[1] == -1
    assert W.carry_vector(loop(3.0))[1] == 1
    a, b = loop(0.0)(0.2)
    v = W.eigen_direction(a, b)
    assert np.allclose(np.array([[a, b], [b, -a]]) @ v, math.hypot(a, b) * v)


@pytest.mark.parametrize("n", range(1, 8))
def test_task_projective(n):
    # антипод зберігає орієнтацію Sⁿ рівно для непарних n: ℝP³ (обертання) орієнтовний, ℝP² — ні
    assert W.antipode_sign(n) == (-1) ** (n + 1)
