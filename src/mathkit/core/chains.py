"""Ланцюги, межі, теорема Коші — Пуанкаре: деформація n-вимірної поверхні в ℂⁿ.

Застосування: інтегрування хвиль зсунутою поверхнею, дірки в покритті мережею датчиків,
похідна комплексним кроком, магнітне поле без джерел на сітці.
"""

from __future__ import annotations

from itertools import combinations

import numpy as np

# ── ланцюги ─────────────────────────────────────────────────────────────────────────────────


def boundary(chain: dict) -> dict:
    """Межа ланцюга {(вершини за зростанням): коефіцієнт}."""
    out: dict = {}
    for simplex, n in chain.items():
        if len(simplex) == 1:
            continue
        for k in range(len(simplex)):
            face = simplex[:k] + simplex[k + 1 :]
            out[face] = out.get(face, 0) + (-1) ** k * n
    return {s: n for s, n in out.items() if n}


def boundary_matrix(faces, simplices) -> np.ndarray:
    place = {f: i for i, f in enumerate(faces)}
    m = np.zeros((len(faces), len(simplices)), dtype=int)
    for j, s in enumerate(simplices):
        for f, n in boundary({s: 1}).items():
            m[place[f], j] = n
    return m


def betti(vertices, edges, triangles) -> tuple[int, int]:
    """Кількість компонент і одновимірних дірок: dim ker ∂₁ − rank ∂₂."""
    one = np.linalg.matrix_rank(boundary_matrix([(v,) for v in vertices], edges)) if edges else 0
    two = np.linalg.matrix_rank(boundary_matrix(edges, triangles)) if triangles else 0
    return int(len(vertices) - one), int(len(edges) - one - two)


def network(points, reach: float):
    """Комплекс: ребро, якщо датчики чують один одного; трикутник, якщо чують усі троє."""
    n = len(points)
    gap = points[:, None] - points[None]
    near = np.hypot(gap[..., 0], gap[..., 1]) <= reach
    edges = [(i, j) for i, j in combinations(range(n), 2) if near[i, j]]
    triangles = [(i, j, k) for i, j in edges for k in range(j + 1, n) if near[i, k] and near[j, k]]
    return list(range(n)), edges, triangles


# ── зсув поверхні інтегрування ──────────────────────────────────────────────────────────────


def sample(rng, samples: int, dim: int, quartic: float) -> np.ndarray:
    """Незалежні координати з густиною ∝ e^{−x²/2 − g x⁴/4}: відбір із нормального розподілу."""
    out = np.empty(0)
    while len(out) < samples * dim:
        x = rng.normal(size=2 * samples * dim)
        out = np.concatenate([out, x[rng.uniform(size=len(x)) < np.exp(-quartic * x**4 / 4)]])
    return out[: samples * dim].reshape(samples, dim)


def wave_average(wave, shift, rng, samples: int, quartic: float = 0.0):
    """Середнє e^{i k·x} за густиною ∝ e^{−S}, S = Σ(x²/2 + g x⁴/4), на поверхні x + i·shift: оцінка і похибка."""

    def action(q):
        return (q**2 / 2 + quartic * q**4 / 4).sum(axis=1)

    k = np.asarray(wave, dtype=float)
    x = sample(rng, samples, len(k), quartic)
    z = x + 1j * np.asarray(shift, dtype=float)
    values = np.exp(1j * z @ k - action(z) + action(x))
    return values.mean(), float(np.std(values) / np.sqrt(samples))


# ── похідна комплексним кроком ──────────────────────────────────────────────────────────────


def sample_function(q):
    return np.exp(q[0]) * np.sin(q[1]) / (1 + q[0] * q[1])


def complex_step(f, x, direction, h: float = 1e-100):
    """Похідна дійсної аналітичної функції вздовж напряму: Im f(x + i h v)/h."""
    return np.imag(f(np.asarray(x) + 1j * h * np.asarray(direction))) / h


def central(f, x, direction, h: float):
    x, v = np.asarray(x), np.asarray(direction)
    return (f(x + h * v) - f(x - h * v)) / (2 * h)


# ── магнітне поле на сітці ──────────────────────────────────────────────────────────────────


def _ahead(q, axis):
    return np.roll(q, -1, axis) - q


def _middle(q, axis):
    return (np.roll(q, -1, axis) - np.roll(q, 1, axis)) / 2


def curl_on_faces(e: np.ndarray) -> np.ndarray:
    """Циркуляції поля з ребер по межах граней періодичної сітки: e[a] — на ребрах уздовж осі a."""
    return np.array(
        [
            _ahead(e[(a + 2) % 3], (a + 1) % 3) - _ahead(e[(a + 1) % 3], (a + 2) % 3)
            for a in range(3)
        ]
    )


def curl_at_centres(e: np.ndarray) -> np.ndarray:
    """Наївно: два доданки ротора пораховано за різними шаблонами."""
    return np.array(
        [
            _middle(e[(a + 2) % 3], (a + 1) % 3) - _ahead(e[(a + 1) % 3], (a + 2) % 3)
            for a in range(3)
        ]
    )


def flux_out(b: np.ndarray) -> np.ndarray:
    """Потік із кожного куба."""
    return sum(_ahead(b[a], a) for a in range(3))


def monopoles(rng, size: int, steps: int, dt: float = 0.01):
    """Найбільший заряд комірки після кожного кроку B ← B − Δt·rot E: на гранях і в центрах."""
    good, bad = np.zeros((3, size, size, size)), np.zeros((3, size, size, size))
    drive = rng.normal(size=(3, size, size, size))
    out = []
    for t in range(steps):
        e = drive * (1 + 0.5 * np.sin(0.1 * t))
        good, bad = good - dt * curl_on_faces(e), bad - dt * curl_at_centres(e)
        out.append((np.abs(flux_out(good)).max(), np.abs(flux_out(bad)).max()))
    a, b = np.array(out).T
    return a, b
