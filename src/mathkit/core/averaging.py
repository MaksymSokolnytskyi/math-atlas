"""Усереднення за групою (Вінберг, §11.2): нерухомі точки, інваріантні доповнення й форми,
точки на сфері, швидке обертання, симетризація решітки й моделі."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

TAU = 2 * math.pi
GOLDEN = (1 + math.sqrt(5)) / 2


def closure(generators, limit: int = 2000) -> np.ndarray:
    """Скінченна група матриць, породжена даними матрицями."""
    gens = [np.asarray(g, float) for g in generators]
    found = [np.eye(len(gens[0]))]
    keys = {tuple(np.round(found[0], 6).ravel() + 0.0)}
    for a in found:
        for g in gens:
            b = a @ g
            key = tuple(np.round(b, 6).ravel() + 0.0)
            if key not in keys:
                keys.add(key)
                found.append(b)
                if len(found) > limit:
                    raise ValueError("група завелика або нескінченна")
    return np.array(found)


def orbit_centre(group, point) -> np.ndarray:
    """Лема 1: центр ваги орбіти. group — пари (A, b), дія x ↦ Ax + b."""
    return np.mean([a @ point + b for a, b in group], axis=0)


def average_projector(group, projector: np.ndarray) -> np.ndarray:
    """Середнє g·P·g⁻¹: проєктор на той самий U, але вздовж інваріантного доповнення."""
    return np.mean([g @ projector @ np.linalg.inv(g) for g in group], axis=0)


def invariant_form(group, form: np.ndarray | None = None) -> np.ndarray:
    """Теорема 3: середнє gᵀ·B·g, додатно визначена інваріантна форма."""
    b = np.eye(len(group[0])) if form is None else np.asarray(form, float)
    return np.mean([g.T @ b @ g for g in group], axis=0)


def square_root(form: np.ndarray) -> np.ndarray:
    w, v = np.linalg.eigh(form)
    return (v * np.sqrt(w)) @ v.T


# ── Решітка ─────────────────────────────────────────────────────────────────────────────────


def gram(a: float, b: float, degrees: float) -> np.ndarray:
    c = a * b * math.cos(math.radians(degrees))
    return np.array([[a * a, c], [c, b * b]])


def cell(form: np.ndarray) -> tuple[float, float, float]:
    """Довжини базисних векторів і кут між ними за матрицею Грама."""
    a, b = np.sqrt(np.diag(form))
    return float(a), float(b), float(np.degrees(np.arccos(form[0, 1] / a / b)))


# ── Обертання навколо осі ───────────────────────────────────────────────────────────────────


def rotation(axis, angle: float) -> np.ndarray:
    n = np.asarray(axis, float)
    n = n / np.linalg.norm(n)
    k = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    return np.eye(3) + math.sin(angle) * k + (1 - math.cos(angle)) * k @ k


def legendre2(c):
    return (3 * np.asarray(c) ** 2 - 1) / 2


def coupling(field, axis, bond, angles) -> np.ndarray:
    """Дипольний множник P₂(cos θ) для зв'язку bond, поверненого навколо axis на angles."""
    f = np.asarray(field, float) / np.linalg.norm(field)
    r = np.asarray(bond, float) / np.linalg.norm(bond)
    return np.array([legendre2(f @ rotation(axis, a) @ r) for a in np.atleast_1d(angles)])


# ── Точки на сфері ──────────────────────────────────────────────────────────────────────────


def icosahedron() -> np.ndarray:
    v = []
    for s in (1, -1):
        for t in (GOLDEN, -GOLDEN):
            v += [(0, s, t), (s, t, 0), (t, 0, s)]
    return np.array(v) / math.sqrt(1 + GOLDEN**2)


def icosahedral_group() -> np.ndarray:
    """60 поворотів: породжують поворот на 72° навколо вершини й на 120° навколо сусідньої грані."""
    v = icosahedron()
    near = np.abs(v @ v.T - 1 / math.sqrt(5)) < 1e-9
    i = int(np.flatnonzero(near[0])[0])
    j = int(np.flatnonzero(near[0] & near[i])[0])
    return closure([rotation(v[0], TAU / 5), rotation(v[0] + v[i] + v[j], TAU / 3)])


def legendre(degree: int, x):
    c = np.zeros(degree + 1)
    c[degree] = 1
    return np.polynomial.legendre.legval(x, c)


def design_error(points: np.ndarray, degree: int) -> float:
    """Типова похибка середнього за точками для випадкової сферичної функції степеня degree."""
    return float(np.sqrt(max(legendre(degree, np.clip(points @ points.T, -1, 1)).mean(), 0)))


def invariant_count(group: np.ndarray, degree: int) -> int:
    """dim Vᴳ = середній слід; слід повороту на кут t у просторі степеня l — Σ cos(m·t)."""
    t = np.arccos(np.clip((np.trace(group, axis1=1, axis2=2) - 1) / 2, -1, 1))
    m = np.arange(-degree, degree + 1)
    return round(float(np.cos(np.outer(t, m)).sum(1).mean()))


# ── Симетризація моделі ─────────────────────────────────────────────────────────────────────


def kernel_fit(x: np.ndarray, y: np.ndarray, width: float, ridge: float) -> Callable:
    """Гребенева регресія з гауссовим ядром."""

    def k(u, v):
        return np.exp(-((u[:, None] - v[None]) ** 2).sum(-1) / (2 * width**2))

    w = np.linalg.solve(k(x, x) + ridge * np.eye(len(x)), y)
    return lambda u: k(np.asarray(u), x) @ w


def symmetrized(model: Callable, group) -> Callable:
    return lambda u: np.mean([model(np.asarray(u) @ g.T) for g in group], axis=0)


def square_group() -> np.ndarray:
    return closure([[[0, -1], [1, 0]], [[1, 0], [0, -1]]])
