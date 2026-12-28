"""Арнольд, §33 — атлас сфери, шахівниця на проєктивній площині, п'ять облич SO(3); комірки на Землі, п'ятикутник
на шарнірах, один датчик, код повороту."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap
from matplotlib.patches import Polygon
from scipy.optimize import brentq

from mathkit.core import atlases as M
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.05.33"
GREY = "#bbbbbb"
PALE = "#cfcaba"


def _view(spin: float, tilt: float) -> np.ndarray:
    """Рядки: праворуч, угору, до глядача."""
    c, s, a, b = np.cos(spin), np.sin(spin), np.cos(tilt), np.sin(tilt)
    return np.array([[-s, c, 0], [-b * c, -b * s, a], [a * c, a * s, b]])


def _split(p, view):
    """Видима й невидима частини кривої на сфері."""
    q = p @ view.T
    front, back = q[:, :2].copy(), q[:, :2].copy()
    front[q[:, 2] < 0] = np.nan
    back[q[:, 2] >= 0] = np.nan
    return front, back


@figure(
    f"{NODE}-atlas",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Атлас сфери з двох стереографічних карт. Кола на сфері дотикаються одне до одного в північному полюсі $N$. На карті $\\varphi_1$ (без $N$) це паралельні прямі, на карті $\\varphi_2$ (без $S$) — дотичні кола. Точка, що проходить крізь $N$, на першій карті тікає в нескінченність, а на другій спокійно минає центр.",
)
def atlas(rng):
    view = _view(0.5, 0.5)
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.3), layout="constrained")
    s = np.tan(np.linspace(-1.565, 1.565, 400))
    axes[0].plot(np.cos(np.linspace(0, 7, 200)), np.sin(np.linspace(0, 7, 200)), color=INK, lw=1.6)
    for c in np.linspace(-2.4, 2.4, 9):
        u = np.stack([np.full(400, c), s], 1)
        p = M.to_sphere(u)
        front, back = _split(p, view)
        tone, w = (RUST, 2.2) if abs(c - 0.6) < 0.01 else (BLUE, 1.1)
        axes[0].plot(*front.T, color=tone, lw=w)
        axes[0].plot(*back.T, color=tone, lw=w, alpha=0.25)
        axes[1].plot(*u.T, color=tone, lw=w)
        axes[2].plot(*M.from_south(p).T, color=tone, lw=w)
    for v, name in (((0, 0, 1), "$N$"), ((0, 0, -1), "$S$")):
        q = view @ np.array(v, float)
        axes[0].plot(q[0], q[1], "o", color=INK, ms=5)
        axes[0].text(q[0] + 0.07, q[1] + 0.06, name, fontsize=12)
    dots = [ax.plot([], [], "o", color=RUST, ms=9, zorder=9)[0] for ax in axes]
    axes[0].set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15))
    axes[0].set_axis_off()
    axes[1].set(xlim=(-3, 3), ylim=(-3, 3), xticks=[], yticks=[], xlabel="$\\varphi_1$")
    axes[2].set(xlim=(-1.5, 1.5), ylim=(-1.5, 1.5), xticks=[], yticks=[], xlabel="$\\varphi_2$")
    for ax in axes:
        ax.set_aspect("equal")

    def draw(k):
        u = np.array([0.6, np.tan(np.pi * ((k + 0.5) / 120 - 0.5))])
        p = M.to_sphere(u)
        q = view @ p
        dots[0].set_data([q[0]], [q[1]])
        dots[0].set_alpha(1 if q[2] > 0 else 0.35)
        dots[1].set_data([u[0]], [u[1]])
        w = M.from_south(p)
        dots[2].set_data([w[0]], [w[1]])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-checker",
    node=NODE,
    caption="Перехід між двома афінними картами проєктивної площини: $z_1=\\frac{1}{y_1}$, $z_2=\\frac{y_2}{y_1}$. Клітинки лишаються чотирикутниками з прямими сторонами, а вертикаль $y_1=0$ (іржава) іде в нескінченність; натомість пряма $z_1=0$ (синя) складається з точок, яких на лівій карті не було.",
)
def checker(rng):
    n = 700
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 4.0), layout="constrained")
    x, y = np.meshgrid(np.linspace(-3, 3, n), np.linspace(-3, 3, n))
    board = ListedColormap(["#fbfaf5", PALE])

    def tone(p):
        out = (np.floor(p[..., 0] / 0.75) + np.floor(p[..., 1] / 0.75)) % 2
        return np.where((abs(p[..., 0]) < 3) & (abs(p[..., 1]) < 3), out, np.nan)

    axes[0].imshow(tone(np.stack([x, y], -1)), extent=(-3, 3, -3, 3), origin="lower", cmap=board)
    axes[0].axvline(0, color=RUST, lw=2.4)
    with np.errstate(divide="ignore", invalid="ignore"):
        axes[1].imshow(
            tone(M.affine_change(np.stack([x, y], -1))),
            extent=(-3, 3, -3, 3),
            origin="lower",
            cmap=board,
        )
    axes[1].axvline(0, color=BLUE, lw=2.4)
    for c in (-2.25, 1.5):
        axes[0].plot([-3, 3], [c, c], color=GREEN, lw=2)
        axes[1].plot([-3, 3], [-3 * c, 3 * c], color=GREEN, lw=2)
    for ax, a, b in ((axes[0], "$y_1$", "$y_2$"), (axes[1], "$z_1$", "$z_2$")):
        ax.set(xlim=(-3, 3), ylim=(-3, 3), xticks=[], yticks=[], xlabel=a, ylabel=b)
    return fig


@figure(
    f"{NODE}-faces",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Три обличчя одного многовиду. Ліворуч точка сфери $a$ з одиничним дотичним вектором $b$ — елемент $T_1S^2$. Посередині тіло, закріплене в точці: його положення — матриця $(a,\\ b,\\ a\\times b)\\in SO(3)$. Праворуч той самий поворот у кулі «вісь, помножена на кут»: дійшовши до краю ($180°$), точка з'являється з протилежного боку, бо це $\\mathbb RP^3$.",
)
def faces(rng):
    view = _view(0.6, 0.45)
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.3), layout="constrained")
    ring = np.linspace(0, 2 * np.pi, 200)
    for ax in (axes[0], axes[2]):
        ax.plot(np.cos(ring), np.sin(ring), color=INK, lw=1.4)
        front, back = _split(np.stack([np.cos(ring), np.sin(ring), 0 * ring], 1), view)
        ax.plot(*front.T, color=GREY, lw=1)
        ax.plot(*back.T, color=GREY, lw=1, alpha=0.5)
    path = axes[0].plot([], [], color=BLUE, lw=1.4)[0]
    behind = axes[0].plot([], [], color=BLUE, lw=1.2, alpha=0.3)[0]
    point = axes[0].plot([], [], "o", color=BLUE, ms=8, zorder=9)[0]
    arrow = axes[0].plot([], [], color=RUST, lw=3, zorder=8)[0]
    box = np.array([[x, y, z] for x in (-0.75, 0.75) for y in (-0.5, 0.5) for z in (-0.16, 0.16)])
    sides = [
        ((0, 1, 3, 2), PALE),
        ((4, 5, 7, 6), BLUE),
        ((0, 1, 5, 4), PALE),
        ((2, 3, 7, 6), RUST),
        ((0, 2, 6, 4), PALE),
        ((1, 3, 7, 5), GOLD),
    ]
    parts = [axes[1].add_patch(Polygon([[0, 0]] * 4, fc=c, ec=INK, lw=1)) for _, c in sides]
    ball = axes[2].plot([], [], "o", color=PURPLE, ms=9, zorder=9)[0]
    trail = axes[2].plot([], [], color=PURPLE, lw=1.6)[0]
    for ax in axes:
        ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25))
        ax.set_aspect("equal")
        ax.set_axis_off()

    def state(t):
        n = np.array([0.6 + 0.25 * np.sin(2 * np.pi * t), 0.3 * np.cos(2 * np.pi * t), 0.75])
        n /= np.linalg.norm(n)
        r = M.from_quaternion(np.array([np.cos(np.pi * t), *(np.sin(np.pi * t) * n)]))
        angle = 2 * t if t <= 0.5 else 2 * t - 2
        return r, angle * n

    frames = 150
    runs = [state(k / frames) for k in range(frames)]
    places = np.array([r[:, 0] for r, _ in runs])
    dots = np.array([w for _, w in runs]) @ view.T
    dots = dots[:, :2]

    def draw(k):
        r, _ = runs[k]
        q, tip = view @ r[:, 0], view @ (r[:, 0] + 0.55 * r[:, 1])
        point.set_data([q[0]], [q[1]])
        point.set_alpha(1 if q[2] > 0 else 0.35)
        arrow.set_data([q[0], tip[0]], [q[1], tip[1]])
        arrow.set_alpha(1 if q[2] > 0 else 0.35)
        front, back = _split(places[: k + 1], view)
        path.set_data(*front.T)
        behind.set_data(*back.T)
        w = (box @ r.T) @ view.T
        depth = [w[list(i), 2].mean() for i, _ in sides]
        for (i, _), patch, d in zip(sides, parts, depth, strict=True):
            patch.set_xy(w[list(i), :2])
            patch.set_zorder(2 + d)
            patch.set_visible(d > 0)
        ball.set_data(dots[k : k + 1, 0], dots[k : k + 1, 1])
        a = dots[: k + 1].copy()
        if k >= 76:
            a = np.insert(a, 76, np.nan, axis=0)
        trail.set_data(a[:, 0], a[:, 1])
        return []

    return FuncAnimation(fig, draw, frames=frames)


@figure(
    f"{NODE}-cells",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Дві сітки на Землі. Ліворуч широта — довгота (крок $10°$): біля полюса комірки стискаються в голки. Праворуч атлас із шести карт — граней куба, кожна $12\\times12$: комірки майже однакові всюди, найбільша лише в $1{,}41$ раза більша за найменшу. Іржаві смуги — площа комірки: чим темніше, тим менша.",
)
def cells(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.2), layout="constrained")
    ring = np.linspace(0, 2 * np.pi, 200)

    def ball(lat, lon):
        return np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)

    e = np.linspace(0, 1, 5)
    quads, sizes = [[], []], [[], []]
    for i in range(18):
        for j in range(36):
            a, b = np.radians(-90 + 10 * i), np.radians(10 * j)
            h = np.radians(10)
            edge = np.concatenate(
                [
                    ball(a + 0 * e, b + h * e),
                    ball(a + h * e, b + h + 0 * e),
                    ball(a + h + 0 * e, b + h * (1 - e)),
                    ball(a + h * (1 - e), b + 0 * e),
                ]
            )
            quads[0].append(edge)
            sizes[0].append(np.cos(a + h / 2))
    n = 12
    for f in range(6):
        for i in range(n):
            for j in range(n):
                a, b, h = -1 + 2 * i / n, -1 + 2 * j / n, 2 / n
                edge = np.concatenate(
                    [
                        M.face_point(f, a + h * e, b + 0 * e),
                        M.face_point(f, a + h + 0 * e, b + h * e),
                        M.face_point(f, a + h * (1 - e), b + h + 0 * e),
                        M.face_point(f, a + 0 * e, b + h * (1 - e)),
                    ]
                )
                quads[1].append(edge)
                sizes[1].append(
                    float(M.face_density(a + h / 2, b + h / 2, "tangent")) / (np.pi / 4) ** 2
                )
    quads = [np.array(q) for q in quads]
    patches = []
    for ax, s in zip(axes, sizes, strict=True):
        patches.append(
            [
                ax.add_patch(
                    Polygon([[0, 0]] * 20, fc=plt.cm.YlOrBr(0.95 - 0.85 * v), ec=INK, lw=0.5)
                )
                for v in s
            ]
        )
        ax.plot(np.cos(ring), np.sin(ring), color=INK, lw=1.6)
        ax.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05))
        ax.set_aspect("equal")
        ax.set_axis_off()

    def draw(k):
        view = _view(np.pi / 2 * k / 60, 0.75)
        for q, ps in zip(quads, patches, strict=True):
            w = q @ view.T
            show = w[..., 2].mean(1) > 0.02
            for p, v, on in zip(ps, w, show, strict=True):
                p.set_visible(bool(on))
                if on:
                    p.set_xy(v[:, :2])
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-linkage",
    node=NODE,
    kind="webp",
    fps=15,
    caption="П'ять однакових ланок на шарнірах, одну закріплено. Кути двох сусідніх ланок — точка тора (праворуч, протилежні краї квадрата склеєно). У сірій зоні кінці задалеко. Решта — два аркуші: останній шарнір зігнутий назовні (синій) або всередину (іржавий). На межі сірої зони ланки випрямлені, і можна перейти на інший аркуш.",
)
def linkage(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.2), layout="constrained")
    n = 500
    g = np.linspace(0, 2 * np.pi, n)
    a, b = np.meshgrid(g, g, indexing="xy")
    d = M.gap(a, b)
    axes[1].contourf(g, g, d, levels=[2, 5], colors=[PALE])
    axes[1].contour(g, g, d, levels=[2], colors=[INK], linewidths=1.4)
    axes[1].plot(
        [np.pi / 3, 5 * np.pi / 3],
        [2 * np.pi / 3, 4 * np.pi / 3],
        "o",
        mfc="none",
        mec=GREEN,
        ms=9,
        mew=2,
    )
    axes[1].set(
        xlim=(0, 2 * np.pi),
        ylim=(0, 2 * np.pi),
        xticks=[0, np.pi, 2 * np.pi],
        xticklabels=["$0$", "$\\pi$", "$2\\pi$"],
        yticks=[0, np.pi, 2 * np.pi],
        yticklabels=["$0$", "$\\pi$", "$2\\pi$"],
        xlabel="$\\alpha$",
        ylabel="$\\beta$",
    )
    axes[1].set_aspect("equal")
    p, way = np.radians([108, 72]), np.array([1.0, 0.45])

    def edge(sign):
        s = np.linspace(0, 6, 1200)
        k = int(np.argmax(M.gap(*(p[:, None] + sign * way[:, None] * s)) > 2))
        return sign * brentq(lambda v: M.gap(*(p + sign * v * way)) - 2, s[k - 1], s[k])

    hi, lo = edge(1), edge(-1)
    line = (p + np.linspace(lo, hi, 600)[:, None] * way) % (2 * np.pi)
    line[1:][np.abs(np.diff(line, axis=0)).max(axis=1) > 1] = np.nan
    axes[1].plot(*line.T, color=GREY, lw=1.6)
    bars = axes[0].plot([], [], "o-", lw=5, ms=11, mec=INK, mew=1.4, color=BLUE)[0]
    axes[0].plot([0, 1], [0, 0], color=INK, lw=6, zorder=5)
    dot = axes[1].plot([], [], "o", ms=11, zorder=9)[0]
    axes[0].set(xlim=(-1.5, 2.5), ylim=(-1.6, 2.1))
    axes[0].set_aspect("equal")
    axes[0].set_axis_off()

    def draw(k):
        t = 2 * np.pi * (k + 0.5) / 140
        s = (hi + lo) / 2 + (hi - lo) / 2 * np.cos(t)
        a, b = p + s * way
        sheet = 1 if np.sin(t) > 0 else -1
        q = M.linkage(a, b, sheet)
        bars.set_data(*np.concatenate([q, q[:1]]).T)
        tone = BLUE if sheet > 0 else RUST
        bars.set_color(tone)
        dot.set_data([a % (2 * np.pi)], [b % (2 * np.pi)])
        dot.set_color(tone)
        return []

    return FuncAnimation(fig, draw, frames=140)


@figure(
    f"{NODE}-sensor",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Ліворуч атрактор Лоренца в координатах $(x,y,z)$. Посередині відновлений з одного запису $x$: точка — $(x(t),\\ x(t-\\tau),\\ x(t-2\\tau))$. Форма викривлена, але це те саме, без нових самоперетинів. Праворуч похибка прогнозу за аналогами залежно від кількості затримок $m$.",
)
def sensor(rng):
    err = [M.forecast_error(M.record(12_000)[:, 0], m, 2, 6) for m in range(1, 7)]
    fine = M.record(5000, 0.01)
    lag = 10
    d = M.delays(fine[:, 0], 3, lag)
    truth = fine[2 * lag :]
    fig = plt.figure(figsize=(9.4, 3.5))
    a3 = [
        fig.add_axes([0.0 + 0.36 * k, 0, 0.36, 1], projection="3d", computed_zorder=False)
        for k in range(2)
    ]
    tone = plt.cm.viridis(np.clip(truth[:, 2] / 48, 0, 1))
    for ax, p in zip(a3, (truth, d), strict=True):
        q = (p - p.mean(0)) / abs(p - p.mean(0)).max(0)
        for i in range(0, len(q) - 26, 25):
            ax.plot(*q[i : i + 26].T, color=tone[i], lw=0.8)
        ax.set(xlim=(-0.8, 0.8), ylim=(-0.8, 0.8), zlim=(-0.8, 0.8))
        ax.set_box_aspect((1, 1, 1), zoom=1.05)
        ax.set_axis_off()
    ax = fig.add_axes([0.81, 0.2, 0.17, 0.66])
    ax.plot(range(1, 7), err, "o-", color=RUST, lw=2)
    ax.set(
        yscale="log",
        xlim=(0.6, 6.4),
        ylim=(0.015, 1),
        xticks=[1, 2, 3, 4, 5, 6],
        yticks=[0.1, 1],
        yticklabels=["$0{,}1$", "$1$"],
        xlabel="$m$",
    )
    ax.set_title("похибка", fontsize=10)

    def draw(k):
        for j, p in enumerate(a3):
            p.view_init(16 + 8 * j, -60 + 360 * k / 120)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-codes",
    node=NODE,
    caption="Та сама гладка регресія вчить поворот у трьох кодах. По горизонталі похибка кута, по вертикалі частка тестів з більшою похибкою. Ейлерові кути й кватерніон мають розриви, тому лишається хвіст помилок до $180°$. Шість чисел (два стовпці матриці) — неперервний код, хвоста немає.",
)
def codes(rng):
    fig, ax = plt.subplots(figsize=(6.8, 3.8), layout="constrained")
    for kind, tone, name in (
        ("euler", RUST, "кути Ейлера"),
        ("quaternion", GOLD, "кватерніон"),
        ("six", BLUE, "шість чисел"),
    ):
        e = np.sort(M.learn(kind))
        ax.plot(np.maximum(e, 1e-3), 1 - np.arange(len(e)) / len(e), color=tone, lw=2.4, label=name)
    ax.set(
        xscale="log",
        yscale="log",
        xlim=(0.1, 200),
        ylim=(3e-4, 1.3),
        xlabel="похибка, градуси",
        xticks=[0.1, 1, 10, 100],
        xticklabels=["$0{,}1$", "$1$", "$10$", "$100$"],
        yticks=[1e-3, 1e-2, 1e-1, 1],
        yticklabels=["$0{,}1\\,\\%$", "$1\\,\\%$", "$10\\,\\%$", "$100\\,\\%$"],
    )
    ax.legend(frameon=False, loc="lower left")
    return fig
