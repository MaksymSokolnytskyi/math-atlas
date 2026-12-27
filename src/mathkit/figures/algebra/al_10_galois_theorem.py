"""Гл. 10 §7 Вінберга (с. 471–478) — основна теорема: дві решітки, періоди 17-кутника, дифузор
Шредера, геометрична медіана, згин паперу, норма в полі з 256 елементів."""

from __future__ import annotations

import math
from itertools import pairwise

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import galois_theory as T
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.10.07"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


def _ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


@figure(
    f"{NODE}-lattice",
    node=NODE,
    caption="Основна теорема для многочлена x⁴ − 2. Ліворуч — десять підгруп групи симетрій квадрата, праворуч — десять проміжних полів; відповідні стоять на однакових місцях. Угорі ліворуч група найменша, праворуч поле найбільше. Сині — нормальні підгрупи й поля, які самі є розширеннями Галуа. Іржаві пари міняються місцями.",
)
def lattice(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.6), layout="constrained")
    at = [(0, 3), (-2, 2), (-1, 2), (0, 2), (1, 2), (2, 2), (-1.3, 1), (0, 1), (1.3, 1), (0, 0)]
    edges = [
        (0, 1),
        (0, 2),
        (0, 3),
        (0, 4),
        (0, 5),
        (1, 6),
        (2, 6),
        (3, 6),
        (3, 7),
        (3, 8),
        (4, 8),
        (5, 8),
        (6, 9),
        (7, 9),
        (8, 9),
    ]
    normal = {0, 3, 6, 7, 8, 9}
    groups = [
        r"$e$",
        r"$\langle s\rangle$",
        r"$\langle r^2s\rangle$",
        r"$\langle r^2\rangle$",
        r"$\langle rs\rangle$",
        r"$\langle r^3s\rangle$",
        r"$\langle r^2,s\rangle$",
        r"$\langle r\rangle$",
        r"$\langle r^2,rs\rangle$",
        r"$D_4$",
    ]
    fields = [
        r"$\mathbb{Q}(a,i)$",
        r"$\mathbb{Q}(a)$",
        r"$\mathbb{Q}(ia)$",
        r"$\mathbb{Q}(\sqrt{2},i)$",
        r"$\mathbb{Q}(a+ia)$",
        r"$\mathbb{Q}(a-ia)$",
        r"$\mathbb{Q}(\sqrt{2})$",
        r"$\mathbb{Q}(i)$",
        r"$\mathbb{Q}(\sqrt{-2})$",
        r"$\mathbb{Q}$",
    ]
    for ax, names in zip(axes, (groups, fields), strict=True):
        for p, q in edges:
            ax.plot(*zip(at[p], at[q], strict=True), color=GREY, lw=1.6, zorder=1)
        for j, (xy, name) in enumerate(zip(at, names, strict=True)):
            c = BLUE if j in normal else RUST
            ax.text(
                *xy,
                name,
                ha="center",
                va="center",
                fontsize=12.5,
                color=c,
                zorder=3,
                bbox={"boxstyle": "round,pad=0.3", "fc": PAPER, "ec": c, "lw": 1.4},
            )
        ax.set(xlim=(-2.6, 2.6), ylim=(-0.35, 3.35))
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-periods",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Корені 17-го степеня з одиниці. Група Галуа циклічна порядку 16, у ній ланцюжок підгруп порядків 8, 4, 2. Кожна ділить 16 коренів на групи (кольори); ромби — суми коренів у групі, усі на дійсній осі. На кожному кроці сума розщеплюється на дві: це квадратне рівняння. Останній крок дає 2cos(2π/17).",
)
def periods(rng):
    fig, ax = plt.subplots(figsize=(7.2, 4.9), layout="constrained")
    s = np.linspace(0, TAU, 200)
    ax.plot(np.cos(s), np.sin(s), color=GREY, lw=1)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set(xlim=(-3.2, 2.5), ylim=(-1.95, 1.95), aspect="equal")
    ax.set_axis_off()
    ax.plot(1, 0, "o", ms=9, mfc=PAPER, mec=INK, zorder=3)
    order = [pow(3, j, 17) for j in range(16)]
    roots = np.exp(1j * TAU * np.array(order) / 17)
    dots = ax.scatter(roots.real, roots.imag, s=90, zorder=4)
    marks = ax.scatter(
        [0] * 16, [0] * 16, marker="D", s=70, zorder=5, edgecolors=INK, linewidths=0.8
    )
    cmap = plt.get_cmap("turbo")
    levels = [T.periods(17, c)[1].real for c in (1, 2, 4, 8)]
    pos = [np.array([lv[j % len(lv)] for j in range(16)]) for lv in levels]
    col = [
        np.array(
            [
                cmap(0.06 + 0.88 * (np.argsort(np.argsort(lv))[j % len(lv)] + 0.5) / len(lv))
                for j in range(16)
            ]
        )
        for lv in levels
    ]

    def draw(k):
        step = min(k // 25, 3)
        u = _ease((k - 25 * step) / 12) if step else 1
        prev = max(step - 1, 0)
        c = (1 - u) * col[prev] + u * col[step]
        x = (1 - u) * pos[prev] + u * pos[step]
        dots.set_facecolors(c)
        marks.set_offsets(np.column_stack([x, 0 * x]))
        marks.set_facecolors(c)
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-diffuser",
    node=NODE,
    caption="Звук падає згори. Ліворуч: переріз панелі, глибини колодязів 0, 1, 4, 2, 2, 4, 1 — остачі квадратів за модулем 7. Посередині: пласка стіна відбиває все в один бік. Праворуч: панель розсіює ту саму енергію в сім напрямків порівну. Кут — напрям відбиття, радіус — амплітуда, шкала спільна.",
)
def diffuser(rng):
    fig = plt.figure(figsize=(9.6, 3.0))
    ax = fig.add_axes((0.02, 0.12, 0.3, 0.76))
    s = [*T.wells(7)] * 2
    for n, h in enumerate(s):
        ax.bar(n + 0.5, 6 - h, 1, bottom=-6, color="#cdb892", lw=0)
        ax.plot([n, n], [-6, 0], color=INK, lw=1.8)
        ax.plot([n, n + 1], [-h, -h], color=INK, lw=1.4)
        ax.text(n + 0.5, 0.5, str(h), ha="center", va="bottom", fontsize=10)
    ax.plot([14, 14], [-6, 0], color=INK, lw=1.8)
    ax.set(xlim=(-0.2, 14.2), ylim=(-6, 2))
    ax.set_axis_off()
    th = np.linspace(-np.pi / 2, np.pi / 2, 2401)
    for j, phases in enumerate((np.zeros(7), TAU * np.array(T.wells(7)) / 7)):
        p = fig.add_axes((0.35 + 0.325 * j, -0.42, 0.31, 1.42), projection="polar")
        p.set_theta_zero_location("N")
        p.set_thetalim(-np.pi / 2, np.pi / 2)
        v = T.scattering(phases, 0.5 * np.sin(th), periods_count=4, width=0)
        p.fill(th, v, color=(RUST, BLUE)[j], alpha=0.35, lw=0)
        p.plot(th, v, color=(RUST, BLUE)[j], lw=1.6)
        p.set(ylim=(0, 1), yticks=(0.5, 1), xticks=np.radians([-45, 0, 45]))
        p.set_yticklabels([])
        p.tick_params(labelsize=9)
    return fig


