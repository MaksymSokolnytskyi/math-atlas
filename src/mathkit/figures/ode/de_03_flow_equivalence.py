"""Арнольд, §21 — десять грубих випадків у просторі, фазові криві, вироджені випадки, еквівалентність потоків;
вихор над стоком, інваріанти Q–R, два обмежувачі запитів, підвіска й контур, дві однакові мережі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection
from scipy.linalg import expm

from mathkit.core import flow_equivalence as F
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.21"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _space(fig, spots, zoom=0.95, lim=1.0):
    out = []
    for spot in spots:
        ax = fig.add_axes(spot, projection="3d", computed_zorder=False)
        ax.set(xlim=(-lim, lim), ylim=(-lim, lim), zlim=(-lim, lim))
        ax.set_box_aspect((1, 1, 1), zoom=zoom)
        ax.set_axis_off()
        out.append(ax)
    return out


def _floor(ax, r=1.0, z=0.0):
    q = np.linspace(-r, r, 9)
    seg = [[(u, -r, z), (u, r, z)] for u in q] + [[(-r, u, z), (r, u, z)] for u in q]
    ax.add_collection3d(Line3DCollection(seg, colors=PALE, linewidths=0.6))


def _spiral(p, w, s, start, t):
    """Розв'язок із власними числами p ± iw, s."""
    x, y, z = start
    c = (x + 1j * y) * np.exp((p + 1j * w) * t)
    return np.stack([c.real, c.imag, z * np.exp(s * t)])


def _movie(fig, axes, runs, frames=120, tilt=18):
    """runs: [(ax, крива, колір)]; точка біжить уздовж кривої, камера обертається."""
    dots = []
    for ax, p, tone in runs:
        ax.plot(*p, color=tone, lw=1.6)
        dots.append(ax.plot([], [], [], "o", color=tone, ms=6, zorder=6)[0])

    def draw(k):
        for (_, p, _), dot in zip(runs, dots, strict=True):
            j = min(p.shape[1] - 1, k * p.shape[1] // (frames - 10))
            dot.set_data_3d(*p[:, j : j + 1])
        for ax in axes:
            ax.view_init(tilt, 25 + 360 * k / frames)
        return []

    return FuncAnimation(fig, draw, frames=frames)


@figure(
    f"{NODE}-spectra",
    node=NODE,
    caption="Десять грубих розташувань трьох власних чисел дійсного оператора на комплексній площині (сіра вертикаль — уявна вісь). Унизу ті самі випадки зі зворотним напрямком часу: картинка відбивається. Сині — дійсні числа, іржаві — пара.",
)
def spectra(rng):
    fig, axes = plt.subplots(2, 5, figsize=(9.0, 3.3), layout="constrained")
    cases = [
        ([-1.5, -1.0, -0.5], None),
        ([-1.2, -0.6, 0.8], None),
        ([-0.6], -1.3),
        ([-1.3], -0.6),
        ([0.8], -0.8),
    ]
    for col, (real, pair) in enumerate(cases):
        for row, sign in enumerate((1, -1)):
            ax = axes[row, col]
            ax.axvline(0, color=GREY, lw=2)
            ax.axhline(0, color=INK, lw=0.9)
            ax.plot(sign * np.array(real), np.zeros(len(real)), "o", color=BLUE, ms=8)
            if pair is not None:
                ax.plot([sign * pair] * 2, [-0.75, 0.75], "o", color=RUST, ms=8)
                ax.plot([sign * pair] * 2, [-0.75, 0.75], color=RUST, lw=1, ls=":")
            ax.set(xlim=(-1.9, 1.9), ylim=(-1.15, 1.15))
            ax.set_title(f"${col + 1}" + ("'" if row else "") + "$", fontsize=11)
            ax.set_aspect("equal")
            ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-nodes",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дійсні власні числа. Ліворуч випадок 1: $-3,-2,-1$, усі криві сходяться в нуль, торкаючись найповільнішої осі (золота). Праворуч випадок 2: $-2,-1,1$; притягує лише горизонтальна площина, а золота вісь забирає решту на нескінченність.",
)
def nodes(rng):
    fig = plt.figure(figsize=(8.4, 4.3))
    axes = _space(fig, ([-0.05, -0.12, 0.6, 1.24], [0.45, -0.12, 0.6, 1.24]))
    runs = []
    t = np.linspace(0, 5, 150)
    for u in np.arange(8) * TAU / 8 + 0.3:
        for z in (0.35, -0.35):
            s = np.array([math.cos(u), math.sin(u), z])
            runs.append(
                (
                    axes[0],
                    np.exp(np.multiply.outer([-3.0, -2, -1], t * 0.8)) * s[:, None],
                    BLUE if z > 0 else GREEN,
                )
            )
        for z in (0.06, -0.06):
            p = (
                np.exp(np.multiply.outer([-2.0, -1, 1], t[t < 2.8]))
                * np.array([math.cos(u), math.sin(u), z])[:, None]
            )
            runs.append((axes[1], p, BLUE if z > 0 else GREEN))
    for ax in axes:
        _floor(ax)
        ax.plot([0, 0], [0, 0], [-1, 1], color=GOLD, lw=2.6)
    return _movie(fig, axes, runs)


