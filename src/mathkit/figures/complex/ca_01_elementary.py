"""Шабат, ч. 1, §3, пп. 11–13 і задачі — функція Жуковського, експонента, синус і тангенс, гіперболічні комплексні
числа, перестановка ряду; дерево на площині Лобачевського."""

from __future__ import annotations

import colorsys
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import PolyCollection
from matplotlib.patches import Circle

from mathkit.core import elementary_maps as E
from mathkit.core import mobius as M
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.01.03"
GREY = "#bbbbbb"
PALE = "#e6e1d3"
LIGHT = "#fbfaf5"


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _ease(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def _xy(z) -> np.ndarray:
    return np.stack([np.real(z), np.imag(z)], -1)


def _cells(us, vs, n: int = 14):
    """Межі клітинок прямокутної сітки (дрібно розбиті) і їхні кольори в шаховому порядку."""
    s = np.linspace(0, 1, n)
    out, tint = [], []
    for j in range(len(us) - 1):
        for k in range(len(vs) - 1):
            a, b, c, d = us[j], us[j + 1], vs[k], vs[k + 1]
            u = np.r_[a + (b - a) * s, np.full(n, b), b + (a - b) * s, np.full(n, a)]
            v = np.r_[np.full(n, c), c + (d - c) * s, np.full(n, d), d + (c - d) * s]
            out.append(u + 1j * v)
            tint.append(PALE if (j + k) % 2 else LIGHT)
    return out, tint


def _net(ax, cells, tint, f=lambda z: z, lw=0.9):
    return ax.add_collection(
        PolyCollection([_xy(f(z)) for z in cells], facecolors=tint, edgecolors=BLUE, lw=lw)
    )


@figure(
    f"{NODE}-zhukovsky",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Функція Жуковського $\\frac12\\bigl(z+\\frac1z\\bigr)$ сплющує зовнішність круга в зовнішність відрізка $[-1,1]$: кола стають еліпсами, промені — гіперболами зі спільними фокусами $\\pm1$. Праворуч коло, що охоплює відрізок і проходить через $1$, перетворюється на профіль крила: у точці $1$ кути подвоюються, і гладке коло дістає гостру кромку.",
)
def zhukovsky(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.0), layout="constrained")
    cells, tint = _cells(np.linspace(0, 1.05, 5), np.arange(17) * np.pi / 8)
    ring = [np.exp(z) for z in cells]
    net = _net(a, ring, tint)
    core = a.plot([], [], color=INK, lw=3, zorder=5)[0]
    a.plot([-1, 1], [0, 0], "o", color=RUST, ms=5, zorder=6)
    t = np.exp(1j * np.linspace(0, 2 * np.pi, 721))
    centre = -0.1 + 0.16j
    wing = centre + abs(1 - centre) * t
    body = b.fill([0], [0], facecolor=PALE, edgecolor=INK, lw=2.2, zorder=3)[0]
    levels = [centre + abs(1 - centre) * r * t for r in (1.15, 1.35, 1.6)]
    around = [b.plot([], [], color=BLUE, lw=1.0)[0] for _ in levels]
    b.plot([-1, 1], [0, 0], "o", color=RUST, ms=5, zorder=6)
    _bare(a, (-3.0, 3.0), (-2.9, 2.9))
    _bare(b, (-2.1, 2.1), (-2.0, 2.0))

    def draw(k):
        s = _ease((k - 10) / 55) - _ease((k - 85) / 40)

        def f(z):  # s = 0: тотожне; s = 1: Жуковський; точки ±1 стоять
            return (z + s / z) / (1 + s)

        net.set_verts([_xy(f(z)) for z in ring])
        core.set_data(*_xy(f(t)).T)
        body.set_xy(_xy(f(wing)))
        for line, z in zip(around, levels, strict=True):
            line.set_data(*_xy(f(z)).T)
        return []

    return FuncAnimation(fig, draw, frames=130)


@figure(
    f"{NODE}-exp",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Експонента згортає смугу $0<\\operatorname{Im}z<2\\pi$ у площину: показано $\\frac{e^{sz}-1}s$, $s$ від $0$ до $1$. Горизонтальні прямі стають променями, вертикальні відрізки — колами. Нижній край смуги (іржа) і верхній (зелений) сходяться на одному промені: точки, що відрізняються на $2\\pi i$, склеюються.",
)
def exponential(rng):
    fig, ax = plt.subplots(figsize=(5.4, 6.0), layout="constrained")
    cells, tint = _cells(np.linspace(-2.4, 1.2, 10), np.linspace(0, 2 * np.pi, 13))
    net = _net(ax, cells, tint)
    x = np.linspace(-2.4, 1.2, 80)
    low = ax.plot([], [], color=RUST, lw=3, zorder=5)[0]
    top = ax.plot([], [], color=GREEN, lw=3, zorder=4)[0]
    _bare(ax, (-6.1, 3.0), (-3.5, 6.8))

    def draw(k):
        s = _ease((k - 10) / 65) - _ease((k - 95) / 45)
        net.set_verts([_xy(E.unroll(z, s)) for z in cells])
        low.set_data(*_xy(E.unroll(x + 0j, s)).T)
        top.set_data(*_xy(E.unroll(x + 2j * np.pi, s)).T)
        return []

    return FuncAnimation(fig, draw, frames=142)


