"""Арнольд, §3 — розтяги, мультиплікатор, стійкість циклу, δ-подібні поштовхи, накладання відгуків,
вимушені коливання; дози ліків, запізнення сезонів, розігрів Adam, броунівський рух."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import linear_first_order as F
from mathkit.core.ode import rk4
from mathkit.core.phase_space import staircase
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.01.03"
GREY = "#bbbbbb"
PALE_BLUE, PALE_RUST = "#8fb3d6", "#dc9a78"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-stretch",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Однорідне рівняння $y'=f(x)y$. Одну криву (іржаву) розтягують уздовж осі $y$ — множать на сталу, — і вона весь час збігається з якоюсь інтегральною кривою. Сума розв'язків — теж розв'язок, усі разом вони утворюють пряму.",
)
def stretch(rng):
    fig, ax = plt.subplots(figsize=(5.8, 3.5), layout="constrained")
    x = np.linspace(0, 7, 400)
    y = np.exp(0.75 * np.sin(1.5 * x) - 0.06 * x)
    for c in np.arange(-2.5, 2.6, 0.25):
        ax.plot(x, c * y, color=PALE_BLUE, lw=1.1)
    grid, height = np.meshgrid(np.linspace(0.15, 6.85, 24), np.linspace(-2.35, 2.35, 15))
    slope = (1.125 * np.cos(1.5 * grid) - 0.06) * height
    size = np.hypot(1, slope)
    ax.quiver(
        grid,
        height,
        1 / size,
        slope / size,
        color="#c9c5b8",
        headwidth=1,
        headlength=0,
        headaxislength=0,
        pivot="mid",
        width=0.0025,
        scale=36,
        zorder=0,
    )
    line = ax.plot([], [], color=RUST, lw=3)[0]
    posts = [ax.plot([], [], color=INK, lw=1.6)[0] for _ in range(4)]
    ax.axhline(0, color=INK, lw=1)
    ax.set(xlim=(0, 7), ylim=(-2.5, 2.5), xlabel="$x$", ylabel="$y$")
    _bare(ax)

    def draw(k):
        c = 1.1 * np.cos(TAU * k / 90)
        line.set_data(x, c * y)
        for post, spot in zip(posts, (1.0, 2.9, 5.2, 6.4), strict=True):
            post.set_data([spot, spot], [0, c * np.interp(spot, x, y)])
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-multiplier",
    node=NODE,
    caption="Мультиплікатор. За кожен період розв'язок множиться на те саме число $\\lambda$, і лише воно вирішує долю нульового розв'язку. Що криві роблять *всередині* періоду, неважливо: у першому рядку вони часом спадають, а врешті ростуть.",
)
def multiplier(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.9), layout="constrained", sharey=True)
    for ax, mean, name in zip(
        axes, (0.055, -0.055, 0.0), ("$\\lambda>1$", "$\\lambda<1$", "$\\lambda=1$"), strict=True
    ):
        x = np.linspace(0, 3 * TAU, 900)
        shape = np.exp(mean * x + 0.35 * np.sin(x) + 0.12 * np.sin(2 * x))
        lam = F.multiplier(lambda s, m=mean: m + 0.35 * np.cos(s) + 0.24 * np.cos(2 * s), TAU)
        for start, tone in ((1, BLUE), (0.5, PALE_BLUE), (-1, BLUE), (-0.5, PALE_BLUE)):
            ax.plot(x, start * shape, color=tone, lw=1.8)
        for n in range(4):
            ax.axvline(n * TAU, color=GREY, lw=0.9)
            ax.plot([n * TAU], [lam**n], "o", color=RUST, ms=6, zorder=5, clip_on=False)
        ax.axhline(0, color=INK, lw=1)
        ax.set(
            title=name,
            xlim=(0, 3 * TAU),
            ylim=(-3.7, 3.7),
            xlabel="$X$",
            yticks=[],
            xticks=[TAU, 2 * TAU, 3 * TAU],
            xticklabels=["$T$", "$2T$", "$3T$"],
        )
    axes[0].set_ylabel("$Y$")
    return fig


@figure(
    f"{NODE}-cycle",
    node=NODE,
    caption="Система $\\dot r=(r^2-1)(2x-1)$, $\\dot\\varphi=1$. У рожевій смузі $x>\\frac12$ цикл (чорний) відштовхує, зовні — притягує. У середньому переважає притягання: мультиплікатор $e^{-4\\pi}$, і криві прилипають до циклу за один оберт.",
)
def cycle(rng):
    fig, ax = plt.subplots(figsize=(4.9, 4.7), layout="constrained")
    ax.axvspan(0.5, 1.7, color="#f3ddd3", lw=0)
    ring = np.linspace(0, TAU, 300)
    ax.plot(np.cos(ring), np.sin(ring), color=INK, lw=2.8, zorder=3)
    for start, angle, tone in (
        (0.12, 0, BLUE),
        (0.985, -TAU / 6, BLUE),
        (1.012, -TAU / 6, RUST),
        (1.55, 2.0, RUST),
        (1.5, 3.4, RUST),
    ):
        phi, r = rk4(
            lambda p, q: (q**2 - 1) * (2 * q * np.cos(p) - 1), angle, start, angle + 5.5, 3000
        )
        x, y = r[:, 0] * np.cos(phi), r[:, 0] * np.sin(phi)
        ax.plot(x, y, color=tone, lw=1.7)
        i = 700 if angle < 0 else 260 if tone == BLUE else 130
        ax.annotate(
            "",
            (x[i + 8], y[i + 8]),
            (x[i], y[i]),
            arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 1.8},
        )
    ax.plot([0], [0], "o", color=INK, ms=4)
    ax.set(xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), aspect="equal", xlabel="$x$", ylabel="$y$")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-impulse",
    node=NODE,
    kind="webp",
    fps=10,
    caption="Поштовх сталої «сили» 1 дедалі коротшає: угорі $h_N$, унизу відповідь рівняння $y'=y+h_N(x-1)$. У границі поштовх зникає як функція, а відповідь лишається: стрибок на одиницю, а далі вільний рух $e^{x-1}$.",
)
def impulse(rng):
    fig, (top, low) = plt.subplots(
        2, 1, figsize=(5.6, 4.3), layout="constrained", height_ratios=(1, 1.5), sharex=True
    )
    x = np.linspace(0, 2, 2001)
    low.plot(
        x, F.influence(lambda s: 0 * s + 1, x, 1.0) * np.where(x < 1, np.nan, 1), color=GREY, lw=5
    )
    low.plot([0, 1], [0, 0], color=GREY, lw=5)
    push = top.fill_between(x, 0 * x, color=PALE_RUST, lw=0)
    answer = low.plot([], [], color=BLUE, lw=2.4)[0]
    top.set(ylim=(0, 21), ylabel="поштовх", yticks=[0, 10, 20])
    low.set(
        xlim=(0, 2),
        ylim=(-0.1, 2.8),
        xlabel="$x$",
        ylabel="$y$",
        xticks=[0, 1, 2],
        yticks=[0, 1, 2],
    )
    title = top.set_title("")

    def draw(k):
        nonlocal push
        n = np.geomspace(0.6, 20, 50)[min(k, 49)]
        push.remove()
        push = top.fill_between(x, F.bump(x - 1, n), color=PALE_RUST, lw=0, step="mid")
        answer.set_data(x, F.bump_response(x, n))
        title.set_text(f"$N={n:.1f}$".replace(".", "{,}"))
        return []

    return FuncAnimation(fig, draw, frames=65)


@figure(
    f"{NODE}-superposition",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Формула (5) як сума поштовхів. Неоднорідність $g$ розрізано на стовпчики; кожен лишає по собі згасальний хвіст (тонкі криві), а хвости додаються. Що дрібніші стовпчики, то ближче сходинчаста сума до справжнього розв'язку (сіра крива).",
)
def superposition(rng):
    fig, (top, low) = plt.subplots(
        2, 1, figsize=(6.0, 4.5), layout="constrained", height_ratios=(1, 1.4), sharex=True
    )
    x = np.linspace(0, 6, 1201)

    def force(s):
        return 1.1 * np.sin(s) ** 2 * (1 + 0.6 * np.sin(2.3 * s))

    top.plot(x, force(x), color=RUST, lw=2)
    low.plot(x, F.solution(lambda s: 0 * s - 0.6, force, x), color=GREY, lw=6)
    top.set(ylabel="$g$", ylim=(0, 1.9))
    low.set(xlim=(0, 6), ylim=(0, 1.35), xlabel="$x$", ylabel="$y$")
    _bare(top)
    _bare(low)
    counts = [4, 4, 4, 6, 6, 6, 9, 9, 9, 13, 13, 18, 18, 25, 25, 35, 35, 50, 50, 70, 70, 70, 70, 70]
    parts = []

    def draw(k):
        while parts:
            parts.pop().remove()
        n = counts[k]
        width = 6 / n
        centers = (np.arange(n) + 0.5) * width
        parts.append(
            top.bar(centers, force(centers), width=width * 0.92, color=PALE_RUST, zorder=0)
        )
        total = np.zeros(x.size)
        for c in centers:
            tail = width * force(c) * np.where(x >= c, np.exp(-0.6 * (x - c)), 0)
            total += tail
            parts.append(low.plot(x, np.where(x >= c, tail, np.nan), color=PALE_BLUE, lw=0.9)[0])
        parts.append(low.plot(x, total, color=BLUE, lw=2.2)[0])
        return []

    return FuncAnimation(fig, draw, frames=len(counts))


@figure(
    f"{NODE}-forced",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Вимушене коливання: $y'=f(x)y+g(x)$ з періодичними $f$, $g$ і $\\lambda<1$. Усі розв'язки забувають свій початок і сходяться до одного періодичного (чорний). Праворуч те саме за один погляд: $\\varphi(T)=\\lambda\\varphi(0)+C$ — пряма, вона перетинає діагональ рівно раз.",
)
def forced(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(8.2, 3.7), layout="constrained", width_ratios=(1.6, 1)
    )

    def f(s):
        return -0.12 + 0.4 * np.cos(s)

    def g(s):
        return 0.5 + 0.9 * np.sin(2 * s)

    x = np.linspace(0, 4 * TAU, 2401)
    lam = F.multiplier(f, TAU)
    rest = F.periodic_start(f, g, TAU)
    shift = rest * (1 - lam)
    left.plot(x, F.solution(f, g, x, rest), color=INK, lw=2.6, zorder=3)
    starts = ((0.4, BLUE), (9.6, RUST))
    lines = []
    for start, tone in starts:
        y = F.solution(f, g, x, start)
        lines.append(
            (
                left.plot([], [], color=tone, lw=1.9)[0],
                left.plot([], [], "o", color=tone, ms=7, zorder=5)[0],
                y,
            )
        )
        right.plot(*staircase(lambda a: lam * a + shift, start, 4).T, color=tone, lw=1.6)
    for n in range(5):
        left.axvline(n * TAU, color=GREY, lw=0.8)
    a = np.array([0, 10])
    right.plot(a, a, color=GREY, lw=1)
    right.plot(a, lam * a + shift, color=GOLD, lw=2.4, zorder=1.5)
    right.plot([rest], [rest], "o", color=INK, ms=7, zorder=5)
    left.set(
        xlim=(0, 4 * TAU),
        ylim=(0, 12),
        xlabel="$x$",
        ylabel="$y$",
        yticks=[],
        xticks=[n * TAU for n in range(1, 5)],
        xticklabels=["$T$", "$2T$", "$3T$", "$4T$"],
    )
    right.set(
        xlim=(0, 10), ylim=(0, 10), aspect="equal", xlabel="$\\varphi(0)$", ylabel="$\\varphi(T)$"
    )
    _bare(right)

    def draw(k):
        i = min(k * 24 + 1, x.size - 1)
        for line, dot, y in lines:
            line.set_data(x[: i + 1], y[: i + 1])
            dot.set_data(x[i : i + 1], y[i : i + 1])
        return []

    return FuncAnimation(fig, draw, frames=118)


@figure(
    f"{NODE}-doses",
    node=NODE,
    caption="Щоденна доза, період піввиведення 36 годин. Синя крива виходить на режим за п'ять днів, зелена — одразу, завдяки більшій першій дозі. Іржава — та сама доза, але виведення вдвічі повільніше: рівень росте далі й проходить межу.",
)
def doses(rng):
    fig, ax = plt.subplots(figsize=(7.0, 3.7), layout="constrained")
    t = np.linspace(0, 12, 4801)
    days = np.arange(12)
    full = 1 / (1 - 2 ** (-24 / 36))
    ax.axhspan(4, 5.4, color="#f3ddd3", lw=0)
    ax.axhspan(1.5, 3, color="#e4ebd9", lw=0)
    ax.plot(t, F.dose_level(t, 3, days, [1] * 12), color=RUST, lw=1.7)
    ax.plot(t, F.dose_level(t, 1.5, days, [full] + [1] * 11), color=GREEN, lw=1.7)
    ax.plot(t, F.dose_level(t, 1.5, days, [1] * 12), color=BLUE, lw=2.1)
    ax.text(0.15, 4.95, "забагато", color=RUST)
    ax.set(
        xlim=(0, 12),
        ylim=(0, 5.4),
        xlabel="доба",
        ylabel="рівень, у дозах",
        xticks=[0, 3, 6, 9, 12],
    )
    return fig


@figure(
    f"{NODE}-seasons",
    node=NODE,
    caption="Рік від зимового сонцестояння. Сіра крива — нагрівання Сонцем, синя — суходіл ($\\tau=33$ доби), іржава — море ($\\tau=97$ діб). Що більша теплова пам'ять, то пізніший мінімум і менший розмах.",
)
def seasons(rng):
    fig, ax = plt.subplots(figsize=(7.0, 3.6), layout="constrained")
    t = np.linspace(0, 365.25, 800)
    omega = TAU / 365.25
    ax.plot(t, -np.cos(omega * t), color=GREY, lw=4)
    for lag, tone in ((30, BLUE), (60, RUST)):
        size = F.damping(F.relaxation_time(lag, 365.25), 365.25)
        ax.plot(t, -size * np.cos(omega * (t - lag)), color=tone, lw=2.4)
        for spot, sign in ((lag, -1), (lag + 365.25 / 2, 1)):
            ax.plot([spot], [sign * size], "o", color=tone, ms=7, zorder=5)
            ax.plot([spot, spot], [sign * size, -1.12], color=tone, lw=0.9, ls="--")
    ax.set(
        xlim=(0, 365),
        ylim=(-1.12, 1.12),
        xlabel="діб від 21 грудня",
        ylabel="відхилення від середнього",
        xticks=[0, 30, 60, 182, 212, 242, 365],
        yticks=[-1, 0, 1],
    )
    return fig


@figure(
    f"{NODE}-adam",
    node=NODE,
    caption="Adam без виправлення зсуву. Угорі — згладжений градієнт (синя крива) й корінь зі згладженого квадрата (іржава), обидва мали б дорівнювати 1. Перший прогрівається за десяток кроків, другий — за тисячі. Унизу їхнє відношення: перші кроки в шість разів завеликі.",
)
def adam(rng):
    fig, (top, low) = plt.subplots(2, 1, figsize=(6.6, 4.4), layout="constrained", sharex=True)
    step = np.unique(np.geomspace(1, 10000, 400).round())
    top.plot(step, 1 - 0.9**step, color=BLUE, lw=2.4)
    top.plot(step, np.sqrt(1 - 0.999**step), color=RUST, lw=2.4)
    low.plot(step, F.adam_boost(step), color=PURPLE, lw=2.4)
    low.plot([12], [F.adam_boost(12)], "o", color=INK, ms=7)
    for ax in (top, low):
        ax.axhline(1, color=GREY, lw=1, ls="--")
    top.set(ylim=(0, 1.1), yticks=[0, 0.5, 1])
    low.set(
        xscale="log",
        xlim=(1, 10000),
        ylim=(0, 7.4),
        xlabel="крок",
        ylabel="у скільки разів",
        yticks=[1, 3, 5, 7],
    )
    return fig


@figure(
    f"{NODE}-brownian",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Броунівський рух: шістнадцять кульок, на кожну діють лише тертя й випадкові поштовхи. Коло — середнє квадратичне зміщення; воно росте як $\\sqrt t$, спершу швидко, далі дедалі повільніше.",
)
def brownian(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.8), layout="constrained")
    frames, inner = 120, 20
    _, x = F.langevin(rng, 16, frames * inner, 0.1)
    _, y = F.langevin(rng, 16, frames * inner, 0.1)
    tones = [BLUE, RUST, GREEN, PURPLE, GOLD]
    lines = [ax.plot([], [], color=tones[i % 5], lw=0.9, alpha=0.8)[0] for i in range(16)]
    dots = ax.scatter(
        np.zeros(16), np.zeros(16), s=34, color=[tones[i % 5] for i in range(16)], zorder=4
    )
    circle = plt.Circle((0, 0), 0, fill=False, ec=INK, lw=2, zorder=5)
    ax.add_patch(circle)
    size = 2.2 * math.sqrt(4 * frames * inner * 0.1)
    ax.set(xlim=(-size, size), ylim=(-size, size), aspect="equal")
    _bare(ax)

    def draw(k):
        i = (k + 1) * inner
        for line, a, b in zip(lines, x, y, strict=True):
            line.set_data(a[: i + 1 : 2], b[: i + 1 : 2])
        dots.set_offsets(np.stack([x[:, i], y[:, i]], 1))
        circle.set_radius(math.sqrt(4 * i * 0.1))
        return []

    return FuncAnimation(fig, draw, frames=frames)
