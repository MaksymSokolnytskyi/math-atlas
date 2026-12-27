"""al.05.06: ермітові простори — півторалінійні функції (33)–(34), ермітовість, поляризація,
нормальний вигляд і закон інерції (35), Якобі й Сильвестр, унітарні матриці, проєкція,
Коші — Буняковський; задачі — ряди Фур'є як проєкції, кубіт, інерція форми."""

import math

import numpy as np
import pytest
from hypothesis import assume, example, given, settings
from hypothesis import strategies as st

from mathkit.core import hermitian as H

cplx = st.complex_numbers(max_magnitude=3, allow_nan=False, allow_infinity=False)


def vec(n):
    return st.lists(cplx, min_size=n, max_size=n).map(lambda v: np.array(v, dtype=complex))


def mat(n):
    return st.lists(cplx, min_size=n * n, max_size=n * n).map(
        lambda v: np.array(v, dtype=complex).reshape(n, n)
    )


def herm(n):
    return mat(n).map(lambda a: a + H.star(a))


# ── означення 1, (33)–(34) ────────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(mat(3), vec(3), vec(3), vec(3), cplx)
def test_def1_sesquilinear(a, x, x2, y, lam):
    """α(x₁ + x₂, y) = α(x₁, y) + α(x₂, y), α(λx, y) = λ̄α(x, y), а за другим — лінійна."""
    assert H.sesq(a, x + x2, y) == pytest.approx(H.sesq(a, x, y) + H.sesq(a, x2, y), abs=1e-8)
    assert H.sesq(a, lam * x, y) == pytest.approx(np.conj(lam) * H.sesq(a, x, y), abs=1e-8)
    assert H.sesq(a, x, lam * y) == pytest.approx(lam * H.sesq(a, x, y), abs=1e-8)


@settings(max_examples=60, deadline=None)
@given(mat(3), mat(3), vec(3), vec(3))
def test_34_change_of_basis(a, c, x, y):
    """A′ = C*AC: α(Cx′, Cy′) = x′*A′y′ — координати в новому базисі."""
    a2 = H.change_basis(a, c)
    assert H.sesq(a2, x, y) == pytest.approx(H.sesq(a, c @ x, c @ y), abs=1e-6)
    basis = [c[:, j] for j in range(3)]
    assert np.allclose(H.form_matrix(lambda u, v: H.sesq(a, u, v), basis), a2, atol=1e-8)


def test_transpose_instead_of_star_is_wrong():
    """Контрприклад до (34) з Cᵀ замість C*: для C = iE маємо C*AC = A, а CᵀAC = −A."""
    a = np.array([[1, 2j], [-2j, 3]])
    c = 1j * np.eye(2)
    assert np.allclose(H.change_basis(a, c), a)
    assert np.allclose(c.T @ a @ c, -a)


@settings(max_examples=60, deadline=None)
@given(herm(3), vec(3), vec(3))
def test_hermitian_matrix_iff_function(a, x, y):
    """α ермітова ⇔ A* = A; діагональ дійсна; iα — косоермітова; q(x) = α(x, x) дійсне."""
    assert H.is_hermitian(a)
    assert H.sesq(a, y, x) == pytest.approx(np.conj(H.sesq(a, x, y)), abs=1e-8)
    assert np.allclose(np.diag(a).imag, 0)
    assert H.is_skew_hermitian(1j * a)
    assert abs(H.sesq(a, x, x).imag) < 1e-8


@settings(max_examples=60, deadline=None)
@given(herm(3), vec(3), vec(3))
def test_polarization(a, x, y):
    """α відновлюється з q за двома тотожностями с. 231; q ≡ 0 ⇒ α ≡ 0."""
    q = lambda v: H.sesq(a, v, v).real  # noqa: E731
    assert H.polarization(q, x, y) == pytest.approx(H.sesq(a, x, y), abs=1e-7)


