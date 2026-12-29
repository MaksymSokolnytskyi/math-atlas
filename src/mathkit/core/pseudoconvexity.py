"""Плюрисубгармонічні функції та псевдоопуклі області.

Застосування: стійкість за будь-яких затримок, найкоротший час квантової операції,
межа передбачення сигналу, сідла функцій від комплексних параметрів.
"""

from __future__ import annotations

import numpy as np
from scipy.optimize import root

# ── форма Леві ──────────────────────────────────────────────────────────────────────────────


def wirtinger(phi, z, h: float = 1e-3):
    """φ_z, матриці φ_{z_μ z̄_ν} та φ_{z_μ z_ν} дійсної функції в точці z — за центральними різницями."""
    z = np.asarray(z, dtype=complex)
    n = len(z)
    e = h * np.vstack([np.eye(n), 1j * np.eye(n)])
    g = np.array([phi(z + a) - phi(z - a) for a in e]) / (2 * h)
    s = np.array(
        [[phi(z + a + b) - phi(z + a - b) - phi(z - a + b) + phi(z - a - b) for b in e] for a in e]
    ) / (4 * h * h)
    xx, xy, yx, yy = s[:n, :n], s[:n, n:], s[n:, :n], s[n:, n:]
    return (g[:n] - 1j * g[n:]) / 2, (xx + yy + 1j * (xy - yx)) / 4, (xx - yy - 1j * (xy + yx)) / 4


def levi_determinant(phi, z) -> float:
    """Визначник Леві (13) для ℂ²."""
    g, mixed, _ = wirtinger(phi, z)
    m = np.zeros((3, 3), dtype=complex)
    m[0, 1:], m[1:, 0], m[1:, 1:] = g, np.conj(g), mixed.T
    return float(-np.linalg.det(m).real)


def levi_on_tangent(phi, z) -> float:
    """Найменше значення форми Леві на комплексній дотичній площині Σ φ_{z_ν} ω_ν = 0, |ω| = 1."""
    g, mixed, _ = wirtinger(phi, z)
    basis = np.linalg.svd(g[None])[2][1:].conj()  # рядки ω з Σ g_ν ω_ν = 0
    return float(np.linalg.eigvalsh(basis @ mixed @ basis.conj().T)[0])


def circle_mean(phi, z, direction, radius: float, nodes: int = 400) -> float:
    t = np.exp(2j * np.pi * np.arange(nodes) / nodes)
    return float(np.mean([phi(np.asarray(z) + radius * s * np.asarray(direction)) for s in t]))


# ── затримки ────────────────────────────────────────────────────────────────────────────────


def radius(m) -> np.ndarray:
    return np.abs(np.linalg.eigvals(m)).max(axis=-1)


def torus_radius(a, delayed, points: int = 60) -> np.ndarray:
    """ρ(A + z₁B₁ + z₂B₂) на торі |z₁| = |z₂| = 1."""
    t = np.exp(2j * np.pi * np.arange(points) / points)
    u, v = np.meshgrid(t, t, indexing="ij")
    return radius(a + u[..., None, None] * delayed[0] + v[..., None, None] * delayed[1])


def with_delays(a, delayed, delays) -> np.ndarray:
    """Матриця системи x_{k+1} = A x_k + Σ B_j x_{k−τ_j} у просторі історій."""
    n, depth = len(a), max(delays) + 1
    m = np.zeros((n * depth, n * depth))
    m[:n, :n] += a
    for b, tau in zip(delayed, delays, strict=True):
        m[:n, n * tau : n * (tau + 1)] += b
    m[n:, :-n] += np.eye(n * (depth - 1))
    return m


