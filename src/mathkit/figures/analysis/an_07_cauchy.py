"""Гл. VII §2 Шварца (с. 332–343) — формули Коші: замкнені ланцюжки, гвинтова поверхня логарифма,
відновлення з контуру, похибка біля межі, спіраль Ешера, причинність, вигнутий контур Лапласа."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap, LogNorm

from mathkit.core import cauchy as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.07.02"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


def _blob(n: int = 361) -> np.ndarray:
    t = np.linspace(0, TAU, n)
    return np.exp(1j * t) * (1 + 0.18 * np.cos(2 * t + 0.6) + 0.1 * np.sin(3 * t)) * 0.95


@figure(
    f"{NODE}-closing",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Обходимо контур (ліворуч) і складаємо доданки f(z) dz один за одним (праворуч). Для z² (синя) ланцюжок повертається в початок: інтеграл нуль. Для спряження (іржава) не повертається: лишається 2i, помножене на площу. Для 1/z (зелена) лишається рівно 2πi, хоч контур кривий: заважає дірка в нулі.",
)
def closing(rng):
    p = _blob()
    fs = [(lambda z: 1.5 * z**2, BLUE), (np.conj, RUST), (lambda z: 1 / z, GREEN)]
    sums = [C.partial_integrals(f, p) for f, _ in fs]
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.0, 4.2), layout="constrained")
    left.plot(p.real, p.imag, color=GREY, lw=1.5)
    left.fill(p.real, p.imag, color=GREY, alpha=0.18, lw=0)
    left.plot(0, 0, "o", ms=8, mfc=PAPER, mec=INK, mew=1.6)
    left.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), aspect="equal")
    left.set_axis_off()
    (path,) = left.plot([], [], color=INK, lw=2.6)
    (dot,) = left.plot([], [], "o", color=INK, ms=8)
    right.axhline(TAU, color=GREEN, lw=0.9, ls=":")
    right.plot(0, 0, "o", color=INK, ms=6, zorder=5)
    lines = [
        (right.plot([], [], color=c, lw=2.2)[0], right.plot([], [], "o", color=c, ms=8)[0])
        for _, c in fs
    ]
    right.set(
        xlim=(-2.6, 2.6), ylim=(-1.0, 7.0), yticks=(0, TAU), aspect="equal", xticks=(-2, 0, 2)
    )
    right.set_yticklabels(["0", "2πi"])

    def draw(k):
        n = min(5 * k, 360)
        path.set_data(p[: n + 1].real, p[: n + 1].imag)
        dot.set_data([p[n].real], [p[n].imag])
        for s, (ln, d) in zip(sums, lines, strict=True):
            ln.set_data(s[: n + 1].real, s[: n + 1].imag)
            d.set_data([s[n].real], [s[n].imag])
        return []

    return FuncAnimation(fig, draw, frames=92)


@figure(
    f"{NODE}-helicoid",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Усі значення логарифма разом. Висота — уявна частина, тобто полярний кут. Обхід навколо нуля (чорна крива) піднімає на 2π і не повертає у вихідну точку. Вирізати з гвинта один неперервний шматок над усією проколотою площиною не можна.",
)
def helicoid(rng):
    fig = plt.figure(figsize=(4.8, 5.0))
    ax = fig.add_axes((-0.25, -0.2, 1.5, 1.4), projection="3d", computed_zorder=False)
    r, t = np.meshgrid(np.linspace(0.02, 1, 10), np.linspace(-2.5 * np.pi, 2.5 * np.pi, 121))
    shade = plt.get_cmap("twilight")((t / TAU) % 1)
    ax.plot_surface(
        r * np.cos(t),
        r * np.sin(t),
        t,
        facecolors=shade,
        rstride=1,
        cstride=1,
        lw=0,
        antialiased=False,
        shade=False,
        alpha=0.93,
    )
    s = np.linspace(-np.pi, np.pi, 100)
    ax.plot(0.72 * np.cos(s), 0.72 * np.sin(s), s + 0.12, color=INK, lw=3, zorder=5)
    for a in (-np.pi, np.pi):
        ax.plot([0.72 * np.cos(a)], [0.72 * np.sin(a)], [a + 0.12], "o", color=RUST, ms=8, zorder=6)
    ax.plot([-0.72, -0.72], [0, 0], [-np.pi, np.pi], color=RUST, lw=1.6, ls=":", zorder=6)
    ax.set_box_aspect((1, 1, 1.35), zoom=1.05)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(24, 6 * k)
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-spiral",
    node=NODE,
    caption="Однозв'язна область навколо нуля. Ліворуч — спіральна смуга: неперервний кут у ній є, він росте від 0 до 5π (колір). Праворуч — кільце: пройшовши коло, ми мали б повернутися до того самого кольору, а отримуємо на 2π більший. Стрибок неминучий.",
)
def spiral(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.6, 3.9), layout="constrained")
    t = np.linspace(0, 5 * np.pi, 700)
    mid = 0.28 + 0.6 * t / (5 * np.pi)
    w = np.linspace(-0.082, 0.082, 7)
    z = (mid[:, None] + w) * np.exp(1j * t[:, None])
    left.pcolormesh(
        z.real,
        z.imag,
        np.repeat(t[:, None], 7, 1),
        cmap="cividis",
        vmin=0,
        vmax=5 * np.pi,
        shading="gouraud",
        rasterized=True,
    )
    t2 = np.linspace(0, TAU, 300)
    z = np.linspace(0.45, 0.85, 7) * np.exp(1j * t2[:, None])
    m = right.pcolormesh(
        z.real,
        z.imag,
        np.repeat(t2[:, None], 7, 1),
        cmap="cividis",
        vmin=0,
        vmax=5 * np.pi,
        shading="gouraud",
        rasterized=True,
    )
    right.plot([0.45, 0.85], [0, 0], color=RUST, lw=3)
    for ax in (left, right):
        ax.plot(0, 0, "o", ms=8, mfc=PAPER, mec=INK, mew=1.6)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), aspect="equal")
        ax.set_axis_off()
    bar = fig.colorbar(m, ax=(left, right), shrink=0.75, ticks=[k * np.pi for k in range(6)])
    bar.ax.set_yticklabels(["0", "π", "2π", "3π", "4π", "5π"])
    return fig


@figure(
    f"{NODE}-cliff",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Інтеграл Коші як функція точки a. Значення f задано лише на контурі (чорна крива). Усередині інтеграл відтворює всю функцію, зовні тотожно дорівнює нулю. На самому контурі — обрив, його висота дорівнює f. Зображено дійсну частину для f(z) = 1.3 + z² − z/3.",
)
def cliff(rng):
    fig = plt.figure(figsize=(6.2, 4.0))
    ax = fig.add_axes((-0.25, -0.38, 1.5, 1.7), projection="3d", computed_zorder=False)

    def f(z):
        return (1.3 + z**2 - z / 3).real

    r, t = np.meshgrid(np.linspace(1, 1.75, 8), np.linspace(0, TAU, 91))
    ax.plot_surface(
        r * np.cos(t),
        r * np.sin(t),
        0 * r,
        color="#dfe3e6",
        lw=0,
        shade=False,
        alpha=0.9,
        rstride=1,
        cstride=1,
        zorder=1,
    )
    r, t = np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, TAU, 91))
    z = r * np.exp(1j * t)
    s = np.linspace(0, TAU, 91)
    edge = f(np.exp(1j * s))
    wall = np.linspace(0, 1, 2)[:, None]
    ax.plot_surface(
        np.cos(s) + 0 * wall,
        np.sin(s) + 0 * wall,
        edge * wall,
        color=GOLD,
        alpha=0.45,
        lw=0,
        shade=False,
        rstride=1,
        cstride=1,
        zorder=2,
    )
    val = f(z)
    ax.plot_surface(
        z.real,
        z.imag,
        val,
        facecolors=plt.get_cmap("cividis")((val - 0.4) / 2.4),
        rstride=1,
        cstride=1,
        lw=0,
        shade=False,
        zorder=3,
        antialiased=False,
    )
    ax.plot(np.cos(s), np.sin(s), edge, color=INK, lw=2.8, zorder=4)
    ax.set(zlim=(0, 2.8))
    ax.set_box_aspect((1, 1, 0.6), zoom=1.05)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(27, 6 * k)
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-nodes",
    node=NODE,
    caption="Функцію exp(z)·cos 3z відновлено з 24 точок на колі. Колір — похибка, шкала логарифмічна. Ліворуч сама формула Коші: в центрі дванадцять правильних цифр, біля контуру жодної. Праворуч ту саму суму поділено на суму для сталої функції 1. Похибка впала всюди.",
)
def nodes(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.7), layout="constrained")
    n = 24
    node = C.circle(n)

    def f(z):
        return np.exp(z) * np.cos(3 * z)

    r, t = np.meshgrid(1 - np.geomspace(1, 1e-3, 90) + 1e-3, np.linspace(0, TAU, 361))
    z = 0.999 * r * np.exp(1j * t)
    for ax, rule in zip(axes, (C.cauchy_sum, C.barycentric), strict=True):
        err = np.maximum(abs(rule(f(node), node, z) - f(z)), 1e-16)
        m = ax.pcolormesh(
            z.real,
            z.imag,
            err,
            norm=LogNorm(1e-16, 1e1),
            cmap="cividis",
            shading="gouraud",
            rasterized=True,
        )
        ax.plot(node.real, node.imag, "o", color=RUST, ms=5, clip_on=False)
        ax.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), aspect="equal")
        ax.set_axis_off()
    fig.colorbar(m, ax=axes, shrink=0.8, ticks=[1e-16, 1e-12, 1e-8, 1e-4, 1])
    return fig


@figure(
    f"{NODE}-escher",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Ліворуч картинка, всередині якої така сама, зменшена в 16 разів. Праворуч — вона ж після z → z^β: вкладені рами злилися в одну спіраль. Кути збережено, тому в кожному дрібному місці картинка неспотворена. Обійшовши центр, опиняємося на рівень глибше. Так улаштована «Картинна галерея» Ешера.",
)
def escher(rng):
    factor = 16.0
    n = 420
    x = np.linspace(-1, 1, n)
    z = x[None, :] + 1j * x[::-1, None] + 1e-9 * (1 + 1j)
    cmap = ListedColormap(["#a9cbe0", "#7a9a5e", "#5f7f49", "#e3b23c", "#e9dcc3", RUST, "#33302c"])
    fig = plt.figure(figsize=(8.0, 4.0))
    axes = [fig.add_axes((0.005 + 0.5 * k, 0.01, 0.49, 0.98)) for k in range(2)]
    show = [
        ax.imshow(np.zeros((n, n)), cmap=cmap, vmin=-0.5, vmax=6.5, interpolation="antialiased")
        for ax in axes
    ]
    for ax in axes:
        ax.set_axis_off()

    def draw(k):
        s = 1 - k / 60
        show[0].set_data(C.picture(z * factor**s, factor))
        show[1].set_data(C.escher(z, factor, s))
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-causal",
    node=NODE,
    caption="Ліворуч: відгук речовини на поштовх у момент 0 — до поштовху нуль. Посередині: поглинання залежно від частоти, два резонанси. Праворуч: заломлення. Точки обчислено лише за графіком поглинання, крива — точна. Там, де світло поглинається, хід заломлення обертається: це аномальна дисперсія.",
)
def causal(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 2.9), layout="constrained")
    par = ([1.0, 0.8], [2.0, 5.0], [0.3, 0.5])
    t = np.linspace(-6, 22, 900)
    axes[0].plot(t, sum(C.response(t, *p) for p in zip(*par, strict=True)), color=INK, lw=1.8)
    axes[0].axvspan(-6, 0, color=GREY, alpha=0.3, lw=0)
    axes[0].set(xlabel="час", xlim=(-6, 22), xticks=(0, 10, 20), yticks=(0,))
    w = np.arange(1, 8001) * 0.005
    chi = C.oscillators(w, *par)
    kk = C.dispersion(w, chi.imag)
    keep = w <= 8
    axes[1].fill_between(w[keep], chi.imag[keep], color=RUST, alpha=0.3, lw=0)
    axes[1].plot(w[keep], chi.imag[keep], color=RUST, lw=1.8)
    axes[2].axhline(0, color=GREY, lw=0.8)
    axes[2].plot(w[keep], chi.real[keep], color=BLUE, lw=1.8)
    some = slice(20, 1600, 45)
    axes[2].plot(w[some], kk[some], "o", color=INK, ms=4.5)
    for ax in axes[1:]:
        ax.set(xlabel="частота", xlim=(0, 8), xticks=(0, 2, 5, 8), yticks=(0, 1))
    return fig


@figure(
    f"{NODE}-contour",
    node=NODE,
    caption="Обернення перетворення Лапласа. Ліворуч: колір — модуль підінтегральної функції (темне — мале), білий розріз — від'ємна піввісь. Уздовж прямої (синя) функція спадає повільно й коливається. Парабола (іржава, 16 вузлів) обходить розріз і одразу пірнає в темне. Праворуч похибка: для прямої та для параболи.",
)
def contour(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.6, 3.8), layout="constrained")
    t, depth, n = 0.5, 1.0, 8

    def image(s):
        return C.heated_wall(s, depth)

    x, y = np.meshgrid(np.linspace(-45, 12, 300), np.linspace(-45, 45, 300))
    s = x + 1j * (y + 1e-6)
    left.pcolormesh(
        x,
        y,
        abs(np.exp(s * t) * image(s)),
        norm=LogNorm(1e-10, 1e2),
        cmap="cividis",
        shading="gouraud",
        rasterized=True,
    )
    left.plot([-45, 0], [0, 0], color="white", lw=2.4)
    left.plot([2, 2], [-45, 45], color=BLUE, lw=2.6)
    u = np.linspace(-3, 3, 300)
    p = C.parabola(n, t, u)
    q = C.parabola(n, t, (np.arange(-n, n) + 0.5) * 3 / n)
    left.plot(p.real, p.imag, color=RUST, lw=2)
    left.plot(q.real, q.imag, "o", color=RUST, mec="white", ms=6)
    left.set(xlim=(-45, 12), ylim=(-45, 45), xticks=(-40, -20, 0), yticks=(-40, 0, 40))
    exact = math.erfc(depth / (2 * math.sqrt(t)))
    ns = np.array([1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 25, 50, 100, 200, 400])
    right.loglog(
        2 * ns, [abs(C.invert_line(image, t, k) - exact) for k in ns], "o-", color=BLUE, ms=5
    )
    ms = ns[ns <= 14]
    right.loglog(
        2 * ms, [abs(C.invert_parabola(image, t, k) - exact) for k in ms], "o-", color=RUST, ms=5
    )
    right.set(xlabel="кількість вузлів", ylabel="похибка", ylim=(1e-15, 10))
    return fig
