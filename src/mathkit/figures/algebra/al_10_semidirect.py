"""Гл. 10 §1 Вінберга (с. 441–448) — прямі й напівпрямі добутки: дві призми, орнаменти, ноти на торі,
рух робота, симетрії нейромережі, група порядку 21."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import semidirect as S
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.10.01"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi
ARROW = {"arrowstyle": "-|>", "lw": 1.6, "shrinkA": 0, "shrinkB": 0}


def _arrow3(ax, a, b, colour, zorder, gap=0.13):
    d = b - a
    ax.quiver(
        *(a + gap * d),
        *((1 - 2 * gap) * d),
        color=colour,
        lw=2.2,
        arrow_length_ratio=0.24,
        zorder=zorder,
    )


@figure(
    f"{NODE}-prisms",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Дві групи порядку 12 як графи Келі. Сині стрілки — множення на a (порядок 6), іржаві відрізки — на b (порядок 2). Ліворуч прямий добуток: на обох поверхах стрілки йдуть в один бік. Праворуч напівпрямий, група діедра: b розвертає напрямок, bab⁻¹ = a⁻¹. Вершини й відрізки ті самі, різниця лише в напрямку нагорі.",
)
def prisms(rng):
    fig = plt.figure(figsize=(9.6, 4.4))
    axes = []
    for i, name in enumerate((r"$\langle a\rangle_6\times\langle b\rangle_2$", r"$D_6$")):
        ax = fig.add_axes(
            (0.5 * i - 0.06, -0.12, 0.62, 1.16), projection="3d", computed_zorder=False
        )
        _, op = S.cyclic_semidirect(6, 2, (1, 5)[i])
        pts = {}
        for n, h in itertools.product(range(6), range(2)):
            # на верхньому поверсі елемент aⁿb стоїть над aⁿ
            pts[n, h] = np.array([math.cos(TAU * n / 6), math.sin(TAU * n / 6), 1.2 * h - 0.6])
        for x, p in pts.items():
            _arrow3(ax, p, pts[op(x, (1, 0))], BLUE, 3)
            if x[1] == 0:
                ax.plot(*np.stack([p, pts[op(x, (0, 1))]]).T, color=RUST, lw=2, zorder=2)
            ax.plot(*p[:, None], "o", color=INK, ms=6, zorder=5)
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-1.1, 1.1))
        ax.set_box_aspect((1, 1, 1), zoom=1.15)
        ax.set_axis_off()
        fig.text(0.25 + 0.5 * i, 0.9, name, ha="center", fontsize=16)
        axes.append(ax)

    def update(k):
        for ax in axes:
            ax.view_init(28, 4 * k)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-wallpaper",
    node=NODE,
    caption="До задачі 1: два орнаменти з однаковою ґраткою зсувів. Ліворуч (pm) іржаві мотиви — дзеркальні відбиття синіх, пунктир — дзеркало. Праворуч (pg) вони ще й зсунуті на пів кроку: ковзне відбиття. Група ліворуч — напівпрямий добуток зсувів і відбиття. Праворуч відбиття немає зовсім, лише ковзні, і доповнення до зсувів не існує.",
)
def wallpaper(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 4.4), layout="constrained")
    for ax, kind in zip(axes, ("pm", "pg"), strict=True):
        for shape, parity in S.wallpaper(kind, S.strip_motif(), 5, 4):
            ax.fill(*(shape - 0.5).T, color=(BLUE, RUST)[parity], alpha=0.85, lw=0)
        for y in range(4):
            ax.axhline(y - 0.5, color=GREY, lw=1.2, ls=(0, (5, 4)) if kind == "pm" else (0, (1, 3)))
        base = np.array([0.5, 0.5])
        shift = (0.0, 0.5)[kind == "pg"]
        if shift:
            ax.annotate(
                "", np.add(base, (shift, 0)), base, arrowprops=ARROW | {"color": INK, "lw": 2.2}
            )
        ax.annotate(
            "",
            np.add(base, (shift, -0.32)),
            np.add(base, (shift, 0 if shift else 0.3)),
            arrowprops=ARROW | {"color": INK, "lw": 2.2},
        )
        ax.set(aspect="equal", xlim=(-0.2, 3.9), ylim=(-0.45, 3.05), title=kind)
        ax.set_axis_off()
    return fig


def _torus(u, v, big=2.1, small=0.95):
    return np.array(
        [
            (big + small * np.cos(v)) * np.cos(u),
            (big + small * np.cos(v)) * np.sin(u),
            small * np.sin(v),
        ]
    )


@figure(
    f"{NODE}-torus",
    node=NODE,
    kind="webp",
    fps=14,
    caption="До задачі 2: дванадцять нот на торі. Група ℤ₁₂ розкладається в прямий добуток ℤ₃ × ℤ₄, тому ноти мають дві циклічні координати: навколо осі йдуть малі терції (золоті лінії, 4 кроки), навколо трубки — великі терції (зелені, 3 кроки). Трикутники — тризвуки до мажор (синій) і ля мінор (іржавий): сусіди зі спільною стороною.",
)
def torus(rng):
    fig = plt.figure(figsize=(6.8, 5.2))
    ax = fig.add_axes((-0.18, -0.22, 1.36, 1.44), projection="3d", computed_zorder=False)
    u, v = np.meshgrid(np.linspace(0, TAU, 73), np.linspace(0, TAU, 37))
    ax.plot_surface(*_torus(u, v), color="#dfe5e8", alpha=0.35, lw=0, zorder=1)
    # крок +3 міняє координату mod 4, крок +4 — координату mod 3
    place = {}
    for i, j in itertools.product(range(4), range(3)):
        place[(3 * i + 4 * j) % 12] = (i, j)
    s = np.linspace(0, TAU, 100)
    for j in range(3):
        ax.plot(*_torus(s, 0 * s + TAU * j / 3), color=GOLD, lw=1.6, zorder=2)
    for i in range(4):
        ax.plot(*_torus(0 * s + TAU * i / 4, s), color=GREEN, lw=1.6, zorder=2)

    def cell(corners, colour):
        a, b = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 1, 9))
        c = np.array(corners, float)
        p = c[0] + (a * (1 - b))[..., None] * (c[1] - c[0]) + b[..., None] * (c[2] - c[0])
        ax.plot_surface(
            *_torus(TAU * p[..., 0] / 4, TAU * p[..., 1] / 3),
            color=colour,
            alpha=0.75,
            lw=0,
            zorder=3,
        )

    # C = 0, E = 4, G = 7: E − C = +4 (j + 1), G − E = +3 (i + 1); A = 9 = C − 3
    cell([(0, 0), (0, 1), (1, 1)], BLUE)
    cell([(-1, 0), (0, 0), (0, 1)], RUST)
    labels = []
    for x, (i, j) in place.items():
        p = _torus(TAU * i / 4, TAU * j / 3)
        q = _torus(TAU * i / 4, TAU * j / 3, small=1.32)
        ax.plot(*p[:, None], "o", color=INK, ms=6, zorder=6)
        labels.append(
            (
                q,
                ax.text(
                    *q,
                    S.NOTES[x].replace("♯", "#"),
                    fontsize=13,
                    ha="center",
                    va="center",
                    zorder=8,
                ),
            )
        )
    ax.set(xlim=(-3, 3), ylim=(-3, 3), zlim=(-1.6, 1.6))
    ax.set_box_aspect((1, 1, 0.53), zoom=1.08)
    ax.set_axis_off()

    def update(k):
        az, el = np.radians(4 * k), np.radians(42)
        ax.view_init(42, 4 * k)
        view = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
        for q, text in labels:
            text.set_alpha(1.0 if q @ view > -0.4 else 0.25)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-fifths",
    node=NODE,
    caption="До задачі 2: автоморфізм x → 7x групи ℤ₁₂ переставляє ноти хроматичної гами (ліворуч) у квінтове коло (праворуч). Мажорна гама — іржаві точки — ліворуч розкидана, а праворуч суцільна дуга з семи нот. Тому близькі тональності відрізняються лише одним знаком.",
)
def fifths(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.3), layout="constrained")
    scale = {0, 2, 4, 5, 7, 9, 11}
    for ax, k, name in zip(axes, (1, 7), ("півтони", "квінти"), strict=True):
        s = np.linspace(0, TAU, 200)
        ax.plot(np.cos(s), np.sin(s), color=GREY, lw=1.2)
        for pos in range(12):
            note = k * pos % 12
            a = np.pi / 2 - TAU * pos / 12
            ax.plot(math.cos(a), math.sin(a), "o", ms=15, color=RUST if note in scale else BLUE)
            ax.text(
                1.24 * math.cos(a),
                1.24 * math.sin(a),
                S.NOTES[note].replace("♯", "#"),
                ha="center",
                va="center",
                fontsize=13,
            )
        ax.text(0, 0, name, ha="center", va="center", fontsize=14)
        ax.set(aspect="equal", xlim=(-1.45, 1.45), ylim=(-1.4, 1.4))
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-banana",
    node=NODE,
    caption="До задачі 3. Ліворуч: «проїхати й повернути» та «повернути й проїхати» — різні рухи, бо поворот діє на наступний зсув. Праворуч: 400 роботів їдуть «прямо», у кожного випадкова похибка курсу на кожному кроці. Кінцеві точки лягають бананом: поперечний розкид набагато більший за поздовжній.",
)
def banana(rng):
    fig, (ax, bx) = plt.subplots(
        1, 2, figsize=(10.2, 4.2), layout="constrained", width_ratios=(1, 1.5)
    )
    turn = np.radians(60)
    for path, colour in (
        ([[0, 0], [2, 0]], BLUE),
        ([[0, 0], [2 * math.cos(turn), 2 * math.sin(turn)]], RUST),
    ):
        a, b = np.array(path, float)
        ax.annotate("", b, a, arrowprops=ARROW | {"color": colour, "lw": 2.6})
        nose = b + 0.55 * np.array([math.cos(turn), math.sin(turn)])
        ax.plot(*b, "o", color=colour, ms=13, zorder=4)
        ax.annotate("", nose, b, arrowprops=ARROW | {"color": INK, "lw": 2}, zorder=5)
    arc = np.linspace(0, turn, 30)
    ax.plot(0.5 * np.cos(arc), 0.5 * np.sin(arc), color=RUST, lw=1.4)
    ax.plot(2 + 0.4 * np.cos(arc), 0.4 * np.sin(arc), color=BLUE, lw=1.4)
    ax.plot([2, 2.6], [0, 0], color=GREY, lw=1, ls=(0, (4, 3)))
    ax.plot([0, 0.8], [0, 0], color=GREY, lw=1, ls=(0, (4, 3)), zorder=0)
    ax.plot(0, 0, "o", color=INK, ms=8)
    ax.set(aspect="equal", xlim=(-0.4, 3), ylim=(-0.5, 2.6))
    ax.set_axis_off()
    n = 60
    paths = S.drive(rng.normal(size=(400, n)) * 0.055, np.full((400, n), 1 / n))
    for p in paths[:40]:
        bx.plot(*p.T, color=GREY, lw=0.6)
    bx.plot(*paths[:, -1].T, "o", color=RUST, ms=3.5, alpha=0.8)
    bx.plot(0, 0, "o", color=INK, ms=8)
    bx.plot([0, 1], [0, 0], color=INK, lw=1.2, ls=(0, (5, 4)))
    bx.set(aspect="equal", xlim=(-0.05, 1.1), ylim=(-0.75, 0.75))
    bx.set_axis_off()
    return fig


@figure(
    f"{NODE}-network",
    node=NODE,
    caption="До задачі 4: похибка мережі на площині, проведеній через три однаково добрі набори ваг. Точки B і C отримано з A перестановкою нейронів і зміною знаків — функція та сама. Середина між ними (праворуч) не наближає нічого: усереднювати ваги двох мереж можна лише після того, як їхні нейрони зіставлено.",
)
def network(rng):
    x = np.linspace(-2, 2, 81)
    y = np.sin(3 * x)
    a = S.train_net(x, y, 5)
    b = S.act_weights([1, 2, 3, 4, 0], [1, -1, 1, 1, -1], a)
    c = S.act_weights([3, 0, 4, 1, 2], [-1, 1, 1, -1, 1], a)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.0, 4.3), layout="constrained")
    flat = [np.concatenate(t) for t in (a, b, c)]
    e1 = flat[1] - flat[0]
    size = np.linalg.norm(e1)
    e1 = e1 / size
    rest = flat[2] - flat[0]
    e2 = rest - (rest @ e1) * e1
    e2 = e2 / np.linalg.norm(e2)
    pts = np.array([[(f - flat[0]) @ e1, (f - flat[0]) @ e2] for f in flat]) / size
    g = np.meshgrid(
        np.linspace(-0.45, 1.45, 110), np.linspace(-0.4, max(1.0, pts[2, 1]) + 0.4, 110)
    )
    z = np.empty_like(g[0])
    for i in np.ndindex(z.shape):
        t = flat[0] + size * (g[0][i] * e1 + g[1][i] * e2)
        z[i] = S.loss((t[:5], t[5:10], t[10:]), x, y)
    cmap = plt.matplotlib.colors.LinearSegmentedColormap.from_list(
        "n", [BLUE, "#cfd9e2", PAPER, GOLD, RUST]
    )
    ax.contourf(*g, np.log10(z), levels=16, cmap=cmap)
    for p, name in zip(pts, "ABC", strict=True):
        ax.plot(*p, "o", color=INK, ms=8)
        ax.text(p[0] + 0.05, p[1] + 0.05, name, fontsize=15)
    ax.set(aspect="equal")
    ax.set_axis_off()
    bx.plot(x, y, color=GREY, lw=6, alpha=0.6)
    bx.plot(x, S.net(a, x), color=BLUE, lw=2)
    bx.plot(x, S.net(b, x), color=INK, lw=2, ls=(0, (1, 2.5)))
    bx.plot(x, S.net(S.blend([0.5, 0.5], [a, b]), x), color=RUST, lw=2)
    bx.text(-1.95, 1.25, "A і B", color=BLUE, fontsize=13)
    bx.text(0.5, 1.25, "середина", color=RUST, fontsize=13)
    bx.set(xlabel="$x$", ylim=(-1.6, 1.6))
    return fig


@figure(
    f"{NODE}-fano",
    node=NODE,
    caption="До задачі 5. Ліворуч: сім точок кола — ℤ₇, трикутник {1, 2, 4} і його зсуви; будь-які два мають рівно одну спільну вершину (площина Фано). Множення на 2 переставляє вершини синього трикутника по колу. Праворуч: граф групи порядку 21 — сім таких трикутників, з'єднаних трьома семикутниками, у яких крок дорівнює 1, 2 та 4.",
)
def fano(rng):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.8, 4.7), layout="constrained")
    at = [np.array([math.sin(TAU * k / 7), math.cos(TAU * k / 7)]) for k in range(7)]
    for i in range(1, 7):
        tri = np.array([at[(q + i) % 7] for q in (1, 2, 4, 1)])
        ax.plot(*tri.T, color=GREY, lw=1)
    tri = np.array([at[q] for q in (1, 2, 4)])
    ax.fill(*tri.T, color=BLUE, alpha=0.2, lw=0)
    for p, q in ((1, 2), (2, 4), (4, 1)):
        a, b = at[p], at[q]
        ax.annotate(
            "",
            b - 0.12 * (b - a) / np.linalg.norm(b - a),
            a,
            arrowprops=ARROW | {"color": BLUE, "lw": 2.4},
        )
    for k, p in enumerate(at):
        ax.plot(*p, "o", color=INK, ms=9, zorder=4)
        ax.text(*(1.17 * p), str(k), ha="center", va="center", fontsize=14)
    elements, op = S.cyclic_semidirect(7, 3, 2)
    place = {(i, j): (1.0 + 0.62 * j) * at[i] for i, j in elements}
    colours = (GREEN, GOLD, PURPLE)
    for g in elements:
        a, b = place[g], place[op(g, (1, 0))]
        bx.annotate(
            "",
            b - 0.1 * (b - a) / np.linalg.norm(b - a),
            a,
            arrowprops=ARROW | {"color": colours[g[1]], "lw": 1.3},
        )
        c = place[op(g, (0, 1))]
        bend = 0.28 if g[1] == 2 else 0
        bx.annotate(
            "",
            c,
            a,
            arrowprops=ARROW
            | {"arrowstyle": "-", "color": RUST, "lw": 1.6, "connectionstyle": f"arc3,rad={bend}"},
        )
    for p in place.values():
        bx.plot(*p, "o", color=INK, ms=6, zorder=4)
    for q in (ax, bx):
        q.set_aspect("equal")
        q.set_axis_off()
    ax.set(xlim=(-1.35, 1.35), ylim=(-1.3, 1.35))
    bx.set(xlim=(-2.4, 2.4), ylim=(-2.3, 2.4))
    return fig
