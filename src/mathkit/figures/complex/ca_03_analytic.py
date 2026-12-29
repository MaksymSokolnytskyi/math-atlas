"""Шабат, ч. 1, §8 — аналітичні функції: вітки кореня й логарифма, перестановки при обході, коса, значення степеня;
радарний знімок, критична точка, щілина, платформа на трьох ногах."""

from __future__ import annotations

import colorsys
from itertools import pairwise

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import hsv_to_rgb
from matplotlib.patches import Polygon

from mathkit.core import multivalued as M
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.03.08"
GREY = "#bbbbbb"
PALE = "#e6e1d3"
FOUR = (BLUE, RUST, GREEN, PURPLE)


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _ease(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


@figure(
    f"{NODE}-turns",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Точка $z$ обходить нуль. Одне значення $\\sqrt[3]{z}$ проходить лише третину кола, і після трьох обертів усе повертається. Логарифм щоразу піднімається на $2\\pi i$ і не повертається ніколи.",
)
def turns(rng):
    fig, axes = plt.subplots(
        1, 3, figsize=(9.4, 3.7), layout="constrained", width_ratios=(1, 1, 0.8)
    )
    a, b, c = axes
    s = np.linspace(0, 2 * np.pi, 200)
    for ax in (a, b):
        ax.plot(np.cos(s), np.sin(s), color=GREY, lw=1)
        ax.plot([0], [0], "x" if ax is a else ".", color=INK, ms=8, mew=2)
        _bare(ax, (-1.35, 1.35), (-1.35, 1.35))
    a.set_title("$z$")
    b.set_title("$\\sqrt[3]{z}$")
    c.set_title("$\\operatorname{Ln}z$")
    start = 0.5
    for k in range(3):
        w = np.exp(1j * (start + 2 * np.pi * k) / 3)
        b.plot([w.real], [w.imag], "o", color="white", mec=INK, ms=10)
    for k in range(4):
        c.plot([0], [start + 2 * np.pi * k], "o", color="white", mec=INK, ms=10)
        c.text(0.25, start + 2 * np.pi * k, f"$k={k}$", va="center")
    c.set(xlim=(-0.8, 1.2), ylim=(-1, 21.5))
    c.set_axis_off()
    dots = [ax.plot([], [], "o", color=RUST, ms=8, mec=INK, zorder=5)[0] for ax in axes]
    lines = [ax.plot([], [], color=BLUE, lw=2.6)[0] for ax in axes]

    def draw(k):
        end = start + 6 * np.pi * (k / 126 if k < 126 else 1)
        p = np.linspace(start, end, 300)
        for line, dot, w in zip(
            lines, dots, (np.exp(1j * p), np.exp(1j * p / 3), 1j * p), strict=True
        ):
            line.set_data(w.real, w.imag)
            dot.set_data([w[-1].real], [w[-1].imag])
        return []

    return FuncAnimation(fig, draw, frames=138)


LOOPS = (("навколо $0$", 0.0, 0.5), ("навколо $1$", 1.0, 0.5), ("навколо $0$ і $1$", 0.0, 2.0))


@figure(
    f"{NODE}-nested",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чотири значення $\\sqrt{1+\\sqrt z}$ і три петлі. Навколо $0$ значення міняються парами. Навколо $1$ міняються лише два, інші два повертаються на місце. Навколо обох точок (тобто навколо $\\infty$) усі чотири йдуть по колу.",
)
def nested(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.2), layout="constrained")
    a.plot([0, 1], [0, 0], "x", color=INK, ms=9, mew=2.4)
    _bare(a, (-2.3, 2.3), (-2.3, 2.3))
    _bare(b, (-1.9, 1.9), (-1.9, 1.9))
    b.set_title("$\\sqrt{1+\\sqrt{z}}$")
    title = a.set_title("")
    path = a.plot([], [], color=INK, lw=1.8)[0]
    dot = a.plot([], [], "o", color=INK, ms=8)[0]
    rows = [M.follow(M.nested_root, M.circle(z, r, 0.3)) for _, z, r in LOOPS]
    trails = [b.plot([], [], color=c, lw=2.4)[0] for c in FOUR]
    heads = [b.plot([], [], "o", color=c, ms=10, mec=INK)[0] for c in FOUR]
    ghosts = [b.plot([], [], "o", mfc="none", mec=c, ms=15, mew=1.6)[0] for c in FOUR]

    def draw(k):
        which, step = min(k // 52, 2), k % 52
        name, centre, r = LOOPS[which]
        m = max(1, round(400 * _ease(step / 42)))
        z = M.circle(centre, r, 0.3)[: m + 1]
        path.set_data(z.real, z.imag)
        dot.set_data([z[-1].real], [z[-1].imag])
        title.set_text(name)
        for i in range(4):
            w = rows[which][: m + 1, i]
            trails[i].set_data(w.real, w.imag)
            heads[i].set_data([w[-1].real], [w[-1].imag])
            ghosts[i].set_data([w[0].real], [w[0].imag])
        return []

    return FuncAnimation(fig, draw, frames=156)


@figure(
    f"{NODE}-braid",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Ті самі три петлі як одна коса: час іде вгору, чотири нитки — чотири значення $\\sqrt{1+\\sqrt z}$. Унизу обхід точки $0$ (дві пари сплетено), посередині обхід точки $1$ (одна пара), угорі обхід обох (усі чотири).",
)
def braid(rng):
    fig = plt.figure(figsize=(5.4, 6.0), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    start = M.follow(M.nested_root, M.circle(0, 0.5, 0.0))[0]
    base, height = start, 0.0
    # з'єднувальні шляхи: усі петлі починаються в точці 1/2
    lead = np.linspace(0.5, 2.0, 80) * np.exp(1j * 0.6 * np.sin(np.linspace(0, np.pi, 80)))
    loops = (
        M.circle(0, 0.5, 0.0),
        M.circle(1, 0.5, np.pi),
        np.concatenate([lead, M.circle(0, 2.0, 0.0), lead[::-1]]),
    )
    for z in loops:
        rows = M.follow(M.nested_root, z)
        order = [int(np.abs(rows[0] - w).argmin()) for w in base]
        rows = rows[:, order]
        t = height + np.linspace(0, 1, len(rows))
        for i in range(4):
            ax.plot(
                rows[:, i].real, rows[:, i].imag, t, color=FOUR[i], lw=4, solid_capstyle="round"
            )
        base, height = rows[-1], height + 1
    for h in range(4):
        s = np.linspace(0, 2 * np.pi, 60)
        ax.plot(1.75 * np.cos(s), 1.75 * np.sin(s), 0 * s + h, color=GREY, lw=0.9)
    ax.set(xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), zlim=(0, 3))
    ax.set_box_aspect((1, 1, 1.45))
    ax.set_axis_off()
    ax.view_init(16, -50)
    return spin(fig, frames=100, sweep=360)


@figure(
    f"{NODE}-power",
    node=NODE,
    caption="Значення $z^a$ в одній точці $z$. Для $a=\\frac35$ їх п'ять. Для ірраціонального показника нескінченно багато, і вони щільно вкривають коло (показано $150$). Для комплексного вони лягають на логарифмічну спіраль.",
)
def power(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 3.4), layout="constrained")
    z = np.exp(0.4j)
    cases = (
        ("$a=3/5$", 0.6, np.arange(5)),
        ("$a=\\sqrt{2}$", np.sqrt(2), np.arange(150)),
        ("$a=0{,}13+0{,}03i$", 0.13 + 0.03j, np.arange(-6, 24)),
    )
    s = np.linspace(0, 2 * np.pi, 200)
    for ax, (name, a, k) in zip(axes, cases, strict=True):
        w = M.power_values(z, a, k)
        if np.iscomplexobj(np.asarray(a)):
            fine = M.power_values(z, a, np.linspace(k[0], k[-1], 1500))
            ax.plot(fine.real, fine.imag, color=GREY, lw=1.2)
            size = 2.4
        else:
            ax.plot(np.cos(s), np.sin(s), color=GREY, lw=1.2)
            size = 1.3
        ax.plot(w.real, w.imag, "o", color=BLUE, ms=5 if len(k) > 40 else 7, mec="white", mew=0.5)
        ax.plot([w[k == 0].real], [w[k == 0].imag], "o", color=RUST, ms=9, mec=INK)
        ax.plot([0], [0], ".", color=INK)
        ax.set_title(name)
        _bare(ax, (-size, size), (-size, size))
    return fig


