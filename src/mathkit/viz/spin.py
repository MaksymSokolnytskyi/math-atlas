"""Обертання 3D-сцен і проєкції з вищих вимірів.

Статичний 3D-рисунок часто не показує, де саме поверхня перетинає площину чи куди «дивиться» вектор.
Тому 3D-рисунки робимо анімаціями (``kind="webp"``), у яких камера обертається.

    @figure(f"{NODE}-saddle", node=NODE, kind="webp", fps=15)
    def saddle(rng):
        fig = plt.figure(); ax = fig.add_subplot(projection="3d")
        ax.plot_surface(...)
        return spin(fig)                      # повний оберт навколо вертикалі

    return spin(fig, sweep=90, rock=True)     # «гойдання» ±45°: для поверхонь, де зворотний бік не цікавий

Для сцен більшої розмірності — ``rotate_nd`` (поворот у координатній площині ℝⁿ) і ``project``
(ортогональна чи перспективна проєкція на перші три координати). У ``update`` перемальовуємо дані на
кожному кадрі, а ``spin`` водночас обертає камеру.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.figure import Figure


def axes3d(fig: Figure) -> list:
    return [ax for ax in fig.axes if getattr(ax, "name", "") == "3d"]


def azimuths(k: int, frames: int, base: float, sweep: float, rock: bool) -> float:
    """Азимут камери на кадрі k: рівномірний оберт на ``sweep`` градусів або гойдання ±sweep/2."""
    t = k / frames
    if rock:
        return base + 0.5 * sweep * np.sin(2 * np.pi * t)
    return base + sweep * t


def spin(
    fig: Figure,
    *,
    frames: int = 60,
    sweep: float = 360.0,
    rock: bool = False,
    elev: float | None = None,
    axes: Sequence | None = None,
    update: Callable[[int, float], None] | None = None,
) -> FuncAnimation:
    """Анімація обертання камери всіх 3D-осей фігури (або ``axes``).

    ``update(k, t)`` (t ∈ [0, 1)) викликається перед поворотом камери: так можна водночас рухати дані.
    Кадри замкнені в цикл: останній кадр переходить у перший без стрибка.
    """
    targets = list(axes) if axes is not None else axes3d(fig)
    if not targets:
        raise ValueError("на фігурі немає 3D-осей")
    base = [(ax.azim, ax.elev if elev is None else elev) for ax in targets]

    def step(k: int):
        if update is not None:
            update(k, k / frames)
        for ax, (az, el) in zip(targets, base, strict=True):
            ax.view_init(elev=el, azim=azimuths(k, frames, az, sweep, rock))
        return []

    return FuncAnimation(fig, step, frames=frames, blit=False)


def rotate_nd(points: np.ndarray, angle: float, plane: tuple[int, int]) -> np.ndarray:
    """Поворот точок ℝⁿ (рядки) на кут ``angle`` у координатній площині ``plane = (i, j)``."""
    i, j = plane
    pts = np.array(points, dtype=float, copy=True)
    c, s = np.cos(angle), np.sin(angle)
    xi, xj = pts[:, i].copy(), pts[:, j].copy()
    pts[:, i] = c * xi - s * xj
    pts[:, j] = s * xi + c * xj
    return pts


def project(points: np.ndarray, dim: int = 3, distance: float | None = None) -> np.ndarray:
    """Проєкція ℝⁿ → ℝ^dim на перші ``dim`` координати.

    ``distance=None`` — ортогональна. Інакше — перспектива з центру на відстані ``distance`` уздовж
    кожної відкинутої осі (як «тінь» тесеракта): x ↦ x · d / (d − w).
    """
    pts = np.asarray(points, dtype=float)
    out = pts[:, :dim].copy()
    if distance is not None:
        for w in pts[:, dim:].T:
            out *= (distance / (distance - w))[:, None]
    return out
