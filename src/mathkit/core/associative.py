"""Скінченновимірні асоціативні алгебри (Вінберг, §11.3): слідова форма, радикал, комутант,
матриці Дірака, колективний шум, рівноваги як власні числа, подвоєння."""

from __future__ import annotations

from functools import reduce

import numpy as np

TOL = 1e-9

# ── Алгебра за таблицею множення ────────────────────────────────────────────────────────────


def trace_form(left: np.ndarray) -> np.ndarray:
    """(a, b) = tr T(ab) у базисі, де left[i] — матриця множення зліва на i-й базисний елемент."""
    return np.einsum("iab,jba->ij", left, left)


def signature(form: np.ndarray, tol: float = 1e-8) -> tuple[int, int, int]:
    w = np.linalg.eigvalsh((form + form.T) / 2)
    scale = max(1.0, np.abs(w).max())
    return (
        int((w > tol * scale).sum()),
        int((w < -tol * scale).sum()),
        int((np.abs(w) <= tol * scale).sum()),
    )


def left_regular(basis: np.ndarray) -> np.ndarray:
    """Матриці множення зліва в алгебрі, натягнутій на лінійно незалежні матриці basis."""
    flat = basis.reshape(len(basis), -1).T
    inverse = np.linalg.pinv(flat)
    return np.array([np.array([inverse @ (a @ b).ravel() for b in basis]).T for a in basis])


def examples() -> dict[str, np.ndarray]:
    """Базиси чотирьох чотиривимірних дійсних алгебр у вигляді матриць."""
    e = np.eye(2)
    i, j = np.array([[0.0, -1], [1, 0]]), np.array([[0.0, 1], [1, 0]])
    k = i @ j
    units = np.zeros((4, 4, 4))
    units[np.arange(4), np.arange(4), np.arange(4)] = 1
    qi, qj = np.kron(e, i), np.kron(i, j)
    lower = np.zeros((2, 4, 4))
    lower[0][1, 0] = lower[0][3, 2] = 1
    lower[1][2, 0], lower[1][3, 1] = 1, -1
    return {
        "R4": units,
        "M2": np.array([e, i, j, k]),
        "H": np.array([np.eye(4), qi, qj, qi @ qj]),
        "L": np.array([np.eye(4), lower[0], lower[1], lower[0] @ lower[1]]),
    }


def power_sums(h) -> np.ndarray:
    """Матриця (13) для многочлена h (старший коефіцієнт перший): слідова форма K[t]/(h)."""
    c = np.asarray(h, float) / h[0]
    n = len(c) - 1
    t = np.diag(np.ones(n - 1), -1)
    t[:, -1] = -c[:0:-1]
    s = [float(np.trace(np.linalg.matrix_power(t, k))) for k in range(2 * n - 1)]
    return np.array([[s[i + j] for j in range(n)] for i in range(n)])


# ── Алгебра, породжена матрицями ────────────────────────────────────────────────────────────


def generated(generators) -> np.ndarray:
    """Ортонормований базис алгебри з одиницею, породженої матрицями."""
    gens = [np.asarray(g, complex) for g in generators]
    basis: list[np.ndarray] = []

    def add(m):
        v = m / np.linalg.norm(m)
        for _ in range(2):
            for b in basis:
                v = v - np.vdot(b, v) * b
        size = np.linalg.norm(v)
        if size > 1e-7:
            basis.append(v / size)

    add(np.eye(len(gens[0]), dtype=complex))
    for b in basis:
        for g in gens:
            if np.linalg.norm(b @ g) > TOL:
                add(b @ g)
    return np.array(basis)


def commutant(generators) -> np.ndarray:
    """Базис матриць, що комутують з усіма даними."""
    n = len(generators[0])
    rows = [np.kron(g, np.eye(n)) - np.kron(np.eye(n), np.asarray(g).T) for g in generators]
    _, s, vh = np.linalg.svd(np.vstack(rows), full_matrices=False)
    return vh[(s < 1e-9)].conj().reshape(-1, n, n)


# ── Матриці Дірака ──────────────────────────────────────────────────────────────────────────

PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def dirac() -> np.ndarray:
    """Чотири взаємно антикомутовні матриці з квадратом 1: α₁, α₂, α₃, β."""
    return np.array([*(np.kron(PAULI[0], s) for s in PAULI), np.kron(PAULI[2], np.eye(2))])


def dirac_hamiltonian(p, mass: float) -> np.ndarray:
    return np.tensordot(np.append(p, mass), dirac(), 1)


# ── Колективний шум ─────────────────────────────────────────────────────────────────────────


