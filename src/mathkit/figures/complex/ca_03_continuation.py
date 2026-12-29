"""Шабат, ч. 1, §7 — аналітичне продовження: рельєф гамма-функції, накладання області на себе, ланцюжок кругів,
радіус уздовж шляху, гомотопія через особливу точку; порожнина, композит, порядок похідної, пластини Казимира."""

from __future__ import annotations

import colorsys
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Rectangle
from scipy.special import gamma

from mathkit.core import continuation as C
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.03.07"
GREY = "#bbbbbb"
PALE = "#e6e1d3"


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _ease(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def _paint(angle, light=0.63, rich=0.42):
    hue = (np.asarray(angle) / (2 * np.pi)) % 1
    return np.array([colorsys.hls_to_rgb(t, light, rich) for t in hue.ravel()]).reshape(
        *hue.shape, 3
    )


@figure(
    f"{NODE}-gamma",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рельєф $|\\Gamma(z)|$, колір — аргумент. Інтеграл Ейлера визначає лише праву частину, за синьою лінією $\\operatorname{Re}z=0$. Усе ліворуч — продовження: ланцюжок полюсів у точках $0,-1,-2,\\dots$, що тоншають, бо лишки $\\frac{(-1)^k}{k!}$ швидко зменшуються.",
)
def gamma_relief(rng):
    fig = plt.figure(figsize=(6.8, 4.8), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    top = 5.0
    x, y = np.meshgrid(np.linspace(-3.7, 4.0, 232), np.linspace(-2, 2, 90))
    w = gamma(x + 1j * y)
    h = np.minimum(np.abs(w), top)
    ax.plot_surface(
        x,
        y,
        h,
        facecolors=_paint(np.angle(w)),
        rstride=1,
        cstride=1,
        lw=0,
        antialiased=False,
        shade=False,
    )
    s = np.linspace(-2, 2, 200)
    s = np.where(np.abs(s) < 0.19, np.nan, s)
    ax.plot(0 * s, s, np.minimum(np.abs(gamma(1j * s)), top) + 0.06, color=BLUE, lw=3, zorder=10)
    ax.set(
        xlabel="$x$",
        ylabel="$y$",
        zlim=(0, top),
        xticks=range(-3, 5),
        yticks=[-2, 0, 2],
        zticks=[0, 2, 4],
    )
    ax.set_box_aspect((7.7, 5.0, 4.0))
    ax.view_init(32, -70)
    return spin(fig, frames=90, sweep=76, rock=True)


@figure(
    f"{NODE}-overlap",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Продовжуємо $\\sqrt z$ обертанням променя; висота і колір — аргумент значення. Поки промінь не зробив повного оберту, маємо звичайну функцію. Далі область налягає сама на себе, і над тими самими точками з'являються інші значення. Тому нову частину кладуть поверх старої, а не замість неї.",
)
def overlap(rng):
    fig = plt.figure(figsize=(6.4, 4.8), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    r = np.linspace(0.12, 1, 8)

    def draw(k):
        ax.clear()
        end = -np.pi + 0.15 + 3.2 * np.pi * _ease(k / 95)
        phi = np.linspace(-np.pi, end, max(int((end + np.pi) * 26), 3))
        p, q = np.meshgrid(phi, r)
        ax.plot_surface(
            q * np.cos(p),
            q * np.sin(p),
            p / 2,
            facecolors=_paint(p / 2),
            rstride=1,
            cstride=1,
            lw=0,
            antialiased=False,
            shade=False,
        )
        ax.plot(
            [0.12 * np.cos(end), np.cos(end)],
            [0.12 * np.sin(end), np.sin(end)],
            [end / 2] * 2,
            color=INK,
            lw=3,
        )
        c = np.linspace(0, 2 * np.pi, 80)
        ax.plot(np.cos(c), np.sin(c), 0 * c - 2.4, color=GREY, lw=1.2)
        ax.plot([0], [0], [-2.4], "o", color=INK, ms=4)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-2.4, 2.0))
        ax.set_box_aspect((1, 1, 0.85))
        ax.set_axis_off()
        ax.view_init(27, -60 + 0.25 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-chain",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Продовження $\\sqrt z$ з точки $1$ у точку $-1$ двома шляхами. Кожен круг — круг збіжності: він завжди доходить до особливої точки $0$. Праворуч значення в центрі круга. Верхній шлях приводить до $i$, нижній — до $-i$.",
)
def chain(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.2), layout="constrained")
    t = np.linspace(0, np.pi, 200)
    discs, dots, heads, tracks = [], [], [], []
    for sign, tone in ((1, BLUE), (-1, RUST)):
        a.plot(np.cos(t), sign * np.sin(t), color=tone, lw=1.0, alpha=0.6)
        for alpha, width in ((0.10, 0.8), (0.22, 2.0)):
            disc = a.add_patch(
                Circle((1, 0), 1, facecolor=tone, alpha=alpha, edgecolor=tone, lw=width)
            )
            discs.append((sign, disc))
        dots.append((sign, a.plot([], [], "o", color=tone, ms=7, mec=INK)[0]))
        tracks.append((sign, b.plot([], [], color=tone, lw=2.6)[0]))
        heads.append((sign, b.plot([], [], "o", color=tone, ms=9, mec=INK)[0]))
    a.plot([0], [0], "x", color=INK, ms=9, mew=2.4, zorder=6)
    a.set_title("$z$")
    b.add_patch(Circle((0, 0), 1, fill=False, edgecolor=GREY, lw=1.0))
    b.plot([0], [0], ".", color=INK)
    b.set_title("$\\sqrt{z}$")
    _bare(a, (-2.1, 2.1), (-2.1, 2.1))
    _bare(b, (-1.35, 1.35), (-1.35, 1.35))

    def draw(k):
        s = np.pi * _ease(k / 90)
        path = np.exp(1j * np.linspace(0, s, 60))
        for sign, disc in discs:
            disc.center = (math.cos(s), sign * math.sin(s))
        for (sign, dot), (_, track), (_, head) in zip(dots, tracks, heads, strict=True):
            z = path if sign > 0 else path.conj()
            w = C.root_along(z, 1.0)
            dot.set_data([z[-1].real], [z[-1].imag])
            track.set_data(w.real, w.imag)
            head.set_data([w[-1].real], [w[-1].imag])
        return []

    return FuncAnimation(fig, draw, frames=112)


