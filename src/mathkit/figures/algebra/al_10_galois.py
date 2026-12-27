"""Гл. 10 §6 Вінберга (с. 465–471) — розширення Галуа: підрахунок автоморфізмів, кругові поля,
центрифуга, період 3, розпізнавання групи за простими числами, орбіти Фробеніуса."""

from __future__ import annotations

import itertools
import math
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle

from mathkit.core import galois as G
from mathkit.core.group_actions import cycle_type
from mathkit.core.groups import generate, identity, mul, sign
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.10.06"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


def _ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


@figure(
    f"{NODE}-tower",
    node=NODE,
    caption="Як рахують автоморфізми. Кожен поверх — приєднання одного кореня, кожне розгалуження — вибір, куди він може перейти. Ліворуч Q(∛2, ω): три вибори для ∛2, потім два для ω, разом 6 — скільки й вимірів. Праворуч саме Q(∛2) у собі: серед трьох коренів лише один дійсний, тож вибір один, хоча вимір 3. Гілки, яким немає куди йти, — пунктиром.",
)
def tower(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(8.8, 4.2), layout="constrained", width_ratios=(1.7, 1)
    )
    names = [r"$\sqrt[3]{2}$", r"$\omega\sqrt[3]{2}$", r"$\omega^2\sqrt[3]{2}$"]

    def node(ax, x, y, text, c, filled=True):
        ax.plot(x, y, "o", ms=13, mfc=c if filled else PAPER, mec=c, mew=1.8, zorder=3)
        if text and y == 1:
            ax.annotate(text, (x, y), (12, 0), textcoords="offset points", va="center", fontsize=13)
        elif text:
            ax.text(x, y + 0.13, text, ha="center", va="bottom", fontsize=13)

    for ax, ok in ((left, (1, 1, 1)), (right, (1, 0, 0))):
        node(ax, 0, 0, "", INK)
        for i, x in enumerate((-2, 0, 2)):
            ax.plot(
                [0, x],
                [0, 1],
                color=BLUE if ok[i] else GREY,
                lw=2.2,
                ls="-" if ok[i] else ":",
                zorder=1,
            )
            node(ax, x, 1, names[i], BLUE if ok[i] else GREY, bool(ok[i]))
            if ax is left:
                for j, dx in enumerate((-0.5, 0.5)):
                    ax.plot([x, x + dx], [1, 2], color=RUST, lw=2.2, zorder=1)
                    node(ax, x + dx, 2, (r"$\omega$", r"$\omega^2$")[j], RUST)
        ax.text(0, -0.2, r"$\mathbb{Q}$", ha="center", va="top", fontsize=15)
        ax.set(xlim=(-2.9, 3.6), ylim=(-0.55, 2.5))
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-chain",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Вісім стрілок одиничної довжини; кут кожної — ціле кратне 12°. Разом вони замикаються: сума нуль. Множимо всі кути на k (вісь праворуч). Ламана розкривається, але при k = 7, 11, 13, 17, 19, 23, 29 — числах, взаємно простих з 30, — знову точно замкнена. Це автоморфізми кругового поля: рівність нулю вони зберігають, а форму ні.",
)
def chain(rng):
    places = np.array([1, 5, 6, 12, 16, 18, 24, 25])
    n = 30
    fig = plt.figure(figsize=(8.2, 4.0))
    ax = fig.add_axes((0, 0, 0.47, 1))
    ax.set(xlim=(-3.1, 3.1), ylim=(-3.02, 3.02), aspect="equal")
    ax.set_axis_off()
    side = fig.add_axes((0.55, 0.2, 0.43, 0.62))
    ks = np.linspace(1, 29, 1500)
    size = abs(np.exp(1j * TAU * np.outer(ks, places) / n).sum(1))
    side.plot(ks, size, color=BLUE, lw=1.8)
    good = G.units(n)
    side.plot(good, [0] * len(good), "o", color=RUST, ms=7, zorder=4, clip_on=False)
    side.set(
        xlim=(1, 29),
        ylim=(0, 7),
        xticks=good,
        yticks=(0, 3, 6),
        xlabel="k",
        ylabel="розрив ламаної",
    )
    side.tick_params(axis="x", labelsize=9)
    (now,) = side.plot([], [], "o", color=INK, ms=7, zorder=5)
    cmap = plt.get_cmap("cividis")
    arts = []
    halts = [1, 7, 11, 13, 17, 19, 23, 29]
    path = []
    for a, b in itertools.pairwise(halts):
        path += [float(a)] * 5
        m = 5 * (b - a) // 2
        path += [a + (b - a) * float(_ease(j / m)) for j in range(1, m)]
    path += [29.0] * 8

    def draw(i):
        for art in arts:
            art.remove()
        arts.clear()
        k = path[i]
        pts = np.concatenate([[0], np.cumsum(np.exp(1j * TAU * k * places / n))])
        pts -= pts.mean()
        closed = abs(pts[-1] - pts[0]) < 1e-9
        for j, (p, q) in enumerate(itertools.pairwise(pts)):
            arts.append(
                ax.annotate(
                    "",
                    (q.real, q.imag),
                    (p.real, p.imag),
                    arrowprops={
                        "arrowstyle": "-|>",
                        "color": cmap(j / 8),
                        "lw": 3,
                        "mutation_scale": 18,
                        "shrinkA": 0,
                        "shrinkB": 0,
                    },
                )
            )
        if closed:
            arts.extend(ax.fill(pts.real, pts.imag, color=GOLD, alpha=0.25, lw=0))
        now.set_data([k], [abs(np.exp(1j * TAU * k * places / n).sum())])
        return []

    return FuncAnimation(fig, draw, frames=len(path))