@figure(
    f"{NODE}-median",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Де поставити склад, щоб сума відстаней до п'яти пунктів була найменшою? Лінії — рівні цієї суми. Метод Вайсфельда щоразу бере середнє з вагами, оберненими до відстаней. Товщина ниток — вага. Збігається швидко, але точної формули в радикалах для кінцевої точки немає.",
)
def median(rng):
    pts = T.pentagon((0, 1), (1, 2), 4.0)
    path = T.weiszfeld(pts, (3.1, 1.75), 14)
    fig, ax = plt.subplots(figsize=(6.4, 4.4), layout="constrained")
    x, y = np.meshgrid(np.linspace(-1.2, 4.8, 240), np.linspace(-2.6, 2.6, 200))
    total = sum(np.hypot(x - a, y - b) for a, b in pts)
    low = total.min()
    ax.contour(
        x,
        y,
        total,
        levels=low + np.array([0.02, 0.15, 0.5, 1, 1.7, 2.6, 3.8, 5.2]),
        colors=GREY,
        linewidths=1,
    )
    ax.plot(*pts.T, "o", color=INK, ms=11, zorder=4)
    ax.set(xlim=(-1.2, 4.8), ylim=(-2.6, 2.6), aspect="equal")
    ax.set_axis_off()
    threads = [ax.plot([], [], color=BLUE, zorder=2, solid_capstyle="round")[0] for _ in pts]
    (trail,) = ax.plot([], [], "o-", color=RUST, ms=4, lw=1.4, zorder=3)
    (dot,) = ax.plot([], [], "o", color=RUST, ms=11, zorder=5)

    def draw(k):
        i = min(k // 6, 12)
        q = path[i] + _ease((k - 6 * i) / 5) * (path[i + 1] - path[i])
        w = 1 / np.linalg.norm(pts - q, axis=1)
        for ln, p, t in zip(threads, pts, w / w.sum(), strict=True):
            ln.set_data([p[0], q[0]], [p[1], q[1]])
            ln.set_linewidth(16 * t)
        trail.set_data(np.append(path[: i + 1, 0], q[0]), np.append(path[: i + 1, 1], q[1]))
        dot.set_data([q[0]], [q[1]])
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-fold",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Аркуш згинають (чорна лінія) так, щоб синя точка лягла на синю пряму. Можливих згинів багато, вони дотикаються до параболи. Іржава точка тим часом описує криву (праворуч — її відстань до іржавої прямої). Умова «обидві точки на своїх прямих» — кубічне рівняння. Його більший корінь — 2cos(2π/7).",
)
def fold(rng):
    k, m, n = -1, -2, -1
    fig, (ax, side) = plt.subplots(
        1, 2, figsize=(8.6, 4.4), layout="constrained", width_ratios=(1.35, 1)
    )
    ax.axhline(-1, color=BLUE, lw=2)
    ax.axvline(k - n, color=RUST, lw=2)
    x = np.linspace(-5, 5, 200)
    ax.plot(x, x * x / 4, color=GREY, lw=1.2)
    p, q = np.array([0, 1.0]), np.array([k + n, m], float)
    ax.plot(*p, "o", color=BLUE, ms=10, zorder=5)
    ax.plot(*q, "o", color=RUST, ms=10, zorder=5)
    (crease,) = ax.plot([], [], color=INK, lw=2.4)
    (a,) = ax.plot([], [], ":", color=BLUE, lw=1.6)
    (b,) = ax.plot([], [], ":", color=RUST, lw=1.6)
    images = [
        ax.plot([], [], "o", mfc=PAPER, mec=c, mew=2.4, ms=10, zorder=6)[0] for c in (BLUE, RUST)
    ]
    ax.set(xlim=(-4.4, 4.4), ylim=(-4.2, 3.4), aspect="equal")
    ax.set_axis_off()
    ts = np.linspace(-2.1, 1.7, 300)
    side.axhline(0, color=RUST, lw=2)
    side.plot(ts, [T.fold(t, k, m, n)[1][0] - (k - n) for t in ts], color=INK, lw=1.8)
    roots = [2 * math.cos(TAU * j / 7) for j in (3, 2, 1)]
    side.plot(roots, [0, 0, 0], "o", color=RUST, ms=8, zorder=4)
    (now,) = side.plot([], [], "o", color=INK, ms=9, zorder=5)
    side.set(xlabel="нахил згину", xticks=(-2, -1, 0, 1), yticks=(0,), xlim=(-2.2, 1.8))
    stops = [-2.05, *roots, 1.6]
    way = []
    for u, v in pairwise(stops):
        way += [u + (v - u) * float(_ease(j / 20)) for j in range(20)]
        way += [v] * 8

    def draw(i):
        t = way[i]
        crease.set_data([-6, 6], [-6 * t - t * t, 6 * t - t * t])
        for start, end, line, dot in zip((p, q), T.fold(t, k, m, n), (a, b), images, strict=True):
            line.set_data([start[0], end[0]], [start[1], end[1]])
            dot.set_data([end[0]], [end[1]])
        now.set_data([t], [T.fold(t, k, m, n)[1][0] - (k - n)])
        return []

    return FuncAnimation(fig, draw, frames=len(way))


