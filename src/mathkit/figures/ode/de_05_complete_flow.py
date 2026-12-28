"""Арнольд, §35 — потік поля з компактним носієм, лінійні поля на проєктивній площині; рівняння, що сортує,
перенесення зображення, головний напрям, спінове відлуння."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import LineCollection
from scipy.linalg import expm

from mathkit.core import complete_flow as F
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.05.35"
GREY = "#bbbbbb"
PALE = "#cfcaba"


@figure(
    f"{NODE}-compact",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Потік поля, що дорівнює нулю поза кругом $K$. Усередині сітку закручує дедалі сильніше, зовні вона нерухома, а на межі одне гладко переходить в інше. Рух можна продовжувати скільки завгодно, і щомиті це дифеоморфізм усієї площини; потім час пускають назад.",
)
def compact(rng):
    s = np.linspace(-1.25, 1.25, 241)
    rows = [np.stack([s, np.full(241, c)], 1) for c in np.linspace(-1.25, 1.25, 21)]
    rows += [r[:, ::-1] for r in rows]
    p = np.concatenate(rows)
    frames = [p]
    for _ in range(60):
        frames.append(F.flow(F.swirl, frames[-1], 0.03, 3))
    fig, ax = plt.subplots(figsize=(4.8, 4.8), layout="constrained")
    ring = np.linspace(0, 2 * np.pi, 200)
    ax.fill(np.cos(ring), np.sin(ring), color=PALE, alpha=0.35, lw=0)
    ax.plot(np.cos(ring), np.sin(ring), color=RUST, lw=2)
    lines = ax.add_collection(LineCollection([], colors=BLUE, linewidths=0.9))
    ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25))
    ax.set_aspect("equal")
    ax.set_axis_off()

    def draw(k):
        lines.set_segments(list(frames[min(k, 120 - k)].reshape(-1, 241, 2)))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-infinity",
    node=NODE,
    caption="Лінійні поля на проєктивній площині: вузол, сідло, фокус, центр. Край круга — нескінченно далека пряма (протилежні точки ототожнено). Нерухомі точки на ній (іржаві) — власні напрями оператора; у фокуса й центра їх немає, і весь край — одна замкнена траєкторія.",
)
def infinity(rng):
    fig, axes = plt.subplots(1, 4, figsize=(10.4, 2.8), layout="constrained")
    cases = (
        [[1.0, 0.3], [0, 0.4]],
        [[0.9, 0], [0.4, -0.7]],
        [[0.25, -1], [1, 0.25]],
        [[0, -1.0], [0.6, 0]],
    )
    ring = np.linspace(0, 2 * np.pi, 200)
    for ax, a in zip(axes, cases, strict=True):
        a = np.array(a)
        ax.fill(np.cos(ring), np.sin(ring), color=PALE, alpha=0.3, lw=0)
        for r in (0.35, 1.2):
            for b in np.linspace(0, 2 * np.pi, 13)[:-1] + 0.2:
                x0 = r * np.array([math.cos(b), math.sin(b)])
                x = np.array([expm(a * t) @ x0 for t in np.linspace(-9, 9, 260)])
                y = F.on_disk(x)
                ax.plot(*y.T, color=BLUE, lw=0.8)
                v = y[133] - y[130]
                if np.linalg.norm(v) > 1e-3:
                    ax.annotate(
                        "",
                        y[133],
                        y[130],
                        arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 0.9},
                    )
        ax.plot(np.cos(ring), np.sin(ring), color=INK, lw=2)
        w, v = np.linalg.eig(a)
        if np.allclose(w.imag, 0):
            for u in v.real.T:
                ax.plot([u[0], -u[0]], [u[1], -u[1]], "o", color=RUST, ms=7, zorder=9)
        ax.plot(0, 0, "o", color=INK, ms=5)
        ax.set(xlim=(-1.08, 1.08), ylim=(-1.08, 1.08))
        ax.set_aspect("equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-sorting",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рівняння $\\dot H=[H,[H,N]]$ сортує числа. Ліворуч матриця $H(t)$: спершу числа стоять на діагоналі безладно, потім виникають недіагональні елементи, і наприкінці лишається діагональ за спаданням. Праворуч діагональні елементи: числа міняються місцями парами, наче при сортуванні обмінами.",
)
def sorting(rng):
    x = [3.0, 7.0, 1.0, 6.0, 2.0, 8.0, 5.0, 4.0]
    t = np.linspace(0, 3, 150)
    h = F.sort_flow(x, t, tilt=0.02)
    d = np.array([np.diag(m) for m in h])
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.8), layout="constrained")
    img = axes[0].imshow(h[0], cmap="cividis", vmin=0, vmax=8)
    axes[0].set(xticks=[], yticks=[])
    tones = plt.cm.cividis(np.linspace(0.05, 0.95, 8))
    lines = [axes[1].plot([], [], color=tones[7 - i], lw=2.2)[0] for i in range(8)]
    axes[1].set(
        xlim=(0, 3),
        ylim=(0.5, 8.5),
        xticks=[0, 1, 2, 3],
        yticks=range(1, 9),
        xlabel="$t$",
        ylabel="$h_{ii}$",
    )

    def draw(k):
        k = min(k, 149)
        img.set_data(h[k])
        for i, line in enumerate(lines):
            line.set_data(t[: k + 1], d[: k + 1, i])
        return []

    return FuncAnimation(fig, draw, frames=165)


@figure(
    f"{NODE}-warp",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Перетягуємо точку вправо на $3\\sigma$. Ліворуч просте зміщення $x+d\\,e^{-|x|^2/2\\sigma^2}$: при $d>1{,}65\\sigma$ сітка складається (іржаві клітинки вивернуто). Праворуч та сама точка їде в потоці поля, горб якого рухається разом з нею: клітинки стискаються, але не перевертаються ніколи.",
)
def warp(rng):
    n = 36
    g = np.linspace(-3, 6, n + 1)
    x, y = np.meshgrid(g, np.linspace(-3, 3, 25), indexing="ij")
    p = np.stack([x, y], -1)
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.4), layout="constrained")
    parts = []
    for ax in axes:
        a = ax.add_collection(LineCollection([], colors=BLUE, linewidths=0.8))
        b = ax.add_collection(LineCollection([], colors=RUST, linewidths=1.3))
        c = ax.plot([], [], "o", color=INK, ms=7, zorder=9)[0]
        ax.set(xlim=(-2.6, 5.4), ylim=(-2.6, 2.6))
        ax.set_aspect("equal")
        ax.set_axis_off()
        parts.append((a, b, c))
    shifts = 3 * (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, 45)))
    states = [(F.push(p, d, 1.0), F.carry(p, d, 1.0, 40)) for d in shifts]

    def draw(k):
        j = min(k, 44) if k < 56 else max(0, 100 - k)
        for q, (a, b, c), move in zip(states[j], parts, (F.push, F.carry), strict=True):
            a.set_segments([*q, *q.transpose(1, 0, 2)])
            e, f = q[1:, :-1] - q[:-1, :-1], q[:-1, 1:] - q[:-1, :-1]
            bad = e[..., 0] * f[..., 1] - e[..., 1] * f[..., 0] < 0
            cells = [
                np.array([q[i, m], q[i + 1, m], q[i + 1, m + 1], q[i, m + 1], q[i, m]])
                for i, m in zip(*np.nonzero(bad), strict=True)
            ]
            b.set_segments(cells)
            z = move(np.zeros((1, 2)), shifts[j], 1.0)
            c.set_data(z[:, 0], z[:, 1])
        return []

    return FuncAnimation(fig, draw, frames=101)


@figure(
    f"{NODE}-stream",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Потік $\\dot w=Cw-(w,Cw)w$ на сфері напрямів. Майже всі траєкторії (сині) стікаються до двох протилежних точок $\\pm e_1$ — головного напряму. Іржавий шлях — правило Ойї: вектор, який поправляють після кожного рядка даних; він блукає, але йде за потоком.",
)
def stream(rng):
    fig = plt.figure(figsize=(5.6, 5.2))
    ax = fig.add_axes([-0.12, -0.12, 1.24, 1.24], projection="3d", computed_zorder=False)
    c = np.diag([3.0, 1.0, 0.5])
    a, b = np.meshgrid(np.linspace(0, np.pi, 25), np.linspace(0, 2 * np.pi, 49), indexing="ij")
    ax.plot_surface(
        np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a), color=PALE, alpha=0.22, lw=0
    )
    for side in (1, -1):
        for u in np.linspace(0, 2 * np.pi, 19)[:-1]:
            w0 = np.array([0.02 * side, math.cos(u), math.sin(u)])
            q = np.array([F.sphere_flow(c, w0, t) for t in np.linspace(-0.9, 4.5, 90)])
            ax.plot(*q.T, color=BLUE, lw=0.9)
        ax.plot([side], [0], [0], "o", color=GREEN, ms=11, zorder=9)
    x = rng.normal(size=(1500, 3)) * np.sqrt([3.0, 1.0, 0.5])
    w = np.array([0.05, 0.3, 0.95])
    path = [w / np.linalg.norm(w)]
    for k, row in enumerate(x):
        s = row @ path[-1]
        w = path[-1] + 1.2 / (k + 40) * s * (row - s * path[-1])
        path.append(w / np.linalg.norm(w))
    path = 1.01 * np.array(path)
    line = ax.plot([], [], [], color=RUST, lw=2, zorder=8)[0]
    dot = ax.plot([], [], [], "o", color=RUST, ms=8, zorder=10)[0]
    ax.set(xlim=(-0.95, 0.95), ylim=(-0.95, 0.95), zlim=(-0.95, 0.95))
    ax.set_box_aspect((1, 1, 1), zoom=1.05)
    ax.set_axis_off()

    def draw(k):
        j = min(1500, round(1500 * (k / 105) ** 1.6))
        line.set_data_3d(*path[: j + 1].T)
        dot.set_data_3d(*path[j : j + 1].T)
        ax.view_init(24, 20 + 80 * math.sin(2 * np.pi * k / 120))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-echo",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Спінове відлуння. Ліворуч намагніченості (вигляд згори): кожна обертається трохи зі своєю швидкістю, і віяло розходиться. У мить $\\tau$ імпульс перевертає віяло, і ті, що випередили, опиняються позаду. У мить $2\\tau$ усі знову разом. Праворуч сумарний сигнал; пунктир — справжнє згасання.",
)
def echo(rng):
    w = rng.normal(0, 200.0, 60)
    t = np.linspace(0, 0.09, 721)
    tau = 0.03
    many = rng.normal(0, 200.0, 3000)
    s = F.signal(many, t, pulse=tau, decay=8.0)
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.7), layout="constrained", width_ratios=(1, 1.5))
    ring = np.linspace(0, 2 * np.pi, 200)
    axes[0].plot(np.cos(ring), np.sin(ring), color=INK, lw=1.4)
    tone = plt.cm.viridis((np.clip(w / 400, -1, 1) + 1) / 2)
    fan = axes[0].add_collection(LineCollection([], colors=tone, linewidths=1.6))
    axes[0].set(xlim=(-1.08, 1.08), ylim=(-1.08, 1.08))
    axes[0].set_aspect("equal")
    axes[0].set_axis_off()
    axes[1].plot(t * 1000, np.exp(-8 * t), color=GREY, ls="--", lw=1.4)
    axes[1].axvline(tau * 1000, color=INK, lw=1, ls=":")
    line = axes[1].plot([], [], color=RUST, lw=2.4)[0]
    axes[1].set(
        xlim=(0, 90),
        ylim=(0, 1.08),
        xticks=[0, 30, 60, 90],
        xticklabels=["$0$", "$\\tau$", "$2\\tau$", "$3\\tau$"],
        yticks=[0, 1],
        ylabel="сигнал",
    )

    def draw(k):
        j = 4 * k
        a = t[j] if t[j] < tau else t[j] - 2 * tau
        z = np.stack([np.cos(w * a + np.pi / 2), np.sin(w * a + np.pi / 2)], 1)
        fan.set_segments([np.array([[0, 0], q]) for q in z])
        line.set_data(t[: j + 1] * 1000, s[: j + 1])
        return []

    return FuncAnimation(fig, draw, frames=181)
