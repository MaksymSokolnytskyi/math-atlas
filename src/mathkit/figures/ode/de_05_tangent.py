"""Арнольд, §34 — дотичні прямі кола стають циліндром, лист Мебіуса й циліндр, зачісування їжака, вектор у двох
картах; середній час, стиснення векторів, антена, маятник на сфері."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy.stats import ortho_group

from mathkit.core import tangent as T
from mathkit.core.atlases import from_south, to_sphere
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.05.34"
GREY = "#bbbbbb"
PALE = "#cfcaba"


def _view(spin: float, tilt: float) -> np.ndarray:
    c, s, a, b = np.cos(spin), np.sin(spin), np.cos(tilt), np.sin(tilt)
    return np.array([[-s, c, 0], [-b * c, -b * s, a], [a * c, a * s, b]])


def _space(size, box, zoom=1.2):
    fig = plt.figure(figsize=size)
    ax = fig.add_axes([-0.15, -0.2, 1.3, 1.4], projection="3d", computed_zorder=False)
    ax.set_box_aspect(box, zoom=zoom)
    ax.set_axis_off()
    return fig, ax


@figure(
    f"{NODE}-cylinder",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дотичне розшарування кола. Дотичні прямі на площині перетинаються, хоча дотичні простори в різних точках не мають спільних векторів. Повернімо кожну пряму вгору: перетини зникають, і $TS^1$ — циліндр $S^1\\times\\mathbb R$. Іржава крива — векторне поле, тобто по одному вектору в кожному шарі.",
)
def cylinder(rng):
    fig, ax = _space((6.2, 4.6), (1, 1, 0.75))
    a = np.linspace(0, 2 * np.pi, 41)[:-1]
    ring = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(ring), np.sin(ring), 0 * ring, color=INK, lw=2.4)
    lines = [ax.plot([], [], [], color=BLUE, lw=1.1, alpha=0.8)[0] for _ in a]
    curve = ax.plot([], [], [], color=RUST, lw=2.6, zorder=5)[0]
    ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), zlim=(-1.2, 1.2))

    def lift(b, h, s):
        c, d = math.cos(s * math.pi / 2), math.sin(s * math.pi / 2)
        return np.cos(b) - h * c * np.sin(b), np.sin(b) + h * c * np.cos(b), h * d

    def draw(k):
        s = 0.5 - 0.5 * math.cos(2 * np.pi * k / 150)
        s = min(1.0, max(0.0, 1.3 * s - 0.15))
        for line, b in zip(lines, a, strict=True):
            line.set_data_3d(*lift(b, np.array([-1.2, 1.2]), s))
        curve.set_data_3d(*lift(ring, 0.55 * np.sin(2 * ring) + 0.35, s))
        ax.view_init(70 - 46 * s, -60 + 360 * k / 150)
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-bundles",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Два розшарування над колом із шаром-прямою: циліндр і лист Мебіуса. Поблизу кожної точки кола вони однакові. На циліндрі є переріз без нулів (зелений), а на листі Мебіуса будь-який переріз мусить перетнути середню лінію: за один оберт напрям «угору» стає напрямом «униз».",
)
def bundles(rng):
    fig = plt.figure(figsize=(8.6, 3.8))
    axes = [
        fig.add_axes([-0.06 + 0.5 * k, -0.25, 0.62, 1.5], projection="3d", computed_zorder=False)
        for k in range(2)
    ]
    a = np.linspace(0, 2 * np.pi, 49)
    b = np.linspace(0, 2 * np.pi, 300)

    def cyl(t, h):
        return np.cos(t), np.sin(t), h * np.ones_like(t)

    def mob(t, h):
        r = 1 + h * np.cos(t / 2)
        return r * np.cos(t), r * np.sin(t), h * np.sin(t / 2)

    for ax, f in zip(axes, (cyl, mob), strict=True):
        for t in a:
            ax.plot(
                *[
                    np.array([float(p), float(q)])
                    for p, q in zip(f(np.array(t), -0.45), f(np.array(t), 0.45), strict=True)
                ],
                color=BLUE,
                lw=1.1,
                alpha=0.75,
            )
        ax.plot(*f(b, 0.0), color=INK, lw=1.8)
        ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-0.9, 0.9))
        ax.set_box_aspect((1, 1, 0.75), zoom=1.15)
        ax.set_axis_off()
    axes[0].plot(*cyl(b, 0.25 + 0.1 * np.sin(3 * b)), color=GREEN, lw=2.4)
    axes[1].plot(*mob(b, 0.32 * np.cos(b / 2)), color=RUST, lw=2.4)
    axes[1].plot(*[np.array([float(v)]) for v in mob(np.array(np.pi), 0.0)], "o", color=RUST, ms=8)

    def draw(k):
        for ax in axes:
            ax.view_init(30, -60 + 360 * k / 120)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-hedgehog",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Зачісуємо їжака. Беремо стале поле на карті $\\varphi_1$ і піднімаємо його на сферу: воно гладке скрізь, але на полюсі $N$ стрілки зменшуються до нуля. Один «вихор» лишається завжди; праворуч той самий полюс на карті $\\varphi_2$, де поле обертається двічі.",
)
def hedgehog(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.2), layout="constrained")
    n = 520
    p = T.directions(n)
    p = p[p[:, 2] < 0.9995]
    u = p[:, :2] / (1 - p[:, 2:])
    v = T.lift(u, np.tile([1.0, 0.0], (len(u), 1)))
    size = np.linalg.norm(v, axis=1)
    v = 0.17 * v / size[:, None] * np.sqrt(np.minimum(size / 1.2, 1))[:, None]
    ring = np.linspace(0, 2 * np.pi, 200)
    axes[0].fill(np.cos(ring), np.sin(ring), color=PALE, alpha=0.45, lw=0)
    axes[0].plot(np.cos(ring), np.sin(ring), color=INK, lw=1.4)
    lines = [axes[0].plot([], [], color=BLUE, lw=1.5, solid_capstyle="round")[0] for _ in p]
    pole = axes[0].plot([], [], "o", color=RUST, ms=7, zorder=9)[0]
    axes[0].set(xlim=(-1.12, 1.12), ylim=(-1.12, 1.12))
    axes[0].set_axis_off()
    g = np.linspace(-1, 1, 15)
    x, y = np.meshgrid(g, g)
    w = np.stack([x.ravel(), y.ravel()], 1)
    w = w[np.linalg.norm(w, axis=1) > 0.05]
    z = w[:, 0] + 1j * w[:, 1]
    f = -(z**2)
    f = f / np.abs(f) * np.minimum(np.abs(f), 0.6) ** 0.5
    axes[1].quiver(w[:, 0], w[:, 1], f.real, f.imag, color=BLUE, scale=13, width=0.006, pivot="mid")
    axes[1].plot(0, 0, "o", color=RUST, ms=7)
    axes[1].set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), xticks=[], yticks=[], xlabel="$\\varphi_2$")
    for ax in axes:
        ax.set_aspect("equal")

    def draw(k):
        s = 2 * np.pi * k / 150
        view = _view(s, 0.45 + 0.5 * math.sin(s))
        a, b = p @ view.T, (p + v) @ view.T
        for j, line in enumerate(lines):
            on = a[j, 2] > 0
            line.set_visible(bool(on))
            if on:
                line.set_data([a[j, 0], b[j, 0]], [a[j, 1], b[j, 1]])
        q = view @ np.array([0, 0, 1.0])
        pole.set_data([q[0]], [q[1]])
        pole.set_visible(bool(q[2] > 0))
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-average",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Середня точка на сфері. Ліворуч землетруси навколо Тихого океану (умовні) і точка-кандидат. Праворуч дотична площина в ній: кожну подію замінено вектором $\\log_mx$ — напрямом і відстанню. Середній вектор (іржавий) показує, куди перейти; за кілька кроків він стає нулем.",
)
def average(rng):
    a = np.radians(np.concatenate([rng.normal(150, 18, 45), rng.normal(215, 12, 30)]))
    b = np.radians(np.concatenate([rng.normal(25, 14, 45), rng.normal(-20, 14, 30)]))
    x = np.stack([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)], 1)
    places = [
        np.array([math.cos(0.9) * math.cos(1.7), math.cos(0.9) * math.sin(1.7), math.sin(0.9)])
    ]
    for _ in range(5):
        places.append(T.exp_map(places[-1], 0.75 * T.log_map(places[-1], x).mean(0)))
    view = _view(np.radians(172), 0.12)
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.1), layout="constrained")
    ring = np.linspace(0, 2 * np.pi, 200)
    axes[0].fill(np.cos(ring), np.sin(ring), color=PALE, alpha=0.4, lw=0)
    axes[0].plot(np.cos(ring), np.sin(ring), color=INK, lw=1.4)
    for lat in np.radians([-60, -30, 0, 30, 60]):
        c = (
            np.stack(
                [np.cos(lat) * np.cos(ring), np.cos(lat) * np.sin(ring), np.sin(lat) + 0 * ring], 1
            )
            @ view.T
        )
        c[c[:, 2] < 0] = np.nan
        axes[0].plot(c[:, 0], c[:, 1], color=GREY, lw=0.8)
    q = x @ view.T
    axes[0].plot(q[:, 0], q[:, 1], "o", color=BLUE, ms=4)
    mark = axes[0].plot([], [], "o", color=RUST, ms=10, zorder=9)[0]
    trail = axes[0].plot([], [], color=RUST, lw=1.8)[0]
    cloud = axes[1].plot([], [], "o", color=BLUE, ms=4)[0]
    ray = axes[1].plot([], [], color=RUST, lw=3.4)[0]
    axes[1].plot(0, 0, "o", color=RUST, ms=8)
    axes[0].set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05))
    axes[0].set_axis_off()
    axes[1].set(xlim=(-2.3, 2.3), ylim=(-2.3, 2.3), xticks=[], yticks=[])
    for ax in axes:
        ax.set_aspect("equal")

    def draw(k):
        j, r = divmod(k, 20)
        s = min(1.0, r / 14)
        s = s * s * (3 - 2 * s)
        m = places[j]
        if j < 5:
            m = T.exp_map(m, s * T.log_map(m, places[j + 1][None])[0])
        v = T.log_map(m, x)
        up = np.array([0, 0, 1.0]) - m[2] * m
        up /= np.linalg.norm(up)
        side = np.cross(up, m)
        flat = np.stack([v @ side, v @ up], 1)
        cloud.set_data(flat[:, 0], flat[:, 1])
        ray.set_data([0, flat[:, 0].mean()], [0, flat[:, 1].mean()])
        w = view @ m
        mark.set_data([w[0]], [w[1]])
        t = np.array([*places[: j + 1], m]) @ view.T
        trail.set_data(t[:, 0], t[:, 1])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-codes",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Спуск по групі поворотів. Ліворуч матриця коваріацій $R^TCR$ (темніше — більше) із чотирма блоками; праворуч похибка стиснення. Поворот змішує координати так, щоб розкид розподілився між блоками порівну. Пунктири: угорі похибка для головних осей, унизу теоретична межа.",
)
def codes(rng):
    lam = 2.0 ** -np.arange(8)
    cov = np.diag(lam)
    r = ortho_group.rvs(8, random_state=0)
    stops = [np.eye(8)]
    values = [T.loss(cov, 2)]
    rounds = 70
    for _ in range(rounds):
        stops.append(r)
        r, h = T.turn(cov, 2, r, 2)
        values.append(h[0])
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.7), layout="constrained")
    img = axes[0].imshow(np.sqrt(abs(cov)), cmap="bone_r", vmin=0, vmax=0.85)
    for i in range(0, 8, 2):
        axes[0].plot(
            [i - 0.5, i + 1.5, i + 1.5, i - 0.5, i - 0.5],
            [i - 0.5, i - 0.5, i + 1.5, i + 1.5, i - 0.5],
            color=RUST,
            lw=2,
        )
    axes[0].set(xticks=[], yticks=[], xlim=(-0.6, 7.6), ylim=(7.6, -0.6))
    axes[1].axhline(values[0], color=GREY, ls="--", lw=1.4)
    axes[1].axhline(4 * np.prod(lam) ** (1 / 8), color=GREEN, ls="--", lw=1.4)
    line = axes[1].plot([], [], color=RUST, lw=2.4)[0]
    axes[1].set(
        xlim=(0, rounds),
        ylim=(0.3, 1),
        xticks=[0, 35, 70],
        yticks=[0.35, 0.94],
        yticklabels=["$0{,}35$", "$0{,}94$"],
        xlabel="крок",
        ylabel="похибка",
    )

    def draw(k):
        j = max(1, min(rounds, k + 1))
        s = stops[j].T @ cov @ stops[j]
        img.set_data(np.sqrt(abs(s)))
        line.set_data(np.arange(j), values[1 : j + 1])
        return []

    return FuncAnimation(fig, draw, frames=rounds + 12)


@figure(
    f"{NODE}-antenna",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Діаграми спрямованості: відстань від центра до поверхні — потужність у цьому напрямі. Ліворуч один диполь: уздовж осі випромінювання нульове, і для лінійної поляризації нулів не уникнути. Праворуч два схрещені диполі, зсунуті на чверть періоду: нулів немає, найслабший напрям лише вдвічі слабший за найсильніший.",
)
def antenna(rng):
    fig = plt.figure(figsize=(8.4, 4.0))
    a, b = np.meshgrid(np.linspace(0, np.pi, 45), np.linspace(0, 2 * np.pi, 73), indexing="ij")
    n = np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)], -1)
    axes = []
    for j, d in enumerate(([0, 0, 1], [1, 1j, 0])):
        ax = fig.add_axes([-0.04 + 0.5 * j, -0.2, 0.58, 1.4], projection="3d")
        p = T.intensity(n, d)
        p = p / p.max()
        ax.plot_surface(
            *(p[..., None] * n).transpose(2, 0, 1),
            facecolors=plt.cm.cividis(p),
            rcount=45,
            ccount=73,
            lw=0,
            antialiased=False,
            shade=True,
        )
        ax.set(xlim=(-0.8, 0.8), ylim=(-0.8, 0.8), zlim=(-0.8, 0.8))
        ax.set_box_aspect((1, 1, 1), zoom=1.1)
        ax.set_axis_off()
        axes.append(ax)

    def draw(k):
        for ax in axes:
            ax.view_init(18 + 22 * math.sin(2 * np.pi * k / 90), -60 + 360 * k / 90)
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-pendulum",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Сферичний маятник, що майже влучає в нижню точку. Ліворуч його шлях згори: спокійна еліптична крива. Праворуч довгота $\\varphi(t)$: щоразу біля нижньої точки вона стрибає майже на $\\pi$. Рух гладкий, а ось координати ламаються.",
)
def pendulum(rng):
    t = np.linspace(0, 24, 961)
    x, _ = T.swing_space(1.0, 0.06, t)
    ang = np.unwrap(np.arctan2(x[:, 1], x[:, 0]))
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.7), layout="constrained")
    ring = np.linspace(0, 2 * np.pi, 200)
    axes[0].plot(np.cos(ring), np.sin(ring), color=INK, lw=1.4)
    axes[0].plot(0, 0, "+", color=INK, ms=9)
    path = axes[0].plot([], [], color=BLUE, lw=1.3)[0]
    bob = axes[0].plot([], [], "o", color=RUST, ms=11, zorder=9)[0]
    axes[0].set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05))
    axes[0].set_aspect("equal")
    axes[0].set_axis_off()
    line = axes[1].plot([], [], color=RUST, lw=2)[0]
    top = round(ang[-1] / np.pi)
    axes[1].set(
        xlim=(0, 24),
        ylim=(-0.4, ang.max() + 0.5),
        xticks=[0, 12, 24],
        yticks=[0, np.pi * (top // 2), np.pi * top],
        yticklabels=["$0$", f"${top // 2}\\pi$", f"${top}\\pi$"],
        xlabel="$t$",
        ylabel="$\\varphi$",
    )

    def draw(k):
        j = 4 * k
        path.set_data(x[: j + 1, 0], x[: j + 1, 1])
        bob.set_data([x[j, 0]], [x[j, 1]])
        line.set_data(t[: j + 1], ang[: j + 1])
        return []

    return FuncAnimation(fig, draw, frames=241)


@figure(
    f"{NODE}-components",
    node=NODE,
    caption="Один вектор — дві пари чисел. Ліворуч на карті $\\varphi_1$ стале поле. Праворуч ті самі вектори на карті $\\varphi_2$: точки перейшли за правилом $u\\mapsto\\frac{u}{|u|^2}$, а стрілки — за правилом похідної цього відображення. Однакові кольори — однакові точки сфери.",
)
def components(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.0), layout="constrained")
    a = np.linspace(0, 2 * np.pi, 13)[:-1] + 0.13
    for r, tone in ((0.75, BLUE), (1.0, GREEN), (1.4, GOLD), (2.0, RUST)):
        u = r * np.stack([np.cos(a), np.sin(a)], 1)
        e = np.tile([1.0, 0.0], (12, 1))
        w = from_south(to_sphere(u))
        f = T.carry_vector(u, e)
        axes[0].quiver(u[:, 0], u[:, 1], e[:, 0], e[:, 1], color=tone, scale=14, width=0.007)
        axes[1].quiver(w[:, 0], w[:, 1], f[:, 0], f[:, 1], color=tone, scale=14, width=0.007)
        axes[0].plot(*u.T, "o", color=tone, ms=4)
        axes[1].plot(*w.T, "o", color=tone, ms=4)
    for ax, name in zip(axes, ("$\\varphi_1$", "$\\varphi_2$"), strict=True):
        ax.set(xlim=(-2.6, 2.6), ylim=(-2.4, 2.4), xticks=[], yticks=[], xlabel=name)
        ax.set_aspect("equal")
    return fig
