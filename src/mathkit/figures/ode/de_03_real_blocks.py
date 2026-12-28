"""Арнольд, §20 — інваріантна площина й пряма, еліптичний поворот, мапа особливих точок, маятник із тертям;
гойдання літака, генна петля, автомасштабування, ділові цикли."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection
from scipy.linalg import expm

from mathkit.core import real_blocks as B
from mathkit.core.trajectories import trajectory
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.20"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-plane",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Оператор у $\\mathbb R^3$ з одним дійсним власним числом і парою $\\alpha\\pm i\\omega$. Простір розпадається на пряму (золота) й площину (сітка), натягнуту на дійсну $x$ (синя) й уявну $y$ (зелена) частини комплексного власного вектора. У площині — спіраль, уздовж прямої — згасання; решта рухів — їхні суми.",
)
def plane(rng):
    fig = plt.figure(figsize=(5.4, 5.2))
    ax = fig.add_axes([-0.16, -0.16, 1.32, 1.32], projection="3d", computed_zorder=False)
    x, y, e = np.array([1.0, 0.1, 0.25]), np.array([-0.35, 0.8, 0.2]), np.array([0.25, -0.2, 1.0])
    h = np.stack([x, y, e], 1)
    a = h @ np.array([[-0.12, 1.6, 0], [-1.6, -0.12, 0], [0, 0, -0.45]]) @ np.linalg.inv(h)
    q = np.linspace(-1.2, 1.2, 11)
    seg = [np.stack([u * x - 1.2 * y, u * x + 1.2 * y]) for u in q] + [
        np.stack([u * y - 1.2 * x, u * y + 1.2 * x]) for u in q
    ]
    ax.add_collection3d(Line3DCollection(seg, colors=PALE, linewidths=0.8))
    ax.plot(*np.outer(e, [-1.35, 1.35]), color=GOLD, lw=2.6)
    for v, tone in ((x, BLUE), (y, GREEN)):
        ax.quiver(0, 0, 0, *v, color=tone, lw=2.8, arrow_length_ratio=0.12)
    t = np.linspace(0, 11, 111)
    grid = np.stack([expm(u * a) for u in t])
    starts = [1.05 * x + 1.25 * e, -0.9 * x - 1.25 * e, 1.1 * y]
    tones = (RUST, PURPLE, INK)
    paths = [(grid @ s).T for s in starts]
    dots = []
    for p, tone in zip(paths, tones, strict=True):
        ax.plot(*p, color=tone, lw=1.5, alpha=0.85)
        dots.append(ax.plot([], [], [], "o", color=tone, ms=7, zorder=6)[0])
    ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-1.1, 1.1))
    ax.set_box_aspect((1, 1, 1), zoom=0.92)
    ax.set_axis_off()

    def draw(k):
        for p, dot in zip(paths, dots, strict=True):
            dot.set_data_3d(*p[:, min(k, 110) : min(k, 110) + 1])
        ax.view_init(32, 20 + 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


def _cat() -> np.ndarray:
    s = np.linspace(-np.pi - 0.45, 0.45, 40)
    chin = np.stack([0.5 * np.cos(s), 0.42 * np.sin(s)])
    ears = np.array(
        [[0.47, 0.5, 0.2, 0.0, -0.2, -0.5, -0.47], [0.2, 0.62, 0.38, 0.4, 0.38, 0.62, 0.2]]
    )
    return np.concatenate([chin, ears], axis=1)


@figure(
    f"{NODE}-cats",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Еліптичний поворот. Ліворуч звичайний поворот; праворуч та сама карусель у похилих координатах. Коти то розтягуються, то стискаються, але площа кожного стала, і через повний оберт усі повертаються до себе. Для оператора праворуч це і є «поворот» — у його власній евклідовій структурі.",
)
def cats(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.7), layout="constrained", width_ratios=(1, 1.5))
    m = np.array([[1.5, 0.45], [0.0, 0.72]])
    base = 0.52 * _cat()
    n = 8
    sets = []
    for ax, h in zip(axes, (np.eye(2), m), strict=True):
        s = np.linspace(0, TAU, 160)
        for r in (0.68, 1.4):
            ax.plot(*(h @ (r * np.stack([np.cos(s), np.sin(s)]))), color=PALE, lw=1.4)
        ax.plot(0, 0, "o", color=INK, ms=5)
        bodies = [
            ax.fill(
                [0, 1, 1],
                [0, 0, 1],
                color=RUST if j == 0 else BLUE,
                alpha=0.55 if j == 0 else 0.3,
                lw=0,
            )[0]
            for j in range(n)
        ]
        sets.append((h, bodies))
        w = 1.5 if h is not m else 2.3
        ax.set(xlim=(-w, w), ylim=(-1.5, 1.5))
        ax.set_aspect("equal")
        ax.set_axis_off()

    def draw(k):
        for h, bodies in sets:
            for j, body in enumerate(bodies):
                a = TAU * j / n - TAU * k / 120
                c, s = math.cos(a), math.sin(a)
                turn = np.array([[c, -s], [s, c]])
                body.set_xy((h @ turn @ (base + np.array([[0], [1.02]]))).T)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-chart",
    node=NODE,
    caption="Усі плоскі системи на одній мапі: по горизонталі слід, по вертикалі визначник. Нижче осі — сідла; під параболою $\\det=\\frac14\\operatorname{tr}^2$ — вузли, над нею — фокуси; на піввісі $\\operatorname{tr}=0$, $\\det>0$ — центри. Маятник із тертям (іржава лінія $\\det=1$) проходить від центру через фокуси до вузлів.",
)
def chart(rng):
    fig, ax = plt.subplots(figsize=(7.8, 5.0), layout="constrained")
    s = np.linspace(-3.4, 3.4, 300)
    p = s * s / 4
    ax.fill_between(s, -1.7, 0, color=GREY, alpha=0.22, lw=0)
    ax.fill_between(s[s <= 0], 0, p[s <= 0], color=BLUE, alpha=0.22, lw=0)
    ax.fill_between(s[s >= 0], 0, p[s >= 0], color=RUST, alpha=0.2, lw=0)
    ax.fill_between(s[s <= 0], p[s <= 0], 3.2, color=BLUE, alpha=0.09, lw=0)
    ax.fill_between(s[s >= 0], p[s >= 0], 3.2, color=RUST, alpha=0.08, lw=0)
    ax.plot(s, p, color=INK, lw=2)
    ax.axhline(0, color=INK, lw=1.2)
    ax.plot([0, 0], [0, 3.2], color=GREEN, lw=2.6)
    ax.plot([-3.4, 0], [1, 1], color=RUST, lw=2)
    ax.plot(0, 1, "o", color=RUST, ms=7, zorder=5)
    ax.plot(-2, 1, "o", mfc="white", mec=RUST, ms=8, mew=2, zorder=5)

    def small(x, y, a, tone, span):
        t = np.linspace(*span, 240)
        for u in np.arange(0, TAU, TAU / 6):
            z = np.stack([expm(q * a) @ [math.cos(u), math.sin(u)] for q in t], 1)
            z = z / 1.0
            keep = np.abs(z).max(0) < 1.6
            ax.plot(x + 0.24 * z[0, keep], y + 0.24 * z[1, keep], color=tone, lw=0.9)

    small(-1.15, 2.3, np.array([[-0.3, 1.4], [-1.4, -0.3]]), BLUE, (0, 9))
    small(1.15, 2.3, np.array([[0.3, 1.4], [-1.4, 0.3]]), RUST, (-9, 0))
    small(-2.75, 0.45, np.array([[-0.5, 0], [0, -1.6]]), BLUE, (0, 8))
    small(2.75, 0.45, np.array([[0.5, 0], [0, 1.6]]), RUST, (-8, 0))
    small(0, -0.95, np.array([[0.0, 1], [1, 0]]), INK, (-2.6, 2.6))
    for r in (0.12, 0.26):
        t = np.linspace(0, TAU, 80)
        ax.plot(0.0 + r * np.cos(t), 2.3 + r * np.sin(t), color=GREEN, lw=1.4)
    ax.set(xlim=(-3.4, 3.4), ylim=(-1.7, 3.2), xlabel=r"$\mathrm{tr}\,A$", ylabel=r"$\det A$")
    ax.set_aspect("equal")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-friction",
    node=NODE,
    caption="Маятник $\\ddot x=-x-k\\dot x$ при трьох значеннях тертя: $k=0{,}4$ — згасні коливання; $k=1{,}9$ — один ледь помітний проскок; $k=3$ — коливань немає. Пунктир — $re^{-kt/2}$: для $k<2$ це обвідна, а для $k>2$ розв'язок зрештою її переростає.",
)
def friction(rng):
    fig, axes = plt.subplots(2, 3, figsize=(8.8, 4.4), layout="constrained", height_ratios=(1, 1.1))
    t = np.linspace(0, 16, 800)
    for col, (k, tone) in enumerate(((0.4, BLUE), (1.9, GREEN), (3.0, RUST))):
        a = np.array([[0.0, 1], [-1, -k]])
        p = B.real_solution(a, [1, 0.6], t)
        r = max(1.05, float(np.abs(p[0] / np.exp(-k * t / 2))[t < 6].max())) if k < 2 else 1.6
        ax = axes[0, col]
        ax.plot(t, p[0], color=tone, lw=2.2)
        for sign in (1, -1):
            ax.plot(t, sign * r * np.exp(-k * t / 2), color=GREY, lw=1.2, ls="--")
        ax.axhline(0, color=GREY, lw=0.8)
        ax.set(xlim=(0, 16 if k < 1 else 9), ylim=(-1.25, 1.65), xlabel="$t$")
        _bare(ax)
        ax = axes[1, col]
        for s in ([1, 0.6], [-1.2, 0.2], [0.3, -1.3], [-0.2, 1.3]):
            q = B.real_solution(a, s, t)
            ax.plot(*q, color=tone, lw=1.3)
            ax.annotate("", q[:, 22], q[:, 14], arrowprops={"arrowstyle": "-|>", "color": tone})
        ax.plot(0, 0, "o", color=INK, ms=4)
        ax.set(xlim=(-1.6, 1.6), ylim=(-1.4, 1.4), xlabel=f"$k={k:g}$".replace(".", "{,}"))
        ax.set_aspect("equal")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-basins",
    node=NODE,
    caption="Справжній маятник $\\ddot x=-\\sin x-k\\dot x$, $k=0{,}15$. Колір показує, після скількох повних обертів рух зупиниться внизу. Смуги закручуються навколо стійких фокусів і розділені сепаратрисами верхніх рівноваг (сідел).",
)
def basins(rng):
    fig, ax = plt.subplots(figsize=(8.6, 4.0), layout="constrained")
    k = 0.15
    x, y = np.meshgrid(np.linspace(-7.2, 13.4, 420), np.linspace(-3.6, 3.6, 170))
    end = trajectory(B.pendulum_field(k), np.stack([x, y]), [0.0, 70.0], 700)[..., -1]
    well = np.rint(end[0] / TAU)
    tones = [PALE, "#a9bdd3", "#dcb9a6", "#b9c9a6", "#e3d2a0", "#c9b8d4"]
    img = np.array([plt.matplotlib.colors.to_rgb(tones[int(v) % 6]) for v in well.ravel()]).reshape(
        *well.shape, 3
    )
    ax.imshow(
        img,
        extent=(-7.2, 13.4, -3.6, 3.6),
        origin="lower",
        aspect="auto",
        interpolation="nearest",
        rasterized=True,
    )
    t = np.linspace(0, 60, 2400)
    for s, tone in (([-6.9, 3.3], RUST), ([-math.pi + 0.02, 0.0], BLUE), ([13.0, -2.6], GREEN)):
        p = trajectory(B.pendulum_field(k), s, t, 3)
        ax.plot(*p, color=tone, lw=1.6)
        ax.annotate("", p[:, 40], p[:, 30], arrowprops={"arrowstyle": "-|>", "color": tone})
    for j in (-1, 0, 1, 2):
        ax.plot(TAU * j, 0, "o", color=INK, ms=5)
    for j in (-1, 0, 1):
        ax.plot(math.pi + TAU * j, 0, "x", color=INK, ms=8, mew=2)
    ax.set(
        xlim=(-7.2, 13.4),
        ylim=(-3.6, 3.6),
        xlabel="$x$",
        ylabel=r"$\dot x$",
        xticks=[-TAU, 0, TAU, 2 * TAU],
        xticklabels=[r"$-2\pi$", "$0$", r"$2\pi$", r"$4\pi$"],
        yticks=[-3, 0, 3],
    )
    return fig


def _body(points, turn, scale=1.0, at=(0, 0)):
    c, s = math.cos(turn), math.sin(turn)
    p = np.array([[c, -s], [s, c]]) @ np.asarray(points).T * scale
    return p[0] + at[0], p[1] + at[1]


@figure(
    f"{NODE}-jet",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Літак після бічного пориву (ковзання на схемі перебільшено вшестеро, крен — удвічі). Ліворуч вигляд згори: ніс нишпорить праворуч-ліворуч; посередині ззаду: крила хитаються в тому самому ритмі, але втричі сильніше. Це «голландський крок», пара $-0{,}033\\pm0{,}947i$. Праворуч кут ковзання (синій) і крен (іржавий): крен ще довго повільно вирівнюється, бо є дійсне $\\lambda=-0{,}007$.",
)
def jet(rng):
    fig, axes = plt.subplots(
        1, 3, figsize=(9.0, 3.3), layout="constrained", width_ratios=(1, 1.1, 1.5)
    )
    t = np.linspace(0, 40, 141)
    p = B.real_solution(B.JET, [0.05, 0, 0, 0.15], t)
    top = np.array(
        [
            [0, 1.1],
            [0.09, 0.9],
            [0.1, 0.3],
            [1.0, -0.15],
            [1.0, -0.3],
            [0.1, -0.12],
            [0.07, -0.75],
            [0.36, -0.98],
            [0.36, -1.08],
            [0, -0.98],
        ]
    )
    top = np.concatenate([top, top[::-1] * [-1, 1]])
    s = np.linspace(0, TAU, 30)
    hull = np.stack([0.13 * np.cos(s), 0.13 * np.sin(s)], 1)
    wing = np.array([[-1.1, 0.13], [0, -0.06], [1.1, 0.13], [1.1, 0.09], [0, -0.12], [-1.1, 0.09]])
    fin = np.array([[-0.025, 0.1], [0.025, 0.1], [0.012, 0.5], [-0.012, 0.5]])
    shapes = [axes[0].fill(*top.T, color=BLUE, alpha=0.75, lw=0)[0]]
    axes[0].plot([0, 0], [-1.25, 1.3], color=GREY, lw=1, ls="--")
    rear = [axes[1].fill(*q.T, color=RUST, alpha=0.8, lw=0)[0] for q in (hull, wing, fin)]
    axes[1].plot([-1.25, 1.25], [0, 0], color=GREY, lw=1, ls="--")
    for ax in axes[:2]:
        ax.set(xlim=(-1.25, 1.25), ylim=(-1.3, 1.3))
        ax.set_aspect("equal")
        ax.set_axis_off()
    deg = 180 / np.pi
    axes[2].axhline(0, color=GREY, lw=0.8)
    lines = []
    for row, tone in ((0, BLUE), (3, RUST)):
        axes[2].plot(t, p[row] * deg, color=tone, lw=0.9, alpha=0.35)
        lines.append(axes[2].plot([], [], color=tone, lw=2.2)[0])
    axes[2].set(
        xlim=(0, 40),
        ylim=(-10, 16),
        xlabel="секунди",
        ylabel="градуси",
        xticks=[0, 20, 40],
        yticks=[-10, 0, 10],
    )

    def draw(k):
        shapes[0].set_xy(np.stack(_body(top, 6 * p[0, k]), 1))
        for q, shape in zip((hull, wing, fin), rear, strict=True):
            shape.set_xy(np.stack(_body(q, -2 * p[3, k]), 1))
        for row, line in zip((0, 3), lines, strict=True):
            line.set_data(t[: k + 1], p[row, : k + 1] * deg)
        return []

    return FuncAnimation(fig, draw, frames=len(t))


@figure(
    f"{NODE}-genes",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Три гени, що пригнічують один одного по колу. Точка — концентрації трьох білків. Уздовж діагоналі (золота: усі однакові) рівновага притягує, а у перпендикулярній площині — нестійкий фокус. Тому траєкторія (синя) розкручується й виходить на замкнений цикл (іржавий): клітина стала годинником.",
)
def genes(rng):
    fig = plt.figure(figsize=(5.4, 5.2))
    ax = fig.add_axes([-0.16, -0.16, 1.32, 1.32], projection="3d", computed_zorder=False)
    x, _ = B.repressilator_gain(10, 3)
    t = np.linspace(0, 60, 2401)
    p = trajectory(B.repressilator(10, 3), [x + 3.2, x + 3.0, x + 3.3], t, 3)
    ax.plot(*np.outer(np.ones(3), [0, 5.6]), color=GOLD, lw=2.6)
    u, v = np.array([1, -1, 0]) / math.sqrt(2), np.array([1, 1, -2]) / math.sqrt(6)
    q = np.linspace(-3.4, 3.4, 9)
    seg = [np.stack([x + a * u - 3.4 * v, x + a * u + 3.4 * v]) for a in q] + [
        np.stack([x + a * v - 3.4 * u, x + a * v + 3.4 * u]) for a in q
    ]
    ax.add_collection3d(Line3DCollection(seg, colors=PALE, linewidths=0.7))
    ax.plot(*p[:, :1500], color=BLUE, lw=1.1, alpha=0.85)
    ax.plot(*p[:, 2000:], color=RUST, lw=3)
    dot = ax.plot([], [], [], "o", color=INK, ms=7, zorder=6)[0]
    ax.plot([x], [x], [x], "o", color=INK, ms=5)
    ax.set(xlim=(0, 5), ylim=(0, 5), zlim=(0, 5))
    ax.set_box_aspect((1, 1, 1), zoom=0.8)
    ax.set_axis_off()

    def draw(k):
        dot.set_data_3d(*p[:, min(18 * k, 2400) : min(18 * k, 2400) + 1])
        ax.view_init(18, 5 + 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-queue",
    node=NODE,
    caption="Автомасштабування після сплеску: довжина черги (синя) і кількість зайвих серверів (золота). Без гальма ($b=0$) — вічне гойдання; зі слабким ($b=0{,}02$) — довге; $b=0{,}2$ на межі фокуса й вузла — найшвидше заспокоєння без проскоку.",
)
def queue(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 2.9), layout="constrained", sharey=True)
    t = np.linspace(0, 200, 800)
    for ax, b in zip(axes, (0.0, 0.02, 0.2), strict=True):
        a = B.autoscaler(0.01, b)
        p = np.stack([expm(s * a) @ [1, 0] for s in t], 1)
        ax.axhline(0, color=GREY, lw=0.8)
        ax.plot(t, p[0], color=BLUE, lw=2.2)
        ax.plot(t, 10 * p[1], color=GOLD, lw=1.6)
        ax.set(
            xlim=(0, 200),
            ylim=(-1.1, 1.1),
            xlabel=f"$b={b:g}$".replace(".", "{,}"),
            xticks=[0, 100, 200],
            yticks=[0],
        )
    return fig


@figure(
    f"{NODE}-cycles",
    node=NODE,
    caption="Модель Семюелсона. Ліворуч площина параметрів: над кривою коливань немає, під нею — цикли, що гаснуть (синя зона, $cv<1$) або наростають (іржава). Праворуч економіка з $c=0{,}6$, $v=1{,}2$ після одноразового збільшення витрат: хвилі довжиною $9$ років.",
)
def cycles(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.5), layout="constrained", width_ratios=(1, 1.3))
    v = np.linspace(0.0, 4, 300)
    edge = 4 * v / (1 + v) ** 2
    ax = axes[0]
    limit = np.minimum(1, 1 / np.maximum(v, 1e-9))
    ax.fill_between(v, 0, np.minimum(edge, limit), color=BLUE, alpha=0.2, lw=0)
    ax.fill_between(
        v, np.minimum(edge, limit), edge, where=edge > limit, color=RUST, alpha=0.2, lw=0
    )
    ax.plot(v, edge, color=INK, lw=2)
    ax.plot(v[v >= 1], 1 / v[v >= 1], color=RUST, lw=2, ls="--")
    ax.plot(1.2, 0.6, "o", color=GREEN, ms=9, zorder=5)
    ax.set(
        xlim=(0, 4),
        ylim=(0, 1.02),
        xlabel="$v$",
        ylabel="$c$",
        xticks=[0, 1, 2, 3, 4],
        yticks=[0, 1],
    )
    y = [2.5, 2.5]
    for _ in range(40):
        y.append(1.1 + 0.6 * y[-1] + 0.72 * (y[-1] - y[-2]))
    ax = axes[1]
    ax.axhline(2.75, color=GREY, lw=1.2, ls="--")
    ax.plot(np.arange(-1, 41), y, "o-", color=GREEN, lw=1.6, ms=4)
    ax.set(
        xlim=(-1, 40),
        xlabel="роки",
        ylabel="випуск",
        xticks=[0, 10, 20, 30, 40],
        yticks=[2.5, 2.75, 3.0],
        yticklabels=["$2{,}5$", "$2{,}75$", "$3$"],
    )
    return fig
