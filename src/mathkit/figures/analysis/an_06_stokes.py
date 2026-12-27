"""Гл. VI §7 Шварца (т. 2, с. 213–245) — формула Стокса: клітинки, пелюстки з одним краєм; колода у
воді, магніт у трубі, тунель крізь Землю, мильна плівка, взаємність електродів."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import stokes as K
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.06.07"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi
ARROW = {"arrowstyle": "-|>", "lw": 1.6, "shrinkA": 0, "shrinkB": 0}


def _region(n: int) -> list[tuple[int, int]]:
    """Клітинки n × n, центри яких лежать у фігурі з діркою."""
    out = []
    for i in range(n):
        for j in range(n):
            x, y = (2 * i + 1) / n - 1, (2 * j + 1) / n - 1
            r, t = math.hypot(x, y), math.atan2(y, x)
            if r < 0.78 + 0.14 * math.cos(3 * t) and math.hypot(x + 0.12, y) > 0.26:
                out.append((i, j))
    return out


@figure(
    f"{NODE}-cells",
    node=NODE,
    kind="webp",
    fps=1,
    caption="Чому формула Стокса правильна. Область ділимо на клітинки, кожну обходимо проти годинникової стрілки. Спільне ребро двох сусідів проходиться двічі назустріч (сірі) і зникає; лишається межа (іржава): зовнішня — проти годинникової, край дірки — за нею. Сума обходів клітинок дає подвійний інтеграл, обхід межі — криволінійний.",
)
def cells(rng):
    fig, ax = plt.subplots(figsize=(5.8, 5.8), layout="constrained")
    sizes = (6, 10, 16, 24)

    def update(k):
        ax.clear()
        ax.set_axis_off()
        n = sizes[k // 2]
        chosen = _region(n)
        if k % 2 == 0:
            for c in chosen:
                centre = np.array(c) + 0.5
                p = np.array([a for a, _ in K.cell_boundary(c)])
                p = centre + 0.78 * (p - centre)
                ax.plot(*np.vstack([p, p[:1]]).T, color=BLUE, lw=1.3)
                if n <= 10:
                    ax.annotate(
                        "", (p[0] + 2 * p[1]) / 3, p[0], arrowprops=ARROW | {"color": BLUE, "lw": 1}
                    )
        else:
            for c in chosen:
                p = np.array([a for a, _ in K.cell_boundary(c)])
                ax.fill(*p.T, color=BLUE, alpha=0.12, lw=0)
                ax.plot(*np.vstack([p, p[:1]]).T, color=GREY, lw=0.6)
            for a, b in K.chain_boundary(chosen):
                style = ARROW | {"color": RUST, "lw": 2.4}
                if n > 16:
                    style["arrowstyle"] = "-"
                ax.annotate("", b, a, arrowprops=style)
        ax.set(xlim=(-0.2, n + 0.2), ylim=(-0.2, n + 0.2), aspect="equal")
        return []

    return FuncAnimation(fig, update, frames=2 * len(sizes), blit=False)


@figure(
    f"{NODE}-chords",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Доведення теореми 38 на одній картинці. Пряма, паралельна осі, то входить в область (сині точки), то виходить (іржаві). Уздовж кожного синього відрізка інтеграл похідної — різниця значень на кінцях. Залишається сума «плюс на виходах, мінус на входах», а це і є інтеграл форми по межі з її орієнтацією.",
)
def chords(rng):
    fig, ax = plt.subplots(figsize=(6.0, 5.4), layout="constrained")
    t = np.linspace(0, TAU, 400)
    r = 0.78 + 0.14 * np.cos(3 * t)
    ax.fill(r * np.cos(t), r * np.sin(t), fc=BLUE, alpha=0.13, lw=0)
    ax.plot(r * np.cos(t), r * np.sin(t), color=INK, lw=2)
    ax.fill(-0.12 + 0.26 * np.cos(t), 0.26 * np.sin(t), fc=PAPER, ec=INK, lw=2)
    ax.set(xlim=(-1.05, 1.15), ylim=(-0.95, 0.95), aspect="equal")
    ax.set_axis_off()
    arts = []

    def inside(x, y):
        a = math.atan2(y, x)
        return math.hypot(x, y) < 0.78 + 0.14 * math.cos(3 * a) and math.hypot(x + 0.12, y) > 0.26

    def update(k):
        while arts:
            arts.pop().remove()
        y = 0.9 * math.sin(TAU * k / 80)
        arts.append(ax.plot([-1.05, 1.05], [y, y], color=GREY, lw=1.2, zorder=1)[0])
        cuts = K.crossings(lambda x: inside(x, y), -1, 1, 300)
        for (a, _), (b, _) in zip(cuts[::2], cuts[1::2], strict=True):
            arts.append(ax.plot([a, b], [y, y], color=BLUE, lw=4, zorder=2)[0])
        for x, sign in cuts:
            arts.append(
                ax.plot(x, y, "o", ms=13, color=RUST if sign > 0 else BLUE, mec=INK, zorder=3)[0]
            )
            arts.append(
                ax.text(
                    x,
                    y - 0.006,
                    "+" if sign > 0 else "−",
                    color="white",
                    ha="center",
                    va="center",
                    fontsize=12,
                    zorder=4,
                )
            )
        return []

    return FuncAnimation(fig, update, frames=80, blit=False)


def _space(size=(6.0, 5.2), zoom=1.0, box=(1.2, 1.2, 1.2)):
    fig = plt.figure(figsize=size)
    ax = fig.add_axes((-0.2, -0.2, 1.4, 1.4), projection="3d", computed_zorder=False)
    ax.set(xlim=(-box[0], box[0]), ylim=(-box[1], box[1]), zlim=(-box[2], box[2]))
    ax.set_box_aspect(box, zoom=zoom)
    ax.set_axis_off()
    return fig, ax


@figure(
    f"{NODE}-caps",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Поверхня роздувається й провалюється, а край (іржавий) нерухомий. Скільки ротора проходить крізь неї, стільки й весь час: потік дорівнює циркуляції по краю. Тому струм «крізь контур» можна рахувати крізь будь-яку натягнуту на нього плівку.",
)
def caps(rng):
    fig, ax = _space(zoom=1.05)
    r, p = np.meshgrid(np.linspace(0, 1, 18), np.linspace(0, TAU, 61))
    x, y = r * np.cos(p), r * np.sin(p)
    s = np.linspace(0, TAU, 200)
    ax.plot(np.cos(s), np.sin(s), 0 * s, color=RUST, lw=3.4, zorder=6)
    for a in (0.3, 0.3 + TAU / 3, 0.3 + 2 * TAU / 3):
        ax.quiver(
            math.cos(a),
            math.sin(a),
            0,
            -math.sin(a),
            math.cos(a),
            0,
            length=0.3,
            color=RUST,
            lw=3,
            arrow_length_ratio=0.7,
            zorder=7,
        )
    for q in np.linspace(-0.6, 0.6, 4):
        for w in np.linspace(-0.6, 0.6, 4):
            if math.hypot(q, w) < 0.8:
                ax.quiver(
                    q, w, -1.15, 0, 0, 2.3, color=GOLD, lw=1.2, arrow_length_ratio=0.07, zorder=4
                )
    surf = []

    def update(k):
        while surf:
            surf.pop().remove()
        h = 1.05 * math.sin(TAU * k / 100)
        bump = 0.25 * math.sin(2 * TAU * k / 100) * x * (1 - r**2) * 2
        surf.append(
            ax.plot_surface(x, y, h * (1 - r**2) + bump, color=BLUE, alpha=0.5, lw=0, zorder=3)
        )
        ax.view_init(18, 30 + 3.6 * k)
        return []

    return FuncAnimation(fig, update, frames=100, blit=False)


@figure(
    f"{NODE}-beam",
    node=NODE,
    kind="webp",
    fps=16,
    caption="До задачі 1: три колоди квадратного перерізу з густиною 0,15, 0,25 і 0,5 густини води. Легка плаває рівно, середня нахиляється, важча стає на ребро. Іржава точка — центр мас, синя — центр витісненої води. У рівновазі вони на одній вертикалі, а стійка та рівновага, де відстань між ними найменша.",
)
def beam(rng):
    fig, axes = plt.subplots(1, 3, figsize=(10.4, 3.7), layout="constrained")
    data = []
    for ax, density in zip(axes, (0.15, 0.25, 0.5), strict=True):
        # загасні коливання θ″ = −E′(θ)·k − c·θ′
        grid = np.linspace(-0.3, 1.1, 141)
        energy = np.array([K.float_energy(a, density) for a in grid])
        slope = np.gradient(energy, grid)
        angle, speed, track = 0.12 if density > 0.2 else 0.6, 0.0, []
        for _ in range(120 * 8):
            speed += (-60 * density * np.interp(angle, grid, slope) - 1.3 * speed) * 0.0125
            angle += speed * 0.0125
            track.append(angle)
        data.append(track[::8])
        ax.set(xlim=(-1.1, 1.1), ylim=(-0.95, 0.9), aspect="equal", title=f"густина {density}")
        ax.set_axis_off()
    arts = []

    def update(k):
        while arts:
            arts.pop().remove()
        for ax, density, track in zip(axes, (0.15, 0.25, 0.5), data, strict=True):
            poly = K.beam(track[min(k, len(track) - 1)])
            level = K.float_level(poly, density)
            poly = poly - [0, level]
            wet = K.clip_below(poly, 0)
            arts.append(
                ax.fill(
                    *np.array([[-1.1, 0], [1.1, 0], [1.1, -0.95], [-1.1, -0.95]]).T,
                    color=BLUE,
                    alpha=0.15,
                    lw=0,
                )[0]
            )
            arts.append(ax.fill(*poly.T, fc="#e8d3b0", ec=INK, lw=1.6, zorder=2)[0])
            arts.append(ax.fill(*wet.T, color=BLUE, alpha=0.3, lw=0, zorder=3)[0])
            low, mass = K.centroid(wet), np.array([0, -level])
            arts.append(ax.plot(*low, "o", color=BLUE, mec=INK, ms=9, zorder=5)[0])
            arts.append(ax.plot(*mass, "o", color=RUST, mec=INK, ms=9, zorder=5)[0])
        return []

    return FuncAnimation(fig, update, frames=120, blit=False)


@figure(
    f"{NODE}-magnet",
    node=NODE,
    kind="webp",
    fps=16,
    caption="До задачі 2: магніт падає в мідній трубі. Кожне кільце труби — контур; потік крізь нього (графік праворуч) росте, коли магніт наближається, і спадає, коли віддаляється. Тому струми попереду (сині) й позаду (іржаві) течуть у протилежні боки, і обидва гальмують. Швидкість стала — п'ять сантиметрів на секунду.",
)
def magnet(rng):
    fig, (ax, bx) = plt.subplots(
        1, 2, figsize=(8.4, 5.4), layout="constrained", width_ratios=(1, 1.3)
    )
    z = np.linspace(-12, 12, 961)
    # швидкість зміни потоку в кільці на висоті z, магніт на висоті 0
    slope = z / (1 + z**2) ** 2.5
    slope = slope / np.abs(slope).max()
    ax.plot([-1.25, -1.25], [-5, 5], color=INK, lw=1)
    ax.plot([1.25, 1.25], [-5, 5], color=INK, lw=1)
    body = plt.Rectangle((-0.5, 0), 1, 1, fc="#d9d9d9", ec=INK, lw=1.4, zorder=5)
    ax.add_patch(body)
    ax.set(xlim=(-2.4, 2.4), ylim=(-5, 5), aspect="equal")
    ax.set_axis_off()
    letters = [ax.text(0, 0, s, ha="center", va="center", fontsize=12, zorder=6) for s in "NS"]
    rings = np.linspace(-4.9, 4.9, 40)
    lines = [
        ax.plot([s, s * 1.0], [0, 0], solid_capstyle="butt")[0]
        for s in (-1.42, 1.42)
        for _ in rings
    ]
    (flux,) = bx.plot([], [], color=INK, lw=2.2)
    (emf,) = bx.plot([], [], color=GOLD, lw=2.2)
    bx.axvline(0, color=GREY, lw=1)
    bx.set(xlim=(-1.15, 1.15), ylim=(-5, 5), yticks=[], xticks=[])
    bx.text(0.45, 4.4, "потік", fontsize=13)
    bx.text(-1.1, 4.4, "напруга", fontsize=13, color=GOLD)

    def update(k):
        h = 6.2 - 12.4 * k / 100
        body.set_xy((-0.5, h - 0.7))
        body.set_height(1.4)
        letters[0].set_position((0, h + 0.35))
        letters[1].set_position((0, h - 0.35))
        value = np.interp(rings - h, z, slope)
        for line, y, v in zip(lines, np.tile(rings, 2), np.tile(value, 2), strict=True):
            line.set_ydata([y - 0.11, y + 0.11])
            line.set_color(RUST if v > 0 else BLUE)
            line.set_linewidth(1 + 11 * abs(v))
            line.set_alpha(0.15 + 0.85 * abs(v))
        flux.set_data((1 + z**2) ** -1.5, z + h)
        emf.set_data(slope, z + h)
        return []

    return FuncAnimation(fig, update, frames=101, blit=False)


@figure(
    f"{NODE}-tunnel",
    node=NODE,
    caption="До задачі 3. Ліворуч: притягання всередині Землі. Якби густина була сталою (синя), сила спадала б до нуля лінійно; у справжньої Землі важке залізне ядро, і майже до нього сила не меншає (іржава). Праворуч: глибина мандрівника в тунелі. Для сталої густини це коливання з півперіодом 42 хвилини, для справжньої — близько 38.",
)
def tunnel(rng):
    big, core, heavy, light = 6371.0, 3480.0, 10990.0, 4450.0
    r = np.linspace(1, big, 400)
    scale = 4 / 3 * math.pi * 6.674e-11 * 1e3

    def real(s):
        inner = np.minimum(s, core)
        return scale * (heavy * inner**3 + light * (s**3 - inner**3)) / s**2

    def flat(s):
        return real(np.array([big]))[0] * s / big

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.0, 3.9), layout="constrained")
    ax.axvspan(0, core, color=GOLD, alpha=0.15, lw=0)
    ax.plot(r, flat(r), color=BLUE, lw=2.4)
    ax.plot(r, real(r), color=RUST, lw=2.4)
    ax.text(1150, 0.7, "ядро", fontsize=13, color=GOLD)
    ax.set(xlabel="відстань від центра, км", ylabel="$g$, м/с²", ylim=(0, 11.5))
    for law, colour in ((flat, BLUE), (real, RUST)):
        x, v, xs = big * 1e3, 0.0, []
        for _ in range(90 * 60):
            s = max(abs(x) / 1e3, 1.0)
            v -= math.copysign(float(law(np.array([s]))[0]), x) * 1.0
            x += v * 1.0
            xs.append(x / 1e3)
        bx.plot(np.arange(len(xs)) / 60, xs, color=colour, lw=2.4)
    bx.axhline(0, color=GREY, lw=1)
    bx.set(xlabel="хвилини", ylabel="положення, км", xticks=[0, 20, 40, 60, 80])
    return fig


@figure(
    f"{NODE}-film",
    node=NODE,
    kind="webp",
    fps=14,
    caption="До задачі 4: гвинтова поверхня, натягнута на дротяний контур (іржавий), — форма мильної плівки. Стрілки — одиничні нормалі, продовжені на весь простір без джерел. Потік цього поля крізь будь-яку іншу плівку з тим самим краєм такий самий, а площа її не менша за потік. Отже, меншої площі не буває.",
)
def film(rng):
    fig, ax = _space(zoom=1.12, box=(1.2, 1.2, 1.35))
    r, t = np.meshgrid(np.linspace(0.12, 1, 14), np.linspace(0, 1.5 * np.pi, 60))
    pitch = 0.42
    x, y, z = r * np.cos(t), r * np.sin(t), pitch * (t - 0.75 * np.pi)
    ax.plot_surface(x, y, z, color=BLUE, alpha=0.45, lw=0, zorder=2)
    for i in (0, -1):
        ax.plot(x[:, i], y[:, i], z[:, i], color=RUST, lw=3, zorder=4)
        ax.plot(x[i], y[i], z[i], color=RUST, lw=3, zorder=4)
    for i in range(4, 60, 9):
        for j in (4, 10):
            n = np.array([pitch * y[i, j], -pitch * x[i, j], r[i, j] ** 2])
            n = 0.34 * n / np.linalg.norm(n)
            ax.quiver(
                x[i, j], y[i, j], z[i, j], *n, color=GOLD, lw=1.8, arrow_length_ratio=0.3, zorder=5
            )

    def update(k):
        ax.view_init(24, 4 * k)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-swap",
    node=NODE,
    caption="До задачі 5: провідна пластинка з діркою і чотири контакти. Ліворуч струм пропускають між A і B (іржаві) й міряють напругу між C і D (сині). Праворуч навпаки. Лінії рівного потенціалу зовсім різні, а покази вольтметра однакові до останнього знака.",
)
def swap(rng):
    n, m = 34, 46
    i, j = np.mgrid[0:n, 0:m]
    mask = ((i - 17) / 17.5) ** 2 + ((j - 22.5) / 23.5) ** 2 < 1
    mask &= (i - 14) ** 2 + (j - 29) ** 2 > 40
    mask &= ~((i > 22) & (j < 14))
    lap, index = K.plate_laplacian(mask)
    spots = {"A": (17, 0), "B": (31, 24), "C": (3, 12), "D": (20, 45)}
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.9), layout="constrained")
    cmap = plt.matplotlib.colors.LinearSegmentedColormap.from_list("p", [BLUE, PAPER, RUST])
    for ax, live, probe in zip(axes, ("AB", "CD"), ("CD", "AB"), strict=True):
        u = K.plate_potential(lap, index[spots[live[0]]], index[spots[live[1]]])
        field = np.full(mask.shape, np.nan)
        for c, k in index.items():
            field[c] = u[k]
        ax.contourf(np.clip(field, -0.75, 0.75), levels=np.linspace(-0.75, 0.75, 23), cmap=cmap)
        volts = u[index[spots[probe[0]]]] - u[index[spots[probe[1]]]]
        for name, (a, b) in spots.items():
            ax.plot(b, a, "o", ms=11, color=RUST if name in live else BLUE, mec=INK, zorder=4)
            ax.text(b, a + 2.6, name, fontsize=14, ha="center", zorder=5)
        ax.set(
            aspect="equal", title=f"напруга {probe}: {volts:.5f}", xlim=(-2, 48), ylim=(-1.5, 37)
        )
        ax.set_axis_off()
    return fig