@figure(
    f"{NODE}-foci",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Пара комплексних чисел і одне дійсне. Випадок 3: обертання стискається швидше за вертикаль — крива накручується на вістря. Випадок 4: вертикаль стискається швидше — крива лягає на площину й докручується в ній. Випадок 5: у площині стискання, по вертикалі розтяг — *сідло-фокус*.",
)
def foci(rng):
    fig = plt.figure(figsize=(9.6, 3.9))
    axes = _space(
        fig, ([-0.06, -0.14, 0.44, 1.28], [0.28, -0.14, 0.44, 1.28], [0.62, -0.14, 0.44, 1.28])
    )
    t = np.linspace(0, 1, 500)
    runs = []
    for ax, (p, w, s, span), tone in zip(
        axes,
        ((-0.75, 6, -0.25, 6), (-0.25, 6, -0.75, 7), (-0.45, 6, 0.55, 5.4)),
        (BLUE, GREEN, RUST),
        strict=True,
    ):
        _floor(ax)
        ax.plot([0, 0], [0, 0], [-1, 1], color=GOLD, lw=2)
        for z in (1.0, -1.0):
            q = _spiral(p, w, s, (0.95, 0, z * (0.05 if s > 0 else 1.0)), t * span)
            runs.append((ax, q, tone))
        flat = _spiral(p, w, s, (0.95, 0, 0), t * span)
        ax.plot(*flat, color=GREY, lw=1.1)
    return _movie(fig, axes, runs)


@figure(
    f"{NODE}-degenerate",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Вироджені випадки 6–9 (задача на с. 200). 6: $\\pm i\\omega$ і $\\lambda_3<0$ — усе намотується на кола в площині. 7: $\\operatorname{Re}\\lambda_{1,2}=\\lambda_3$ — спіралі на конусах. 8: $\\lambda_3=0$, $\\operatorname{Re}\\lambda_{1,2}>0$ — плоскі спіралі на кожній висоті навколо осі нерухомих точок. 9: $\\lambda_1<0=\\lambda_2<\\lambda_3$ — сідло в кожному шарі.",
)
def degenerate(rng):
    fig = plt.figure(figsize=(9.6, 3.3))
    axes = _space(fig, [[-0.045 + 0.247 * j, -0.14, 0.35, 1.28] for j in range(4)])
    t = np.linspace(0, 1, 400)
    runs = []
    for r in (0.4, 0.9):
        runs.append((axes[0], _spiral(0, 6, -1.2, (r, 0, 1), 4 * t), BLUE if r > 0.5 else GREEN))
        runs.append((axes[1], _spiral(-0.7, 6, -0.7, (r, 0, 1), 5 * t), BLUE if r > 0.5 else GREEN))
        a = np.linspace(0, TAU, 60)
        axes[0].plot(r * np.cos(a), r * np.sin(a), 0 * a, color=INK, lw=1.2)
        for u in np.arange(12) * TAU / 12:
            axes[1].plot([0, r * math.cos(u)], [0, r * math.sin(u)], [0, 1], color=PALE, lw=0.6)
    for z, tone in ((-0.8, GREEN), (0, BLUE), (0.8, RUST)):
        runs.append((axes[2], _spiral(0.6, 6, 0, (0.09, 0, z), 3.9 * t), tone))
        for sx in (1, -1):
            for sy in (1, -1):
                p = np.stack([sx * np.exp(-3 * t), 0.06 * sy * np.exp(2.8 * t), np.full(400, z)])
                runs.append((axes[3], p, tone))
    for ax in axes[2:]:
        ax.plot([0, 0], [0, 0], [-1, 1], color=INK, lw=3)
    _floor(axes[0])
    return _movie(fig, axes, runs)


