"""Інваріантні підпростори й лема Шура (Вінберг, §11.1): оператори, що комутують із симетрією,
пружність кубічного кристала, чашка з ручкою, правила голосування, канал із затримкою й доплером."""

from __future__ import annotations

import itertools

import numpy as np


def cube_group() -> np.ndarray:
    """24 повороти куба: матриці перестановок зі знаками й визначником 1."""
    out = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            m = np.zeros((3, 3))
            m[range(3), p] = s
            if np.linalg.det(m) > 0:
                out.append(m)
    return np.array(out)


def symmetrize(operator: np.ndarray, group) -> np.ndarray:
    """Середнє g·A·g⁻¹ за скінченною групою ортогональних матриць: комутує з усіма g."""
    return np.mean([g @ operator @ g.T for g in group], axis=0)


def commutant(operators) -> np.ndarray:
    """Базис {C : C·R(x) = R(x)·C для всіх x} — ендоморфізми представлення."""
    n = operators[0].shape[0]
    eye = np.eye(n)
    system = np.vstack([np.kron(eye, r.T) - np.kron(r, eye) for r in operators])
    _, s, vh = np.linalg.svd(system, full_matrices=True)
    rank = int((s > 1e-9).sum())
    return vh[rank:].conj().reshape(-1, n, n)


def generated_dimension(operators) -> int:
    """Розмірність алгебри, породженої операторами (теорема Бернсайда)."""
    n = operators[0].shape[0]
    basis = np.zeros((0, n * n), complex)
    queue = [np.asarray(a, complex) for a in operators]
    while queue:
        a = queue.pop()
        v = a.reshape(-1)
        v = v - basis.conj().T @ (basis @ v) if len(basis) else v
        v = v - basis.conj().T @ (basis @ v) if len(basis) else v
        size = np.linalg.norm(v)
        if size > 1e-9 * max(1, np.linalg.norm(a)):
            basis = np.vstack([basis, v.conj() / size])
            unit = (v / size).reshape(n, n)
            queue += [np.asarray(r) @ unit for r in operators]
    return len(basis)


# ── Кубічний кристал ────────────────────────────────────────────────────────────────────────

# сталі C11, C12, C44 у ГПа (довідкові значення за кімнатної температури)
CRYSTALS = {
    "мідь": (168.4, 121.4, 75.4),
    "залізо": (231.4, 134.7, 116.4),
    "вольфрам": (522.4, 204.4, 160.8),
}

SYM_BASIS = np.array(
    [
        np.diag([1.0, 0, 0]),
        np.diag([0, 1.0, 0]),
        np.diag([0, 0, 1.0]),
        *(
            (np.outer(a, b) + np.outer(b, a)) / np.sqrt(2)
            for a, b in (
                (np.eye(3)[1], np.eye(3)[2]),
                (np.eye(3)[0], np.eye(3)[2]),
                (np.eye(3)[0], np.eye(3)[1]),
            )
        ),
    ]
)


def on_symmetric(g: np.ndarray) -> np.ndarray:
    """Дія X ↦ gXgᵀ на симетричних матрицях в ортонормованому базисі (6×6)."""
    return np.einsum("aij,ik,bkl,jl->ab", SYM_BASIS, g, SYM_BASIS, g)


def stiffness(c11: float, c12: float, c44: float) -> np.ndarray:
    """Оператор «деформація → напруження» кубічного кристала в тому самому базисі."""
    c = np.zeros((6, 6))
    c[:3, :3] = c12
    c[range(3), range(3)] = c11
    c[range(3, 6), range(3, 6)] = 2 * c44
    return c


def young(constants, direction) -> np.ndarray:
    """Модуль Юнга вздовж одиничного напрямку (останній вимір масиву)."""
    n = np.asarray(direction, float)
    c11, c12, c44 = constants
    bulk, soft, shear = c11 + 2 * c12, c11 - c12, 2 * c44
    quartic = (n**4).sum(-1)
    return 1 / (1 / (3 * bulk) + (quartic - 1 / 3) / soft + (1 - quartic) / shear)


# ── Чашка з ручкою ──────────────────────────────────────────────────────────────────────────


def rim_frequencies(angles, mass: float, mode: int = 2) -> np.ndarray:
    """Дві частоти моди cos(mode·φ) кільця маси 1 з однаковими масами в точках angles (без мас — 1)."""
    ring = np.eye(2) * (1 + 1 / mode**2) / 2
    total = ring.copy()
    for a in np.atleast_1d(angles):
        c, s = np.cos(mode * a), np.sin(mode * a)
        radial, tangent = np.array([c, s]), np.array([-s, c]) / mode
        total += mass * (np.outer(radial, radial) + np.outer(tangent, tangent))
    return np.sort(1 / np.sqrt(np.linalg.eigvalsh(total) / ring[0, 0]))


# ── Голосування ─────────────────────────────────────────────────────────────────────────────

BALLOTS = ("ABC", "ACB", "BAC", "BCA", "CAB", "CBA")


def tally_matrix(weights) -> np.ndarray:
    """3×6: бали кандидатів A, B, C, якщо місця коштують weights."""
    return np.array([[weights[b.index(x)] for b in BALLOTS] for x in "ABC"], float)


def ballots_for(rules, results) -> np.ndarray:
    """Профіль (6 чисел), що за кожним правилом rules[i] дає бали results[i] з точністю до сталої."""
    centred = np.eye(3) - 1 / 3
    system = np.vstack([centred @ tally_matrix(w) for w in rules])
    goal = np.concatenate([centred @ np.asarray(r, float) for r in results])
    return np.linalg.lstsq(system, goal, rcond=None)[0]


# ── Канал ───────────────────────────────────────────────────────────────────────────────────


def shift(n: int) -> np.ndarray:
    return np.roll(np.eye(n), 1, axis=0)


def clock(n: int) -> np.ndarray:
    return np.diag(np.exp(2j * np.pi * np.arange(n) / n))


def spreading(operator: np.ndarray) -> np.ndarray:
    """Коефіцієнти c[a, b] у розкладі оператора за C^b·S^a (частота b, затримка a)."""
    n = len(operator)
    diagonals = np.array([operator[np.arange(n), (np.arange(n) - a) % n] for a in range(n)])
    return np.fft.fft(diagonals, axis=1) / n


def echo(signal: np.ndarray, targets) -> np.ndarray:
    """Σ c · C^b S^a · signal для списку (a, b, c)."""
    n = len(signal)
    t = np.arange(n)
    return sum(c * np.exp(2j * np.pi * b * t / n) * np.roll(signal, a) for a, b, c in targets)


def matched(received: np.ndarray, signal: np.ndarray) -> np.ndarray:
    """⟨C^b S^a s, y⟩ для всіх (a, b)."""
    n = len(signal)
    rows = np.array([received * np.conj(np.roll(signal, a)) for a in range(n)])
    return np.fft.fft(rows, axis=1) / n


def probe(n: int) -> np.ndarray:
    """Кубічна послідовність Алтопа exp(2πi t³/n), n ≥ 5 просте: зсуви майже ортогональні."""
    t = np.arange(n)
    return np.exp(2j * np.pi * (t**3 % n) / n)
