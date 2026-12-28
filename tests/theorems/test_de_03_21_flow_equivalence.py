"""Арнольд, §21: грубі випадки в R³, лінійна й гладка еквівалентність потоків; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st
from scipy.linalg import expm

from mathkit.core import flow_equivalence as F

seeds = st.integers(0, 10_000)


def _block(p, w, s):
    return np.array([[p, w, 0], [-w, p, 0], [0, 0, s]], dtype=float)


CASES = {
    "1": np.diag([-3.0, -2, -1]),
    "2": np.diag([-2.0, -1, 1]),
    "3": _block(-2, 3, -1),
    "4": _block(-1, 3, -2),
    "5": _block(-1, 3, 1),
}


def test_ten_rough_cases():
    for name, a in CASES.items():
        assert F.spectral_case(a) == name
        assert F.spectral_case(-a) == name + "'"
    for a in (_block(0, 1, -1), _block(-1, 1, -1), _block(1, 1, 0), np.diag([-1.0, 0, 1])):
        assert F.spectral_case(a) == ""


@given(seeds)
def test_every_generic_operator_is_one_of_ten(seed):
    a = np.random.default_rng(seed).normal(size=(3, 3))
    case = F.spectral_case(a)
    assert case[:1] in "12345"
    assert case
    # тип не міняється від малого збурення
    w = np.linalg.eigvals(a)
    gap = min(np.abs(w.real).min(), min(abs(w[i] - w[j]) for i in range(3) for j in range(i)))
    if gap > 0.1 and len({round(x, 1) for x in w.real}) >= 2 and case[0] in "125":
        assert F.spectral_case(a + 1e-4 * np.ones((3, 3))) == case


@given(seeds)
def test_linear_equivalence_is_equality_of_spectra(seed):
    rng = np.random.default_rng(seed)
    a, g = rng.normal(size=(4, 4)), rng.normal(size=(4, 4)) + 3 * np.eye(4)
    b = g @ a @ np.linalg.inv(g)
    h = F.conjugator(a, b, 1e-6)
    assert h is not None
    assert np.allclose(h @ a, b @ h, atol=1e-6)
    assert np.allclose(h @ expm(0.7 * a), expm(0.7 * b) @ h, atol=1e-5)
    assert F.conjugator(a, b + 0.1 * np.eye(4)) is None


def test_multiple_roots_break_the_theorem():
    # задача 1 (с. 202): однакові власні числа, але hEh⁻¹ = E ≠ жорданова клітка
    e, j = np.eye(2), np.array([[1.0, 1], [0, 1]])
    assert np.allclose(np.linalg.eigvals(e), np.linalg.eigvals(j))
    rng = np.random.default_rng(0)
    for _ in range(20):
        h = rng.normal(size=(2, 2))
        assert np.allclose(h @ e @ np.linalg.inv(h), e)
    # норма потоків росте по-різному, хоч яке h
    assert np.linalg.norm(expm(9 * j)) / math.exp(9) > 9
    assert np.linalg.norm(expm(9 * e)) / math.exp(9) < 2


def test_same_curves_different_flows():
    # задача 2 (с. 201): e^t і e^{2t} мають ті самі фазові криві, але не лінійно еквівалентні
    x, t = np.linspace(-2, 2, 9), 0.8
    assert np.allclose(F.power_map(math.exp(t) * x, 2), math.exp(2 * t) * F.power_map(x, 2))
    eps = np.array([1e-2, 1e-4, 1e-6])
    assert np.all(F.power_map(eps, 2) / eps < 0.02)  # похідна в нулі 0: h⁻¹ негладке
    assert np.all(F.power_map(eps, 0.5) / eps > 9)


@given(seeds)
def test_derivative_at_the_fixed_point_conjugates(seed):
    # п. 4: h = g∘k нелінійне, k(x, y) = (x, y + x²) комутує з потоком diag(1, 2); похідна H = g дає HA = BH
    rng = np.random.default_rng(seed)
    a, g = np.diag([1.0, 2]), rng.normal(size=(2, 2)) + 3 * np.eye(2)
    b = g @ a @ np.linalg.inv(g)

    def h(x):
        return g @ np.array([x[0], x[1] + x[0] ** 2])

    x = rng.normal(size=2)
    assert np.allclose(h(expm(0.6 * a) @ x), expm(0.6 * b) @ h(x))
    d = 1e-5
    jac = np.stack([(h(d * e) - h(-d * e)) / (2 * d) for e in np.eye(2)], 1)
    assert np.allclose(jac @ a, b @ jac, atol=1e-6)


def test_task_vortices():
    g = np.array([[0.2, -2.0, 0.3], [1.5, 0.1, -0.4], [0.1, 0.2, -0.3]])
    q, r, d = F.qr_invariants(g)
    assert q == pytest.approx(2.98, abs=0.001)
    assert r == pytest.approx(0.723, abs=0.001)
    assert d > 0
    w = np.linalg.eigvals(g)
    assert np.allclose(w**3 + q * w + r, 0, atol=1e-9)
    assert F.spectral_case(g) == "5'"
    # стік у ванні: стискання в площині, витягування вздовж осі
    bath = _block(-0.5, 6, 1)
    q, r, d = F.qr_invariants(bath)
    assert (q > 0, r < 0, d > 0) == (True, True, True)
    # тотожність із задачі
    a, om = 0.7, 1.9
    q, r, d = F.qr_invariants(_block(a, om, -2 * a))
    assert q == pytest.approx(om**2 - 3 * a**2)
    assert r == pytest.approx(2 * a * (a**2 + om**2))
    assert d == pytest.approx(om**2 * (9 * a**2 + om**2) ** 2)


@given(st.lists(st.floats(0, 0.4), min_size=1, max_size=60), st.integers(1, 8))
def test_task_two_limiters_agree(gaps, burst):
    arrivals = np.cumsum(gaps)
    assert np.array_equal(F.bucket(arrivals, 10, burst), F.timestamp_limiter(arrivals, 10, burst))


def test_task_burst():
    ok = F.timestamp_limiter(np.zeros(9), 10, 5)
    assert ok.sum() == 5
    ok = F.bucket(np.arange(0, 10, 0.02), 10, 5)
    assert abs(ok.sum() - (10 * 10 + 5)) <= 1


def test_task_analog_computer():
    car = F.oscillator(1500 / 300, 30000 / 300)
    box = F.circuit(5, 1, 0.01)
    assert np.allclose(
        np.sort_complex(np.linalg.eigvals(car)), np.sort_complex(np.linalg.eigvals(box))
    )
    h = np.diag([1.0, 0.01])  # U = x, I = C ẋ
    assert np.allclose(h @ car, box @ h)
    fast = F.circuit(5 / 1, 0.01, 1e-4)
    assert np.allclose(
        np.sort_complex(np.linalg.eigvals(fast)), np.sort_complex(100 * np.linalg.eigvals(car))
    )
    lam = np.linalg.eigvals(car)[0]
    assert lam.real == pytest.approx(-2.5)
    assert abs(lam.imag) == pytest.approx(9.68, abs=0.01)
    assert F.log_period(lam) == pytest.approx(0.197, abs=0.002)
    assert F.conjugator(car, fast) is None


def test_task_same_network():
    a1, b1, c1 = np.array([[0.9, 0.2], [-0.2, 0.9]]), np.array([1.0, 0]), np.array([1.0, 1])
    t = np.array([[2.0, 1], [1, 1]])
    a2, b2, c2 = t @ a1 @ np.linalg.inv(t), t @ b1, c1 @ np.linalg.inv(t)
    assert np.allclose(a2, [[0.3, 1.0], [-0.4, 1.5]])
    assert np.allclose(b2, [2, 1])
    assert np.allclose(c2, [0, 1])
    assert np.allclose(F.responses(a1, b1, c1, 30), F.responses(a2, b2, c2, 30))
    # h відновлюється з виходів: стовпці b, Ab
    k1, k2 = np.stack([b1, a1 @ b1], 1), np.stack([b2, a2 @ b2], 1)
    assert np.allclose(k2 @ np.linalg.inv(k1), t)
    # середнє ваг двох рівних мереж — інша мережа
    mean = F.responses((a1 + a2) / 2, (b1 + b2) / 2, (c1 + c2) / 2, 30)
    assert np.abs(mean - F.responses(a1, b1, c1, 30)).max() > 0.3