@figure(
    f"{NODE}-nets",
    node=NODE,
    caption="Синус переводить півсмугу шириною $\\pi$ на верхню півплощину: дно лягає на $[-1,1]$, бічні стінки — на промені, де $\\sin z$ дійсний і більший за одиницю. Тангенс переводить смугу шириною $\\frac\\pi2$ на круг; обидва її нескінченні кінці стягуються в точки $\\pm i$ (на рисунку смугу обрізано).",
)
def nets(rng):
    fig, axes = plt.subplots(
        1, 4, figsize=(10.8, 3.2), layout="constrained", width_ratios=(1, 1.7, 0.8, 1.2)
    )
    a, b, c, d = axes
    cells, tint = _cells(np.linspace(-np.pi / 2, np.pi / 2, 9), np.linspace(0, 1.75, 6))
    _net(a, cells, tint)
    _net(b, cells, tint, E.chain(*E.sine_steps()))
    y = np.linspace(0, 1.75, 40)
    x = np.linspace(-np.pi / 2, np.pi / 2, 60)
    for side, tone in ((-1, GREEN), (1, RUST)):
        edge = side * np.pi / 2 + 1j * y
        a.plot(edge.real, edge.imag, color=tone, lw=3)
        b.plot(np.sin(edge).real, np.sin(edge).imag, color=tone, lw=3)
    a.plot(x, 0 * x, color=INK, lw=3)
    b.plot(np.sin(x), 0 * x, color=INK, lw=3)
    _bare(a, (-1.7, 1.7), (-0.1, 1.85))
    _bare(b, (-3.1, 3.1), (-0.1, 3.05))
    cells, tint = _cells(np.linspace(-np.pi / 4, np.pi / 4, 7), np.linspace(-1.57, 1.57, 13))
    _net(c, cells, tint)
    _net(d, cells, tint, E.chain(*E.tangent_steps()))
    y = np.linspace(-1.57, 1.57, 80)
    for side, tone in ((-1, GREEN), (1, RUST)):
        edge = side * np.pi / 4 + 1j * y
        c.plot(edge.real, edge.imag, color=tone, lw=3)
        d.plot(np.tan(edge).real, np.tan(edge).imag, color=tone, lw=3)
    d.plot([0, 0], [-1, 1], "o", color=INK, ms=5)
    _bare(c, (-0.95, 0.95), (-1.7, 1.7))
    _bare(d, (-1.1, 1.1), (-1.1, 1.1))
    for ax, name in zip(axes, ("$z$", "$\\sin z$", "$z$", "$\\mathrm{tg}\\,z$"), strict=True):
        ax.set_title(name, fontsize=13)
    return fig


@figure(
    f"{NODE}-relief",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рельєф $|\\cos z|$, колір — аргумент. Уздовж дійсної осі (чорна лінія) — звичні хвилі заввишки $1$. Щойно відходимо вбік, поверхня росте як $\\frac12e^{|y|}$. Долини торкаються нуля лише в дійсних точках $\\frac\\pi2+\\pi n$: нових нулів у комплексній площині косинус не має.",
)
def relief(rng):
    fig = plt.figure(figsize=(6.8, 4.8), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    x, y = np.meshgrid(np.linspace(-1.5 * np.pi, 1.5 * np.pi, 140), np.linspace(-1.9, 1.9, 70))
    w = np.cos(x + 1j * y)
    hue = (np.angle(w) / (2 * np.pi)) % 1
    paint = np.array([colorsys.hls_to_rgb(t, 0.63, 0.42) for t in hue.ravel()]).reshape(
        *hue.shape, 3
    )
    ax.plot_surface(
        x,
        y,
        np.abs(w),
        facecolors=paint,
        rstride=1,
        cstride=1,
        lw=0,
        antialiased=False,
        shade=False,
    )
    s = np.linspace(-1.5 * np.pi, 1.5 * np.pi, 300)
    ax.plot(s, 0 * s, np.abs(np.cos(s)) + 0.03, color=INK, lw=2.4, zorder=10)
    ax.set(xlabel="$x$", ylabel="$y$", zlim=(0, 3.4), yticks=[-1, 0, 1])
    ax.set_xticks([-np.pi, 0, np.pi], ["$-\\pi$", "0", "$\\pi$"])
    ax.set_box_aspect((3 * np.pi, 5.0, 3.6))
    ax.view_init(34, -62)
    return spin(fig, frames=90, sweep=70, rock=True)


@figure(
    f"{NODE}-split",
    node=NODE,
    caption="Числа з $i^2=+1$. Угорі праворуч образ ромба $|x|+|y|\\le1{,}2$ при $z*z$: площину складено вчетверо, і вона лягає в чверть між прямими $v=\\pm u$. Унизу $e^{*z}$ — та сама чверть, але без склеювання: періоду немає. $\\sin^*z$ не виходить за межі квадратика, на відміну від справжнього комплексного синуса.",
)
def split(rng):
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 7.0), layout="constrained")
    us = np.linspace(-1.2, 1.2, 9)
    # клітинки вздовж p = x + y, q = x − y: у цих координатах множення покомпонентне
    cells, tint = _cells(us, us)
    turned = [E.split_join(z.real, z.imag) for z in cells]
    laws = (
        ("$z$", lambda z: z, 0.0, 1.35),
        ("$z*z$", lambda z: E.split_product(z, z), 0.65, 0.9),
        ("$e^{*z}$", lambda z: E.split_lift(np.exp, z), 1.6, 1.9),
        ("$\\sin^*z$", lambda z: E.split_lift(np.sin, 2.2 * z), 0.0, 1.2),
    )
    for ax, (name, f, middle, reach) in zip(axes.flat, laws, strict=True):
        _net(ax, turned, tint, f, lw=0.8)
        ax.plot([-9, 9], [-9, 9], color=RUST, lw=1.4, ls="--")
        ax.plot([-9, 9], [9, -9], color=RUST, lw=1.4, ls="--")
        ax.set_title(name, fontsize=14)
        _bare(ax, (middle - reach, middle + reach), (-reach, reach))
    return fig


