"""Т. 2, гл. VI §8 Шварца (с. 245–324) — форми й топологія: петля навколо осі, індекси областей,
повідець Руше, їжак, скірміон; число Черна, вихори, корені, торичний код."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import hsv_to_rgb
from matplotlib.patches import Circle, Rectangle
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection
from scipy import ndimage

from mathkit.core import cycle_index as C
from mathkit.core.manifold_orientation import torus
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.06.08"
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
    f"{NODE}-sweep",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Простір без осі (сірий стрижень). Мала синя петля деформується у велику іржаву, не торкаючись осі. Сліди петлі замітають поверхню, край якої — друга петля мінус перша. Інтеграл замкненої форми по всій поверхні краю — нуль, отже, по обох петлях він однаковий. Стягнути петлю в точку вісь не дає.",
)
def sweep(rng):
    fig, ax = _space(zoom=1.25)
    t = np.linspace(0, TAU, 73)
    small = np.stack([0.32 * np.cos(t), 0.32 * np.sin(t), np.full_like(t, -0.55)], axis=1)
    r = 0.82 + 0.13 * np.cos(3 * t)
    big = np.stack([r * np.cos(t), r * np.sin(t), 0.5 + 0.17 * np.sin(2 * t)], axis=1)
    arts = []
    total = 120

    def at(s):
        s = s * s * (3 - 2 * s)
        bend = 0.16 * math.sin(math.pi * s)
        return (1 - s) * small + s * big + bend * np.stack([np.cos(t), np.sin(t), 0 * t], axis=1)

    def update(k):
        while arts:
            arts.pop().remove()
        az = 20 + 3 * k
        ax.view_init(18, az)
        eye = _eye(18, az)
        s = 0.5 - 0.5 * math.cos(TAU * k / total)
        rows = np.array([at(u) for u in np.linspace(0, s, 14)])
        quads = np.stack(
            [rows[:-1, :-1], rows[1:, :-1], rows[1:, 1:], rows[:-1, 1:]], axis=2
        ).reshape(-1, 4, 3)
        depth = quads.mean(axis=1)[:, :2] @ eye[:2]
        for mask, z in ((depth < 0, 1), (depth >= 0, 6)):
            if mask.any() and s > 0.01:
                arts.append(
                    ax.add_collection3d(
                        Poly3DCollection(
                            quads[mask],
                            facecolor="#d9c48f",
                            edgecolor="#c2a85f",
                            lw=0.2,
                            alpha=0.55,
                            zorder=z,
                        )
                    )
                )
        for line, c, w in ((small, BLUE, 3.4), (rows[-1], RUST, 3.8)):
            near = line[:, :2] @ eye[:2] >= 0
            for mask, z in ((~near, 2), (near, 7)):
                arts.append(
                    ax.plot(*np.where(mask[:, None], line, np.nan).T, color=c, lw=w, zorder=z)[0]
                )
        arts.append(
            ax.plot(
                [0, 0], [0, 0], [-1, 1], color="#777777", lw=6, solid_capstyle="round", zorder=4
            )[0]
        )
        return []

    return FuncAnimation(fig, update, frames=total, blit=False)


@figure(
    f"{NODE}-index",
    node=NODE,
    caption="Індекс кривої в кожній області: скільки разів вона обходить тамтешню точку. Іти від точки a вздовж прямої до нескінченності й рахувати перетини: якщо крива йде справа наліво — додати одиницю, зліва направо — відняти. Перетин змінює індекс рівно на одиницю, тому досить одного променя.",
)
def index(rng):
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 5.8), layout="constrained")
    tint = {
        -2: "#5b3b78",
        -1: "#c9b5dc",
        0: PAPER,
        1: "#d5e2ee",
        2: "#93b4d2",
        3: "#4d80b0",
        4: "#27527c",
    }
    t = np.linspace(0, TAU, 2400, endpoint=False)
    lim, s = 3.1, np.linspace(-3.1, 3.1, 320)
    gx, gy = np.meshgrid(s, s)
    w = gx + 1j * gy
    for ax, seed, a, angle in (
        (axes[0], 29, (-0.6, -0.15), 0.5),
        (axes[1], 683, (-0.66, 1.42), -0.25),
    ):
        r = np.random.default_rng(seed)
        z = sum(
            (r.normal() + 1j * r.normal()) / abs(k) ** 0.6 * np.exp(1j * k * t)
            for k in (-3, -2, -1, 1, 2, 3, 4)
        )
        z = z * 2.9 / np.abs(z).max()
        if seed == 29 and np.sum(np.angle(np.roll(z, -1) / z)) < 0:
            z = z[::-1]
        c = np.stack([z.real, z.imag], axis=1)
        turn = np.zeros(w.shape)
        for p, q in itertools.pairwise(np.append(z[::6], z[0])):
            turn += np.angle((q - w) / (p - w))
        number = np.rint(turn / TAU)
        ax.contourf(
            gx, gy, number, levels=np.arange(-2.5, 5), colors=[tint[k] for k in range(-2, 5)]
        )
        ax.plot(*np.vstack([c, c[:1]]).T, color=INK, lw=1.8)
        for k in range(60, 2400, 200):
            ax.annotate(
                "",
                c[(k + 12) % 2400],
                c[k],
                arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.6},
            )
        for value in np.unique(number):
            blobs, count = ndimage.label(number == value)
            for mask in (blobs == b for b in range(1, count + 1)):
                if mask.sum() < 700 or (value == 0 and mask[0, 0]):
                    continue
                room = ndimage.distance_transform_edt(np.pad(mask, 1))[1:-1, 1:-1]
                i, j = np.unravel_index(room.argmax(), room.shape)
                ax.text(
                    s[j],
                    s[i],
                    f"{int(value)}".replace("-", "−"),
                    ha="center",
                    va="center",
                    fontsize=17,
                    color="white" if value in (3, 4, -2) else INK,
                )
        ax.text(-2.8, -2.75, "0", fontsize=17)
        a = np.array(a)
        n = np.array([-math.sin(angle), math.cos(angle)])
        ax.plot(
            *np.array([a, a + 4.2 * np.array([math.cos(angle), math.sin(angle)])]).T,
            color=RUST,
            lw=2.4,
        )
        ax.plot(*a, "o", ms=9, color=RUST, mec=INK)
        q = (z - complex(*a)) * np.exp(-1j * angle)
        nxt = np.roll(q, -1)
        for k in np.nonzero((q.imag * nxt.imag < 0) & (q.real > 0))[0]:
            ax.text(
                *(c[k] + 0.24 * n),
                "+1" if nxt[k].imag > q[k].imag else "−1",
                color=RUST,
                fontsize=14,
                ha="center",
                va="center",
            )
            ax.plot(*c[k], "o", ms=5, color=RUST)
        ax.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-leash",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Теорема Руше: людина (синя) двічі обходить дерево, собака (іржавий) бігає на повідку. Повідець завжди коротший за відстань від людини до дерева, тому собака не може опинитися по інший бік. Обоє роблять однакову кількість обертів, хоч як собака петляє.",
)
def leash(rng):
    fig, ax = plt.subplots(figsize=(6.0, 5.6))
    fig.subplots_adjust(0, 0, 1, 1)
    total = 160
    t = np.linspace(0, TAU, total + 1)
    man = (1.9 + 0.75 * np.cos(t + 0.4)) * np.exp(2j * t)
    dog = man + 0.88 * np.abs(man) * (0.55 + 0.4 * np.sin(5 * t)) * np.exp(1j * (7 * t + 0.6))
    ax.set(xlim=(-4.6, 4.6), ylim=(-4.4, 4.4), aspect="equal")
    ax.set_axis_off()
    ax.add_patch(Circle((0, 0), 0.2, color="#7a5a36", zorder=5))
    for a in np.linspace(0, TAU, 7)[:-1]:
        ax.add_patch(
            Circle((0.22 * math.cos(a), 0.22 * math.sin(a)), 0.2, color=GREEN, alpha=0.75, zorder=6)
        )
    arts = []

    def update(k):
        while arts:
            arts.pop().remove()
        for path, c in ((man, BLUE), (dog, RUST)):
            arts.append(ax.plot(path.real, path.imag, color=c, lw=1, alpha=0.22)[0])
            arts.append(
                ax.plot(path[: k + 1].real, path[: k + 1].imag, color=c, lw=2.2, alpha=0.85)[0]
            )
        m, d = man[k], dog[k]
        arts.append(
            ax.add_patch(
                Circle((m.real, m.imag), abs(m), fc="#d5e2ee", ec="none", alpha=0.45, zorder=0)
            )
        )
        arts.append(ax.plot([m.real, d.real], [m.imag, d.imag], color=INK, lw=1.4, zorder=6)[0])
        arts.append(ax.plot(m.real, m.imag, "o", ms=15, color=BLUE, mec=INK, zorder=7)[0])
        arts.append(ax.plot(d.real, d.imag, "o", ms=11, color=RUST, mec=INK, zorder=7)[0])
        for path, c, y in ((man, BLUE, 0.93), (dog, RUST, 0.87)):
            turns = np.unwrap(np.angle(path[: k + 1]))
            arts.append(
                fig.text(
                    0.05,
                    y,
                    f"обертів: {(turns[-1] - turns[0]) / TAU:.1f}".replace(".", ","),
                    color=c,
                    fontsize=15,
                )
            )
        return []

    return FuncAnimation(fig, update, frames=total, blit=False)


@figure(
    f"{NODE}-hair",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Вітер на планеті: дотичне поле на сфері. Десь мусить бути штиль. Сині точки — вири, витоки й стоки (індекс +1), іржаві — сідла (індекс −1). Хоч яке поле, сума індексів дорівнює 2.",
)
def hair(rng):
    rng = np.random.default_rng(12)
    field = C.tangent_field(rng.normal(size=(3, 3)), 0.5 * rng.normal(size=3))
    zeros = C.sphere_zeros(field, rng, 250)
    signs = [C.zero_index(field, p, 1e-3) for p in zeros]
    n = 620
    i = np.arange(n) + 0.5
    phi, th = np.pi * (1 + 5**0.5) * i, np.arccos(1 - 2 * i / n)
    seeds = np.stack([np.cos(phi) * np.sin(th), np.sin(phi) * np.sin(th), np.cos(th)], axis=1)
    strokes, speed = [], np.linalg.norm(field(seeds), axis=1)
    for p, v in zip(seeds, speed, strict=True):
        line = [p]
        for _ in range(9):
            w = field(line[-1])
            step = 0.022 * w / max(np.linalg.norm(w), 1e-9) * min(1, 1.6 * v)
            q = line[-1] + step
            line.append(q / np.linalg.norm(q))
        strokes.append(np.array(line))
    hue = plt.matplotlib.colormaps["cividis"](np.clip(speed / np.quantile(speed, 0.95), 0, 1) * 0.9)
    u, v = np.meshgrid(np.linspace(0, TAU, 49), np.linspace(0, np.pi, 25))
    ball = [0.985 * b for b in (np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v))]
    fig, ax = _space(zoom=1.12)
    arts = []

    def update(k):
        while arts:
            arts.pop().remove()
        az = 3 * k
        ax.view_init(18, az)
        eye = _eye(18, az)
        arts.append(ax.plot_surface(*ball, color="#e9eef2", alpha=1, lw=0, shade=False, zorder=1))
        keep = seeds @ eye > 0.02
        lines = [s for s, on in zip(strokes, keep, strict=True) if on]
        arts.append(
            ax.add_collection3d(Line3DCollection(lines, colors=hue[keep], lw=2.1, zorder=3))
        )
        heads = np.array([s[-1] for s in lines])
        arts.append(ax.scatter(*heads.T, s=9, c=hue[keep], depthshade=False, zorder=3))
        for p, q in zip(zeros, signs, strict=True):
            if p @ eye > 0.05:
                arts.append(
                    ax.plot(
                        *(1.02 * p)[:, None],
                        "o",
                        ms=13,
                        color=BLUE if q > 0 else RUST,
                        mec="white",
                        mew=1.6,
                        zorder=6,
                    )[0]
                )
        return []

    return FuncAnimation(fig, update, frames=120, blit=False)


@figure(
    f"{NODE}-skyrmion",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Скірміон: намагніченість у центрі дивиться вниз, далеко — вгору, а між ними проходить усі напрямки рівно по разу. Колір — напрямок у площині, темний центр — униз. Поки стрілки безперервно повертаються від «їжака» до «виру», степінь відображення «площина → сфера напрямків» лишається одиницею. Тому такий вузол не можна розв'язати плавно.",
)
def skyrmion(rng):
    fig, ax = _space(size=(6.8, 5.0), zoom=1.5, box=2.6)
    pts = (
        np.array(
            [(1.0 * (a + b / 2), b * 3**0.5 / 2) for a in range(-14, 15) for b in range(-9, 10)]
        )
        * 0.42
    )
    pts = pts[np.linalg.norm(pts, axis=1) < 2.75]
    arts = []
    total = 72

    def update(k):
        while arts:
            arts.pop().remove()
        n = C.skyrmion(pts[:, 0], pts[:, 1], TAU * k / total, 1.0)
        ax.view_init(42, -70)
        eye = _eye(42, -70)
        order = np.argsort(np.column_stack([pts, 0 * pts[:, 0]]) @ eye)
        flat = np.clip((n[:, 2] + 1) / 2, 0, 1)
        hue = (np.arctan2(n[:, 1], n[:, 0]) / TAU) % 1
        rgb = hsv_to_rgb(
            np.stack(
                [hue, 0.72 * np.ones_like(hue), 0.25 + 0.6 * np.minimum(1, 1.6 * flat)], axis=1
            )
        )
        for i in order:
            p = np.array([*pts[i], 0.0])
            a, b = p - 0.21 * n[i], p + 0.21 * n[i]
            arts.append(
                ax.plot(*np.array([a, b]).T, color=rgb[i], lw=3.4, solid_capstyle="round")[0]
            )
            arts.append(ax.plot(*b[:, None], "o", ms=6.2, color=rgb[i], mec=INK, mew=0.5)[0])
        return []

    return FuncAnimation(fig, update, frames=total, blit=False)


@figure(
    f"{NODE}-chern",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 1. Ліворуч: поверхня, яку описує вектор d(k), коли імпульс k пробігає всю зону; чорна точка — початок відліку, її положення задає параметр m. Праворуч: рівні енергії стрічки з такого кристала; іржаві стани живуть на нижньому краю, сині — на верхньому. Поки точка всередині поверхні, C = ±1 і крізь щілину йдуть крайові стани, що проводять струм. Коли точка проходить крізь поверхню, щілина закривається й ціле число змінюється.",
)
def chern(rng):
    surface = C.bloch_surface(36)
    tri = C.grid_triangles(surface)
    fig = plt.figure(figsize=(9.6, 4.6))
    ax = fig.add_axes((-0.12, -0.2, 0.72, 1.4), projection="3d", computed_zorder=False)
    ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-3, 3))
    ax.set_box_aspect((4, 4, 6), zoom=1.1)
    ax.set_axis_off()
    side = fig.add_axes((0.585, 0.13, 0.4, 0.72))
    total = 120
    ks = np.linspace(-np.pi, np.pi, 61)
    colours = plt.matplotlib.colors.LinearSegmentedColormap.from_list(
        "edge", [BLUE, "#c5cbd1", RUST]
    )
    arts = []

    def update(k):
        while arts:
            arts.pop().remove()
        m = 2.7 * math.cos(TAU * k / total)
        az = 25 + 3 * k
        ax.view_init(10, az)
        eye = _eye(10, az)
        a = np.array([0, 0, -m])
        number = round(C.surface_index(tri, np.add(a, [1e-6, 2e-6, 1e-6])))
        depth = tri.mean(axis=1) @ eye
        for mask, z in ((depth < 0, 1), (depth >= 0, 4)):
            arts.append(
                ax.add_collection3d(
                    Poly3DCollection(
                        tri[mask],
                        facecolor="#9db8d2",
                        edgecolor="#6f93b5",
                        lw=0.2,
                        alpha=0.23,
                        zorder=z,
                    )
                )
            )
        arts.append(ax.plot([0, 0], [0, 0], [-3, 3], color=GREY, lw=1, zorder=0)[0])
        arts.append(
            ax.plot(
                *a[:, None], "o", ms=13, color=INK if number == 0 else RUST, mec="white", zorder=3
            )[0]
        )
        energies = [C.ribbon(m, q, 18) for q in ks]
        x = np.repeat(ks, len(energies[0][0]))
        y = np.concatenate([e for e, _ in energies])
        low = np.concatenate([w for _, w in energies])
        high = np.concatenate([w[::-1] for _, w in energies])
        arts.append(
            side.scatter(
                x,
                y,
                s=4 + 9 * np.abs(low - high),
                c=0.5 + 0.5 * (low - high),
                cmap=colours,
                vmin=0,
                vmax=1,
                lw=0,
            )
        )
        arts.append(
            fig.text(0.05, 0.9, f"$C={number}$", fontsize=20, color=INK if number == 0 else RUST)
        )
        arts.append(fig.text(0.05, 0.82, f"$m={m:.1f}$".replace(".", "{,}"), fontsize=14))
        return []

    side.set(
        xlim=(-np.pi, np.pi),
        ylim=(-2.6, 2.6),
        xticks=[-np.pi, 0, np.pi],
        xticklabels=["$-\\pi$", "0", "$\\pi$"],
        xlabel="імпульс уздовж стрічки",
        ylabel="енергія",
    )
    return FuncAnimation(fig, update, frames=total, blit=False)


@figure(
    f"{NODE}-vortices",
    node=NODE,
    caption="До задачі 2: фаза випадкового комплексного поля (колір — кут). Точки, де сходяться всі кольори, — вихори: білі закручені в один бік (+1), чорні — в інший (−1). Щоб дізнатися, на скільки одних більше, ніж інших, досить обійти рамку й порахувати оберти кольору.",
)
def vortices(rng):
    psi = C.random_wave(np.random.default_rng(5), 420, 40, 7.0)
    q = C.vortices(psi)
    fig, ax = plt.subplots(figsize=(6.8, 5.8), layout="constrained")
    ax.imshow(
        np.angle(psi), origin="lower", cmap="twilight", extent=(0, 1, 0, 1), interpolation="nearest"
    )
    for sign, c in ((1, "white"), (-1, "black")):
        i, j = np.nonzero(q == sign)
        ax.plot((j + 0.5) / 419, (i + 0.5) / 419, "o", ms=9, color=c, mec=RUST, mew=1.8)
    ax.set_title(
        f"білих {np.sum(q == 1)}, чорних {np.sum(q == -1)}, оберт на рамці {C.rim_winding(psi):+d}".replace(
            "-", "−"
        )
    )
    ax.set(xticks=[], yticks=[])
    return fig


@figure(
    f"{NODE}-roots",
    node=NODE,
    caption="До задачі 3: перетини двох хвиль. Квадрат ділимо начетверо. Світлі клітинки викинуто: там функція завелика, щоб мати корінь. У клітинках, що лишилися, рахуємо оберт вектора на межі: сині +1, іржаві −1 — корінь там гарантовано є. Жодної похідної й жодного початкового наближення.",
)
def roots(rng):
    fig, ax = plt.subplots(figsize=(6.4, 6.2), layout="constrained")
    box = (-2.2, 2.3, -2.25, 2.2)
    out, kept = C.isolate_zeros(C.waves, box, 3.4, 7)
    for c in out:
        ax.add_patch(
            Rectangle((c[0], c[2]), c[1] - c[0], c[3] - c[2], fc="#eef1f4", ec="#c3cad1", lw=0.6)
        )
    for c, d in kept:
        ax.add_patch(
            Rectangle(
                (c[0], c[2]),
                c[1] - c[0],
                c[3] - c[2],
                fc=GOLD if d == 0 else BLUE if d > 0 else RUST,
                ec="white",
                lw=0.3,
                zorder=3,
            )
        )
        if d:
            ax.add_patch(
                Circle(
                    ((c[0] + c[1]) / 2, (c[2] + c[3]) / 2),
                    0.1,
                    fill=False,
                    ec=BLUE if d > 0 else RUST,
                    lw=2.4,
                    zorder=5,
                )
            )
    t = np.linspace(-2.3, 2.3, 400)
    ax.plot(t, 1.6 * np.sin(1.5 * t), color=INK, lw=1.3, zorder=4)
    ax.plot(1.6 * np.sin(1.5 * t), t, color=GREEN, lw=1.3, zorder=4)
    ax.set(xlim=box[:2], ylim=box[2:], aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-toric",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 4: тор як пам'ять. Кубіти стоять на ребрах сітки. Помилка (іржаве) видна лише своїми кінцями — золотими точками. Синє виправлення замикає її в стягувану петлю: це межа кількох клітинок, і пам'ять ціла. Фіолетове виправлення має ті самі кінці, але разом з помилкою обходить тор навколо — дані змінено, і жодна перевірка цього не помітить.",
)
def toric(rng):
    fig, ax = _space(zoom=1.24, box=2.8)
    nu, nv = 24, 12

    def point(i, j, lift=1.0):
        return torus(TAU * np.asarray(i) / nu, TAU * np.asarray(j) / nv, 1.9, 0.86 * lift)

    grid = []
    for i, j in itertools.product(range(nu), range(nv)):
        s = np.linspace(0, 1, 4)
        grid.append(np.array([point(i + a, j) for a in s]))
        grid.append(np.array([point(i, j + a) for a in s]))
    grid = np.array(grid)

    def chain(nodes):
        out = []
        for (a, b), (c, d) in itertools.pairwise(nodes):
            out += [point(a + s * (c - a), b + s * (d - b), 1.03) for s in np.linspace(0, 1, 6)]
        return np.array(out)

    error = [(2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (6, 2), (7, 2)]
    good = [(2, 3), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2)]
    bad = (
        [(2, 3)]
        + [(i, 3) for i in range(1, -12, -1)]
        + [(-12, 2)]
        + [(i, 2) for i in range(-13, -18, -1)]
    )
    u, v = np.meshgrid(np.linspace(0, TAU, 73), np.linspace(0, TAU, 31), indexing="ij")
    skin = np.moveaxis(
        np.array(
            [
                [torus(a, b, 1.9, 0.85) for a, b in zip(ra, rb, strict=True)]
                for ra, rb in zip(u, v, strict=True)
            ]
        ),
        -1,
        0,
    )
    ring = np.stack([1.9 * np.cos(u), 1.9 * np.sin(u), 0 * u])
    normal = (skin - ring) / 0.85
    arts = []

    def facing(p, eye):
        flat = p.copy()
        flat[..., 2] = 0
        flat = 1.9 * flat / np.linalg.norm(flat, axis=-1, keepdims=True)
        return (p - flat) @ eye > 0.0

    quads = (
        np.stack([skin[:, :-1, :-1], skin[:, 1:, :-1], skin[:, 1:, 1:], skin[:, :-1, 1:]], axis=-1)
        .reshape(3, -1, 4)
        .transpose(1, 2, 0)
    )
    middle = quads.mean(axis=1)
    front_normal = np.moveaxis(normal, 0, -1)[:-1, :-1].reshape(-1, 3)

    def update(k):
        while arts:
            arts.pop().remove()
        az, el = 40 + 3 * k, 48
        ax.view_init(el, az)
        eye = _eye(el, az)
        items = []
        see = front_normal @ eye > 0
        for q, m in zip(quads[see], middle[see], strict=True):
            items.append((m @ eye, "face", q, None, 0))
        for g in grid:
            if facing(g, eye).all():
                items.append((g.mean(axis=0) @ eye + 0.08, "line", g, "#9aa5b0", 0.9))
        for path, c, w in (
            (chain(bad), PURPLE, 4),
            (chain(good), BLUE, 4),
            (chain(error), RUST, 5),
        ):
            for a, b in itertools.pairwise(path):
                seg = np.array([a, b])
                if facing(seg, eye).all():
                    items.append((seg.mean(axis=0) @ eye + 0.12, "line", seg, c, w))
        for node in (error[0], error[-1]):
            p = point(*node, 1.05)
            if facing(p, eye):
                items.append((p @ eye + 0.2, "dot", p, GOLD, 13))
        items.sort(key=lambda it: it[0])
        # малюємо шарами від дальшого до ближчого
        for z, part in enumerate(np.array_split(np.arange(len(items)), 40)):
            faces = [items[i][2] for i in part if items[i][1] == "face"]
            if faces:
                arts.append(
                    ax.add_collection3d(
                        Poly3DCollection(
                            faces, facecolor="#e6ebf0", edgecolor="#e6ebf0", lw=0.4, zorder=2 * z
                        )
                    )
                )
            lines = [items[i] for i in part if items[i][1] == "line"]
            if lines:
                arts.append(
                    ax.add_collection3d(
                        Line3DCollection(
                            [x[2] for x in lines],
                            colors=[x[3] for x in lines],
                            lw=[x[4] for x in lines],
                            capstyle="round",
                            zorder=2 * z + 1,
                        )
                    )
                )
            for i in part:
                if items[i][1] == "dot":
                    arts.append(
                        ax.plot(
                            *items[i][2][:, None],
                            "o",
                            ms=items[i][4],
                            color=GOLD,
                            mec=INK,
                            zorder=200,
                        )[0]
                    )
        return []

    return FuncAnimation(fig, update, frames=120, blit=False)