WAVE = 0.0555


def subsidence(rng, n: int = 96):
    """Модельна просадка до 14 см і зашумлений радарний знімок із плямою лісу."""
    y, x = np.mgrid[:n, :n]
    depth = 0.14 * np.exp(-((x - 50) ** 2 + (y - 46) ** 2) / (2 * 17**2))
    noise = 0.15 + 1.6 * np.exp(-((x - 70) ** 2 + (y - 30) ** 2) / (2 * 7**2))
    return depth, M.wrap(4 * np.pi * depth / WAVE + noise * rng.standard_normal((n, n))), noise


@figure(
    f"{NODE}-radar",
    node=NODE,
    caption="Просідання ґрунту з супутника. Ліворуч фаза: кожна кольорова смуга — ще $2{,}8$ см. Точки — місця, навколо яких фаза обертається (в пам'яті знімка це особливі точки), білі лінії — розрізи між ними. Посередині глибина, відновлена без розрізів: помилка розтеклася смугами. Праворуч та сама фаза з розрізами.",
)
def radar(rng):
    rng = np.random.default_rng(5)
    _, phase, _ = subsidence(rng)
    turns_ = M.winding(phase)
    blocked = M.cuts(turns_)
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.6), layout="constrained")
    axes[0].imshow(
        hsv_to_rgb(
            np.dstack(
                [phase / (2 * np.pi) % 1, np.full(phase.shape, 0.5), np.full(phase.shape, 0.88)]
            )
        )
    )
    right, down = blocked
    for r, c in np.argwhere(right):
        axes[0].plot([c + 0.5] * 2, [r - 0.5, r + 0.5], color="white", lw=2.2)
    for r, c in np.argwhere(down):
        axes[0].plot([c - 0.5, c + 0.5], [r + 0.5] * 2, color="white", lw=2.2)
    for sign, tone in ((1, INK), (-1, RUST)):
        p = np.argwhere(turns_ == sign)
        axes[0].plot(p[:, 1] + 0.5, p[:, 0] + 0.5, "o", color=tone, ms=2.6)
    axes[0].set_title("фаза")
    for ax, name, q in (
        (axes[1], "без розрізів", M.unwrap(phase)),
        (axes[2], "з розрізами", M.unwrap(phase, blocked)),
    ):
        q = q - 2 * np.pi * np.round(np.median(q[:8]) / (2 * np.pi))
        image = ax.imshow(100 * q * WAVE / (4 * np.pi), cmap="magma_r", vmin=-1, vmax=15)
        ax.set_title(name)
    bar = fig.colorbar(image, ax=axes[2], shrink=0.8)
    bar.set_label("просідання, см")
    for ax in axes:
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-critical",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Об'єм речовини як функція тиску й температури. Поверхня складена: у складці над однією точкою три значення. Прямий шлях від рідини до пари (іржавий) мусить стрибнути. Обхідний (синій) огинає критичну точку і дістається туди ж без стрибка.",
)
def critical(rng):
    fig = plt.figure(figsize=(6.6, 5.2), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    t, v = np.meshgrid(
        np.linspace(0.86, 1.14, 60), np.exp(np.linspace(np.log(0.56), np.log(5.6), 170))
    )
    p = M.pressure(v, t)
    height = np.log(v)
    p = np.where((p > 0.45) & (p < 1.75), p, np.nan)
    tone = np.clip((height + 0.6) / 2.3, 0, 1)
    paint = np.array(
        [colorsys.hls_to_rgb(0.58 - 0.5 * s, 0.68, 0.45) for s in tone.ravel()]
    ).reshape(*tone.shape, 3)
    ax.plot_surface(
        t,
        p,
        height,
        facecolors=paint,
        rstride=1,
        cstride=1,
        lw=0,
        antialiased=False,
        shade=False,
        alpha=0.75,
    )
    s = 0.90
    boil, _, _ = M.boiling(s)
    straight = np.linspace(boil + 0.22, boil - 0.12, 80)
    liquid = np.array([np.sort(M.volumes(q, s).real)[0] if q > boil else np.nan for q in straight])
    vapour = np.array([M.volumes(q, s) for q in straight])
    vapour = np.array(
        [
            max(w.real[np.abs(w.imag) < 1e-9]) if q <= boil else np.nan
            for q, w in zip(straight, vapour, strict=True)
        ]
    )
    for w in (liquid, vapour):
        ax.plot(0 * straight + s, straight, np.log(w) + 0.02, color=RUST, lw=4, zorder=10)
    jump = M.boiling(s)
    ax.plot([s, s], [boil, boil], np.log(jump[1:]), color=RUST, lw=2, ls=":", zorder=10)
    corners = np.array(
        [[s, straight[0]], [s, 1.35], [1.1, 1.35], [1.1, straight[-1]], [s, straight[-1]]]
    )
    route = np.concatenate(
        [a + np.linspace(0, 1, 120)[:, None] * (b - a) for a, b in pairwise(corners)]
    )
    now, track = liquid[0], []
    for temp, press in route:
        w = M.volumes(press, temp)
        now = w[np.abs(w - now).argmin()].real
        track.append(now)
    ax.plot(route[:, 0], route[:, 1], np.log(track) + 0.02, color=BLUE, lw=4, zorder=11)
    ax.plot([1], [1], [0.02], "o", color=INK, ms=8, zorder=12)
    ax.set(
        xlabel="температура",
        ylabel="тиск",
        zlabel="ln об'єму",
        xticks=[0.9, 1.0, 1.1],
        yticks=[0.5, 1.0, 1.5],
        zticks=[0, 1],
    )
    ax.set_box_aspect((1.1, 1.1, 0.9))
    ax.view_init(24, -48)
    return spin(fig, frames=100, sweep=80, rock=True)


@figure(
    f"{NODE}-gap",
    node=NODE,
    caption="Світло падає на межу скла під кутом $45$ градусів. Ліворуч дві вітки кореня в повітрі: одна згасає (синя), друга росте (іржава), і в нескінченному повітрі допустима лише перша. Праворуч частка світла, що перетинає щілину до другого скла: на товщині в одну довжину хвилі лишається менше ніж $2\\%$.",
)
def gap(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.5), layout="constrained")
    k = 2 * np.pi * np.sqrt(1.125 - 1)  # у довжинах хвиль
    x = np.linspace(0, 1.2, 200)
    a.axvspan(-0.8, 0, color=BLUE, alpha=0.13, lw=0)
    left = np.linspace(-0.8, 0, 300)
    phase = np.arctan2(k, 2 * np.pi * 1.5 * np.cos(np.pi / 4))
    wave = np.cos(2 * np.pi * 1.5 * np.cos(np.pi / 4) * left + phase) / np.cos(phase)
    a.plot(left, wave, color=INK, lw=2)
    a.plot(x, np.exp(-k * x), color=BLUE, lw=2.6)
    a.plot(x, np.exp(k * x), color=RUST, lw=2.2, ls="--")
    a.set(xlim=(-0.8, 1.2), ylim=(-1.6, 4), xlabel="відстань, довжини хвилі", ylabel="поле")
    a.text(-0.4, 3.4, "скло", ha="center")
    a.text(0.95, 3.4, "повітря", ha="center")
    d = np.linspace(0, 1.5, 300)
    b.plot(d, M.passed(d, 1.5, np.pi / 4, 1.0), color=BLUE, lw=2.6)
    b.set(xlabel="щілина, довжини хвилі", ylabel="частка світла", ylim=(0, 1.03), xlim=(0, 1.5))
    return fig


