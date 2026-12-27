"""Характери скінченних груп (Вінберг, §11.4): таблиця характерів із класових сум, кратності,
проєктори; коливання метану, d-рівні в кристалі, орто- й параводень, випадкові переставляння карт."""

from __future__ import annotations

import itertools
import math

import numpy as np

# ── Група, класи, таблиця ───────────────────────────────────────────────────────────────────


def permutation_group(generators) -> list[tuple[int, ...]]:
    """Усі добутки твірних; підстановка — кортеж образів; (g·h)(i) = g(h(i))."""
    generators = [tuple(g) for g in generators]
    found = [tuple(range(len(generators[0])))]
    seen = set(found)
    for h in found:
        for g in generators:
            p = tuple(g[i] for i in h)
            if p not in seen:
                seen.add(p)
                found.append(p)
    return sorted(found)


def multiply(g, h) -> tuple[int, ...]:
    return tuple(g[i] for i in h)


def inverse(g) -> tuple[int, ...]:
    return tuple(int(i) for i in np.argsort(g))


def conjugacy_classes(group) -> np.ndarray:
    """Номер класу спряженості кожного елемента."""
    label = dict.fromkeys(group, -1)
    count = 0
    for g in group:
        if label[g] < 0:
            for h in group:
                label[multiply(multiply(h, g), inverse(h))] = count
            count += 1
    return np.array([label[g] for g in group])


def character_table(group) -> tuple[np.ndarray, np.ndarray]:
    """Рядки — незвідні характери на класах; другий результат — розміри класів.

    Класові суми комутують; їхні спільні власні числа — ω_i(C) = |C| χ_i(C)/n_i (теорема 2).
    """
    label, place = conjugacy_classes(group), {g: k for k, g in enumerate(group)}
    s, n = label.max() + 1, len(group)
    sizes = np.bincount(label)
    first = [group[int(np.argmax(label == c))] for c in range(s)]
    structure = np.zeros((s, s, s))  # C_a C_b = Σ structure[a, b, c] C_c
    for c, g in enumerate(first):
        for h, a in zip(group, label, strict=True):
            structure[a, label[place[multiply(inverse(h), g)]], c] += 1
    mix = np.tensordot(np.random.default_rng(0).normal(size=s), structure, 1)
    omega = np.linalg.eig(mix)[1].T
    omega = omega / omega[:, [label[place[tuple(range(len(group[0])))]]]]
    dims = np.sqrt(n / (np.abs(omega) ** 2 / sizes).sum(1))
    table = dims[:, None] * omega / sizes
    order = np.lexsort([np.round(-table[:, 1].real, 6), np.round(dims)])
    return table[order], sizes


def inner(phi, psi) -> complex:
    """Ермітів добуток (29) двох функцій на групі."""
    return np.vdot(psi, phi) / len(phi)


def isotypic_projector(character, operators) -> np.ndarray:
    """Задача 6: 𝒫 = (n_i/n) Σ χ̄_i(g) R(g)"""
    character = np.asarray(character)
    dim = round(float(np.abs(character).max()))
    return dim / len(character) * np.tensordot(np.conj(character), np.asarray(operators), 1)


# ── S₄ як група куба й тетраедра ────────────────────────────────────────────────────────────

DIAGONALS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
NAMES = ("e", "(12)", "(12)(34)", "(123)", "(1234)")


def sign(g) -> int:
    return round(float(np.linalg.det(np.eye(len(g))[list(g)])))


def s4() -> tuple[list[tuple[int, ...]], np.ndarray, np.ndarray]:
    """24 підстановки; матриці симетрій тетраедра R₃′ і обертань куба R₃ = sgn·R₃′."""
    group = sorted(itertools.permutations(range(4)))
    tetra = np.array([DIAGONALS[list(g)].T @ DIAGONALS / 4 for g in group])
    return group, tetra, tetra * np.array([sign(g) for g in group])[:, None, None]


def cycle_type(g) -> int:
    """Номер класу S₄ у порядку NAMES."""
    fixed, even = sum(i == j for i, j in enumerate(g)), sign(g) > 0
    return {(4, True): 0, (2, False): 1, (0, True): 2, (1, True): 3, (0, False): 4}[fixed, even]


def s4_irreducibles() -> dict[str, np.ndarray]:
    """П'ять незвідних представлень S₄ матрицями (приклад 4)."""
    group, tetra, cube = s4()
    squares = np.array([[1, 1, -2], [1, -1, 0]]) / np.sqrt(
        [[6], [2]]
    )  # простір x², y², z² без суми
    pair = np.array([squares @ (r**2) @ squares.T for r in cube])
    signs = np.array([sign(g) for g in group], float)[:, None, None]
    return {"R1": np.ones((24, 1, 1)), "R1'": signs, "R2": pair, "R3": cube, "R3'": tetra}


# ── Коливання метану ────────────────────────────────────────────────────────────────────────

HYDROGEN, CARBON = 1.008, 12.011
WAVE = 1302.79  # √(мдін/(Å·а.о.м.)) у см⁻¹


def methane_hessian(stretch: float, bend: float) -> np.ndarray:
    """Матриця жорсткості 15×15 (C, H₁…H₄) для пружин зв'язків і кутів H–C–H (мдін/Å, bend — k/r²)."""
    u = DIAGONALS / math.sqrt(3)
    rows, weights = [], []
    for i in range(4):
        row = np.zeros((5, 3))
        row[i + 1], row[0] = u[i], -u[i]
        rows.append(row.ravel())
        weights.append(stretch)
    cos = -1 / 3
    sin = math.sqrt(1 - cos**2)
    for i, j in itertools.combinations(range(4), 2):
        row = np.zeros((5, 3))
        row[i + 1], row[j + 1] = (cos * u[i] - u[j]) / sin, (cos * u[j] - u[i]) / sin
        row[0] = -row[i + 1] - row[j + 1]
        rows.append(row.ravel())
        weights.append(bend)
    b = np.array(rows)
    return b.T @ (np.array(weights)[:, None] * b)


