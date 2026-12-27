"""Гл. VI §5 Шварца (с. 150–183) — орієнтація многовидів: дві сторони циліндра й одна сторона листа
Мебіуса, поширення обходу по сітці, поділ простору, парність перетинів, поля напрямків."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection

from mathkit.core import manifold_orientation as W
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.06.05"
GREY = "#bbbbbb"
TAU = 2 * np.pi


def _scene(fig, rect, lim, zoom, zlim=None):
    ax = fig.add_axes(rect, projection="3d", computed_zorder=False)
    z = zlim or lim
    ax.set(xlim=(-lim, lim), ylim=(-lim, lim), zlim=(-z, z))
    ax.set_box_aspect((1, 1, z / lim), zoom=zoom)
    ax.set_axis_off()
    return ax


@figure(
    f"{NODE}-sides",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Нормаль неперервно несуть уздовж середнього кола; кінець стрілки лишає слід. На циліндрі слід замикається за один оберт, а з іншого боку є окремий, другий слід: сторін дві. На листі Мебіуса після одного оберту стрілка повертається в ту саму точку перевернутою, і слід замикається лише за два оберти: сторона одна.",
)
def sides(rng):
    fig = plt.figure(figsize=(9.6, 4.6))
    axes = [_scene(fig, (x, -0.28, 0.66, 1.5), 1.35, 1.0, 0.7) for x in (-0.09, 0.43)]
    phi, rho = np.meshgrid(np.linspace(0, TAU, 73), np.linspace(-0.38, 0.38, 7))
    cyl = np.array([np.cos(phi), np.sin(phi), rho])
    band = W.mobius_band(phi, rho)
    for ax, s in zip(axes, (cyl, band), strict=True):
        ax.plot_surface(*s, color=GOLD, alpha=0.33, linewidth=0.2, edgecolor=GREY, zorder=1)
    eps, frames = 0.34, 96
    walk = np.linspace(0, 2 * TAU, frames + 1)

    def tip(k, p):
        if k == 0:
            u = np.array([np.cos(p), np.sin(p), 0])
            return u, (1 + eps) * u
        nu = W.mobius_frame(p)[2]
        m = W.mobius_band(p, 0.0)
        return m, m + eps * nu

    tips = [np.array([tip(k, p)[1] for p in walk]) for k in (0, 1)]
    inner = np.array([(1 - eps) * np.array([np.cos(p), np.sin(p), 0]) for p in walk])
    axes[0].plot(*inner.T, color=GREEN, lw=1.6, ls=(0, (4, 3)), zorder=3)
    arrows = [ax.plot([], [], [], color=INK, lw=2.6, zorder=6)[0] for ax in axes]
    heads = [ax.plot([], [], [], "o", color=RUST, ms=7, zorder=7)[0] for ax in axes]
    trails = [ax.plot([], [], [], color=RUST, lw=2.2, zorder=5)[0] for ax in axes]
    for x, name in ((0.24, "циліндр"), (0.76, "лист Мебіуса")):
        fig.text(x, 0.93, name, ha="center", fontsize=13)
    turn = fig.text(0.5, 0.05, "", ha="center", fontsize=12)

    def update(k):
        for j, ax in enumerate(axes):
            a, b = tip(j, walk[k])
            arrows[j].set_data_3d(*np.stack([a, b]).T)
            heads[j].set_data_3d(*b[:, None])
            trails[j].set_data_3d(*tips[j][: k + 1].T)
            ax.view_init(34, -60 + 45 * np.sin(TAU * k / frames))
        turn.set_text(f"обертів: {walk[k] / TAU:.1f}")
        return []

    return FuncAnimation(fig, update, frames=frames, blit=False)


def _mesh(shape, m, n, **glue):
    """Трикутники поверхні, порядок обходу та відрізки, на яких обходи не узгоджуються."""
    faces, _ = W.glued_grid(m, n, **glue)
    grid = lambda i, j: shape(TAU * i / m, TAU * j / n)  # noqa: E731
    spot: dict[int, np.ndarray] = {}
    tris = []
    for k, (i, j) in enumerate(itertools.product(range(m), range(n))):
        square = np.array([grid(i, j), grid(i + 1, j), grid(i + 1, j + 1), grid(i, j + 1)])
        if (i, j) in {(0, n - 1), (m - 1, 0)}:
            square = np.roll(square, -1, axis=0)
        for f, pick in zip(faces[2 * k : 2 * k + 2], ([0, 1, 2], [0, 2, 3]), strict=True):
            tris.append(square[pick])
            spot.update(zip(f, square[pick], strict=True))
    _, conflicts, order = W.orient_mesh(faces, start=n * m)
    rank = np.empty(len(faces))
    rank[order] = np.arange(len(faces))
    return np.array(tris), rank, [(a, b, np.stack([spot[a], spot[b]])) for a, b in conflicts], faces


@figure(
    f"{NODE}-mesh",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Орієнтуємо поверхню трикутник за трикутником: сусід дістає обхід, узгоджений через спільне ребро. На торі хвиля обходить поверхню й сходиться сама з собою без суперечностей. На пляшці Клейна (тут із неминучим самоперетином) вона зустрічається з собою, обходи не збігаються, і лишається шов конфліктних ребер (червоний). Шов можна пересунути, але не прибрати.",
)
def mesh(rng):
    fig = plt.figure(figsize=(9.8, 4.9))
    data = [_mesh(W.torus, 26, 12), _mesh(W.klein_bottle, 26, 14, flip_u=True)]
    axes = [_scene(fig, (x, -0.28, 0.7, 1.55), 3.3, 0.9, 1.7) for x in (-0.11, 0.41)]
    polys, seams = [], []
    for ax, (tris, *_rest) in zip(axes, data, strict=True):
        poly = Poly3DCollection(tris, linewidth=0.25, edgecolor="#888888", zorder=1)
        ax.add_collection3d(poly)
        seam = Line3DCollection(np.zeros((1, 2, 3)), color=RUST, lw=3.4, zorder=5)
        ax.add_collection3d(seam)
        polys.append(poly)
        seams.append(seam)
    for x, name in ((0.24, "тор"), (0.76, "пляшка Клейна")):
        fig.text(x, 0.93, name, ha="center", fontsize=13)
    pale = np.array([0.93, 0.92, 0.88, 0.35])
    seen = np.array([*plt.matplotlib.colors.to_rgb(BLUE), 0.42])
    front = np.array([*plt.matplotlib.colors.to_rgb(GOLD), 0.95])
    grow, frames = 54, 90

    def update(k):
        for ax, poly, seam, (tris, rank, conflict, faces) in zip(
            axes, polys, seams, data, strict=True
        ):
            done = len(tris) * min(1.0, (k + 1) / grow)
            colour = np.where((rank < done)[:, None], seen, pale)
            colour[(rank < done) & (rank >= done - 16) & (done < len(tris))] = front
            poly.set_facecolor(colour)
            ready = {
                frozenset((f[i], f[(i + 1) % 3]))
                for f, r in zip(faces, rank, strict=True)
                if r < done
                for i in range(3)
            }
            late = done >= len(tris)
            lines = [s for a, b, s in conflict if late and frozenset((a, b)) in ready]
            seam.set_segments(lines if lines else np.zeros((1, 2, 3)))
            ax.view_init(42, 4 * k)
        return []

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-regions",
    node=NODE,
    caption="Чи ділить гіперповерхня простір. Замкнена крива на площині — завжди на дві області, і стрілки, що виходять з обмеженої, задають бічну орієнтацію. Відкритий відрізок двобічний, але не ділить: його можна обійти. Промінь на площині без точки замкнений — і теж не ділить, бо обійти можна навколо дірки. Меридіан на торі замкнений і компактний, але тор не ділить.",
)
def regions(rng):
    fig = plt.figure(figsize=(12, 3.3))
    axes = [fig.add_axes((0.01 + 0.245 * k, 0.02, 0.225, 0.84)) for k in range(3)]
    t = np.linspace(0, TAU, 400)
    r = 1 + 0.25 * np.cos(3 * t) + 0.12 * np.sin(2 * t)
    ax = axes[0]
    ax.set_facecolor("none")
    ax.fill(r * np.cos(t), r * np.sin(t), color=BLUE, alpha=0.16, lw=0)
    ax.plot(r * np.cos(t), r * np.sin(t), color=INK, lw=2.2)
    pts = np.stack([r * np.cos(t), r * np.sin(t)], 1)
    for k in range(12, 400, 33):
        d = pts[(k + 1) % 400] - pts[k - 1]
        nu = np.array([d[1], -d[0]]) / np.linalg.norm(d)
        ax.annotate(
            "",
            pts[k] + 0.42 * nu,
            pts[k],
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 1.5},
        )
    ax.text(0, 0, "$f<0$", ha="center", va="center", fontsize=13)
    ax.text(-1.45, 1.3, "$f>0$", ha="center", va="center", fontsize=13)
    ax.set_title("замкнена крива")
    path = {"color": GREEN, "lw": 2, "ls": (0, (4, 3))}
    ax = axes[1]
    ax.plot([-0.9, 0.9], [0, 0], color=INK, lw=2.6)
    ax.plot([-0.9, 0.9], [0, 0], "o", mfc="white", mec=INK, ms=7)
    s = np.linspace(-0.5 * np.pi, 0.5 * np.pi, 60)
    ax.plot(0.3 + 1.1 * np.cos(s), 0.75 * np.sin(s), **path)
    ax.plot([0.3, 0.3], [-0.75, 0.75], "o", color=GREEN, ms=7)
    ax.set_title("відрізок без кінців")
    ax = axes[2]
    ax.plot([0, 1.8], [0, 0], color=INK, lw=2.6)
    ax.plot(0, 0, "o", mfc="white", mec=RUST, ms=11, mew=2)
    s = np.linspace(0.3, TAU - 0.3, 100)
    ax.plot(1.1 * np.cos(s), 1.1 * np.sin(s), **path)
    ax.plot(1.1 * np.cos(s[[0, -1]]), 1.1 * np.sin(s[[0, -1]]), "o", color=GREEN, ms=7)
    ax.set_title("промінь на площині без точки")
    for ax in axes:
        ax.set(xlim=(-1.9, 1.9), ylim=(-1.6, 1.6), aspect="equal")
        ax.set_axis_off()
    bx = _scene(fig, (0.72, -0.42, 0.3, 1.7), 2.9, 0.92, 1.2)
    u, v = np.meshgrid(np.linspace(0, TAU, 60), np.linspace(0, TAU, 30))
    bx.plot_surface(*W.torus(u, v), color=BLUE, alpha=0.18, lw=0, zorder=1)
    bx.plot(*W.torus(0 * t - 0.9, t), color=INK, lw=2.6, zorder=4)
    s = np.linspace(-0.62, TAU - 1.18, 100)
    bx.plot(*W.torus(s, 0 * s + 1.2), **path, zorder=5)
    bx.view_init(48, -50)
    fig.text(0.87, 0.905, "меридіан тора", ha="center", fontsize=plt.rcParams["axes.titlesize"])
    return fig


@figure(
    f"{NODE}-outward",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Канонічна орієнтація сфери. Червоні стрілки — вихідні нормалі. Обхід маленьких кіл (зелені) вибрано так, що трійка «назовні, перший дотичний вектор, другий» додатна: якщо дивитися на поверхню ззовні, усі кола обходяться проти годинникової стрілки. На дальшому боці, крізь прозору сферу, той самий обхід видно навпаки.",
)
def outward(rng):
    fig = plt.figure(figsize=(5.8, 5.6))
    ax = _scene(fig, (-0.2, -0.2, 1.4, 1.4), 1.35, 0.95)
    u, v = np.meshgrid(np.linspace(0, TAU, 49), np.linspace(0, np.pi, 25))
    ax.plot_surface(
        np.cos(u) * np.sin(v),
        np.sin(u) * np.sin(v),
        np.cos(v),
        color=BLUE,
        alpha=0.14,
        lw=0,
        zorder=1,
    )
    pts, _ = W.icosphere(0)
    s = np.linspace(0, 0.86 * TAU, 40)
    rings, normals = [], []
    for p in pts:
        a = np.cross([0.3, 0.2, 1.0], p)
        a /= np.linalg.norm(a)
        b = np.cross(p, a)
        ring = np.outer(np.cos(s), a) + np.outer(np.sin(s), b)
        circle = np.cos(0.24) * p + np.sin(0.24) * ring
        line = ax.plot(*circle.T, lw=2.2, zorder=4)[0]
        side = np.cross(p, circle[-1] - circle[-4])
        tang = circle[-1] - circle[-4]
        tip = circle[-1] + 0.5 * tang
        base = circle[-1] - 0.9 * tang
        head = Poly3DCollection([[tip, base + 0.6 * side, base - 0.6 * side]], zorder=5, lw=0)
        ax.add_collection3d(head)
        rod = ax.plot(*np.stack([p, 1.36 * p]).T, lw=2.4, zorder=5)[0]
        rings.append((p, line, head))
        normals.append(rod)

    def update(k):
        az, el = 4 * k, 18
        ax.view_init(el, az)
        eye = np.array(
            [
                np.cos(np.radians(el)) * np.cos(np.radians(az)),
                np.cos(np.radians(el)) * np.sin(np.radians(az)),
                np.sin(np.radians(el)),
            ]
        )
        for (p, line, head), rod in zip(rings, normals, strict=True):
            near = p @ eye > 0
            alpha = 1.0 if near else 0.25
            line.set_color(GREEN)
            line.set_alpha(alpha)
            head.set_facecolor(GREEN)
            head.set_alpha(alpha)
            rod.set_color(RUST)
            rod.set_alpha(alpha)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


def _maze() -> np.ndarray:
    t = np.linspace(0, 2.35 * TAU, 500)
    r = 0.22 + 0.105 * t
    out = np.stack([r * np.cos(t), r * np.sin(t)], 1)
    back = np.stack([(r + 0.34) * np.cos(t), (r + 0.34) * np.sin(t)], 1)[::-1]
    return np.vstack([out, back])


@figure(
    f"{NODE}-parity",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Усередині чи зовні? Випускаємо промінь і рахуємо перетини з кривою. Коли промінь обертається, кількість перетинів змінюється лише парами — у моменти дотику. Парність стала: непарна в точки всередині (золота), парна в точки зовні (фіолетова). Так працює заливання контурів у графіці й перевірка «чи точка в полігоні» на картах.",
)
def parity(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 4.9), layout="constrained")
    poly = _maze()
    way, along = np.array([np.cos(1.0), np.sin(1.0)]), 0.22 + 0.105 * (TAU + 1.0)
    inside, outside = (along + 0.17) * way, (along + 0.5) * way
    rows = []
    for ax, p, colour in zip(axes, (inside, outside), (GOLD, PURPLE), strict=True):
        ax.fill(*poly.T, color=BLUE, alpha=0.16, lw=0)
        ax.plot(*np.vstack([poly, poly[:1]]).T, color=INK, lw=1.8)
        ray = ax.plot([], [], color=colour, lw=1.8)[0]
        dots = ax.scatter([], [], color=RUST, s=42, zorder=5)
        ax.plot(*p, "o", color=colour, ms=11, zorder=6, mec=INK)
        ax.set(xlim=(-2.5, 2.5), ylim=(-2.5, 2.5), aspect="equal")
        ax.set_axis_off()
        rows.append((p, ray, dots, ax.set_title("")))

    def update(k):
        a = TAU * (k + 0.37) / 90
        d = np.array([np.cos(a), np.sin(a)])
        for p, ray, dots, head in rows:
            hits = W.crossings(p, poly, d)
            ray.set_data(*np.stack([p, p + 5 * d]).T)
            dots.set_offsets(p + hits[:, None] * d if len(hits) else np.empty((0, 2)))
            head.set_text(f"перетинів: {len(hits)}")
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-cut",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 1: лист Мебіуса розрізають уздовж середнього кола. Він не розпадається: виходить одна смуга вдвічі довша. Колір плавно змінюється вздовж неї, і видно, що смуга обходить коло двічі. У неї чотири напівоберти, вона двобічна й орієнтовна.",
)
def cut(rng):
    fig = plt.figure(figsize=(6.6, 4.8))
    ax = _scene(fig, (-0.2, -0.45, 1.4, 1.95), 1.5, 0.98, 0.8)
    cmap = LinearSegmentedColormap.from_list("strip", [BLUE, GOLD, RUST, PURPLE, BLUE])
    phi = np.linspace(0, 2 * TAU, 161)
    colours = cmap(np.linspace(0, 1, 160))
    poly = Poly3DCollection(np.zeros((160, 4, 3)), facecolor=colours, edgecolor="none", alpha=0.85)
    ax.add_collection3d(poly)
    edges = [ax.plot([], [], [], color=INK, lw=1.2)[0] for _ in range(2)]

    def update(k):
        gap = 0.1 * (1 - np.cos(TAU * k / 90))
        lo, hi = W.mobius_band(phi, gap), W.mobius_band(phi, 0.45)
        poly.set_verts(
            np.stack([lo[:, :-1], lo[:, 1:], hi[:, 1:], hi[:, :-1]], axis=1).transpose(2, 1, 0)
        )
        for line, c in zip(edges, (lo, hi), strict=True):
            line.set_data_3d(*c)
        ax.view_init(36, -70 + 4 * k)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-director",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 4: у кожній точці (a, b) проведено відрізок уздовж власного вектора матриці [[a, b], [b, −a]] — напрямок без вибраного кінця. Стрілку неперервно несуть уздовж кола. Коло, що охоплює точку виродження, повертає її перевернутою: над ним відрізки утворюють лист Мебіуса. Коло, що не охоплює, повертає без змін. Таку саму картину дають молекули рідкого кристала біля дефекту.",
)
def director(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.9), layout="constrained")
    xs = np.linspace(-2.2, 2.2, 17)
    segs = []
    for a, b in itertools.product(xs, xs):
        if a * a + b * b > 0.05:
            v = 0.1 * W.eigen_direction(a, b)
            segs.append([(a - v[0], b - v[1]), (a + v[0], b + v[1])])
    segs = np.array(segs)
    rows = []
    for ax, centre, r in zip(axes, ((0.0, 0.0), (1.25, 0.65)), (1.25, 0.72), strict=True):
        ax.plot(*segs.transpose(2, 1, 0), color=BLUE, lw=1.1, alpha=0.7)
        ax.plot(0, 0, "o", color=GOLD, ms=11, mec=INK)
        s = np.linspace(0, TAU, 200)
        ax.plot(centre[0] + r * np.cos(s), centre[1] + r * np.sin(s), color=GREY, lw=1.6)

        def path(t, c=centre, rad=r):
            return c[0] + rad * np.cos(TAU * t), c[1] + rad * np.sin(TAU * t)

        carried, sign = W.carry_vector(path, 90)
        first = np.array(path(0))
        ax.annotate(
            "",
            first + 0.55 * carried[0],
            first,
            arrowprops={"arrowstyle": "-|>", "color": GREEN, "lw": 2.4, "mutation_scale": 16},
        )
        arrow = ax.quiver(
            *first,
            *(0.55 * carried[0]),
            color=RUST,
            angles="xy",
            scale_units="xy",
            scale=1,
            width=0.012,
            zorder=6,
        )
        ax.set(
            xlim=(-2.35, 2.35),
            ylim=(-2.35, 2.35),
            aspect="equal",
            title="повернулася перевернутою" if sign < 0 else "повернулася такою самою",
        )
        ax.set_axis_off()
        rows.append((path, carried, arrow))

    def update(k):
        j = min(k, 90)
        for path, carried, arrow in rows:
            arrow.set_offsets([path(j / 90)])
            arrow.set_UVC(*(0.55 * carried[j]))
        return []

    return FuncAnimation(fig, update, frames=105, blit=False)
