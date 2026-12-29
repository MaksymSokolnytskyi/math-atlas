"""Простір ℂⁿ: комплексна структура, прямі й проєктивний простір, розшарування Гопфа, кулі й полікруги;
рівномірні набори поворотів, піки сигналу, відновлення фаз, коди з прямих."""

from __future__ import annotations

import math

import numpy as np

# ── комплексна структура ─────────────────────────────────────────────────────────────────────


def times_i(v) -> np.ndarray:
    """Множення на i в дійсних координатах (x₁…xₙ, y₁…yₙ)."""
    v = np.asarray(v, dtype=float)
    n = v.shape[-1] // 2
    return np.concatenate([-v[..., n:], v[..., :n]], axis=-1)


def is_analytic(basis, tol: float = 1e-9) -> bool:
    """Чи інваріантна площина, натягнута на рядки basis, відносно множення на i."""
    q, _ = np.linalg.qr(np.asarray(basis, dtype=float).T)
    w = times_i(q.T)
    return bool(np.abs(w - w @ q @ q.T).max() < tol)


def holomorphy_angle(u, v) -> float:
    """Кут між iu і площиною (u, v): 0 — комплексна пряма, π/2 — цілком дійсна площина."""
    q, _ = np.linalg.qr(np.array([u, v], dtype=float).T)
    return math.acos(min(1.0, abs(float(times_i(q[:, 0]) @ q[:, 1]))))


def line_in_ball(a, w, r: float = 1.0):
    """Перетин прямої a + wζ з кулею |z| < r: центр і радіус круга в площині ζ (None, якщо порожньо)."""
    a, w = np.asarray(a, dtype=complex), np.asarray(w, dtype=complex)
    ww = np.vdot(w, w).real
    centre = -np.vdot(w, a) / ww
    rest = r**2 - np.vdot(a, a).real + abs(np.vdot(w, a)) ** 2 / ww
    return (centre, math.sqrt(rest / ww)) if rest > 0 else None


def ball_share(n: int) -> float:
    """Частка об'єму одиничного полікруга в ℂⁿ, яку займає одинична куля: 1/n!."""
    return 1 / math.factorial(n)


# ── прямі через нуль ─────────────────────────────────────────────────────────────────────────


def overlap(a, b) -> float:
    """|(a, b)|/(|a||b|): 1 — та сама пряма, 0 — ортогональні."""
    a, b = np.asarray(a, dtype=complex), np.asarray(b, dtype=complex)
    return float(abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b)))


def hopf(z1, z2) -> np.ndarray:
    """Пряма через (z₁, z₂) як точка сфери: (2Re z₁z̄₂, 2Im z₁z̄₂, |z₁|² − |z₂|²)/|z|²."""
    z1, z2 = np.asarray(z1, dtype=complex), np.asarray(z2, dtype=complex)
    p = 2 * z1 * np.conj(z2)
    return np.array([p.real, p.imag, np.abs(z1) ** 2 - np.abs(z2) ** 2]) / (
        np.abs(z1) ** 2 + np.abs(z2) ** 2
    )


def lift(point) -> np.ndarray:
    """Одиничний вектор прямої, що відповідає точці сфери."""
    x, y, z = np.asarray(point, dtype=float) / np.linalg.norm(point)
    if z < -1 + 1e-12:
        return np.array([0, 1], dtype=complex)
    a = math.sqrt((1 + z) / 2)
    return np.array([a, (x - 1j * y) / (2 * a)])


def stereo(z1, z2) -> np.ndarray:
    """Тривимірна сфера → простір, з полюса z₂ = i."""
    z1, z2 = np.asarray(z1, dtype=complex), np.asarray(z2, dtype=complex)
    return np.array([z1.real, z1.imag, z2.real]) / (1 - z2.imag)


# ── повороти ─────────────────────────────────────────────────────────────────────────────────


def sunflower(n: int) -> np.ndarray:
    """n майже рівномірних напрямків."""
    k = np.arange(n) + 0.5
    z = 1 - 2 * k / n
    a = np.pi * (1 + math.sqrt(5)) * k
    return np.stack([np.sqrt(1 - z**2) * np.cos(a), np.sqrt(1 - z**2) * np.sin(a), z], axis=1)


