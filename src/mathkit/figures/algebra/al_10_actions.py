"""Гл. 10 §3 Вінберга (с. 451–458) — дії груп: орбіти групи куба на сфері, спряжені рухи,
розфарбування куба; цикли бозонів, ізомери C₆₀, еквіваріантні шари, дефекти рідкого кристала."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection

from mathkit.core import group_actions as K
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.10.03"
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
    f"{NODE}-orbits",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Орбіта точки під дією 24 поворотів куба. Загальна точка має 24 образи. Рухаємо її до середини ребра — образи зливаються по два, лишається 12; до вершини — по три, 8; до центра грані — по чотири, 6. Скільки поворотів залишають точку на місці, у стільки разів коротша орбіта.",
)
def orbits(rng):
    fig, ax = _space(zoom=1.1)
    group = K.cube_group()
    edge, corner, face = np.array([0, 1, 1.0]), np.ones(3), np.array([0, 0, 1.0])
    generic = np.array([0.25, 0.6, 1.0])
    stops = [
        p / np.linalg.norm(p) for p in (generic, edge, generic, corner, generic, face, generic)
    ]
    track = []
    for a, b in itertools.pairwise(stops):
        for s in np.linspace(0, 1, 12, endpoint=False):
            s = s * s * (3 - 2 * s)
            p = (1 - s) * a + s * b
            track.append(p / np.linalg.norm(p))
        track += [b] * 8
    u, v = np.meshgrid(np.linspace(0, TAU, 49), np.linspace(0, np.pi, 25))
    ball = np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)
    corners = [np.array(p) / 3**0.5 for p in itertools.product((-1, 1), repeat=3)]
    ribs = [(a, b) for a, b in itertools.combinations(corners, 2) if np.linalg.norm(a - b) < 1.2]
    arts = []

    def update(k):
        while arts:
            arts.pop().remove()
        az = 20 + 360 * k / len(track)
        eye = _eye(22, az)
        ax.view_init(22, az)
        arts.append(
            ax.plot_surface(*ball, color="#e6ebf0", alpha=0.45, lw=0, shade=False, zorder=2)
        )
        for a, b in ribs:
            t = np.linspace(0, 1, 15)[:, None]
            arc = (1 - t) * a + t * b
            arc /= np.linalg.norm(arc, axis=1)[:, None]
            near = arc @ eye > 0
            for mask, z, alpha in ((~near, 1, 0.3), (near, 3, 1)):
                arts.append(
                    ax.plot(
                        *np.where(mask[:, None], arc, np.nan).T,
                        color=GREY,
                        lw=1.4,
                        alpha=alpha,
                        zorder=z,
                    )[0]
                )
        pts = group @ track[k]
        near = pts @ eye > 0
        size = len({tuple(np.round(p, 5)) for p in pts})
        tint = {24: BLUE, 12: GREEN, 8: PURPLE, 6: RUST}.get(size, BLUE)
        for mask, z, alpha in ((~near, 1, 0.25), (near, 5, 1)):
            arts.append(
                ax.plot(*pts[mask].T, "o", ms=10, color=tint, mec=INK, alpha=alpha, zorder=z)[0]
            )
        arts.append(fig.text(0.05, 0.92, f"точок: {size}", fontsize=16, color=tint))
        return []

    return FuncAnimation(fig, update, frames=len(track), blit=False)


@figure(
    f"{NODE}-conjugate",
    node=NODE,
    caption="Спряження — той самий рух, побачений з іншого місця. Поворот g на 70° навколо точки o переводить синій прапорець у блідий. Рух h переносить усю картинку праворуч. Там спряжений елемент hgh⁻¹ робить те саме: поворот на той самий кут, але навколо точки ho.",
)
def conjugate(rng):
    fig, ax = plt.subplots(figsize=(9.6, 3.9), layout="constrained")
    flag = np.array([[0, 0], [0, 1.2], [0.75, 0.95], [0, 0.65]]) + np.array([0.9, 0.2])

    def turn(p, a, c=(0, 0)):
        m = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        return (np.asarray(p) - c) @ m.T + c

    g = math.radians(70)

    def h(p):
        return turn(p, math.radians(-50)) + np.array([5.2, 1.0])

    for place, centre in ((lambda p: np.asarray(p, float), "$o$"), (h, "$ho$")):
        for a, alpha in ((0.0, 0.9), (g, 0.35)):
            ax.fill(*place(turn(flag, a)).T, color=BLUE, alpha=alpha, lw=0)
            line = np.array([[0.0, 0.0], flag[0]])
            ax.plot(*place(turn(line, a)).T, color=GREY, lw=1.2, zorder=0)
        arc = np.array([turn([0.55, 0.12], s) for s in np.linspace(0, g, 30)])
        ax.plot(*place(arc).T, color=RUST, lw=2)
        ax.annotate(
            "",
            place(arc[-1]),
            place(arc[-4]),
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2},
        )
        o = place(np.zeros((1, 2)))[0]
        ax.plot(*o, "o", color=INK, ms=7, zorder=4)
        ax.text(o[0] - 0.12, o[1] - 0.38, centre, fontsize=15, ha="center")
    ax.annotate(
        "",
        (4.5, 2.1),
        (2.1, 2.1),
        arrowprops={
            "arrowstyle": "-|>",
            "color": INK,
            "lw": 1.6,
            "connectionstyle": "arc3,rad=-0.25",
        },
    )
    ax.text(3.3, 2.62, "$h$", fontsize=16, ha="center")
    ax.text(0.95, -0.35, "$g$", fontsize=15, color=RUST)
    ax.text(6.25, -0.55, "$hgh^{-1}$", fontsize=15, color=RUST)
    ax.set(xlim=(-1.4, 7.9), ylim=(-0.9, 3.0), aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-cubes",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Усі суттєво різні куби з гранями двох кольорів: їх 10, хоча розфарбувань 64. З трьома кольорами — 57 із 729. Лема Бернсайда дає ці числа без жодного малюнка: середня кількість розфарбувань, які поворот не змінює.",
)
def cubes(rng):
    perms = K.as_permutations(K.cube_group(), K.CUBE_FACES)
    seen, chosen = set(), []
    for c in sorted(itertools.product((0, 1), repeat=6), key=sum):
        if c not in seen:
            chosen.append(c)
            seen |= {tuple(c[p[i]] for i in range(6)) for p in perms}
    fig = plt.figure(figsize=(10.0, 4.4))
    groups = []
    square = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]])
    quads = []
    for f in K.CUBE_FACES:
        axis = int(np.argmax(np.abs(f)))
        q = np.zeros((4, 3))
        q[:, [k for k in range(3) if k != axis]] = square
        quads.append(q + f)
    for n, _ in enumerate(chosen):
        ax = fig.add_axes(
            (0.2 * (n % 5) - 0.02, 0.5 - 0.5 * (n // 5) - 0.02, 0.24, 0.54),
            projection="3d",
            computed_zorder=False,
        )
        ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), zlim=(-1.3, 1.3))
        ax.set_box_aspect((1, 1, 1), zoom=1.05)
        ax.set_axis_off()
        groups.append((ax, ax.add_collection3d(Poly3DCollection(quads, lw=1.6, edgecolor=INK))))

    def update(k):
        t = 360 * k / 90
        tilt = 28 * math.sin(math.radians(t))
        for (ax, solid), c in zip(groups, chosen, strict=True):
            solid.set_facecolor([(BLUE, GOLD)[x] for x in c])
            ax.view_init(tilt, t)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-bosons",
    node=NODE,
    caption="До задачі 1: 300 однакових бозонів у пастці при трьох температурах. Кожне кільце — цикл підстановки, яка входить у суму за станами: скільки частинок у циклі, стільки точок. У теплі майже всі цикли — одиниці, частинки поводяться як різні. Нижче від критичної температури з'являються цикли, що охоплюють помітну частку всього газу: це і є конденсат Бозе — Ейнштейна.",
)
def bosons(rng):
    n = 300
    tc = (n / 1.202) ** (1 / 3)
    rng = np.random.default_rng(7)
    fig, axes = plt.subplots(1, 3, figsize=(11.4, 4.2), layout="constrained")
    for ax, ratio in zip(axes, (1.6, 1.0, 0.5), strict=True):
        cycles = K.sample_cycles(rng, n, 1 / (ratio * tc))
        placed = []
        for k in cycles:
            r = max(k * 0.31 / TAU, 0.12)
            for trial in range(6000):
                spread = 0.12 * math.sqrt(trial) + 0.02
                a = trial * 2.399963
                c = np.array([spread * math.cos(a), spread * math.sin(a)])
                if all(
                    np.linalg.norm(c - q) > r + s + 0.13 or np.linalg.norm(c - q) < s - r - 0.13
                    for q, s in placed
                ):
                    break
            placed.append((c, r))
            t = np.linspace(0, TAU, k, endpoint=False) + rng.uniform(0, TAU)
            ring = np.linspace(0, TAU, 100)
            tint = RUST if k >= 20 else GOLD if k >= 4 else BLUE
            if k > 1:
                ax.plot(
                    c[0] + r * np.cos(ring), c[1] + r * np.sin(ring), color=tint, lw=1.4, zorder=1
                )
                ax.plot(
                    c[0] + r * np.cos(t), c[1] + r * np.sin(t), "o", ms=2.8, color=tint, zorder=2
                )
            else:
                ax.plot(*c, "o", ms=2.8, color=tint, zorder=2)
        ax.set(xlim=(-6.2, 6.2), ylim=(-6.2, 6.2), aspect="equal")
        ax.set_title(f"$T={ratio:g}\\,T_c$".replace(".", "{,}"))
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-fullerene",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 2: молекула C₆₀ з одним замісником (великий чорний). Усі шістдесят місць для першого однакові. Для другого — ні: атоми одного кольору дають ту саму сполуку. Кольорів двадцять три, стільки й ізомерів C₆₀X₂.",
)
def fullerene(rng):
    v, edges = K.fullerene()
    turns = K.icosahedral_group()
    perms = K.as_permutations(turns, v) + K.as_permutations(-turns, v)
    classes = K.pair_classes(perms)
    label = {}
    order = sorted(classes, key=lambda c: min(np.linalg.norm(v[min(p)] - v[max(p)]) for p in c))
    for k, c in enumerate(order):
        for pair in c:
            if 0 in pair:
                label[max(pair)] = k
    v = v / np.linalg.norm(v[0])
    wheel = plt.matplotlib.colormaps["turbo"](np.linspace(0.05, 0.93, len(classes)))
    wheel = np.array([wheel[(7 * k) % len(classes)] for k in range(len(classes))])
    fig, ax = _space(zoom=1.12)
    arts = []
    start = math.degrees(math.atan2(v[0][1], v[0][0]))

    def update(k):
        while arts:
            arts.pop().remove()
        az = start + 40 + 3 * k
        el = 14
        eye = _eye(el, az)
        ax.view_init(el, az)
        depth = v @ eye
        for near, z in ((False, 1), (True, 4)):
            lines = [(v[a], v[b]) for a, b in edges if (depth[a] + depth[b] > 0) == near]
            arts.append(
                ax.add_collection3d(
                    Line3DCollection(
                        lines, colors=INK if near else GREY, lw=1.6 if near else 0.9, zorder=z
                    )
                )
            )
            for i in np.nonzero((depth > 0) == near)[0]:
                first = i == 0
                arts.append(
                    ax.plot(
                        *v[i][:, None],
                        "o",
                        ms=(17 if first else 11) * (1 if near else 0.7),
                        color=INK if first else wheel[label[i]],
                        mec=INK,
                        alpha=1 if near else 0.35,
                        zorder=z + 1,
                    )[0]
                )
        return []

    return FuncAnimation(fig, update, frames=120, blit=False)


@figure(
    f"{NODE}-layers",
    node=NODE,
    caption="До задачі 3: які ваги мусять бути однаковими, щоб лінійний шар поважав симетрію. Однаковий колір — одна вага. Зсуви сигналу з 12 відліків: згортка, 12 ваг замість 144. Перестановки 12 точок: дві ваги. Перестановки вершин графа на 4 вершинах, шар на парах: 15 ваг замість 256. Повороти й відбиття картинки 4 × 4: 36.",
)
def layers(rng):
    items = [
        ("зсуви", K.tie_weights(K.shifts(12))),
        ("перестановки точок", 1 - np.eye(12, dtype=int)),
        ("вершини графа", K.tie_weights(K.on_pairs(4))),
        ("симетрії квадрата", K.tie_weights(K.grid_symmetries(4))),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(12.0, 3.4), layout="constrained")
    for ax, (title, w) in zip(axes, items, strict=True):
        count = w.max() + 1
        tints = plt.matplotlib.colormaps["turbo"](np.linspace(0.08, 0.92, count))
        tints = (
            tints[np.random.default_rng(3).permutation(count)]
            if count > 2
            else plt.matplotlib.colors.to_rgba_array([RUST, "#cfdbe8"])
        )
        ax.imshow(tints[w])
        n = len(w)
        ax.set_xticks(np.arange(n + 1) - 0.5, [])
        ax.set_yticks(np.arange(n + 1) - 0.5, [])
        ax.grid(color=PAPER, lw=0.8)
        ax.tick_params(length=0)
        ax.set_title(f"{title}: {count}")
        for s in ax.spines.values():
            s.set_visible(False)
    return fig


@figure(
    f"{NODE}-defects",
    node=NODE,
    caption="До задачі 4: паличкові молекули рідкого кристала навколо дефекту. Паличка не має ні голови, ні хвоста, тож за один обхід вона може повернутися лише на пів оберта (два перші малюнки) — і поле лишається неперервним. Зі стрілками так не вийде: у них голова зустріла б хвіст. Праворуч — дефект, дозволений і стрілкам.",
)
def defects(rng):
    fig, axes = plt.subplots(1, 3, figsize=(11.0, 3.8), layout="constrained")
    for ax, m, title in zip(
        axes, (0.5, -0.5, 1.0), (r"$+\frac{1}{2}$", r"$-\frac{1}{2}$", "$+1$"), strict=True
    ):
        pts = [
            (r * math.cos(a), r * math.sin(a), a)
            for r in np.arange(0.35, 1.9, 0.26)
            for a in np.linspace(0, TAU, round(TAU * r / 0.27), endpoint=False)
        ]
        for x, y, a in pts:
            t = m * a + (np.pi / 2 if m == 1 else 0)
            d = 0.105 * np.array([math.cos(t), math.sin(t)])
            hue = plt.matplotlib.colormaps["twilight_shifted"]((t % np.pi) / np.pi * 0.9 + 0.05)
            ax.plot(
                [x - d[0], x + d[0]],
                [y - d[1], y + d[1]],
                color=hue,
                lw=4.2,
                solid_capstyle="round",
            )
        ax.plot(0, 0, "o", ms=9, color=RUST)
        ax.set(xlim=(-2.0, 2.0), ylim=(-2.0, 2.0), aspect="equal", title=title)
        ax.set_axis_off()
    return fig
