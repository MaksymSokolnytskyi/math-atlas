"""Гл. 9 §4 Вінберга (с. 403–407) — нетеровість наочно: сходи мономів, ланцюг ідеалів в алгоритмі Бухбергера,
виключення змінних, рука робота, раціональна параметризація, інваріанти осцилятора."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import noetherian as N
from mathkit.core.mvpoly import grlex_key
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.09.04"
GREY = "#bbbbbb"


def _mono(m, names="xy") -> str:
    out = "".join(v if k == 1 else f"{v}^{k}" for v, k in zip(names, m, strict=True) if k)
    return out or "1"


@figure(
    f"{NODE}-staircase",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Мономи xᵃyᵇzᶜ — кубики з координатами (a, b, c). Ідеал, породжений мономом, забирає його кубик і все, що далі за трьома осями. Кожна нова твірна (руда) відкушує кут від того, що лишилося. Лема Діксона: відкушувати нескінченно довго не вийде — обрив ланцюга ідеалів видно очима.",
)
def staircase(rng):
    gens = [
        (3, 3, 3),
        (4, 1, 2),
        (1, 4, 1),
        (2, 2, 2),
        (3, 0, 3),
        (0, 2, 4),
        (3, 2, 0),
        (0, 4, 0),
        (4, 0, 0),
        (1, 1, 1),
        (0, 0, 3),
    ]
    fig = plt.figure(figsize=(6.2, 5.4))
    ax = fig.add_axes((-0.2, -0.29, 1.4, 1.4), projection="3d", computed_zorder=False)
    ax.set(xlim=(0, 5), ylim=(0, 5), zlim=(0, 5))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=0.66)
    ax.view_init(elev=24, azim=35)
    for v, name in (
        (np.array([6.0, 0, 0]), "$x$"),
        (np.array([0, 6.0, 0]), "$y$"),
        (np.array([0, 0, 5.7]), "$z$"),
    ):
        ax.plot(*np.array([0 * v, v]).T, color=INK, lw=1.2, zorder=0)
        ax.text(*(v * 1.05), name, fontsize=15, color=INK)
    txt = fig.text(0.05, 0.93, "", ha="left", fontsize=14, color=INK)
    size, hold = 5, 9
    keep = []
    state = {"s": -1}
    unit = {
        0: [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)],
        1: [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
        2: [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],
    }

    def draw(s):
        while keep:
            keep.pop().remove()
        cells = (
            set(N.standard_monomials(gens[:s], size))
            if s
            else {(a, b, c) for a in range(size) for b in range(size) for c in range(size)}
        )
        faces, cols = [], []
        for m in sorted(cells, key=sum):
            for ax_i, quad in unit.items():
                nxt = tuple(v + (i == ax_i) for i, v in enumerate(m))
                if nxt in cells:
                    continue
                faces.append([tuple(a + b for a, b in zip(m, q, strict=True)) for q in quad])
                cols.append(("#9db4c8", "#6d8fae", "#c6d3de")[ax_i])
        if faces:
            pc = Poly3DCollection(faces, facecolors=cols, edgecolor="#fbfaf5", lw=0.7, zorder=2)
            ax.add_collection3d(pc)
            keep.append(pc)
        if s:
            g = np.array(gens[s - 1], float)
            keep.extend(ax.plot(*g[:, None], "o", color=RUST, ms=9, zorder=5))
            txt.set_text(f"${_mono(gens[s - 1], 'xyz')}$ — лишилося {len(cells)}")
        else:
            txt.set_text(f"усі мономи — {len(cells)}")

    def update(k, _t):
        s = min(len(gens), k // hold)
        if s != state["s"]:
            state["s"] = s
            draw(s)

    return spin(fig, frames=hold * (len(gens) + 2), sweep=30, rock=True, update=update)


@figure(
    f"{NODE}-chain",
    node=NODE,
    caption="Алгоритм Бухбергера для ідеалу (x³ − 2xy, x²y − 2y² + x). Клітинка (a, b) — моном xᵃyᵇ; зафарбовані діляться на старший моном якогось уже знайденого многочлена. Кожен крок додає многочлен із новим старшим мономом (рудий), і зафарбована область строго росте. Нескінченно рости вона не може, тож алгоритм зупиняється. Незафарбовані 1, x, y — базис факторкільця.",
)
def chain(rng):
    gens = [N.exact({(3, 0): 1, (1, 1): -2}), N.exact({(2, 1): 1, (0, 2): -2, (1, 0): 1})]
    raw: list = []
    N.groebner(gens, grlex_key, raw)
    fig, axs = plt.subplots(1, len(raw), figsize=(2.7 * len(raw), 3.1), layout="constrained")
    n = 4
    seen: set = set()
    for k, (ax, leads) in enumerate(zip(axs, raw, strict=True)):
        for a in range(n):
            for b in range(n):
                inside = any(N.divides(q, (a, b)) for q in leads)
                new = (a, b) in leads and (a, b) not in seen
                ax.add_patch(
                    plt.Rectangle(
                        (a, b),
                        0.94,
                        0.94,
                        fc=RUST if new else BLUE if inside else "none",
                        alpha=0.75 if new else 0.35 if inside else 1,
                        ec=GREY if not inside else "none",
                        lw=0.8,
                    )
                )
                ax.text(
                    a + 0.47,
                    b + 0.47,
                    f"${_mono((a, b))}$",
                    ha="center",
                    va="center",
                    fontsize=11,
                    color="white" if new else INK,
                )
        seen |= set(leads)
        ax.set(
            xlim=(-0.05, n),
            ylim=(-0.05, n),
            aspect="equal",
            title="початок" if k == 0 else f"крок {k}",
        )
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-elimination",
    node=NODE,
    caption="До задачі 1. Коло x² + y² = 4 і гіпербола xy = 1. Базис Ґребнера містить многочлен лише від y: y⁴ − 4y² + 1. Його корені — проєкції точок перетину на вісь y (риски ліворуч). Другий многочлен, x = 4y − y³ (зелена крива), повертає x за знайденим y: через кожну точку перетину вона проходить теж.",
)
def elimination(rng):
    fig, ax = plt.subplots(figsize=(6.4, 5.2), layout="constrained")
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=BLUE, lw=2.2)
    s = np.linspace(0.36, 2.8, 200)
    for sg in (1, -1):
        ax.plot(sg * s, sg / s, color=RUST, lw=2.2)
    y = np.linspace(-2.35, 2.35, 300)
    ax.plot(4 * y - y**3, y, color=GREEN, lw=1.5, alpha=0.8)
    ys = [sg * math.sqrt(2 + q * math.sqrt(3)) for sg in (1, -1) for q in (1, -1)]
    for v in ys:
        ax.plot([-3.9, 1 / v], [v, v], color=GREY, lw=1, ls=(0, (4, 3)), zorder=0)
        ax.plot([-3.9], [v], "_", color=INK, ms=16, mew=2.4)
        ax.plot([1 / v], [v], "o", color=INK, ms=7, zorder=5)
    ax.plot([-3.9, -3.9], [-2.6, 2.6], color=INK, lw=1)
    ax.text(-3.9, 2.72, "$y$", ha="center", fontsize=14)
    ax.set(xlim=(-4.2, 3.4), ylim=(-2.7, 2.95), aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-arm",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 2: рука з двох ланок тягнеться до рудої точки. Поки ціль усередині круга, є два розв'язки («лікоть» з двох боків). На межі вони зливаються: дійсний розв'язок один, але подвійний — у факторкільці з'являється нільпотент. Далі дійсних розв'язків немає, лишаються комплексні. Унизу — дискримінант D = 4 − x² − y².",
)
def arm(rng):
    fig, (ax, bx) = plt.subplots(
        2, 1, figsize=(5.8, 6.4), height_ratios=[5, 1], layout="constrained"
    )
    n = 100
    r = 1.45 + 0.85 * np.sin(2 * np.pi * np.arange(n + 1) / n - np.pi / 2)
    phi = 0.7 + 0.35 * np.sin(2 * np.pi * np.arange(n + 1) / n)
    d = 4 - r**2
    ax.add_patch(plt.Circle((0, 0), 2, fc=BLUE, alpha=0.08, ec=BLUE, lw=1.2))
    lines = [
        ax.plot([], [], "-o", color=c, lw=5, ms=9, solid_capstyle="round", alpha=0.85)[0]
        for c in (BLUE, GREEN)
    ]
    (goal,) = ax.plot([], [], "o", color=RUST, ms=12, zorder=5)
    ax.plot([0], [0], "s", color=INK, ms=11, zorder=6)
    ax.set(xlim=(-2.1, 2.45), ylim=(-0.95, 2.35), aspect="equal")
    ax.set_axis_off()
    bx.axhline(0, color=INK, lw=1)
    bx.plot(np.arange(n + 1), d, color=GREY, lw=2)
    (dot,) = bx.plot([], [], "o", ms=9)
    bx.set(xlim=(0, n), xticks=[], yticks=[0], yticklabels=["0"], ylabel="$D$")
    bx.spines[["left", "bottom"]].set_visible(False)

    def update(k):
        x = r[k] * np.array([math.cos(phi[k]), math.sin(phi[k])])
        goal.set_data(*x[:, None])
        for ln, sg in zip(lines, (1, -1), strict=True):
            if d[k] < 0:
                ln.set_data([], [])
                continue
            elbow = x / 2 + sg * math.sqrt(d[k]) / 2 * np.array([-x[1], x[0]]) / r[k]
            ln.set_data([0, elbow[0], x[0]], [0, elbow[1], x[1]])
        dot.set_data([k], [d[k]])
        dot.set_color(BLUE if d[k] >= 0 else RUST)
        return (*lines, goal, dot)

    return FuncAnimation(fig, update, frames=n, interval=66)


@figure(
    f"{NODE}-nodal-cubic",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 3. Пряма y = tx крізь початок координат обертається; крім самого початку, вона перетинає криву y² = x³ + x² рівно в одній точці (t² − 1, t³ − t). Так один параметр t описує всю криву. Виключення t з цих двох формул — механічна робота для базису Ґребнера.",
)
def nodal_cubic(rng):
    fig, ax = plt.subplots(figsize=(6.0, 5.2), layout="constrained")
    t = np.linspace(-1.75, 1.75, 400)
    ax.plot(t**2 - 1, t**3 - t, color=GREY, lw=2)
    (trace,) = ax.plot([], [], color=BLUE, lw=3)
    (ln,) = ax.plot([], [], color=GOLD, lw=1.8)
    (pt,) = ax.plot([], [], "o", color=RUST, ms=10, zorder=5)
    ax.plot([0], [0], "o", color=INK, ms=6)
    txt = ax.text(-1.35, 2.6, "", fontsize=15, color=INK)
    ax.axhline(0, color=GREY, lw=0.7, zorder=0)
    ax.axvline(0, color=GREY, lw=0.7, zorder=0)
    ax.set(xlim=(-1.5, 2.2), ylim=(-3.1, 3.1))
    ax.set_axis_off()
    n = 96
    ts = 1.7 * np.sin(np.pi * (np.arange(n) / (n - 1) - 0.5))

    def update(k):
        v = ts[k]
        ln.set_data([-5, 5], [-5 * v, 5 * v])
        pt.set_data([v * v - 1], [v**3 - v])
        s = np.linspace(ts[0], v, 200)
        trace.set_data(s**2 - 1, s**3 - s)
        txt.set_text(f"$t={v:.2f}$".replace(".", "{,}"))
        return (trace, ln, pt, txt)

    return FuncAnimation(fig, update, frames=n, interval=66)


@figure(
    f"{NODE}-invariants",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 5. Маятник, що хитається у двох напрямках з однаковою частотою, малює еліпс (праворуч). Кільце інваріантів руху породжене чотирма многочленами, а їхнє співвідношення S₁² + S₂² + S₃² = S₀² — сфера (ліворуч): кожна точка — один еліпс. Екватор — відрізки, полюси — кола з протилежним обходом. Це та сама сфера, що описує поляризацію світла й стан кубіта.",
)
def invariants(rng):
    fig = plt.figure(figsize=(8.8, 4.5))
    ax = fig.add_axes((-0.08, -0.22, 0.66, 1.44), projection="3d", computed_zorder=False)
    bx = fig.add_axes((0.56, 0.08, 0.42, 0.84))
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 49), np.linspace(0, np.pi, 25))
    ax.plot_surface(
        np.cos(u) * np.sin(v),
        np.sin(u) * np.sin(v),
        np.cos(v),
        color=BLUE,
        alpha=0.13,
        lw=0,
        zorder=1,
    )
    c = np.linspace(0, 2 * np.pi, 121)
    for z in (-0.6, 0, 0.6):
        q = math.sqrt(1 - z * z)
        ax.plot(
            q * np.cos(c),
            q * np.sin(c),
            0 * c + z,
            color=BLUE,
            lw=1.6 if z == 0 else 0.7,
            alpha=0.6,
            zorder=2,
        )
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=0.95)
    ax.view_init(elev=22, azim=-60)
    (pt,) = ax.plot([], [], [], "o", color=RUST, ms=10, zorder=6)
    n = 120
    k_all = np.arange(n + 1) / n
    lat = 1.15 * np.sin(2 * np.pi * k_all)
    lon = 2 * np.pi * k_all
    path = np.array([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)])
    ax.plot(*path, color=RUST, lw=1.2, alpha=0.6, zorder=3)
    (ell,) = bx.plot([], [], color=GREY, lw=2)
    (ball,) = bx.plot([], [], "o", color=RUST, ms=11)
    bx.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), aspect="equal")
    bx.axhline(0, color=GREY, lw=0.6)
    bx.axvline(0, color=GREY, lw=0.6)
    bx.set_axis_off()

    def update(k, _t):
        s1, s2, s3 = path[:, k]
        pt.set_data_3d([s1], [s2], [s3])
        a, b = math.sqrt((1 + s1) / 2), math.sqrt(max(0.0, 1 - s1) / 2)
        d = math.atan2(s3, s2)
        ell.set_data(a * np.cos(c), b * np.cos(c - d))
        w = 2 * np.pi * 3 * k / n
        ball.set_data([a * math.cos(w)], [b * math.cos(w - d)])

    return spin(fig, frames=n, sweep=40, rock=True, update=update)
