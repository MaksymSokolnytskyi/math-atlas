"""Стійкість рівноваги: перше наближення, область притягання за функцією Ляпунова, критерій Рауса — Гурвіца;
регулятор Ватта, притримування записів у LSM-дереві, палиця на пальці, мережа Гопфілда."""

from __future__ import annotations

import math

import numpy as np

from mathkit.core.topological_type import lyapunov_form

# ── Критерії ──────────────────────────────────────────────────────────────────────────────


def hurwitz_minors(coeffs) -> np.ndarray:
    """Головні мінори матриці Гурвіца для λⁿ + a₁λⁿ⁻¹ + … + aₙ (coeffs = [1, a₁, …, aₙ])."""
    c = np.asarray(coeffs, dtype=float)
    n = len(c) - 1
    h = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            k = 2 * (j + 1) - (i + 1)
            if 0 <= k <= n:
                h[i, j] = c[k]
    return np.array([np.linalg.det(h[:m, :m]) for m in range(1, n + 1)])


def is_stable_polynomial(coeffs) -> bool:
    return bool(np.all(hurwitz_minors(coeffs) > 0))


def jacobian(field, x: np.ndarray, d: float = 1e-6) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    return np.stack([(field(x + d * e) - field(x - d * e)) / (2 * d) for e in np.eye(len(x))], 1)


def certified_level(field, a: np.ndarray, reach: float = 6.0, rays: int = 720, steps: int = 600):
    """(P, c): найбільше c, для якого L_v r² < 0 на 0 < r² < c (плоске поле, перевірка на сітці)."""
    p = -lyapunov_form(a)
    w, v = np.linalg.eigh(p)
    s = np.linspace(0, 2 * np.pi, rays, endpoint=False)
    ring = v @ np.diag(w**-0.5) @ np.stack([np.cos(s), np.sin(s)])
    levels = np.linspace(reach / steps, reach, steps)
    for c in levels:
        x = math.sqrt(c) * ring
        if np.any(np.einsum("ik,ij,jk->k", x, p, field(x)) >= 0):
            return p, float(c - reach / steps)
    return p, float(levels[-1])


# ── Приклади ──────────────────────────────────────────────────────────────────────────────


def reversed_van_der_pol(x: np.ndarray) -> np.ndarray:
    return np.stack([-x[1], x[0] - (1 - x[0] ** 2) * x[1]])


def big_loop(x: np.ndarray) -> np.ndarray:
    """ṙ = r(1 − r), θ̇ = (1 − cos θ)/2: усі точки, крім нуля, приходять у (1, 0), але спершу далеко відходять."""
    r = np.hypot(x[0], x[1])
    turn = (1 - x[0] / r) / 2
    return np.stack([x[0] * (1 - r) - x[1] * turn, x[1] * (1 - r) + x[0] * turn])


# ── Регулятор ─────────────────────────────────────────────────────────────────────────────


def governor(
    friction: float, inertia: float, load: float = 0.5, steam: float = 1.0, g: float = 1.0
):
    """(φ, φ̇, ω): кулі регулятора й маховик машини; маса куль і довжина стрижнів — одиниці."""

    def field(x):
        s, c = np.sin(x[0]), np.cos(x[0])
        return np.stack(
            [x[1], x[2] ** 2 * s * c - g * s - friction * x[1], (steam * c - load) / inertia]
        )

    return field


def governor_rest(load: float = 0.5, steam: float = 1.0, g: float = 1.0) -> np.ndarray:
    c = load / steam
    return np.array([math.acos(c), 0.0, math.sqrt(g / c)])


def governor_number(
    friction: float, inertia: float, load: float = 0.5, steam: float = 1.0, g: float = 1.0
) -> float:
    """bJν/m, ν = |dω₀/dF| — нерівномірність; стійко, якщо більше за 1."""
    return friction * inertia * governor_rest(load, steam, g)[2] / (2 * load)


# ── Притримування записів ─────────────────────────────────────────────────────────────────

STORE = {"amplify": 10.0, "disk": 200.0, "top": 40.0, "target": 4000.0, "watch": 10.0, "act": 5.0}