def test_polarization_needs_hermitian():
    """Контрприклад: для неермітової (кососиметричної) A функція q(x) = x*Ax може бути ≡ 0
    на дійсних x, але для комплексних ні; а косоермітова дає чисто уявні q — поляризація з
    дійсної частини q втрачає α. A = [[0, 1], [−1, 0]]: Re q ≡ 0, хоча α ≠ 0."""
    a = np.array([[0, 1], [-1, 0]], dtype=complex)
    rng = np.random.default_rng(1)
    for _ in range(20):
        v = rng.normal(size=2) + 1j * rng.normal(size=2)
        assert abs(H.sesq(a, v, v).real) < 1e-12
    assert H.sesq(a, np.array([1, 0]), np.array([0, 1])) == 1


def test_motivation_no_positive_symmetric_form():
    """с. 230: для симетричної білінійної q на ℂⁿ q(ix) = −q(x) — не буває додатно визначеної."""
    b = np.eye(2)
    q, qi = H.symmetric_q_not_definite(b, np.array([1.0, 2.0]))
    assert q == 5 and qi == -5
    q2, _ = H.symmetric_q_not_definite(b, np.array([1.0, 1j]))
    assert q2 == 0  # ізотропний ненульовий вектор


# ── (35), закон інерції, Якобі, Сильвестр ─────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(herm(4))
def test_35_normal_form(a):
    """C*AC = diag(1, …, 1, −1, …, −1, 0, …, 0); k + l = rk A."""
    c, (k, neg) = H.normal_form(a)
    d = H.change_basis(a, c)
    expected = np.diag([1.0] * k + [-1.0] * neg + [0.0] * (4 - k - neg))
    assert np.allclose(d, expected, atol=1e-6)
    assert k + neg == 4 - H.kernel_dim(a, tol=1e-9)


@settings(max_examples=40, deadline=None)
@given(herm(3), mat(3))
@example(np.diag([0, 0, 2e-5]).astype(complex), np.diag([1, 1, 0.0625]).astype(complex))
def test_law_of_inertia(a, c):
    """Закон інерції: (k, l) не залежать від базису (C невироджена)."""
    if abs(np.linalg.det(c)) < 1e-2:
        c = c + 3 * np.eye(3)
    if abs(np.linalg.det(c)) < 1e-2:
        return
    # C стискає власні числа не більш ніж у σ_min² разів; майже нульові для допуску нерозрізненні
    size = np.abs(np.linalg.eigvalsh(a))
    shrink = min(1.0, np.linalg.svd(c, compute_uv=False)[-1] ** 2)
    assume(np.all((size < 1e-12) | (size * shrink > 1e-5)))
    assert H.inertia(H.change_basis(a, c), tol=1e-7) == H.inertia(a, tol=1e-7)


@settings(max_examples=60, deadline=None)
@given(mat(3))
def test_det_star_and_real_det(a):
    """det A* = conj det A ⇒ визначник ермітової матриці дійсний."""
    assert np.linalg.det(H.star(a)) == pytest.approx(np.conj(np.linalg.det(a)), abs=1e-6)
    h = a + H.star(a)
    assert abs(np.linalg.det(h).imag) < 1e-6 * (1 + abs(np.linalg.det(h)))


@settings(max_examples=60, deadline=None)
@given(herm(3))
def test_jacobi_and_gram_schmidt(a):
    """Метод Якобі: інерція за знаками кутових мінорів; ортогоналізація дає
    C*AC = diag(δ₁, δ₂/δ₁, δ₃/δ₂)."""
    d = H.leading_minors(a)
    if min(abs(v) for v in d) < 1e-3:
        return
    assert H.jacobi_inertia(a) == H.inertia(a)
    c = H.gram_schmidt_jacobi(a)
    diag = [d[0], d[1] / d[0], d[2] / d[1]]
    assert np.allclose(H.change_basis(a, c), np.diag(diag), atol=1e-6 * (1 + max(map(abs, diag))))


def test_sylvester():
    """Критерій Сильвестра і контрприклад: δ₁ > 0, але δ₂ < 0."""
    pd = np.array([[2, 1j, 0], [-1j, 2, 1j], [0, -1j, 2]])
    assert H.sylvester_pd(pd) and H.inertia(pd) == (3, 0)
    nd = np.array([[1, 2j], [-2j, 1]])
    assert H.leading_minors(nd)[0] > 0 and not H.sylvester_pd(nd) and H.inertia(nd) == (1, 1)


