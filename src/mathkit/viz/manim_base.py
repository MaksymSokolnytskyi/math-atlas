"""Спільна база сцен Manim: папір і чорнило як у vault, детермінований seed.

Імпортується лише з модулів *_manim.py (група `anim`), щоб решта пакета не залежала від Manim.
"""

from __future__ import annotations

import os

import numpy as np
from manim import Scene, TexTemplate, config

from mathkit.viz.style import FAINT, INK, PALETTE, PAPER

TEX = TexTemplate()
TEX.add_to_preamble(r"\usepackage{amsmath,amssymb}")


class BaseScene(Scene):
    """Від цього класу наслідуються всі сцени курсу."""

    ink, faint, palette = INK, FAINT, PALETTE

    def setup(self) -> None:
        config.background_color = PAPER
        self.camera.background_color = PAPER
        self.rng = np.random.default_rng(int(os.environ.get("MATHKIT_SEED", "0")))
