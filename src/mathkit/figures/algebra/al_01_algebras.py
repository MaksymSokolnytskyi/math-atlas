"""Гл. 1 §7 Вінберга — алгебри: таблиці множення базису (ℂ, векторний добуток, ℍ, 𝔽₄),
неасоціативність векторного добутку, некомутативність кватерніонів як поворотів, slerp і подвійне
накриття; застосування — повороти в графіці й робототехніці."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import linear as L
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.01.07"


def _table_ax(ax, alg, title):
    """Таблиця множення базису: клітинка (i, j) — eᵢeⱼ; колір — знак."""
    n = alg.dim
    names = alg.names
    sign = np.zeros((n, n))
    labels = [["" for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            v = alg.table[i][j]
            nz = [(k, c) for k, c in enumerate(v) if c]
            if not nz:
                labels[i][j] = "0"
                continue
            parts = []
            for k, c in nz:
                s = "−" if c < 0 else ("+" if parts else "")
                parts.append(f"{s}{names[k]}")
            labels[i][j] = "".join(parts)
            sign[i, j] = 1 if nz[0][1] > 0 else -1
    ax.imshow(sign, cmap="RdBu", vmin=-2.2, vmax=2.2)
    for i in range(n):
        for j in range(n):
            ax.text(j, i, labels[i][j], ha="center", va="center", fontsize=12)
    ax.set_xticks(range(n), names)
    ax.set_yticks(range(n), names)
    ax.xaxis.tick_top()
    ax.set_title(title, pad=24)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)


@figure(
    f"{NODE}-tables",
    node=NODE,
    caption="Алгебра повністю задається таблицею множення базисних векторів (с. 39–40): ab = Σ aᵢbⱼ(eᵢeⱼ). Рядок — лівий множник, стовпчик — правий; синій — «+», червоний — «−». ℂ над ℝ (приклад 4) — таблиця симетрична, тож алгебра комутативна. Векторний добуток (приклад 5) — антисиметрична з нулями на діагоналі. Кватерніони ℍ (приклад 6) — асоціативна, але ij = k, ji = −k. 𝔽₄ над ℤ₂ (задача 2) — α² = 1 + α.",
)
def tables(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15, 4.2), gridspec_kw={"width_ratios": [2, 3, 4, 2]})
    for ax, (alg, title) in zip(
        axs,
        [
            (L.complex_algebra(), "$\\mathbb{C}$ над $\\mathbb{R}$"),
            (L.cross_algebra(), "$(E^3, \\times)$"),
            (L.quaternions(), "$\\mathbb{H}$ над $\\mathbb{R}$"),
            (L.gf4_algebra(), "$\\mathbb{F}_4$ над $\\mathbb{Z}_2$"),
        ],
        strict=True,
    ):
        _table_ax(ax, alg, title)
    return fig


def _arrow3(ax, v, color, label=None, lw=2.2):
    ax.quiver(0, 0, 0, *v, color=color, lw=lw, arrow_length_ratio=0.12)
    if label:
        ax.text(*(1.12 * np.asarray(v, float)), label, color=color, fontsize=12)


def _axes3(ax, lim=1.2):
    for v in np.eye(3):
        ax.plot(*np.c_[-lim * v, lim * v], color=FAINT, lw=0.6)
    ax.set(xlim=(-lim, lim), ylim=(-lim, lim), zlim=(-lim, lim))
    ax.set_box_aspect((1, 1, 1))
    ax.set_axis_off()
    ax.view_init(elev=22, azim=35)


@figure(
    f"{NODE}-cross-nonassoc",
    node=NODE,
    caption="Векторний добуток не асоціативний. Ліворуч: (i × i) × j = 0 × j = 0 — перший добуток уже нульовий. Праворуч: i × (i × j) = i × k = −j. Замість асоціативності виконується тотожність Якобі a × (b × c) + b × (c × a) + c × (a × b) = 0. Разом з антикомутативністю вона робить (E³, ×) алгеброю Лі — тією самою, що описує нескінченно малі повороти.",
)
def cross_nonassoc(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(10, 4.6))
    i, j, k = np.eye(3)
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    _axes3(ax)
    _arrow3(ax, i, BLUE, "$i$")
    _arrow3(ax, j, GREEN, "$j$")
    ax.scatter([0], [0], [0], color=RUST, s=50)
    ax.text(0.1, -0.3, -0.35, "$(i\\times i)\\times j = 0$", color=RUST)
    ax = fig.add_subplot(1, 2, 2, projection="3d")
    _axes3(ax)
    _arrow3(ax, i, BLUE, "$i$")
    _arrow3(ax, j, GREEN, "$j$")
    _arrow3(ax, k, PURPLE, "$i\\times j = k$")
    _arrow3(ax, -j, RUST, "$i\\times k = -j$")
    return fig


def _box_edges(q):
    """Ребра «цеглини» 1 × 0.6 × 0.3, поверненої одиничним кватерніоном q."""
    s = np.array([1.0, 0.6, 0.3]) / 2
    corners = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) * s
    rot = L.quat_rotate(np.broadcast_to(q, (8, 4)), corners)
    edges = []
    for a in range(8):
        for b in range(a + 1, 8):
            if np.sum(np.abs(corners[a] - corners[b]) > 1e-9) == 1:
                edges.append((rot[a], rot[b]))
    return edges


@figure(
    f"{NODE}-noncommutative",
    node=NODE,
    caption="Некомутативність ℍ має геометричний сенс: одиничні кватерніони — це повороти простору (v ↦ q v q̄), а добуток — композиція поворотів. Повернімо цеглину на 90° навколо осі x, потім навколо y (ліворуч), і в протилежному порядку (праворуч): результати різні. У кватерніонах це qᵧqₓ ≠ qₓqᵧ, а ij = −ji — граничний випадок того самого.",
)
def noncommutative(rng: np.random.Generator) -> plt.Figure:
    qx = L.axis_angle_quat([1, 0, 0], np.pi / 2)
    qy = L.axis_angle_quat([0, 1, 0], np.pi / 2)
    fig = plt.figure(figsize=(10, 4.6))
    for n, (q, title) in enumerate(
        [
            (L.quat_mul(qy, qx), "спочатку $x$, потім $y$"),
            (L.quat_mul(qx, qy), "спочатку $y$, потім $x$"),
        ]
    ):
        ax = fig.add_subplot(1, 2, n + 1, projection="3d")
        _axes3(ax, 0.62)
        for a, b in _box_edges(np.array([1.0, 0, 0, 0])):
            ax.plot(*np.c_[a, b], color=FAINT, lw=1)
        for a, b in _box_edges(q):
            ax.plot(*np.c_[a, b], color=BLUE, lw=2)
        tip = L.quat_rotate(q, np.array([0.5, 0, 0]))
        ax.quiver(0, 0, 0, *tip, color=RUST, lw=2, arrow_length_ratio=0.2)
        ax.set_title(title)
    return fig


@figure(
    f"{NODE}-slerp-anim",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Робототехніка й графіка: інтерполяція поворотів. Одиничні кватерніони лежать на тривимірній сфері S³. Сферична інтерполяція (slerp) між двома орієнтаціями — рух по дузі великого кола з постійною кутовою швидкістю. Синя цеглина обертається за slerp, сіра — за наївною лінійною інтерполяцією кутів Ейлера. Траєкторії кінця осі (праворуч) різні: кути Ейлера дають «кривий» шлях і нерівномірну швидкість.",
)
def slerp_anim(rng: np.random.Generator) -> FuncAnimation:
    e0, e1 = np.array([0.0, 0.0, 0.0]), np.array([2.4, 1.0, -0.6])  # кути Ейлера (z, y, x)

    def euler_q(e):
        qz = L.axis_angle_quat([0, 0, 1], e[0])
        qy = L.axis_angle_quat([0, 1, 0], e[1])
        qx = L.axis_angle_quat([1, 0, 0], e[2])
        return L.quat_mul(L.quat_mul(qz, qy), qx)

    q0, q1 = euler_q(e0), euler_q(e1)
    ts = np.linspace(0, 1, 45)
    tip = np.array([0.5, 0, 0])
    path_s = np.array([L.quat_rotate(L.slerp(q0, q1, t), tip) for t in ts])
    path_e = np.array([L.quat_rotate(euler_q((1 - t) * e0 + t * e1), tip) for t in ts])
    fig = plt.figure(figsize=(6.4, 5.6))
    ax = fig.add_subplot(projection="3d")
    frames = np.r_[np.zeros(5, int), np.arange(len(ts)), np.full(10, len(ts) - 1)]

    def update(n):
        ax.clear()
        _axes3(ax, 0.8)
        t = ts[n]
        for q, color, lw in [(euler_q((1 - t) * e0 + t * e1), "#999999", 1.2),
                             (L.slerp(q0, q1, t), BLUE, 2.2)]:  # fmt: skip
            for a, b in _box_edges(q):
                ax.plot(*np.c_[a, b], color=color, lw=lw)
        ax.plot(*path_s.T, color=BLUE, lw=1, ls="--")
        ax.plot(*path_e.T, color="#999999", lw=1, ls="--")
        ax.text2D(0.02, 0.95, "slerp", color=BLUE, transform=ax.transAxes)
        ax.text2D(0.02, 0.89, "кути Ейлера", color="#777777", transform=ax.transAxes)

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-double-cover",
    node=NODE,
    caption="Подвійне накриття. Поворот на кут θ навколо осі u задають два кватерніони: q = cos(θ/2) + sin(θ/2)·u і −q. Компоненти q при θ від 0 до 4π (ліворуч) мають період 4π, хоча самі повороти мають період 2π: при θ = 2π маємо q = −1, і це тотожний поворот. Праворуч — та сама картина на колі. Тому мережі, що передбачають орієнтацію (оцінка пози, SLAM), мусять ототожнювати q і −q у функції втрат: наприклад, 1 − ⟨q, q̂⟩².",
)
def double_cover(rng: np.random.Generator) -> plt.Figure:
    th = np.linspace(0, 4 * np.pi, 400)
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 3.8), gridspec_kw={"width_ratios": [2.2, 1]})
    ax = axs[0]
    ax.plot(th, np.cos(th / 2), color=BLUE, label="$w = \\cos(\\theta/2)$")
    ax.plot(th, np.sin(th / 2), color=RUST, label="коеф. при $u$: $\\sin(\\theta/2)$")
    for x in (2 * np.pi, 4 * np.pi):
        ax.axvline(x, color=FAINT, ls="--")
    ax.set_xticks([0, np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi],
                  ["0", "$\\pi$", "$2\\pi$", "$3\\pi$", "$4\\pi$"])  # fmt: skip
    ax.annotate("$q=-1$: той самий поворот, що й $q=1$", (2 * np.pi, -1), (2.3 * np.pi, -0.6),
                arrowprops={"arrowstyle": "->", "color": INK})  # fmt: skip
    ax.set(xlabel="кут повороту $\\theta$")
    ax.legend(frameon=False, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    ax = axs[1]
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color=FAINT)
    for th0, c in [(np.pi / 3, GREEN)]:
        for s in (1, -1):
            w, v = s * np.cos(th0 / 2), s * np.sin(th0 / 2)
            ax.plot([w], [v], "o", color=c, ms=8)
            ax.text(1.15 * w - 0.1, 1.15 * v, "$q$" if s > 0 else "$-q$", color=c)
    ax.plot([-1, 1], [0, 0], color=FAINT, lw=0.5)
    ax.plot([0, 0], [-1, 1], color=FAINT, lw=0.5)
    ax.set(aspect="equal")
    ax.axis("off")
    return fig
