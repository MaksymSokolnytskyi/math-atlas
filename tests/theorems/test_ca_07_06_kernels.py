"""Шабат, ч. 2, §6: формули Мартінеллі — Бохнера, Лере, Вейля, теорема Севері; задачі про квантовий
процесор, резонанс, рівноваги квадратичних систем і проєктор на частину спектра."""

from math import comb

import numpy as np
import pytest

from mathkit.core import integral_kernels as K

NODES, WEIGHTS = K.sphere_rule()
INSIDE = np.array([0.3 - 0.2j, 0.1 + 0.4j])


def _holomorphic(q):
    return np.exp(q[..., 0]) * (1 + q[..., 1] ** 2) + q[..., 0] * q[..., 1]


def test_martinelli_bochner():
    value = (WEIGHTS * _holomorphic(NODES) * K.martinelli_bochner(NODES, INSIDE)).sum()
    assert value == pytest.approx(_holomorphic(INSIDE), abs=1e-8)
    assert (
        abs((WEIGHTS * _holomorphic(NODES) * K.martinelli_bochner(NODES, [1.4, 0.9j])).sum()) < 1e-8
    )


def test_leray_for_the_ball():
    value = (WEIGHTS * _holomorphic(NODES) * K.leray(NODES, INSIDE)).sum()
    assert value == pytest.approx(_holomorphic(INSIDE), abs=1e-8)


def test_severi_condition():
    """Для ζ̄₁ умову Севері порушено: інтеграл поза кулею не нульовий."""
    outside = [1.3, 0.4]
    assert abs((WEIGHTS * np.conj(NODES[:, 0]) * K.martinelli_bochner(NODES, outside)).sum()) > 0.05
    assert abs((WEIGHTS * NODES[:, 0] * K.martinelli_bochner(NODES, outside)).sum()) < 1e-6


def test_weil():
    """W₁ = z₁², W₂ = z₂² + z₁, |W₁| < 1, |W₂| < 2: коефіцієнти Хефера (ζ₁ + z₁, 0), (1, ζ₂ + z₂)."""
    t = np.exp(2j * np.pi * np.arange(160) / 160)
    w1, w2 = np.meshgrid(t, 2 * t)
    z = np.array([0.3 + 0.2j, -0.4 + 0.5j])
    total = 0
    for s in (1, -1):
        a = s * np.sqrt(w1)
        for r in (1, -1):
            b = r * np.sqrt(w2 - a)
            hefer = (a + z[0]) * (b + z[1])
            f = np.exp(a) * (1 + b) + a * b**2
            # dζ₁∧dζ₂ = dw₁∧dw₂/(4ζ₁ζ₂), dw = i w dt
            total = (
                total
                + f * hefer / ((w1 - z[0] ** 2) * (w2 - z[1] ** 2 - z[0])) / (4 * a * b) * w1 * w2
            )
    assert total.mean() == pytest.approx(np.exp(z[0]) * (1 + z[1]) + z[0] * z[1] ** 2, abs=1e-8)


def test_moments_on_the_sphere():
    """∫|⟨ζ, z⟩|^{2k}dσ = |z|^{2k}/C(n + k − 1, k)."""
    z = np.array([0.6, 0.8j])
    for k in range(6):
        value = (WEIGHTS * np.abs(NODES @ np.conj(z)) ** (2 * k)).sum()
        assert value == pytest.approx(1 / comb(1 + k, k))


def test_task_quantum():
    rng = np.random.default_rng(3)
    size = 2**12
    p = np.abs(K.random_state(rng, size)) ** 2
    assert size * (size * p**2).mean() == pytest.approx(2 * size / (size + 1), rel=0.1)
    ideal, _ = K.cross_entropy(p, K.noisy_outcomes(rng, p, 1.0, 100_000))
    noisy, error = K.cross_entropy(p, K.noisy_outcomes(rng, p, 0.1, 100_000))
    blind, _ = K.cross_entropy(p, rng.integers(size, size=100_000))
    assert ideal == pytest.approx(1, abs=0.12)
    assert noisy == pytest.approx(0.1, abs=0.03)
    assert abs(blind) < 0.05 and error == pytest.approx(1 / np.sqrt(100_000), rel=0.15)


