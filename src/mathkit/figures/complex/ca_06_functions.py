"""Шабат, ч. 2, §3 — голоморфні функції: нулі над кругом параметра, кутова точка максимуму, логарифмічна опуклість,
спряжені радіуси, область ряду Гартогса; багато згладжувачів, вирівнювання, ланцюжок каскадів, двовимірний фільтр."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LogNorm

from mathkit.core import power_domains as D
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.06.03"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
TURN = np.linspace(0, 2 * np.pi, 241)


@figure(
    f"{NODE}-zeros",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Підготовча теорема. Ліворуч параметр $w$ обходить коло. Праворуч три нулі функції $z\\mapsto f(w,z)$ у крузі: вони міняються місцями й окремо не є функціями від $w$. Через межу круга ніхто не проходить, тож їх завжди три, а їхнє середнє (зірка) залежить від $w$ голоморфно.",
)
def zeros(rng):
    def f(w, z):
        return np.exp(z) - 1 - z - z**2 / 2 - 0.4 * w * z - w / 6

    fig, axes = plt.subplots(
        1, 2, figsize=(7.4, 3.7), gridspec_kw={"width_ratios": (1, 1.7)}, layout="constrained"
    )
    frames = 90
    turn = np.exp(2j * np.pi * np.arange(frames) / frames) * 0.6
    sets, last = [], None
    for w in np.concatenate([turn, turn, turn]):
        r = np.roots(D.weierstrass(f, w, 2.2))
        if last is not None:
            left = list(r)
            r = np.array([left.pop(int(np.argmin([abs(q - p) for q in left]))) for p in last])
        sets.append(r)
        last = r
    sets = np.array(sets)

    def draw(n):
        for ax, size in zip(axes, (1.0, 2.2), strict=True):
            ax.clear()
            ax.fill(size * np.cos(TURN), size * np.sin(TURN), color=PALE, lw=0)
            ax.plot(size * np.cos(TURN), size * np.sin(TURN), color=INK, lw=1.4)
            ax.set(
                xlim=(-1.06 * size, 1.06 * size), ylim=(-1.06 * size, 1.06 * size), aspect="equal"
            )
            ax.set_axis_off()
        w = turn[n % frames]
        axes[0].plot(0.6 * np.cos(TURN), 0.6 * np.sin(TURN), color=GREY, lw=1)
        axes[0].plot([w.real], [w.imag], "o", color=INK, ms=9)
        axes[0].set_title("$w$")
        axes[1].set_title("$z$")
        for k, color in enumerate((BLUE, RUST, GREEN)):
            tail = sets[max(0, n - 45) : n + 1, k]
            axes[1].plot(tail.real, tail.imag, color=color, lw=2, alpha=0.6)
            axes[1].plot([sets[n, k].real], [sets[n, k].imag], "o", color=color, ms=10, mec=INK)
        mean = sets[n].mean()
        axes[1].plot([mean.real], [mean.imag], "*", color=GOLD, ms=15, mec=INK)
        return []

    return FuncAnimation(fig, draw, frames=range(0, 3 * frames, 2))


@figure(
    f"{NODE}-corner",
    node=NODE,
    caption="Найбільше значення $|f|$ на торі $|z_1|=r_1$, $|z_2|=r_2$ для $f=1+z_1-z_1z_2+2z_2^2$. Воно росте в обох напрямках, тому в бікрузі максимум завжди в куті, тобто на остові (зірка). У кулі (чверть круга) кута немає, і максимум може бути в будь-якій точці межі.",
)
def corner(rng):
    r = np.linspace(0, 1, 41)
    t = np.exp(1j * np.linspace(0, 2 * np.pi, 48, endpoint=False))
    a, b = np.meshgrid(t, t)
    top = np.array(
        [[np.abs(1 + p * a - p * q * a * b + 2 * q * q * b * b).max() for p in r] for q in r]
    )
    fig, ax = plt.subplots(figsize=(4.6, 4.0), layout="constrained")
    shade = ax.contourf(r, r, top, levels=12, cmap="YlGnBu")
    ax.contour(r, r, top, levels=12, colors=[INK], linewidths=0.4)
    ax.plot(np.cos(TURN[:61]), np.sin(TURN[:61]), color=RUST, lw=2.4)
    ax.plot([1], [1], "*", color=GOLD, ms=22, mec=INK, clip_on=False, zorder=5)
    ax.set(xlabel="$|z_1|$", ylabel="$|z_2|$", aspect="equal", xticks=[0, 1], yticks=[0, 1])
    fig.colorbar(shade, ax=ax, shrink=0.8, ticks=[1, 2, 3, 4, 5])
    return fig


@figure(
    f"{NODE}-hull",
    node=NODE,
    caption="Функція голоморфна в області, що є об'єднанням двох бікругів (сіре). Її степеневий ряд неодмінно збігається ще й на золотому шматку. Праворуч видно чому: в координатах $\\ln|z_\\nu|$ область збіжності мусить бути опуклою.",
)
def hull(rng):
    small, big = 0.35, 0.9
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.8), layout="constrained")
    x = np.linspace(small, big, 100)
    axes[0].fill_between([0, small, small, big], [big, big, small, small], color=GREY, lw=0)
    axes[0].fill_between(x, small, small * big / x, color=GOLD, alpha=0.75, lw=0)
    axes[0].plot([0, small, small, big, big], [big, big, small, small, 0], color=INK, lw=1.6)
    axes[0].plot(x, small * big / x, color=RUST, lw=2.4)
    axes[0].set(
        xlim=(0, 1.05),
        ylim=(0, 1.05),
        xlabel="$|z_1|$",
        ylabel="$|z_2|$",
        aspect="equal",
        xticks=[0, 1],
        yticks=[0, 1],
    )
    s, b, low = np.log(small), np.log(big), -2.6
    axes[1].fill_between([low, s, s, b], [b, b, s, s], low, color=GREY, lw=0)
    axes[1].fill_between(np.log(x), s, s + b - np.log(x), color=GOLD, alpha=0.75, lw=0)
    axes[1].plot([low, s, s, b, b], [b, b, s, s, low], color=INK, lw=1.6)
    axes[1].plot([s, b], [b, s], color=RUST, lw=2.4)
    axes[1].set(
        xlim=(low, 0.3),
        ylim=(low, 0.3),
        xlabel="$\\ln|z_1|$",
        ylabel="$\\ln|z_2|$",
        aspect="equal",
        xticks=[-2, 0],
        yticks=[-2, 0],
    )
    return fig


@figure(
    f"{NODE}-radii",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Спряжені радіуси ряду $\\frac1{1-z_1-z_2-z_1z_2}$. Ліворуч бікруги збіжності: кут прямокутника ковзає межею області. Праворуч та сама точка в логарифмах: межа опукла, і нормаль до неї показує, які саме коефіцієнти $c_{k_1k_2}$ визначають збіжність у цьому місці.",
)
def radii(rng):
    x, y = D.conjugate_radii(400)
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.8), layout="constrained")
    frames = 80

    def draw(n):
        s = 0.5 - 0.5 * np.cos(2 * np.pi * n / frames)
        r = 0.08 + 0.72 * s
        q = (1 - r) / (1 + r)
        for ax in axes:
            ax.clear()
        axes[0].fill_between(x, 0, y, color=PALE, lw=0)
        axes[0].plot(x, y, color=INK, lw=1.8)
        axes[0].fill([0, r, r, 0], [0, 0, q, q], color=BLUE, alpha=0.55, lw=0)
        axes[0].plot([r], [q], "o", color=RUST, ms=9, mec=INK)
        axes[0].set(
            xlim=(0, 1.05),
            ylim=(0, 1.05),
            xlabel="$r_1$",
            ylabel="$r_2$",
            aspect="equal",
            xticks=[0, 1],
            yticks=[0, 1],
        )
        u, v = np.log(x), np.log(y)
        axes[1].fill_between(u, -4, v, color=PALE, lw=0)
        axes[1].plot(u, v, color=INK, lw=1.8)
        a, b = np.log(r), np.log(q)
        normal = np.array([2 * r / (1 - r * r), 1.0])  # напрям (k₁, k₂)
        normal = normal / np.hypot(*normal)
        axes[1].plot(
            [a - 4 * normal[1], a + 4 * normal[1]],
            [b + 4 * normal[0], b - 4 * normal[0]],
            color=RUST,
            lw=1.4,
            ls="--",
        )
        axes[1].annotate(
            "",
            (a + 0.9 * normal[0], b + 0.9 * normal[1]),
            (a, b),
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2.2, "shrinkA": 0},
        )
        axes[1].plot([a], [b], "o", color=RUST, ms=9, mec=INK)
        axes[1].set(
            xlim=(-3.4, 1),
            ylim=(-3.4, 1),
            xlabel="$\\ln r_1$",
            ylabel="$\\ln r_2$",
            aspect="equal",
            xticks=[-3, 0],
            yticks=[-3, 0],
        )
        return []

    return FuncAnimation(fig, draw, frames=frames)


@figure(
    f"{NODE}-cones",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Та сама функція $\\frac1{1-z_1-z_2}$, два ряди. По горизонталі площина $z_1$, угору радіус збіжності за $z_2$. Кратний степеневий ряд збігається під синім конусом $1-|z_1|$. Згрупований за степенями $z_2$ — під усією лійкою $|1-z_1|$: він «бачить» лише справжню особливість у точці $z_1=1$.",
)
def cones(rng):
    fig = plt.figure(figsize=(5.8, 4.2))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    r, a = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 2 * np.pi, 61))
    x, y = r * np.cos(a), r * np.sin(a)
    ax.plot_surface(
        x,
        y,
        1 - r,
        color=BLUE,
        rcount=61,
        ccount=14,
        linewidth=0.2,
        edgecolor="#22334477",
        shade=True,
    )
    s, b = np.meshgrid(np.linspace(0, 2.1, 18), np.linspace(0, 2 * np.pi, 61))
    ax.plot_surface(
        1 + s * np.cos(b),
        s * np.sin(b),
        s,
        color=GOLD,
        alpha=0.28,
        rcount=61,
        ccount=18,
        linewidth=0.25,
        edgecolor="#8a6d1f88",
        shade=False,
    )
    ax.plot([1], [0], [0], "o", color=RUST, ms=9, mec=INK)
    ax.plot([0, 0], [0, 0], [0, 1.0], color=INK, lw=1.5)
    ax.set(xlim=(-1.1, 3.1), ylim=(-2.1, 2.1), zlim=(0, 2.1))
    ax.set_box_aspect((2, 2, 1), zoom=1.4)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(elev=18, azim=3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-smoothers",
    node=NODE,
    caption="Дванадцять однакових згладжувань, записані одним рівнянням. Ліворуч його полюси: мали б збігтися в точці $0{,}95$ (зірка), а округлення розкидало їх по колу, і частина вийшла за одиничне коло. Їхнє середнє стоїть на місці. Праворуч: дванадцять простих кроків (синє) й одне велике рівняння (іржаве).",
)
def smoothers(rng):
    fig, axes = plt.subplots(
        1, 2, figsize=(8.4, 3.6), gridspec_kw={"width_ratios": (1, 1.7)}, layout="constrained"
    )
    poles = D.true_poles(D.merged(0.95, 12), 0.95)
    axes[0].fill(np.cos(TURN), np.sin(TURN), color=PALE, lw=0)
    fine = np.linspace(-0.3, 0.3, 200)
    axes[0].plot(np.cos(fine), np.sin(fine), color=INK, lw=1.6)
    axes[0].plot(poles.real, poles.imag, "o", color=RUST, ms=8, mec=INK)
    axes[0].plot([0.95], [0], "*", color=GOLD, ms=18, mec=INK)
    axes[0].set(
        xlim=(0.8, 1.1), ylim=(-0.15, 0.15), aspect="equal", xticks=[0.8, 0.95, 1.1], yticks=[]
    )
    t = np.arange(420)
    x = np.where(t > 20, 1.0, 0.0) + 0.25 * rng.normal(size=len(t))
    axes[1].plot(t, x, color=GREY, lw=0.8)
    axes[1].plot(t, D.expanded(x, 0.95, 12), color=RUST, lw=2)
    axes[1].plot(t, D.cascade(x, 0.95, 12), color=BLUE, lw=2.4)
    axes[1].set(xlim=(0, 420), ylim=(-1.5, 3.2), xlabel="відлік")
    return fig


@figure(
    f"{NODE}-alignments",
    node=NODE,
    caption="Навмання взяті вирівнювання двох послідовностей довжиною $150$. Угору — на скільки літер перша випередила другу. Без штрафу за пропуск (іржаві) лінія тремтить на кожному кроці, у пари стає лише близько $30\\,\\%$ літер. Зі штрафом (сині) — довгі рівні ділянки, як у справжніх споріднених генах.",
)
def alignments(rng):
    fig, ax = plt.subplots(figsize=(7.4, 3.0), layout="constrained")
    for gap, color in ((1.0, RUST), (0.03, BLUE)):
        for _ in range(3):
            p = D.random_alignment(150, 150, rng, gap)
            ax.plot(p.sum(axis=1) / 2, p[:, 0] - p[:, 1], color=color, lw=1.6, alpha=0.85)
    ax.axhline(0, color=INK, lw=0.8, ls=":")
    ax.set(xlim=(0, 150), xlabel="місце в послідовностях", ylabel="зсув")
    return fig


@figure(
    f"{NODE}-gates",
    node=NODE,
    caption="Затримка ланцюжка з двома проміжними каскадами залежно від їхніх розмірів. Ліворуч звичайні координати: на іржавій ділянці функція не опукла, і метод Ньютона звідти йде геть. Праворуч ті самі розміри в логарифмах: функція опукла скрізь, тож спуск із будь-якого місця приходить до єдиного найкращого розміру (зірка).",
)
def gates(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.8), layout="constrained")
    load, wires = 1000.0, (3.0, 30.0)
    best = D.best_chain(2, load, wires)
    least = D.chain_delay(best, load, wires)
    levels = least * np.array([1.0001, 1.05, 1.15, 1.35, 1.7, 2.3, 3.2])
    for ax, axis in zip(axes, (np.linspace(1, 500, 400), np.geomspace(1, 900, 400)), strict=True):
        x, y = np.meshgrid(axis, axis)
        z = 3 + (x + wires[0]) + (y + wires[1]) / x + load / y
        ax.contourf(x, y, z, levels=levels, cmap="YlGnBu_r", alpha=0.85)
        ax.contour(x, y, z, levels=levels, colors=[INK], linewidths=0.5)
        ax.plot(*best, "*", color=GOLD, ms=17, mec=INK)
        ax.set_xlabel("розмір першого")
        if ax is axes[0]:
            ax.contourf(
                x,
                y,
                y**3 - 4 * (y + wires[1]) * load * x,
                levels=[0, 1e12],
                colors=[RUST],
                alpha=0.35,
            )
    axes[0].set(ylabel="розмір другого", xlim=(1, 120), ylim=(1, 500))
    axes[1].set(xscale="log", yscale="log")
    return fig


@figure(
    f"{NODE}-filters",
    node=NODE,
    caption="Відгук двовимірного фільтра на одну світлу точку в лівому верхньому куті (логарифмічна шкала). Зліва направо: $a=b=0{,}6$ зі сталою $c=-0{,}36$ — пляма гасне; $a=b=0{,}45$, $c=0$ — гасне повільно вздовж діагоналі; $a=b=0{,}6$, $c=0$ — росте, хоча кожен рядок і кожен стовпець окремо стійкі.",
)
def filters(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.2), layout="constrained")
    for ax, abc in zip(axes, ((0.6, 0.6, -0.36), (0.45, 0.45, 0.0), (0.6, 0.6, 0.0)), strict=True):
        h = np.abs(D.impulse(*abc, 48))
        shade = ax.imshow(np.maximum(h, 1e-6), cmap="YlOrRd", norm=LogNorm(1e-5, 1e6))
        ax.set(xticks=[], yticks=[])
    fig.colorbar(shade, ax=axes, shrink=0.85, ticks=[1e-4, 1, 1e4])
    return fig
