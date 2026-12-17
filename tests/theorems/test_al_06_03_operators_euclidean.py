"""Вінберг, гл. 6 §3 — лінійні оператори й білінійні функції в евклідовому просторі: (19)–(21),
пропозиції 1–3, теореми 1–4, приклади 1–5, задачі 1–2 і ермітів випадок; контрприклади на
умови (неортонормований базис, косий проектор, невироджений оператор у теоремі 4)."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.linalg import polar as scipy_polar

from mathkit.core import linear_operators as L

seeds = st.integers(0, 10_000)
dims = st.integers(2, 5)


def _rand(rng, n):
    return rng.standard_normal((n, n))


def _sym(rng, n):
    a = _rand(rng, n)
    return (a + a.T) / 2


def _orth(rng, n):
    q, r = np.linalg.qr(_rand(rng, n))
    return q * np.sign(np.diag(r))


def _spd(rng, n):
    a = _rand(rng, n)
    return a @ a.T + n * np.eye(n)


# ── (18)–(21) ──────────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_19_bilinear_matrix(seed, n):
    """(19): матриця φ_𝒜(x, y) = (x, 𝒜y) — це A в ортонормованому базисі і G·A в базисі з
    матрицею Грама G (а не A — контрприклад на умову ортонормованості)."""
    rng = np.random.default_rng(seed)
    a, g = _rand(rng, n), _spd(rng, n)
    x, y = rng.standard_normal(n), rng.standard_normal(n)
    assert np.allclose(L.bilinear_of_operator(a, np.eye(n)), a)
    phi = L.bilinear_of_operator(a, g)
    assert x @ phi @ y == pytest.approx(x @ g @ (a @ y))
    assert not np.allclose(phi, a)


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_20_adjoint(seed, n):
    """(20): (𝒜*x, y) = (x, 𝒜y); матриця 𝒜* — Aᵀ лише в ортонормованому базисі."""
    rng = np.random.default_rng(seed)
    a, g = _rand(rng, n), _spd(rng, n)
    s = L.adjoint(a, g)
    x, y = rng.standard_normal(n), rng.standard_normal(n)
    assert (s @ x) @ g @ y == pytest.approx(x @ g @ (a @ y))
    assert np.allclose(L.adjoint(a), a.T)
    assert not np.allclose(s, a.T)
    assert np.allclose(L.adjoint(s, g), a)  # 𝒜** = 𝒜


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_21_orthogonal_iff_isometry(seed, n):
    """(21) і поляризація: (𝒜x, 𝒜y) = (x, y) ⇔ |𝒜x| = |x|; 2E зберігає кути, але не довжини."""
    rng = np.random.default_rng(seed)
    o = _orth(rng, n)
    x, y = rng.standard_normal(n), rng.standard_normal(n)
    assert L.is_orthogonal_op(o)
    assert (o @ x) @ (o @ y) == pytest.approx(x @ y)
    assert np.linalg.norm(o @ x) == pytest.approx(np.linalg.norm(x))
    pol = (np.linalg.norm(x + y) ** 2 - np.linalg.norm(x) ** 2 - np.linalg.norm(y) ** 2) / 2
    assert pol == pytest.approx(x @ y)
    assert not L.is_orthogonal_op(2 * np.eye(n))


def test_examples_1_3_projector_reflection():
    """Приклади 1, 3: ортогональні проектор і відбиття — симетричний і ортогональний оператори;
    косі (паралельно неортогональному W) — ні."""
    u = np.array([[1.0], [2.0], [2.0]]) / 3
    p = u @ u.T
    assert L.is_symmetric_op(p) and np.allclose(p @ p, p)
    r = 2 * p - np.eye(3)
    assert L.is_orthogonal_op(r) and L.is_symmetric_op(r)
    oblique = L.projector(np.array([[1.0], [0.0]]), np.array([[1.0], [1.0]]))
    assert np.allclose(oblique @ oblique, oblique) and not L.is_symmetric_op(oblique)
    assert not L.is_orthogonal_op(2 * oblique - np.eye(2))


# ── пропозиція 1, теорема 1, наслідки ─────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(seeds, st.integers(3, 5), st.integers(1, 2))
def test_prop1_orthogonal_complement(seed, n, k):
    """Пропозиція 1: U інваріантний ⇒ U^⊥ інваріантний (симетричний, кососиметричний,
    ортогональний); для зсуву [[1, 1], [0, 1]] — ні."""
    rng = np.random.default_rng(seed)
    a = _sym(rng, n)
    _, v = np.linalg.eigh(a)
    u, perp = v[:, :k], v[:, k:]
    assert np.allclose(perp.T @ (a @ u), 0)  # U інваріантний
    assert np.allclose(u.T @ (a @ perp), 0)  # U^⊥ інваріантний
    o = _orth(rng, n)
    t, q = L.real_schur_blocks(o)
    m = 1 if abs(t[1, 0]) < 1e-9 else 2  # перший блок дійсної форми Шура — інваріантний
    assert np.allclose(q[:, :m].T @ o @ q[:, m:], 0, atol=1e-8)
    shear = np.array([[1.0, 1.0], [0.0, 1.0]])
    assert (shear @ [0.0, 1.0])[0] != 0  # ⟨e₂⟩ = ⟨e₁⟩^⊥ не інваріантний


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_thm1_jacobi(seed, n):
    """Теорема 1 конструктивно (Якобі): QᵀAQ = diag(λ), Q ортогональна; λ — ті самі, що в eigh."""
    rng = np.random.default_rng(seed)
    a = _sym(rng, n)
    w, q = L.jacobi_eigen(a)
    assert L.is_orthogonal_op(q, tol=1e-9)
    assert np.allclose(q.T @ a @ q, np.diag(w), atol=1e-9)
    assert np.allclose(np.sort(w), np.linalg.eigvalsh(a))


@settings(max_examples=60, deadline=None)
@given(st.floats(-50, 50), st.floats(-50, 50), st.floats(-50, 50))
def test_thm1_discriminant(a, b, c):
    """Доведення теореми 1 при n = 2: D = (a + c)² − 4(ac − b²) = (a − c)² + 4b² ≥ 0."""
    d = (a + c) ** 2 - 4 * (a * c - b * b)
    assert d == pytest.approx((a - c) ** 2 + 4 * b * b, abs=1e-6) and d >= -1e-9


def test_thm1_needs_symmetry():
    """Контрприклади на умову: поворот Π(π/2) — немає дійсних власних векторів; зсув — є один,
    але не базис."""
    assert np.all(np.abs(np.linalg.eigvals(L.rotation(math.pi / 2)).imag) > 0.5)
    assert L.eigenspace_dim([[1, 1], [0, 1]], 1) == 1


@settings(max_examples=40, deadline=None)
@given(seeds, st.integers(3, 5))
def test_cor1_orthogonal_eigenspaces(seed, n):
    """Наслідок 1: dim V_λ = кратність, власні підпростори для різних λ ортогональні."""
    rng = np.random.default_rng(seed)
    q = _orth(rng, n)
    lam = np.array([1.0, 1.0, -2.0, 3.0, 3.0][:n])
    a = q @ np.diag(lam) @ q.T
    for t in set(lam):
        assert np.linalg.matrix_rank(a - t * np.eye(n), tol=1e-8) == n - np.sum(lam == t)
    _, v = np.linalg.eigh(a)
    assert np.allclose(v.T @ v, np.eye(n), atol=1e-9)


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_cor2_principal_axes(seed, n):
    """Наслідок 2, (22): у базисі Q — q(Qy) = Σ λᵢ yᵢ²."""
    rng = np.random.default_rng(seed)
    a = _sym(rng, n)
    w, q = L.principal_axes(a)
    y = rng.standard_normal(n)
    x = q @ y
    assert x @ a @ x == pytest.approx(float(np.sum(w * y * y)))


@settings(max_examples=25, deadline=None)
@given(seeds, dims)
def test_prop2_rayleigh(seed, n):
    """Пропозиція 2: максимум q на сфері — власний вектор, максимум — найбільше λ."""
    rng = np.random.default_rng(seed)
    q = _orth(rng, n)
    lam = np.sort(rng.uniform(-3, 3, n))
    lam[-1] = lam[-2] + 1.0  # відокремлене найбільше
    a = q @ np.diag(lam) @ q.T
    x, val = L.rayleigh_ascent(a, rng.standard_normal(n), steps=2000, lr=0.1)
    assert val == pytest.approx(lam[-1], abs=1e-6)
    assert np.allclose(a @ x, val * x, atol=1e-5)


# ── теореми 2–3, приклад 4, задача 1 ───────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(seeds, st.integers(2, 6))
def test_thm2_skew(seed, n):
    """Теорема 2: кососиметричний — блоки H(aᵢ) і нулі в ортонормованому базисі."""
    rng = np.random.default_rng(seed)
    b = _rand(rng, n)
    a = b - b.T
    t, q = L.real_schur_blocks(a, tol=1e-8)
    assert L.is_orthogonal_op(q, tol=1e-9)
    assert np.allclose(np.diag(t), 0, atol=1e-8)
    assert np.allclose(t, -t.T, atol=1e-8)
    blocks = sorted(abs(t[i + 1, i]) for i in range(n - 1) if abs(t[i + 1, i]) > 1e-8)
    assert np.allclose(blocks, L.skew_canonical(a), atol=1e-7)
    assert len(blocks) == n // 2  # загальне положення: нулів n mod 2


@settings(max_examples=40, deadline=None)
@given(seeds, st.integers(2, 6))
def test_thm3_orthogonal(seed, n):
    """Теорема 3: Π(αᵢ), −1, 1; звідси tr = Σ 2cos αᵢ + n₊ − n₋, det = (−1)^{n₋}."""
    rng = np.random.default_rng(seed)
    o = _orth(rng, n)
    angles, nm, np_ = L.orthogonal_canonical(o)
    assert 2 * len(angles) + nm + np_ == n
    assert np.trace(o) == pytest.approx(sum(2 * math.cos(x) for x in angles) + np_ - nm)
    assert np.linalg.det(o) == pytest.approx((-1) ** nm)


def test_thm3_euler():
    """Теорема Ейлера (n = 3): det = 1 ⇒ поворот навколо осі; det = −1 ⇒ дзеркальний поворот."""
    r = L.rotation_axis([1, 2, 2], 0.7)
    angles, nm, np_ = L.orthogonal_canonical(r)
    assert angles == pytest.approx([0.7]) and (nm, np_) == (0, 1)
    angles, nm, np_ = L.orthogonal_canonical(-r)  # дзеркальний поворот на π − 0.7
    assert angles == pytest.approx([math.pi - 0.7]) and (nm, np_) == (1, 0)


@pytest.mark.parametrize("al, be", [(0.3, 1.1), (2.0, -0.4), (-1.3, 2.5)])
def test_example4_o2(al, be):
    """Приклад 4: s_α s_β = s_{α+β}, s_α r_β = r_{β+α/2}, r_β s_α = r_{β−α/2}, r_α r_β = s_{2(α−β)}."""
    s, r = L.rotation, L.reflection_line
    assert np.allclose(s(al) @ s(be), s(al + be))
    assert np.allclose(s(al) @ r(be), r(be + al / 2))
    assert np.allclose(r(be) @ s(al), r(be - al / 2))
    assert np.allclose(r(al) @ r(be), s(2 * (al - be)))


@settings(max_examples=40, deadline=None)
@given(seeds, st.integers(2, 6))
def test_problem1_reflections_generate(seed, n):
    """Задача 1: O(V) породжується відбиттями відносно гіперплощин — не більш як n штук."""
    rng = np.random.default_rng(seed)
    o = _orth(rng, n)
    hs = L.reflections_of(o)
    assert len(hs) <= n
    prod = np.eye(n)
    for h in hs:
        assert L.is_orthogonal_op(h) and np.linalg.det(h) == pytest.approx(-1)
        prod = prod @ h
    assert np.allclose(prod, o, atol=1e-9)
    assert (-1) ** len(hs) == pytest.approx(np.linalg.det(o))


# ── пропозиція 3, теорема 4, задача 2 ──────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_prop3_sqrt(seed, n):
    """Пропозиція 3: ℬ = 𝒞², 𝒞 додатно визначений симетричний, і він єдиний: інші корені
    (зі зміною знаку на власному підпросторі) не додатно визначені."""
    rng = np.random.default_rng(seed)
    b = _spd(rng, n)
    c = L.sqrt_pos_def(b)
    assert np.allclose(c @ c, b) and L.is_symmetric_op(c) and np.all(np.linalg.eigvalsh(c) > 0)
    w, v = np.linalg.eigh(b)
    other = v @ np.diag(np.sqrt(w) * np.array([-1] + [1] * (n - 1))) @ v.T
    assert np.allclose(other @ other, b) and np.min(np.linalg.eigvalsh(other)) < 0
    with pytest.raises(ValueError):
        L.sqrt_pos_def(-b)


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_thm4_polar(seed, n):
    """Теорема 4: 𝒜 = 𝒞𝒪 і розклад єдиний (збігається з scipy.linalg.polar, side='left')."""
    rng = np.random.default_rng(seed)
    a = _rand(rng, n)
    c, o = L.polar(a)
    assert np.allclose(c @ o, a)
    assert L.is_symmetric_op(c) and np.all(np.linalg.eigvalsh(c) > 0)
    assert L.is_orthogonal_op(o, tol=1e-8)
    u, p = scipy_polar(a, side="left")
    assert np.allclose(u, o, atol=1e-8) and np.allclose(p, c, atol=1e-8)


def test_thm4_needs_nondegenerate():
    """Контрприклад: для виродженого 𝒜 = diag(1, 0) 𝒞 = diag(1, 0) не додатно визначений, а 𝒪
    не єдиний — годяться E і diag(1, −1)."""
    a = np.diag([1.0, 0.0])
    c = np.diag([1.0, 0.0])
    for o in (np.eye(2), np.diag([1.0, -1.0])):
        assert np.allclose(c @ o, a)
    with pytest.raises(ValueError):
        L.sqrt_pos_def(a @ a.T)


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_problem2_svd(seed, n):
    """Задача 2: A = O₁DO₂, D > 0 — сингулярні числа (єдині з точністю до порядку)."""
    rng = np.random.default_rng(seed)
    a = _rand(rng, n)
    o1, d, o2 = L.svd_from_polar(a)
    assert np.allclose(o1 @ d @ o2, a)
    assert L.is_orthogonal_op(o1, tol=1e-8) and L.is_orthogonal_op(o2, tol=1e-8)
    assert np.allclose(np.sort(np.diag(d)), np.sort(np.linalg.svd(a, compute_uv=False)))


# ── ермітів випадок (с. 255–258) ───────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_hermitian_spectra(seed, n):
    """Ермітів — дійсні власні значення, косоермітів — чисто уявні, унітарний — |λ| = 1."""
    rng = np.random.default_rng(seed)
    z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    h = (z + z.conj().T) / 2
    assert L.is_hermitian(h) and np.allclose(np.linalg.eigvals(h).imag, 0, atol=1e-9)
    assert np.allclose(np.linalg.eigvals(1j * h).real, 0, atol=1e-9)
    u, _ = np.linalg.qr(z)
    assert L.is_unitary(u) and np.allclose(np.abs(np.linalg.eigvals(u)), 1)


@settings(max_examples=40, deadline=None)
@given(seeds, dims)
def test_complexification_hermitian(seed, n):
    """с. 257: добуток у V(ℂ) ермітів, і 𝒜_ℂ симетричного 𝒜 — ермітів: (u, 𝒜v) = (𝒜u, v)."""
    rng = np.random.default_rng(seed)
    a = _sym(rng, n)
    x1, y1, x2, y2 = (rng.standard_normal(n) for _ in range(4))
    ip = L.complexified_inner
    assert ip(x2, y2, x1, y1) == pytest.approx(ip(x1, y1, x2, y2).conjugate())
    assert ip(x1, y1, a @ x2, a @ y2) == pytest.approx(ip(a @ x1, a @ y1, x2, y2))
    assert ip(x1, y1, x1, y1).real > 0 and ip(x1, y1, x1, y1).imag == pytest.approx(0)
    # другий доказ теореми 1: власний вектор x + iy 𝒜_ℂ ⇒ x або y — власний для 𝒜
    w, v = np.linalg.eig(a.astype(complex))
    x, y = v[:, 0].real, v[:, 0].imag
    vec = x if np.linalg.norm(x) > np.linalg.norm(y) else y
    assert np.allclose(a @ vec, w[0].real * vec, atol=1e-8)


# ── задачі ─────────────────────────────────────────────────────────────────────


def test_task_quadric_axes():
    """Задача 3: 5x² + 4xy + 8y² = 36 — еліпс x′²/9 + y′²/4 = 1, осі вздовж (1, 2) і (2, −1)."""
    q = np.array([[5.0, 2.0], [2.0, 8.0]])
    w, v = L.principal_axes(q)
    assert w == pytest.approx([9.0, 4.0])
    assert abs(v[:, 0] @ np.array([1, 2]) / math.sqrt(5)) == pytest.approx(1)
    assert (36 / w) ** 0.5 == pytest.approx([2.0, 3.0])


def test_task_euler_composition():
    """Задача 4: R_x(90°)·R_z(90°) — поворот на 120° навколо (1, −1, 1)."""
    m = L.rotation_axis([1, 0, 0], math.pi / 2) @ L.rotation_axis([0, 0, 1], math.pi / 2)
    assert np.allclose(m, [[0, -1, 0], [0, 0, -1], [1, 0, 0]], atol=1e-12)
    axis, ang = L.rotation_axis_angle(m)
    assert ang == pytest.approx(2 * math.pi / 3)
    assert np.allclose(axis, np.array([1, -1, 1]) / math.sqrt(3))


def test_task_shear_polar():
    """Задача 5: зсув [[1, 1], [0, 1]] = 𝒞𝒪: розтяги φ і 1/φ (золотий перетин), поворот на
    −arctan(1/2)."""
    c, o = L.polar(np.array([[1.0, 1.0], [0.0, 1.0]]))
    phi = (1 + math.sqrt(5)) / 2
    assert np.sort(np.linalg.eigvalsh(c)) == pytest.approx([1 / phi, phi])
    assert math.atan2(o[1, 0], o[0, 0]) == pytest.approx(-math.atan(0.5))


def test_task_kabsch():
    """Задача 6 (Прокруст/Кабш): обертання, що найкраще суміщає хмари, відновлюється з
    полярного розкладу крос-коваріації; шум дає похибку порядку шуму."""
    rng = np.random.default_rng(7)
    r_true = L.rotation_axis([1, 1, 0], 1.1)
    p = rng.standard_normal((3, 200))
    p -= p.mean(axis=1, keepdims=True)
    q = r_true @ p + 0.01 * rng.standard_normal((3, 200))
    q -= q.mean(axis=1, keepdims=True)
    r = L.kabsch(p, q)
    assert np.linalg.det(r) == pytest.approx(1) and np.allclose(r, r_true, atol=5e-3)
