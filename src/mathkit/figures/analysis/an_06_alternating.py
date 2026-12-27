"""Т. 2, гл. VI §1 Шварца (с. 78–97) — форми як вимірювальні прилади: 1-форма рахує площини, 2-форма —
комірки; потік крізь рамку, перетворення поля, площі в фазовому просторі, цикл Карно."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import exterior_forms as X
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.06.01"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["left", "bottom"]].set_color(GREY)
    ax.tick_params(colors=INK, length=3)


@figure(
    f"{NODE}-one-form",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Лінійна форма u на просторі — це стос паралельних площин u = 0, 1, 2, 3. Число u(X) показує, скільки площин перетинає вектор X (з урахуванням знака й дробової частини). Вектор обертається, і u(X) змінюється; якщо він лежить у площині, форма його «не бачить».",
)
def one_form(rng):
    fig = plt.figure(figsize=(6.4, 5.2))
    ax = fig.add_axes((0, 0, 1, 0.93), projection="3d", computed_zorder=False)
    n = np.array([0.25, 0.15, 1.0])
    g = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]]) * 1.5
    for k in range(4):
        pts = [(x, y, (k - n[0] * x - n[1] * y) / n[2]) for x, y in g]
        ax.add_collection3d(
            Poly3DCollection([pts], facecolor=BLUE, alpha=0.13, edgecolor=BLUE, lw=0.8, zorder=k)
        )
        ax.text(*pts[2], f"$u={k}$", color=BLUE, fontsize=12)
    (ln,) = ax.plot([], [], [], color=RUST, lw=3, zorder=10)
    (tip,) = ax.plot([], [], [], "o", color=RUST, ms=8, zorder=11)
    (cuts,) = ax.plot([], [], [], "o", color=INK, ms=5, zorder=12)
    txt = fig.text(0.5, 0.94, "", ha="center", fontsize=14, color=INK)
    ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), zlim=(-0.4, 3.4))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1.15), zoom=1.25)
    ax.view_init(elev=14, azim=-62)
    frames = 96

    def update(k, _t):
        a = 2 * math.pi * k / frames
        th = 0.75 + 0.75 * math.cos(a)
        x = 2.9 * np.array([0.5 * math.sin(th), 0.12 * math.sin(th), math.cos(th)])
        val = float(n @ x)
        ln.set_data_3d(*np.array([0 * x, x]).T)
        tip.set_data_3d(*x[:, None])
        js = np.arange(1, 4)
        js = js[js <= val]
        cuts.set_data_3d(*np.outer(x, js / val) if len(js) else ([], [], []))
        txt.set_text(f"$u(X)={val:.2f}$".replace(".", "{,}"))

    return spin(fig, frames=frames, sweep=50, rock=True, update=update)


@figure(
    f"{NODE}-two-form",
    node=NODE,
    caption="Форма u ∧ v на площині. Прямі u = k (сині) і v = m (руді) ріжуть площину на комірки. Значення (u ∧ v)(X, Y) — скільки комірок уміщається в паралелограмі на X, Y. Обидва паралелограми містять по 6 комірок, хоча форма в них різна: 2-форма бачить лише орієнтовану площу. Переставити X і Y — змінити знак.",
)
def two_form(rng):
    u, v = np.array([1.0, 0.35]), np.array([-0.3, 1.1])
    inv = np.linalg.inv(np.array([u, v]))
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.6), layout="constrained")
    for ax, (x, y) in zip(axs, (((3, 0), (0, 2)), ((3, 1), (-3, 1))), strict=True):
        s = np.array([-20, 20])
        for k in range(-14, 15):
            ax.plot(*(inv @ np.array([[k, k], s])), color=BLUE, lw=0.8, alpha=0.6)
            ax.plot(*(inv @ np.array([s, [k, k]])), color=RUST, lw=0.8, alpha=0.6)
        px, py = inv @ np.array(x), inv @ np.array(y)
        quad = np.array([0 * px, px, px + py, py])
        ax.fill(*quad.T, color=GOLD, alpha=0.45, lw=0)
        for p, name in ((px, "$X$"), (py, "$Y$")):
            ax.annotate(
                "",
                p,
                (0, 0),
                arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 2, "shrinkA": 0, "shrinkB": 0},
            )
            ax.text(
                *(p * 1.0 + np.array([0.12, 0.14])),
                name,
                fontsize=14,
                color=INK,
                bbox={"fc": "#fbfaf5", "ec": "none", "pad": 1},
            )
        c = quad.mean(axis=0)
        ax.set(
            xlim=(c[0] - 3.4, c[0] + 3.4),
            ylim=(c[1] - 2.7, c[1] + 2.7),
            aspect="equal",
            xticks=[],
            yticks=[],
        )
        ax.set_title(f"$u\\wedge v\\,(X,Y)={x[0] * y[1] - x[1] * y[0]}$")
        for sp in ax.spines.values():
            sp.set_visible(False)
    return fig


@figure(
    f"{NODE}-flux",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Магнітне поле як 2-форма: B(X, Y) — кількість силових ліній крізь паралелограм на X, Y. Рамка обертається, і потік (внизу) змінюється за синусом: коли рамка стоїть уздовж ліній, форма дає нуль, а після півоберту — від'ємне число, бо орієнтація стала протилежною. Швидкість зміни цього числа — напруга генератора.",
)
def flux(rng):
    fig = plt.figure(figsize=(6.4, 6.0))
    ax = fig.add_axes((0, 0.24, 1, 0.76), projection="3d", computed_zorder=False)
    b = fig.add_axes((0.12, 0.08, 0.8, 0.17))
    for x in np.linspace(-0.9, 0.9, 5):
        for y in np.linspace(-0.9, 0.9, 5):
            ax.plot([x, x], [y, y], [-1.3, 1.3], color=BLUE, lw=1, alpha=0.45, zorder=1)
            ax.plot([x], [y], [1.3], marker="^", color=BLUE, ms=4, alpha=0.7, zorder=1)
    ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-1.2, 1.2))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1.05), zoom=1.08)
    ax.view_init(elev=32, azim=-72)
    form = X.wedge(np.array([1.0, 0, 0]), np.array([0, 1.0, 0]))
    t = np.linspace(0, 2 * math.pi, 200)
    b.plot(t, np.cos(t), color=GREY, lw=1.5)
    b.axhline(0, color=GREY, lw=0.8)
    (dot,) = b.plot([], [], "o", color=RUST, ms=8)
    b.set(xlim=(0, 2 * math.pi), ylim=(-1.25, 1.25), yticks=[], ylabel="$B(X,Y)$")
    b.set_xticks([0, math.pi, 2 * math.pi], ["0", "$\\pi$", "$2\\pi$"])
    _spines(b)
    keep = []
    n = 100

    def update(k):
        while keep:
            keep.pop().remove()
        a = 2 * math.pi * k / n
        x, y = np.array([1.3 * math.cos(a), 0, 1.3 * math.sin(a)]), np.array([0, 1.3, 0])
        o = -(x + y) / 2
        val = X.evaluate(form, x, y) / 1.69
        quad = Poly3DCollection(
            [[o, o + x, o + x + y, o + y]],
            facecolor=GOLD if val >= 0 else PURPLE,
            alpha=0.6,
            edgecolor=INK,
            lw=1.6,
            zorder=5,
        )
        ax.add_collection3d(quad)
        keep.append(quad)
        for w, col in ((x, RUST), (y, GREEN)):
            keep.append(ax.quiver(*o, *w, color=col, lw=2.6, arrow_length_ratio=0.12, zorder=6))
        dot.set_data([a], [val])
        return []

    return FuncAnimation(fig, update, frames=n, blit=False)


@figure(
    f"{NODE}-boost",
    node=NODE,
    caption="Електричне й магнітне поля — компоненти однієї 2-форми F. Спостерігач рухається зі швидкістю v, і |E|², |B|² для нього змінюються, але E·B і |B|² − |E|² — ні. Ліворуч E ⊥ B, |E| = 3, |B| = 5: при v = 0,6 електричне поле зникає зовсім. Праворуч E·B ≠ 0: жоден рух не прибере ні E, ні B.",
)
def boost(rng):
    fig, axs = plt.subplots(1, 2, figsize=(10.2, 4.1), sharey=True, layout="constrained")
    vs = np.linspace(-0.45, 0.88, 200)
    for ax, e, b, name in zip(
        axs,
        ((0, 3, 0), (0, 3, 0)),
        ((0, 0, 5), (0, 2, 4.58)),
        ("$E\\cdot B=0$", "$E\\cdot B=6$"),
        strict=True,
    ):
        f = X.faraday(e, b)
        r = [X.fields(X.pullback(f, X.boost((v, 0, 0)))) for v in vs]
        e2, b2 = np.array([p @ p for p, _ in r]), np.array([q @ q for _, q in r])
        ax.plot(vs, e2, color=RUST, label="$|E|^2$")
        ax.plot(vs, b2, color=BLUE, label="$|B|^2$")
        ax.plot(vs, b2 - e2, color=INK, ls="--", lw=1.4, label="$|B|^2-|E|^2$")
        ax.plot(vs, [p @ q for p, q in r], color=GREEN, ls=":", lw=2, label="$E\\cdot B$")
        k = int(np.argmin(e2))
        ax.plot(vs[k], e2[k], "o", color=RUST, ms=8)
        ax.set(title=name, xlabel="швидкість спостерігача $v$", ylim=(-2, 62))
        _spines(ax)
    axs[0].legend(ncols=2, loc="upper center")
    return fig


@figure(
    f"{NODE}-liouville",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Симплектична форма ω = dq₁∧dp₁ + dq₂∧dp₂. Замкнена петля початкових станів тече за рівняннями Гамільтона (система Енона — Гейлеса). Площі двох її проєкцій (синя й руда) змінюються, обмінюючись, а їхня сума (чорна) стала: рух зберігає ω, а отже, й усі її степені, зокрема фазовий об'єм.",
)
def liouville(rng):
    t = np.linspace(0, 2 * math.pi, 300, endpoint=False)
    z = np.array(
        [0.25 + 0.12 * np.cos(t), 0.1 + 0.05 * np.cos(t), 0.12 * np.sin(t), 0.25 + 0.02 * np.sin(t)]
    )
    path = X.henon_heiles(z, 0.02, 1760)[::16]
    a1 = np.array([X.loop_area(p[0], p[2]) for p in path])
    a2 = np.array([X.loop_area(p[1], p[3]) for p in path])
    s = abs(a1[0] + a2[0])
    fig = plt.figure(figsize=(9.6, 5.4), layout="constrained")
    gs = fig.add_gridspec(2, 2, height_ratios=(1.7, 1))
    ax = [fig.add_subplot(gs[0, k]) for k in range(2)]
    c = fig.add_subplot(gs[1, :])
    polys = []
    for k, col in enumerate((BLUE, RUST)):
        ax[k].set(
            xlim=(-0.62, 0.62),
            ylim=(-0.45, 0.45),
            aspect="equal",
            xlabel=f"$q_{k + 1}$",
            ylabel=f"$p_{k + 1}$",
        )
        ax[k].plot(*path[:, [k, k + 2], 0].T, color=GREY, lw=0.8)
        polys.append(ax[k].fill([0], [0], color=col, alpha=0.5)[0])
        _spines(ax[k])
    tt = np.arange(len(path)) * 0.32
    lines = [c.plot([], [], color=col, lw=2)[0] for col in (BLUE, RUST, INK)]
    c.set(
        xlim=(0, tt[-1]),
        ylim=(min(a1.min(), a2.min(), 0) / s * 1.15 - 0.6, 1.75),
        xlabel="час",
        ylabel="площа",
    )
    c.axhline(0, color=GREY, lw=0.8)
    _spines(c)
    sg = np.sign(a1[0] + a2[0])

    def update(k):
        for j, poly in enumerate(polys):
            poly.set_xy(np.array([path[k][j], path[k][j + 2]]).T)
        for ln, y in zip(lines, (a1, a2, a1 + a2), strict=True):
            ln.set_data(tt[: k + 1], sg * y[: k + 1] / s)
        return []

    return FuncAnimation(fig, update, frames=len(path), blit=False)


@figure(
    f"{NODE}-task-carnot",
    node=NODE,
    caption="До задачі 4. Цикл Карно для ідеального газу в координатах (V, P) і (S, T). Клітинки ліворуч і праворуч — ті самі стани. Рівність dT∧dS = dP∧dV каже, що перехід між картами зберігає площу кожної клітинки. Тому криволінійна фігура ліворуч (робота) і прямокутник праворуч (різниця теплот) рівновеликі.",
)
def task_carnot(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.0, 4.5), layout="constrained")
    cv = 1.5
    th, tc = 2.0, 1.0
    s1, s2 = cv * math.log(th), cv * math.log(th) + math.log(2.0)

    def vol(s, t):
        return np.exp(s - cv * np.log(t))

    ns, nt = 5, 6
    ss, ts = np.linspace(s1, s2, ns + 1), np.linspace(tc, th, nt + 1)
    u = np.linspace(0, 1, 30)
    for i in range(ns):
        for j in range(nt):
            es = np.concatenate(
                [
                    ss[i] + u * (ss[i + 1] - ss[i]),
                    0 * u + ss[i + 1],
                    ss[i + 1] - u * (ss[i + 1] - ss[i]),
                    0 * u + ss[i],
                ]
            )
            et = np.concatenate(
                [
                    0 * u + ts[j],
                    ts[j] + u * (ts[j + 1] - ts[j]),
                    0 * u + ts[j + 1],
                    ts[j + 1] - u * (ts[j + 1] - ts[j]),
                ]
            )
            v = vol(es, et)
            col = (RUST, GOLD, BLUE, GREEN)[(i + 2 * j) % 4]
            a.fill(v, et / v, color=col, alpha=0.4, lw=0)
            b.fill(es, et, color=col, alpha=0.4, lw=0)
    for s in (s1, s2):
        t = np.linspace(tc, th, 60)
        a.plot(vol(s, t), t / vol(s, t), color=INK, lw=2)
        b.plot(0 * t + s, t, color=INK, lw=2)
    for t in (tc, th):
        s = np.linspace(s1, s2, 60)
        a.plot(vol(s, t), t / vol(s, t), color=INK, lw=2)
        b.plot(s, 0 * s + t, color=INK, lw=2)
    a.set(xlabel="$V$", ylabel="$P$")
    b.set(xlabel="$S$", ylabel="$T$", xlim=(s1 - 0.25, s2 + 0.25), ylim=(0.7, 2.3))
    _spines(a)
    _spines(b)
    return fig