@figure(
    f"{NODE}-commute",
    node=NODE,
    caption="Лінійна еквівалентність: перетворення $h$ переносить не лише криві, а й позначки часу (точки через рівні проміжки). Ліворуч потік $A$, посередині його образ — потік $B=hAh^{-1}$ з тими самими власними числами. Праворуч потік $2B$: криві ті самі, що посередині, але позначки не збігаються — це вже інший потік.",
)
def commute(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.1), layout="constrained")
    a = np.diag([-1.0, -2.0])
    h = np.array([[1.0, 0.55], [0.25, 0.9]])
    b = h @ a @ np.linalg.inv(h)
    t, marks = np.linspace(0, 6, 200), np.arange(8) * 0.35
    for ax, m, frame, tone in (
        (axes[0], a, np.eye(2), BLUE),
        (axes[1], b, h, RUST),
        (axes[2], 2 * b, h, GREEN),
    ):
        for u in np.arange(8) * TAU / 8 + 0.35:
            s = frame @ (1.35 * np.array([math.cos(u), math.sin(u)]))
            ax.plot(*np.stack([expm(q * m) @ s for q in t], 1), color=tone, lw=1.4)
            ax.plot(*np.stack([expm(q * m) @ s for q in marks], 1), "o", color=tone, ms=3.6)
        for e in frame.T:
            ax.plot(
                [-1.5 * e[0], 1.5 * e[0]], [-1.5 * e[1], 1.5 * e[1]], color=GREY, lw=1, zorder=0
            )
        ax.set(xlim=(-2, 2), ylim=(-1.6, 1.6))
        ax.set_aspect("equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-smooth",
    node=NODE,
    caption="Чому гладкої заміни не досить. Потоки $e^tx$ і $e^{at}x$ пов'язує $h(x)=\\operatorname{sgn}x\\,|x|^a$: при $a=2$ (синя) похідна в нулі зникає, при $a=\\frac{1}{2}$ (іржава) — нескінченна. У парі «$h$ і $h^{-1}$» одна завжди негладка; лише при $a=1$ (сіра) все гаразд.",
)
def smooth(rng):
    fig, ax = plt.subplots(figsize=(4.8, 3.9), layout="constrained")
    x = np.linspace(-1.3, 1.3, 801)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)
    for a, tone in ((1, GREY), (2, BLUE), (0.5, RUST)):
        ax.plot(x, F.power_map(x, a), color=tone, lw=2.4)
    ax.plot(0, 0, "o", color=INK, ms=5)
    ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), xlabel="$x$", ylabel="$h(x)$")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-drain",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Вода над стоком: витягування вздовж осі зі швидкістю $1$, стискання в площині по $-\\frac{1}{2}$ і обертання. Порошинки підходять по спіралі до осі й ідуть униз. Сума власних чисел — нуль: вода не стискається.",
)
def drain(rng):
    fig = plt.figure(figsize=(5.2, 5.4))
    axes = _space(fig, ([-0.2, -0.2, 1.4, 1.4],), zoom=0.85)
    ax = axes[0]
    n = 260
    angle, radius, z0 = rng.uniform(0, TAU, n), np.sqrt(rng.uniform(0, 1, n)), rng.uniform(0, 1, n)
    for u in np.arange(6) * TAU / 6:
        p = _spiral(-0.5, 5, 1, (math.cos(u), math.sin(u), -0.12), np.linspace(0, 2.1, 200))
        ax.plot(p[0], p[1], p[2] + 1, color=PALE, lw=1)
    ax.plot([0, 0], [0, 0], [-1, 1], color=GOLD, lw=1.6)
    dots = ax.plot([], [], [], "o", color=BLUE, ms=3.4, alpha=0.8)[0]
    frames = 100

    def draw(k):
        s = (z0 + k / frames) % 1.0 * 2.3
        p = _spiral(-0.5, 5, 1, (radius * np.cos(angle), radius * np.sin(angle), -0.17), s)
        dots.set_data_3d(p[0], p[1], p[2] + 1)
        ax.view_init(20, 30 + 90 * k / frames)
        return []

    return FuncAnimation(fig, draw, frames=frames)


