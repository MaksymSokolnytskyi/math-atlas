"""Дробово-лінійні відображення сфери Рімана (Шабат, ч. 1, §3, пп. 8–10): матриця, три точки, симетрія відносно
кола, автоморфізми круга, відстань Лобачевського, паркет; прикладне — діаграма Сміта, зсунута жила кабелю,
білінійне перетворення фільтра."""

from __future__ import annotations

import math

import numpy as np

from mathkit.core.riemann_sphere import INF


def apply(m, z) -> np.ndarray:
    """(az + b)/(cz + d) на всій сфері: ∞ переходить в a/c, полюс −d/c — в ∞."""
    (a, b), (c, d) = np.asarray(m, dtype=complex)
    z = np.asarray(z, dtype=complex)
    far = ~np.isfinite(z)
    w = np.where(far, 1.0, z)
    top, low = np.where(far, a, a * w + b), np.where(far, c, c * w + d)
    pole = low == 0
    with np.errstate(over="ignore", invalid="ignore"):  # майже полюс: частка не вміщується у double
        w = top / np.where(pole, 1.0, low)
    return np.where(pole | ~np.isfinite(w), INF, w)


def to_standard(p, q, r) -> np.ndarray:
    """Матриця відображення p, q, r → 0, ∞, 1, формула (2) п. 10; одна з точок може бути ∞."""
    if not np.isfinite(p):
        return np.array([[0, r - q], [1, -q]], dtype=complex)
    if not np.isfinite(q):
        return np.array([[1, -p], [0, r - p]], dtype=complex)
    if not np.isfinite(r):
        return np.array([[1, -p], [1, -q]], dtype=complex)
    return np.array([[r - q, -p * (r - q)], [r - p, -q * (r - p)]], dtype=complex)


def through(source, target) -> np.ndarray:
    """Єдине дробово-лінійне відображення, що переводить три точки в три точки."""
    return np.linalg.inv(to_standard(*target)) @ to_standard(*source)


def fixed_points(m) -> np.ndarray:
    """Нерухомі точки: cz² + (d − a)z − b = 0; при c = 0 одна з них — ∞."""
    (a, b), (c, d) = np.asarray(m, dtype=complex)
    if abs(c) < 1e-14:
        return np.array([INF, INF if abs(d - a) < 1e-14 else b / (d - a)])
    return np.roots([c, d - a, -b])


def kind(m, tol: float = 1e-9) -> str:
    """Тип відображення за числом τ = tr²/det."""
    m = np.asarray(m, dtype=complex)
    tau = np.trace(m) ** 2 / np.linalg.det(m)
    if abs(tau - 4) < tol:
        return "тотожне" if np.abs(m - m[0, 0] * np.eye(2)).max() < tol else "параболічне"
    if abs(tau.imag) > tol or tau.real < -tol:
        return "локсодромічне"
    return "еліптичне" if tau.real < 4 else "гіперболічне"


def mirror(z, centre: complex, radius: float) -> np.ndarray:
    """Точка, симетрична з z відносно кола: формула (6) п. 9."""
    return centre + radius**2 / np.conj(np.asarray(z) - centre)


def disk_map(a: complex, turn: float = 0.0) -> np.ndarray:
    """Автоморфізм круга e^{iθ}(z − a)/(1 − āz), формула (6) п. 10."""
    k = np.exp(1j * turn)
    return np.array([[k, -k * a], [-np.conj(a), 1]], dtype=complex)


def half_plane_to_disk(a: complex, turn: float = 0.0) -> np.ndarray:
    """e^{iθ}(z − a)/(z − ā), формула (5) п. 10."""
    k = np.exp(1j * turn)
    return np.array([[k, -k * a], [1, -np.conj(a)]], dtype=complex)


# ── Геометрія Лобачевського в крузі ─────────────────────────────────────────────────────────


def hyperbolic_distance(z, w) -> np.ndarray:
    """ln (1 + δ)/(1 − δ), δ = |w − z|/|1 − z̄w| (задача 8)."""
    z, w = np.asarray(z, dtype=complex), np.asarray(w, dtype=complex)
    return 2 * np.arctanh(np.abs(w - z) / np.abs(1 - np.conj(z) * w))


