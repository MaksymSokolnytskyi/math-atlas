"""Арнольд, §19 — інтегральні криві ż = λz у просторі, портрети на площині λ, дійсна частина, сума обертань;
циклотронний дрейф, спіраль Екмана, гойдання вежі, комплексний нейрон."""

from __future__ import annotations

import cmath
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import complex_line as K
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.19"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-helices",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рівняння $\\dot z=\\lambda z$ у розширеному фазовому просторі $\\mathbb R\\times\\mathbb C$ (вісь — час). Ліворуч $\\lambda=i\\omega$: гвинтова лінія, її тінь на площині $\\mathbb C$ — коло. Праворуч $\\lambda=\\alpha+i\\omega$, $\\alpha<0$: гвинт звужується, тінь — логарифмічна спіраль.",
)
def helices(rng):
    fig = plt.figure(figsize=(8.4, 4.0))
    axes = [
        fig.add_axes([x, -0.12, 0.56, 1.24], projection="3d", computed_zorder=False)
        for x in (-0.04, 0.48)
    ]
    t = np.linspace(0, 12, 500)
    moving = []
    s = np.linspace(-1.15, 1.15, 2)
    for ax, rate, tone in zip(axes, (2j, -0.2 + 2j), (BLUE, RUST), strict=True):
        z = K.flow(rate, 1.0, t)
        gx, gy = np.meshgrid(s, s)
        ax.plot_surface(np.zeros_like(gx), gx, gy, color=SAND, alpha=0.6, shade=False)
        ax.plot([0, 13], [0, 0], [0, 0], color=INK, lw=1)
        ax.plot(0 * t, z.real, z.imag, color=tone, lw=1.6, alpha=0.7)
        ax.plot(t, z.real, z.imag, color=tone, lw=2.4)
        dot = ax.plot([], [], [], "o", color=INK, ms=6, zorder=6)[0]
        shade = ax.plot([], [], [], "o", color=tone, ms=6, zorder=6)[0]
        line = ax.plot([], [], [], color=GREY, lw=1, ls="--")[0]
        moving.append((z, dot, shade, line))
        ax.set(xlim=(0, 12), ylim=(-1.1, 1.1), zlim=(-1.1, 1.1))
        ax.set_box_aspect((2.1, 1, 1), zoom=1.05)
        ax.set_axis_off()

    def draw(k):
        i = min(5 * k, len(t) - 1)
        for z, dot, shade, line in moving:
            dot.set_data_3d([t[i]], [z[i].real], [z[i].imag])
            shade.set_data_3d([0], [z[i].real], [z[i].imag])
            line.set_data_3d([0, t[i]], [z[i].real] * 2, [z[i].imag] * 2)
        for ax in axes:
            ax.view_init(16, -62 + 34 * math.sin(TAU * k / 110))
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-atlas",
    node=NODE,
    caption="Мапа рівнянь $\\dot z=\\lambda z$: кожен портрет стоїть у своїй точці $\\lambda$. Ліворуч від уявної осі все притягується, праворуч — відштовхується; вище від дійсної осі обертання проти годинникової стрілки, нижче — за нею. На уявній осі — центри, на дійсній обертання немає.",
)
def atlas(rng):
    fig, ax = plt.subplots(figsize=(7.6, 5.0), layout="constrained")
    ax.axvspan(-3.4, 0, color=BLUE, alpha=0.06, lw=0)
    ax.axvspan(0, 3.4, color=RUST, alpha=0.06, lw=0)
    ax.axhline(0, color=GREY, lw=1.2)
    ax.axvline(0, color=GREY, lw=1.2)
    t = np.linspace(0, 1, 160)
    for x in (-2.4, -1.2, 0.0, 1.2, 2.4):
        for y in (-1.5, 0.0, 1.5):
            c = complex(x, y)
            tone = INK if x == 0 else (BLUE if x < 0 else RUST)
            if c == 0:
                ax.plot(0, 0, "o", color=INK, ms=5)
                for a in np.arange(0, TAU, TAU / 8):
                    ax.plot(0.3 * math.cos(a), 0.3 * math.sin(a), "o", color=INK, ms=2.5)
                continue
            if y == 0:
                for a in np.arange(0, TAU, TAU / 8):
                    d = cmath.exp(1j * a)
                    p, q = (0.44, 0.1) if x < 0 else (0.1, 0.44)
                    ax.annotate(
                        "",
                        (x + q * d.real, y + q * d.imag),
                        (x + p * d.real, y + p * d.imag),
                        arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 1.3},
                    )
                continue
            rate = complex(x / 2.4 * 1.3, y / 1.5 * 6)
            if x == 0:
                for r in (0.2, 0.42):
                    z = c + r * np.exp(1j * TAU * t)
                    ax.plot(z.real, z.imag, color=tone, lw=1.4)
                    a = 0.42 * cmath.exp(0.6j)
                arrow = [0.42 * cmath.exp(1j * u) for u in ((0.6, 0.85) if y > 0 else (0.85, 0.6))]
            else:
                s = np.linspace(-3 if x > 0 else 0, 0 if x > 0 else 3, 300)
                z = 0.46 * np.exp(rate * s)
                ax.plot((c + z).real, (c + z).imag, color=tone, lw=1.4)
                k = 215 if x > 0 else 60
                arrow = [z[k], z[k + 8]]
                a = 0
            u, v = c + arrow[0], c + arrow[1]
            ax.annotate(
                "",
                (v.real, v.imag),
                (u.real, u.imag),
                arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 1.3, "mutation_scale": 14},
            )
    ax.set(xlim=(-3.1, 3.1), ylim=(-2.1, 2.1), xlabel=r"$\alpha$", ylabel=r"$\omega$")
    ax.set_aspect("equal")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-signals",
    node=NODE,
    caption="Дійсна частина $\\operatorname{Re}z_0e^{\\lambda t}=re^{\\alpha t}\\cos(\\varphi+\\omega t)$: період $2\\pi/\\omega$ сталий, а розмах міняється за експонентою (пунктир).",
)
def signals(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 2.5), layout="constrained")
    t = np.linspace(0, 10, 600)
    for ax, a, tone, name in zip(
        axes,
        (-0.25, 0.0, 0.18),
        (BLUE, INK, RUST),
        (r"$\alpha<0$", r"$\alpha=0$", r"$\alpha>0$"),
        strict=True,
    ):
        size = 1.0 if a <= 0 else 0.2
        ax.plot(t, size * np.exp(a * t) * np.cos(3 * t + 0.4), color=tone, lw=2)
        for sign in (1, -1):
            ax.plot(t, sign * size * np.exp(a * t), color=GREY, lw=1.2, ls="--")
        ax.axhline(0, color=GREY, lw=0.8)
        ax.set(xlim=(0, 10), ylim=(-1.3, 1.3), xlabel=name)
        _bare(ax)
    return fig


