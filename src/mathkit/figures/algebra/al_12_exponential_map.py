"""Вінберг, гл. 12 §2 — однопараметричні підгрупи на гіперболоїді, границя степенів,
астероїд, що роздувається, місячна матриця рейтингів, середнє тензорів, лопаті у відео."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import exponential_map as X
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.12.02"
GREY = "#bbbbbb"
PALE_BLUE, PALE_RUST = "#8fb3d6", "#dc9a78"
TAU = 2 * np.pi


def _stage(size=(5.6, 4.4), zoom=1.5, box=(1, 1, 1)):
    fig = plt.figure(figsize=size)
    ax = fig.add_axes((-0.12, -0.12, 1.24, 1.24), projection="3d", computed_zorder=False)
    ax.set_axis_off()
    ax.set_box_aspect(box, zoom=zoom)
    return fig, ax


def _ball(m=24, n=14):
    u, v = np.meshgrid(np.linspace(0, TAU, m), np.linspace(0, np.pi, n))
    return np.stack([np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)])


@figure(
    f"{NODE}-surface",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Зріз групи $SL_2(\\mathbb R)$ — гіперболоїд. Золота точка — одиниця, криві — підгрупи $\\exp tA$: зелена замикається, фіолетова й чорна йдуть у нескінченність. Іржавий клапоть за чорною точкою $-E$ експонента не накриває зовсім.",
)
def surface(rng):
    fig, ax = _stage((5.4, 4.4), 1.08)
    u, w = np.meshgrid(np.linspace(-1.25, 1.25, 25), np.linspace(-1, 1, 33))
    edge = np.arccos(-1 / np.cosh(u))
    covered = w * edge
    missed = np.pi + w * (np.pi - edge)
    for angle, tone in ((covered, BLUE), (missed, RUST)):
        ax.plot_surface(
            np.cosh(u) * np.cos(angle),
            np.cosh(u) * np.sin(angle),
            np.sinh(u),
            color=tone,
            alpha=0.4,
            shade=False,
            edgecolor=tone,
            lw=0.2,
            zorder=1,
        )
    curves = (
        (0.0, 1.0, np.pi, GREEN),
        (0.45, 1.0, np.pi / np.sqrt(1 - 0.45**2), GREEN),
        (1.0, 0.0, 1.25, PURPLE),
        (1.0, 0.5, 1.2, PURPLE),
        (1.0, 1.0, 1.6, INK),
    )
    for q, s, end, tone in curves:
        p, rise, side = X.subgroup_curve(q, s, np.linspace(-end, end, 90)).T
        ax.plot(p, side, rise, color=tone, lw=2.4, zorder=3)
    ax.plot([1], [0], [0], "o", color=GOLD, mec=INK, ms=9, zorder=5)
    ax.plot([-1], [0], [0], "o", color=INK, ms=7, zorder=5)
    ax.set(xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), zlim=(-1.7, 1.7))

    def draw(k):
        ax.view_init(24, -40 + 360 * k / 96)
        return []

    return FuncAnimation(fig, draw, frames=96)


@figure(
    f"{NODE}-limit",
    node=NODE,
    caption="Група обертань площини: замість повороту робимо $n$ прямих кроків по дотичній, кожен на $\\pi/n$. Ламана виходить назовні, але при великих $n$ притискається до кола й приходить у $-1=e^{i\\pi}$.",
)
def limit(rng):
    fig, ax = plt.subplots(figsize=(5.6, 4.2), layout="constrained")
    t = np.linspace(0, TAU, 300)
    ax.plot(np.cos(t), np.sin(t), color=GREY, lw=1.6)
    for n, tone in ((3, RUST), (6, GOLD), (15, GREEN), (60, BLUE)):
        z = (1 + 1j * np.pi / n) ** np.arange(n + 1)
        ax.plot(z.real, z.imag, "o-", color=tone, ms=4 if n < 60 else 0, lw=1.8, label=f"$n={n}$")
    ax.plot([1, -1], [0, 0], "o", color=INK, ms=7, zorder=5)
    ax.set(aspect="equal", xlim=(-3.4, 1.7), ylim=(-1.2, 2.6), xticks=[-1, 0, 1], yticks=[])
    ax.legend(frameon=False, loc="lower left")
    return fig


@figure(
    f"{NODE}-asteroid",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Той самий астероїд у двох іграх, усе прискорено втричі. Ліворуч кадр множить орієнтацію на $E+hX$: за пів хвилини камінь розпливається в млинець. Праворуч — на $\\exp hX$, і форма не змінюється.",
)
def asteroid(rng):
    fig = plt.figure(figsize=(7.2, 3.7))
    d = _ball(26, 16)
    bump = 1 + 0.13 * np.sin(3 * d[0] + 1) * np.cos(2 * d[1]) + 0.12 * np.sin(4 * d[2] + 2 * d[0])
    rock = d * bump * np.array([1.05, 0.85, 0.8])[:, None, None]
    stages = []
    for x in (0.0, 0.5):
        ax = fig.add_axes((x - 0.06, -0.2, 0.62, 1.4), projection="3d", computed_zorder=False)
        ax.set_axis_off()
        ax.set_box_aspect((1, 1, 1), zoom=1.5)
        ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-2, 2))
        ax.view_init(24, -60)
        stages.append(ax)
    skins = []
    step, rate = 1 / 60, 2.0

    def draw(k):
        while skins:
            skins.pop().remove()
        n = 12 * k
        grown = np.linalg.matrix_power(np.eye(3) + step * X.skew([0, 0, rate]), n)
        true = X.turn([0, 0, rate * step * n])
        for ax, g, tone in zip(stages, (grown, true), (PALE_RUST, PALE_BLUE), strict=True):
            skins.append(
                ax.plot_surface(
                    *np.einsum("ij,j...->i...", g, rock),
                    color=tone,
                    lw=0.25,
                    edgecolor=INK,
                    zorder=2,
                )
            )
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-rating",
    node=NODE,
    caption="Який місячний темп прямого переходу «надійний — банкрут» відповідає річному відсотку в таблиці. Якщо в таблиці менше ніж $0{,}81\\%$, темп від'ємний: такої таблиці не може дати жоден процес зі сталими темпами.",
)
def rating(rng):
    share = np.linspace(0, 0.016, 40)
    rate = np.array(
        [X.generator([[0.9, 0.1 - a, a], [0.05, 0.8, 0.15], [0, 0, 1]])[0, 2] for a in share]
    )
    fig, ax = plt.subplots(figsize=(5.8, 3.2), layout="constrained")
    ax.axhline(0, color=INK, lw=1)
    x, y = 100 * share, 100 * rate / 12
    ax.fill_between(x, y, 0, where=y <= 0.002, color=RUST, alpha=0.3, lw=0)
    ax.fill_between(x, y, 0, where=y >= -0.002, color=GREEN, alpha=0.3, lw=0)
    ax.plot(x, y, color=INK, lw=2)
    ax.plot([0], [y[0]], "o", color=RUST, ms=9)
    ax.plot([0.813], [0], "o", color=INK, ms=7)
    ax.set(
        xlabel="записано за рік, %",
        ylabel="темп, % на місяць",
        xlim=(-0.05, 1.6),
        xticks=[0, 0.5, 0.81, 1.5],
        yticks=[-0.05, 0, 0.05],
    )
    return fig


@figure(
    f"{NODE}-tensors",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Перехід від одного напрямку волокон до іншого. Угорі середнє рахують поелементно: посередині еліпсоїд помітно роздувся. Унизу — через логарифм: об'єм сталий увесь час.",
)
def tensors(rng):
    fig = plt.figure(figsize=(8.0, 3.2))
    ax = fig.add_axes((-0.3, -0.8, 1.6, 2.6), projection="3d", computed_zorder=False)
    ax.set_axis_off()
    ax.set_box_aspect((5.2, 2.2, 2.4), zoom=0.92)
    a, b = np.diag([10.0, 1, 1]), np.diag([1.0, 1, 10])
    ball = _ball(20, 13)
    shapes = []
    for i, t in enumerate(np.linspace(0, 1, 5)):
        for z, m, tone in (
            (1.15, (1 - t) * a + t * b, PALE_RUST),
            (-1.15, X.log_mean(a, b, t), PALE_BLUE),
        ):
            values, basis = np.linalg.eigh(m)
            root = basis @ np.diag(0.31 * np.sqrt(values)) @ basis.T
            shapes.append(
                (np.array([2.25 * (i - 2), 0, z]), np.einsum("ij,j...->i...", root, ball), tone)
            )
    ax.set(xlim=(-5.2, 5.2), ylim=(-2.2, 2.2), zlim=(-2.4, 2.4))
    ax.view_init(12, -90)
    skins = []

    def draw(k):
        while skins:
            skins.pop().remove()
        g = X.turn([0, 0, np.pi * k / 60])
        for centre, body, tone in shapes:
            skins.append(
                ax.plot_surface(
                    *(np.einsum("ij,j...->i...", g, body) + centre[:, None, None]),
                    color=tone,
                    lw=0,
                    zorder=2,
                )
            )
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-blades",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Ліворуч — що робить гвинт за один кадр: кожна лопать (іржава стрілка) стає майже на місце сусідньої. Праворуч — відео. Оберти ростуть від $280$ до $320$ за хвилину, а на екрані гвинт крутиться назад, завмирає й рушає вперед.",
)
def blades(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.0, 3.7), layout="constrained")
    speeds = np.linspace(280, 320, 100)
    angles = TAU * np.concatenate([[0], np.cumsum(speeds / 60 / 25)])
    for ax in (left, right):
        ax.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), aspect="equal")
        ax.set_axis_off()
    title = left.set_title("")
    right.set_title("у відео")
    parts = []

    def rotor(ax, start, tone, alpha):
        for j in range(5):
            c, s = np.cos(start + j * TAU / 5), np.sin(start + j * TAU / 5)
            shape = np.array([(0.08, -0.03), (0.98, -0.07), (0.98, 0.05), (0.08, 0.03)]) @ np.array(
                [[c, s], [-s, c]]
            )
            parts.extend(ax.fill(*shape.T, color=tone, alpha=alpha, lw=0))
        parts.extend(ax.plot([0], [0], "o", color=INK, ms=10))

    def draw(k):
        while parts:
            parts.pop().remove()
        rotor(left, angles[k], GREY, 0.8)
        rotor(left, angles[k + 1], BLUE, 0.85)
        sweep = np.linspace(angles[k], angles[k + 1], 30)
        parts.append(
            left.annotate(
                "",
                (0.75 * np.cos(sweep[-1]), 0.75 * np.sin(sweep[-1])),
                (0.75 * np.cos(sweep[-4]), 0.75 * np.sin(sweep[-4])),
                arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2.2},
            )
        )
        parts.extend(left.plot(0.75 * np.cos(sweep), 0.75 * np.sin(sweep), color=RUST, lw=2.2))
        rotor(right, angles[k], BLUE, 0.95)
        title.set_text(f"{speeds[k]:.0f} обертів за хвилину")
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-neutrino",
    node=NODE,
    caption="Частка мюонних нейтрино, що лишилися собою, залежно від шляху (енергія близько $1$ ГеВ, розкид $20\\%$; шкала логарифмічна). Ті, що народилися над головою, не встигли змінитися. Ті, що пройшли крізь усю Землю, зникли наполовину.",
)
def neutrino(rng):
    way = np.geomspace(8, 14000, 700)
    energy = np.linspace(0.8, 1.2, 201)
    share = np.array([X.survival(w / energy).mean() for w in way])
    fig, ax = plt.subplots(figsize=(6.6, 3.2), layout="constrained")
    ax.semilogx(way, X.survival(way), color=GREY, lw=0.8)
    ax.semilogx(way, share, color=BLUE, lw=2.4)
    for w, name, dy in ((15, "згори", -0.13), (12800, "знизу", 0.1)):
        y = X.survival(w / energy).mean()
        ax.plot([w], [y], "o", color=RUST, ms=9, zorder=5)
        ax.text(w * (1.0 if w < 100 else 0.62), y + dy, name, color=RUST, ha="center", va="center")
    ax.set(
        xlabel="шлях, км", ylabel="лишилося", xlim=(8, 16000), ylim=(0, 1.05), yticks=[0, 0.5, 1]
    )
    return fig
