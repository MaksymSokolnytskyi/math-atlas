"""Арнольд, §36 — оберти поля, сума індексів, поле з однією особливою точкою на сфері; рельєф, лінза,
відбиток пальця, токамак."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import PolyCollection
from matplotlib.patches import Rectangle

from mathkit.core import vector_index as V
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.05.36"
GREY = "#bbbbbb"
PALE = "#cfcaba"


def _power(n):
    def v(x, y):
        z = x + 1j * np.asarray(y)
        w = z**n if n >= 0 else np.conj(z) ** (-n)
        return w.real, w.imag

    return v


def _plain(ax, r):
    ax.set(xlim=(-r, r), ylim=(-r, r))
    ax.set_aspect("equal")
    ax.set_axis_off()


@figure(
    f"{NODE}-turning",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Індекс: обходимо точку й рахуємо, скільки разів повернувся вектор поля. Угорі поле й точка обходу, унизу той самий вектор, відкладений від центра. За один обхід він робить $1$, $-1$, $2$ і $-2$ оберти: вузол, сідло, диполь, «мавпяче сідло».",
)
def turning(rng):
    fig, axes = plt.subplots(2, 4, figsize=(9.6, 4.6), layout="constrained", height_ratios=(2, 1))
    fields = [_power(n) for n in (1, -1, 2, -2)]
    ring = V.circle((0, 0), 1.0, 121)
    g = np.linspace(-1.6, 1.6, 60)
    x, y = np.meshgrid(g, g)
    parts = []
    for ax, low, v in zip(axes[0], axes[1], fields, strict=True):
        ax.streamplot(g, g, *v(x, y), color=GREY, density=0.75, linewidth=0.8, arrowsize=0.8)
        ax.plot(*ring.T, color=INK, lw=1.2)
        ax.plot(0, 0, "o", color=INK, ms=6)
        low.plot(*ring.T, color=GREY, lw=1)
        _plain(ax, 1.7)
        _plain(low, 1.75)
        arrow = ax.quiver(
            [1],
            [0],
            [1],
            [0],
            color=RUST,
            scale=1,
            scale_units="xy",
            angles="xy",
            width=0.018,
            zorder=9,
        )
        hand = low.quiver(
            [0],
            [0],
            [1],
            [0],
            color=RUST,
            scale=1,
            scale_units="xy",
            angles="xy",
            width=0.018,
            zorder=9,
        )
        trail = low.plot([], [], color=BLUE, lw=2)[0]
        parts.append((arrow, hand, trail))

    def draw(k):
        for (arrow, hand, trail), v in zip(parts, fields, strict=True):
            w = np.stack(v(*ring[: k + 1].T), 1)
            arrow.set_offsets(ring[k : k + 1])
            arrow.set_UVC(*(0.65 * w[-1:]).T)
            hand.set_UVC(*w[-1:].T)
            a = np.unwrap(np.arctan2(w[:, 1], w[:, 0]))
            r = 1.12 + 0.5 * np.abs(a - a[0]) / (4 * np.pi)
            trail.set_data(r * np.cos(a), r * np.sin(a))
        return []

    return FuncAnimation(fig, draw, frames=121)


@figure(
    f"{NODE}-hunt",
    node=NODE,
    caption="Теорема про суму як алгоритм. Квадрат поділено на $2\\times2$, $4\\times4$, $8\\times8$, $32\\times32$ клітинок; зафарбовано ті, на межі яких поле робить ненульове число обертів: сині $+1$, іржаві $-1$. Грубий поділ не бачить пар, що гасять одна одну; дрібний знаходить усі сім точок. Сума завжди $+1$.",
)
def hunt(rng):
    def v(x, y):
        return x + 2.3 * np.sin(2 * y) - 0.3, y - 2.4 * np.sin(1.9 * x + 0.5) + 0.2

    fig, axes = plt.subplots(1, 4, figsize=(10.4, 2.8), layout="constrained")
    g = np.linspace(-3, 3, 80)
    x, y = np.meshgrid(g, g)
    for ax, n in zip(axes, (2, 4, 8, 32), strict=True):
        ax.streamplot(g, g, *v(x, y), color=GREY, density=0.9, linewidth=0.7, arrowsize=0.7)
        w = 6 / n
        for a in range(n):
            for b in range(n):
                i = round(V.turns(v, V.square(a * w - 3, b * w - 3, w)))
                if i:
                    tone = BLUE if i > 0 else RUST
                    ax.add_patch(
                        Rectangle(
                            (a * w - 3, b * w - 3),
                            w,
                            w,
                            facecolor=tone,
                            alpha=0.4,
                            edgecolor=tone,
                            lw=1.4,
                            zorder=5,
                        )
                    )
        ax.add_patch(Rectangle((-3, -3), 6, 6, facecolor="none", edgecolor=INK, lw=1.4))
        _plain(ax, 3.06)
    return fig


def _view(spin, tilt=0.35):
    c, s, e, f = math.cos(spin), math.sin(spin), math.cos(tilt), math.sin(tilt)
    return np.array([[-s, c, 0], [-f * c, -f * s, e], [e * c, e * s, f]])


def _front(ax, n, **style):
    return [ax.plot([], [], **style)[0] for _ in range(n)]


@figure(
    f"{NODE}-dipole",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Поле на сфері з єдиною особливою точкою. Паралельні прямі площини, перенесені на сферу стереографічною проєкцією, стають колами через полюс. Навколо нього поле робить два оберти — рівно стільки, скільки в сумі мусить мати будь-яке поле на сфері.",
)
def dipole(rng):
    s = np.tan(np.linspace(-np.pi / 2 + 0.02, np.pi / 2 - 0.02, 220))
    lines = []
    for c in np.tan(np.linspace(-1.42, 1.42, 17)):
        u, w = s, np.full_like(s, c)
        q = 1 + u**2 + w**2
        lines.append(np.stack([2 * u / q, 2 * w / q, (q - 2) / q]))
    fig, ax = plt.subplots(figsize=(4.8, 4.8), layout="constrained")
    ring = np.linspace(0, 2 * np.pi, 200)
    ax.fill(np.cos(ring), np.sin(ring), color=PALE, alpha=0.35, lw=0)
    ax.plot(np.cos(ring), np.sin(ring), color=INK, lw=1.2)
    curves = _front(ax, len(lines), color=BLUE, lw=1.3)
    heads = ax.quiver(
        np.zeros(34),
        np.zeros(34),
        np.ones(34),
        np.ones(34),
        color=BLUE,
        scale=1,
        scale_units="xy",
        angles="xy",
        width=0.009,
    )
    pole = ax.plot([], [], "o", color=RUST, ms=10, zorder=9)[0]
    _plain(ax, 1.05)

    def draw(k):
        m = _view(2 * np.pi * k / 120, 0.35 + 0.55 * math.sin(2 * np.pi * k / 120) ** 2)
        at, to = [], []
        for line, p in zip(curves, lines, strict=True):
            q = m @ p
            line.set_data(np.where(q[2] > 0, q[0], np.nan), q[1])
            for j in (75, 145):
                d = q[:, j + 3] - q[:, j]
                n = np.linalg.norm(d)
                seen = q[2, j] > 0
                at.append(q[:2, j] if seen else (9, 9))
                to.append(0.07 * d[:2] / n)
        heads.set_offsets(at)
        heads.set_UVC(*np.array(to).T)
        n = m @ np.array([0, 0, 1.0])
        pole.set_data([n[0]], [n[1]])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-planet",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Випадковий рельєф на планеті. Іржаві точки — вершини, сині — дна западин, золоті ромби — перевали. Скільки б їх не було, вершини плюс западини мінус перевали — завжди $2$: це сума індексів поля «вгору схилом».",
)
def planet(rng):
    p, f = V.sphere_mesh(5)
    h = V.terrain(p, 5, scale=3.2)
    tops, passes, pits = V.kinds(f, h)
    order = plt.cm.gist_earth(np.clip((h[f].mean(1) + 3) / 6.4, 0, 1))
    fig, ax = plt.subplots(figsize=(4.8, 4.8), layout="constrained")
    skin = ax.add_collection(PolyCollection([], linewidths=0.3))
    marks = [
        ax.plot([], [], s, color=c, ms=m, mec=INK, mew=0.7, zorder=9)[0]
        for s, c, m in (("^", RUST, 9), ("o", BLUE, 8), ("D", GOLD, 7))
    ]
    _plain(ax, 1.03)

    def draw(k):
        q = p @ _view(2 * np.pi * k / 120).T
        seen = q[f][:, :, 2].mean(1) > 0
        skin.set_verts(q[f[seen]][:, :, :2])
        skin.set_facecolor(order[seen])
        skin.set_edgecolor(order[seen])
        for mark, who in zip(marks, (tops, pits, passes), strict=True):
            w = q[who]
            w = w[w[:, 2] > 0.02]
            mark.set_data(w[:, 0], w[:, 1])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-lens",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Гравітаційна лінза. Ліворуч справжнє положення квазара відносно галактики, праворуч те, що видно: сині зображення мають індекс $+1$, іржаві $-1$. Квазар наближається до осі, і зображення з'являються парами різних знаків: $1$, $3$, $5$. Сума індексів завжди $1$.",
)
def lens(rng):
    path = np.stack([1.25 - 1.9 * np.linspace(0, 1, 75), 0.16 - 0.1 * np.linspace(0, 1, 75)], 1)
    seen = [V.images(tuple(s)) for s in path]
    g = np.linspace(-2.2, 2.2, 260)
    x, y = np.meshgrid(g, g)
    a, b = V.bend(x, y)
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.3), layout="constrained")
    axes[0].plot(*path.T, color=GREY, lw=1, ls="--")
    axes[0].plot(0, 0, "+", color=INK, ms=11)
    star = axes[0].plot([], [], "o", color=GOLD, ms=9, mec=INK)[0]
    glow = axes[1].imshow(
        np.zeros_like(x),
        extent=(-2.2, 2.2, -2.2, 2.2),
        origin="lower",
        cmap="cividis",
        vmin=0,
        vmax=1,
    )
    dots = axes[1].scatter([0], [0], s=70, edgecolors="white", linewidths=1.2, zorder=9)
    _plain(axes[0], 2.2)
    _plain(axes[1], 2.2)

    def draw(k):
        j = min(k, 149 - k)
        s = path[j]
        star.set_data([s[0]], [s[1]])
        glow.set_data(np.exp(-((x - a - s[0]) ** 2 + (y - b - s[1]) ** 2) / (2 * 0.07**2)))
        dots.set_offsets([(p, q) for p, q, _ in seen[j]])
        dots.set_facecolor([BLUE if i > 0 else RUST for *_, i in seen[j]])
        return []

    return FuncAnimation(fig, draw, frames=150)


def _comb(angle, rng, n=240, steps=36):
    """Візерунок ліній: шум, розмазаний уздовж поля напрямків, із підсиленням смуг певної ширини."""
    g = np.linspace(-1, 1, n)
    x, y = np.meshgrid(g, g)
    a = angle(x, y)
    img = rng.normal(size=(n, n))
    i, j = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    k = 2 * np.pi / 13
    for _ in range(9):
        total = np.zeros_like(img)
        for s in np.linspace(-7, 7, 15):
            for t in np.linspace(-9, 9, 19):
                w = math.exp(-(s**2) / 30 - t**2 / 34) * math.cos(k * t)
                r = np.clip((i + s * np.sin(a) + t * np.cos(a)).round().astype(int), 0, n - 1)
                c = np.clip((j + s * np.cos(a) - t * np.sin(a)).round().astype(int), 0, n - 1)
                total += w * img[r, c]
        img = np.tanh(3 * total / total.std())
    return img


@figure(
    f"{NODE}-fingerprint",
    node=NODE,
    caption="Три типи відбитків, намальовані за самим лише полем напрямків: дуга, петля, завиток. Сині точки — ядра (індекс $+\\frac12$), іржаві трикутники — дельти ($-\\frac12$). Їх порівну, бо вздовж краю поле не робить жодного оберту.",
)
def fingerprint(rng):
    kinds = [
        ([], []),
        ([(0.0, 0.15)], [(-0.55, -0.5)]),
        ([(0.0, 0.22), (0.02, -0.1)], [(0.62, -0.55), (-0.62, -0.55)]),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.4), layout="constrained")
    for ax, (cores, deltas) in zip(axes, kinds, strict=True):

        def angle(x, y, cores=cores, deltas=deltas):
            if not cores:
                return -0.9 * np.sin(np.pi * x) * np.exp(-(y**2) / 0.5)
            return V.ridges(x, y, cores, deltas)

        ax.imshow(
            _comb(angle, rng),
            cmap="bone",
            extent=(-1, 1, -1, 1),
            origin="lower",
            interpolation="bilinear",
        )
        for p in cores:
            ax.plot(*p, "o", color=BLUE, ms=11, mec="white", mew=1.5)
        for p in deltas:
            ax.plot(*p, "^", color=RUST, ms=12, mec="white", mew=1.5)
        _plain(ax, 1)
    return fig


@figure(
    f"{NODE}-tokamak",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому термоядерний реактор — бублик. Частинки плазми йдуть уздовж магнітних ліній. На торі лінії можна вкласти без жодної особливої точки. На сфері поле мусить десь зникнути (іржаві точки), і плазма там витікає.",
)
def tokamak(rng):
    u = np.linspace(0, 2 * np.pi, 400)
    torus = []
    for b in np.linspace(0, 2 * np.pi, 13)[:-1]:
        q = 2 * u + b
        torus.append(
            np.stack(
                [
                    (1 + 0.42 * np.cos(q)) * np.cos(u),
                    (1 + 0.42 * np.cos(q)) * np.sin(u),
                    0.42 * np.sin(q),
                ]
            )
        )
    ball = [
        np.stack([math.cos(b) * np.cos(u), math.cos(b) * np.sin(u), np.full_like(u, math.sin(b))])
        for b in np.linspace(-1.4, 1.4, 12)
    ]
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2), layout="constrained", width_ratios=(1.2, 1))
    ring = np.linspace(0, 2 * np.pi, 200)
    axes[1].fill(np.cos(ring), np.sin(ring), color=PALE, alpha=0.35, lw=0)
    back = [_front(ax, 12, color=GREY, lw=0.8) for ax in axes]
    front = [_front(ax, 12, color=BLUE, lw=1.7, zorder=5) for ax in axes]
    ions = axes[0].plot([], [], "o", color=GREEN, ms=6, zorder=9)[0]
    more = axes[1].plot([], [], "o", color=GREEN, ms=6, zorder=9)[0]
    hole = axes[1].plot([], [], "o", color=RUST, ms=11, zorder=10)[0]
    axes[0].set(xlim=(-1.5, 1.5), ylim=(-1.3, 1.3))
    axes[0].set_aspect("equal")
    axes[0].set_axis_off()
    _plain(axes[1], 1.08)
    center = np.stack([np.cos(u), np.sin(u), 0 * u])

    def draw(k):
        tilt = 0.75 + 0.2 * math.sin(2 * np.pi * k / 80)
        m = _view(2 * np.pi * k / 320, tilt)
        spots = [[], []]
        for i in range(12):
            for side, line in enumerate((torus[i], ball[i])):
                q = m @ line
                normal = m @ (line - center if side == 0 else line)
                near = normal[2] > 0
                back[side][i].set_data(np.where(near, np.nan, q[0]), q[1])
                front[side][i].set_data(np.where(near, q[0], np.nan), q[1])
                j = (400 * k // 80 + 97 * i) % 400
                if near[j]:
                    spots[side].append(q[:2, j])
        for mark, s in zip((ions, more), spots, strict=True):
            mark.set_data(*np.array(s).reshape(-1, 2).T)
        n = m @ np.array([[0, 0], [0, 0], [1.0, -1]])
        n = n[:, n[2] > 0]
        hole.set_data(n[0], n[1])
        return []

    return FuncAnimation(fig, draw, frames=80)
