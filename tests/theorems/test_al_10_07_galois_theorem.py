"""Гл. 10 §7 Вінберга (с. 471–478): відповідність Галуа, 17-кутник, радикали; задачі нотатки."""

import math

import numpy as np
import pytest

from mathkit.core import galois as G
from mathkit.core import galois_theory as T
from mathkit.core.groups import generate, identity, mul

ODD_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def test_thm1_lattice_of_x4_minus_2():
    a = 2**0.25
    roots = [a, 1j * a, -a, -1j * a]
    r, s = (1, 2, 3, 0), (0, 3, 2, 1)  # a → ia, i → i;  a → a, i → −i
    group = generate([r, s], mul, identity(4))
    subs = T.subgroups(group)
    assert len(group) == 8
    assert [len(h) for h in subs] == [1, 2, 2, 2, 2, 2, 4, 4, 4, 8]
    assert sum(T.is_normal(h, group) for h in subs) == 6
    # поле нерухомих елементів: орбіта числа під H має 1 елемент, під G — степінь поля
    fixed = {
        (s,): lambda x: x[0],
        (mul(mul(r, r), s),): lambda x: x[1],
        (mul(r, s),): lambda x: x[0] + x[1],
        (mul(mul(r, mul(r, r)), s),): lambda x: x[0] - x[1],
        (mul(r, r), s): lambda x: x[0] ** 2,
        (r,): lambda x: x[1] / x[0],
    }
    for gens, value in fixed.items():
        h = generate(list(gens), mul, identity(4))

        def act(g, value=value):
            return value([roots[g[j]] for j in range(4)])

        assert all(abs(act(g) - act(identity(4))) < 1e-9 for g in h)
        orbit = {
            (round(act(g).real, 6) + 0.0, round(complex(act(g)).imag, 6) + 0.0)
            for g in map(tuple, group)
        }
        assert len(orbit) == len(group) // len(h)


def test_thm1_product_formula():
    group = generate([(1, 2, 3, 0), (1, 0, 2, 3)], mul, identity(4))
    subs = T.subgroups(group)
    assert len(subs) == 30
    assert [len(h) for h in subs if T.is_normal(h, group)] == [1, 4, 12, 24]


def test_example2_subfields():
    # степінь Фробеніуса x → x^(2^m) нерухомо лишає 2^m елементів, m | 8
    for m in (1, 2, 4, 8):
        assert sum(T.gf256_pow(x, 2**m) == x for x in range(256)) == 2**m


@pytest.mark.parametrize("p", ODD_PRIMES)
def test_example3_gauss_sum(p):
    assert T.gauss_sum(p) ** 2 == pytest.approx((-1) ** ((p - 1) // 2) * p)


def test_example6_seventeen():
    assert T.seventeen() == pytest.approx(math.cos(2 * math.pi / 17), abs=1e-14)
    for count in (2, 4, 8):
        _, sums = T.periods(17, count)
        _, parents = T.periods(17, count // 2)
        half = count // 2
        for j in range(half):
            assert sums[j] + sums[j + half] == pytest.approx(parents[j])
    _, two = T.periods(17, 2)
    assert two[0] * two[1] == pytest.approx(-4)


def test_remark1_degree_four_not_enough():
    # степінь 4, але група S₄: корінь не побудувати циркулем
    freq = G.type_frequencies([1, -1, 0, 0, 1], 3000)  # x⁴ − x + 1
    assert {(4,), (3, 1), (2, 1, 1)} <= set(freq)


def test_quintic_not_solvable():
    freq = G.type_frequencies([2, -4, 0, 0, 0, 1], 3000)  # x⁵ − 4x + 2: три дійсні корені
    assert (5,) in freq
    assert (3, 2) in freq
    real = [z for z in np.roots([1, 0, 0, 0, -4, 2]) if abs(z.imag) < 1e-9]
    assert len(real) == 3


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("p", ODD_PRIMES)
def test_task_diffuser(p):
    wave = np.exp(2j * np.pi * np.array(T.wells(p)) / p)
    assert np.allclose(abs(np.fft.fft(wave)), math.sqrt(p))


def test_task_diffuser_numbers():
    wavelength = 340 / 500
    depth = [s * wavelength / 14 for s in T.wells(7)]
    assert max(depth) == pytest.approx(0.194, abs=1e-3)
    assert depth[1] == pytest.approx(0.0486, abs=1e-3)
    u = 0.5 * np.array([np.sin(0), 2 / 7])
    flat = T.scattering(np.zeros(7), u, width=0)
    rough = T.scattering(2 * np.pi * np.array(T.wells(7)) / 7, u, width=0)
    assert flat == pytest.approx([1, 0], abs=1e-9)
    assert rough == pytest.approx([7**-0.5] * 2)


def test_task_median():
    pts = T.pentagon((0, 1), (1, 2), 4.0)
    end = T.weiszfeld(pts, (3.1, 1.75), 300)[-1]
    f = T.median_polynomial((0, 1), (1, 2))
    assert f == [-1, -12, 328, -532, 322, -324, 200, -60, 15]
    assert end[1] == pytest.approx(0, abs=1e-9)
    assert np.polyval(f[::-1], end[0]) == pytest.approx(0, abs=1e-7)
    # далека точка: положення медіани від відстані не залежить
    far = T.weiszfeld(T.pentagon((0, 1), (1, 2), 400.0), (3.0, 0.4), 400)[-1]
    assert far == pytest.approx(end, abs=1e-9)
    freq = G.type_frequencies(f, 3000)
    assert (8,) in freq  # незвідний
    assert (7, 1) in freq  # цикл довжини 7
    assert (5, 2, 1) in freq  # п'ятий степінь — транспозиція
    # чотири точки опуклого чотирикутника — перетин діагоналей
    four = np.array([(0, 0), (3, 0), (4, 3), (0, 2)], float)
    cross = T.weiszfeld(four, (1, 1), 4000)[-1]
    assert cross == pytest.approx([24 / 17, 18 / 17], abs=1e-3)


def test_task_fold():
    roots = [2 * math.cos(2 * math.pi * k / 7) for k in (1, 2, 3)]
    for t in roots:
        first, second = T.fold(t, -1, -2, -1)
        assert first == pytest.approx([2 * t, -1])
        assert second[0] == pytest.approx(0, abs=1e-12)
        assert t**3 + t * t - 2 * t - 1 == pytest.approx(0, abs=1e-12)
    assert T.fold(0.5, -1, -2, -1)[1][0] != pytest.approx(0, abs=0.1)


def test_task_norm():
    inverse16 = {a: T.gf256_pow(a, 14) for a in range(256) if a and T.gf256_pow(a, 16) == a}
    assert len(inverse16) == 15
    for a in range(1, 256):
        n = T.norm16(a)
        assert n in inverse16
        assert T.gf256_mul(a, T.gf256_mul(T.gf256_pow(a, 16), inverse16[n])) == 1
    assert T.gf256_mul(0x53, 0xCA) == 1