@figure(
    f"{NODE}-invariants",
    node=NODE,
    caption="Мапа нестисливої течії: інваріанти $R$ і $Q$ градієнта швидкості. Над іржавою кривою $Q^3+\\frac{27}{4}R^2=0$ є обертання — вихор; під нею всі власні числа дійсні. Зліва вихор витягується вздовж осі, справа сплющується. Зелена точка — стік у ванні, синя — виміряний градієнт із задачі.",
)
def invariants(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
    r = np.linspace(-6, 6, 400)
    q = -np.cbrt(27 * r * r / 4)
    ax.fill_between(r[r <= 0], q[r <= 0], 7, color=BLUE, alpha=0.14, lw=0)
    ax.fill_between(r[r >= 0], q[r >= 0], 7, color=GOLD, alpha=0.16, lw=0)
    ax.fill_between(r, -7, q, color=GREY, alpha=0.22, lw=0)
    ax.plot(r, q, color=RUST, lw=2.4)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)
    ax.plot(0.723, 2.98, "o", color=BLUE, ms=9)
    a, w = -0.5, 2.0
    ax.plot(2 * a * (a * a + w * w), w * w - 3 * a * a, "o", color=GREEN, ms=9)
    ax.set(xlim=(-6, 6), ylim=(-7, 7), xlabel="$R$", ylabel="$Q$", xticks=[0], yticks=[0])
    return fig


@figure(
    f"{NODE}-limits",
    node=NODE,
    caption="Діряве відро на $5$ запитів, стік $10$ за секунду. Синя — рівень води; пропущений запит додає одиницю, відхилені позначено хрестиками. Іржава — те саме в іншому обмежувачі: єдине число $T$, момент спорожнення. Рівень дорівнює $10(T-t)$, поки $T>t$.",
)
def limits(rng):
    arrivals = np.array(
        [
            0.1,
            0.12,
            0.14,
            0.16,
            0.18,
            0.2,
            0.22,
            0.3,
            0.32,
            0.55,
            0.95,
            1.2,
            1.22,
            1.24,
            1.26,
            1.28,
            1.3,
            1.36,
        ]
    )
    ok = F.timestamp_limiter(arrivals, 10, 5)
    t = np.linspace(0, 1.9, 3801)
    empty = np.zeros_like(t)
    last = 0.0
    for a, good in zip(arrivals, ok, strict=True):
        if good:
            last = max(last, a) + 0.1
        empty[t >= a] = last
    fig, axes = plt.subplots(2, 1, figsize=(8.2, 4.0), layout="constrained", sharex=True)
    axes[0].fill_between(t, 0, np.maximum(10 * (empty - t), 0), color=BLUE, alpha=0.25, lw=0)
    axes[0].plot(t, np.maximum(10 * (empty - t), 0), color=BLUE, lw=1.8)
    axes[0].axhline(5, color=GREY, lw=1.2, ls="--")
    axes[0].plot(arrivals[ok], np.full(ok.sum(), 5.9), "|", color=GREEN, ms=11, mew=2)
    axes[0].plot(arrivals[~ok], np.full((~ok).sum(), 5.9), "x", color=RUST, ms=7, mew=1.8)
    axes[0].set(ylim=(0, 6.5), yticks=[0, 5], ylabel="рівень")
    axes[1].plot(t, empty, color=RUST, lw=2)
    axes[1].plot(t, t, color=GREY, lw=1.2, ls="--")
    axes[1].set(
        xlim=(0, 1.9),
        ylim=(0, 1.9),
        yticks=[0, 1],
        ylabel="$T$",
        xlabel="час, секунди",
        xticks=[0, 0.5, 1, 1.5],
        xticklabels=["$0$", "$0{,}5$", "$1$", "$1{,}5$"],
    )
    return fig


