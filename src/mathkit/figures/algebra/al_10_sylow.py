"""Гл. 10 §4 Вінберга (с. 458–461) — теореми Силова: намиста, п'ять реперів ікосаедра,
порядки простих груп, мобіль, порядок листків дендрограми, «вітряки» і суми двох квадратів."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Patch, Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import group_actions as A
from mathkit.core import sylow as S
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.10.04"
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


def _eye(el, az):
    e, a = math.radians(el), math.radians(az)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


@figure(
    f"{NODE}-necklaces",
    node=NODE,
    caption="Усі 32 намиста з п'яти намистин двох кольорів. Група з п'яти поворотів збирає їх в орбіти по п'ять (стовпці) — або залишає на місці (праворуч, іржава рамка). Довжина орбіти ділить просте число 5, іншого не дано. Тому 32 ≡ 2 (mod 5): кількість усіх точок і кількість нерухомих мають однакову остачу. На цьому тримається весь параграф.",
)
def necklaces(rng):
    words = list(itertools.product((0, 1), repeat=5))
    orbits = sorted(
        A.orbits(words, [lambda w: w[1:] + w[:1]]), key=lambda o: (-len(o), sum(max(o)), max(o))
    )
    fig, ax = plt.subplots(figsize=(8.6, 5.0), layout="constrained")

    def draw(word, x, y):
        a = np.pi / 2 - TAU * np.arange(5) / 5
        ax.plot(
            x + 0.3 * np.cos(np.linspace(0, TAU, 60)),
            y + 0.3 * np.sin(np.linspace(0, TAU, 60)),
            color=GREY,
            lw=1.2,
            zorder=1,
        )
        ax.scatter(
            x + 0.3 * np.cos(a),
            y + 0.3 * np.sin(a),
            s=95,
            c=[(GOLD, BLUE)[k] for k in word],
            edgecolor=INK,
            lw=0.8,
            zorder=2,
        )

    for i, o in enumerate(orbits):
        word = max(o)
        if len(o) == 1:
            x, y = 7.1, 1.0 + 1.6 * (i - 6)
            draw(word, x, y)
            ax.add_patch(Rectangle((x - 0.5, y - 0.5), 1, 1, fill=False, ec=RUST, lw=2))
            continue
        ax.add_patch(Rectangle((i - 0.45, -0.47), 0.9, 4.94, fc="#eef1f4", ec="none", zorder=0))
        for k in range(5):
            draw(word, i, 4 - k)
            word = word[1:] + word[:1]
    ax.set(xlim=(-0.6, 7.8), ylim=(-0.6, 4.6), aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-frames",
    node=NODE,
    kind="webp",
    fps=15,
    caption="П'ятнадцять осей крізь середини ребер ікосаедра розпадаються на п'ять трійок взаємно перпендикулярних (п'ять кольорів). Повороти на 180° навколо трьох осей одного кольору разом із тотожним — силовська 2-підгрупа. Таких підгруп п'ять, і кожен поворот ікосаедра якось їх переставляє: так група стає групою парних підстановок п'яти предметів.",
)
def frames(rng):
    turns = A.icosahedral_group()
    axes = S.half_turn_axes(turns)
    trios = S.frames(axes)
    colour = {i: k for k, t in enumerate(trios) for i in t}
    phi = (1 + 5**0.5) / 2
    verts = np.array(
        [np.roll([0, s, t * phi], k) for k in range(3) for s in (1, -1) for t in (1, -1)]
    )
    d = np.linalg.norm(verts[:, None] - verts[None], axis=2)
    edges = [(i, j) for i, j in itertools.combinations(range(12), 2) if abs(d[i, j] - 2) < 1e-6]
    faces = [
        t
        for t in itertools.combinations(range(12), 3)
        if all(abs(d[i, j] - 2) < 1e-6 for i, j in itertools.combinations(t, 2))
    ]
    verts = verts / np.linalg.norm(verts[0]) * 0.82
    fig, ax = _space(zoom=1.18)
    arts = []

    def update(k):
        while arts:
            arts.pop().remove()
        az, el = 3 * k, 16
        ax.view_init(el, az)
        eye = _eye(el, az)
        for near, z in ((False, 1), (True, 5)):
            polys = [verts[list(f)] for f in faces if (verts[list(f)].mean(0) @ eye > 0) == near]
            arts.append(
                ax.add_collection3d(
                    Poly3DCollection(
                        polys, facecolor="#e9edf1", alpha=0.25 if not near else 0.55, lw=0, zorder=z
                    )
                )
            )
            for i, j in edges:
                mid = (verts[i] + verts[j]) / 2
                if (mid @ eye > 0) != near:
                    continue
                unit = mid / np.linalg.norm(mid)
                c = PALETTE[colour[int(np.argmax(np.abs(axes @ unit)))]]
                arts.append(
                    ax.plot(
                        *np.array([verts[i], verts[j]]).T,
                        color=c,
                        lw=5 if near else 2,
                        alpha=1 if near else 0.35,
                        zorder=z + 1,
                        solid_capstyle="round",
                    )[0]
                )
                arts.append(
                    ax.plot(
                        *np.array([mid, unit * 1.0]).T,
                        color=c,
                        lw=2.6 if near else 1.4,
                        alpha=1 if near else 0.4,
                        zorder=z + 2 if near else z - 1,
                    )[0]
                )
        for i in trios[0]:
            arts.append(
                ax.plot(
                    *np.array([-axes[i], axes[i]]).T, color=PALETTE[0], lw=2.4, alpha=0.55, zorder=3
                )[0]
            )
        return []

    return FuncAnimation(fig, update, frames=120, blit=False)


@figure(
    f"{NODE}-counts",
    node=NODE,
    caption="Чи може група порядку n бути простою? Клітинки — числа від 1 до 180. Майже скрізь відповідь дає арифметика: або n просте (сині), або степінь простого (золоті), або якась силовська підгрупа мусить бути єдиною (світлі), або їх так мало, що група не вміщується в групу перестановок цих підгруп (сірі). Іржаві лишилися під питанням. Насправді прості групи є лише для 60 і 168 (обведено).",
)
def counts(rng):
    fig, ax = plt.subplots(figsize=(10.4, 5.2), layout="constrained")
    tint = {"prime": BLUE, "p-group": GOLD, "unique": "#e8ebee", "action": "#aab3bd", "open": RUST}
    for n in range(1, 181):
        x, y = (n - 1) % 20, -((n - 1) // 20)
        v = "p-group" if n == 1 else S.verdict(n)
        ax.add_patch(Rectangle((x, y), 0.92, 0.92, fc=tint[v] if n > 1 else PAPER, ec="none"))
        ax.text(
            x + 0.46,
            y + 0.45,
            str(n),
            ha="center",
            va="center",
            fontsize=11,
            color="white" if v in ("prime", "open", "p-group") and n > 1 else INK,
        )
        if n in (60, 168):
            ax.add_patch(
                Rectangle((x - 0.03, y - 0.03), 0.98, 0.98, fill=False, ec=INK, lw=3, zorder=4)
            )
    names = {
        "prime": "просте",
        "p-group": "степінь простого",
        "unique": "єдина силовська",
        "action": "замало силовських",
        "open": "потрібен інший аргумент",
    }
    ax.legend(
        handles=[Patch(color=tint[k], label=t) for k, t in names.items()],
        loc="lower center",
        bbox_to_anchor=(0.5, 1.0),
        ncols=5,
        frameon=False,
    )
    ax.set(xlim=(-0.1, 20), ylim=(-8.1, 1), aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-mobile",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 2: мобіль із восьми тягарців. Кожну з семи паличок можна повернути на пів оберта незалежно від решти, і знову вийде той самий мобіль: 2⁷ = 128 симетрій. Це й є силовська 2-підгрупа в групі всіх 8! перестановок тягарців.",
)
def mobile(rng):
    fig, ax = _space(size=(6.4, 5.4), zoom=1.12)
    speed = {(): 1, (0,): -1, (1,): 2, (0, 0): 2, (0, 1): -2, (1, 0): -1, (1, 1): 3}
    start = {k: rng.uniform(0, TAU) for k in speed}
    length = {0: 0.62, 1: 0.36, 2: 0.2}
    level = {0: 0.82, 1: 0.32, 2: -0.18, 3: -0.62}
    hue = plt.matplotlib.colormaps["turbo"](np.linspace(0.06, 0.94, 8))
    total = 120
    arts = []

    def update(k):
        while arts:
            arts.pop().remove()
        ax.view_init(12, 30)
        eye = _eye(12, 30)

        def hang(node, top, z):
            n = len(node)
            if n == 3:
                i = node[0] * 4 + node[1] * 2 + node[2]
                arts.append(
                    ax.plot(*np.array([top, [top[0], top[1], z]]).T, color=INK, lw=0.9, zorder=3)[0]
                )
                p = np.array([top[0], top[1], z - 0.07])
                arts.append(
                    ax.plot(
                        *p[:, None],
                        "o",
                        ms=23 + 5 * (p @ eye),
                        color=hue[i],
                        mec=INK,
                        zorder=6 + p @ eye,
                    )[0]
                )
                return
            arts.append(
                ax.plot(*np.array([top, [top[0], top[1], z]]).T, color=INK, lw=0.9, zorder=3)[0]
            )
            a = start[node] + speed[node] * TAU * k / total
            u = np.array([math.cos(a), math.sin(a), 0]) * length[n]
            s = np.linspace(-1, 1, 21)[:, None]
            bar = np.array([top[0], top[1], z]) + s * u + np.array([0, 0, -0.06]) * s**2
            arts.append(
                ax.plot(
                    *bar.T,
                    color=(RUST, BLUE, GREEN)[n],
                    lw=4 - 0.8 * n,
                    solid_capstyle="round",
                    zorder=4,
                )[0]
            )
            hang((*node, 0), bar[0], level[n + 1])
            hang((*node, 1), bar[-1], level[n + 1])

        hang((), np.array([0, 0, 1.05]), level[0])
        return []

    return FuncAnimation(fig, update, frames=total, blit=False)


def _dendrogram(ax, tree, order, d):
    """Дерево над тепловою картою, листки — в заданому порядку."""
    place = {g: k for k, g in enumerate(order)}

    def draw(t):
        if isinstance(t, int):
            return place[t], 0.0, [t]
        (xa, ha, a), (xb, hb, b) = draw(t[0]), draw(t[1])
        h = d[np.ix_(a, b)].mean()
        ax.plot([xa, xa, xb, xb], [ha, h, h, hb], color=INK, lw=1.1)
        return (xa + xb) / 2, h, a + b

    draw(tree)
    ax.set_xlim(-0.5, len(order) - 0.5)
    ax.set_axis_off()


@figure(
    f"{NODE}-ordering",
    node=NODE,
    caption="До задачі 3: активність 28 генів протягом двох діб (стовпець — ген, час іде вниз). Дерево кластерів однакове. Ліворуч у кожному вузлі гілки розставлено навмання, праворуч — найкраще з 2²⁷ розставлень. Хвиля добового ритму була в даних увесь час; її ховав порядок.",
)
def ordering(rng):
    rng = np.random.default_rng(11)
    x, _ = S.clock_genes(rng)
    d = np.linalg.norm(x[:, None] - x[None], axis=2)
    tree = S.average_linkage(d)
    fig, axes = plt.subplots(
        2, 2, figsize=(10.4, 5.6), layout="constrained", gridspec_kw={"height_ratios": [1, 2.6]}
    )
    for k, order in enumerate((S.random_flips(tree, rng), S.best_order(tree, d))):
        _dendrogram(axes[0, k], tree, order, d)
        axes[1, k].imshow(x[order].T, aspect="auto", cmap="RdBu_r", vmin=-1.6, vmax=1.6)
        axes[1, k].set(
            xticks=[],
            yticks=[0, 24, 47],
            yticklabels=["0", "24", "48"],
            ylabel="години" if k == 0 else "",
        )
        axes[0, k].set_title(("навмання", "найкоротший шлях")[k])
    return fig


@figure(
    f"{NODE}-windmills",
    node=NODE,
    caption="До задачі 4: усі сім «вітряків» площі 37 — квадрат і чотири однакові крила. Синя стрілка повертає крила (y ↔ z), іржава лишає контур і міняє центральний квадрат. Почали з вітряка, у якого немає іржавої пари, — закінчили там, де немає синьої: крила самі квадратні, 37 = 1² + 6².",
)
def windmills(rng):
    path = S.two_squares_path(37)
    fig, axes = plt.subplots(1, len(path), figsize=(12.6, 2.7), layout="constrained")
    for k, (ax, (x, y, z)) in enumerate(zip(axes, path, strict=True)):
        c = x / 2
        arm = np.array([[0, x], [y, x], [y, x + z], [0, x + z]]) - c
        for q in range(4):
            r = np.array(
                [
                    [math.cos(q * np.pi / 2), -math.sin(q * np.pi / 2)],
                    [math.sin(q * np.pi / 2), math.cos(q * np.pi / 2)],
                ]
            )
            ax.fill(*(arm @ r).T, fc=(GOLD, "#d9bd72")[q % 2], ec=INK, lw=1.2)
        ax.fill([-c, c, c, -c], [-c, -c, c, c], fc=BLUE, ec=INK, lw=1.2)
        lim = 9.8
        ax.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal", title=f"({x}, {y}, {z})")
        ax.set_axis_off()
        if k + 1 < len(path):
            ax.annotate(
                "",
                (1.12, -0.03),
                (0.88, -0.03),
                xycoords="axes fraction",
                arrowprops={"arrowstyle": "-|>", "color": (BLUE, RUST)[k % 2], "lw": 2.6},
                annotation_clip=False,
            )
    return fig