@figure(
    f"{NODE}-chain",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Одна координата розв'язку в $\\mathbb C^3$: $z(t)=\\sum c_ke^{\\lambda_kt}$. Три стрілки обертаються кожна зі своєю швидкістю $\\omega_k$ і гаснуть у своєму темпі $\\alpha_k$. Ланцюжок здається хаотичним, але спершу зникає найшвидша, й рух спрощується до однієї спіралі.",
)
def chain(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.9), layout="constrained", width_ratios=(1, 1.35))
    rates = np.array([-0.05 + 1.0j, -0.16 - 3.1j, -0.3 + 6.4j])
    size = np.array([1.0, 0.62, 0.42])
    t = np.linspace(0, 20, 1201)
    parts = size[:, None] * np.exp(np.multiply.outer(rates, t))
    z = parts.sum(0)
    ax = axes[0]
    ax.plot(z.real, z.imag, color=PALE, lw=0.8)
    trail = ax.plot([], [], color=INK, lw=1.8)[0]
    arms = [ax.plot([], [], color=c, lw=3.2, solid_capstyle="round")[0] for c in (BLUE, RUST, GOLD)]
    ax.plot(0, 0, "o", color=INK, ms=5)
    ax.set(xlim=(-1.8, 2.1), ylim=(-1.9, 1.9))
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax = axes[1]
    ax.plot(t, z.real, color=PALE, lw=1.2)
    line = ax.plot([], [], color=INK, lw=2)[0]
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set(
        xlim=(0, 20),
        ylim=(-1.6, 2.1),
        xlabel="$t$",
        ylabel=r"$\mathrm{Re}\,z$",
        xticks=[0, 10, 20],
        yticks=[0],
    )

    def draw(k):
        i = 10 * k
        at = np.concatenate([[0], np.cumsum(parts[:, i])])
        for j, arm in enumerate(arms):
            arm.set_data(at[j : j + 2].real, at[j : j + 2].imag)
        past = z[max(0, i - 160) : i + 1]
        trail.set_data(past.real, past.imag)
        line.set_data(t[: i + 1], z[: i + 1].real)
        return []

    return FuncAnimation(fig, draw, frames=121)


