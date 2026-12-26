"""Гл. IV §10 Шварца (с. 760–777) — n-площа й поверхневі інтеграли: дотичні паралелограми на торі
(IV, 10; 29)–(30) (обертова webp), «чобіт» Шварца — вписані многогранники не наближають площу (webp),
пояси Архімеда на сфері (40) (webp), тілесний кут як площа проєкції (45)–(48) (webp),
шари між рівнями функції й теорема 108 (56); задача — вікно Вівіані (webp)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import surface_integrals as S
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.10"
GREY = "#bbbbbb"


def _patches(psi, us, vs):
    """Чотирикутні клітинки поверхні psi на сітці us × vs."""
    P = np.array([[psi([u, v]) for v in vs] for u in us])
    n, m = len(us) - 1, len(vs) - 1
    return [
        [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]] for i in range(n) for j in range(m)
    ]


def _clean3d(ax, lim, zlim=None, zoom=1.2):
    zlim = zlim or lim
    ax.set(xlim=lim, ylim=lim, zlim=zlim)
    ax.set_box_aspect((1, 1, (zlim[1] - zlim[0]) / (lim[1] - lim[0])), zoom=zoom)
    ax.set_axis_off()


@figure(
    f"{NODE}-surface-tiles",
    node=NODE,
    caption="Означення (IV, 10; 29)–(30) на торі. Прямокутник du × dv у площині параметрів переходить «майже» в паралелограм на векторах ∂Ψ/∂u·du (рудий) і ∂Ψ/∂v·dv (синій), площа якого D(u)du dv. Колір клітинок — густина D: зовні тора клітинки більші, всередині менші, хоча в площині параметрів вони однакові. Сума площ прямує до ∫D du = 4π²Rr.",
    kind="webp",
    fps=12,
)
def surface_tiles(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(7.6, 6.0))
    ax = fig.add_subplot(projection="3d", computed_zorder=True)
    fig.subplots_adjust(0, 0, 1, 0.92)
    psi = S.torus_chart(2.0, 0.8)
    us, vs = np.linspace(0, 2 * np.pi, 37), np.linspace(0, 2 * np.pi, 19)
    cells = _patches(psi, us, vs)
    dens = np.array([S.area_density(psi, [u, v]) for u in us[:-1] for v in vs[:-1] + 0.17])
    cols = plt.get_cmap("viridis")((dens - dens.min()) / np.ptp(dens))
    marks = [(a, 0.75) for a in np.linspace(0, 2 * np.pi, 5)[:-1]]

    def update(fr):
        ax.clear()
        ax.add_collection3d(
            Poly3DCollection(cells, facecolors=cols, edgecolor="white", lw=0.25, alpha=0.55)
        )
        for a, b in marks:
            x = psi([a, b])
            J = np.asarray(S.jacobian(psi, np.array([a, b]), 1e-5))
            p, q = 0.4 * J[:, 0], 0.9 * J[:, 1]
            ax.add_collection3d(
                Poly3DCollection(
                    [[x, x + p, x + p + q, x + q]],
                    facecolor=GOLD,
                    edgecolor=INK,
                    lw=0.9,
                    alpha=0.85,
                )
            )
            ax.quiver(*x, *p, color=RUST, lw=2.2, arrow_length_ratio=0.18)
            ax.quiver(*x, *q, color=BLUE, lw=2.2, arrow_length_ratio=0.18)
        _clean3d(ax, (-2.9, 2.9), (-1.45, 1.45), zoom=1.3)
        ax.view_init(elev=38, azim=1.5 * fr)
        ax.set_title(r"$dS=\sqrt{\det(\partial_i\Psi\,|\,\partial_j\Psi)}\;du\,dv$", fontsize=13)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-lantern",
    node=NODE,
    caption="«Чобіт» Шварца (H. A. Schwarz): у циліндр радіуса 1 і висоти 1 вписано многогранник із m поясів по n вершин. Усі вершини лежать на циліндрі, і при m, n → ∞ многогранник рівномірно наближається до нього. Проте площа залежить від способу: при m = n вона прямує до 2π ≈ 6,28 (ліворуч), при m = n² — до 2π√(1 + π⁴/4) ≈ 31,6 (праворуч): грані складаються гармошкою й стають майже перпендикулярними до поверхні. Тому площу означують інтегралом, а не вписаними многогранниками.",
    kind="webp",
    fps=12,
)
def lantern(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(9.6, 5.6))
    axs = [fig.add_subplot(1, 2, k, projection="3d") for k in (1, 2)]
    fig.subplots_adjust(0, 0, 1, 0.88, wspace=0)
    n = 7
    data = [(n, n, BLUE), (n * n, n, RUST)]
    tris = [S.lantern_triangles(m, k) for m, k, _ in data]

    def update(fr):
        for ax, (m, k, col), T in zip(axs, data, tris, strict=True):
            ax.clear()
            ax.add_collection3d(
                Poly3DCollection(
                    T, facecolors=[col] * len(T), edgecolors=[INK] * len(T), lw=0.3, shade=True
                )
            )
            _clean3d(ax, (-1, 1), (0, 1), zoom=1.35)
            ax.view_init(elev=24, azim=360 / k * fr / 30)
            ax.set_title(f"m = {m}, n = {k}: area {S.lantern_area(m, k):.2f}", fontsize=12)
        fig.suptitle("Schwarz lantern, cylinder area $2\\pi\\approx6.28$", fontsize=13)

    return FuncAnimation(fig, update, frames=30)


@figure(
    f"{NODE}-archimedes",
    node=NODE,
    caption="(IV, 10; 40) і теорема Архімеда. На сфері радіуса R маємо dS = R² sin θ dθ dφ = R dz dφ, бо z = R cos θ. Точно така сама площа в описаного циліндра, тому горизонтальна проєкція сфери на циліндр зберігає площі. Пояси однакової висоти (кольорові) мають однакову площу 2πRh — і біля екватора, і біля полюса. Анімація рухає шар між двома площинами.",
    kind="webp",
    fps=12,
)
def archimedes(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.8, 6.4))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.92)
    ph = np.linspace(0, 2 * np.pi, 49)
    psi = S.sphere_chart(1.0)
    frames, h = 60, 0.4
    A, Z = np.meshgrid(ph, np.linspace(-1, 1, 9))
    T, PH = np.meshgrid(np.linspace(0, np.pi, 13), ph)

    def cyl(u):
        return np.array([math.cos(u[1]), math.sin(u[1]), u[0]])

    def update(fr):
        ax.clear()
        c = (1 - h / 2) * math.sin(2 * math.pi * fr / frames)
        lo, hi = c - h / 2, c + h / 2
        ax.plot_wireframe(np.cos(A), np.sin(A), Z, color=GREY, lw=0.4, alpha=0.6)
        ax.plot_wireframe(
            np.sin(T) * np.cos(PH),
            np.sin(T) * np.sin(PH),
            np.cos(T),
            color=BLUE,
            lw=0.35,
            alpha=0.5,
        )
        band = _patches(psi, np.linspace(math.acos(min(hi, 1)), math.acos(max(lo, -1)), 5), ph)
        ax.add_collection3d(Poly3DCollection(band, facecolor=RUST, edgecolor="none", alpha=0.85))
        ring = _patches(cyl, np.array([lo, hi]), ph)
        ax.add_collection3d(Poly3DCollection(ring, facecolor=GOLD, edgecolor="none", alpha=0.35))
        _clean3d(ax, (-1, 1), zoom=1.25)
        ax.view_init(elev=16, azim=3 * fr)
        ax.set_title(rf"height $h={h}$: both areas $=2\pi h={2 * math.pi * h:.3f}$", fontsize=12)

    return FuncAnimation(fig, update, frames=frames)


@figure(
    f"{NODE}-solid-angle",
    node=NODE,
    caption="Тілесний кут (IV, 10; 42)–(48). Поверхню (руда) центрально проєктують з точки O на одиничну сферу; площа проєкції (синя) — тілесний кут. Елемент dS спершу проєктується на площину, перпендикулярну до OM (множник cos θ, теорема 105), а потім стискається гомотетією в r разів (множник 1/r², наслідок 1 теореми 107). Тому dω = cos θ dS/r².",
    kind="webp",
    fps=12,
)
def solid_angle(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(7.2, 6.4))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.92)
    psi = S.graph_chart(lambda u: 2.0 + 0.45 * u[0] - 0.35 * u[1] ** 2 + 0.2 * math.sin(3 * u[0]))
    box = [(-0.9, 0.9), (-0.8, 0.8)]
    us, vs = np.linspace(*box[0], 13), np.linspace(*box[1], 13)

    def proj(u):
        m = psi(u)
        return m / np.linalg.norm(m)

    surf, shadow = _patches(psi, us, vs), _patches(proj, us, vs)
    omega = S.solid_angle(psi, box, [0, 0, 0])
    T, PH = np.meshgrid(np.linspace(0, np.pi, 13), np.linspace(0, 2 * np.pi, 25))
    rim = [(u, box[1][0]) for u in us] + [(box[0][1], v) for v in vs]
    rim += [(u, box[1][1]) for u in us[::-1]] + [(box[0][0], v) for v in vs[::-1]]
    rim3 = np.array([psi(p) for p in rim])

    def update(fr):
        ax.clear()
        ax.plot_wireframe(
            np.sin(T) * np.cos(PH), np.sin(T) * np.sin(PH), np.cos(T), color=GREY, lw=0.4, alpha=0.6
        )
        cone = [[np.zeros(3), rim3[i], rim3[i + 1]] for i in range(len(rim3) - 1)]
        ax.add_collection3d(Poly3DCollection(cone, facecolor=GOLD, edgecolor="none", alpha=0.10))
        ax.add_collection3d(
            Poly3DCollection(shadow, facecolor=BLUE, edgecolor="white", lw=0.3, alpha=0.85)
        )
        ax.add_collection3d(
            Poly3DCollection(surf, facecolor=RUST, edgecolor="white", lw=0.3, alpha=0.7)
        )
        for p in rim3[[0, 13, 26, 39]]:
            ax.plot(*np.column_stack([np.zeros(3), p]), color=INK, lw=0.9)
        ax.scatter(0, 0, 0, color=INK, s=22)
        ax.text(0.05, 0, -0.18, "$O$", fontsize=12)
        _clean3d(ax, (-1.35, 1.35), (-1.0, 2.6), zoom=1.3)
        ax.view_init(elev=12, azim=6 * fr)
        ax.set_title(rf"$\Omega=\int\cos\theta\,dS/r^2={omega:.3f}$", fontsize=13)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-coarea",
    node=NODE,
    caption="Теорема 108 (IV, 10; 56). Ліворуч — рівні h(x, y) = w з однаковим кроком dw. Там, де градієнт великий, лінії густі: відстань між сусідніми рівнями ≈ dw/‖grad h‖, тож шар має площу ∫dS·dw/‖grad h‖. Праворуч — внутрішній інтеграл g(w) = ∫_{h=w} dS/‖grad h‖ (площа шару, поділена на dw) для h = x²/4 + y²: він сталий і дорівнює 2π — і справді, еліпс h ≤ w має площу 2πw. Довжина самих ліній рівня росте як √w: без множника 1/‖grad h‖ вийшло б інше число.",
)
def coarea(rng: np.random.Generator) -> plt.Figure:
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 4.6), width_ratios=(1.35, 1))
    x, y = np.meshgrid(np.linspace(-3.4, 3.4, 300), np.linspace(-1.9, 1.9, 200))
    h = x * x / 4 + y * y
    lv = np.arange(0, 3.01, 0.25)
    a.contourf(x, y, h, levels=[1.5, 1.75], colors=[GOLD], alpha=0.6)
    a.contour(x, y, h, levels=lv[1:], colors=[BLUE], linewidths=1.0)
    for t in (0.0, 0.7, math.pi / 2):
        r = math.sqrt(1.5)
        p = np.array([2 * r * math.cos(t), r * math.sin(t)])
        g = np.array([p[0] / 2, 2 * p[1]])
        d = 0.25 * g / (g @ g)
        a.annotate("", p + 2.4 * d, p, arrowprops={"arrowstyle": "->", "color": RUST, "lw": 2})
    a.text(0, 0, "$h=x^2/4+y^2$", ha="center", va="center", fontsize=11)
    a.set(aspect="equal", xlabel="$x$", ylabel="$y$")
    a.set_title("layer thickness $dw/\\|\\nabla h\\|$", fontsize=12)
    ws = np.linspace(0.02, 3, 25)

    def curve(w):
        r = math.sqrt(w)
        return lambda t: np.array([2 * r * math.cos(t[0]), r * math.sin(t[0])])

    grad = lambda p: np.array([p[0] / 2, 2 * p[1]])  # noqa: E731
    full = [S.coarea_inner(lambda p: 1.0, grad, curve(w), (0, 2 * math.pi)) for w in ws]
    length = [
        S.coarea_inner(lambda p: float(np.linalg.norm(grad(p))), grad, curve(w), (0, 2 * math.pi))
        for w in ws
    ]
    b.plot(ws, full, color=RUST, lw=2.4, label=r"$\int_{h=w}dS/\|\nabla h\|=2\pi$")
    b.plot(ws, length, color=BLUE, lw=1.8, ls="--", label=r"length of $\{h=w\}$")
    b.set(xlabel="$w$", ylim=(0, 19))
    b.legend(frameon=False, loc="upper left")
    b.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-viviani",
    node=NODE,
    caption="Задача 9 (вікно Вівіані): циліндр x² + y² = x вирізає з одиничної сфери дві «пелюстки» (руді) загальною площею 2π − 4. Сфера без чотирьох таких вікон має площу, сумірну з квадратом діаметра (8 = 2·2²), — цю задачу Вівіані поставив 1692 року.",
    kind="webp",
    fps=12,
)
def task_viviani(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.4, 6.2))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.93)
    T, PH = np.meshgrid(np.linspace(0, np.pi, 15), np.linspace(0, 2 * np.pi, 29))
    A, Z = np.meshgrid(np.linspace(0, 2 * np.pi, 33), np.linspace(-1.1, 1.1, 7))

    def window(sign):
        def psi(u):  # ρ = s·cos φ, 0 < s < 1
            rho = u[1] * math.cos(u[0])
            return np.array(
                [rho * math.cos(u[0]), rho * math.sin(u[0]), sign * math.sqrt(max(0, 1 - rho**2))]
            )

        return _patches(psi, np.linspace(-np.pi / 2, np.pi / 2, 31), np.linspace(0, 1, 12))

    wins = [window(1), window(-1)]
    t = np.linspace(0, 4 * np.pi, 400)

    def update(fr):
        ax.clear()
        ax.plot_wireframe(
            np.sin(T) * np.cos(PH),
            np.sin(T) * np.sin(PH),
            np.cos(T),
            color=GREY,
            lw=0.45,
            alpha=0.7,
        )
        ax.plot_surface(0.5 + 0.5 * np.cos(A), 0.5 * np.sin(A), Z, color=BLUE, alpha=0.16, lw=0)
        for w in wins:
            ax.add_collection3d(Poly3DCollection(w, facecolor=RUST, edgecolor="none", alpha=0.8))
        ax.plot(0.5 + 0.5 * np.cos(t), 0.5 * np.sin(t), np.sin(t / 2), color=INK, lw=1.8)
        _clean3d(ax, (-1, 1), (-1.1, 1.1), zoom=1.3)
        ax.view_init(elev=22, azim=6 * fr)
        ax.set_title(r"$S=2\pi-4\approx2.28$", fontsize=13)

    return FuncAnimation(fig, update, frames=60)
