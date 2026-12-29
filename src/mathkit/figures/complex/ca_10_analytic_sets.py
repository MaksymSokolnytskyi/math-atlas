"""Шабат, ч. 2, §14 — аналітичні множини: парасолька Вітні, чотири гілки, складка газу, рівні енергії, випадкові ознаки, звірка."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import analytic_sets as A
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.10.14"
GREY = "#bbbbbb"


def turning(size, limits, zoom, elev=22, base=0, box=None):
    fig = plt.figure(figsize=size)
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    ax.set(xlim=limits[0], ylim=limits[1], zlim=limits[2])
    ax.set_box_aspect(box or [b - a for a, b in limits], zoom=zoom)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=elev, azim=base + 3.6 * n)
        return []

    return fig, ax, draw


@figure(
    f"{NODE}-umbrella",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дійсна частина множини $z_1^2=z_2^2z_3$ — парасолька Вітні. Вздовж верхньої осі (іржава) перетинаються два листи, унизу лишається сама вісь — ручка. У вершині листи сходяться так, що один переходить в інший: множина там незвідна, хоча вище — звідна.",
)
def umbrella(rng):
    fig, ax, draw = turning((4.6, 4.4), ((-1.1, 1.1), (-1.1, 1.1), (-0.9, 1.2)), 1.08, 20, 20)
    u, v = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1.05, 1.05, 41))
    for part, color in ((v >= 0, BLUE), (v <= 0, GREEN)):
        hide = np.where(part, 1.0, np.nan)
        ax.plot_surface(
            u * v * hide,
            u,
            v**2,
            color=color,
            alpha=0.45,
            linewidth=0.25,
            edgecolor="#33333355",
            rstride=2,
            cstride=2,
        )
    ax.plot([0, 0], [0, 0], [0, 1.1], color=RUST, lw=3.2)
    ax.plot([0, 0], [0, 0], [-0.85, 0], color=INK, lw=3.2)
    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-branches",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Обернення відображення (8) при $w_2=1$. Ліворуч точка $w_1$ обходить $i$ — одну з двох точок дискримінантної множини $w_1=\\pm iw_2$. Праворуч чотири значення $z_2$: після обходу вони повертаються на ті самі місця, але переставлені парами.",
)
def branches(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.8), layout="constrained")
    frames = 90
    w1 = 1j + 0.75 * np.exp(1j * (np.linspace(0, 2 * np.pi, frames) - np.pi / 2))
    roots = A.follow([(w, 1) for w in w1])[:, :, 1]
    axes[0].plot(w1.real, w1.imag, color=GREY, lw=1.2)
    axes[0].plot([0, 0], [1, -1], "x", color=RUST, ms=11, mew=3)
    axes[0].set(xlim=(-1.9, 1.9), ylim=(-1.6, 2.2), title="$w_1$")
    axes[1].set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), title="$z_2$")
    for ax in axes:
        ax.set(aspect="equal", xticks=[], yticks=[])
    (dot,) = axes[0].plot([], [], "o", color=INK, ms=9)
    colors = (BLUE, GREEN, PURPLE, GOLD)
    axes[1].scatter(
        roots[0].real, roots[0].imag, s=170, facecolors="none", edgecolors=colors, linewidths=1.5
    )
    trails = [axes[1].plot([], [], color=c, lw=2)[0] for c in colors]
    heads = [axes[1].plot([], [], "o", color=c, ms=9)[0] for c in colors]

    def draw(n):
        n = min(n, frames - 1)
        dot.set_data([w1[n].real], [w1[n].imag])
        for k in range(4):
            trails[k].set_data(roots[: n + 1, k].real, roots[: n + 1, k].imag)
            heads[k].set_data([roots[n, k].real], [roots[n, k].imag])
        return []

    return FuncAnimation(fig, draw, frames=frames + 15)


@figure(
    f"{NODE}-gas",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рівняння ван дер Ваальса як поверхня: температура й тиск — унизу, об'єм — угору. Під складкою кожній парі $(T,P)$ відповідають три об'єми. Краї складки (іржаві) — дискримінантна множина; їхня тінь на площині сходиться у вістря — критичну точку.",
)
def gas(rng):
    fig, ax, draw = turning(
        (4.8, 4.4), ((0.8, 1.15), (0.1, 1.9), (-1.6, 1.5)), 1.1, 20, 0, (1, 1, 1.15)
    )
    s, t = np.meshgrid(np.linspace(np.log(0.5), np.log(4), 160), np.linspace(0.82, 1.14, 61))
    p = A.pressure(np.exp(s), t)
    p[(p < 0.12) | (p > 1.9)] = np.nan
    ax.plot_surface(
        t, p, s, color=BLUE, alpha=0.4, linewidth=0.2, edgecolor="#2f5d8a66", rstride=3, cstride=3
    )
    v = np.exp(np.linspace(np.log(0.7), np.log(2.4), 200))
    temperature, stress = A.fold(v)
    keep = (temperature > 0.82) & (stress > 0.12)
    ax.plot(temperature[keep], stress[keep], np.log(v[keep]), color=RUST, lw=3)
    ax.plot(temperature[keep], stress[keep], np.full(keep.sum(), -1.6), color=RUST, lw=1.8)
    ax.plot([1, 1], [1, 1], [-1.6, 0], color=INK, lw=1, ls="--")
    for a, b in (
        ((0.82, 1.14), (0.12, 0.12)),
        ((0.82, 1.14), (1.9, 1.9)),
        ((0.82, 0.82), (0.12, 1.9)),
        ((1.14, 1.14), (0.12, 1.9)),
    ):
        ax.plot(a, b, [-1.6, -1.6], color=GREY, lw=1)
    ax.text(1.16, 1, -1.65, "$T$", color=INK)
    ax.text(0.98, 1.98, -1.65, "$P$", color=INK)
    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-levels",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Два рівні енергії над площиною параметрів — подвійний конус, рівні збігаються лише в одній точці. Точка обходить вершину; стрілка внизу показує стан верхнього рівня. Після повного кола стрілка дивиться в *протилежний* бік.",
)
def levels(rng):
    fig = plt.figure(figsize=(4.6, 4.8))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    r, a = np.meshgrid(np.linspace(0, 1.15, 12), np.linspace(0, 2 * np.pi, 49))
    x, y = r * np.cos(a), r * np.sin(a)
    for sheet, color in zip(A.levels(x, y), (GREEN, BLUE), strict=True):
        ax.plot_surface(x, y, sheet, color=color, alpha=0.33, linewidth=0.2, edgecolor="#33333333")
    frames = 90
    t = np.linspace(0, 2 * np.pi, frames)
    state = A.carry(t)
    floor = -1.9
    ax.plot(np.cos(t), np.sin(t), np.ones(frames), color=INK, lw=1)
    ax.plot(np.cos(t), np.sin(t), np.full(frames, floor), color=GREY, lw=1)
    (dot,) = ax.plot([], [], [], "o", color=RUST, ms=9)
    (arrow,) = ax.plot([], [], [], color=RUST, lw=3)
    (tip,) = ax.plot([], [], [], "o", color=RUST, ms=6)
    ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.9, 1.2))
    ax.set_box_aspect((2.4, 2.4, 3.1), zoom=1.12)
    ax.set_axis_off()
    ax.view_init(elev=24, azim=-60)
    for n in range(0, frames - 1, 11):
        c, s = np.cos(t[n]), np.sin(t[n])
        ax.plot(
            [c, c + 0.33 * state[n, 0]],
            [s, s + 0.33 * state[n, 1]],
            [floor, floor],
            color=GOLD,
            lw=1.6,
        )

    def draw(n):
        n = min(n, frames - 1)
        c, s = np.cos(t[n]), np.sin(t[n])
        dot.set_data_3d([c], [s], [1])
        end = (c + 0.45 * state[n, 0], s + 0.45 * state[n, 1])
        arrow.set_data_3d([c, end[0]], [s, end[1]], [floor, floor])
        tip.set_data_3d([end[0]], [end[1]], [floor])
        return []

    return FuncAnimation(fig, draw, frames=frames + 15)


@figure(
    f"{NODE}-features",
    node=NODE,
    caption="Мережа з випадковим прихованим шаром на $8$ точках. Ліворуч: найменше сингулярне число матриці $8\\times8$; для $\\tanh$ воно ніколи не нуль, для ReLU матриця вироджена в трьох випадках із чотирьох (стовпчик ліворуч). Праворуч: з шириною вихідні ваги, що дають точну відповідь, стають малими.",
)
def features(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.4), layout="constrained")
    points = np.random.default_rng(0).normal(size=(8, 2))
    bins = np.linspace(-7, 0.5, 46)
    for act, color, name in ((np.tanh, BLUE, "tanh"), (A.relu, RUST, "ReLU")):
        low = [
            np.linalg.svd(A.features(points, 8, act, rng), compute_uv=False)[-1]
            for _ in range(2500)
        ]
        axes[0].hist(
            np.clip(np.log10(np.maximum(low, 1e-300)), -6.95, None),
            bins=bins,
            color=color,
            alpha=0.6,
            label=name,
        )
    axes[0].set(xlabel="$\\log_{10}\\sigma_{\\min}$", ylabel="випадків із 2500", yscale="log")
    axes[0].legend(frameon=False)
    labels = np.sign(points[:, 0] * points[:, 1])
    widths = np.array([8, 10, 13, 18, 26, 40, 70, 130, 260, 600])
    norms = [
        [
            np.linalg.norm(np.linalg.pinv(A.features(points, m, np.tanh, rng)) @ labels)
            for _ in range(120)
        ]
        for m in widths
    ]
    low, mid, high = np.percentile(norms, [10, 50, 90], axis=1)
    axes[1].fill_between(widths, low, high, color=BLUE, alpha=0.2, lw=0)
    axes[1].plot(widths, mid, color=BLUE)
    axes[1].set(xscale="log", yscale="log", xlabel="ширина шару", ylabel="норма вихідних ваг")
    return fig


@figure(
    f"{NODE}-reconcile",
    node=NODE,
    caption="Дві репліки по кілька десятків ключів (дві верхні смужки). Крива — $\\log|\\chi_A/\\chi_B|$: спільні ключі скоротилися, і видно лише чотири розбіжності — провали там, де ключ є тільки в $A$, піки там, де тільки в $B$.",
)
def reconcile(rng):
    fig, axes = plt.subplots(
        2, 1, figsize=(8.4, 3.6), layout="constrained", height_ratios=(1, 3), sharex=True
    )
    keys = np.sort(rng.uniform(0, 100, 46))
    only_a, only_b = keys[[9, 30]], keys[[18, 38]]
    a, b = np.setdiff1d(keys, only_b), np.setdiff1d(keys, only_a)
    for y, some, odd, color in ((1, a, only_a, BLUE), (0, b, only_b, RUST)):
        axes[0].vlines(some, y + 0.1, y + 0.9, color=GREY, lw=1.5)
        axes[0].vlines(odd, y + 0.1, y + 0.9, color=color, lw=3)
    axes[0].set(yticks=[0.5, 1.5], yticklabels=["$B$", "$A$"], ylim=(0, 2))
    axes[0].spines[["left", "bottom"]].set_visible(False)
    axes[0].tick_params(length=0)
    x = np.linspace(0, 100, 6001) + 1e-4
    ratio = np.log(np.abs(x[:, None] - only_a)).sum(axis=1) - np.log(
        np.abs(x[:, None] - only_b)
    ).sum(axis=1)
    axes[1].plot(x, ratio, color=INK, lw=1.4)
    for some, color in ((only_a, BLUE), (only_b, RUST)):
        for k in some:
            axes[1].axvline(k, color=color, lw=1, ls="--")
    axes[1].set(xlabel="ключ", xlim=(0, 100), yticks=[])
    return fig
