"""ż = λz на комплексній прямій: фокус, центр, логарифмічна спіраль; комплексний розклад за власними векторами;
дрейф у схрещених полях, спіраль Екмана, гойдання вежі, комплексний нейрон."""

from __future__ import annotations

import math

import numpy as np

# ── Комплексна пряма ──────────────────────────────────────────────────────────────────────


def flow(rate: complex, start: complex, t: np.ndarray) -> np.ndarray:
    return start * np.exp(complex(rate) * np.asarray(t, dtype=float))


def kind(rate: complex, tol: float = 1e-12) -> str:
    """Тип особливої точки z = 0 рівняння ż = λz."""
    a, w = complex(rate).real, complex(rate).imag
    if abs(w) <= tol:
        return (
            "нерухомі точки" if abs(a) <= tol else ("стійкий вузол" if a < 0 else "нестійкий вузол")
        )
    if abs(a) <= tol:
        return "центр"
    return "стійкий фокус" if a < 0 else "нестійкий фокус"


def complex_solve(a: np.ndarray, start: np.ndarray, t: np.ndarray) -> np.ndarray:
    """φ(t) = Σ c_k e^{λ_k t} ξ_k у ℂⁿ для попарно різних власних чисел; вісь часу — остання."""
    w, v = np.linalg.eig(np.asarray(a, dtype=complex))
    c = np.linalg.solve(v, np.asarray(start, dtype=complex))
    return (v * c) @ np.exp(np.multiply.outer(w, np.asarray(t, dtype=float)))


# ── Задачі ────────────────────────────────────────────────────────────────────────────────

ELECTRON = (1.602e-19, 9.109e-31)


def gyration(charge: float, mass: float, field: float) -> float:
    """Циклотронна частота, рад/с."""
    return charge * field / mass


def drift(
    electric: complex, magnetic: float, collisions: float = 0.0, omega: float = 1.0
) -> complex:
    """Стала швидкість v_d: 0 = (q/m)E − (ν + iω)v, поле B — уздовж осі, перпендикулярної до площини."""
    return omega * electric / magnetic / complex(collisions, omega)


def orbit(
    electric: complex, magnetic: float, omega: float, start: complex, t: np.ndarray
) -> np.ndarray:
    """Траєкторія частинки з початку координат без зіткнень."""
    d = drift(electric, magnetic, 0.0, omega)
    t = np.asarray(t, dtype=float)
    return d * t + (start - d) * (1 - np.exp(-1j * omega * t)) / (1j * omega)


def ekman(
    stress: float, viscosity: float, coriolis: float, z: np.ndarray, density: float = 1025.0
) -> np.ndarray:
    """Комплексна швидкість течії на глибині z ≤ 0; вітер — уздовж дійсної осі."""
    depth = math.sqrt(2 * viscosity / coriolis)
    k = (1 + 1j) / depth
    return stress / (density * viscosity * k) * np.exp(k * np.asarray(z, dtype=float))


def rate_from_peaks(first: float, later: float, cycles: int, duration: float) -> complex:
    """λ за двома амплітудами через cycles повних коливань."""
    return complex(math.log(later / first) / duration, 2 * math.pi * cycles / duration)


def resonance(pole: complex, period: np.ndarray) -> np.ndarray:
    """|1/(1 − λe^{−iθ})| — відгук комплексного нейрона x ← λx + u на вхід e^{iθn}."""
    turn = 2 * np.pi / np.asarray(period, dtype=float)
    return 1 / np.abs(1 - pole * np.exp(-1j * turn))


def recall(pole: complex, signal: np.ndarray) -> np.ndarray:
    x, out = 0j, []
    for u in signal:
        x = pole * x + u
        out.append(x)
    return np.array(out)