@figure(
    f"{NODE}-car",
    node=NODE,
    caption="Підвіска автомобіля й контур $RLC$ з тими самими власними числами $-2{,}5\\pm9{,}7i$. Ліворуч просідання кузова після вибоїни; посередині напруга на конденсаторі — той самий графік; праворуч контур, у якого все відбувається в $100$ разів швидше.",
)
def car(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 2.7), layout="constrained", sharey=True)
    for ax, m, span, unit, tone in (
        (axes[0], F.oscillator(5, 100), 1.6, "секунди", RUST),
        (axes[1], F.circuit(5, 1, 0.01), 1.6, "секунди", BLUE),
        (axes[2], F.circuit(5, 0.01, 1e-4), 0.016, "мілісекунди", GREEN),
    ):
        t = np.linspace(0, span, 400)
        y = np.array([(expm(s * m) @ [1.0, 0.0])[0] for s in t])
        ax.axhline(0, color=GREY, lw=0.8)
        ax.plot(t, y, color=tone, lw=2.4)
        ax.set(xlim=(0, span), xlabel=unit, xticks=[0, span / 2, span], yticks=[0, 1])
        ax.set_xticklabels(["$0$", "$8$", "$16$"] if span < 1 else ["$0$", "$0{,}8$", "$1{,}6$"])
    return fig


@figure(
    f"{NODE}-twins",
    node=NODE,
    caption="Дві лінійні мережі з різними вагами. Ліворуч приховані стани: дві різні спіралі. Праворуч виходи: кола й хрестики збігаються точно. Іржава крива — мережа, у якої ваги взято як середнє двох: вона поводиться зовсім інакше.",
)
def twins(rng):
    a1, b1, c1 = np.array([[0.9, 0.2], [-0.2, 0.9]]), np.array([1.0, 0]), np.array([1.0, 1])
    t = np.array([[2.0, 1], [1, 1]])
    a2, b2, c2 = t @ a1 @ np.linalg.inv(t), t @ b1, c1 @ np.linalg.inv(t)
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.3), layout="constrained", width_ratios=(1, 1.7))
    n = 36
    for a, b, tone, mark in ((a1, b1, BLUE, "o"), (a2, b2, GREEN, "x")):
        states = np.stack([np.linalg.matrix_power(a, k) @ b for k in range(n)], 1)
        axes[0].plot(*states, "-", color=tone, lw=1)
        axes[0].plot(*states, mark, color=tone, ms=4)
    axes[0].plot(0, 0, "o", color=INK, ms=4)
    axes[0].set_aspect("equal")
    _bare(axes[0])
    k = np.arange(n)
    axes[1].axhline(0, color=GREY, lw=0.8)
    axes[1].plot(k, F.responses((a1 + a2) / 2, (b1 + b2) / 2, (c1 + c2) / 2, n), color=RUST, lw=2)
    axes[1].plot(k, F.responses(a1, b1, c1, n), "o", mfc="none", mec=BLUE, ms=8, mew=1.6)
    axes[1].plot(k, F.responses(a2, b2, c2, n), "x", color=GREEN, ms=6, mew=1.6)
    axes[1].set(xlim=(-0.5, n), xlabel="$k$", ylabel="вихід", yticks=[0, 1])
    return fig
