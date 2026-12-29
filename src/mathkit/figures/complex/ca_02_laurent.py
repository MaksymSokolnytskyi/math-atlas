"""Шабат, ч. 1, §6 — ряди Лорана й особливі точки: кільця, образ малого кола на сфері, природна межа, ширина кільця
і спектр; відлуння, домішка в ланцюжку атомів, черга, частотна модуляція."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import hsv_to_rgb
from matplotlib.patches import Annulus, Circle

from mathkit.core import laurent as L
from mathkit.core.riemann_sphere import to_sphere
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.02.06"
GREY = "#bbbbbb"
PALE = "#e6e1d3"


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _ease(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


@figure(
    f"{NODE}-rings",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Одна функція $\\frac1{(z-1)(z-2)}$ і три ряди. Коло інтегрування росте; доки воно в тому самому кільці, коефіцієнти (праворуч) стоять. Щойно коло переходить полюс, усі вони стрибають: від'ємні степені з'являються замість додатних.",
)
def rings(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.2, 3.8), layout="constrained", width_ratios=(1, 1.35)
    )
    for (low, high), tone in zip(
        ((0, 1), (1, 2), (2, 3.1)), ("#dbe4ee", "#e6e1d3", "#f0dccf"), strict=True
    ):
        patch = (
            Annulus((0, 0), high, high - low - 1e-9, facecolor=tone)
            if low
            else Circle((0, 0), 1, facecolor=tone)
        )
        a.add_patch(patch)
    a.plot([1, 2], [0, 0], "x", color=INK, ms=9, mew=2.2, zorder=5)
    a.plot([0], [0], ".", color=INK)
    loop = Circle((0, 0), 0.4, fill=False, edgecolor=RUST, lw=2.8, zorder=4)
    a.add_patch(loop)
    _bare(a, (-3.15, 3.15), (-3.15, 3.15))
    n = np.arange(-5, 6)
    bars = b.bar(n, 0 * n, color=[RUST if k < 0 else BLUE for k in n], width=0.65)
    b.axhline(0, color=INK, lw=0.8)
    b.set(xlabel="степінь $n$", ylabel="$c_n$", ylim=(-3.2, 3.2), xticks=n)
    title = b.set_title("")
    names = ("$|z|<1$", "$1<|z|<2$", "$|z|>2$")

    def draw(k):
        radius = 0.35 + 2.6 * _ease(k / 80) if k < 90 else 2.95 - 2.6 * _ease((k - 90) / 60)
        loop.set_radius(radius)
        c = L.ring_series([1, 2], [-1, 1], radius, -5, 5).real
        for bar, v in zip(bars, c, strict=True):
            bar.set_height(np.clip(v, -3.2, 3.2))
        title.set_text(names[int(radius > 1) + int(radius > 2)])
        return []

    return FuncAnimation(fig, draw, frames=156)


@figure(
    f"{NODE}-sphere",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Що робить функція з колом $|z|=r$, коли $r\\to0$. Значення показано на сфері Рімана. Усувна точка: образ стягується в одну точку. Полюс другого порядку: образ двічі обходить північний полюс і стягується до нього. Істотно особлива точка $e^{1/z}$: образ щоразу тягнеться від $0$ до $\\infty$ і обертається, а його сліди вкривають усю сферу.",
)
def sphere(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.6), layout="constrained")
    t = np.linspace(0, 2 * np.pi, 6001)
    maps = (lambda z: (np.exp(z) - 1) / z, lambda z: 0.25 / z**2, lambda z: np.exp(1 / z))
    names = ("$(e^z-1)/z$", "$1/(4z^2)$", "$e^{1/z}$")
    s, c = math.sin(0.4), math.cos(0.4)
    lines = []
    for ax, name in zip(axes, names, strict=True):
        ax.add_patch(Circle((0, 0), 0.5, facecolor=PALE, edgecolor=INK, lw=1.2))
        for h in (-0.25, 0, 0.25):
            u = math.sqrt(0.25 - h * h) * np.exp(1j * t[::40])
            y = h * c - u.imag * s
            depth = u.imag * c + h * s
            ax.plot(np.where(depth < 0, np.nan, u.real), y, color=GREY, lw=0.8)
        ax.plot([0], [0.5 * c], "o", color=INK, ms=4, zorder=6)
        _bare(ax, (-0.56, 0.56), (-0.56, 0.6))
        ax.set_title(name)
        lines.append(
            [
                ax.plot([], [], color=BLUE, lw=w, alpha=al, zorder=5)[0]
                for w, al in ((1.8, 1), (0.8, 0.3))
            ]
        )

    trails = []

    def draw(k):
        r = 1.6 * (0.045 / 1.6) ** _ease(k / 130)
        z = r * np.exp(1j * t)
        for ax, f, pair in zip(axes, maps, lines, strict=True):
            with np.errstate(all="ignore"):
                w = f(z)
            w = np.where(np.isfinite(w), w, np.inf)
            p = to_sphere(w) - [0, 0, 0.5]
            x, y = p[:, 0], p[:, 2] * c - p[:, 1] * s
            front = p[:, 1] * c + p[:, 2] * s >= 0
            pair[0].set_data(np.where(front, x, np.nan), y)
            pair[1].set_data(np.where(front, np.nan, x), y)
            if k == 0:
                for old in trails:
                    old.remove()
                trails.clear()
            if k < 132 and k % 2 == 0:
                trails.append(
                    ax.plot(
                        np.where(front, x, np.nan), y, color=RUST, lw=0.7, alpha=0.45, zorder=3
                    )[0]
                )
        return []

    return FuncAnimation(fig, draw, frames=144)


@figure(
    f"{NODE}-edge",
    node=NODE,
    caption="Функція $\\sum z^{2^n}$; колір — аргумент, кільця — рівні модуля. Праворуч збільшено шматок біля межі: там той самий візерунок, лише дрібніший, і так без кінця. Особливі точки заповнюють усе коло, вийти за нього неможливо.",
)
def edge(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.2), layout="constrained")
    for ax, (cx, cy, size) in zip(axes, ((0, 0, 1.03), (0.70, 0.70, 0.13)), strict=True):
        g = np.linspace(-size, size, 700)
        z = cx + g + 1j * (cy + g[::-1, None])
        w, p = np.zeros_like(z), np.where(np.abs(z) < 0.9995, z, 0)
        for _ in range(16):
            w += p
            p = p * p
        level = np.log2(np.abs(w) + 1e-12) % 1
        rgb = hsv_to_rgb(
            np.stack(
                [np.angle(w) / (2 * np.pi) % 1, np.full(w.shape, 0.5), 0.72 + 0.26 * level], -1
            )
        )
        rgb[np.abs(z) >= 0.9995] = (0.984, 0.98, 0.96)
        ax.imshow(
            rgb, extent=(cx - size, cx + size, cy - size, cy + size), interpolation="bilinear"
        )
        ax.set_axis_off()
    axes[0].add_patch(plt.Rectangle((0.57, 0.57), 0.26, 0.26, fill=False, edgecolor=INK, lw=1.6))
    return fig


@figure(
    f"{NODE}-fourier",
    node=NODE,
    caption="Періодичний сигнал і швидкість спадання його гармонік. Чим ширше кільце, в якому голоморфна функція $f(e^{it})$, тим крутіша пряма. Стрибок (зелене) — кільця немає зовсім, і гармоніки спадають лише як $\\frac1n$.",
)
def fourier(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.0, 3.4), layout="constrained")
    t = np.linspace(0, 2 * np.pi, 1200)
    n = np.arange(1, 25)
    for c, tone in ((0.5, BLUE), (0.85, RUST)):
        top = np.sin(t) / (1 - 2 * c * np.cos(t) + c * c)
        a.plot(t, top / top.max(), color=tone, label=f"$a={c}$".replace(".", "{,}"))
        b.semilogy(n, c ** (n - 1.0), "o-", color=tone, ms=4)
    a.plot(
        t,
        np.where(t < np.pi, 1, -1) * (np.pi - np.where(t < np.pi, t, 2 * np.pi - t)) / np.pi,
        color=GREEN,
    )
    b.semilogy(n, 1.0 / n, "o-", color=GREEN, ms=4)
    a.legend(loc="upper right")
    a.set(xlabel="$t$", ylabel="сигнал", xticks=[0, np.pi, 2 * np.pi])
    a.set_xticklabels(["$0$", "$\\pi$", "$2\\pi$"])
    b.set(xlabel="номер гармоніки", ylabel="амплітуда", ylim=(1e-7, 2))
    return fig


@figure(
    f"{NODE}-echo",
    node=NODE,
    caption="Прийнято суму трьох променів, найсильніший із них — другий. Угорі ваги двобічного фільтра: ряд Лорана в середньому кільці, частина ваг припадає на майбутні відліки. Унизу символи $\\pm1$: двобічний фільтр відновлює їх (сині точки), а рекурентний розрахунок лише з минулого (іржаве) швидко вибухає.",
)
def echo(rng):
    fig, (a, b) = plt.subplots(2, 1, figsize=(8.4, 4.4), layout="constrained")
    taps = [1, 2.5, 1]
    m = np.arange(-8, 9)
    h = L.two_sided_inverse(taps, 8, 8)
    a.vlines(m, 0, h, color=[BLUE if k <= 0 else GOLD for k in m], lw=5)
    a.axhline(0, color=INK, lw=0.8)
    a.set(ylabel="вага", xticks=range(-8, 9, 2), xlabel="зсув: минуле $<0<$ майбутнє")
    x = rng.choice([-1.0, 1.0], 60)
    y = np.convolve(x, taps)[:60] + 0.1 * rng.standard_normal(60)
    n = np.arange(8, 52)
    good = np.array([(h * y[k - 8 : k + 9]).sum() for k in n])
    bad = L.causal_inverse(taps, y)
    b.step(np.arange(60), x, where="mid", color=GREY, lw=2)
    b.plot(n, good, "o", color=BLUE, ms=5)
    b.plot(np.arange(60), bad, "-", color=RUST, lw=1.4)
    b.set(xlim=(0, 45), ylim=(-3, 3), xlabel="номер відліку", ylabel="символ")
    return fig


@figure(
    f"{NODE}-impurity",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Ланцюжок атомів з однією домішкою. Ліворуч рівні енергії: смуга дозволених енергій (сіре) і один рівень, що виходить з неї, щойно $V>0$. Праворуч хвильова функція цього рівня: електрон сидить біля домішки, і тим щільніше, чим сильніша домішка.",
)
def impurity(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.0, 3.6), layout="constrained", width_ratios=(1, 1.4)
    )
    v = np.linspace(0, 2.5, 100)
    a.fill_between(v, -2, 2, color=GREY, alpha=0.45, lw=0)
    a.plot(v, np.sqrt(4 + v * v), color=BLUE, lw=2.4)
    dot = a.plot([], [], "o", color=RUST, ms=10, mec=INK, zorder=5)[0]
    a.set(xlabel="сила домішки $V$", ylabel="енергія $E$", ylim=(-2.3, 3.4), xlim=(0, 2.5))
    n = np.arange(-20, 21)
    stems = b.vlines(n, 0, 0 * n + 0.1, color=BLUE, lw=3.5)
    tops = b.plot(n, 0 * n, "o", color=BLUE, ms=5)[0]
    b.plot([0], [0], "D", color=GOLD, ms=10, mec=INK, zorder=6)
    b.set(xlabel="номер атома", ylabel="$\\psi_n$", ylim=(-0.05, 1.0))

    def draw(k):
        w = 0.05 + 2.4 * (_ease(k / 60) - _ease((k - 70) / 60))
        e, z = L.bound_level(w)
        psi = z ** np.abs(n) * math.sqrt((1 - z * z) / (1 + z * z))
        dot.set_data([w], [e])
        stems.set_segments([[(x, 0), (x, y)] for x, y in zip(n, psi, strict=True)])
        tops.set_data(n, psi)
        return []

    return FuncAnimation(fig, draw, frames=134)


@figure(
    f"{NODE}-queue",
    node=NODE,
    caption="Ймовірність, що в черзі щонайменше $n$ запитів; завантаження в обох випадках $80\\%$. Точки — точний розподіл, лінії — лише один лишок у найближчому полюсі. Коли запити приходять пачками по п'ять, полюс ближчий до одиниці, і для тієї самої надійності потрібен уп'ятеро більший буфер.",
)
def queue(rng):
    fig, ax = plt.subplots(figsize=(7.4, 3.8), layout="constrained")
    n = np.arange(0, 300)
    for rate, batch, tone, name in ((0.8, 1, BLUE, "по одному"), (0.16, 5, RUST, "пачками по 5")):
        q = L.queue_distribution(rate, batch)
        exact = q[::-1].cumsum()[::-1]
        step = 3 if batch == 1 else 10
        keep = np.arange(0, 40 if batch == 1 else 200, step)
        ax.semilogy(n, L.queue_tail(rate, batch, n), color=tone, lw=1.6)
        ax.semilogy(keep, exact[keep], "o", color=tone, ms=5, label=name)
    ax.axhline(1e-9, color=INK, ls="--", lw=1)
    ax.set(xlabel="довжина черги $n$", ylabel="імовірність", ylim=(1e-11, 2), xlim=(0, 270))
    ax.legend()
    return fig


@figure(
    f"{NODE}-radio",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чистий тон, переданий частотною модуляцією. Угорі сама хвиля: вона то густіша, то рідша. Унизу її спектр: лінії через однакові проміжки, амплітуда $n$-ї — $J_n(\\beta)$. Що глибша модуляція $\\beta$, то ширший спектр; рожева зона $|n|\\leq\\beta+1$ містить $98\\%$ потужності.",
)
def radio(rng):
    fig, (a, b) = plt.subplots(
        2, 1, figsize=(7.6, 4.6), layout="constrained", height_ratios=(1, 1.5)
    )
    t = np.linspace(0, 2, 2400)
    wave = a.plot([], [], color=BLUE, lw=1.0)[0]
    a.set(xlim=(0, 2), ylim=(-1.2, 1.2))
    a.set_axis_off()
    n = np.arange(-14, 15)
    stems = b.vlines(n, 0, 0 * n + 0.1, color=BLUE, lw=4)
    zone = b.axvspan(-1, 1, color=RUST, alpha=0.13, lw=0)
    b.set(
        xlabel="номер бічної лінії $n$",
        ylabel="$|J_n(\\beta)|$",
        ylim=(0, 1.02),
        xlim=(-14.6, 14.6),
    )
    title = b.set_title("")

    def draw(k):
        beta = 0.05 + 9.95 * (_ease(k / 80) - _ease((k - 90) / 50))
        wave.set_data(t, np.cos(2 * np.pi * 22 * t + beta * np.sin(2 * np.pi * t)))
        j = np.abs(L.side_lines(beta, 14))[np.abs(n)]
        stems.set_segments([[(x, 0), (x, y)] for x, y in zip(n, j, strict=True)])
        zone.set_x(-beta - 1)
        zone.set_width(2 * beta + 2)
        title.set_text(f"$\\beta={beta:.1f}$".replace(".", "{,}"))
        return []

    return FuncAnimation(fig, draw, frames=144)
