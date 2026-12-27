"""Алгебри з діленням: кватерніони D(α, β), октави, циклічна алгебра степеня 3; застосування.

* `product`, `norm` — узагальнені кватерніони x + yi + zj + uk, i² = α, j² = β;
* `ramified` — чи є D(α, β) над ℚ тілом, через символи Гільберта;
* `octonion_product` — октави з таблицею рис. 1;
* `cubic_determinant` — визначник (46) для θ³ − 3θ + 1 = 0;
* `as_matrix`, `error_rates` — код Аламуті: два передавачі як один кватерніон;
* `random_levels`, `spacing_density` — рівні ермітових матриць над ℝ, ℂ, ℍ;
* `rotation`, `coincidence` — поворот за кватерніоном і частка спільних вузлів двох ґраток;
* `best_rotation` — поворот, що найкраще суміщає напрямки (задача Вахби).
"""

from __future__ import annotations

import itertools
import math

import numpy as np

from mathkit.core.linear import quat_conj, quat_rotate

LINES = ((1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 6, 5))


def product(p, q, alpha=-1, beta=-1):
    """Добуток у D(α, β); координати — по останній осі."""
    a, b, c, d = np.moveaxis(np.asarray(p), -1, 0)
    x, y, z, u = np.moveaxis(np.asarray(q), -1, 0)
    ab = alpha * beta
    return np.stack(
        [
            a * x + alpha * b * y + beta * c * z - ab * d * u,
            a * y + b * x - beta * c * u + beta * d * z,
            a * z + c * x + alpha * b * u - alpha * d * y,
            a * u + d * x + b * z - c * y,
        ],
        -1,
    )


def norm(q, alpha=-1, beta=-1):
    x, y, z, u = np.moveaxis(np.asarray(q), -1, 0)
    return x * x - alpha * y * y - beta * z * z + alpha * beta * u * u