@figure(
    f"{NODE}-rearrange",
    node=NODE,
    caption="Ряд $\\sum(-1)^n\\bigl(\\frac1{\\sqrt n}+\\frac i{n\\sqrt n}\\bigr)$ збігається умовно (чорна точка — його сума). Переставляючи члени, можна дістати будь-яку точку горизонтальної прямої через цю суму, але жодної поза нею: ряд уявних частин збігається абсолютно, і перестановки його не змінюють. Кольорові ламані — часткові суми трьох перестановок.",
)
def rearrange(rng):
    fig, ax = plt.subplots(figsize=(7.6, 3.4), layout="constrained")
    n = np.arange(1, 400_001)
    terms = (-1.0) ** n * (1 / np.sqrt(n) + 1j / n**1.5)
    whole = complex(np.cumsum(terms)[-2:].mean())
    ax.axhline(whole.imag, color=GREY, lw=5, zorder=1)
    for goal, tone in ((-2.0, BLUE), (0.7, RUST), (2.2, GREEN)):
        s = E.rearrange_to(terms, goal, 1500)
        ax.plot(np.r_[0, s.real], np.r_[0, s.imag], color=tone, lw=0.7, alpha=0.75)
        ax.plot(goal, whole.imag, "o", color=tone, ms=8, mec=INK, mew=0.7, zorder=5)
    ax.plot(whole.real, whole.imag, "o", color=INK, ms=7, zorder=5)
    ax.set(xlabel="дійсна частина", ylabel="уявна частина")
    return fig


def _tree(levels: int, edge: float):
    """Трійкове дерево з ребрами сталої довжини edge на площині Лобачевського; (батько, дитина, рівень)."""
    step = math.tanh(edge / 2)
    out, front = [], [(0j, None)]
    for level in range(levels):
        nxt = []
        for z, parent in front:
            back = np.angle(M.apply(M.disk_map(z), parent)) if parent is not None else 0.0
            turns = [2 * np.pi * k / 4 for k in (range(4) if parent is None else (1, 2, 3))]
            for t in turns:
                w = complex(M.apply(np.linalg.inv(M.disk_map(z)), step * np.exp(1j * (back + t))))
                out.append((z, w, level))
                nxt.append((w, z))
        front = nxt
    return out


@figure(
    f"{NODE}-tree",
    node=NODE,
    caption="Дерево, у якому кожен вузол має чотирьох сусідів. Ліворуч на звичайній площині з рівними ребрами гілки вже на третьому кроці налазять одна на одну. Праворуч те саме дерево на площині Лобачевського, теж із рівними ребрами: місця вистачає всім, бо довжина кола росте з радіусом експоненційно.",
)
def tree(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.3), layout="constrained")
    tones = (INK, BLUE, RUST, GREEN, PURPLE, GOLD)
    front = [(0j, None)]
    for level in range(5):
        nxt = []
        for z, way in front:
            for t in range(4) if way is None else (-1, 0, 1):
                angle = np.pi / 2 * t if way is None else way + t * np.pi / 3
                w = z + np.exp(1j * angle)
                a.plot(
                    [z.real, w.real],
                    [z.imag, w.imag],
                    color=tones[level],
                    lw=1.6 - 0.22 * level,
                    alpha=0.8,
                )
                nxt.append((w, angle))
        front = nxt
    _bare(a, (-5.3, 5.3), (-5.2, 5.2))
    b.add_patch(Circle((0, 0), 1, facecolor=PALE, alpha=0.5, edgecolor=INK, lw=1.2))
    s = np.linspace(0, 1, 12)
    for z, w, level in _tree(6, M.tree_edge(4)):
        m = M.disk_map(z)
        arc = M.apply(np.linalg.inv(m), s * complex(M.apply(m, w)))
        b.plot(arc.real, arc.imag, color=tones[level], lw=1.8 - 0.25 * level)
    _bare(b, (-1.03, 1.03), (-1.03, 1.03))
    return fig