@figure(
    f"{NODE}-radius",
    node=NODE,
    caption="Радіус круга збіжності вздовж шляху. Ліворуч особливі точки (хрестики) і кілька кругів: кожен доходить до найближчої. Праворуч радіус $R(t)$ як функція пройденої довжини: він неперервний, нахил ніде не більший за одиницю (сіре — межі $\\pm45$ градусів). На весь шлях вистачає скінченної кількості кругів.",
)
def radius(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.0, 3.6), layout="constrained")
    t = np.linspace(0, 1, 800)
    z = 6 * t - 3 + 1j * (0.9 * np.sin(2 * np.pi * t) + 0.3 * np.sin(5 * np.pi * t))
    marks = np.array([-2.0 - 1.0j, 0.1 + 0.8j, 1.6 + 0.7j, 2.6 - 1.7j])
    r = np.abs(z[:, None] - marks).min(1)
    a.plot(z.real, z.imag, color=INK, lw=1.8)
    i, count = 0, 0
    while i < len(z) - 1 and count < 40:
        a.add_patch(
            Circle((z[i].real, z[i].imag), r[i], facecolor=BLUE, alpha=0.10, edgecolor=BLUE, lw=1.2)
        )
        ahead = np.flatnonzero(np.abs(z[i:] - z[i]) > 0.75 * r[i])
        i, count = (i + ahead[0] if len(ahead) else len(z) - 1), count + 1
    a.plot(marks.real, marks.imag, "x", color=RUST, ms=9, mew=2.6, zorder=6)
    _bare(a, (-4.6, 4.4), (-2.6, 2.6))
    s = np.concatenate([[0], np.cumsum(np.abs(np.diff(z)))])
    m = len(s) // 2
    b.fill_between(
        s, r[m] - np.abs(s - s[m]), r[m] + np.abs(s - s[m]), color=GREY, alpha=0.35, lw=0
    )
    b.plot(s, r, color=BLUE, lw=2.4)
    b.plot([s[m]], [r[m]], "o", color=INK, ms=6)
    b.set(xlabel="довжина шляху", ylabel="$R$", ylim=(0, 2.6), xlim=(0, s[-1]))
    return fig


