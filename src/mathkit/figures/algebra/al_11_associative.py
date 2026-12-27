"""§11.3 Вінберга (с. 496–504) — слідова форма, нільпотентність, щілина Дірака, блоки алгебри,
захищений кубіт, рівноваги двох осциляторів, подвоєння."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap

from mathkit.core import associative as A
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.11.03"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi
SIGNS = LinearSegmentedColormap.from_list("signs", [BLUE, PAPER, RUST])
AMOUNT = LinearSegmentedColormap.from_list("amount", [PAPER, BLUE])


def _grid(ax, n):
    ax.set_xticks(np.arange(-0.5, n), minor=True)
    ax.set_yticks(np.arange(-0.5, n), minor=True)
    ax.grid(which="minor", color=GREY, lw=0.6)
    ax.tick_params(which="both", length=0, labelbottom=False, labelleft=False)


@figure(
    f"{NODE}-passport",
    node=NODE,
    caption="Матриця слідової форми чотирьох дійсних алгебр розмірності 4: іржаве — плюс, синє — мінус, порожнє — нуль. Зліва направо: чотири копії поля, матриці 2×2, кватерніони, зовнішня алгебра площини. Перші три напівпрості, і знаки їх розрізняють. В останньої три порожні рядки: це її радикал.",
)
def passport(rng):
    fig, axes = plt.subplots(1, 4, figsize=(8.6, 2.3), layout="constrained")
    for ax, basis in zip(axes, A.examples().values(), strict=True):
        form = A.trace_form(A.left_regular(basis))
        ax.imshow(np.sign(np.round(form, 6)), cmap=SIGNS, vmin=-1.2, vmax=1.2)
        _grid(ax, 4)
    return fig


@figure(
    f"{NODE}-stairs",
    node=NODE,
    caption="Добутки двох, трьох, чотирьох і п'яти випадкових нижніх трикутних матриць із нулями на діагоналі. Кожен множник зсуває сходинку ще на один крок від діагоналі. Для матриць 6×6 добуток шести таких уже нуль, хоч би якими вони були.",
)
def stairs(rng):
    fig, axes = plt.subplots(1, 5, figsize=(8.8, 1.95), layout="constrained")
    product = np.eye(6)
    for ax in axes:
        product = product @ np.tril(rng.uniform(0.3, 1, (6, 6)), -1)
        ax.imshow(
            np.where(product > 1e-12, 0.35 + 0.65 * product / max(product.max(), 1e-9), 0),
            cmap=AMOUNT,
            vmin=0,
            vmax=1.3,
        )
        _grid(ax, 6)
    return fig


@figure(
    f"{NODE}-mass",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Власні значення гамільтоніана Дірака над площиною імпульсів. Маса спершу нульова: два конуси торкаються. З масою відкривається щілина. Кожна поверхня двократна: разом чотири стани — два напрямки спіну й два знаки енергії.",
)
def mass(rng):
    fig = plt.figure(figsize=(4.8, 4.4))
    ax = fig.add_axes((-0.12, -0.12, 1.24, 1.24), projection="3d", computed_zorder=False)
    r, t = np.meshgrid(np.linspace(0, 1.4, 15), np.linspace(0, TAU, 41))
    x, y = r * np.cos(t), r * np.sin(t)

    def draw(k):
        for old in list(ax.collections):
            old.remove()
        m = 0.8 * (0.5 - 0.5 * np.cos(TAU * k / 120))
        h = np.sqrt(r**2 + m**2)
        for z, colour in ((-h, BLUE), (h, RUST)):
            ax.plot_surface(
                x,
                y,
                z,
                color=colour,
                alpha=0.5,
                shade=False,
                linewidth=0.3,
                edgecolor="white",
                rasterized=True,
            )
        ax.view_init(12, -60 + 3 * k)
        return []

    ax.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), zlim=(-1.6, 1.6))
    ax.set_box_aspect((1, 1, 1.05), zoom=0.92)
    ax.set_axis_off()
    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-blocks",
    node=NODE,
    caption="Один і той самий випадковий елемент алгебри, породженої спільним шумом на трьох спінах. Ліворуч — у звичайному базисі. Праворуч — у пристосованому: блок 4×4 і два однакові блоки 2×2. Те, котрий із двох однакових блоків зайнято, шум змінити не може.",
)
def blocks(rng):
    fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.1), layout="constrained")
    j = A.total_spin(3)
    c = rng.normal(size=(3, 3))
    m = (
        0.6 * np.tensordot(c[0], j, 1)
        + np.tensordot(c[1], j, 1) @ np.tensordot(c[2], j, 1)
        + 0.8 * np.eye(8)
    )
    b = A.sheltered_basis()[:, [0, 1, 2, 3, 4, 6, 5, 7]]
    for ax, v in zip(axes, (m, b.conj().T @ m @ b), strict=True):
        ax.imshow(np.sqrt(np.abs(np.round(v, 9))), cmap=AMOUNT, vmin=0)
        _grid(ax, 8)
    return fig


def _sphere(ax, colour):
    t = np.linspace(0, TAU, 80)
    zero = np.zeros_like(t)
    for c in (
        (np.cos(t), np.sin(t), zero),
        (np.cos(t), zero, np.sin(t)),
        (zero, np.cos(t), np.sin(t)),
    ):
        ax.plot(*c, color=GREY, lw=0.9)
    (trail,) = ax.plot([], [], [], color=colour, lw=1.2, alpha=0.6)
    (arrow,) = ax.plot([], [], [], color=colour, lw=4)
    (tip,) = ax.plot([], [], [], "o", color=colour, ms=10)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=1.25)
    ax.set_axis_off()
    return trail, arrow, tip


@figure(
    f"{NODE}-shelter",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Випадкове поле, однакове для всіх спінів. Ліворуч: стан окремого спіну блукає по сфері. Праворуч: той самий стан, записаний у три спіни так, щоб шум його не бачив. Кожен зі спінів крутиться так само, а записане не рухається.",
)
def shelter(rng):
    fig = plt.figure(figsize=(7.4, 3.8))
    views = [fig.add_axes((x, -0.12, 0.52, 1.24), projection="3d") for x in (-0.02, 0.5)]
    parts = [_sphere(ax, c) for ax, c in zip(views, (BLUE, RUST), strict=True)]
    state = np.array([np.cos(0.45), np.sin(0.45) * np.exp(0.6j)])
    u, field, spots = np.eye(2, dtype=complex), np.zeros(3), []
    for _ in range(170):
        field = 0.95 * field + 0.022 * rng.normal(size=3)
        n = np.linalg.norm(field) + 1e-12
        turn = np.cos(n) * np.eye(2) - 1j * np.sin(n) * np.tensordot(field / n, A.PAULI, 1)
        u = turn @ u
        bare = u @ state
        kept = A.collective(u, 3) @ A.encode(state)
        spots.append((A.bloch(np.outer(bare, bare.conj())), A.bloch(A.logical(kept))))
    spots = np.array(spots)

    def draw(k):
        for i, (ax, (trail, arrow, tip)) in enumerate(zip(views, parts, strict=True)):
            ax.view_init(18, -55 + 20 * np.sin(TAU * k / 170))
            p = spots[: k + 1, i]
            trail.set_data_3d(*p[-60:].T)
            arrow.set_data_3d(*np.array([np.zeros(3), p[-1]]).T)
            tip.set_data_3d(*p[-1:].T)
        return []

    return FuncAnimation(fig, draw, frames=170)


@figure(
    f"{NODE}-equilibria",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Енергія двох зв'язаних перемикачів: темне — низька. Зв'язок поступово сильнішає. Рівноваг (іржаві — стійкі, білі — ні) спершу дев'ять, далі п'ять і нарешті три: лишаються тільки спільні рішення. Стовпчики — власні числа слідової форми: синіх стільки, скільки пар рівноваг зникло.",
)
def equilibria(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(7.6, 3.7), layout="constrained", width_ratios=(1.1, 1)
    )
    x, y = np.meshgrid(np.linspace(-1.5, 1.5, 160), np.linspace(-1.5, 1.5, 160))
    image = left.imshow(
        x, extent=(-1.5, 1.5, -1.5, 1.5), origin="lower", cmap="cividis", vmin=-0.55, vmax=0.6
    )
    (stable,) = left.plot([], [], "o", color=RUST, mec=INK, ms=11)
    (loose,) = left.plot([], [], "o", color="white", mec=INK, ms=8)
    left.set_axis_off()
    bars = right.bar(range(9), np.zeros(9))
    right.axhline(0, color=INK, lw=1)
    right.set(ylim=(-1.05, 1.05), xticks=[], yticks=[], ylabel="знак і величина")

    def draw(k):
        c = 0.02 + 0.64 * (0.5 - 0.5 * np.cos(TAU * k / 140))
        image.set_data((x**4 + y**4) / 4 - (x**2 + y**2) / 2 + c / 2 * (x - y) ** 2)
        p = A.equilibria(c)
        p = p[np.abs(p.imag).max(1) < 1e-6].real
        h = np.array([[3 * p[:, 0] ** 2 - 1 + c, 3 * p[:, 1] ** 2 - 1 + c]])[0]
        ok = (h[0] + h[1] > 0) & (h[0] * h[1] > c * c)
        stable.set_data(*p[ok].T)
        loose.set_data(*p[~ok].T)
        w = np.sort(np.linalg.eigvalsh(A.well_form(c)))[::-1]
        for bar, v in zip(bars, w, strict=True):
            bar.set_height(np.sign(v) * np.log1p(40 * abs(v)) / np.log1p(40 * 20))
            bar.set_color(RUST if v > 0 else BLUE)
        return []

    return FuncAnimation(fig, draw, frames=140)


@figure(
    f"{NODE}-doubling",
    node=NODE,
    caption="Обчислення всіх 16 кроків пам'яті одразу. Кожен наступний множник подвоює кількість врахованих попередніх кроків: 2, 4, 8, 16. Після чотирьох множників заповнено весь трикутник, тобто кожен вихід уже знає всі свої входи.",
)
def doubling(rng):
    fig, axes = plt.subplots(1, 4, figsize=(8.6, 2.3), layout="constrained")
    n = A.recurrence(np.array([[0.9]]), 16)
    total, power = np.eye(16), n
    for ax in axes:
        total = total + power @ total
        power = power @ power
        ax.imshow(total, cmap=AMOUNT, vmin=0, vmax=1.3)
        _grid(ax, 16)
    return fig
