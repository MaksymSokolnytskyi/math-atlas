"""Інтегральні зображення в ℂⁿ: ядра Мартінеллі — Бохнера та Лере на сфері, формула Вейля.

Застосування: перевірка квантового процесора, пошук резонансу за двома параметрами,
рівноваги квадратичних систем, проєктор на частину спектра.
"""

from __future__ import annotations

import numpy as np
from scipy.optimize import minimize

# ── сфера в ℂ² ──────────────────────────────────────────────────────────────────────────────


def sphere_rule(radial: int = 24, angular: int = 48):
    """Вузли (…, 2) і ваги нормованої міри на |ζ| = 1: ζ = (√t e^{ia}, √(1 − t) e^{ib}), dσ = dt da db/4π²."""
    x, w = np.polynomial.legendre.leggauss(radial)
    t, a = (x + 1) / 2, 2 * np.pi * np.arange(angular) / angular
    tt, aa, bb = np.meshgrid(t, a, a, indexing="ij")
    nodes = np.stack([np.sqrt(tt) * np.exp(1j * aa), np.sqrt(1 - tt) * np.exp(1j * bb)], axis=-1)
    weights = np.broadcast_to((w / 2)[:, None, None] / angular**2, tt.shape)
    return nodes.reshape(-1, 2), weights.reshape(-1)


def martinelli_bochner(nodes, z) -> np.ndarray:
    """Форма Мартінеллі — Бохнера відносно dσ: Σ ζ_ν(ζ̄_ν − z̄_ν)/|ζ − z|^{2n}."""
    z = np.asarray(z, dtype=complex)
    n = nodes.shape[-1]
    return (1 - nodes @ np.conj(z)) / (np.abs(nodes - z) ** 2).sum(axis=-1) ** n


def leray(nodes, z) -> np.ndarray:
    """Форма Лере для кулі відносно dσ: 1/(1 − Σ z_ν ζ̄_ν)ⁿ, голоморфна за z."""
    return 1 / (1 - np.conj(nodes) @ np.asarray(z, dtype=complex)) ** nodes.shape[-1]


# ── випадкові стани ─────────────────────────────────────────────────────────────────────────


def random_state(rng, size: int) -> np.ndarray:
    """Рівномірно розподілена точка сфери в ℂ^size."""
    v = rng.normal(size=size) + 1j * rng.normal(size=size)
    return v / np.linalg.norm(v)


def cross_entropy(ideal: np.ndarray, outcomes: np.ndarray) -> tuple[float, float]:
    """N·⟨p(x)⟩ − 1 за виміряними x та її статистична похибка."""
    q = len(ideal) * ideal[outcomes]
    return float(q.mean() - 1), float(q.std() / np.sqrt(len(q)))


def noisy_outcomes(rng, ideal: np.ndarray, fidelity: float, shots: int) -> np.ndarray:
    good = rng.choice(len(ideal), size=shots, p=ideal)
    return np.where(rng.uniform(size=shots) < fidelity, good, rng.integers(len(ideal), size=shots))


# ── резонанс за двома параметрами ───────────────────────────────────────────────────────────


def loop_determinant(m, z1, z2):
    """det(I − M·diag(z₁, z₂))."""
    return 1 - m[0][0] * z1 - m[1][1] * z2 + (m[0][0] * m[1][1] - m[0][1] * m[1][0]) * z1 * z2


def smallest_on_sphere(f, radius: float, grid: int = 18) -> float:
    """min |f| на сфері |z| = radius у ℂ²: груба сітка й уточнення."""

    def value(q):
        c, s = np.cos(q[0]), np.sin(q[0])
        return np.abs(f(radius * c * np.exp(1j * q[1]), radius * s * np.exp(1j * q[2])))

    q = np.meshgrid(
        np.linspace(0, np.pi / 2, grid),
        *(2 * [np.linspace(0, 2 * np.pi, 2 * grid, endpoint=False)]),
    )
    start = [p.flat[np.argmin(value(q))] for p in q]
    return float(
        minimize(
            value,
            start,
            method="Nelder-Mead",
            options={"xatol": 1e-9, "fatol": 1e-12, "maxiter": 2000},
        ).fun
    )


# ── рівноваги квадратичної системи ──────────────────────────────────────────────────────────


def quadratic(c, x, y):
    """c₀ + c₁x + c₂y + c₃x² + c₄xy + c₅y²."""
    return c[0] + c[1] * x + c[2] * y + c[3] * x * x + c[4] * x * y + c[5] * y * y


def jacobian(p, q, x, y):
    px, py = p[1] + 2 * p[3] * x + p[4] * y, p[2] + p[4] * x + 2 * p[5] * y
    qx, qy = q[1] + 2 * q[3] * x + q[4] * y, q[2] + q[4] * x + 2 * q[5] * y
    return px * qy - py * qx


def common_zeros(p, q) -> np.ndarray:
    """Чотири спільні нулі двох квадратичних функцій: результант за y, потім y зі спільного рівняння."""
    t = np.exp(2j * np.pi * np.arange(5) / 5)
    rows = []
    for x in t:
        a = [p[5], p[2] + p[4] * x, quadratic(p, x, 0)]
        b = [q[5], q[2] + q[4] * x, quadratic(q, x, 0)]
        rows.append(np.linalg.det([[*a, 0], [0, *a], [*b, 0], [0, *b]]))
    x = np.roots((np.fft.fft(rows) / 5)[::-1])
    num = q[5] * quadratic(p, x, 0) - p[5] * quadratic(q, x, 0)
    y = -num / (q[5] * (p[2] + p[4] * x) - p[5] * (q[2] + q[4] * x))
    for _ in range(3):  # уточнення методом Ньютона
        f, g, d = quadratic(p, x, y), quadratic(q, x, y), jacobian(p, q, x, y)
        px, py = p[1] + 2 * p[3] * x + p[4] * y, p[2] + p[4] * x + 2 * p[5] * y
        qx, qy = q[1] + 2 * q[3] * x + q[4] * y, q[2] + q[4] * x + 2 * q[5] * y
        x, y = x - (f * qy - g * py) / d, y - (g * px - f * qx) / d
    return np.stack([x, y], axis=1)


def competition(a: float, b: float):
    """Два види: ẋ = x(1 − x − a y), ẏ = y(1 − y − b x)."""
    return np.array([0, 1, 0, -1, -a, 0.0]), np.array([0, 0, 1, 0, -b, -1.0])


# ── проєктор на частину спектра ─────────────────────────────────────────────────────────────


def sign_series(z, terms: int):
    """Частинна сума ряду за степенями W = z² − 1: sign z = z·Σ C(−1/2, k) W^k."""
    total, c, power = 0 * z, 1.0, 1.0 + 0 * z
    for k in range(terms):
        total = total + c * power
        c *= -(k + 0.5) / (k + 1)
        power = power * (z * z - 1)
    return z * total


def purify(p: np.ndarray, steps: int) -> list[np.ndarray]:
    """P ← 3P² − 2P³: дві перші доданки ряду, застосовані знову й знову."""
    out = [p]
    for _ in range(steps):
        square = p @ p
        p = 3 * square - 2 * square @ p
        out.append(p)
    return out


def insulator(size: int, rng, gap: float = 1.0) -> np.ndarray:
    """Ланцюжок атомів із щілиною: знакозмінні рівні ±gap, перескоки між сусідами, слабкий безлад."""
    h = np.diag(gap * (-1.0) ** np.arange(size) + 0.2 * rng.uniform(-1, 1, size))
    return h + np.diag(np.full(size - 1, 1.0), 1) + np.diag(np.full(size - 1, 1.0), -1)