BASE = np.array([0, 8, 3 + 6j])
JOINT = np.array([0, 4, 2 + 3.2j])


@figure(
    f"{NODE}-platform",
    node=NODE,
    caption="Три ноги тих самих довжин і всі чотири дійсні положення платформи. Відоме було лише перше. Решту знайдено обходом петель у комплексному просторі довжин. Ще два розв'язки комплексні: зібрати так механізм не можна.",
)
def platform(rng):
    p = M.Platform(BASE, JOINT)
    poses, _ = p.all_poses(p.pose(5.3 + 3.5j, -0.2), np.random.default_rng(2), 9)
    real = [x for x in poses if p.is_real(x)]
    fig, axes = plt.subplots(1, 4, figsize=(9.8, 2.9), layout="constrained")
    for ax, x, tone in zip(axes, real, FOUR, strict=True):
        ends = x[0] + x[2] * JOINT
        for a, b in zip(BASE, ends, strict=True):
            ax.plot([a.real, b.real], [a.imag, b.imag], color=INK, lw=2.6, solid_capstyle="round")
        ax.add_patch(
            Polygon(
                np.column_stack([ends.real, ends.imag]),
                facecolor=tone,
                alpha=0.45,
                edgecolor=tone,
                lw=2.4,
            )
        )
        ax.plot(ends.real, ends.imag, "o", color="white", mec=INK, ms=6)
        ax.plot(ends.real[:1], ends.imag[:1], "o", color=tone, mec=INK, ms=7)
        ax.plot(BASE.real, BASE.imag, "^", color=INK, ms=9)
        _bare(ax, (-6, 11.5), (-5, 10))
    return fig
