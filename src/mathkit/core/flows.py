"""Бієкції ℝ² → ℝ², з яких складають нормалізаційні потоки (*normalizing flows*).

Афінний коупінг-шар (RealNVP, Dinh et al. 2017) змінює одну координату, дивлячись на іншу:

    (x, y) ↦ (x, y·e^{s(x)} + t(x))          — для будь-яких s, t це бієкція,

бо обернене виписується явно: y = (y' − t(x))·e^{−s(x)}, а x не змінився. Потік — композиція шарів,
і обернений потік — композиція обернених у зворотному порядку: (f_L ∘ … ∘ f_1)⁻¹ = f_1⁻¹ ∘ … ∘ f_L⁻¹
(Шварц, гл. I §2, с. 16).
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np

Field = Callable[[np.ndarray], np.ndarray]


@dataclass(frozen=True)
class AffineCoupling:
    """Шар, що змінює координату `axis` (0 або 1) за другою координатою.

    strength ∈ [0, 1] плавно вмикає шар: при 0 це тотожне відображення — зручно для анімацій.
    """

    axis: int
    scale: Field
    shift: Field
    strength: float = 1.0

    def _st(self, cond: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return self.strength * self.scale(cond), self.strength * self.shift(cond)

    def forward(self, p: np.ndarray) -> np.ndarray:
        p = np.array(p, dtype=float)
        cond = p[..., 1 - self.axis]
        s, t = self._st(cond)
        p[..., self.axis] = p[..., self.axis] * np.exp(s) + t
        return p

    def inverse(self, p: np.ndarray) -> np.ndarray:
        p = np.array(p, dtype=float)
        cond = p[..., 1 - self.axis]  # умовна координата не змінилась — її бачимо і «на виході»
        s, t = self._st(cond)
        p[..., self.axis] = (p[..., self.axis] - t) * np.exp(-s)
        return p

    def log_det(self, p: np.ndarray) -> np.ndarray:
        """log |det J| у точці p: якобіан трикутний, на діагоналі 1 і e^{s}."""
        return self.strength * self.scale(np.asarray(p)[..., 1 - self.axis])

    def with_strength(self, strength: float) -> AffineCoupling:
        return AffineCoupling(self.axis, self.scale, self.shift, strength)


def forward(layers: Sequence[AffineCoupling], p: np.ndarray) -> np.ndarray:
    """f = f_L ∘ … ∘ f_1: шари застосовуються по черзі, перший — першим."""
    for layer in layers:
        p = layer.forward(p)
    return p


def inverse(layers: Sequence[AffineCoupling], p: np.ndarray) -> np.ndarray:
    """f⁻¹ = f_1⁻¹ ∘ … ∘ f_L⁻¹: обертаємо кожен шар і порядок."""
    for layer in reversed(layers):
        p = layer.inverse(p)
    return p


def banana() -> list[AffineCoupling]:
    """Два шари, що перетворюють стандартну гауссіану на «банан» — приклад для рисунків і тестів."""
    return [
        AffineCoupling(axis=1, scale=lambda x: -0.35 + 0.0 * x, shift=lambda x: 0.55 * x**2 - 1.2),
        AffineCoupling(
            axis=0, scale=lambda y: 0.25 * np.tanh(y), shift=lambda y: 0.45 * np.sin(1.4 * y)
        ),
    ]