@figure(
    f"{NODE}-aurora",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Заряди в магнітному полі (перпендикулярному до рисунка) й електричному (стрілки вгору). Електрон (синій) і йон (іржавий) крутяться в різні боки й малюють петлі різного розміру, але зсуваються в один бік з однаковою швидкістю $E/B$ — упоперек електричного поля.",
)
def aurora(rng):
    fig, ax = plt.subplots(figsize=(8.4, 3.5), layout="constrained")
    t = np.linspace(0, 12, 600)
    electric = 0.8j
    paths = [K.orbit(electric, 1.0, w, v, t) for w, v in ((-6.0, 2.4 + 0j), (1.6, 1.9 - 0.4j))]
    shift = [0.4 + 1.6j, 0.4 - 1.0j]
    for x in np.arange(0.6, 10.5, 1.4):
        ax.annotate(
            "", (x, 0.55), (x, -0.1), arrowprops={"arrowstyle": "-|>", "color": PALE, "lw": 1.6}
        )
    lines, dots = [], []
    for p, s, tone in zip(paths, shift, (BLUE, RUST), strict=True):
        ax.plot((p + s).real, (p + s).imag, color=tone, lw=0.8, alpha=0.35)
        lines.append(ax.plot([], [], color=tone, lw=2)[0])
        dots.append(ax.plot([], [], "o", color=tone, ms=9, zorder=5)[0])
    front = ax.axvline(0.4, color=GREY, lw=1.2, ls="--")
    ax.set(xlim=(-0.9, 11.3), ylim=(-3.1, 2.5))
    ax.set_aspect("equal")
    ax.set_axis_off()

    def draw(k):
        i = 5 * k
        for p, s, line, dot in zip(paths, shift, lines, dots, strict=True):
            q = p[: i + 1] + s
            line.set_data(q.real, q.imag)
            dot.set_data([q[-1].real], [q[-1].imag])
        front.set_xdata([0.4 + 0.8 * t[i]] * 2)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-ekman",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Спіраль Екмана. Вітер (золота стрілка) тягне поверхню, але вода рухається під кутом $45^\\circ$ праворуч від нього (північна півкуля), а кожен глибший шар — ще правіше й повільніше. Сумарне перенесення (зелена стрілка) — рівно під прямим кутом до вітру.",
)
def ekman(rng):
    fig = plt.figure(figsize=(5.2, 5.6))
    ax = fig.add_axes([-0.16, -0.16, 1.32, 1.32], projection="3d", computed_zorder=False)
    z = np.linspace(-4.2, 0, 34)
    w = np.exp((1 + 1j) * z) * cmath.exp(-0.25j * math.pi)
    s = np.linspace(0, TAU, 80)
    ax.plot(1.25 * np.cos(s), 1.25 * np.sin(s), 0 * s, color=PALE, lw=1.4)
    for d, v in zip(z, w, strict=True):
        ax.plot(
            [0, v.real],
            [0, v.imag],
            [d, d],
            color=plt.cm.Blues(0.45 + 0.5 * (d + 4.2) / 4.2),
            lw=2.6,
            solid_capstyle="round",
        )
    fine = np.linspace(-4.2, 0, 300)
    f = np.exp((1 + 1j) * fine) * cmath.exp(-0.25j * math.pi)
    ax.plot(f.real, f.imag, fine, color=BLUE, lw=1.6)
    ax.plot(f.real, f.imag, -4.4 + 0 * fine, color=GREY, lw=1.4)
    ax.plot([0, 0], [0, 0], [-4.4, 0], color=INK, lw=1)
    ax.quiver(-1.3, 0, 0.55, 2.4, 0, 0, color=GOLD, lw=3.6, arrow_length_ratio=0.12)
    ax.quiver(0, 0, -4.4, 0, -1.25, 0, color=GREEN, lw=3.4, arrow_length_ratio=0.2)
    ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-4.4, 0.6))
    ax.set_box_aspect((1, 1, 1.5), zoom=0.8)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(22, 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-tower",
    node=NODE,
    caption="Верхівка хмарочоса після пориву вітру. З запису (ліворуч) беремо дві амплітуди й період — і маємо $\\lambda$. Праворуч та сама вежа з маятниковим демпфером: частка критичного тертя $4\\%$ замість $1\\%$.",
)
def tower(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.0), layout="constrained", sharey=True)
    t = np.linspace(0, 140, 2400)
    r = K.rate_from_peaks(12, 6.4, 10, 68)
    for ax, a, tone in zip(axes, (r.real, -0.04 * abs(r)), (BLUE, GREEN), strict=True):
        ax.plot(t, 12 * np.exp(a * t) * np.cos(r.imag * t), color=tone, lw=1.4)
        for sign in (1, -1):
            ax.plot(t, sign * 12 * np.exp(a * t), color=GREY, lw=1.2, ls="--")
        ax.set(
            xlim=(0, 140),
            ylim=(-13, 13),
            xlabel="секунди",
            xticks=[0, 68, 136],
            yticks=[-12, 0, 12],
        )
    axes[0].plot([0, 68], [12, 6.4], "o", color=RUST, ms=7, zorder=5)
    axes[0].set(ylabel="см")
    return fig


