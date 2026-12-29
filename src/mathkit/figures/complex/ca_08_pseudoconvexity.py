"""Шабат, ч. 2, §8 — псевдоопуклість: принцип неперервності, форма Леві, середнє по колу; затримки,
квантова швидкість, передбачення сигналу, сідла."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import pseudoconvexity as P
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.08.08"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
A = np.array([[-0.5, -0.3], [0.4, 0.1]])
B = np.array([[[-0.4, -0.1], [0, -0.3]], [[0.2, -0.4], [-0.1, 0]]])


@figure(
    f"{NODE}-discs",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Принцип неперервності. Область — усе, що нижче від поверхні. Ліворуч межа прогнута вниз: аналітичний диск (золотий) підіймається всередині області й торкається межі *серединою*, а край лишається всередині; отже, функції продовжуються за межу. Праворуч межа — купол: край диска (іржаве) виходить назовні раніше за середину, і нічого продовжити не можна.",
)
def discs(rng):
    r, t = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 2 * np.pi, 61))
    x, y = r * np.cos(t), r * np.sin(t)
    fig = plt.figure(figsize=(7.6, 3.7))
    fig.subplots_adjust(0, 0, 1, 1, wspace=0)
    axes = [fig.add_subplot(1, 2, k + 1, projection="3d", computed_zorder=False) for k in range(2)]

    def draw(n):
        level = -0.95 * (0.5 + 0.5 * np.cos(2 * np.pi * n / 90))
        for ax, sign in zip(axes, (1, -1), strict=True):
            ax.clear()
            wall = 0.75 * sign * r**2
            out = 0.7 * r
            disc = level + 0 * r
            low = {"color": GOLD, "linewidth": 0, "shade": False, "antialiased": False}
            inside = disc <= 0.75 * sign * out**2 + 1e-9
            colors = np.where(
                inside[..., None],
                plt.matplotlib.colors.to_rgba(GOLD),
                plt.matplotlib.colors.to_rgba(RUST),
            )
            first, second = (0, 1) if sign > 0 else (1, 0)
            for part in (first, second):
                if part == 0:
                    ax.plot_surface(
                        0.7 * x,
                        0.7 * y,
                        disc,
                        facecolors=colors,
                        **{k: v for k, v in low.items() if k != "color"},
                    )
                else:
                    ax.plot_surface(
                        x,
                        y,
                        wall,
                        color=BLUE,
                        alpha=0.4,
                        linewidth=0.2,
                        edgecolor="#55555555",
                        shade=False,
                    )
            ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 0.8))
            ax.set_box_aspect((2, 2, 1.7), zoom=1.45)
            ax.view_init(elev=14, azim=30)
            ax.set_axis_off()
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-prism",
    node=NODE,
    caption="Чому функція, голоморфна біля двох граней нескінченної призми (сині), продовжується на всю призму. Дійсний переріз: криві $z_2=\\alpha z_1^2+\\lambda$ спираються краями на грані й, зростаючи від кута, замітають увесь трикутник.",
)
def prism(rng):
    fig, ax = plt.subplots(figsize=(4.8, 3), layout="constrained")
    ax.fill([0, 1, -1], [0, 1, 1], color=PALE)
    ax.plot([-1, 0, 1], [1, 0, 1], color=BLUE, lw=5, solid_joinstyle="round")
    alpha = 0.4
    for lam in np.linspace(0.05, 0.6, 10):
        end = (1 - np.sqrt(1 - 4 * alpha * lam)) / (2 * alpha)
        x = np.linspace(-end, end, 60)
        ax.plot(x, alpha * x**2 + lam, color=GOLD, lw=1.8)
    ax.plot([0.3], [alpha * 0.09 + 0.6], "o", color=RUST, ms=10, mec=INK)
    ax.set(aspect="equal", xlim=(-1.05, 1.05), ylim=(-0.05, 1.06))
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-mean",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Субгармонічна — не означає опукла. Поверхня $u=x^2-\\frac{y^2}2$ в одному напрямку вгнута, але середнє по колу (золота площина) завжди вище за значення в центрі (іржава точка): те, що втрачено вздовж $y$, з надлишком повернено вздовж $x$.",
)
def mean(rng):
    x, y = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 41))
    fig = plt.figure(figsize=(4.8, 4.2))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    ax.plot_surface(
        x, y, x**2 - y**2 / 2, cmap="YlGnBu", alpha=0.75, linewidth=0.2, edgecolor="#55555544"
    )
    t = np.linspace(0, 2 * np.pi, 120)
    r = 0.8
    level = r * r / 4
    ax.plot(
        r * np.cos(t),
        r * np.sin(t),
        r * r * (np.cos(t) ** 2 - np.sin(t) ** 2 / 2),
        color=INK,
        lw=2.6,
    )
    q, s = np.meshgrid(t, [0, r])
    ax.plot_surface(
        s * np.cos(q),
        s * np.sin(q),
        0 * q + level,
        color=GOLD,
        alpha=0.55,
        linewidth=0,
        shade=False,
    )
    ax.plot([0, 0], [0, 0], [0, level], color=RUST, lw=2.4)
    ax.scatter([0], [0], [0], color=RUST, s=70, edgecolor=INK, depthshade=False)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-0.5, 1))
    ax.set_box_aspect((2, 2, 1.4), zoom=1.12)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=24, azim=3.6 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-delays",
    node=NODE,
    caption="Система з двома зворотними зв'язками. Ліворуч: як гаснуть коливання без затримок (синє) і як ростуть, коли затримки $0$ та $1$ кроки (іржаве). Праворуч: спектральний радіус $A+z_1B_1+z_2B_2$ на торі; у золотій зоні він більший за $1$. Точка $z_1=z_2=1$ (синя) — система без затримок.",
)
def delays(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.7), layout="constrained")
    start = np.array([1.0, 0.5])
    for tau, color in (((0, 1), RUST), ((0, 0), BLUE)):
        axes[0].plot(P.run(P.with_delays(A, B, tau), start, 40)[:, 0], color=color, lw=2)
    axes[0].set(xlim=(0, 40), xlabel="крок")
    rho = np.roll(P.torus_radius(A, B, 80), (40, 40), axis=(0, 1))
    t = np.linspace(-np.pi, np.pi, 80, endpoint=False)
    axes[1].contourf(t, t, rho.T, levels=np.linspace(0.3, 1, 15), cmap="YlGnBu", extend="min")
    axes[1].contourf(t, t, rho.T, levels=[1, 2], colors=[GOLD])
    axes[1].plot([0], [0], "o", color=BLUE, ms=10, mec=INK)
    ticks = {"ticks": [-np.pi, 0, np.pi], "labels": ["$-\\pi$", "0", "$\\pi$"]}
    axes[1].set_xticks(**ticks)
    axes[1].set_yticks(**ticks)
    axes[1].set(aspect="equal", xlabel="$\\arg z_1$", ylabel="$\\arg z_2$")
    return fig


@figure(
    f"{NODE}-speed",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Стан кубіта — точка сфери. Обидва поля однаково сильні. Синє спрямовано поперек, і стан іде найкоротшою дугою від полюса до полюса. Іржаве нахилено на $45^\\circ$: стан іде повільніше й до другого полюса взагалі не потрапляє.",
)
def speed(rng):
    fig = plt.figure(figsize=(4.4, 4.4))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 37), np.linspace(0, np.pi, 19))
    ax.plot_surface(
        np.sin(v) * np.cos(u),
        np.sin(v) * np.sin(u),
        np.cos(v),
        color=PALE,
        alpha=0.35,
        linewidth=0.2,
        edgecolor="#88888866",
        shade=False,
    )
    times = np.linspace(0, np.pi, 91)
    lines = []
    for axis, color in (((1, 0, 0), BLUE), ((np.sqrt(0.5), 0, np.sqrt(0.5)), RUST)):
        q = P.bloch(P.evolve(np.tensordot(axis, P.PAULI, 1) / 2, np.array([1, 0j]), times))
        (line,) = ax.plot([], [], [], color=color, lw=3.4)
        (dot,) = ax.plot([], [], [], "o", color=color, ms=10, mec=INK)
        lines.append((q, line, dot))
    ax.scatter([0, 0], [0, 0], [1, -1], color=INK, s=30)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=1.45)
    ax.set_axis_off()

    def draw(n):
        k = min(n, 90) + 1
        for q, line, dot in lines:
            line.set_data_3d(*q[:k].T)
            dot.set_data_3d(*q[k - 1 : k].T)
        ax.view_init(elev=14, azim=-65 + 25 * np.sin(2 * np.pi * n / 110))
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-forecast",
    node=NODE,
    caption="Ліворуч спектр сигналу (логарифмічна шкала): середнє арифметичне (сіре) — це його потужність, середнє геометричне (золоте) — найменша можлива похибка прогнозу. Праворуч похибка найкращого лінійного прогнозу за $p$ минулими значеннями: спадає до золотої лінії й нижче не піде.",
)
def forecast(rng):
    t = 2 * np.pi * np.arange(4096) / 4096
    s = P.spectrum(t)
    bound = P.geometric_mean(s)
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.5), layout="constrained")
    axes[0].semilogy(t[:2049], s[:2049], color=BLUE, lw=2.2)
    axes[0].axhline(s.mean(), color=GREY, lw=2)
    axes[0].axhline(bound, color=GOLD, lw=2.6)
    axes[0].set(xlim=(0, np.pi), xlabel="частота", ylabel="спектр")
    order = [0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32]
    axes[1].plot(
        order, [P.prediction_error(s, range(1, p + 1)) for p in order], "o-", color=BLUE, lw=2
    )
    axes[1].axhline(bound, color=GOLD, lw=2.6)
    axes[1].set(ylim=(0, None), xlabel="скільки минулих значень, $p$", ylabel="похибка прогнозу")
    return fig


@figure(
    f"{NODE}-saddles",
    node=NODE,
    caption="Усі критичні точки восьми випадкових функцій $|f_1|^2+|f_2|^2+\\varepsilon|z|^2$ від двох комплексних (чотирьох дійсних) змінних: у скількох напрямках із чотирьох функція спадає. Трьох і чотирьох не буває ніколи (іржава зона). Самоперевірка повноти: $32-26+2=8$, по одиниці на функцію.",
)
def saddles(rng):
    count = np.zeros(5, dtype=int)
    for k in range(8):
        e = P.Energy(np.random.default_rng(k))
        for q in e.critical_points(np.random.default_rng(k + 100), 400):
            count[(np.linalg.eigvalsh(e.hessian(q)) < 0).sum()] += 1
    fig, ax = plt.subplots(figsize=(5.6, 3.2), layout="constrained")
    ax.axvspan(2.5, 4.5, color=RUST, alpha=0.15, lw=0)
    ax.bar(range(5), count, color=BLUE, width=0.6)
    for k, c in enumerate(count):
        ax.text(k, c + 0.5, str(c), ha="center")
    ax.set(
        xlim=(-0.5, 4.5),
        ylim=(0, 1.15 * count.max()),
        xlabel="напрямків униз",
        ylabel="критичних точок",
        xticks=range(5),
    )
    return fig