def test_task3_inertia_of_cross_form():
    """Задача 3: α(x, y) = x̄₁y₂ + x̄₂y₁ ермітова з інерцією (1, 1); δ₁ = 0, тож метод Якобі не
    працює в цьому базисі, але працює в базисі (e₁ + e₂, e₂)."""
    a = np.array([[0, 1], [1, 0]], dtype=complex)
    assert H.inertia(a) == (1, 1)
    with pytest.raises(ValueError):
        H.jacobi_inertia(a)
    c = np.array([[1, 0], [1, 1]], dtype=complex)
    assert H.jacobi_inertia(H.change_basis(a, c)) == (1, 1)


# ── ермітів простір ───────────────────────────────────────────────────────────


@settings(max_examples=80, deadline=None)
@given(vec(4), vec(4))
def test_cauchy_bunyakovsky_and_triangle(x, y):
    """|(x, y)| ≤ |x||y| і |x + y| ≤ |x| + |y| (с. 232–233, «докажіть»)."""
    assert abs(H.inner(x, y)) <= H.norm(x) * H.norm(y) + 1e-9
    assert H.norm(x + y) <= H.norm(x) + H.norm(y) + 1e-9


def test_cb_equality_for_complex_multiples():
    """Рівність у Коші — Буняковському при y = λx з комплексним λ (не лише дійсним)."""
    x = np.array([1 + 1j, 2, -1j])
    y = (0.3 - 2j) * x
    assert abs(H.inner(x, y)) == pytest.approx(H.norm(x) * H.norm(y))


@settings(max_examples=60, deadline=None)
@given(mat(3))
def test_unitary_qr_and_det(a):
    """Q з QR — унітарна: C*C = E ⇔ CC* = E (задача 1, два способи); |det C| = 1."""
    q, _ = np.linalg.qr(a + 4 * np.eye(3))
    assert H.is_unitary(q) and H.unitary_rows(q)
    assert abs(np.linalg.det(q)) == pytest.approx(1)


@settings(max_examples=60, deadline=None)
@given(cplx, cplx, st.floats(0, 2 * math.pi))
def test_task4_su2(a, b, phi):
    """Задача 4: [[a, b], [−e^{iφ}b̄, e^{iφ}ā]] з |a|² + |b|² = 1 унітарна, det = e^{iφ}."""
    r = math.hypot(abs(a), abs(b))
    if r < 1e-3:
        return
    u = H.su2(a / r, b / r, phi)
    assert H.is_unitary(u, tol=1e-8)
    assert np.linalg.det(u) == pytest.approx(complex(math.cos(phi), math.sin(phi)), abs=1e-8)


def test_unitary_vs_det_counterexample():
    """|det C| = 1 не дає унітарності: diag(2i, 1/2)."""
    c = np.diag([2j, 0.5])
    assert abs(np.linalg.det(c)) == pytest.approx(1) and not H.is_unitary(c)


def test_pauli_hermitian_unitary():
    """σₓ, σ_y, σ_z — ермітові й унітарні; власні значення ±1, інерція (1, 1)."""
    for s in H.pauli():
        assert H.is_hermitian(s) and H.is_unitary(s) and H.inertia(s) == (1, 1)


@settings(max_examples=60, deadline=None)
@given(vec(3), vec(3), vec(3))
def test_projection_order_matters(x, u, v):
    """pr_U x = Σ (eᵢ, x)/(eᵢ, eᵢ) eᵢ: x − pr_U x ⟂ U; формула з (x, eᵢ) дає спряжені коефіцієнти."""
    basis = H.gram_schmidt([u + np.array([1, 0, 0]), v + np.array([0, 1, 0])])
    if min(H.norm(e) for e in basis) < 1e-3:
        return
    p = H.projection(x, basis)
    for e in basis:
        assert abs(H.inner(e, x - p)) < 1e-7 * (1 + H.norm(x))


def test_projection_wrong_order_counterexample():
    """x = i·e₁, U = ⟨e₁⟩: правильна проєкція i·e₁, «формула (29)» дає −i·e₁."""
    e1 = np.array([1, 0], dtype=complex)
    x = np.array([1j, 0])
    assert np.allclose(H.projection(x, [e1]), x)
    assert np.allclose(H.projection_wrong_order(x, [e1]), -x)