M = [[0.5, 0.9], [0.6, -0.4]]


def test_task_resonance():
    """Після першого нуля мінімум на сфері лишається нулем; для одного параметра — ні."""
    small = [
        K.smallest_on_sphere(lambda a, b: K.loop_determinant(M, a, b), r)
        for r in (0.4, 0.8, 1.5, 2.0, 2.5, 4.0)
    ]
    assert small[0] > small[1] > 0.1
    assert max(small[2:]) < 1e-6
    angle = np.exp(2j * np.pi * np.arange(720) / 720)
    assert [np.abs(1 - 0.5 * r * angle).min() > 0.1 for r in (1, 2, 3)] == [True, False, True]


def test_minimum_is_on_the_sphere():
    rng = np.random.default_rng(1)
    v = rng.normal(size=(20000, 2, 2)) @ [1, 1j]
    v = 0.8 * v / np.linalg.norm(v, axis=1)[:, None] * rng.uniform(size=(20000, 1)) ** 0.25
    inside = np.abs(K.loop_determinant(M, v[:, 0], v[:, 1])).min()
    assert K.smallest_on_sphere(lambda a, b: K.loop_determinant(M, a, b), 0.8) <= inside + 1e-9


def test_task_saddles():
    rng = np.random.default_rng(2)
    seen = set()
    for _ in range(400):
        p, q = rng.normal(size=6), rng.normal(size=6)
        z = K.common_zeros(p, q)
        x, y = z.T
        assert np.abs(K.quadratic(p, x, y)).max() < 1e-6
        j = K.jacobian(p, q, x, y)
        if np.abs(j).min() < 1e-2:
            continue
        for line in (1 + 0 * x, x, y):
            assert abs((line / j).sum()) < 1e-6 * (1 + np.abs(line / j).sum())
        if np.abs(z.imag).max() < 1e-9:
            seen.add(int((j.real < 0).sum()))
    assert seen == {1, 2, 3}


def test_competition():
    for a, b, inner in ((0.5, 0.5, 1), (2.0, 2.0, -1)):
        p, q = K.competition(a, b)
        x = np.array([0, 1, 0, (1 - a) / (1 - a * b)])
        y = np.array([0, 0, 1, (1 - b) / (1 - a * b)])
        assert (
            np.abs(K.quadratic(p, x, y)).max() < 1e-12
            and np.abs(K.quadratic(q, x, y)).max() < 1e-12
        )
        j = K.jacobian(p, q, x, y)
        assert (1 / j).sum() == pytest.approx(0, abs=1e-12)
        assert np.sign(j[3]) == inner


def test_task_projector():
    rng = np.random.default_rng(0)
    h = K.insulator(200, rng)
    level, vectors = np.linalg.eigh(h)
    exact = vectors[:, level < 0] @ vectors[:, level < 0].T
    start = (np.eye(200) - h / np.abs(level).max()) / 2
    steps = K.purify(start, 9)
    assert np.abs(steps[-1] - exact).max() < 1e-12
    assert np.abs(exact[0, 40:]).max() < 1e-6  # далекі елементи зникають
    x = np.array([-1.3, -0.7, 0.4, 1.2])
    assert K.sign_series(x, 200) == pytest.approx(np.sign(x), abs=1e-6)
    assert K.sign_series(x, 2) == pytest.approx(x * (3 - x * x) / 2)


def test_problem_twelve():
    """f = ζ̄₁ζ₂ на торі: ∫f ζᵏ dζ = 0 для всіх k ≥ 0, хоча голоморфного продовження немає."""
    t = np.exp(2j * np.pi * np.arange(32) / 32)
    u, v = np.meshgrid(t, t)
    for k in range(4):
        for m in range(4):
            assert abs((np.conj(u) * v * u ** (k + 1) * v ** (m + 1)).mean()) < 1e-13
    assert abs((np.conj(u) * v * u * np.conj(v)).mean()) == pytest.approx(1)  # коефіцієнт c₋₁,₁