def run(m, start, steps: int) -> np.ndarray:
    n = len(start)
    x = np.tile(start, len(m) // n)
    out = [x[:n]]
    for _ in range(steps):
        x = m @ x
        out.append(x[:n])
    return np.array(out)


# ── квантова швидкість ──────────────────────────────────────────────────────────────────────

PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def fubini_study(z, w) -> float:
    """Форма Леві функції ln|z|² у точці z на векторі w."""
    z, w = np.asarray(z, dtype=complex), np.asarray(w, dtype=complex)
    a = np.vdot(z, z).real
    return float((np.vdot(w, w).real * a - abs(np.vdot(z, w)) ** 2) / a**2)


def angle(z, w) -> float:
    """Відстань між станами: arccos |⟨z, w⟩|."""
    return float(np.arccos(min(1.0, abs(np.vdot(z, w)) / np.linalg.norm(z) / np.linalg.norm(w))))


def evolve(h, state, times) -> np.ndarray:
    level, v = np.linalg.eigh(h)
    return (np.exp(-1j * np.outer(times, level)) * (v.conj().T @ state)) @ v.T


def bloch(states) -> np.ndarray:
    return np.real(np.einsum("...i,kij,...j->...k", states.conj(), PAULI, states))


# ── найкраще передбачення ───────────────────────────────────────────────────────────────────


def spectrum(theta) -> np.ndarray:
    """Спектр сигналу з повільним дрейфом і добовим ритмом."""
    z = np.exp(1j * np.asarray(theta))
    slow = 1 / np.abs(1 - 0.9 * z) ** 2
    daily = 1 / np.abs(1 - 2 * 0.97 * np.cos(2 * np.pi / 24) * z + 0.97**2 * z**2) ** 2
    return 0.05 * slow + 0.01 * daily + 0.5  # останній доданок — шум вимірювань


def geometric_mean(density: np.ndarray) -> float:
    """exp середнього ln S: межа Колмогорова для похибки передбачення."""
    return float(np.exp(np.log(density).mean()))


def prediction_error(density: np.ndarray, past) -> float:
    """Найменше середнє |1 − Σ c_k z^k|² S по сітці тора; past — список показників k (вектори цілих)."""
    r = np.fft.ifftn(density)
    past = [tuple(np.atleast_1d(k)) for k in past]
    if not past:
        return float(r.flat[0].real)
    gram = np.array([[r[tuple(np.subtract(a, b))] for b in past] for a in past])
    right = np.array([r[a] for a in past])
    return float((r.flat[0] - right.conj() @ np.linalg.solve(gram, right)).real)


def grid_spectrum(points: int = 64) -> np.ndarray:
    """Спектр зображення: сусідні пікселі схожі."""
    t = 2 * np.pi * np.arange(points) / points
    a, b = np.meshgrid(t, t, indexing="ij")
    return 1 / (0.1 + 2 - np.cos(a) - np.cos(b)) ** 1.5


# ── сідла ───────────────────────────────────────────────────────────────────────────────────


class Energy:
    """φ(z) = Σ_j |f_j(z)|² + ε|z|² у ℂ², f_j — випадкові квадратичні многочлени."""

    def __init__(self, rng, count: int = 2, eps: float = 0.05):
        self.c = rng.normal(size=(count, 6, 2)) @ [1, 1j]
        self.eps = eps

    def values(self, z):
        x, y = z
        c = self.c
        f = c @ np.array([1, x, y, x * x, x * y, y * y])
        j = np.stack(
            [c @ np.array([0, 1, 0, 2 * x, y, 0]), c @ np.array([0, 0, 1, 0, x, 2 * y])], axis=1
        )
        second = np.array([[2 * c[:, 3], c[:, 4]], [c[:, 4], 2 * c[:, 5]]])
        return f, j, second

    def gradient(self, v):
        """2∂φ/∂z̄ як дійсний вектор."""
        z = v[:2] + 1j * v[2:]
        f, j, _ = self.values(z)
        g = 2 * (j.conj().T @ f + self.eps * z)
        return np.concatenate([g.real, g.imag])

    def hessian(self, v) -> np.ndarray:
        """Дійсна матриця Гессе 4 × 4 з мішаної частини H і голоморфної K."""
        f, j, second = self.values(v[:2] + 1j * v[2:])
        h = j.T @ j.conj() + self.eps * np.eye(2)
        k = second @ f.conj()
        return 2 * np.block([[(h + k).real, (h - k).imag], [-(h + k).imag, (h - k).real]])

    def critical_points(self, rng, starts: int = 60) -> np.ndarray:
        found = []
        for _ in range(starts):
            r = root(
                self.gradient, 1.5 * np.exp(rng.normal()) * rng.normal(size=4), tol=1e-12
            )  # старти й далеко від нуля
            if (
                r.success
                and np.abs(self.gradient(r.x)).max() < 1e-9
                and all(np.abs(r.x - q).max() > 1e-5 for q in found)
            ):
                found.append(r.x)
        return np.array(found)
