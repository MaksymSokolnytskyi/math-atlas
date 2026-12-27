"""Гл. VI §6 Шварца (т. 2, с. 183–213) — інтеграл форми: півсфери, складка, суми Рімана; куля-затичка,
сонячне світло на Землі, планіметр, цикл Карно, зачеплення, стохастичні суми."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import form_integrals as F
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.06.06"
GREY = "#bbbbbb"
TAU = 2 * np.pi
ARROW = {"arrowstyle": "-|>", "lw": 1.4, "shrinkA": 0, "shrinkB": 0}


def _space(size=(6.0, 5.4), zoom=0.95, box=1.2):
    fig = plt.figure(figsize=size)
    ax = fig.add_axes((-0.2, -0.2, 1.4, 1.4), projection="3d", computed_zorder=False)
    ax.set(xlim=(-box, box), ylim=(-box, box), zlim=(-box, box))
    ax.set_box_aspect((1, 1, 1), zoom=zoom)
    ax.set_axis_off()
    return fig, ax


@figure(
    f"{NODE}-hemispheres",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Інтеграл по сфері зводиться до двох подвійних інтегралів по кругу. На обох півсферах стрілка-обхід показує орієнтацію «нормаль назовні». Проєкція верхньої (синьої) обходить круг додатно, проєкція нижньої (іржавої) — навпаки. Звідси мінус перед другим інтегралом. Екватор (золотий) має площу нуль, його можна викинути.",
)
def hemispheres(rng):
    fig, ax = _space(box=1.25, zoom=0.8)
    r, p = np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, TAU, 61))
    x, y, z = r * np.cos(p), r * np.sin(p), np.sqrt(1 - r**2)
    lift = 0.35
    ax.plot_surface(x, y, -z - lift, color=RUST, alpha=0.25, lw=0, zorder=1)
    ax.plot_surface(x, y, 0 * z, color=GREY, alpha=0.35, lw=0, zorder=2)
    ax.plot_surface(x, y, z + lift, color=BLUE, alpha=0.25, lw=0, zorder=3)
    s = np.linspace(0, TAU, 100)
    for h in (lift, -lift):
        ax.plot(np.cos(s), np.sin(s), 0 * s + h, color=GOLD, lw=2, zorder=5)
    t = np.linspace(0, 1.6 * np.pi, 80)
    q = 0.55
    top = math.sqrt(1 - q * q) + lift
    for sign, colour in ((1, BLUE), (-1, RUST)):
        loop = np.array([q * np.cos(t), sign * q * np.sin(t), 0 * t + sign * top])
        ax.plot(*loop, color=colour, lw=2.6, zorder=6)
        ax.quiver(
            *loop[:, -2],
            *(loop[:, -1] - loop[:, -5]),
            color=colour,
            lw=2.6,
            arrow_length_ratio=1.4,
            zorder=6,
        )
        ax.quiver(0, 0, sign * (1 + lift), 0, 0, sign * 0.45, color=INK, lw=1.8, zorder=7)
        shade = np.array(
            [(q + 0.12 * sign) * np.cos(t), sign * (q + 0.12 * sign) * np.sin(t), 0 * t]
        )
        ax.plot(*shade, color=colour, lw=1.8, zorder=4)
        ax.quiver(
            *shade[:, -2],
            *(shade[:, -1] - shade[:, -5]),
            color=colour,
            lw=1.8,
            arrow_length_ratio=1.4,
            zorder=4,
        )

    def update(k):
        ax.view_init(20, 4 * k)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-fold",
    node=NODE,
    caption="Особливий многовид H: x → x² на ]−1, 1[. Рух іде від 1 до 0 (іржава) і назад від 0 до 1 (синя). Інтеграл форми dy рахує пройдене зі знаком: −1 + 1 = 0. Довжина шляху при цьому 2, а образ — просто півінтервал [0, 1[. Інтегрують по відображенню, а не по образу.",
)
def fold(rng):
    fig, (ax, bx) = plt.subplots(
        1, 2, figsize=(9.2, 3.6), layout="constrained", width_ratios=(3, 1.1)
    )
    x = np.linspace(-1, 1, 201)
    left = x <= 0
    for part, colour in ((left, RUST), (x >= 0, BLUE)):
        ax.plot(x[part], x[part] ** 2, color=colour, lw=2.6)
        ax.plot(x[part], 0 * x[part] - 0.12, color=colour, lw=5)
    ax.annotate("", (-0.45, 0.2025), (-0.62, 0.3844), arrowprops=ARROW | {"color": RUST, "lw": 2.6})
    ax.annotate("", (0.72, 0.5184), (0.56, 0.3136), arrowprops=ARROW | {"color": BLUE, "lw": 2.6})
    ax.text(-0.72, 0.12, "$2x<0$", color=RUST, fontsize=14)
    ax.text(0.5, 0.12, "$2x>0$", color=BLUE, fontsize=14)
    ax.set(xlabel="$x$", ylabel="$y=x^2$", ylim=(-0.2, 1.1))
    bx.annotate("", (-0.12, 0.02), (-0.12, 1), arrowprops=ARROW | {"color": RUST, "lw": 3})
    bx.annotate("", (0.12, 1), (0.12, 0.02), arrowprops=ARROW | {"color": BLUE, "lw": 3})
    bx.text(-0.42, 0.5, "$-1$", color=RUST, fontsize=15, ha="center")
    bx.text(0.42, 0.5, "$+1$", color=BLUE, fontsize=15, ha="center")
    bx.set(xlim=(-0.7, 0.7), ylim=(-0.2, 1.1))
    bx.set_axis_off()
    return fig


@figure(
    f"{NODE}-riemann",
    node=NODE,
    kind="webp",
    fps=1.2,
    caption="Криволінійний інтеграл як робота. Шлях у полі сил ламаємо на хорди (сині), у початку кожної беремо силу (золота) і складаємо скалярні добутки. Зі здрібненням ламаної суми збігаються до інтеграла. Параметризація ніде не потрібна — лише точки на кривій та їх порядок.",
)
def riemann(rng):
    fig, ax = plt.subplots(figsize=(6.4, 5.0), layout="constrained")

    def path(t):
        return np.array([-1.6 + 3.2 * t, 0.9 * np.sin(4.2 * t) - 0.3])

    def force(p):
        return np.array([0.7 + 0.3 * p[1], 0.8 * p[0]])

    g = np.meshgrid(np.linspace(-2, 2, 11), np.linspace(-1.5, 1.5, 9))
    ax.quiver(*g, *force(g), color=GREY, scale=22, width=0.004)
    t = np.linspace(0, 1, 300)
    ax.plot(*path(t), color=INK, lw=1.2)
    (line,) = ax.plot([], [], "o-", color=BLUE, lw=2.4, ms=5)
    arrows = []
    exact = F.line_integral(force, path, 0, 1)
    ax.set(xlim=(-2.2, 2.2), ylim=(-1.7, 1.7), aspect="equal")
    ax.set_axis_off()
    counts = (2, 3, 4, 6, 9, 14, 24)

    def update(k):
        while arrows:
            arrows.pop().remove()
        n = counts[k]
        p = path(np.linspace(0, 1, n + 1))
        line.set_data(*p)
        f = force(p[:, :-1])
        arrows.append(ax.quiver(*p[:, :-1], *f, color=GOLD, scale=16, width=0.007, zorder=4))
        total = F.riemann_sum(force, p.T)
        ax.set_title(f"$n={n}$:  сума {total:.3f},  інтеграл {exact:.3f}")
        return []

    return FuncAnimation(fig, update, frames=len(counts), blit=False)


@figure(
    f"{NODE}-plug",
    node=NODE,
    caption="До задачі 1: куля радіуса 5 см закриває отвір радіуса 3 см. Стрілки — тиск води. Ліворуч глибина 30 см: тиск згори переважає, кулю притиснуто. Праворуч сила в грамах води залежно від глибини: до 18 см вода виштовхує кулю, далі — тримає. На цьому працює зливний бачок.",
)
def plug(rng):
    fig, (ax, bx) = plt.subplots(
        1, 2, figsize=(9.8, 4.2), layout="constrained", width_ratios=(1.25, 1)
    )
    r, hole, h = 5, 3, 4
    ax.fill_between([-11, 11], 0, 13, color=BLUE, alpha=0.12, lw=0)
    for s in (-1, 1):
        ax.fill_between(sorted((s * hole, s * 11)), -0.9, 0, color=INK, alpha=0.6, lw=0)
    ax.add_patch(plt.Circle((0, h), r, fc="#f3e6d0", ec=INK, lw=1.6, zorder=3))
    edge = math.pi - math.asin(hole / r)
    for t in np.linspace(-edge + 0.06, edge - 0.06, 21):
        n = np.array([math.sin(t), math.cos(t)])
        base = np.array([0, h]) + r * n
        size = 0.13 * (30 - base[1])
        if (base + size * n)[1] < 0.3:
            continue
        ax.annotate("", base, base + size * n, arrowprops=ARROW | {"color": BLUE}, zorder=4)
    ax.annotate("", (0, 1.2), (0, 5.4), arrowprops=ARROW | {"color": RUST, "lw": 3}, zorder=5)
    ax.set(xlim=(-11, 11), ylim=(-1.6, 13), aspect="equal")
    ax.set_axis_off()
    depth = np.linspace(9, 36, 50)
    force = [F.plug_force(r, hole, d) for d in depth]
    bx.axhline(0, color=GREY, lw=1)
    bx.plot(depth, force, color=RUST, lw=2.4)
    bx.plot(18, 0, "o", color=INK, ms=7, zorder=5)
    bx.text(10, -330, "спливає", color=GREEN, fontsize=12)
    bx.text(25, 60, "притиснута", color=RUST, fontsize=12)
    bx.set(xlabel="глибина, см", ylabel="сила вгору, г")
    return fig


@figure(
    f"{NODE}-sun",
    node=NODE,
    caption="До задачі 2. Ліворуч: освітлена половина Землі ловить рівно стільки світла, скільки круг того ж радіуса, — потік крізь півсферу дорівнює потоку крізь її проєкцію. Праворуч: середній за добу потік (Вт/м²) залежно від дня року й широти. Найсвітліше місце планети в червні — Північний полюс, а не екватор.",
)
def sun(rng):
    fig, (ax, bx) = plt.subplots(
        1, 2, figsize=(10.4, 4.2), layout="constrained", width_ratios=(1, 1.45)
    )
    t = np.linspace(-np.pi / 2, np.pi / 2, 100)
    ax.fill(
        np.concatenate([np.cos(t), [0]]),
        np.concatenate([np.sin(t), [-1]]),
        color=INK,
        alpha=0.5,
        lw=0,
    )
    ax.fill(
        np.concatenate([-np.cos(t), [0]]),
        np.concatenate([np.sin(t), [-1]]),
        color=GOLD,
        alpha=0.45,
        lw=0,
    )
    for y in np.linspace(-0.9, 0.9, 10):
        ax.annotate(
            "", (-math.sqrt(1 - y * y), y), (-2.4, y), arrowprops=ARROW | {"color": GOLD, "lw": 1.6}
        )
    ax.plot([-1.75, -1.75], [-1, 1], color=RUST, lw=3)
    ax.text(-1.72, 1.08, r"$\pi R^2$", color=RUST, fontsize=14, ha="center")
    ax.text(-0.45, 1.08, r"$2\pi R^2$", color=GOLD, fontsize=14, ha="center")
    axis = np.array([-math.sin(0.409), math.cos(0.409)])
    ax.plot(*np.stack([-1.25 * axis, 1.25 * axis]).T, color=INK, lw=1.2, ls=(0, (5, 3)))
    ax.set(aspect="equal", xlim=(-2.5, 1.15), ylim=(-1.3, 1.35))
    ax.set_axis_off()
    day, lat = np.meshgrid(np.linspace(0, 365, 220), np.linspace(-90, 90, 181))
    dec = np.radians(23.44) * np.sin(TAU * (day - 80) / 365)
    value = F.insolation(np.radians(lat), dec)
    cmap = plt.matplotlib.colors.LinearSegmentedColormap.from_list(
        "s", ["#2f3b4c", RUST, GOLD, "#fff6d8"]
    )
    im = bx.contourf(day, lat, value, levels=np.arange(0, 576, 25), cmap=cmap)
    fig.colorbar(im, ax=bx, ticks=np.arange(0, 551, 100))
    bx.set(
        xlabel="день року",
        ylabel="широта, градуси",
        yticks=[-90, -45, 0, 45, 90],
        xticks=[0, 91, 182, 273, 365],
    )
    return fig


@figure(
    f"{NODE}-planimeter",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 3: полярний планіметр. Вістря (іржаве) обводить контур, шарнір (чорний) ходить по дузі туди й назад, а колесо на стрижні крутиться лише від поперечного руху. Стрижень замітає площу зі знаком: рухаючись ліворуч від себе — додатну (синя), назад — від'ємну (золота). Зайве скорочується, і хід колеса, помножений на довжину стрижня, — площа контуру.",
)
def planimeter(rng):
    frames = 110
    s = np.linspace(0, TAU, frames * 8 + 1) + 2.6
    r = 1 + 0.18 * np.cos(3 * s) + 0.12 * np.sin(s)
    tracer = np.stack([1.25 * r * np.cos(s), 0.95 * r * np.sin(s)], axis=1)
    pivot, arm, rod = np.array([-3.4, -1.6]), 2.9, 3.0
    joint, roll = F.planimeter(tracer, pivot, arm, rod)
    area = F.polygon_area(tracer[:-1])
    fig, ax = plt.subplots(figsize=(7.4, 5.4), layout="constrained")
    ax.plot(*tracer.T, color=INK, lw=1.8)
    a = np.linspace(0.2, 1.9, 60)
    ax.plot(
        pivot[0] + arm * np.cos(a), pivot[1] + arm * np.sin(a), color=GREY, lw=1, ls=(0, (4, 4))
    )
    ax.plot(*pivot, "s", color=INK, ms=9)
    quads = plt.matplotlib.collections.PolyCollection([], lw=0)
    ax.add_collection(quads)
    (first,) = ax.plot([], [], color=INK, lw=3)
    (second,) = ax.plot([], [], color=INK, lw=3)
    (tip,) = ax.plot([], [], "o", color=RUST, ms=10, zorder=5)
    (knee,) = ax.plot([], [], "o", color=INK, ms=8, zorder=5)
    ax.set(xlim=(-4.2, 1.9), ylim=(-2.1, 2.6), aspect="equal")
    ax.set_axis_off()
    step = 4
    cells, colours = [], []
    for k in range(0, len(s) - step, step):
        cell = np.array([joint[k], tracer[k], tracer[k + step], joint[k + step]])
        cells.append(cell)
        colours.append(BLUE if F.polygon_area(cell) > 0 else GOLD)

    def update(f):
        k = min(8 * f, len(s) - 1)
        m = k // step
        quads.set_verts(cells[:m])
        quads.set_facecolor(colours[:m])
        quads.set_alpha(0.22)
        first.set_data(*np.stack([pivot, joint[k]]).T)
        second.set_data(*np.stack([joint[k], tracer[k]]).T)
        tip.set_data(*tracer[k : k + 1].T)
        knee.set_data(*joint[k : k + 1].T)
        ax.set_title(f"колесо × стрижень = {rod * roll[k]:.2f},  площа = {area:.2f}")
        return []

    return FuncAnimation(fig, update, frames=frames + 12, blit=False)


@figure(
    f"{NODE}-engine",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 4: один цикл Карно у двох площинах. Ліворуч площа петлі — робота, праворуч — тепло; площі однакові, бо перехід (V, p) → (S, T) зберігає орієнтовану площу. Праворуч цикл — прямокутник, і ККД читається з рисунка: частка площі над холодною температурою. Будь-який інший цикл між тими самими температурами (фіолетовий) лежить усередині прямокутника.",
)
def engine(rng):
    hot, cold = 1.8, 1.0
    v, t = F.carnot(hot, cold, 1.0, 2.2)
    s, p = F.entropy(v, t), t / v
    a = np.linspace(0, TAU, 200)
    s2 = s.min() + np.ptp(s) * (0.5 + 0.46 * np.cos(a))
    t2 = (hot + cold) / 2 + 0.92 * (hot - cold) / 2 * np.sin(a)
    v2 = np.exp(s2 - 1.5 * np.log(t2))
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.8, 4.3), layout="constrained")
    ax.fill(v, p, color=BLUE, alpha=0.18, lw=0)
    ax.plot(v2, t2 / v2, color=PURPLE, lw=1.6)
    bx.fill_between([s.min(), s.max()], 0, cold, color=GREY, alpha=0.35, lw=0)
    bx.fill(s, t, color=BLUE, alpha=0.18, lw=0)
    bx.plot(s2, t2, color=PURPLE, lw=1.6)
    legs = [(0, 60, RUST), (60, 120, INK), (120, 180, BLUE), (180, 240, INK)]
    vc, pc, sc, tc = (np.append(q, q[0]) for q in (v, p, s, t))
    for i, j, colour in legs:
        ax.plot(vc[i : j + 1], pc[i : j + 1], color=colour, lw=2.4)
        bx.plot(sc[i : j + 1], tc[i : j + 1], color=colour, lw=2.4)
    (one,) = ax.plot([], [], "o", color=GOLD, mec=INK, ms=11, zorder=5)
    (two,) = bx.plot([], [], "o", color=GOLD, mec=INK, ms=11, zorder=5)
    ax.set(xlabel="$V$", ylabel="$p$", title="робота", xlim=(0.5, 5.6), ylim=(0, 2))
    bx.set(
        xlabel="$S$",
        ylabel="$T$",
        title="тепло",
        ylim=(0, 2.1),
        yticks=[0, cold, hot],
        yticklabels=["0", "$T_2$", "$T_1$"],
    )
    for q in (ax, bx):
        q.set_xticks([])
    ax.set_yticks([])

    def update(k):
        i = 2 * k
        one.set_data([v[i]], [p[i]])
        two.set_data([s[i]], [t[i]])
        return []

    return FuncAnimation(fig, update, frames=len(v) // 2, blit=False)


@figure(
    f"{NODE}-linking",
    node=NODE,
    kind="webp",
    fps=14,
    caption="До задачі 5: дві зчеплені криві, іржава тричі проходить крізь круг, обмежений синьою. Інтеграл Гаусса — подвійний інтеграл прообразу форми тілесного кута — дає рівно 3. Якщо синя — дріт зі струмом, то інтеграл магнітного поля вздовж іржавої дорівнює трьом струмам, хоч би як криві вигинались.",
)
def linking(rng):
    fig, ax = _space(size=(6.0, 5.0), box=2.6, zoom=1.2)
    ax.set_box_aspect((1, 1, 0.62), zoom=0.92)
    ax.set_zlim(-1.6, 1.6)
    s = np.linspace(0, TAU, 361)
    wobble = np.array([2 * np.cos(s), 2 * np.sin(s), 0.12 * np.sin(2 * s)])
    strand = F.torus_strand(3)(s)
    k = np.clip(np.linspace(0, 1, 2), 0, 1)
    disc = wobble[:, :, None] * k
    ax.plot_surface(*disc, color=BLUE, alpha=0.14, lw=0, zorder=1)
    segs = []
    for curve, colour, width in ((wobble, BLUE, 4.5), (strand, RUST, 4.5)):
        for i in range(0, 360, 6):
            segs.append((curve[:, i : i + 7], colour, width))
    halo = [
        ax.plot(*q[:, 1:-1], color="#fbfaf5", lw=w + 5, solid_capstyle="butt")[0]
        for q, _, w in segs
    ]
    lines = [ax.plot(*q, color=c, lw=w, solid_capstyle="round")[0] for q, c, w in segs]
    centres = np.array([q.mean(axis=1) for q, _, _ in segs])

    def update(f):
        az, el = np.radians(4 * f), np.radians(38)
        ax.view_init(38, 4 * f)
        view = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
        for z, line, under in zip(centres @ view, lines, halo, strict=True):
            line.set_zorder(5 + z)
            under.set_zorder(4.9 + z)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-ito",
    node=NODE,
    caption="До задачі 6: та сама форма x dx уздовж двох шляхів від 0. Ліворуч гладкий шлях: суми з лівою та правою точкою збігаються. Праворуч броунівський: його довжина нескінченна, і різниця сум росте як час. Синя крива — інтеграл Іто, золота — інтеграл із точкою праворуч, чорна посередині — x²/2.",
)
def ito(rng):
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 3.9), layout="constrained")
    n = 4000
    t = np.linspace(0, 1, n + 1)
    smooth = 1.1 * np.sin(3.5 * t) + 0.35 * np.sin(11 * t)
    for ax, x, name in zip(
        axes, (smooth, F.brownian(rng, n)), ("гладкий шлях", "броунівський шлях"), strict=True
    ):
        dx = np.diff(x)
        ax.plot(t, x, color=GREY, lw=0.8)
        for at, colour, width in ((x[1:], GOLD, 2.6), (x[:-1], BLUE, 1.6)):
            ax.plot(t, np.concatenate([[0], np.cumsum(at * dx)]), color=colour, lw=width)
        ax.plot(t, x**2 / 2, color=INK, lw=0.9)
        ax.set(xlabel="$t$", title=name)
    return fig