@figure(
    f"{NODE}-homotopy",
    node=NODE,
    caption="Чому теорема 3 вимагає продовжуваності вздовж *кожного* проміжного шляху. Дуги з $1$ у $-1$; колір — аргумент продовженого $\\sqrt z$. Верхні дуги дають однакову відповідь $i$, нижні — $-i$. Перехід відбувається на прямому відрізку: він проходить через $0$, і вздовж нього продовжити не можна.",
)
def homotopy(rng):
    fig, ax = plt.subplots(figsize=(6.0, 4.4), layout="constrained")
    for h in (1.0, 0.7, 0.42, 0.18, -0.18, -0.42, -0.7, -1.0):
        c = (h - 1 / h) / 2  # коло через ±1 з вершиною в ih
        big = math.hypot(1, c)
        t = np.linspace(0, 1, 300)
        z = np.cos(np.pi * t) * 1.0 + 0j
        y = c + math.copysign(1, h) * np.sqrt(np.maximum(big**2 - z.real**2, 0))
        z = z.real + 1j * np.where(np.abs(h) >= 1, math.copysign(1, h) * np.sin(np.pi * t), y)
        z[0], z[-1] = 1, -1
        w = C.root_along(z, 1.0)
        for tone, i in zip(_paint(np.angle(w[:-1]), 0.45, 0.65), range(299), strict=True):
            ax.plot(
                z.real[i : i + 2], z.imag[i : i + 2], color=tone, lw=3.2, solid_capstyle="round"
            )
    ax.plot([-1, 1], [0, 0], "--", color=INK, lw=1.4)
    ax.plot([0], [0], "x", color=INK, ms=11, mew=2.6)
    ax.plot([-1, 1], [0, 0], "o", color=INK, ms=7)
    ax.text(1.08, 0, "$1$", va="center")
    ax.text(-1.1, 0.13, "$i$", ha="right", va="center", fontsize=15)
    ax.text(-1.1, -0.13, "$-i$", ha="right", va="center", fontsize=15)
    _bare(ax, (-1.4, 1.3), (-1.1, 1.1))
    return fig


@figure(
    f"{NODE}-cavity",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Угорі сила тяжіння вздовж дороги: над порожниною вона трохи менша. Унизу круги збіжності ряду Тейлора цієї кривої з центрами на дорозі. Де б не був центр, коло проходить через порожнину (і через її дзеркальний образ угорі, бо виміряна крива дійсна): далі її продовжити не можна.",
)
def cavity(rng):
    fig, (a, b) = plt.subplots(
        2, 1, figsize=(7.4, 5.4), layout="constrained", height_ratios=(1, 1.9)
    )
    x = np.linspace(-20, 20, 400)
    spots = np.arange(-20, 21, 2.0)
    hole = 3 - 6j
    curve = C.pull(x, [hole], [-14137]).real * 1e8
    data = C.pull(spots, [hole], [-14137]).real * 1e8 + 2 * rng.standard_normal(len(spots))
    a.plot(x, curve, color=BLUE)
    a.plot(spots, data, ".", color=INK, ms=7)
    marker = a.plot([], [], "o", color=RUST, ms=9, mec=INK, zorder=5)[0]
    a.set(xlim=(-20, 20), ylim=(-38, 5), ylabel="мкГал", xticks=[])
    b.add_patch(Rectangle((-20, -12), 40, 12, facecolor=PALE))
    b.axhline(0, color=INK, lw=2)
    b.add_patch(
        Circle((hole.real, hole.imag), 1.5, facecolor="white", edgecolor=INK, lw=1.6, zorder=4)
    )
    b.plot([hole.real], [hole.imag], "x", color=INK, ms=6, mew=2, zorder=6)
    trail = [
        b.add_patch(
            Circle((0, 0), 1, fill=False, edgecolor=RUST, lw=0.9, alpha=0.45, visible=False)
        )
        for _ in range(9)
    ]
    live = b.add_patch(Circle((0, 0), 1, fill=False, edgecolor=RUST, lw=2.6, zorder=5))
    head = b.plot([], [], "o", color=RUST, ms=8, mec=INK, zorder=6)[0]
    b.set(xlim=(-20, 20), ylim=(-12, 9), xlabel="відстань уздовж дороги, м", ylabel="глибина, м")
    b.set_aspect("equal")

    def draw(k):
        s = -10 + 24 * _ease(k / 90)
        r = abs(s - hole)
        live.center, live.radius = (s, 0), r
        head.set_data([s], [0])
        marker.set_data([s], [np.interp(s, x, curve)])
        for i, c in enumerate(trail):
            at = -10 + 3 * i
            c.center, c.radius = (at, 0), abs(at - hole)
            c.set_visible(at < s)
        return []

    return FuncAnimation(fig, draw, frames=108)


