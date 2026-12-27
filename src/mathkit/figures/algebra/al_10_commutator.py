"""Гл. 10 §2 Вінберга (с. 448–451) — комутант: щілина після чотирьох поворотів, зсув як комутатор;
картина на цвяхах, кубик Рубіка, програма Баррінгтона, рівняння 5-го степеня, метелик Гофштадтера."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import commutator as K
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.10.02"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


def _space(size=(6.0, 5.4), zoom=1.0, box=1.0):
    fig = plt.figure(figsize=size)
    ax = fig.add_axes((-0.2, -0.2, 1.4, 1.4), projection="3d", computed_zorder=False)
    ax.set(xlim=(-box, box), ylim=(-box, box), zlim=(-box, box))
    ax.set_box_aspect((1, 1, 1), zoom=zoom)
    ax.set_axis_off()
    return fig, ax


def _rot(axis: int, a) -> np.ndarray:
    c, s = np.cos(a), np.sin(a)
    m = np.eye(3)
    i, j = (axis + 1) % 3, (axis + 2) % 3
    m[i, i], m[i, j], m[j, i], m[j, j] = c, -s, s, c
    return m


@figure(
    f"{NODE}-gap",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Комутатор двох поворотів на кут 30°: навколо осі x, навколо y, потім обидва назад. У комутативному світі чотири дуги замкнулися б. На сфері лишається щілина (золота) — і це поворот майже точно навколо третьої осі z, на кут, приблизно рівний добуткові двох кутів, 15°.",
)
def gap(rng):
    fig, ax = _space(zoom=1.1)
    u, v = np.meshgrid(np.linspace(0, TAU, 49), np.linspace(0, np.pi, 25))
    ball = np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)
    e = math.radians(30)
    # xyx⁻¹y⁻¹ діє справа наліво: спершу y⁻¹
    steps = [(1, -e, PURPLE), (0, -e, GREEN), (1, e, PURPLE), (0, e, GREEN)]
    starts = [
        np.array(p) / np.linalg.norm(p)
        for p in ((1, -0.35, 0.25), (-0.6, 0.8, 0.2), (-0.4, -0.9, -0.1))
    ]
    paths = []
    for p in starts:
        for axis, a, colour in steps:
            arc = np.array([_rot(axis, a * s) @ p for s in np.linspace(0, 1, 20)])
            paths.append((arc, colour))
            p = arc[-1]
    ends = [(starts[k], paths[4 * k + 3][0][-1]) for k in range(3)]
    arts = []

    def update(k):
        while arts:
            arts.pop().remove()
        az = 3.6 * k
        eye = np.array([math.cos(math.radians(az)) * 0.94, math.sin(math.radians(az)) * 0.94, 0.34])
        ax.view_init(20, az)
        arts.append(
            ax.plot_surface(*ball, color="#dfe6ee", alpha=0.55, lw=0, shade=False, zorder=2)
        )

        def draw(c, **kw):
            near = c @ eye > -0.02
            for mask, z, alpha in ((~near, 1, 0.25), (near, 4, 1)):
                part = np.where(mask[:, None], c, np.nan)
                arts.append(ax.plot(*part.T, alpha=alpha, zorder=z, **kw)[0])

        for arc, colour in paths:
            draw(arc * 1.01, color=colour, lw=3)
        for a, b in ends:
            t = np.linspace(0, 1, 9)[:, None]
            c = (1 - t) * a + t * b
            draw(1.02 * c / np.linalg.norm(c, axis=1)[:, None], color=GOLD, lw=5)
            for q, face in ((a, PAPER), (b, INK)):
                if q @ eye > 0:
                    arts.append(
                        ax.plot(*(1.03 * q)[:, None], "o", ms=7, color=face, mec=INK, zorder=5)[0]
                    )
        return []

    return FuncAnimation(fig, update, frames=100, blit=False)


@figure(
    f"{NODE}-shear",
    node=NODE,
    caption="Приклад 3 у дії (λ = 1,5, c = 0,8). Квадрат стискають і розтягують, зсувають, повертають розтяг, повертають зсув. Розтяги скоротилися, а зсуви — ні, бо другий робили в іншому масштабі. Залишок — чистий зсув на (λ² − 1)c. Тому кожен зсув є комутатором.",
)
def shear(rng):
    lam, c = 1.5, 0.8
    x, y = np.diag([lam, 1 / lam]), np.array([[1, c], [0, 1]])
    # комутатор xyx⁻¹y⁻¹ діє справа наліво
    steps = [np.eye(2), np.linalg.inv(y), np.linalg.inv(x), y, x]
    titles = [
        "початок",
        "$y^{-1}$: зсув",
        "$x^{-1}$: стиск",
        "$y$: зсув назад",
        "$x$: розтяг назад",
    ]
    fig, axes = plt.subplots(1, 5, figsize=(11.6, 2.7), layout="constrained")
    shape = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]) - 0.5
    flag = np.array([[0.2, 0.15], [0.2, 0.85], [0.75, 0.68], [0.2, 0.5]]) - 0.5
    total = np.eye(2)
    for ax, m, title in zip(axes, steps, titles, strict=True):
        total = m @ total
        ax.fill(*(shape @ total.T).T, fc=BLUE, alpha=0.18, lw=0)
        ax.plot(*(shape @ total.T).T, color=INK, lw=1.8)
        ax.fill(*(flag @ total.T).T, color=RUST, lw=0)
        ax.set(xlim=(-1.25, 1.25), ylim=(-0.95, 0.95), aspect="equal", title=title)
        ax.set_axis_off()
    return fig


def _rope(word, nails, turn=0.33, n=44):
    """Початкова крива: з картини вгору, петлі навколо цвяхів за словом, назад до картини."""
    points = [np.array([-0.35, -1.6])]
    for step, x in enumerate(word):
        c = nails[abs(x) - 1]
        r = turn + 0.045 * step
        a = np.linspace(0, TAU, n) * (1 if x > 0 else -1) - np.pi / 2
        points += [c + r * np.array([math.cos(t), math.sin(t)]) for t in a]
    points.append(np.array([0.35, -1.6]))
    p = np.array(points)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    grid = np.linspace(0, s[-1], 240)
    return np.stack([np.interp(grid, s, p[:, k]) for k in (0, 1)], axis=1)


def _settle(p, nails, steps, length, radius=0.09, pull=0.0005, record=1):
    """Легка нитка без тертя: сталі відрізки, цвяхи-диски, важка картина на обох кінцях."""
    p, old, out = p.copy(), p.copy(), []
    full = np.linalg.norm(np.diff(p, axis=0), axis=1).sum()
    light = np.ones((len(p), 1))
    light[[0, -1]] = 0.004  # обернена маса кінців
    for step in range(steps):
        # на початку довжину скорочуємо поступово, щоб нитка не перескочила цвях
        seg = max(length, full + (length - full) * step / 200) / (len(p) - 1)
        p, old = p + 0.985 * (p - old) - [0, pull], p
        for _ in range(60):
            for start in (0, 1):
                a, b = np.arange(start, len(p) - 1, 2), np.arange(start + 1, len(p), 2)
                d = p[b] - p[a]
                far = np.linalg.norm(d, axis=1)[:, None] + 1e-12
                fix = d * np.maximum(1 - seg / far, 0) / (light[a] + light[b])
                p[a] += light[a] * fix
                p[b] -= light[b] * fix
            mid = (p[0] + p[-1]) / 2
            p[0], p[-1] = np.add(mid, [-0.35, 0]), np.add(mid, [0.35, 0])
            for c in nails:
                d = p - c
                r = np.linalg.norm(d, axis=1)[:, None]
                p = np.where(r < radius, c + d * radius / np.maximum(r, 1e-9), p)
        if step % record == 0:
            out.append(p.copy())
    return out


@figure(
    f"{NODE}-nails",
    node=NODE,
    kind="webp",
    fps=16,
    caption="До задачі 1. Обидві картини висять на двох цвяхах, і в обох витягують лівий. Зліва мотузку просто перекинуто через цвяхи: картина лишається на другому. Справа мотузку намотано за словом-комутатором: петля вперед навколо першого, навколо другого, назад навколо першого, назад навколо другого. Без одного цвяха решта петель скорочується, і картина падає.",
)
def nails(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 5.2), layout="constrained")
    pins = [np.array([-0.75, 0.6]), np.array([0.75, 0.6])]
    scenes = []
    for word in ((-1, -2), K.word_commutator((1,), (2,))):
        p = _rope(word, pins)
        length = 5.2 if len(word) == 2 else 9.0
        hang = _settle(p, pins, 420, length, pull=0.0002)[-1:]
        scenes.append(hang * 14 + _settle(hang[0], pins[1:], 340, length, record=4))
    for ax in axes:
        ax.set(xlim=(-1.9, 1.9), ylim=(-3.4, 1.3), aspect="equal")
        ax.set_axis_off()
    arts = []

    def update(k):
        while arts:
            arts.pop().remove()
        for ax, scene in zip(axes, scenes, strict=True):
            p = scene[k]
            arts.append(ax.plot(*p.T, color=RUST, lw=2, zorder=3)[0])
            for i, c in enumerate(pins):
                if i or k < 14:
                    arts.append(ax.plot(*c, "o", ms=11, color=INK, zorder=5)[0])
                else:
                    arts.append(ax.plot(*c, "o", ms=11, mfc="none", mec=GREY, zorder=1)[0])
            x, y = (p[0] + p[-1]) / 2
            frame = plt.Rectangle(
                (x - 0.62, y - 0.85), 1.24, 0.85, fc="#e8d3b0", ec=INK, lw=2, zorder=4
            )
            arts.append(ax.add_patch(frame))
            hill = np.array(
                [[-0.5, -0.72], [-0.2, -0.32], [0.05, -0.55], [0.25, -0.25], [0.5, -0.72]]
            )
            arts.append(ax.fill(*np.add(hill, [x, y]).T, color=GREEN, lw=0, zorder=5)[0])
        return []

    return FuncAnimation(fig, update, frames=len(scenes[0]), blit=False)


@figure(
    f"{NODE}-rubik",
    node=NODE,
    kind="webp",
    fps=16,
    caption="До задачі 2: комутатор ходів R U R′ і D. Перша трійка ходів і поворот нижньої грані зачіпають лише один спільний кутик. Тому після «зробити, зробити, скасувати, скасувати» майже все вертається на місце, і рухаються рівно три кутики — по колу.",
)
def rubik(rng):
    fig, ax = _space(size=(5.4, 5.4), zoom=0.72, box=1.75)
    colours = {
        (0, 1): RUST,
        (0, -1): GOLD,
        (2, 1): "#f4f1e6",
        (2, -1): "#e6cf4a",
        (1, 1): BLUE,
        (1, -1): GREEN,
    }
    word = "R U R' D R U' R' D'".split()
    places = K.stickers()
    corners = [np.array(c) for c in itertools.product((-0.44, 0.44), repeat=2)]
    corners = [corners[0], corners[1], corners[3], corners[2]]
    quads, tints = [], []
    for cube, normal in places:
        axis = int(np.argmax(np.abs(normal)))
        flat = np.zeros((4, 3))
        flat[:, [k for k in range(3) if k != axis]] = corners
        for lift, size in ((0.5, 1.13), (0.51, 1.0)):
            quads.append(np.array(cube) + lift * np.array(normal) + size * flat)
            tints.append("#2b2b2b" if lift == 0.5 else colours[axis, normal[axis]])
    quads = np.array(quads)
    states, p = [quads], quads
    turns = []
    for name in word:
        axis, sign = K.FACES[name[0]]
        turns.append((axis, sign, -1 if name.endswith("'") else 1))
        m = K.quarter(*turns[-1])
        layer = p.mean(axis=1)[:, axis] * sign > 0.5
        p = np.where(layer[:, None, None], p @ m.T, p)
        states.append(p)
    group = Poly3DCollection([], zorder=3)
    ax.add_collection3d(group)
    per, rest = 11, 26
    frames = per * len(word) + rest

    def update(k):
        step = min(k // per, len(word))
        q = states[step]
        if step < len(word):
            axis, sign, way = turns[step]
            s = min((k % per) / (per - 3), 1)
            m = K.quarter(axis, sign, way * (s * s * (3 - 2 * s)) + 1e-9)
            layer = q.mean(axis=1)[:, axis] * sign > 0.5
            q = np.where(layer[:, None, None], q @ m.T, q)
        el, az = 28, -52 + 14 * math.sin(TAU * k / frames)
        ax.view_init(el, az)
        a, e = math.radians(az), math.radians(el)
        eye = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
        order = np.argsort(q.mean(axis=1) @ eye + 0.02 * (np.arange(len(q)) % 2))
        group.set_verts(list(q[order]))
        group.set_facecolor([tints[i] for i in order])
        group.set_edgecolor("none")
        group.set_sort_zpos(0)
        return []

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-program",
    node=NODE,
    caption="До задачі 3: програма з чотирьох кроків, що обчислює «і» двох бітів. На кожному кроці машина дивиться на один біт і, якщо він 1, переставляє п'ять проводів, а якщо 0 — нічого не робить. Якщо хоч один біт нульовий, перестановки взаємно скорочуються. Лише для (1, 1) лишається комутатор — цикл, і сигнал із нижнього проводу виходить в іншому місці.",
)
def program(rng):
    both = K.conjunction(lambda a: K.bit(0, a), lambda a: K.bit(1, a))(K.CYCLE_A)
    fig, axes = plt.subplots(2, 2, figsize=(10.4, 4.6), layout="constrained")
    s = np.linspace(0, 1, 30)
    ease = s * s * (3 - 2 * s)
    for ax, bits in zip(axes.flat, itertools.product((0, 1), repeat=2), strict=True):
        where = list(range(5))
        # добуток підстановок діє справа наліво, тому кроки йдуть з кінця
        for step, (k, one, zero) in enumerate(reversed(both)):
            p = one if bits[k] else zero
            for start in range(5):
                a, b = where[start], p[where[start]]
                ax.plot(
                    step + s,
                    a + (b - a) * ease,
                    color=RUST if start == 0 else BLUE,
                    lw=3.4 if start == 0 else 1.3,
                    alpha=1 if start == 0 else 0.55,
                    zorder=3 if start == 0 else 2,
                )
                where[start] = b
            ax.text(
                step + 0.5,
                4.75,
                f"$b_{k + 1}={bits[k]}$",
                ha="center",
                fontsize=11,
                color=INK if bits[k] else "#999999",
            )
        ax.plot(0, 0, "o", color=RUST, ms=9)
        ax.plot(4, where[0], "o", color=RUST, ms=9)
        for x in range(5):
            ax.axvline(x, color=GREY, lw=0.8, zorder=1)
        ax.set(xlim=(-0.15, 4.15), ylim=(-0.4, 5.3))
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-quintic",
    node=NODE,
    kind="webp",
    fps=20,
    caption="До задачі 4. Ліворуч число t обходить дві точки розгалуження: одну, другу, потім обидві у зворотному порядку. Посередині — п'ять коренів рівняння z⁵ − z + t = 0: кожна петля міняє місцями два з них, а комутатор петель переставляє три по колу. Праворуч радикал з того самого t: після комутатора він завжди вертається. Отже, одним шаром радикалів корені не записати.",
)
def quintic(rng):
    path = K.path_commutator(K.loop(0), K.loop(1))
    roots = K.follow_roots(path)
    rad = K.follow_radical(path**4 - 256 / 3125, 2)
    rad = rad / np.abs(rad).max()
    fig, axes = plt.subplots(1, 3, figsize=(11.2, 4.0), layout="constrained")
    for ax, lim, title in zip(
        axes, (0.75, 1.35, 1.15), ("$t$", "корені", r"$\sqrt{t^4-\frac{256}{3125}}$"), strict=True
    ):
        ax.axhline(0, color=GREY, lw=0.7)
        ax.axvline(0, color=GREY, lw=0.7)
        ax.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal", title=title)
        ax.set_axis_off()
    axes[0].plot(K.BRANCH.real, K.BRANCH.imag, "x", color=INK, ms=10, mew=2.2)
    axes[0].plot(path.real, path.imag, color=BLUE, lw=1, alpha=0.35)
    tints = (RUST, BLUE, GREEN, PURPLE, GOLD)
    trails = [axes[1].plot([], [], color=c, lw=1.6, alpha=0.6)[0] for c in tints]
    dots = [axes[1].plot([], [], "o", color=c, mec=INK, ms=11, zorder=4)[0] for c in tints]
    axes[1].plot(roots[0].real, roots[0].imag, "o", mfc="none", mec=GREY, ms=17, zorder=1)
    (spot,) = axes[0].plot([], [], "o", color=RUST, mec=INK, ms=10, zorder=4)
    (tail,) = axes[2].plot([], [], color=RUST, lw=1.6, alpha=0.6)
    (end,) = axes[2].plot([], [], "o", color=RUST, mec=INK, ms=11, zorder=4)
    axes[2].plot(rad[0].real, rad[0].imag, "o", mfc="none", mec=GREY, ms=17)

    def update(k):
        i = min(4 * k, len(path) - 1)
        spot.set_data([path[i].real], [path[i].imag])
        for c in range(5):
            trails[c].set_data(roots[: i + 1, c].real, roots[: i + 1, c].imag)
            dots[c].set_data([roots[i, c].real], [roots[i, c].imag])
        tail.set_data(rad[: i + 1].real, rad[: i + 1].imag)
        end.set_data([rad[i].real], [rad[i].imag])
        return []

    return FuncAnimation(fig, update, frames=len(path) // 4 + 22, blit=False)


@figure(
    f"{NODE}-butterfly",
    node=NODE,
    caption="До задачі 5: дозволені енергії електрона у квадратній ґратці (по горизонталі) залежно від магнітного потоку крізь клітинку, у квантах (по вертикалі). При потоці p/q спектр розпадається на q смуг: 1/2 — дві, що торкаються, 1/3 — три. Для сусідніх дробів кількості зовсім різні, і виходить фрактал — метелик Гофштадтера.",
)
def butterfly(rng):
    fig, ax = plt.subplots(figsize=(8.4, 7.2), layout="constrained")
    lines, tints = [], []
    ramp = plt.matplotlib.colors.LinearSegmentedColormap.from_list("b", [BLUE, PURPLE, RUST])
    for q in range(1, 48):
        for p in range(q + 1):
            if math.gcd(p, q) == 1:
                for a, b in K.bands(p, q):
                    lines.append([(a, p / q), (max(b, a + 0.004), p / q)])
                    tints.append(ramp((a + b + 8) / 16))
    ax.add_collection(
        plt.matplotlib.collections.LineCollection(lines, colors=tints, lw=1.1, rasterized=True)
    )
    ax.set(xlim=(-4.1, 4.1), ylim=(-0.01, 1.01), xlabel="енергія", ylabel="потік крізь клітинку")
    ax.set_yticks(
        [0, 1 / 4, 1 / 3, 1 / 2, 2 / 3, 3 / 4, 1], ["0", "1/4", "1/3", "1/2", "2/3", "3/4", "1"]
    )
    return fig
