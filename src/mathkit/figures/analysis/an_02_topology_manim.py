"""Гл. II Топологія — сцени Manim (потрібна група `anim`)."""

from __future__ import annotations

import numpy as np
from manim import DOWN, UP, Create, Dot, FadeIn, MathTex, NumberPlane, Transform, VGroup, Write

from mathkit.figures import figure
from mathkit.viz.manim_base import TEX, BaseScene

# ── §12 Теорема про нерухому точку ─────────────────────────────────────────────
# f(x) = A x + b у ℝ²: поворот на 50° зі стисненням k = 0.72. Хмара точок за кожну
# ітерацію стискається в k разів — і вся стягується в єдину x*.
K = 0.72
_T = np.deg2rad(50)
A = K * np.array([[np.cos(_T), -np.sin(_T)], [np.sin(_T), np.cos(_T)]])
B = np.array([1.2, -0.4])
X_STAR = np.linalg.solve(np.eye(2) - A, B)


def f(x: np.ndarray) -> np.ndarray:
    return A @ x + B


@figure(
    "an.02.12-contraction-cloud",
    node="an.02.12",
    kind="manim",
    caption="Стиснення в ℝ²: хмара точок за кожну ітерацію стискається в k разів і стягується в x*.",
)
class ContractionCloud(BaseScene):
    def construct(self) -> None:
        plane = NumberPlane(
            x_range=(-5, 5), y_range=(-3.2, 3.2),
            background_line_style={"stroke_color": self.faint, "stroke_opacity": 0.25},
            axis_config={"stroke_color": self.faint},
        )  # fmt: skip
        title = MathTex(
            r"d\big(f(x),f(y)\big)\le k\,d(x,y),\quad k=" + f"{K}",
            tex_template=TEX, color=self.ink,
        ).to_edge(UP)  # fmt: skip
        self.play(Create(plane), Write(title), run_time=1.5)

        pts = self.rng.uniform([-4.5, -2.8], [4.5, 2.8], size=(90, 2))
        cloud = VGroup(*(Dot(plane.c2p(*p), radius=0.05, color=self.palette[0]) for p in pts))
        self.play(FadeIn(cloud))

        for n in range(1, 9):
            pts = np.array([f(p) for p in pts])
            label = MathTex(f"n={n}", tex_template=TEX, color=self.ink).to_edge(DOWN)
            moved = VGroup(*(Dot(plane.c2p(*p), radius=0.05, color=self.palette[0]) for p in pts))
            self.play(Transform(cloud, moved), FadeIn(label), run_time=0.8)
            self.remove(label)

        star = Dot(plane.c2p(*X_STAR), radius=0.09, color=self.palette[1])
        star_label = MathTex("x^*", tex_template=TEX, color=self.palette[1]).next_to(star, UP)
        shrink = K**8  # у скільки разів зменшився діаметр хмари за 8 кроків
        note = MathTex(
            r"\operatorname{diam}\ \text{shrinks by}\ k^{8}\approx" + f"{shrink:.3f}",
            tex_template=TEX,
            color=self.ink,
        ).to_edge(DOWN)
        self.play(FadeIn(star), Write(star_label), Write(note))
        self.wait(1.5)