@figure(
    f"{NODE}-norm",
    node=NODE,
    caption="255 ненульових байтів AES, розкладених у таблицю 15 × 17. Клітинка (рядок a, стовпець b) — елемент g у степені a + 15b. Колір — норма, тобто добуток елемента на його спряжений. У кожному рядку норма стала й лежить у малому полі з 16 елементів (обведені). Тому обернення байта зводиться до обернення чотирьох бітів.",
)
def norm(rng):
    g = 3
    table = np.array([[T.gf256_pow(g, a + 15 * b) for b in range(17)] for a in range(15)])
    small = sorted({T.norm16(int(v)) for v in table.flat})
    fig, ax = plt.subplots(figsize=(8.4, 4.6), layout="constrained")
    colour = np.vectorize(lambda v: small.index(T.norm16(int(v))))(table)
    ax.imshow(colour, cmap="tab20", alpha=0.55, aspect="auto")
    for a in range(15):
        for b in range(17):
            v = int(table[a, b])
            inside = T.gf256_pow(v, 16) == v
            ax.text(
                b,
                a,
                f"{v:02x}",
                ha="center",
                va="center",
                fontsize=8.5,
                weight="bold" if inside else "normal",
            )
            if inside:
                ax.add_patch(
                    plt.Rectangle((b - 0.46, a - 0.44), 0.92, 0.88, fc="none", ec=INK, lw=2)
                )
    ax.set_axis_off()
    return fig