def methane_modes(stretch: float, bend: float) -> tuple[np.ndarray, np.ndarray]:
    """Хвильові числа (см⁻¹) і зміщення атомів (стовпці) — за зростанням."""
    mass = np.repeat([CARBON, *[HYDROGEN] * 4], 3)
    w = 1 / np.sqrt(mass)
    values, vectors = np.linalg.eigh(w[:, None] * methane_hessian(stretch, bend) * w)
    return WAVE * np.sqrt(np.clip(values, 0, None)), w[:, None] * vectors


def methane_displacements() -> np.ndarray:
    """Представлення S₄ в 15-вимірному просторі зміщень."""
    group, tetra, _ = s4()
    out = np.zeros((24, 15, 15))
    for k, g in enumerate(group):
        move = np.zeros((5, 5))
        move[0, 0] = 1
        for i, j in enumerate(g):
            move[j + 1, i + 1] = 1
        out[k] = np.kron(move, tetra[k])
    return out


# ── d-рівні в кристалі ──────────────────────────────────────────────────────────────────────


def spin_character(degree: int, angle) -> np.ndarray:
    """Характер (2l+1)-вимірного представлення групи обертань на поворот."""
    return np.real(
        np.exp(1j * np.outer(np.atleast_1d(angle), np.arange(-degree, degree + 1))).sum(1)
    )


def d_orbitals(p: np.ndarray) -> np.ndarray:
    """П'ять d-функцій на одиничній сфері: z², x²−y² | xy, yz, zx (ортонормовані за середнім)."""
    x, y, z = np.moveaxis(p, -1, 0)
    a = math.sqrt(15)
    return np.stack(
        [
            math.sqrt(5) / 2 * (3 * z * z - 1),
            a / 2 * (x * x - y * y),
            a * x * y,
            a * y * z,
            a * z * x,
        ]
    )


def crystal_levels(ligands, distance: float = 2.0, count: int = 24) -> np.ndarray:
    """Матриця енергії d-електрона на сфері радіуса 1 у полі одиничних зарядів на відстані distance."""
    t, w = np.polynomial.legendre.leggauss(count)
    phi = 2 * np.pi * np.arange(2 * count) / (2 * count)
    s = np.sqrt(1 - t * t)
    p = np.stack([np.outer(s, np.cos(phi)), np.outer(s, np.sin(phi)), np.outer(t, 0 * phi + 1)], -1)
    weight = np.repeat(w[:, None], 2 * count, 1) / (4 * count)
    field = sum(1 / np.linalg.norm(p - distance * np.asarray(q, float), axis=-1) for q in ligands)
    f = d_orbitals(p)
    return np.einsum("iab,jab,ab->ij", f, f, weight * field)


OCTAHEDRON = np.vstack([np.eye(3), -np.eye(3)])

# ── Орто- й параводень ──────────────────────────────────────────────────────────────────────

ROTATION, GAS = 85.3, 8.314  # K; Дж/(моль·К)


def ortho_fraction(temperature) -> np.ndarray:
    """Рівноважна частка ортоводню: непарні J з вагою 3, парні — з вагою 1."""
    j = np.arange(30)
    weight = (2 * j + 1) * np.exp(-ROTATION * j * (j + 1) / np.atleast_1d(temperature)[:, None])
    odd = 3 * weight[:, 1::2].sum(1)
    return odd / (odd + weight[:, ::2].sum(1))


def boil_off(hours, start: float = 0.75, rate: float = 0.0114, latent: float = 904.0):
    """Частка ортоводню й залишок рідини в ідеально ізольованому баку: ẋ = −k x²."""
    x = start / (1 + start * rate * np.asarray(hours, float))
    return x, np.exp(-2 * ROTATION * GAS / latent * (start - x))


# ── Випадкові переставляння ─────────────────────────────────────────────────────────────────


def partitions(n: int, top: int | None = None):
    """Розбиття числа n (незростаючі кортежі) — незвідні представлення S_n."""
    if n == 0:
        yield ()
        return
    for first in range(min(n, top or n), 0, -1):
        for rest in partitions(n - first, first):
            yield (first, *rest)


def shuffle_spectrum(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Для кожного незвідного: ln(dim²) (формула гачків) і множник одного кроку «обміняй дві карти»."""
    logs, factors = [], []
    base = math.lgamma(n + 1)
    for shape in partitions(n):
        column = [0] * shape[0]
        for part in shape:
            for c in range(part):
                column[c] += 1
        total, content = 0.0, 0
        for r, part in enumerate(shape):
            content += part * (part - 1) // 2 - r * part
            for c in range(part):
                total += math.log(part - c + column[c] - r - 1)
        logs.append(2 * (base - total))
        factors.append((1 + 2 * content / n) / n)
    return np.array(logs), np.array(factors)


def shuffle_distance(spectrum, steps) -> np.ndarray:
    """√(Σ dim²·λ^{2k}) за нетривіальними представленнями — удвічі більша за межу для відхилення."""
    logs, factors = spectrum
    keep = (np.abs(factors) > 1e-15) & (factors < 1 - 1e-12)  # без тривіального
    k = np.atleast_1d(np.asarray(steps, float))
    return np.sqrt(np.exp(logs[keep] + 2 * k[:, None] * np.log(np.abs(factors[keep]))).sum(1))