def total_spin(count: int) -> np.ndarray:
    """Повний спін count частинок зі спіном ½: Jx, Jy, Jz."""
    out = []
    for s in PAULI:
        out.append(
            sum(
                reduce(np.kron, [s / 2 if k == m else np.eye(2) for k in range(count)])
                for m in range(count)
            )
        )
    return np.array(out)


def collective(u: np.ndarray, count: int) -> np.ndarray:
    return reduce(np.kron, [u] * count)


def random_turn(rng) -> np.ndarray:
    """Випадковий поворот спіну ½, рівномірний на групі: точка на тривимірній сфері."""
    q = rng.normal(size=4)
    q /= np.linalg.norm(q)
    return q[0] * np.eye(2) - 1j * np.tensordot(q[1:], PAULI, 1)


def sheltered_basis() -> np.ndarray:
    """Стовпці: j = 3/2 (4 стани), далі j = ½ ⊗ (логічний 0, логічний 1)."""
    up, down = np.eye(2)

    def k(*v):
        return reduce(np.kron, v)

    lower = total_spin(3)[0] - 1j * total_spin(3)[1]
    quartet = [k(up, up, up).astype(complex)]
    for _ in range(3):
        v = lower @ quartet[-1]
        quartet.append(v / np.linalg.norm(v))
    zero = (k(up, down, up) - k(down, up, up)) / np.sqrt(2)
    one = (2 * k(up, up, down) - k(up, down, up) - k(down, up, up)) / np.sqrt(6)
    doublets = []
    for v in (zero, one):
        w = lower @ v
        doublets.append((v, w / np.linalg.norm(w)))
    order = [doublets[0][0], doublets[1][0], doublets[0][1], doublets[1][1]]
    return np.array([*quartet, *order]).T


def bloch(rho: np.ndarray) -> np.ndarray:
    return np.array([np.trace(rho @ s).real for s in PAULI])


def encode(state, gauge=(1, 0)) -> np.ndarray:
    """Логічний кубіт у трьох спінах: спін ½ ⊗ логічний стан."""
    return sheltered_basis()[:, 4:] @ np.kron(
        np.asarray(gauge, complex), np.asarray(state, complex)
    )


def logical(psi: np.ndarray) -> np.ndarray:
    """Матриця густини логічного кубіта: слід за спіном ½."""
    m = (sheltered_basis()[:, 4:].conj().T @ psi).reshape(2, 2)
    return m.T @ m.conj()


# ── Рівноваги двох зв'язаних двоямних осциляторів ───────────────────────────────────────────


def well_operators(k: float) -> tuple[np.ndarray, np.ndarray]:
    """Множення на x і y в R[x, y]/(x³ − x + k(x − y), y³ − y + k(y − x)), базис xⁱyʲ, i, j < 3."""
    x, y = np.zeros((9, 9)), np.zeros((9, 9))

    def add(m, column, i, j, c):
        """Додає c·xⁱyʲ, зводячи куби."""
        if i == 3:
            add(m, column, 1, j, c * (1 - k))
            add(m, column, 0, j + 1, c * k)
        elif j == 3:
            add(m, column, i, 1, c * (1 - k))
            add(m, column, i + 1, 0, c * k)
        else:
            m[3 * i + j, column] += c

    for i in range(3):
        for j in range(3):
            add(x, 3 * i + j, i + 1, j, 1.0)
            add(y, 3 * i + j, i, j + 1, 1.0)
    return x, y


def well_form(k: float) -> np.ndarray:
    x, y = well_operators(k)
    t = [
        np.linalg.matrix_power(x, i) @ np.linalg.matrix_power(y, j)
        for i in range(3)
        for j in range(3)
    ]
    return np.array([[np.trace(a @ b) for b in t] for a in t])


def equilibria(k: float) -> np.ndarray:
    """Усі дев'ять (комплексних) розв'язків: спільні власні числа."""
    x, y = well_operators(k)
    _, v = np.linalg.eig((x + 0.6180339 * y).T)
    return np.array([[(x.T @ c)[0] / c[0], (y.T @ c)[0] / c[0]] for c in v.T])


# ── Подвоєння ───────────────────────────────────────────────────────────────────────────────


def recurrence(a: np.ndarray, steps: int) -> np.ndarray:
    """Нільпотентна блокова матриця рекурентності x_t = a·x_{t−1} + u_t."""
    return np.kron(np.diag(np.ones(steps - 1), -1), a)


def doubling(n: np.ndarray) -> tuple[np.ndarray, int]:
    """(1 − n)⁻¹ як (1 + n)(1 + n²)(1 + n⁴)… і кількість множників."""
    out, power, rounds = np.eye(len(n)), n, 0
    while np.abs(power).max() > 0:
        out = out + power @ out
        power = power @ power
        rounds += 1
    return out, rounds