@figure(
    f"{NODE}-centrifuge",
    node=NODE,
    caption="Ротори центрифуги на 12, 12, 30 і 7 гнізд; пробірки однакові. П'ять пробірок: трійка через 120° і пара навпроти (кольори). Сім: доповнення до п'яти. На 30 гніздах шість пробірок врівноважено несподівано: ні пар, ні трійок, ні п'ятірок тут немає. На семи гніздах жодна неповна розстановка не врівноважиться; хрестик — центр мас.",
)
def centrifuge(rng):
    sets = [
        (12, [[0, 4, 8], [1, 7]]),
        (12, [[2, 3, 5, 6, 9, 10, 11]]),
        (30, [[5, 6, 12, 18, 24, 25]]),
        (7, [[0, 2, 3, 5]]),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(9.2, 2.6), layout="constrained")
    for ax, (n, groups) in zip(axes, sets, strict=True):
        ax.add_patch(Circle((0, 0), 1.24, fc="#e6eaee", ec=INK, lw=1.4))
        full = {j: c for g, c in zip(groups, (BLUE, RUST), strict=False) for j in g}
        rad = 0.2 if n < 20 else 0.095
        for j in range(n):
            a = np.pi / 2 - TAU * j / n
            c = full.get(j)
            ax.add_patch(Circle((math.cos(a), math.sin(a)), rad, fc=c or PAPER, ec=INK, lw=0.9))
        m = G.root_sum(full, n) / len(full)
        # напрям відліку — згори за годинниковою стрілкою
        w = 1j * np.conj(m)
        ax.plot(w.real, w.imag, "x", color=GREEN if abs(m) < 1e-9 else RUST, ms=11, mew=3)
        ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), aspect="equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-period",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Відображення x → x² − 2 на відрізку [−2, 2]. Павутинка: вгору або вниз до параболи, потім убік до діагоналі. Майже всі траєкторії хаотичні (сіра), але є рівно два цикли періоду 3 — синій та іржавий. Числа кожного циклу — корені кубічного рівняння, а саме відображення циклічно їх переставляє: це і є твірна групи Галуа.",
)
def period(rng):
    fig, ax = plt.subplots(figsize=(5.4, 5.2), layout="constrained")
    x = np.linspace(-2, 2, 300)
    ax.plot(x, G.step(x), color=INK, lw=2)
    ax.plot(x, x, color=INK, lw=1)
    ax.set(
        xlim=(-2.12, 2.12),
        ylim=(-2.12, 2.12),
        aspect="equal",
        xticks=(-2, -1, 0, 1, 2),
        yticks=(-2, -1, 0, 1, 2),
    )

    def web(orbit):
        pts = [(orbit[0], orbit[0])]
        for a, b in itertools.pairwise(orbit):
            pts += [(a, b), (b, b)]
        return np.array(pts)

    noise = [0.3711]
    for _ in range(40):
        noise.append(G.step(noise[-1]))
    webs = [web(noise)]
    for c in G.cycles(3):
        webs.append(web([*c, c[0]]))
    grey = ax.plot([], [], color=GREY, lw=0.9, zorder=1)[0]
    lines = [ax.plot([], [], color=c, lw=2.8, zorder=3)[0] for c in (BLUE, RUST)]
    dots = [ax.plot([], [], "o", color=c, ms=8, mec=INK, zorder=4)[0] for c in (BLUE, RUST)]

    def draw(k):
        n = min(2 * k + 2, len(webs[0]))
        grey.set_data(*webs[0][:n].T)
        for j, (ln, d) in enumerate(zip(lines, dots, strict=True)):
            w = webs[j + 1]
            t = np.clip((k - 12 - 14 * j) / 12, 0, 1) * (len(w) - 1)
            i = int(t)
            if k < 12 + 14 * j:
                ln.set_data([], [])
                d.set_data([], [])
                continue
            head = w[i] + (t - i) * (w[min(i + 1, len(w) - 1)] - w[i])
            path = np.vstack([w[: i + 1], head])
            ln.set_data(*path.T)
            if k >= 38:  # точка біжить циклом
                u = ((k - 38) / 22 * 6) % 6
                i = int(u)
                head = w[i] + (u - i) * (w[i + 1] - w[i])
            d.set_data([head[0]], [head[1]])
        return []

    return FuncAnimation(fig, draw, frames=61)


