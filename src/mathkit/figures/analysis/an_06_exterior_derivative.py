"""Т. 2, гл. VI §4 Шварца (с. 128–150) — зовнішній диференціал: дивергенція як зміна площі, ротор як обертання,
багатозначний кут, калібрування, монополь Дірака, контактні площини й паркування."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from scipy.linalg import expm

from mathkit.core import exterior_derivative as D
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.06.04"
GREY = "#bbbbbb"


@figure(
    f"{NODE}-divergence",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дивергенція — швидкість, з якою росте об'єм краплі, що тече разом із полем, поділена на сам об'єм. Ліворуч div v > 0: пляма розпливається. Посередині div v = 0: пляму витягує, але площа та сама — рідина нестислива. Праворуч div v < 0: пляма стискається. Під рисунками — відношення площі до початкової.",
)
def divergence(rng):
    mats = [
        np.array([[0.5, -0.4], [0.4, 0.3]]),
        np.array([[0.65, 0.35], [0.35, -0.65]]),
        np.array([[-0.45, -0.7], [0.7, -0.35]]),
    ]
    fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.8), layout="constrained")
    t = np.linspace(0, 2 * np.pi, 121)
    blob = np.array([0.55 + 0.42 * np.cos(t) * (1 + 0.15 * np.cos(3 * t)), 0.25 + 0.42 * np.sin(t)])
    x, y = np.meshgrid(np.linspace(-1.6, 1.6, 8), np.linspace(-1.6, 1.6, 8))
    arts = []
    for ax, m, name in zip(axs, mats, ("> 0", "= 0", "< 0"), strict=True):
        v = np.tensordot(m, np.stack([x, y]), axes=1)
        ax.quiver(x, y, *v, color=GREY, scale=19, width=0.006)
        ax.fill(*blob, facecolor="none", edgecolor=GREY, lw=1.2, ls=(0, (4, 3)))
        (f,) = ax.fill(*blob, color=BLUE, alpha=0.7, lw=0)
        ax.set(
            xlim=(-2.1, 2.1),
            ylim=(-2.1, 2.1),
            aspect="equal",
            title=rf"$\mathrm{{div}}\,v\,{name[0]}\,0$",
        )
        ax.set_axis_off()
        arts.append((f, ax.text(0, -2.1, "", ha="center", fontsize=13, color=INK)))
    n = 80

    def update(k):
        s = 1.1 * math.sin(math.pi * k / n) ** 2
        for (f, txt), m in zip(arts, mats, strict=True):
            f.set_xy((expm(s * m) @ blob).T)
            txt.set_text(f"{math.exp(s * np.trace(m)):.2f}".replace(".", ","))
        return [a for p in arts for a in p]

    return FuncAnimation(fig, update, frames=n, interval=66)


@figure(
    f"{NODE}-curl",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 3: ротор — подвоєна кутова швидкість маленького поплавця. Ліворуч вода крутиться як тверде тіло: поплавець обертається. Посередині вихор зі швидкістю 1/r: поплавець так само ходить по колу, але весь час дивиться в один бік — ротор нуль. Праворуч течія зсуву: лінії току прямі, а поплавець крутиться.",
)
def curl(rng):
    fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.8), layout="constrained")
    c = np.linspace(0, 2 * np.pi, 121)
    for ax in axs[:2]:
        for r in (0.5, 0.9, 1.3, 1.7):
            ax.plot(r * np.cos(c), r * np.sin(c), color=GREY, lw=0.8)
        ax.plot([0], [0], "o", color=GREY, ms=4)
    ys = np.linspace(-1.5, 1.5, 9)
    axs[2].quiver(
        np.zeros(9) - 0.55 * ys,
        ys,
        1.1 * ys,
        0 * ys,
        color=GREY,
        angles="xy",
        scale_units="xy",
        scale=1,
        width=0.007,
    )
    arts = []
    for ax, name in zip(axs, (r"$v=\omega r$", "$v=1/r$", "$v=y$"), strict=True):
        ax.set(xlim=(-2.0, 2.0), ylim=(-2.0, 2.0), aspect="equal", title=name)
        ax.set_axis_off()
        arms = [ax.plot([], [], color=col, lw=4, solid_capstyle="round")[0] for col in (RUST, BLUE)]
        arts.append((arms, ax.plot([], [], "o", color=INK, ms=6)[0]))
    n = 100

    def place(i, pos, ang):
        arms, dot = arts[i]
        for j, arm in enumerate(arms):
            d = 0.3 * np.array([math.cos(ang + j * np.pi / 2), math.sin(ang + j * np.pi / 2)])
            arm.set_data(
                [pos[0] - d[0] * (j == 0) * 0.35 - d[0] * (j == 1), pos[0] + d[0]],
                [pos[1] - d[1] * (j == 0) * 0.35 - d[1] * (j == 1), pos[1] + d[1]],
            )
        dot.set_data([pos[0]], [pos[1]])

    def update(k):
        a = 2 * np.pi * k / n
        place(0, (1.3 * math.cos(a), 1.3 * math.sin(a)), a)
        place(1, (1.3 * math.cos(a), 1.3 * math.sin(a)), 0)
        s = 2 * k / n - 1
        place(2, (1.7 * s, 0.75), -np.pi * k / n)
        return [x for arms, dot in arts for x in (*arms, dot)]

    return FuncAnimation(fig, update, frames=n, interval=66)


@figure(
    f"{NODE}-angle",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Форма dφ замкнена на площині без точки, але первісної там не має. Спробуймо побудувати графік первісної: це гвинтова поверхня. Кожен обхід початку координат піднімає на 2π, тож на дні й на другому поверсі — «та сама» точка площини з різними значеннями. Над кожним малим кружечком поверхня розпадається на окремі листи, і там первісна є.",
)
def angle(rng):
    fig = plt.figure(figsize=(5.8, 5.6))
    ax = fig.add_axes((-0.25, -0.22, 1.5, 1.45), projection="3d", computed_zorder=False)
    t = np.linspace(0, 4 * np.pi, 97)
    r = np.linspace(0.18, 1, 7)
    tt, rr = np.meshgrid(t, r)
    ax.plot_surface(
        rr * np.cos(tt),
        rr * np.sin(tt),
        tt / 5,
        color=BLUE,
        alpha=0.55,
        edgecolor="white",
        linewidth=0.25,
        rcount=7,
        ccount=97,
    )
    ax.plot(np.cos(t), np.sin(t), t / 5, color=INK, lw=1.4)
    c = np.linspace(0, 2 * np.pi, 80)
    ax.plot(np.cos(c), np.sin(c), 0 * c - 0.7, color=GREY, lw=1.2)
    ax.plot([0], [0], [-0.7], "o", color=INK, ms=5)
    (dot,) = ax.plot([], [], [], "o", color=RUST, ms=11, zorder=9)
    (low,) = ax.plot([], [], [], "o", color=RUST, ms=8, zorder=9)
    (lift,) = ax.plot([], [], [], color=RUST, lw=1.1, ls=(0, (4, 3)), zorder=8)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-0.7, 2.5))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1.35), zoom=0.72)
    ax.view_init(elev=24, azim=-60)
    n = 110

    def update(k, _t):
        a = 4 * np.pi * k / n
        x, y, z = 0.8 * math.cos(a), 0.8 * math.sin(a), a / 5
        dot.set_data_3d([x], [y], [z])
        low.set_data_3d([x], [y], [-0.7])
        lift.set_data_3d([x, x], [y, y], [-0.7, z])

    return spin(fig, frames=n, sweep=50, rock=True, update=update)


@figure(
    f"{NODE}-gauges",
    node=NODE,
    caption="До задачі 2: три первісні однієї й тієї самої форми B dx ∧ dy, тобто три векторні потенціали сталого магнітного поля. Ліворуч — потенціал, який дає доведення теореми Пуанкаре з книги (калібрування Ландау), праворуч — інтегрування вздовж променів (симетричне). Посередині — середнє арифметичне. Різниця будь-яких двох — диференціал функції.",
)
def gauges(rng):
    fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.7), layout="constrained")
    x, y = np.meshgrid(np.linspace(-1.6, 1.6, 9), np.linspace(-1.6, 1.6, 9))
    a, b = np.stack([0 * x, x]), np.stack([-y / 2, x / 2])
    for ax, v, name, col in zip(
        axs,
        (a, (a + b) / 2, b),
        (r"$x\,dy$", r"$\frac{1}{4}(3x\,dy-y\,dx)$", r"$\frac{1}{2}(x\,dy-y\,dx)$"),
        (RUST, INK, BLUE),
        strict=True,
    ):
        ax.quiver(x, y, *v, color=col, scale=15, width=0.007)
        ax.set(xlim=(-1.95, 1.95), ylim=(-1.95, 1.95), aspect="equal", title=name)
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-monopole",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 2: магнітний монополь. Поле (сірі промені) замкнене, але потенціалу на всьому просторі без точки не має. Потенціал Дірака (1 − cos θ)dφ крутиться навколо осі: біля північного полюса він зникає, а до південного циркуляція зростає до 4π — і на нижній півосі ламається. Уся ця особливість — «струна Дірака» (руда).",
)
def monopole(rng):
    fig = plt.figure(figsize=(5.8, 5.6))
    ax = fig.add_axes((-0.25, -0.25, 1.5, 1.5), projection="3d", computed_zorder=False)
    u = np.linspace(0, 2 * np.pi, 61)
    for t in np.linspace(0, np.pi, 9)[1:-1]:
        ax.plot(np.sin(t) * np.cos(u), np.sin(t) * np.sin(u), np.cos(t) + 0 * u, color=GREY, lw=0.6)
    gold = math.pi * (3 - math.sqrt(5))
    for i in range(26):
        z = 1 - 2 * (i + 0.5) / 26
        q = math.sqrt(1 - z * z)
        p = np.array([q * math.cos(gold * i), q * math.sin(gold * i), z])
        ax.plot(*np.outer(p, [0.12, 1.45]), color=GREY, lw=0.9)
    ax.plot([0, 0], [0, 0], [0, -1.6], color=RUST, lw=3.4, zorder=6)
    ax.plot([0], [0], [0], "o", color=INK, ms=11, zorder=7)
    for t in np.linspace(0, np.pi, 7)[1:-1]:
        for p in np.linspace(0, 2 * np.pi, 12, endpoint=False):
            x = np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)])
            v = 0.2 * D.dirac_potential(x)
            if np.linalg.norm(v) < 0.012:
                continue
            ax.quiver(*x, *v, color=BLUE, lw=1.7, arrow_length_ratio=0.35, zorder=5)
    ax.set(xlim=(-1.35, 1.35), ylim=(-1.35, 1.35), zlim=(-1.35, 1.35))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=0.78)
    ax.view_init(elev=12, azim=0)
    return spin(fig, frames=96, sweep=360)


@figure(
    f"{NODE}-contact",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Форма dz − y dx задає в кожній точці площину. Чи є поверхня, дотична до всіх цих площин? Ні: площини закручуються вздовж осі y, і ω ∧ dω ≠ 0 саме це й означає. Тому, рухаючись лише вздовж площин (руда крива), можна піднятися: обійшли петлю в горизонтальній проєкції — і опинились вище, рівно на площу петлі.",
)
def contact(rng):
    fig = plt.figure(figsize=(6.0, 5.4))
    ax = fig.add_axes((-0.25, -0.25, 1.5, 1.5), projection="3d", computed_zorder=False)
    quads = []
    for x in np.linspace(-1.4, 1.4, 5):
        for y in np.linspace(-1.4, 1.4, 6):
            s = 0.2
            q = np.array([[-s, -s], [s, -s], [s, s], [-s, s]]) * [1 / math.hypot(1, y), 1]
            quads.append([(x + a, y + b, y * a) for a, b in q])
    ax.add_collection3d(
        Poly3DCollection(quads, facecolor=BLUE, alpha=0.45, edgecolor="white", lw=0.6, zorder=2)
    )
    t = np.linspace(0, 2 * np.pi, 161)
    r = 0.75
    x, y = -r * np.cos(t), r * np.sin(t)
    z = np.concatenate([[0], np.cumsum((y[1:] + y[:-1]) / 2 * np.diff(x))])
    ax.plot(x, y, 0 * t, color=GREY, lw=1.2, ls=(0, (4, 3)), zorder=3)
    (path,) = ax.plot([], [], [], color=RUST, lw=2.8, zorder=6)
    (dot,) = ax.plot([], [], [], "o", color=RUST, ms=9, zorder=7)
    (lift,) = ax.plot([x[0]] * 2, [y[0]] * 2, [0, 0], color=INK, lw=1.4, zorder=5)
    ax.set(xlim=(-1.5, 1.5), ylim=(-1.5, 1.5), zlim=(-0.7, 2.3))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=0.8)
    ax.view_init(elev=26, azim=-62)
    n = 100

    def update(k, _t):
        m = min(160, int(165 * k / (0.85 * n)))
        path.set_data_3d(x[: m + 1], y[: m + 1], z[: m + 1])
        dot.set_data_3d([x[m]], [y[m]], [z[m]])
        lift.set_data_3d([x[0]] * 2, [y[0]] * 2, [0, z[m] if m == 160 else 0])

    return spin(fig, frames=n, sweep=46, rock=True, update=update)


@figure(
    f"{NODE}-task-parking",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 5: паралельне паркування. Машина не може рухатись убік — колеса не ковзають. Але чотири дозволені рухи (вперед, повернутись, назад, вирівнятись) дають чистий зсув убік. Два такі цикли — і машина біля бордюру. Те, що це можливо, записано в нерівності ω ∧ dω ≠ 0.",
)
def task_parking(rng):
    fig, ax = plt.subplots(figsize=(7.4, 4.2), layout="constrained")
    ax.axhspan(-1.3, -0.9, color=GREY, alpha=0.45, lw=0)
    car = np.array([[-0.62, -0.27], [0.62, -0.27], [0.62, 0.27], [-0.62, 0.27]])
    nose = np.array([[0.22, -0.2], [0.42, -0.2], [0.42, 0.2], [0.22, 0.2]])
    for cx in (-1.95, 2.6):
        ax.add_patch(plt.Polygon(np.add(car, (cx, -0.3)), color=GREY, lw=0))
    one = D.parking(0.42, 16)[::-1]
    q = np.concatenate([one, one + one[-1] - one[0]])
    q = q + np.array([0.05, -0.3, 0]) - q[-1]
    (trace,) = ax.plot([], [], color=RUST, lw=1.6)
    body = ax.add_patch(plt.Polygon(car, color=BLUE, lw=0))
    glass = ax.add_patch(plt.Polygon(nose, color="white", lw=0))
    ax.set(xlim=(-2.7, 3.3), ylim=(-1.3, 1.1), aspect="equal")
    ax.set_axis_off()
    n = len(q) + 16

    def update(k):
        m = min(k, len(q) - 1)
        c, s = math.cos(q[m, 2]), math.sin(q[m, 2])
        r = np.array([[c, s], [-s, c]])
        body.set_xy(car @ r + q[m, :2])
        glass.set_xy(nose @ r + q[m, :2])
        trace.set_data(q[: m + 1, 0], q[: m + 1, 1])
        return body, glass, trace

    return FuncAnimation(fig, update, frames=n, interval=66)