@figure(
    f"{NODE}-composite",
    node=NODE,
    caption="Провідність композита-шахівниці за десятьма відомими коефіцієнтами. Ряд за степенями $h$ (іржаве) корисний лише до $h=1$. Ті самі коефіцієнти, переписані в змінній $w$ (синє), майже зливаються з точною кривою $\\sqrt{1+h}$ (сіре).",
)
def composite(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(8.6, 3.7), layout="constrained", width_ratios=(1, 2.1)
    )
    cells = np.indices((6, 6)).sum(0) % 2
    a.imshow(cells, cmap=plt.matplotlib.colors.ListedColormap([PALE, BLUE]), extent=(0, 6, 0, 6))
    a.set_axis_off()
    h = np.linspace(0, 30, 500)
    c = C.contrast_series(11)
    w = C.disc_series(c)
    b.plot(h, np.sqrt(1 + h), color=GREY, lw=6)
    b.plot(h, np.polynomial.polynomial.polyval(h, c), color=RUST, label="ряд за $h$")
    b.plot(h, np.polynomial.polynomial.polyval(C.cut_to_disc(h), w), color=BLUE, label="ряд за $w$")
    b.axvline(1, color=INK, lw=0.8, ls="--")
    b.set(xlabel="$h$", ylabel="провідність", ylim=(0, 7), xlim=(0, 30))
    b.legend(loc="lower right")
    return fig


@figure(
    f"{NODE}-order",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Порядок $\\alpha$ як неперервна ручка. При $\\alpha=1$ маємо інтеграл температури, при $\\alpha=0$ саму температуру, при $\\alpha=-1$ її похідну. Посередині, при $\\alpha=-\\frac12$, — потік тепла в ґрунт: добова хвиля випереджає температуру на восьму частину доби.",
)
def order(rng):
    fig, ax = plt.subplots(figsize=(7.2, 3.8), layout="constrained")
    t = np.linspace(0, 6 * 2 * np.pi, 1801)
    f = np.sin(t)
    ax.plot(t / (2 * np.pi), f, color=GREY, lw=4)
    line = ax.plot([], [], color=RUST, lw=2.4)[0]
    ax.axhline(0, color=INK, lw=0.7)
    ax.set(xlim=(4, 6), ylim=(-1.35, 1.35), xlabel="час, доби")
    title = ax.set_title("")

    def draw(k):
        alpha = 1 - 1.98 * _ease(k / 60) if k < 75 else -0.98 + 1.98 * _ease((k - 75) / 45)
        g = C.fractional(f, t[1], alpha)
        line.set_data(t / (2 * np.pi), g - (g[1500:].mean() if alpha > 0 else 0))
        title.set_text(f"$\\alpha={alpha:.2f}$".replace(".", "{,}"))
        return []

    return FuncAnimation(fig, draw, frames=124)


@figure(
    f"{NODE}-plates",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Між пластинами вміщаються лише хвилі з вузлами на стінках, а зовні — усякі. Праворуч тиск, що притискає пластини одна до одної: він росте як $\\frac1{a^4}$. На відстані $1$ мкм це мілліпаскалі, на $100$ нм — уже $13$ Па.",
)
def plates(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(8.6, 3.7), layout="constrained", width_ratios=(1.4, 1)
    )
    y = np.linspace(0, 1, 200)
    walls = [a.add_patch(Rectangle((0, -0.05), 0.12, 1.1, facecolor=INK)) for _ in range(2)]
    waves = [a.plot([], [], color=c, lw=1.8)[0] for c in (BLUE, RUST, GREEN, PURPLE)]
    a.set(xlim=(-2.4, 2.4), ylim=(-0.1, 1.15))
    a.set_axis_off()
    gap = np.logspace(-7, -5.7, 100)
    b.loglog(gap * 1e9, C.casimir_pressure(gap), color=BLUE)
    dot = b.plot([], [], "o", color=RUST, ms=9, mec=INK)[0]
    b.set(xlabel="відстань, нм", ylabel="тиск, Па")

    def draw(k):
        d = 0.75 - 0.6 * (_ease(k / 55) - _ease((k - 60) / 45))
        walls[0].set_x(-2 * d - 0.12)
        walls[1].set_x(2 * d)
        for n, w in enumerate(waves, 1):
            w.set_data(
                -2 * d + 4 * d * y,
                n / 4 - 0.12 + 0.1 * np.sin(np.pi * n * y) * math.cos(0.12 * n * k),
            )
        size = 1e-6 * d
        dot.set_data([size * 1e9], [C.casimir_pressure(size)])
        return []

    return FuncAnimation(fig, draw, frames=110)
