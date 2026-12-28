"""Особливі точки в просторі й еквівалентність потоків: лінійна, гладка, топологічна;
вихори за інваріантами Q, R; два алгоритми обмеження запитів; аналогова модель підвіски; калібрування лінійної мережі."""

from __future__ import annotations

import math

import numpy as np

# ── Спектри ───────────────────────────────────────────────────────────────────────────────


def spectral_case(a: np.ndarray, tol: float = 1e-9) -> str:
    """Номер грубого випадку дійсного оператора в R³ (рис. 142): 1–5, зі штрихом після заміни t на −t; '' — вироджений."""
    w = np.linalg.eigvals(np.asarray(a, dtype=float))
    re = w.real
    if np.any(np.abs(re) <= tol):
        return ""
    minus = int(np.sum(re < 0))
    dash = "" if minus >= 2 else "'"
    if minus < 2:
        w, re = -w, -re
    real = np.abs(w.imag) <= tol
    if real.all():
        gaps = np.diff(np.sort(re))
        if np.any(gaps <= tol):
            return ""
        return ("1" if np.all(re < 0) else "2") + dash
    pair, single = float(re[~real][0]), float(re[real][0])
    if abs(pair - single) <= tol:
        return ""
    if single > 0:
        return "5" + dash
    return ("3" if pair < single else "4") + dash


def conjugator(a: np.ndarray, b: np.ndarray, tol: float = 1e-8) -> np.ndarray | None:
    """Невироджене дійсне h, hA = Bh, для операторів із простими однаковими власними числами; інакше None."""
    wa, va = np.linalg.eig(np.asarray(a, dtype=float))
    wb, vb = np.linalg.eig(np.asarray(b, dtype=float))
    order = [int(np.argmin(np.abs(wb - w))) for w in wa]
    if len(set(order)) < len(wa) or np.max(np.abs(wb[order] - wa)) > tol:
        return None

    def real_basis(w, v):
        cols = []
        for lam, xi in zip(w, v.T, strict=True):
            if abs(lam.imag) <= tol:
                cols.append(xi.real)
            elif lam.imag > 0:
                cols += [xi.real, xi.imag]
        return np.stack(cols, 1)

    return real_basis(wb[order], vb[:, order]) @ np.linalg.inv(real_basis(wa, va))


def power_map(x: np.ndarray, a: float) -> np.ndarray:
    """h(x) = sgn x · |x|^a: переводить потік e^{λt}x у потік e^{aλt}x."""
    return np.sign(x) * np.abs(x) ** a


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def qr_invariants(gradient: np.ndarray) -> tuple[float, float, float]:
    """(Q, R, D) для градієнта швидкості без сліду: λ³ + Qλ + R = 0, D = Q³ + 27R²/4 (D > 0 — є обертання)."""
    g = np.asarray(gradient, dtype=float)
    q, r = -0.5 * float(np.trace(g @ g)), -float(np.linalg.det(g))
    return q, r, q**3 + 27 * r * r / 4


def bucket(arrivals: np.ndarray, rate: float, burst: int) -> np.ndarray:
    """Діряве відро: стан — рівень води; запит (одна одиниця) проходить, якщо вода не переллється."""
    level, last, out = 0.0, 0.0, []
    for t in arrivals:
        level = max(0.0, level - rate * (t - last))
        last = t
        ok = level + 1 <= burst + 1e-9
        level += ok
        out.append(ok)
    return np.array(out, dtype=bool)


def timestamp_limiter(arrivals: np.ndarray, rate: float, burst: int) -> np.ndarray:
    """GCRA: стан — один момент часу, коли відро спорожніє."""
    empty, out = 0.0, []
    for t in arrivals:
        start = max(empty, t)
        ok = start + 1 / rate - t <= burst / rate + 1e-9
        if ok:
            empty = start + 1 / rate
        out.append(ok)
    return np.array(out, dtype=bool)


def oscillator(friction: float, stiffness: float) -> np.ndarray:
    """ẍ + friction·ẋ + stiffness·x = 0."""
    return np.array([[0.0, 1.0], [-stiffness, -friction]])


def circuit(resistance: float, inductance: float, capacity: float) -> np.ndarray:
    """(U, I) послідовного контура: U̇ = I/C, İ = −U/L − RI/L."""
    return np.array([[0.0, 1 / capacity], [-1 / inductance, -resistance / inductance]])


def responses(a: np.ndarray, b: np.ndarray, c: np.ndarray, n: int) -> np.ndarray:
    """c Aᵏ b для k = 0…n−1 — усе, що видно ззовні лінійної рекурентної мережі."""
    out, x = [], np.asarray(b, dtype=float)
    for _ in range(n):
        out.append(float(np.dot(c, x)))
        x = np.asarray(a, dtype=float) @ x
    return np.array(out)


def log_period(rate: complex) -> float:
    """Множник, на який стискається спіраль за один оберт."""
    return math.exp(2 * math.pi * rate.real / abs(rate.imag))
