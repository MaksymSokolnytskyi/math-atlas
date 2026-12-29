"""Шабат, ч. 1, §5 — ряди Тейлора: ряди на межі круга, порядок нуля, вичерпування, теорема Рунге (рух полюса й
наближення многочленами); комета, полімер, розв'язувач, запис на диск."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import hsv_to_rgb
from matplotlib.patches import Circle, Polygon
from matplotlib.path import Path

from mathkit.core import power_series as P
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.02.05"
GREY = "#bbbbbb"
PALE = "#e6e1d3"


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _ease(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def _xy(z) -> np.ndarray:
    return np.stack([np.real(z), np.imag(z)], -1)


@figure(
    f"{NODE}-edge",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Три ряди з тим самим радіусом $1$ у точці $z=e^{i\\theta}$ на межі. Кожен доданок — ланка ланцюжка. Доданки $z^n$ не спадають, і ланцюжок ніколи не зупиниться. Ланцюжок $\\frac{z^n}n$ закручується в точку скрізь, крім $z=1$: там він іде в нескінченність. Ланцюжок $\\frac{z^n}{n^2}$ збігається скрізь.",
)
def edge(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.5), layout="constrained")
    n = np.arange(400)
    weights = [np.ones(400), 1 / np.maximum(n, 1), 1 / np.maximum(n, 1) ** 2]
    names = ("$\\sum z^n$", "$\\sum z^n/n$", "$\\sum z^n/n^2$")
    boxes = (((-3.2, 3.6), (-3.4, 3.4)), ((-1.2, 3.4), (-2.3, 2.3)), ((-1.0, 1.8), (-1.4, 1.4)))
    lines, dots = [], []
    for ax, w, name, box in zip(axes, weights, names, boxes, strict=True):
        w[0] = 0
        _bare(ax, *box)
        ax.set_title(name)
        ax.plot([0], [0], "o", color=INK, ms=4)
        t = np.linspace(0.02, 2 * np.pi - 0.02, 300)
        if name.endswith("/n$"):
            s = -np.log(1 - np.exp(1j * t))
            ax.plot(s.real, s.imag, color=GREY, lw=1)
        if name.endswith("2$"):
            s = (weights[2] * np.exp(1j * np.outer(t, n))).sum(-1)
            ax.plot(s.real, s.imag, color=GREY, lw=1)
        lines.append(ax.plot([], [], color=BLUE, lw=1.3)[0])
        dots.append(ax.plot([], [], "o", color=RUST, ms=7, mec=INK, zorder=5)[0])

    def draw(k):
        angle = 0.16 + (2 * np.pi - 0.32) * k / 149
        for line, dot, w in zip(lines, dots, weights, strict=True):
            s = P.partial_sums(w, np.exp(1j * angle))
            line.set_data(s.real, s.imag)
            if w[5] < 1:
                dot.set_data([s[-1].real], [s[-1].imag])
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-order",
    node=NODE,
    caption="Функція $\\sin z-z$ біля нуля; колір — аргумент значення. Що ближче до нуля, то точніше картина збігається з картиною для $-\\frac{z^3}6$ (праворуч): усі кольори зустрічаються рівно тричі. Порядок нуля можна порахувати на око.",
)
def order(rng):
    fig, axes = plt.subplots(1, 4, figsize=(10.4, 2.9), layout="constrained")
    g = np.linspace(-1, 1, 420)
    z = g + 1j * g[::-1, None]
    panels = [
        (12, lambda w: np.sin(w) - w),
        (6, lambda w: np.sin(w) - w),
        (1, lambda w: np.sin(w) - w),
    ]
    panels.append((1, lambda w: -(w**3) / 6))
    for ax, (size, f) in zip(axes, panels, strict=True):
        w = f(size * z)
        level = np.log2(np.abs(w) + 1e-300) % 1
        hsv = np.stack(
            [np.angle(w) / (2 * np.pi) % 1, np.full(w.shape, 0.55), 0.78 + 0.2 * level], -1
        )
        ax.imshow(hsv_to_rgb(hsv), extent=(-size, size, -size, size), interpolation="bilinear")
        ax.set(xticks=[], yticks=[])
        ax.set_title(f"$|x|\\leq {size}$" if ax is not axes[3] else "$-z^3/6$", fontsize=12)
    return fig


@figure(
    f"{NODE}-exhaust",
    node=NODE,
    caption="Компактне вичерпування області з діркою: $K_n$ — точки, віддалені від межі щонайменше на $\\frac1n$ (і не далі від нуля, ніж на $n$). Множини ростуть і врешті захоплюють кожну точку, але межі не торкаються.",
)
def exhaust(rng):
    fig, ax = plt.subplots(figsize=(5.6, 4.0), layout="constrained")
    t = np.linspace(0, 2 * np.pi, 700, endpoint=False)
    rim = (1.7 + 0.35 * np.cos(2 * t) + 0.2 * np.sin(3 * t)) * np.exp(1j * t)
    hole = 0.35 + 0.1j + 0.28 * np.exp(1j * t)
    x, y = np.meshgrid(np.linspace(-2.3, 2.3, 280), np.linspace(-1.9, 1.9, 230))
    z = x + 1j * y
    away = np.minimum(*(np.abs(z[..., None] - c).min(-1) for c in (rim, hole)))
    inside = Path(_xy(rim)).contains_points(_xy(z.ravel())).reshape(z.shape)
    inside &= np.abs(z - 0.35 - 0.1j) > 0.28
    depth = np.where(inside, away, 0)
    levels = [1 / 8, 1 / 5, 1 / 3, 1 / 2, 3]
    ax.contourf(x, y, depth, levels, colors=["#dfe6ee", "#bccbdc", "#8fa9c5", BLUE])
    ax.contour(x, y, depth, levels[:-1], colors=INK, linewidths=0.8)
    for curve in (rim, hole):
        ax.add_patch(Polygon(_xy(curve), fill=False, edgecolor=RUST, lw=2.4))
    _bare(ax, (-2.3, 2.3), (-1.75, 1.85))
    return fig


def _band(half: float, inner: float, outer: float, n: int = 260) -> np.ndarray:
    """Межа частини кільця |arg z| ≤ half — підкова з отвором ліворуч."""
    t = np.linspace(-half, half, n)
    r = np.linspace(inner, outer, n // 8)
    ends = r * np.exp(1j * half)
    return np.concatenate(
        [outer * np.exp(1j * t), ends[::-1], inner * np.exp(1j * t[::-1]), np.conj(ends)]
    )


@figure(
    f"{NODE}-poles",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Серце доведення теореми Рунге. Полюс дроби $\\frac1{a-z}$ (іржава точка) виводимо з підкови $K$ через отвір. Кожен крок коротший за відстань до $K$ (круг), тому нову дробу можна розкласти за степенями старої. Опинившись поза пунктирним кругом, полюс стає нешкідливим: далі працює звичайний ряд Тейлора.",
)
def poles(rng):
    fig, ax = plt.subplots(figsize=(6.2, 4.4), layout="constrained")
    shape = _band(0.75 * np.pi, 0.8, 1.25)
    ax.add_patch(Polygon(_xy(shape), facecolor="#bccbdc", edgecolor=BLUE, lw=2))
    ax.text(1.02, 0, "$K$", ha="center", va="center", fontsize=16)
    ax.add_patch(Circle((0, 0), 1.3, fill=False, edgecolor=INK, ls="--", lw=1.1))
    way = [0.25 + 0.1j]
    while way[-1].real > -2.6:
        reach = np.abs(shape - way[-1]).min()
        goal = -0.9 + 0j if way[-1].real > -0.8 else way[-1] - 1
        step = goal - way[-1]
        way.append(way[-1] + step * min(1, 0.72 * reach / abs(step)))
        if len(way) > 14:
            break
    way = np.array(way)
    trail = ax.plot([], [], "o-", color=RUST, lw=1.6, ms=4)[0]
    disk = Circle((0, 0), 0.1, facecolor=GOLD, alpha=0.28, edgecolor=GOLD, lw=1.5)
    ax.add_patch(disk)
    dot = ax.plot([], [], "o", color=RUST, ms=11, mec=INK, zorder=6)[0]
    _bare(ax, (-3.6, 1.6), (-1.6, 1.6))
    beat = 14

    def draw(k):
        j, s = divmod(k, beat)
        j = min(j, len(way) - 1)
        a = way[j]
        b = way[min(j + 1, len(way) - 1)]
        disk.center = (a.real, a.imag)
        disk.set_radius(np.abs(shape - a).min() * _ease(s / 4))
        z = a + (b - a) * _ease((s - 5) / 7)
        dot.set_data([z.real], [z.imag])
        path = np.append(way[: j + 1], z)
        trail.set_data(path.real, path.imag)
        return []

    return FuncAnimation(fig, draw, frames=beat * len(way) + 8)


@figure(
    f"{NODE}-runge",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Наближення $\\frac1z$ многочленами на синій множині; чим темніше, тим менша похибка. Ліворуч у підкови є отвір, і зі зростанням степеня вся вона потрапляє в темну зону. Праворуч кільце замкнене: принцип максимуму не дає многочлену стати близьким до $\\frac1z$, похибка не падає нижче від $1$.",
)
def runge(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.4), layout="constrained")
    g = np.linspace(-1.7, 1.7, 220)
    z = g + 1j * g[:, None]
    open_, ring = _band(0.6 * np.pi, 0.9, 1.1), np.exp(2j * np.pi * np.arange(400) / 400)
    images = []
    for ax, shape in zip(axes, (open_, ring), strict=True):
        images.append(
            ax.imshow(
                0 * g + 0 * g[:, None],
                extent=(-1.7, 1.7, -1.7, 1.7),
                origin="lower",
                cmap="YlOrBr_r",
            )
        )
        images[-1].set_clim(-2.5, 1.5)
        ax.add_patch(Polygon(_xy(shape), fill=False, edgecolor=BLUE, lw=2.6))
        ax.plot([0], [0], "x", color=INK, ms=8, mew=2)
        _bare(ax, (-1.7, 1.7), (-1.7, 1.7))
    titles = [ax.set_title("") for ax in axes]

    def draw(k):
        degree = 2 * min(k, 24)
        for image, title, shape in zip(images, titles, (open_, ring), strict=True):
            fit = P.Fit(shape, 1 / shape, degree)
            with np.errstate(all="ignore"):
                error = np.log10(np.abs(fit(z) - 1 / z) + 1e-9)
            image.set_data(np.nan_to_num(error, nan=9, posinf=9))
            title.set_text(f"степінь {degree}, похибка {fit.error:.2g}".replace(".", ","))
        return []

    return FuncAnimation(fig, draw, frames=32)


@figure(
    f"{NODE}-comet",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Комета з ексцентриситетом $0{,}9$. Унизу час як комплексна змінна: ряд Тейлора розв'язку збігається в крузі до найближчої особливості (хрестики). На дійсній осі їх не видно, але саме вони задають крок. Біля Сонця круг дуже малий, далеко — величезний. Точки на орбіті — усі потрібні кроки за оберт.",
)
def comet(rng):
    fig, (a, b) = plt.subplots(
        2, 1, figsize=(7.0, 5.6), layout="constrained", height_ratios=(1, 1.15)
    )
    e = 0.9
    t, z, _, _ = P.kepler_orbit(e, 20)
    s = P.kepler_singularity(e)
    u = np.linspace(0, 2 * np.pi, 400)
    path = np.cos(u) - e + 1j * math.sqrt(1 - e * e) * np.sin(u)
    a.plot(path.real, path.imag, color=GREY, lw=1)
    a.plot(z.real, z.imag, "o", color=BLUE, ms=3.5)
    a.plot([0], [0], "o", color=GOLD, ms=15, mec=INK)
    body = a.plot([], [], "o", color=RUST, ms=10, mec=INK, zorder=6)[0]
    _bare(a, (-2.05, 0.25), (-0.5, 0.5))
    b.axhline(0, color=INK, lw=1)
    for c in (0, 2 * np.pi):
        b.plot([c, c], [s, -s], "x", color=INK, ms=7, mew=1.8, zorder=5)
    b.plot(t, 0 * t, "o", color=BLUE, ms=3.5)
    disk = Circle((0, 0), 0.1, facecolor=GOLD, alpha=0.3, edgecolor=RUST, lw=1.6)
    b.add_patch(disk)
    now = b.plot([], [], "o", color=RUST, ms=8, mec=INK, zorder=6)[0]
    b.set(xlim=(-0.6, 2 * np.pi + 0.6), ylim=(-1.7, 1.7), aspect="equal", yticks=[-1, 0, 1])
    b.set_xticks([0, np.pi, 2 * np.pi], ["$0$", "$\\pi$", "$2\\pi$"])
    b.set(xlabel="$\\operatorname{Re}t$", ylabel="$\\operatorname{Im}t$")

    def draw(k):
        i = min(k // 2, len(t) - 1)
        body.set_data([z[i].real], [z[i].imag])
        now.set_data([t[i]], [0])
        disk.center = (t[i], 0)
        disk.set_radius(math.hypot(min(t[i], 2 * np.pi - t[i]), s))
        return []

    return FuncAnimation(fig, draw, frames=2 * len(t) + 8)


@figure(
    f"{NODE}-polymer",
    node=NODE,
    caption="Ліворуч ланцюжок із $400$ ланок, який ніде себе не перетинає. Праворуч дві оцінки числа $\\mu$ за точними кількостями ланцюжків: корінь за Коші — Адамаром (сіре) підходить дуже повільно, а відношення з поправкою на $\\frac1n$ (синє) вже на двадцятій ланці дає три правильні цифри.",
)
def polymer(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.0, 3.8), layout="constrained")
    # поворот випадкової частини: рівномірний розподіл на ланцюжках без самоперетинів
    walk = np.arange(401) + 0j
    turns = (1j, -1, -1j)
    for _ in range(6000):
        k = int(rng.integers(1, 400))
        tail = walk[k] + (walk[k + 1 :] - walk[k]) * turns[rng.integers(3)]
        if rng.random() < 0.5:
            tail = walk[k] + np.conj(walk[k + 1 :] - walk[k])
        tail = np.round(tail.real) + 1j * np.round(tail.imag)
        if not np.isin(tail, walk[: k + 1]).any():
            walk[k + 1 :] = tail
    a.plot(walk.real, walk.imag, color=BLUE, lw=1.7, solid_joinstyle="round")
    a.plot(walk[[0, -1]].real, walk[[0, -1]].imag, "o", color=RUST, ms=7, mec=INK, zorder=5)
    a.set_aspect("equal")
    a.set_axis_off()
    n = np.arange(1, len(P.WALKS))
    b.plot(
        n,
        np.array(P.WALKS[1:], dtype=float) ** (1 / n),
        "o-",
        color=GREY,
        ms=4,
        label="$\\sqrt[n]{c_n}$",
    )
    mu, _ = P.growth(P.WALKS)
    b.plot(np.arange(4, 4 + len(mu)), mu, "o-", color=BLUE, ms=4, label="за відношеннями")
    b.axhline(2.63816, color=RUST, ls="--")
    b.set(
        xlabel="кількість ланок $n$",
        ylabel="оцінка $\\mu$",
        ylim=(2.4, 3.6),
        xticks=range(0, 21, 5),
    )
    b.legend()
    return fig


def _spectra(n: int = 200) -> list[tuple[np.ndarray, str, str]]:
    t = (np.arange(n) + 0.5) / n
    return [
        (1 + 0.5 * np.exp(2j * np.pi * t), BLUE, "круг збоку від нуля"),
        (np.exp(1.5j * np.pi * (t - 0.5)), GREEN, "дуга з отвором у чверть кола"),
        (np.exp(2j * np.pi * t), RUST, "повне коло"),
    ]


@figure(
    f"{NODE}-solver",
    node=NODE,
    caption="Три системи з $200$ невідомими. Ліворуч їхні власні числа, хрестик — нуль. Праворуч залишок на кожному кроці. Коли власні числа оточують нуль, метод стоїть на місці до останнього кроку. Досить отвору в чверть кола, і він починає сходитися.",
)
def solver(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.0, 3.7), layout="constrained", width_ratios=(1, 1.35)
    )
    for z, tone, name in _spectra():
        size = 1 if tone != GREEN else 1.12
        a.plot(size * z.real, size * z.imag, "o", color=tone, ms=2.6)
        b.semilogy(np.maximum(P.residuals(z, 60), 1e-12), color=tone, lw=2.2, label=name)
    a.plot([0], [0], "x", color=INK, ms=10, mew=2.4)
    _bare(a, (-1.3, 1.65), (-1.3, 1.3))
    b.set(xlabel="крок", ylabel="відносний залишок", ylim=(1e-10, 4))
    b.legend(loc="lower right")
    return fig


@figure(
    f"{NODE}-disc",
    node=NODE,
    caption="Угорі доріжка диска: одиниця — перехід між ямкою й рівним місцем, між переходами від двох до десяти нулів. Унизу кількість дозволених слів (точки) росте як $R^{-n}$. Байт потребує $256$ слів, їх вистачає вперше при $n=14$: дозволених рівно $267$.",
)
def disc(rng):
    fig, (a, b) = plt.subplots(
        2, 1, figsize=(8.0, 4.5), layout="constrained", height_ratios=(1, 2.4)
    )
    gaps = [3, 4, 3, 7, 5, 3, 11, 4, 6, 3, 5]
    x = 1
    bits = [0] * (sum(gaps) + 2)
    for k, g in enumerate([*gaps, 1]):
        bits[x] = 1
        if k % 2 == 0:
            a.add_patch(plt.Rectangle((x, 0.35), g, 0.9, facecolor=GREY, edgecolor=INK, lw=1.2))
        x += g
    for k, bit in enumerate(bits):
        a.text(k, -0.35, str(bit), ha="center", fontsize=10, color=RUST if bit else INK)
    a.set(xlim=(-0.6, len(bits)), ylim=(-0.8, 1.5))
    a.set_axis_off()
    n = np.arange(1, 21)
    count = np.array([P.run_words(2, 10, int(k)) for k in n], dtype=float)
    radius = P.run_radius(2, 10)
    b.semilogy(n, 2.0**n, color=GREY, label="усі слова, $2^n$")
    b.semilogy(n, count[-1] * radius ** (20 - n), color=BLUE, lw=1.4, label="стала $\\cdot R^{-n}$")
    b.semilogy(n, count, "o", color=BLUE, ms=5, label="дозволені")
    b.axhline(256, color=RUST, ls="--", lw=1.2)
    b.plot([8, 14], [256, 267], "o", mfc="none", color=RUST, ms=13, mew=2)
    b.set(
        xlabel="довжина слова $n$",
        ylabel="кількість слів",
        xlim=(0.5, 20.5),
        ylim=(1, 1e5),
        xticks=[4, 8, 14, 20],
    )
    b.legend(loc="upper left")
    return fig