def write_stall(width: float, c: dict = STORE):
    """(борг злиття D, його згладжене значення s, дозволена швидкість запису w); МБ і секунди."""

    def field(x):
        allowed = c["top"] / (1 + np.exp(np.clip((x[1] - c["target"]) / width, -50, 50)))
        debt = c["amplify"] * x[2] - c["disk"]
        return np.stack(
            [
                np.where((x[0] <= 0) & (debt < 0), 0.0, debt),
                (x[0] - x[1]) / c["watch"],
                (allowed - x[2]) / c["act"],
            ]
        )

    return field


def stall_gain(width: float, c: dict = STORE) -> float:
    """K = підсилення запису × крутизна правила; стійко, якщо K < 1/τ₁ + 1/τ₂."""
    return c["amplify"] * c["top"] / (4 * width)


# ── Палиця на пальці ──────────────────────────────────────────────────────────────────────


def balance(
    fall: float, delay: float, gain: float, damping: float, time: float, dt: float = 0.002
) -> np.ndarray:
    """ẍ = fall·x − gain·x(t−τ) − damping·ẋ(t−τ), x = 0.01, ẋ = 0 до початку."""
    lag = max(1, round(delay / dt))
    n = round(time / dt)
    x, v = np.full(n + lag + 1, 0.01), np.zeros(n + lag + 1)
    for k in range(lag, n + lag):
        force = fall * x[k] - gain * x[k - lag] - damping * v[k - lag]
        v[k + 1] = v[k] + dt * force
        x[k + 1] = x[k] + dt * v[k + 1]
        if abs(x[k + 1]) > 1e3:
            x[k + 1 :] = x[k + 1]
            break
    return x[lag:]


def unstable_roots(
    fall: float, gain: float, damping: float, radius: float = 60.0, points: int = 12_000
) -> int:
    """Кількість коренів (λ² − fall)e^λ + gain + damping·λ у правій півплощині (запізнення = 1), за принципом аргументу."""
    s = np.linspace(-radius, radius, points)
    axis = 1j * s
    arc = radius * np.exp(1j * np.linspace(np.pi / 2, -np.pi / 2, points))
    turn = 0.0
    for z in (axis[::1], arc):
        f = z * z - fall + (gain + damping * z) * np.exp(-z)
        turn += float(np.sum(np.angle(f[1:] / f[:-1])))
    return -round(turn / (2 * np.pi))


# ── Асоціативна пам'ять ───────────────────────────────────────────────────────────────────

LETTERS = {
    "A": [
        "..####..",
        ".##..##.",
        "##....##",
        "##....##",
        "########",
        "##....##",
        "##....##",
        "##....##",
    ],
    "T": [
        "########",
        "########",
        "...##...",
        "...##...",
        "...##...",
        "...##...",
        "...##...",
        "...##...",
    ],
    "X": [
        "##....##",
        ".##..##.",
        "..####..",
        "...##...",
        "...##...",
        "..####..",
        ".##..##.",
        "##....##",
    ],
}


def patterns(letters: dict = LETTERS) -> np.ndarray:
    return np.array(
        [[1.0 if ch == "#" else -1.0 for row in rows for ch in row] for rows in letters.values()]
    )


def memory_weights(stored: np.ndarray) -> np.ndarray:
    """Псевдообернене правило: симетричний проєктор на лінійну оболонку зразків."""
    return stored.T @ np.linalg.solve(stored @ stored.T, stored)


def hopfield(weights: np.ndarray, slope: float = 4.0):
    def field(x):
        return -x + weights @ np.tanh(slope * x)

    return field


def hopfield_energy(weights: np.ndarray, x: np.ndarray, slope: float = 4.0) -> np.ndarray:
    """E = −½ yᵀWy + Σ ∫₀^{y} arth(s)/slope ds, y = tanh(slope·x)."""
    y = np.clip(np.tanh(slope * x), -1 + 1e-15, 1 - 1e-15)
    barrier = (y * np.arctanh(y) + np.log1p(-y * y) / 2) / slope
    return -0.5 * np.einsum("i...,ij,j...->...", y, weights, y) + barrier.sum(0)
