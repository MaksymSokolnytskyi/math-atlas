"""e^{tA} через власні вектори, коли власні числа дійсні й різні: вузол, сідло, рекурентні послідовності;
наркоз із перерозподілом, генератор технецію, втрата даних у реплікованому сховищі, перехідний ріст."""

from __future__ import annotations

import math

import numpy as np

# ── Алгоритм §17 ──────────────────────────────────────────────────────────────────────────


def modes(a: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Дійсні різні власні числа (за спаданням) і власні вектори стовпцями."""
    w, v = np.linalg.eig(np.asarray(a, dtype=float))
    if np.abs(np.imag(w)).max() > 1e-12:
        raise ValueError("власні числа не дійсні")
    order = np.argsort(-w.real)
    return w.real[order], v.real[:, order]


def solve(a: np.ndarray, start: np.ndarray, t: np.ndarray) -> np.ndarray:
    """φ(t) = Σ C_k e^{λ_k t} ξ_k; вісь часу — остання."""
    w, v = modes(a)
    c = np.linalg.solve(v, np.asarray(start, dtype=float))
    return (v * c) @ np.exp(np.multiply.outer(w, np.asarray(t, dtype=float)))


def pendulum(k: float) -> np.ndarray:
    """Маятник із тертям ẍ = −x − kẋ."""
    return np.array([[0.0, 1.0], [-1.0, -k]])


def inverted(k: float) -> np.ndarray:
    """Перевернутий маятник із тертям ẍ = x − kẋ."""
    return np.array([[0.0, 1.0], [1.0, -k]])


def recurrence(c: np.ndarray, first: np.ndarray, n: int) -> float:
    """a_n для a_n = c₁a_{n−1} + … + c_k a_{n−k} через власні числа супровідної матриці."""
    c = np.asarray(c, dtype=float)
    k = len(c)
    a = np.zeros((k, k))
    a[0] = c
    a[1:, :-1] = np.eye(k - 1)
    w, v = np.linalg.eig(a)
    state = np.asarray(first, dtype=float)[::-1]
    return float(np.real((v * w ** (n - k + 1)) @ np.linalg.solve(v, state))[0])


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def compartments(k10: float, k12: float, k21: float) -> np.ndarray:
    """Кров ↔ тканини, виведення лише з крові."""
    return np.array([[-(k10 + k12), k21], [k12, -k21]])


def wake_times(a: np.ndarray, level: float, doses: int) -> np.ndarray:
    """Тривалості сну: щойно в крові лишається level, додаємо дозу до 1."""
    w, v = modes(a)
    state = np.array([1.0, 0.0])
    out = []
    for _ in range(doses):
        c = np.linalg.solve(v, state)
        lo, hi = 0.0, 200.0
        for _ in range(80):
            mid = (lo + hi) / 2
            if (v[0] * c) @ np.exp(w * mid) > level:
                lo = mid
            else:
                hi = mid
        out.append(hi)
        state = (v * c) @ np.exp(w * hi)
        state[0] = 1.0
    return np.array(out)


def daughter_peak(parent: float, child: float) -> float:
    """Момент найбільшої кількості дочірнього нукліда (сталі розпаду)."""
    return math.log(child / parent) / (child - parent)


def replicas(fail: float, repair: float, copies: int = 2) -> np.ndarray:
    """Ймовірності станів «живих copies, …, 1»; усі копії втрачено — вихід із системи."""
    a = np.zeros((copies, copies))
    for j in range(copies):
        alive = copies - j
        a[j, j] -= alive * fail
        if j + 1 < copies:
            a[j + 1, j] += alive * fail
        if j > 0:
            a[j, j] -= repair
            a[j - 1, j] += repair
    return a


def mean_life(a: np.ndarray) -> float:
    """∫ Σ p dt = −1ᵀA⁻¹e₁."""
    e = np.zeros(len(a))
    e[0] = 1
    return float(-np.linalg.solve(a, e).sum())


def streak(reynolds: float) -> np.ndarray:
    """Вихор (згасає) піднімає повільну рідину й живить смугу (теж згасає)."""
    return np.array([[-1 / reynolds, 0.0], [1.0, -2 / reynolds]])
