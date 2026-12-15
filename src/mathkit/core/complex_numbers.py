"""Поле комплексних чисел (Вінберг, гл. 1 §4): побудова як пар дійсних чисел (точна арифметика на
`Fraction`), спряження, тригонометрична форма, формула Муавра, корені n-го степеня, корені з
одиниці й ортогональність ДПФ, гаусові цілі й суми двох квадратів, кратні кути (Чебишов)."""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass
from fractions import Fraction

import numpy as np

# ── Побудова ℂ як пар (a, b) (с. 23) ──────────────────────────────────────────


@dataclass(frozen=True)
class Pair:
    """Пара (a, b) з операціями (a₁,b₁)+(a₂,b₂) = (a₁+a₂, b₁+b₂), (a₁,b₁)(a₂,b₂) = (a₁a₂−b₁b₂, a₁b₂+b₁a₂)."""

    a: Fraction
    b: Fraction

    @staticmethod
    def of(a, b=0) -> Pair:
        return Pair(Fraction(a), Fraction(b))

    def __add__(self, o: Pair) -> Pair:
        return Pair(self.a + o.a, self.b + o.b)

    def __neg__(self) -> Pair:
        return Pair(-self.a, -self.b)

    def __sub__(self, o: Pair) -> Pair:
        return self + (-o)

    def __mul__(self, o: Pair) -> Pair:
        return Pair(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a)

    def norm2(self) -> Fraction:
        """c c̄ = a² + b², формула (5)."""
        return self.a**2 + self.b**2

    def conj(self) -> Pair:
        """Комплексне спряження a + bi ↦ a − bi."""
        return Pair(self.a, -self.b)

    def inv(self) -> Pair:
        """Формула (4): (a, b)⁻¹ = (a/(a²+b²), −b/(a²+b²))."""
        n = self.norm2()
        if n == 0:
            raise ZeroDivisionError("нуль не оборотний")
        return Pair(self.a / n, -self.b / n)

    def to_complex(self) -> complex:
        return complex(float(self.a), float(self.b))


ONE = Pair.of(1, 0)
ZERO = Pair.of(0, 0)
I = Pair.of(0, 1)  # noqa: E741 — позначення Вінберга


# ── Тригонометрична форма, Муавр, корені (с. 25–26) ───────────────────────────


def polar(c: complex) -> tuple[float, float]:
    """(r, φ) з c = r(cos φ + i sin φ), φ ∈ ]−π, π]."""
    return abs(c), cmath.phase(c)


def from_polar(r: float, phi: float) -> complex:
    return complex(r * math.cos(phi), r * math.sin(phi))


def de_moivre(r: float, phi: float, n: int) -> complex:
    """[r(cos φ + i sin φ)]ⁿ = rⁿ(cos nφ + i sin nφ)."""
    return from_polar(r**n, n * phi)


def nth_roots(c: complex, n: int) -> np.ndarray:
    """Усі n розв'язків zⁿ = c (c ≠ 0): ⁿ√r (cos((φ+2πk)/n) + i sin((φ+2πk)/n)), k = 0..n−1."""
    r, phi = polar(c)
    k = np.arange(n)
    return r ** (1 / n) * np.exp(1j * (phi + 2 * np.pi * k) / n)


def roots_of_unity(n: int) -> np.ndarray:
    """εᵏ, ε = e^{2πi/n}, k = 0..n−1 — вершини правильного n-кутника."""
    return np.exp(2j * np.pi * np.arange(n) / n)


def dft_matrix(n: int) -> np.ndarray:
    """F_{jk} = ε^{−jk}; F F* = n I (ортогональність коренів з одиниці)."""
    j = np.arange(n)
    return np.exp(-2j * np.pi * np.outer(j, j) / n)


def power_sum_of_roots(n: int, m: int) -> complex:
    """Σ_{k<n} ε^{km} = n, якщо n | m, і 0 інакше."""
    return complex(np.sum(roots_of_unity(n) ** m))


def primitive_roots(n: int) -> np.ndarray:
    """Первісні корені n-го степеня: εᵏ з gcd(k, n) = 1 (їх φ(n))."""
    k = np.array([k for k in range(n) if math.gcd(k, n) == 1])
    return np.exp(2j * np.pi * k / n)


# ── Гаусові цілі: суми двох квадратів ──────────────────────────────────────────


def two_square_reps(n: int) -> list[tuple[int, int]]:
    """Усі (a, b), 0 ≤ a ≤ b, з a² + b² = n."""
    out = []
    for a in range(math.isqrt(n // 2) + 1):
        b2 = n - a * a
        b = math.isqrt(b2)
        if b * b == b2 and a <= b:
            out.append((a, b))
    return out


def brahmagupta(a: int, b: int, c: int, d: int) -> tuple[int, int]:
    """(a + bi)(c + di) = (ac − bd) + (ad + bc)i, тож (a²+b²)(c²+d²) = (ac−bd)² + (ad+bc)²."""
    return a * c - b * d, a * d + b * c


# ── Кратні кути: cos nφ як многочлен від cos φ (Муавр + біном) ─────────────────


def cos_multiple_coeffs(n: int) -> np.ndarray:
    """Коефіцієнти T_n (cos nφ = T_n(cos φ)) від старшого: T₀ = 1, T₁ = x, T_{n+1} = 2xT_n − T_{n−1}."""
    t_prev, t = np.array([1.0]), np.array([1.0, 0.0])
    if n == 0:
        return t_prev
    for _ in range(n - 1):
        t_prev, t = t, np.polysub(np.polymul([2.0, 0.0], t), t_prev)
    return t


# ── Застосування: обертання, RoPE, метод Ньютона ───────────────────────────────


def rotate(points: np.ndarray, w: complex) -> np.ndarray:
    """Множення на w = r e^{iθ}: поворот на θ і розтяг у r раз."""
    return np.asarray(points, complex) * w


def rope(x: np.ndarray, pos: int, base: float = 10000.0) -> np.ndarray:
    """Rotary position embedding: пари координат як комплексні числа, z_k ↦ z_k e^{i pos θ_k}."""
    x = np.asarray(x, float)
    z = x[0::2] + 1j * x[1::2]
    theta = base ** (-np.arange(len(z)) * 2 / len(x))
    zr = z * np.exp(1j * pos * theta)
    out = np.empty_like(x)
    out[0::2], out[1::2] = zr.real, zr.imag
    return out


def newton_basins(re: np.ndarray, im: np.ndarray, n: int = 3, iters: int = 40) -> np.ndarray:
    """Номер кореня zⁿ = 1, до якого метод Ньютона збігається з кожної точки сітки (−1 — ні)."""
    z = re[None, :] + 1j * im[:, None]
    with np.errstate(all="ignore"):
        for _ in range(iters):
            z = z - (z**n - 1) / (n * z ** (n - 1))
    roots = roots_of_unity(n)
    dist = np.abs(z[..., None] - roots)
    idx = dist.argmin(-1)
    idx[np.nan_to_num(dist.min(-1), nan=1.0) > 1e-6] = -1
    return idx
