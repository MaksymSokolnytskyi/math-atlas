"""Шабат, ч. 1, §14 — гармонічні й субгармонічні функції: плівка на дроті, ядро Пуассона, стрибок, мажоранта;
обертове сідло, ріст дендритів, безшовна вставка, електроди на голові, мітки на графі."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

from mathkit.core import harmonic as H
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.05.14"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
CIRCLE = np.exp(1j * np.linspace(0, 2 * np.pi, 361))


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _space(fig, spot, x, y, z):
    ax = fig.add_subplot(spot, projection="3d", computed_zorder=False)
    ax.set(xlim=x, ylim=y, zlim=z)
    ax.set_box_aspect((x[1] - x[0], y[1] - y[0], z[1] - z[0]), zoom=1.3)
    ax.set_axis_off()
    return ax


@figure(
    f"{NODE}-film",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Гармонічна функція в крузі, натягнута на заданий край. Кожна точка поверхні лежить на середній висоті кола навколо неї, тому всередині немає ні горбів, ні ям, лише сідла. Найвища й найнижча точки — на дроті.",
)
def film(rng):
    t = 2 * np.pi * np.arange(256) / 256
    wire = 0.42 * np.cos(2 * t) + 0.3 * np.sin(3 * t) + 0.12 * np.cos(5 * t + 1)
    r, a = np.meshgrid(np.linspace(0, 1, 26), np.linspace(0, 2 * np.pi, 97))
    z = r * np.exp(1j * a)
    u = H.extend(wire, z)
    ring = np.append(np.arange(256), 0)
    fig = plt.figure(figsize=(5.2, 4.0))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = _space(fig, 111, (-1, 1), (-1, 1), (-0.75, 0.75))
    ax.plot_surface(
        z.real,
        z.imag,
        u,
        cmap="YlGnBu_r",
        rcount=97,
        ccount=26,
        linewidth=0.25,
        edgecolor="#33333355",
        alpha=0.96,
    )
    ax.plot(np.cos(t[ring]), np.sin(t[ring]), wire[ring], color=RUST, lw=3.4)

    def draw(k):
        ax.view_init(elev=30, azim=3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-kernel",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому формула Пуассона повертає крайові значення. Ліворуч точка підходить до межі. Праворуч — з якою вагою вона усереднює крайові значення (сіра крива): ядро стискається в пік над найближчою точкою межі, а площа під ним завжди одиниця. Синя точка — результат усереднення.",
)
def kernel(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(8.6, 3.5), layout="constrained", width_ratios=(1, 1.9)
    )
    t = np.linspace(-np.pi, np.pi, 1200)
    wave = 1.4 + 0.7 * np.sin(t) + 0.45 * np.cos(3 * t)
    n = 512
    s = 2 * np.pi * np.arange(n) / n
    data = 1.4 + 0.7 * np.sin(s) + 0.45 * np.cos(3 * s)

    def draw(k):
        a.clear()
        b.clear()
        q = 0.5 - 0.5 * np.cos(2 * np.pi * k / 90)
        r, phi = 0.96 * q, 0.9 + 0.5 * np.sin(4 * np.pi * k / 90) * (1 - q)
        w = H.poisson_kernel(t, r, phi)
        a.fill(CIRCLE.real, CIRCLE.imag, color=PALE, lw=0)
        a.scatter(
            np.cos(t[::12]),
            np.sin(t[::12]),
            s=6 + 60 * np.minimum(w[::12], 3),
            color=RUST,
            alpha=0.8,
            lw=0,
        )
        a.plot(CIRCLE.real, CIRCLE.imag, color=INK, lw=1.4)
        a.plot([r * np.cos(phi)], [r * np.sin(phi)], "o", color=BLUE, ms=10, mec=INK)
        _bare(a, (-1.2, 1.2), (-1.2, 1.2))
        b.fill_between(t, 0, np.minimum(w, 3.2), color=RUST, alpha=0.3, lw=0)
        b.plot(t, w, color=RUST, lw=2)
        b.plot(t, wave, color=GREY, lw=4)
        b.plot(
            [phi],
            [H.extend(data, np.array(r * np.exp(1j * phi)))],
            "o",
            color=BLUE,
            ms=10,
            mec=INK,
            zorder=6,
        )
        b.set(xlim=(-np.pi, np.pi), ylim=(0, 3.2), yticks=[])
        b.set_xticks([-np.pi, 0, np.pi], ["$-\\pi$", "0", "$\\pi$"])
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-jump",
    node=NODE,
    caption="Чому радіус у теоремі 3 не може залежати від точки як завгодно. Функція дорівнює $1$ вгорі, $-1$ внизу і $0$ на межі. Для кожної точки *досить малі* круги дають правильне середнє, проте функція розривна. Біля лінії допустимі круги стискаються до нуля.",
)
def jump(rng):
    fig, ax = plt.subplots(figsize=(6.4, 3.0), layout="constrained")
    ax.fill_between([-3, 3], 0, 1.4, color=BLUE, alpha=0.28, lw=0)
    ax.fill_between([-3, 3], -1.4, 0, color=RUST, alpha=0.28, lw=0)
    ax.plot([-3, 3], [0, 0], color=INK, lw=2)
    for x, y in ((-2.3, 0.75), (-1.2, 0.4), (-0.5, 0.18), (-0.1, 0.07), (0.6, -0.25), (1.7, -0.7)):
        c = x + 1j * y + abs(y) * 0.96 * CIRCLE
        ax.plot(c.real, c.imag, color=INK, lw=1.2)
        ax.plot([x], [y], "o", color=INK, ms=3.5)
    c = 2.65 + 0.3 * CIRCLE
    ax.plot(c.real, c.imag, color=GREEN, lw=2.2)
    ax.plot([2.65], [0], "o", color=GREEN, ms=5)
    ax.text(-2.95, 1.12, "$u=1$", fontsize=13)
    ax.text(-2.95, -1.28, "$u=-1$", fontsize=13)
    _bare(ax, (-3, 3), (-1.4, 1.4))
    return fig


@figure(
    f"{NODE}-majorant",
    node=NODE,
    caption="Субгармонічне — двовимірне опукле. Ліворуч: опукла функція лежить під хордою. Праворуч: $\\ln|f|$ для многочлена з трьома нулями (переріз уздовж осі) лежить під гармонічною функцією з тими самими крайовими значеннями. У нулях вона провалюється до $-\\infty$.",
)
def majorant(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.2), layout="constrained")
    x = np.linspace(-1.5, 1.5, 300)
    f = 0.5 * x**2 + 0.25 * np.exp(x) - 0.6
    p, q = -1.1, 1.2
    g = np.interp([p, q], x, f)
    inner = np.linspace(p, q, 100)
    line = g[0] + (g[1] - g[0]) * (inner - p) / (q - p)
    a.fill_between(inner, np.interp(inner, x, f), line, color=GOLD, alpha=0.25, lw=0)
    a.plot(x, f, color=BLUE, lw=2.6)
    a.plot(inner, line, color=RUST, lw=2.2)
    a.plot([p, q], g, "o", color=RUST, ms=7, mec=INK)
    a.set(xlim=(-1.5, 1.5), xticks=[], yticks=[])
    zeros = np.array([-0.55, 0.15, 0.7])
    log = lambda z: np.log(np.abs(np.asarray(z, dtype=complex)[..., None] - zeros)).sum(-1)  # noqa: E731
    t = 2 * np.pi * np.arange(1024) / 1024
    x = np.linspace(-1, 1, 1601)
    top = H.extend(log(np.exp(1j * t)), x)
    with np.errstate(divide="ignore"):
        low = np.maximum(log(x), -6)
    b.fill_between(x, low, top, color=GOLD, alpha=0.25, lw=0)
    b.plot(x, low, color=BLUE, lw=2.4)
    b.plot(x, top, color=RUST, lw=2.2)
    b.set(xlim=(-1, 1), ylim=(-5, 1.6), yticks=[])
    b.set_xticks([-1, 0, 1])
    return fig


@figure(
    f"{NODE}-saddle",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Кулька на сідлі скочується. А якщо сідло обертати досить швидко, вона кружляє навколо центра й не тікає. Нерухоме гармонічне поле втримати не може: його рельєф не має ям. Рухоме — може.",
)
def saddle(rng):
    r, a = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 2 * np.pi, 61))
    x, y = r * np.cos(a), r * np.sin(a)
    n = 140
    times = np.linspace(0, 0.13 * n, n)
    spins = (0.0, 1.25)
    start = np.array([0.03, 0.02, 0.0, 0.0])
    free = H.saddle_path(0.0, start, times)[np.arange(n) % 35]
    held = H.saddle_path(spins[1], np.array([0.33, 0.1, 0.05, -0.25]), times)
    fig = plt.figure(figsize=(8.2, 3.6))
    fig.subplots_adjust(0, 0, 1, 1, 0, 0)
    axes = [_space(fig, 121 + i, (-1, 1), (-1, 1), (-0.5, 0.5)) for i in range(2)]

    def draw(k):
        for ax, spin, path in zip(axes, spins, (free, held), strict=True):
            for art in (*ax.collections, *ax.lines):
                art.remove()
            turn = spin * times[k]
            q = (x + 1j * y) * np.exp(1j * turn)
            z = 0.42 * (x**2 - y**2)
            ax.plot_surface(
                q.real,
                q.imag,
                z,
                cmap="YlGnBu_r",
                rcount=61,
                ccount=14,
                linewidth=0.3,
                edgecolor="#33333366",
                alpha=0.95,
            )
            p = path[k]
            if abs(p) < 1:
                own = p * np.exp(-1j * turn)
                old = max(0, k - 45) if spin else k - k % 35
                trail = path[old : k + 1]
                back = trail * np.exp(-1j * spin * times[old : k + 1])
                ax.plot(trail.real, trail.imag, 0.42 * (back**2).real + 0.05, color=RUST, lw=1.8)
                ax.plot(
                    [p.real],
                    [p.imag],
                    [0.42 * (own**2).real + 0.08],
                    "o",
                    color=RUST,
                    ms=11,
                    mec=INK,
                )
            ax.view_init(elev=38, azim=-60)
        return []

    return FuncAnimation(fig, draw, frames=n)


@figure(
    f"{NODE}-needles",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Осадження з розчину. Кожна частинка блукає, доки не торкнеться осаду, й прилипає. Вершини перехоплюють майже всі частинки, тож ростуть лише вони, а затоки лишаються порожніми. Колір — черга прибуття. Так ростуть літієві голки в акумуляторі, іній і блискавка.",
)
def needles(rng):
    grid = H.aggregate(3000, 5, 161)
    last = grid.max()
    n = 84
    c, reach = 80, int(np.abs(np.argwhere(grid > 0) - 80).max()) + 3
    grid = grid[c - reach : c + reach + 1, c - reach : c + reach + 1]
    cmap = plt.get_cmap("viridis")
    fig, ax = plt.subplots(figsize=(4.6, 4.6), layout="constrained")

    def draw(k):
        ax.clear()
        now = 1 + int(last * min((k + 1) / (n - 14), 1) ** 1.6)
        shown = np.where((grid > 0) & (grid <= now), grid / last, np.nan)
        ax.imshow(shown, cmap=cmap, vmin=0, vmax=1, interpolation="nearest")
        ax.set_axis_off()
        return []

    return FuncAnimation(fig, draw, frames=n)


def _scene(n: int = 180):
    """Небо з захмаренням і повітряна куля на зовсім іншому тлі."""
    x, y = np.meshgrid(np.linspace(0, 1, n), np.linspace(1, 0, n))
    sky = np.dstack(
        [0.45 + 0.42 * (1 - y) + 0.10 * x, 0.62 + 0.25 * (1 - y), 0.86 - 0.10 * (1 - y) - 0.12 * x]
    )
    sky += 0.05 * np.sin(9 * x + 3 * np.sin(5 * y))[..., None] * np.array([1, 1, 0.8])
    other = np.dstack([0.44 + 0.10 * x, 0.60 + 0.06 * y, 0.64 + 0.10 * (1 - x)])
    u, v = (x - 0.5) / 0.17, (y - 0.56) / 0.2
    ball = u**2 + v**2 < 1
    shade = 0.75 + 0.25 * np.clip(-u * 0.6 + v * 0.7, -1, 1)
    stripe = np.sin(5 * np.arcsin(np.clip(u / np.sqrt(np.clip(1 - v**2, 1e-6, 1)), -1, 1))) > 0
    tint = np.where(stripe[..., None], np.array([0.80, 0.25, 0.16]), np.array([0.93, 0.80, 0.42]))
    other = np.where(ball[..., None], tint * shade[..., None], other)
    basket = (np.abs(x - 0.5) < 0.035) & (np.abs(y - 0.27) < 0.03)
    other[basket] = (0.35, 0.22, 0.12)
    ropes = (np.abs(np.abs(x - 0.5) - (0.035 + 0.35 * (y - 0.3))) < 0.004) & (y > 0.3) & (y < 0.42)
    other[ropes] = (0.3, 0.2, 0.12)
    mask = ((x - 0.5) / 0.25) ** 2 + ((y - 0.48) / 0.36) ** 2 < 1
    return sky, other, mask


@figure(
    f"{NODE}-paste",
    node=NODE,
    caption="Безшовна вставка. Ліворуч вирізаний фрагмент просто накладено: видно чуже тло. Посередині — поправка: гармонічна функція, що на краю дорівнює різниці двох знімків. Праворуч фрагмент плюс поправка: шов зник, а контраст усередині кулі той самий.",
)
def paste(rng):
    sky, other, mask = _scene()
    naive = np.where(mask[..., None], other, sky)
    done = np.dstack([H.paste(other[..., c], sky[..., c], mask) for c in range(3)])
    change = np.where(mask, (done - other).mean(-1), np.nan)
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.1), layout="constrained")
    axes[0].imshow(np.clip(naive, 0, 1))
    axes[1].imshow(change, cmap="YlGnBu_r")
    axes[1].contour(mask, levels=[0.5], colors=[INK], linewidths=1.6)
    axes[2].imshow(np.clip(done, 0, 1))
    for ax in axes:
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-scalp",
    node=NODE,
    caption="Ліворуч: потенціал на корі (іржава) і те, що від нього лишилося на шкірі голови (синя). Дрібні деталі зникли. Праворуч: амплітуда гармонік на шкірі. Усе, що під рівнем шуму (пунктир), втрачено, хоч скільки електродів став.",
)
def scalp(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.2), layout="constrained")
    n = 720
    t = 2 * np.pi * np.arange(n) / n
    bump = lambda c, w: np.exp((np.cos(t - c) - 1) / w**2)  # noqa: E731
    brain = bump(1.2, 0.09) - 0.8 * bump(1.55, 0.09) + 0.7 * bump(3.6, 0.35) + 0.9 * bump(5.0, 0.06)
    ratio = 0.8
    k = np.arange(n // 2 + 1)
    skin = np.fft.irfft(np.fft.rfft(brain) * ratio**k, n)
    a.plot(np.degrees(t), brain, color=RUST, lw=1.8)
    a.plot(np.degrees(t), skin, color=BLUE, lw=2.6)
    a.set(xlim=(0, 360), xticks=[0, 90, 180, 270, 360], yticks=[], xlabel="кут, градуси")
    k = np.arange(0, 41)
    b.semilogy(k, 0.8**k, "o", color=BLUE, ms=5, mec=INK, mew=0.6)
    b.semilogy(k, 0.7**k, "o", color=GREEN, ms=5, mec=INK, mew=0.6)
    b.axhline(0.01, color=RUST, lw=1.8, ls="--")
    b.set(xlim=(-0.5, 40), ylim=(1e-5, 1.5), xlabel="номер гармоніки", ylabel="що лишилося")
    return fig


@figure(
    f"{NODE}-labels",
    node=NODE,
    caption="Дві помічені точки (великі) на чотириста непомічених. Ліворуч: ближчий сусід (за прямою) плутає два півмісяці. Праворуч: гармонічна функція на графі сусідів тече вздовж даних і розділяє їх правильно.",
)
def labels(rng):
    points, _ = moons(rng, 200)
    known = np.array([10, 390])
    near = np.hypot(*(points[:, None] - points[known]).transpose(2, 0, 1)).argmin(1)
    u = H.spread_labels(points, known, np.array([-1.0, 1.0]))
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.1), layout="constrained")
    two = ListedColormap([BLUE, RUST])
    axes[0].scatter(*points.T, c=near, cmap=two, s=13, lw=0)
    # середина між медіанами двох груп — поріг
    axes[1].scatter(*points.T, c=(u > np.median(u)).astype(int), cmap=two, s=13, lw=0)
    for ax in axes:
        ax.scatter(
            *points[known].T, c=[0, 1], cmap=two, s=190, edgecolors=INK, linewidths=1.8, zorder=5
        )
        _bare(ax, (-1.35, 2.35), (-0.95, 1.45))
    return fig


def moons(rng, half: int):
    """Два півмісяці, що чіпляються один за одного."""
    a, b = np.sort(rng.uniform(0, np.pi, half)), np.sort(rng.uniform(0, np.pi, half))
    p = np.r_[np.c_[np.cos(a), np.sin(a)], np.c_[1 - np.cos(b), 0.45 - np.sin(b)]]
    return p + rng.normal(size=p.shape) * 0.07, np.repeat([0, 1], half)
