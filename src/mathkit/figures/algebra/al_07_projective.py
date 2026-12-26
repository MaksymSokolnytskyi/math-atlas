"""Вінберг, гл. 7 §6 — проєктивні простори: центральне проєктування й афінна карта (рис. 19,
обертова webp), перспектива паралельних прямих і точка сходження, карти прямої ℝP¹ і
однорідні координати (36)–(37), абажур лампи — одна коніка на різних картах (webp), двійне
відношення при центральному проєктуванні (рис. 22), коніка x₀² = x₁² + x₂² на трьох картах
(приклад 1, рис. 23), проєктивне перетворення площини, задане чотирма точками (теорема 3)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import projective as P
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.07.06"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)


@figure(
    f"{NODE}-central-projection",
    node=NODE,
    caption="Означення 2 і рис. 19. Точки ℝP² — прямі ⟨x⟩ ⊂ ℝ³ через 0. Афінна карта S — площина x₀ = 1, що не проходить через 0; відображення φ_S ставить у відповідність точці x̂ перетин ⟨x⟩ ∩ S (сині прямі й точки). Прямі, що лежать у напрямному підпросторі V_S: x₀ = 0 (сіра площина), S не перетинають — це нескінченно віддалені точки відносно S (руда пряма). Проєктивна пряма — площина через 0 (зелена); на карті вона — звичайна пряма плюс одна нескінченно віддалена точка.",
    kind="webp",
    fps=12,
)
def central_projection(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(7.5, 6.6))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.94)
    s, t = np.meshgrid(np.linspace(-1.6, 1.6, 2), np.linspace(-1.6, 1.6, 2))
    dirs = [np.array([1.0, a, b]) for a, b in ((0.6, 0.3), (-0.8, 0.5), (0.2, -0.9), (1.1, -0.4))]
    inf_dir = np.array([0.0, 1.0, 0.6])
    plane_pts = np.array([[1.0, u, 0.5 * u - 0.3] for u in np.linspace(-1.5, 1.5, 30)])

    def update(fr):
        ax.clear()
        ax.plot_surface(s, t, np.ones_like(s), color=BLUE, alpha=0.15, shade=False)
        ax.plot_surface(s, t, np.zeros_like(s), color=GREY, alpha=0.25, shade=False)
        for d in dirs:
            seg = np.array([-0.4 * d, 1.25 * d])
            ax.plot(seg[:, 1], seg[:, 2], seg[:, 0], color=BLUE, lw=1.4)
            ax.scatter(d[1], d[2], d[0], color=BLUE, s=25)
        seg = np.array([-1.6 * inf_dir, 1.6 * inf_dir])
        ax.plot(seg[:, 1], seg[:, 2], seg[:, 0], color=RUST, lw=2.2)
        ax.plot(plane_pts[:, 1], plane_pts[:, 2], plane_pts[:, 0], color=GREEN, lw=2.2)
        ax.scatter(0, 0, 0, color=INK, s=30)
        ax.text(0, 0, 0, "  0", fontsize=11)
        ax.text(-1.5, -1.5, 1.05, "$S: x_0=1$", color=BLUE, fontsize=11)
        ax.text(-1.5, -1.5, 0.05, "$V_S: x_0=0$", color=INK, fontsize=10)
        ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), zlim=(-0.5, 1.3))
        ax.set_box_aspect((1, 1, 0.75), zoom=1.1)
        ax.set_axis_off()
        ax.view_init(elev=18, azim=-60 + 6 * fr)
        ax.set_title(r"points of $\mathbb{R}P^2$ = lines through 0; chart $S$", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-perspective",
    node=NODE,
    caption="Вступ до §6 (рис. 18): центральне проєктування не афінне. Ліворуч — вид згори: дві паралельні прямі на землі (рейки) і рівновіддалені поперечини. Праворуч — їхнє зображення на вертикальній картинній площині: рейки перетинаються в точці сходження на лінії горизонту (образ нескінченно віддаленої точки), рівні відрізки зображаються нерівними. Двійне відношення (41) зберігається: (0, 1; 2, ∞) = 2 на землі і для образів поперечин 0, 1, 2 та точки сходження.",
)
def perspective(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(13.0, 5.0))
    ax = axs[0]
    depths = np.arange(1, 11)
    for xr in (-1.0, 1.0):
        ax.plot([xr, xr], [0.5, 10.5], color=INK, lw=2)
    for d in depths:
        ax.plot([-1, 1], [d, d], color=RUST if d <= 3 else GREY, lw=2 if d <= 3 else 1)
    ax.plot(0, 0, "o", color=BLUE, ms=8)
    ax.text(0.15, 0.1, "eye", color=BLUE)
    ax.set(
        xlim=(-3, 3),
        ylim=(-0.5, 11),
        title="ground (top view): equal spacing",
        xlabel="$x$",
        ylabel="depth $z$",
    )
    ax.set_aspect("equal")
    _spines(ax)
    ax = axs[1]
    h = 1.6  # висота ока

    def proj(x, z):
        return x / z, -h / z

    for xr in (-1.0, 1.0):
        zs = np.linspace(0.6, 200, 2000)
        u, v = proj(xr, zs)
        ax.plot(u, v, color=INK, lw=2)
    ys = []
    for d in depths:
        u0, v0 = proj(-1, d)
        u1, _ = proj(1, d)
        ax.plot([u0, u1], [v0, v0], color=RUST if d <= 3 else GREY, lw=2 if d <= 3 else 1)
        ys.append(v0)
    ax.axhline(0, color=BLUE, lw=1, ls="--")
    ax.plot(0, 0, "o", color=BLUE, ms=8)
    ax.text(0.05, 0.05, "vanishing point", color=BLUE)
    cr = P.cross_ratio_affine(ys[0], ys[1], ys[2], 0.0)
    ax.set(
        xlim=(-1.2, 1.2),
        ylim=(-1.8, 0.3),
        title=rf"picture plane: $(y_1,y_2;y_3,y_\infty)={cr:.3f}$",
    )
    ax.set_aspect("equal")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-charts",
    node=NODE,
    caption="Однорідні й неоднорідні координати (36)–(37) на ℝP¹. Точка — пряма ⟨(x₀, x₁)⟩ через 0 (рудa). Карта S₀: x₀ = 1 (синя) дає неоднорідну координату x₁/x₀, карта S₁: x₁ = 1 (зелена) — x₀/x₁; перехід між ними — y ↦ 1/y (задача 2). Пряма x₀ = 0 нескінченно віддалена відносно S₀, але на S₁ — звичайна точка 0. Дві карти покривають ℝP¹, одна — ні (задача 1).",
)
def charts(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.0, 6.2))
    ax.axvline(1, color=BLUE, lw=2)
    ax.axhline(1, color=GREEN, lw=2)
    ax.text(1.05, -1.9, "$S_0: x_0=1$", color=BLUE, fontsize=12)
    ax.text(-1.95, 1.08, "$S_1: x_1=1$", color=GREEN, fontsize=12)
    x = np.array([1.0, 0.55])
    for t in (-3.0, 3.0):
        ax.plot([0, t * x[0]], [0, t * x[1]], color=RUST, lw=2)
    p0 = P.from_chart(P.to_chart(x, 0), 0)
    p1 = P.from_chart(P.to_chart(x, 1), 1)
    ax.plot(*p0, "o", color=BLUE, ms=9)
    ax.plot(*p1, "o", color=GREEN, ms=9)
    ax.annotate(
        rf"$x_1/x_0={x[1] / x[0]:.2f}$",
        p0,
        xytext=(10, -18),
        textcoords="offset points",
        color=BLUE,
        fontsize=11,
    )
    ax.annotate(
        rf"$x_0/x_1={x[0] / x[1]:.2f}$",
        p1,
        xytext=(8, 8),
        textcoords="offset points",
        color=GREEN,
        fontsize=11,
    )
    ax.plot([0, 0], [-2, 2], color=GREY, lw=2, ls="--")
    ax.text(0.05, -1.95, r"$x_0=0$: at infinity for $S_0$", color=INK, fontsize=10)
    ax.plot(0, 1, "s", color=GREEN, ms=8)
    ax.plot(0, 0, "o", color=INK, ms=6)
    ax.set(
        xlim=(-2, 2.6),
        ylim=(-2, 2),
        xlabel="$x_0$",
        ylabel="$x_1$",
        title=r"$\mathbb{R}P^1$: a point is a line through 0",
    )
    ax.set_aspect("equal")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-lamp",
    node=NODE,
    caption="Абажур лампи (с. 323–324) і приклад 1. Світловий конус x₀² = x₁² + x₂² (точка квадрики ℝP² — твірна конуса) перетинається з площиною підлоги, що повертається. Поки підлога перетинає всі твірні з одного боку — пляма еліпс; коли площина стає паралельною одній твірній (вона йде в нескінченність) — парабола; далі — гіпербола (друга гілка — від «другого абажура», продовження конуса за вершину). Це одна проєктивна коніка на різних афінних картах: тип зображення залежить від карти, а кількість нескінченно віддалених точок — 0, 1 або 2.",
    kind="webp",
    fps=12,
)
def lamp(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(12.5, 5.6))
    a1 = fig.add_subplot(1, 2, 1, projection="3d", computed_zorder=False)
    a2 = fig.add_subplot(1, 2, 2)
    fig.subplots_adjust(0, 0.05, 0.98, 0.92, wspace=0.05)
    G = np.diag([1.0, -1.0, -1.0])
    frames = 60
    angles = np.linspace(0.0, 1.15, frames)  # нахил площини; π/4 ≈ 0.785 — парабола
    th = np.linspace(0, 2 * np.pi, 60)
    hh = np.linspace(-1.6, 1.6, 30)
    TH, HH = np.meshgrid(th, hh)

    def update(fr):
        a1.clear()
        a2.clear()
        phi = angles[fr]
        alpha = np.array([math.cos(phi), 0.0, math.sin(phi)])  # карта α(x) = 1
        a1.plot_surface(HH * np.cos(TH), HH * np.sin(TH), HH, color=GOLD, alpha=0.18, shade=False)
        # площина α = 1 у координатах (x₁, x₂, x₀): cos φ·x₀ + sin φ·x₂ = 1
        u, v = np.meshgrid(np.linspace(-2.2, 2.2, 2), np.linspace(-2.2, 2.2, 2))
        x0 = (1 - math.sin(phi) * v) / max(math.cos(phi), 1e-3)
        mask = np.abs(x0) < 3
        if mask.all():
            a1.plot_surface(u, v, np.clip(x0, -2, 2), color=BLUE, alpha=0.2, shade=False)
        Q, _e0, _B = P.dehomogenize(G, alpha)
        ys = np.linspace(-4, 4, 500)
        Y1, Y2 = np.meshgrid(ys, ys)
        Z = (
            Q.A[0, 0] * Y1**2
            + 2 * Q.A[0, 1] * Y1 * Y2
            + Q.A[1, 1] * Y2**2
            + Q.b[0] * Y1
            + Q.b[1] * Y2
            + Q.c
        )
        a2.contour(Y1, Y2, Z, levels=[0], colors=[RUST], linewidths=2.4)
        # та сама крива на конусі
        pts = []
        for t in np.linspace(0, 2 * np.pi, 400):
            g = np.array([1.0, math.cos(t), math.sin(t)])  # твірна конуса
            den = float(alpha @ g)
            if abs(den) > 0.05:
                p = g / den
                if np.all(np.abs(p) < 2.2):
                    pts.append(p)
                else:
                    pts.append([np.nan] * 3)
            else:
                pts.append([np.nan] * 3)
        pts = np.array(pts)
        a1.plot(pts[:, 1], pts[:, 2], pts[:, 0], color=RUST, lw=2.4)
        a1.scatter(0, 0, 0, color=INK, s=25)
        a1.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-2, 2))
        a1.set_box_aspect((1, 1, 1), zoom=1.0)
        a1.set_axis_off()
        a1.view_init(elev=12, azim=-70)
        name = P.chart_type(G, alpha)
        inf = P.infinity_part(G, alpha)
        a1.set_title(rf"cone $x_0^2=x_1^2+x_2^2$, chart tilt $\varphi={phi:.2f}$", fontsize=11)
        a2.set(xlim=(-4, 4), ylim=(-4, 4), title=f"image on the chart: {name}; at infinity: {inf}")
        a2.set_aspect("equal")
        _spines(a2)

    return FuncAnimation(fig, update, frames=frames)


@figure(
    f"{NODE}-cross-ratio",
    node=NODE,
    caption="Двійне відношення (41)–(42) і рис. 22. Чотири точки p₁, …, p₄ прямої L проєктуються з центру O на іншу пряму L′: відстані й відношення відрізків змінюються, але (p₁, p₂; p₃, p₄) = (p′₁, p′₂; p′₃, p′₄) — центральне проєктування є проєктивним перетворенням прямих. Числа над прямими — двійні відношення, обчислені за (42) у неоднорідних координатах кожної прямої.",
)
def cross_ratio(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.0, 6.0))
    O_ = np.array([0.0, 0.0])
    L = (np.array([-2.0, 3.0]), np.array([1.0, 0.0]))  # y = 3
    Lp = (np.array([-2.0, 1.0]), np.array([1.0, 0.35]))  # нахилена пряма
    xs = [-1.5, -0.3, 0.6, 2.4]
    pts = [L[0] + (x + 2) * L[1] for x in xs]

    def meet(p):
        # перетин прямої O + s p з Lp: O + s p = Lp0 + t Lp1
        M = np.column_stack([p, -Lp[1]])
        _s, t = np.linalg.solve(M, Lp[0] - O_)
        return Lp[0] + t * Lp[1], t

    imgs = [meet(p) for p in pts]
    for p, (q, _) in zip(pts, imgs, strict=True):
        ax.plot([O_[0], p[0] * 1.1], [O_[1], p[1] * 1.1], color=GREY, lw=1)
        ax.plot(*p, "o", color=BLUE, ms=7)
        ax.plot(*q, "o", color=RUST, ms=7)
    for line, col in ((L, BLUE), (Lp, RUST)):
        seg = np.array([line[0] - 0.3 * line[1], line[0] + 6 * line[1]])
        ax.plot(seg[:, 0], seg[:, 1], color=col, lw=2)
    ax.plot(*O_, "o", color=INK, ms=7)
    ax.text(0.08, -0.15, "$O$", fontsize=12)
    cr1 = P.cross_ratio_affine(*xs)
    cr2 = P.cross_ratio_affine(*(t for _, t in imgs))
    ax.text(-2.0, 3.2, rf"$L$: $(p_1,p_2;p_3,p_4)={cr1:.4f}$", color=BLUE, fontsize=11)
    ax.text(1.6, 1.2, rf"$L'$: ${cr2:.4f}$", color=RUST, fontsize=11)
    ax.set(xlim=(-2.5, 4.2), ylim=(-0.4, 3.6))
    ax.set_aspect("equal")
    ax.set_axis_off()
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-conic-charts",
    node=NODE,
    caption="Приклад 1 і рис. 23: коніка x₀² − x₁² − x₂² = 0 на трьох картах. Ліворуч — карта S₀: коло x₁² + x₂² = 1; пряма x₂ = 1 (зображення прямої x₀ − x₂ = 0) дотикається кола, пряма x₂ = 0 (зображення x₂ = 0) перетинає його у двох точках. Посередині — карта x₀ − x₂ = 1: парабола, що дотикається нескінченно віддаленої прямої в точці (1 : 0 : 1) — це її особливий напрям. Праворуч — карта S₂: гіпербола x₀² − x₁² = 1, нескінченно віддалені точки (1 : ±1 : 0) — напрями асимптот.",
)
def conic_charts(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(15.0, 4.9))
    G = np.diag([1.0, -1.0, -1.0])
    ys = np.linspace(-3, 3, 500)
    Y1, Y2 = np.meshgrid(ys, ys)
    for ax, alpha, title in zip(
        axs,
        ([1, 0, 0], [1, 0, -1], [0, 0, 1]),
        ("chart $S_0$: ellipse", "chart $x_0-x_2=1$: parabola", "chart $S_2$: hyperbola"),
        strict=True,
    ):
        Q, _, _ = P.dehomogenize(G, alpha)
        Z = (
            Q.A[0, 0] * Y1**2
            + 2 * Q.A[0, 1] * Y1 * Y2
            + Q.A[1, 1] * Y2**2
            + Q.b[0] * Y1
            + Q.b[1] * Y2
            + Q.c
        )
        ax.contour(Y1, Y2, Z, levels=[0], colors=[RUST], linewidths=2.4)
        ax.set(
            xlim=(-3, 3), ylim=(-3, 3), title=f"{title}; at infinity: {P.infinity_part(G, alpha)}"
        )
        ax.set_aspect("equal")
        _spines(ax)
    ax = axs[0]
    ax.axhline(1, color=GREEN, lw=1.8, label=r"$x_2=1$ (line $x_0=x_2$): tangent")
    ax.axhline(0, color=BLUE, lw=1.8, label=r"$x_2=0$: secant")
    ax.plot([0], [1], "o", color=GREEN, ms=7)
    ax.plot([-1, 1], [0, 0], "o", color=BLUE, ms=7)
    ax.legend(frameon=False, fontsize=9, loc="lower left")
    ax = axs[2]
    for sgn in (1, -1):
        ax.plot(ys, sgn * ys, color=GREY, lw=1, ls="--")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-homography",
    node=NODE,
    caption="Теорема 3 у ℝP²: чотири точки загального положення (кути квадрата) можна перевести в будь-які чотири точки загального положення (кути довільного чотирикутника) — і єдиним проєктивним перетворенням. На карті S₀ це дробово-лінійна формула (39): прямі переходять у прямі, але паралельні — у прямі, що перетинаються (у точках сходження, синя й зелена точки), а рівні відрізки — у нерівні. Так фотограмметрія й комп'ютерний зір «випрямляють» знімок площини (гомографія за чотирма точками).",
)
def homography(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 5.4))
    sq = np.array([[1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 0, 1]], dtype=float)
    quad = np.array([[1, 0.0, 0.0], [1, 2.2, 0.3], [1, 1.6, 1.4], [1, 0.3, 1.0]], dtype=float)
    A = P.frame_map(sq, quad)
    lines = np.linspace(0, 1, 9)
    for ax, M in zip(axs, (np.eye(3), A), strict=True):
        for c in lines:
            for pts in (
                [P.from_chart([c, s]) for s in np.linspace(0, 1, 50)],
                [P.from_chart([s, c]) for s in np.linspace(0, 1, 50)],
            ):
                img = np.array([P.to_chart(M @ p, 0) for p in pts])
                ax.plot(img[:, 0], img[:, 1], color=GREY, lw=0.9)
        corners = np.array([P.to_chart(M @ p, 0) for p in sq])
        ax.plot(*np.vstack([corners, corners[:1]]).T, color=INK, lw=2)
        ax.plot(*corners.T, "o", color=RUST, ms=8)
        ax.set_aspect("equal")
        _spines(ax)
    axs[0].set_title("4 points in general position", fontsize=12)
    # точки сходження образів сімей паралельних прямих
    v1 = P.to_chart(A @ np.array([0.0, 1.0, 0.0]), 0)
    v2 = P.to_chart(A @ np.array([0.0, 0.0, 1.0]), 0)
    ax = axs[1]
    for v, col, edges in ((v1, BLUE, ((0, 1), (3, 2))), (v2, GREEN, ((0, 3), (1, 2)))):
        if v is not None and np.all(np.abs(v) < 12):
            corners = np.array([P.to_chart(A @ p, 0) for p in sq])
            for i, _j in edges:
                ax.plot([corners[i, 0], v[0]], [corners[i, 1], v[1]], color=col, lw=0.9, ls="--")
            ax.plot(*v, "o", color=col, ms=8)
    ax.set_title("their images: unique projective map (Theorem 3)", fontsize=12)
    fig.tight_layout()
    return fig