def quaternions(theta, phi, psi) -> np.ndarray:
    """Поворот із напрямком осі (θ, φ) і власним обертом ψ як точка сфери в ℂ² = ℝ⁴."""
    theta, phi, psi = np.broadcast_arrays(theta, phi, psi)
    a = np.cos(theta / 2) * np.exp(1j * (psi + phi) / 2)
    b = np.sin(theta / 2) * np.exp(1j * (psi - phi) / 2)
    return np.stack([a.real, a.imag, b.real, b.imag], axis=-1).reshape(-1, 4)


def fibre_grid(directions: int, spins: int) -> np.ndarray:
    """Рівномірні напрямки × рівномірне коло над кожним."""
    d = sunflower(directions)
    theta, phi = np.arccos(d[:, 2]), np.arctan2(d[:, 1], d[:, 0])
    return quaternions(theta[:, None], phi[:, None], 2 * np.pi * np.arange(spins)[None] / spins)


def euler_grid(step: float) -> np.ndarray:
    """Наївна сітка: кути Ейлера з однаковим кроком (радіани)."""
    n = round(2 * np.pi / step)
    full = 2 * np.pi * np.arange(n) / n
    half = np.linspace(0, np.pi, round(np.pi / step) + 1)
    return quaternions(*np.meshgrid(half, full, full, indexing="ij"))


def nearest_angle(grid: np.ndarray, probes: np.ndarray) -> np.ndarray:
    """Кут повороту від кожної проби до найближчого елемента набору."""
    best = np.concatenate(
        [
            np.abs(part @ grid.T).max(1)
            for part in np.array_split(probes, max(1, len(probes) // 100))
        ]
    )
    return 2 * np.arccos(np.minimum(best, 1))


def random_rotations(n: int, rng) -> np.ndarray:
    q = rng.normal(size=(n, 4))
    return q / np.linalg.norm(q, axis=1)[:, None]


# ── піки ─────────────────────────────────────────────────────────────────────────────────────


def envelope(z, finer: int = 4) -> np.ndarray:
    """|Σ z_k e^{ikt}|²/|z|² у finer·n точках періоду."""
    z = np.asarray(z, dtype=complex)
    n = z.shape[-1]
    return np.abs(np.fft.ifft(z, finer * n, axis=-1) * finer * n) ** 2 / (np.abs(z) ** 2).sum(
        -1, keepdims=True
    )


def peak_level(n: int, chance: float) -> float:
    """Рівень, який пік відносно середньої потужності перевищує з імовірністю chance (n незалежних відліків)."""
    return -math.log(1 - (1 - chance) ** (1 / n))


# ── фази ─────────────────────────────────────────────────────────────────────────────────────


def onto_skeleton(picture: np.ndarray, moduli: np.ndarray) -> np.ndarray:
    """Найближча точка остова {|z_ν| = moduli}: фази лишаємо, модулі виправляємо."""
    z = np.fft.fft2(picture)
    size = np.abs(z)
    return np.fft.ifft2(np.where(size > 0, z / np.where(size > 0, size, 1), 1) * moduli).real


def recover(moduli: np.ndarray, support: np.ndarray, steps: int, seed: int, beta: float = 0.7):
    """Відновлення невід'ємної картинки за модулями Фур'є й носієм (Фінап). Повертає картинку й історію нев'язок."""
    rng = np.random.default_rng(seed)
    x = onto_skeleton(rng.uniform(size=moduli.shape) * support, moduli)
    history, frames = [], []
    for k in range(steps):
        y = onto_skeleton(x, moduli)
        good = support & (y >= 0)
        history.append(
            float(np.linalg.norm(y[~good]) / np.linalg.norm(moduli) * math.sqrt(moduli.size))
        )
        frames.append(np.where(good, y, 0))
        x = np.where(good, y, 0 if k > steps - 30 else x - beta * y)
    return frames[-1], np.array(history), frames


# ── невідомий канал ──────────────────────────────────────────────────────────────────────────

SQUARE = np.array([[1, 1j**k] for k in range(4)]) / math.sqrt(2)
TETRA = np.array([lift(p) for p in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))])


def miss_rate(code: np.ndarray, energy: float, trials: int, rng) -> float:
    """Частка помилок: слово множиться на невідому фазу, додається шум, шукаємо найближчу пряму."""
    sent = rng.integers(len(code), size=trials)
    phase = np.exp(2j * np.pi * rng.uniform(size=trials))
    noise = (rng.normal(size=(trials, 2)) + 1j * rng.normal(size=(trials, 2))) / math.sqrt(2)
    got = math.sqrt(energy) * phase[:, None] * code[sent] + noise
    return float(np.mean(np.abs(got @ code.conj().T).argmax(1) != sent))
