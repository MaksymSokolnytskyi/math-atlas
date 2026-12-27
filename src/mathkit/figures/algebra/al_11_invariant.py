"""§11.1 Вінберга (с. 478–491) — інваріантні прямі, блоки, пружність кристалів, чашка з ручкою,
правила голосування, канал із луною."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import representations as R
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.11.01"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi
PROFILE = np.array([2, 3, 0, 4, 0, 1])  # ABC, ACB, BAC, BCA, CAB, CBA


@figure(
    f"{NODE}-lines",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Три представлення групи дійсних чисел на площині; параметр t коливається. Ліворуч — розтяг і стиск: на місці стоять дві прямі (іржаві), вони доповнюють одна одну. Посередині — зсув: така пряма лише одна, доповнення немає. Праворуч — поворот: не стоїть жодна.",
)
def lines(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.9), layout="constrained")
    angles = np.linspace(0, np.pi, 16, endpoint=False) + np.pi / 32
    rows = []
    for ax, fixed in zip(axes, ((0, np.pi / 2), (0,), ()), strict=True):
        ax.set(xlim=(-1.08, 1.08), ylim=(-1.08, 1.08), aspect="equal")
        ax.set_axis_off()
        s = np.linspace(0, TAU, 200)
        ax.plot(np.cos(s), np.sin(s), color=GREY, lw=1)
        rows.append([ax.plot([], [], color=BLUE, lw=1.3, alpha=0.75)[0] for _ in angles])
        for f in fixed:
            ax.plot([-np.cos(f), np.cos(f)], [-np.sin(f), np.sin(f)], color=RUST, lw=3.2, zorder=4)

    def draw(k):
        t = 1.6 * np.sin(TAU * k / 100)
        group = (
            np.diag([np.exp(t), np.exp(-t)]),
            np.array([[1, 2 * t], [0, 1]]),
            np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]),
        )
        for g, row in zip(group, rows, strict=True):
            for a, ln in zip(angles, row, strict=True):
                v = g @ np.array([np.cos(a), np.sin(a)])
                v = v / np.linalg.norm(v)
                ln.set_data([-v[0], v[0]], [-v[1], v[1]])
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-blocks",
    node=NODE,
    caption="Оператори на функціях у вершинах куба, матриці 8 на 8. Ліворуч — випадковий симетричний оператор. Посередині — його середнє за всіма 24 поворотами: лишилося чотири різні числа. Праворуч — той самий оператор у базисі з мінімальних інваріантних підпросторів вимірів 1, 3, 3, 1: на кожному він — просто число.",
)
def blocks(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 3.0), layout="constrained")
    corners = np.array(list(itertools.product((-1, 1), repeat=3)), float)
    group = []
    for g in R.cube_group():
        image = corners @ g.T
        group.append((abs(image[:, None] - corners[None]).sum(-1) < 1e-9).T.astype(float))
    a = rng.normal(size=(8, 8))
    a = a + a.T
    mean = R.symmetrize(a, group)
    x, y, z = corners.T
    basis = np.array([np.ones(8), x, y, z, x * y, y * z, x * z, x * y * z]).T / np.sqrt(8)
    for ax, m in zip(axes, (a, mean, basis.T @ mean @ basis), strict=True):
        v = abs(m).max()
        ax.imshow(m, cmap="PuOr", vmin=-v, vmax=v)
        ax.set(xticks=[], yticks=[])
        for s in ax.spines.values():
            s.set_visible(True)
    for u, v in ((0, 1), (1, 4), (4, 7), (7, 8)):
        q = np.array([u, v, v, u, u]) - 0.5
        axes[2].plot(q, np.array([u, u, v, v, u]) - 0.5, color=INK, lw=1.6)
    return fig


@figure(
    f"{NODE}-elastic",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Властивість кристала в кожному напрямку — відстань від центра до поверхні. Ліворуч — теплопровідність міді: лема Шура робить її кулею. Посередині — жорсткість міді на розтяг: уздовж діагоналей куба вона майже втричі більша, ніж уздовж ребер. Праворуч — жорсткість вольфраму: теж куля, але це збіг, а не наслідок симетрії.",
)
def elastic(rng):
    fig = plt.figure(figsize=(8.6, 3.2))
    u, v = np.meshgrid(np.linspace(0, TAU, 97), np.linspace(0, np.pi, 49))
    n = np.stack([np.sin(v) * np.cos(u), np.sin(v) * np.sin(u), np.cos(v)], -1)
    copper = R.young(R.CRYSTALS["мідь"], n)
    tungsten = R.young(R.CRYSTALS["вольфрам"], n)
    axes = []
    shapes = (
        (np.ones_like(copper) * 0.62, 0.7),
        (copper / 191.2, None),
        (tungsten / tungsten.max() * 0.62, 0.7),
    )
    for i, (r, tone) in enumerate(shapes):
        ax = fig.add_axes((i / 3 - 0.09, -0.22, 0.51, 1.44), projection="3d", computed_zorder=False)
        p = n * r[..., None]
        level = (r - 0.3) / 0.7 if tone is None else np.full_like(r, tone)
        light = 0.72 + 0.28 * (n @ np.array([0.3, -0.5, 0.81]))
        color = plt.get_cmap("cividis")(level)
        color[..., :3] *= np.clip(light, 0, 1)[..., None]
        ax.plot_surface(
            *np.moveaxis(p, -1, 0),
            facecolors=color,
            rstride=1,
            cstride=1,
            lw=0,
            shade=False,
            antialiased=False,
        )
        for e in np.eye(3) * 0.95:
            for s in (1, -1):
                ax.plot(*np.outer(e, [0.66 * s, s]), color=RUST, lw=1.8, zorder=0 if tone else 5)
        ax.set(xlim=(-0.8, 0.8), ylim=(-0.8, 0.8), zlim=(-0.8, 0.8))
        ax.set_box_aspect((1, 1, 1), zoom=1.05)
        ax.set_axis_off()
        axes.append(ax)

    def draw(k):
        for ax in axes:
            ax.view_init(24, 2 * k)
        return []

    return FuncAnimation(fig, draw, frames=45)


@figure(
    f"{NODE}-mug",
    node=NODE,
    kind="webp",
    fps=25,
    caption="Чашка згори, коливання обідка дуже збільшено. Ліворуч — удар ложкою навпроти ручки (стрілка): ручка рухається разом з обідком, нота нижча. Праворуч — удар під кутом 45° до ручки: ручка у вузлі, лише ковзає вздовж обідка, і нота вища. Різницю частот на рисунку теж збільшено.",
)
def mug(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.6), layout="constrained")
    s = np.linspace(0, TAU, 200)
    parts = []
    for ax, tap in zip(axes, (np.pi, 3 * np.pi / 4), strict=True):
        ax.set(xlim=(-1.6, 1.75), ylim=(-1.4, 1.4), aspect="equal")
        ax.set_axis_off()
        ax.plot(np.cos(s), np.sin(s), color=GREY, lw=1, ls="--")
        far, near = 1.62, 1.27
        ax.annotate(
            "",
            (near * np.cos(tap), near * np.sin(tap)),
            (far * np.cos(tap), far * np.sin(tap)),
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2.4},
        )
        (rim,) = ax.plot([], [], color=BLUE, lw=4)
        (handle,) = ax.plot([], [], color=INK, lw=6, solid_capstyle="round")
        parts.append((rim, handle))

    def draw(k):
        for (rim, handle), cycles, form in zip(parts, (5, 6), (0, 1), strict=True):
            a = 0.14 * np.cos(TAU * cycles * k / 120)
            radial = np.cos(2 * s) if form == 0 else -np.sin(2 * s)
            tangent = -np.sin(2 * s) / 2 if form == 0 else -np.cos(2 * s) / 2
            x = (1 + a * radial) * np.cos(s) - a * tangent * np.sin(s)
            y = (1 + a * radial) * np.sin(s) + a * tangent * np.cos(s)
            rim.set_data(x, y)
            q = np.linspace(-np.pi / 2, np.pi / 2, 40)
            dx, dy = x[0] - 1, y[0]
            handle.set_data(1.03 + dx + 0.42 * np.cos(q), dy + 0.3 * np.sin(q))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-masses",
    node=NODE,
    caption="Дві основні частоти кільця, на якому рівномірно закріплено k однакових важків (разом — десята частина маси кільця). Роздвоєння є лише при одному, двох і чотирьох важках. За трьох, п'яти й більше поворотна симетрія змушує частоти збігатися.",
)
def masses(rng):
    fig, ax = plt.subplots(figsize=(6.4, 3.3), layout="constrained")
    for k in range(1, 10):
        f = R.rim_frequencies(TAU * np.arange(k) / k, 0.1 / k)
        split = f[1] - f[0] > 1e-9
        ax.plot([k, k], f, color=RUST if split else BLUE, lw=2)
        ax.plot([k, k], f, "o", color=RUST if split else BLUE, ms=9)
    ax.set(
        xlabel="кількість важків",
        ylabel="частота (без важків — 1)",
        ylim=(0.915, 0.995),
        xticks=range(1, 10),
        yticks=(0.92, 0.94, 0.96, 0.98),
    )
    return fig


@figure(
    f"{NODE}-vote",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Ті самі бюлетені, різна ціна другого місця. Перше місце дає один бал, друге — від нуля до одного (повзунок унизу), третє — нуль. Коли друге місце не цінують, перемагає A; при половині бала — B; коли цінують як перше — C. Голоси не змінилися.",
)
def vote(rng):
    fig, (ax, low) = plt.subplots(
        2, 1, figsize=(5.4, 4.0), layout="constrained", height_ratios=(8, 1)
    )
    bars = ax.bar(range(3), [1, 1, 1], color=GREY, width=0.62)
    ax.set_xticks(range(3), ["A", "B", "C"], fontsize=15)
    top = float((R.tally_matrix((1, 1, 0)) @ PROFILE).max())
    ax.set(ylim=(0, top * 1.12), yticks=[])
    ax.spines["left"].set_visible(False)
    texts = [ax.text(i, 0, "", ha="center", va="bottom", fontsize=13) for i in range(3)]
    low.set(xlim=(-0.03, 1.03), ylim=(-1, 1))
    low.set_axis_off()
    low.plot([0, 1], [0, 0], color=GREY, lw=4, solid_capstyle="round")
    (dot,) = low.plot([], [], "o", color=INK, ms=11)
    colors = (BLUE, RUST, GREEN)

    def draw(k):
        q = k / 120
        s = float(np.clip(1.2 * (1 - abs(2 * q - 1)) - 0.1, 0, 1))
        score = R.tally_matrix((1, s, 0)) @ PROFILE
        best = score.argmax()
        for i, b in enumerate(bars):
            b.set_height(score[i])
            b.set_color(colors[i] if i == best else GREY)
            texts[i].set_position((i, score[i] + 0.08))
            texts[i].set_text(f"{score[i]:.1f}")
        dot.set_data([s], [0])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-channel",
    node=NODE,
    caption="Радар надсилає один відомий сигнал із 53 відліків. Ліворуч — прийняте (дійсна частина): сума чотирьох копій, зсунутих у часі й за частотою, на око нічого не видно. Праворуч — збіг прийнятого з кожною з 2809 можливих копій: чотири об'єкти (обведено), кожен зі своєю відстанню (затримка) і швидкістю (зсув частоти).",
)
def channel(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.4, 3.5), layout="constrained")
    n = 53
    s = R.probe(n)
    targets = [(9, 37, 1.0), (16, 13, 0.8j), (33, 29, 0.75), (45, 6, -0.7)]
    y = R.echo(s, targets)
    left.plot(np.arange(n), y.real, color=BLUE, lw=1.2)
    left.set(xlabel="час", yticks=[], xticks=(0, 25, 50))
    m = right.imshow(
        abs(R.matched(y, s)).T,
        origin="lower",
        cmap="cividis",
        vmin=0,
        vmax=1,
        interpolation="nearest",
    )
    right.set(xlabel="затримка", ylabel="зсув частоти", xticks=(0, 25, 50), yticks=(0, 25, 50))
    for a, b, _ in targets:
        right.plot(a, b, "o", mfc="none", mec=RUST, ms=15, mew=1.8)
    fig.colorbar(m, ax=right, ticks=(0, 0.5, 1), shrink=0.85)
    return fig