def _type_shares(gens):
    group = generate(gens, mul, identity(5))
    c = Counter(cycle_type(g) for g in group)
    return {t: v / len(group) for t, v in c.items()}, len(group)


@figure(
    f"{NODE}-groups",
    node=NODE,
    caption="П'ять рівнянь п'ятого степеня. Стовпчики — як часто многочлен розпадається за простими модулями до 20 000 на множники степенів, указаних унизу. Риски — частка підстановок з такими довжинами циклів у групі. Вони збігаються: рахуючи остачі, ми бачимо групу Галуа. Порядки груп — 120, 60, 20, 10 і 5.",
)
def groups(rng):
    five = (1, 2, 3, 4, 0)
    turn, flip, swap, three = (0, 2, 4, 1, 3), (0, 4, 3, 2, 1), (1, 0, 2, 3, 4), (1, 2, 0, 3, 4)
    assert sign(three) == 1
    rows = [
        ([-1, -1, 0, 0, 0, 1], r"$x^5-x-1$", [five, swap]),
        ([16, 20, 0, 0, 0, 1], r"$x^5+20x+16$", [five, three]),
        ([-2, 0, 0, 0, 0, 1], r"$x^5-2$", [five, turn]),
        ([12, -5, 0, 0, 0, 1], r"$x^5-5x+12$", [five, flip]),
        ([1, 3, -3, -4, 1, 1], r"$x^5+x^4-4x^3-3x^2+3x+1$", [five]),
    ]
    types = [(1, 1, 1, 1, 1), (2, 1, 1, 1), (2, 2, 1), (3, 1, 1), (3, 2), (4, 1), (5,)]
    fig, axes = plt.subplots(len(rows), 1, figsize=(7.8, 6.6), layout="constrained", sharex=True)
    for ax, (f, name, gens), c in zip(axes, rows, PALETTE, strict=True):
        freq = G.type_frequencies(f, 20000)
        total = sum(freq.values())
        share, order = _type_shares(gens)
        x = np.arange(7)
        ax.bar(x, [freq[t] / total for t in types], 0.56, color=c, alpha=0.85)
        for i, t in enumerate(types):
            v = share.get(t, 0)
            ax.plot([i - 0.38, i + 0.38], [v, v], color=INK, lw=2)
        ax.text(
            6.55, 0.62, f"{name}\n{order}", ha="right", va="center", fontsize=12
        ) if order != 5 else ax.text(
            5.4, 0.62, f"{name}\n{order}", ha="right", va="center", fontsize=12
        )
        ax.set(ylim=(0, 0.9), yticks=(0, 0.5), xlim=(-0.6, 6.6))
    axes[-1].set_xticks(range(7), ["+".join(map(str, t)) for t in types])
    return fig


@figure(
    f"{NODE}-bch",
    node=NODE,
    caption="П'ятнадцять ненульових елементів поля з 16 елементів — степені однієї твірної. Піднесення до квадрата (стрілки) подвоює номер: це автоморфізм Фробеніуса. Корені многочлена з коефіцієнтами 0 і 1 приходять цілими орбітами. Щоб отримати чотири корені поспіль (1, 2, 3, 4), досить двох орбіт — синьої та іржавої. Це код, що виправляє дві помилки.",
)
def bch(rng):
    fig, ax = plt.subplots(figsize=(5.4, 5.2), layout="constrained")
    at = lambda k: np.array([math.sin(TAU * k / 15), math.cos(TAU * k / 15)])  # noqa: E731
    for orbit, c in zip(G.frobenius_orbits(15), (GREY, BLUE, RUST, GOLD, GREEN), strict=True):
        for k in orbit:
            p, q = at(k), at(2 * k % 15)
            if len(orbit) > 1:
                ax.annotate(
                    "",
                    q,
                    p,
                    arrowprops={
                        "arrowstyle": "-|>",
                        "color": c,
                        "lw": 2.2,
                        "shrinkA": 15,
                        "shrinkB": 15,
                        "mutation_scale": 15,
                        "connectionstyle": "arc3,rad=0.12",
                    },
                )
            ax.plot(*p, "o", ms=25, color=c, zorder=3)
            ax.text(
                *(p - np.array([0, 0.008])),
                str(k),
                color="white" if c != GREY else INK,
                ha="center",
                va="center",
                fontsize=12,
                zorder=4,
            )
    a = np.linspace(0.62, 4.38, 60)
    ax.plot(1.17 * np.sin(TAU * a / 15), 1.17 * np.cos(TAU * a / 15), color=INK, lw=2.4)
    ax.set(xlim=(-1.25, 1.25), ylim=(-1.2, 1.25), aspect="equal")
    ax.set_axis_off()
    return fig