def hyperbolic_line(z: complex, w: complex) -> tuple[complex, float]:
    """(центр, радіус) кола через z, w, ортогонального до |z| = 1; для діаметра радіус нескінченний."""
    m = np.array([[z.real, z.imag], [w.real, w.imag]])  # |c|² = 1 + r² ⇒ 2(c, z) = 1 + |z|²
    if abs(np.linalg.det(m)) < 1e-12:
        return complex(np.inf), math.inf
    c = complex(*np.linalg.solve(2 * m, [1 + abs(z) ** 2, 1 + abs(w) ** 2]))
    return c, math.sqrt(abs(c) ** 2 - 1)


def tree_edge(degree: int) -> float:
    """Найменша довжина ребра, за якої дерево степеня degree лягає без самоперетинів."""
    return 2 * math.acosh(1 / math.sin(math.pi / degree))


def stride(edge: float, turn: float) -> np.ndarray:
    """Крок уперед на edge, потім поворот на turn — рух круга."""
    c, s = math.cosh(edge / 2), math.sinh(edge / 2)
    return np.array([[c, s], [s, c]]) @ np.diag([np.exp(0.5j * turn), np.exp(-0.5j * turn)])


def tiling_mirror(p: int, q: int) -> tuple[float, float]:
    """Третє дзеркало трикутника (π/2, π/p, π/q) з вершиною в нулі: центр на дійсній осі й радіус."""
    k = math.sin(math.pi / p) / math.cos(math.pi / q)
    centre = 1 / math.sqrt(1 - k * k)
    return centre, k * centre


def tiling_parity(z: np.ndarray, p: int, q: int, rounds: int = 60) -> tuple[np.ndarray, np.ndarray]:
    """(парність кількості відбиттів, згорнута точка) для паркету з правильних p-кутників, по q у вершині."""
    centre, radius = tiling_mirror(p, q)
    z = np.array(z, dtype=complex)
    odd = np.zeros(z.shape, dtype=bool)
    step = 2 * math.pi / p
    live = np.abs(z) < 1
    for _ in range(rounds):
        w = z[live]
        w = w * np.exp(-1j * step * np.round(np.angle(w) / step))  # поворот — два відбиття
        flip = w.imag < 0
        w = np.where(flip, np.conj(w), w)
        inside = np.abs(w - centre) < radius
        w = np.where(inside, mirror(np.where(inside, w, 0), centre, radius), w)
        z[live] = w
        odd[live] ^= flip ^ inside
        left = np.zeros_like(live)
        left[live] = inside
        live = left
        if not live.any():
            break
    return odd, z


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def reflection(z) -> np.ndarray:
    """Коефіцієнт відбиття Γ = (z − 1)/(z + 1) для зведеного опору z: права півплощина → круг."""
    return apply([[1, -1], [1, 1]], z)


def l_match(load: complex, z0: float, frequency: float) -> tuple[float, float]:
    """(L, C): котушка послідовно, конденсатор паралельно; навантаження з Re < z0."""
    r, x = load.real / z0, load.imag / z0
    goal = math.sqrt(r - r * r)  # Re 1/(r + iX) = 1
    omega = 2 * math.pi * frequency
    return (goal - x) * z0 / omega, goal / r / (z0 * omega)


def common_mirror_points(outer: float, inner: float, shift: float) -> tuple[float, float]:
    """Точки дійсної осі, симетричні відразу відносно |z| = outer і |z − shift| = inner."""
    # p·q = outer², (p − shift)(q − shift) = inner²
    s = (outer**2 + shift**2 - inner**2) / shift
    root = math.sqrt(s * s / 4 - outer**2)
    return s / 2 - root, s / 2 + root


def cable_modulus(outer: float, inner: float, shift: float) -> float:
    """ln відношення радіусів концентричних кіл, на які переходить пара; ємність 2πε/цього числа."""
    return math.acosh((outer**2 + inner**2 - shift**2) / (2 * outer * inner))


def bilinear(s, step: float) -> np.ndarray:
    """z = (1 + sT/2)/(1 − sT/2): ліва півплощина → одиничний круг."""
    return apply([[step / 2, 1], [-step / 2, 1]], s)


def low_pass(cutoff: float, rate: float, corrected: bool = True) -> tuple[float, float]:
    """(b, a) фільтра y_n = b(x_n + x_{n−1}) + a·y_{n−1}; corrected — частоту зрізу підправлено тангенсом."""
    k = math.pi * cutoff / rate
    k = math.tan(k) if corrected else k
    return k / (1 + k), (1 - k) / (1 + k)


def gain(b: float, a: float, frequency, rate: float) -> np.ndarray:
    u = np.exp(-2j * math.pi * np.asarray(frequency) / rate)
    return np.abs(b * (1 + u) / (1 - a * u))