@figure(
    f"{NODE}-memory",
    node=NODE,
    caption="Одне комплексне число замість історії. Ліворуч навантаження на сервер із добовим ритмом і шумом; посередині стан $x\\leftarrow\\lambda x+u$ розкручується й лягає на коло: довжина — сила ритму, кут — година піку. Праворуч: нейрон відгукується на період $24$ год і майже глухий до сусідніх.",
)
def memory(rng):
    fig, axes = plt.subplots(
        1, 3, figsize=(9.0, 3.0), layout="constrained", width_ratios=(1.25, 1, 1.1)
    )
    pole = math.exp(-1 / 336) * cmath.exp(1j * TAU / 24)
    n = np.arange(24 * 40)
    load = 30 * np.cos(TAU * (n - 15) / 24) + rng.normal(0, 25, len(n))
    axes[0].plot(n[:240] / 24, load[:240], color=BLUE, lw=0.9)
    axes[0].set(xlabel="доби", ylabel="навантаження", xticks=[0, 5, 10], yticks=[])
    x = K.recall(pole, load)
    axes[1].plot(x.real, x.imag, color=RUST, lw=0.7)
    axes[1].plot(0, 0, "o", color=INK, ms=4)
    axes[1].set_aspect("equal")
    _bare(axes[1])
    axes[1].set(xlabel="стан $x$")
    p = np.linspace(18, 32, 700)
    axes[2].plot(p, K.resonance(pole, p), color=GREEN, lw=2)
    axes[2].set(
        xlabel="період, год",
        ylabel="відгук",
        xticks=[20, 24, 28, 32],
        yticks=[0, 336],
        ylim=(0, 350),
    )
    return fig