@settings(max_examples=40, deadline=None)
@given(vec(3), vec(3))
def test_realification(x, y):
    """Re (x, y) — евклідів добуток (Re x, Im x)·(Re y, Im y); Im (x, y) кососиметрична."""
    assert H.inner(x, y).real == pytest.approx(float(H.realify(x) @ H.realify(y)), abs=1e-8)
    assert H.symplectic_part(x, y) == pytest.approx(-H.symplectic_part(y, x), abs=1e-8)
    assert H.symplectic_part(x, x) == pytest.approx(0, abs=1e-8)


# ── задачі ────────────────────────────────────────────────────────────────────


def test_task2_fourier_projection_of_x():
    """Задача 2: e_k = e^{2πikx} ортонормовані в прикладі 2; (e_k, x) = i/(2πk), (e₀, x) = 1/2;
    ρ(x, T_N)² = 1/12 − Σ_{k≤N} 1/(2π²k²) → 0, звідки Σ 1/k² = π²/6."""
    f = lambda t: t  # noqa: E731
    assert H.fourier_coefficient(f, 0) == pytest.approx(0.5)
    for k in (1, 2, 5):
        assert H.fourier_coefficient(f, k) == pytest.approx(1j / (2 * math.pi * k), abs=1e-10)
    for n in (1, 3, 10):
        exact = 1 / 12 - sum(1 / (2 * math.pi**2 * k * k) for k in range(1, n + 1))
        assert H.fourier_distance_sq(f, n) == pytest.approx(exact, abs=1e-9)
    tail = H.fourier_distance_sq(f, 200)  # = Σ_{k>200} 1/(2π²k²) ∈ (1/(2π²·201), 1/(2π²·200))
    assert 1 / (2 * math.pi**2 * 201) < tail < 1 / (2 * math.pi**2 * 200)
    g = lambda t: math.cos(2 * math.pi * t) + math.sin(4 * math.pi * t)  # noqa: E731
    assert H.fourier_distance_sq(g, 2) == pytest.approx(0, abs=1e-10)  # g ∈ T₂


def test_example2_orthonormal_exponentials():
    """(e_j, e_k) = δ_jk для e_k = e^{2πikx} у C[0, 1] зі скалярним добутком ∫ f̄ g."""
    for j in range(-2, 3):
        for k in range(-2, 3):
            fk = lambda t, k=k: math.cos(2 * math.pi * k * t)  # noqa: E731
            gk = lambda t, k=k: math.sin(2 * math.pi * k * t)  # noqa: E731
            val = H.fourier_coefficient(fk, j) + 1j * H.fourier_coefficient(gk, j)
            assert val == pytest.approx(1.0 if j == k else 0.0, abs=1e-10)


@settings(max_examples=60, deadline=None)
@given(vec(2), vec(2), cplx, cplx, st.floats(0, 2 * math.pi))
def test_task4_unitary_rotates_bloch_sphere(psi, phi, a, b, t):
    """Задача 4: унітарна U зберігає |(ψ, φ)|² = (1 + ⟨b_ψ, b_φ⟩)/2, тож діє на сфері Блоха
    ізометрією; rz(θ) — поворот навколо осі z на кут θ."""
    if min(H.norm(psi), H.norm(phi), math.hypot(abs(a), abs(b))) < 1e-2:
        return
    r = math.hypot(abs(a), abs(b))
    u = H.su2(a / r, b / r, t)
    bp, bf = H.bloch_vector(psi), H.bloch_vector(phi)
    assert np.linalg.norm(bp) == pytest.approx(1)
    assert H.transition_probability(psi, phi) == pytest.approx((1 + bp @ bf) / 2, abs=1e-8)
    assert H.bloch_vector(u @ psi) @ H.bloch_vector(u @ phi) == pytest.approx(bp @ bf, abs=1e-8)
    rot = H.bloch_vector(H.rz(t) @ psi)
    c, s = math.cos(t), math.sin(t)
    assert rot == pytest.approx([c * bp[0] - s * bp[1], s * bp[0] + c * bp[1], bp[2]], abs=1e-8)