def _symbol(a: int, b: int, p: int) -> int:
    """Символ Гільберта (a, b)_p: чи має x² = ay² + bz² розв'язок у p-адичних числах."""

    def split(n):
        power = 0
        while n % p == 0:
            n, power = n // p, power + 1
        return power, n

    (s, u), (t, v) = split(a), split(b)
    if p == 2:
        parity = (u - 1) // 2 * ((v - 1) // 2) + s * (v * v - 1) // 8 + t * (u * u - 1) // 8
        return -1 if parity % 2 else 1

    def legendre(n):
        return 1 if pow(n % p, (p - 1) // 2, p) == 1 else -1

    sign = -1 if s * t % 2 and p % 4 == 3 else 1
    return sign * legendre(u) ** (t % 2) * legendre(v) ** (s % 2)


def ramified(alpha: int, beta: int) -> list[int]:
    """Прості p (0 — дійсні числа), над якими D(α, β) лишається тілом; порожньо ⇔ D ≅ L₂(ℚ)."""
    primes = [p for p in range(2, abs(alpha * beta) + 1) if alpha * beta % p == 0]
    primes = [p for p in primes if all(p % d for d in range(2, math.isqrt(p) + 1))]
    places = [0] if alpha < 0 and beta < 0 else []
    return places + [p for p in sorted({2, *primes}) if _symbol(alpha, beta, p) == -1]


def octonion_signs():
    """ε(a, b) для a, b ∈ ℤ₂³ (номери 0…7, додавання — XOR)."""
    eps = np.zeros((8, 8), int)
    eps[0, :] = eps[:, 0] = 1
    for line in LINES:
        for k in range(3):
            a, b = line[k], line[(k + 1) % 3]
            eps[a, b], eps[b, a] = 1, -1
    for a in range(1, 8):
        eps[a, a] = -1
    return eps


SIGNS = octonion_signs()


def octonion_product(u, v):
    out = np.zeros(np.broadcast_shapes(np.shape(u), np.shape(v)))
    for a, b in itertools.product(range(8), repeat=2):
        out[..., a ^ b] += SIGNS[a, b] * np.asarray(u)[..., a] * np.asarray(v)[..., b]
    return out


def cubic_determinant(coefficients) -> int:
    """Визначник матриці (46); aₘ = Σ cₘₖ θᵏ з цілими cₘₖ — ціле число."""
    roots = 2 * np.cos(2 * np.pi * np.array([1, 2, 4]) / 9)
    c = np.asarray(coefficients, float)
    a = c @ np.stack([roots**0, roots, roots**2])
    x, y, z = a
    rows = [
        [x[0], y[0], z[0]],
        [2 * z[1], x[1], y[1]],
        [2 * y[2], 2 * z[2], x[2]],
    ]
    return round(float(np.linalg.det(np.array(rows))))


# ── Дві антени ──────────────────────────────────────────────────────────────────────────────


def as_matrix(q):
    """Кватерніон s₁ + s₂j як комплексна матриця 2×2."""
    x, y, z, u = np.moveaxis(np.asarray(q, float), -1, 0)
    s, t = x + 1j * y, z + 1j * u
    return np.stack([np.stack([s, t], -1), np.stack([-t.conj(), s.conj()], -1)], -2)


def error_rates(snr: float, count: int, rng):
    """Частка помилок біта: одна антена; дві антени з кватерніонним кодом тієї ж потужності."""
    bits = rng.choice([-1.0, 1.0], (count, 4))
    sigma = math.sqrt(1 / (2 * snr))
    h = rng.normal(0, math.sqrt(0.5), (count, 4))
    noise = rng.normal(0, sigma, (count, 4))
    alone = (h[:, 0] + 1j * h[:, 1]) * bits[:, 0] + noise[:, 0] + 1j * noise[:, 1]
    first = np.sign((alone * (h[:, 0] - 1j * h[:, 1])).real) != bits[:, 0]
    # біт 0 — дійсна частина першого символу; енергію поділено між антенами
    symbols = bits * np.array([1, 0, 1, 0])
    heard = product(symbols / math.sqrt(2), h) + noise
    guess = product(heard, quat_conj(h))
    return float(first.mean()), float((np.sign(guess[:, 0]) != bits[:, 0]).mean())


def error_theory(snr: float):
    a, b = (math.sqrt(g / (1 + g)) for g in (snr, snr / 2))
    return (1 - a) / 2, ((1 - b) / 2) ** 2 * (2 + b)


# ── Рівні енергії ───────────────────────────────────────────────────────────────────────────


def hermitian(n: int, dim: int, count: int, rng):
    """Випадкові ермітові матриці n×n над ℝ, ℂ, ℍ (dim = 1, 2, 4); ℍ — комплексні 2n×2n."""
    q = np.zeros((count, n, n, 4))
    q[..., :dim] = rng.normal(size=(count, n, n, dim))
    q = (q + np.swapaxes(q, 1, 2) * np.array([1, -1, -1, -1])) / 2
    if dim < 4:
        return q[..., 0] + 1j * q[..., 1]
    blocks = as_matrix(q)
    return np.swapaxes(blocks, 2, 3).reshape(count, 2 * n, 2 * n)


def random_levels(n: int, dim: int, count: int, rng):
    levels = np.linalg.eigvalsh(hermitian(n, dim, count, rng))
    return levels[:, ::2] if dim == 4 else levels


def spacing_density(s, dim: int):
    """Густина відстаней між сусідніми рівнями для матриць 2×2, середня відстань — 1."""
    c = (math.gamma((dim + 2) / 2) / math.gamma((dim + 1) / 2)) ** 2
    top = 2 * c ** ((dim + 1) / 2) / math.gamma((dim + 1) / 2)
    return top * np.asarray(s) ** dim * np.exp(-c * np.asarray(s) ** 2)


# ── Зерна металу і зірки ────────────────────────────────────────────────────────────────────


def rotation(q):
    """Матриця повороту v ↦ qvq⁻¹."""
    return quat_rotate(q, np.eye(3)).T / norm(q)


def coincidence(q) -> int:
    """Σ: один зі скількох вузлів ℤ³ лишається вузлом після повороту — перебором."""
    n = int(norm(np.asarray(q, int)))
    scaled = np.rint(rotation(q) * n).astype(int)
    grid = np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing="ij"), -1).reshape(-1, 3)
    common = np.all((grid @ scaled) % n == 0, axis=1).sum()
    return n**3 // int(common)


def best_rotation(seen, catalogue):
    """Одиничний кватерніон q з найбільшою Σ seen·(q·catalogue·q̄) — власний вектор матриці 4×4."""
    form = np.zeros((4, 4))
    unit = np.eye(4)
    for b, a in zip(seen, catalogue, strict=True):
        left = product(np.r_[0, b], unit).T
        right = product(unit, np.r_[0, a]).T
        form += left.T @ right
    return np.linalg.eigh(form)[1][:, -1]
