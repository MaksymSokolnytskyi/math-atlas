"""Вінберг, гл. 7 §1 — афінні простори: векторизація і незалежність барицентричної комбінації від
початку відліку, площини як розв'язки систем (теорема 2), обертова webp з теоремою 3 (мимобіжні
прямі й U₁ + U₂), барицентричні координати і знакові області, теореми Чеви й Менелая, скінченні
площини AG(2, 2) і AG(2, 3) (теорема 4, зауваження 1); задачі — P1-інтерполяція і гра SET."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Polygon

from mathkit.core import affine as A
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.07.01"
GREY = "#bbbbbb"


def _clean(ax):
    ax.set_aspect("equal")
    ax.set_axis_off()


def _arrow(ax, a, b, color, lw=1.6, ls="-"):
    ax.annotate(
        "",
        xy=b,
        xytext=a,
        arrowprops={
            "arrowstyle": "-|>",
            "color": color,
            "lw": lw,
            "ls": ls,
            "shrinkA": 0,
            "shrinkB": 0,
        },
    )


@figure(
    f"{NODE}-vectorization",
    node=NODE,
    caption="Барицентрична комбінація не залежить від початку відліку (с. 280–281). Точки p₁, p₂, p₃, ваги λ = (0.2, 0.5, 0.3), Σλᵢ = 1. Ліворуч: від двох різних початків o (синій) і o′ (іржавий) відкладаємо Σλᵢ·opᵢ — потрапляємо в ту саму точку p. Праворуч: «комбінація» з λ = (0.4, 0.6, 0.4), Σλᵢ = 1.4 — від o і o′ виходять різні точки, і різниця дорівнює (1 − Σλᵢ)·oo′. Тому в афінному просторі сума точок не означена, а барицентрична комбінація — означена.",
)
def vectorization(rng: np.random.Generator) -> plt.Figure:
    pts = np.array([[1.0, 1.0], [4.0, 1.6], [2.2, 3.6]])
    origins = [(np.array([-1.0, -0.6]), BLUE, "o"), (np.array([5.2, -0.4]), RUST, "o'")]
    fig, axes = plt.subplots(1, 2, figsize=(12.0, 5.0))
    for ax, w, title in zip(
        axes,
        (np.array([0.2, 0.5, 0.3]), np.array([0.4, 0.6, 0.4])),
        (r"$\sum\lambda_i=1$: one point", r"$\sum\lambda_i=1.4$: depends on the origin"),
        strict=True,
    ):
        ax.add_patch(Polygon(pts, closed=True, fc=GREY, alpha=0.18, ec=GREY))
        for k, p in enumerate(pts):
            ax.plot(*p, "o", color=INK, ms=6)
            ax.annotate(f"$p_{k + 1}$", p, xytext=(6, 4), textcoords="offset points", fontsize=12)
        for o, c, name in origins:
            ax.plot(*o, "s", color=c, ms=7)
            ax.annotate(
                f"${name}$", o, xytext=(-14, -14), textcoords="offset points", fontsize=12, color=c
            )
            cur = o.copy()
            for lam, p in zip(w, pts, strict=True):  # o + λ₁op₁ + λ₂op₂ + λ₃op₃ — ламана
                nxt = cur + lam * (p - o)
                _arrow(ax, cur, nxt, c, lw=1.4)
                cur = nxt
            ax.plot(*cur, "o", color=c, ms=9, mfc="none", mew=2)
        ax.set_title(title, fontsize=12)
        ax.set(xlim=(-1.6, 6.0), ylim=(-1.2, 4.2))
        _clean(ax)
    p = A.barycentric_combination(pts, np.array([0.2, 0.5, 0.3]))
    axes[0].annotate(
        r"$p=\sum\lambda_ip_i$", p, xytext=(10, 10), textcoords="offset points", fontsize=12
    )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-solutions",
    node=NODE,
    caption="Теорема 2 і теорема 2.1.3: множина розв'язків x₁ + 2x₂ = 2 — пряма P = p₀ + U, де U = {x₁ + 2x₂ = 0} — розв'язки однорідного рівняння (сіра пряма через 0). За p₀ можна взяти будь-яку точку P: три різні частинні розв'язки p₀, p₀′, p₀″ дають ту саму пряму, бо p₀p₀′ ∈ U. Праворуч — система з двох рівнянь у ℝ³ (проєкція): кожне рівняння — площина, а розв'язки — пряма їхнього перетину p₀ + (U₁ ∩ U₂).",
)
def solutions(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(12.0, 5.0))
    ax = fig.add_subplot(1, 2, 1)
    t = np.linspace(-4, 6, 2)
    d = np.array([2.0, -1.0])
    ax.plot(t * d[0], t * d[1], color=GREY, lw=2, label=r"$U:\ x_1+2x_2=0$")
    xs = np.linspace(-4, 6, 2)
    ax.plot(xs, (2 - xs) / 2, color=BLUE, lw=2.4, label=r"$P:\ x_1+2x_2=2$")
    ax.axhline(0, color=GREY, lw=0.6)
    ax.axvline(0, color=GREY, lw=0.6)
    for x0, c, name in ((0.0, RUST, "p_0"), (2.0, GREEN, "p_0'"), (-2.0, PURPLE, "p_0''")):
        p0 = np.array([x0, (2 - x0) / 2])
        _arrow(ax, np.zeros(2), p0, c, lw=1.5)
        ax.annotate(
            f"${name}$", p0, xytext=(6, 6), textcoords="offset points", fontsize=12, color=c
        )
        u = np.array([2.0, -1.0]) * 0.8
        _arrow(ax, p0, p0 + u, c, lw=1.1, ls="--")
    ax.set(xlim=(-3.5, 5.0), ylim=(-2.2, 3.0))
    ax.set_aspect("equal")
    ax.legend(loc="upper right", fontsize=10, frameon=False)
    ax.set_title(r"$P=p_0+U$ for any $p_0\in P$", fontsize=12)
    ax.spines[["top", "right"]].set_visible(False)

    ax3 = fig.add_subplot(1, 2, 2, projection="3d", computed_zorder=False)
    g = np.linspace(-2, 2, 2)
    xx, yy = np.meshgrid(g, g)
    ax3.plot_surface(xx, yy, 1 - xx - yy, color=BLUE, alpha=0.25)  # x + y + z = 1
    ax3.plot_surface(xx, yy, xx - yy, color=RUST, alpha=0.25)  # x − y − z = 0
    a = np.array([[1.0, 1, 1], [1, -1, -1]])
    p0, u = A.flat_from_system(a, np.array([1.0, 0]))
    s = np.linspace(-2.2, 2.2, 2)
    line = p0[:, None] + u[:, 0][:, None] * s
    ax3.plot(*line, color=INK, lw=2.6)
    ax3.scatter(*p0, color=GOLD, s=40)
    ax3.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-3, 4))
    ax3.view_init(elev=18, azim=-55)
    ax3.set_axis_off()
    ax3.set_title(r"$x+y+z=1,\ x-y-z=0$: a line", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-skew-lines",
    node=NODE,
    caption="Теорема 3 у ℝ³: прямі P₁ = p₁ + U₁ (синя) і P₂ = p₂ + U₂ (іржава) мимобіжні — U₁ ∩ U₂ = 0, і вони не перетинаються, бо вектор p₁p₂ (золотий) не лежить у U₁ + U₂. Площина p₁ + (U₁ + U₂) (сіра) містить P₁ і паралельна P₂: щоб прямі перетнулися, p₁p₂ мав би лежати в ній. Зелена пряма P₃ проходить через p₂ у напрямку U₂ + (зсув у площині) і перетинає P₁ — для неї p₁p₃ ∈ U₁ + U₃.",
    kind="webp",
    fps=12,
)
def skew_lines(rng: np.random.Generator) -> FuncAnimation:
    p1, u1 = np.array([0.0, 0, 0]), np.array([1.0, 0.3, 0])
    p2, u2 = np.array([0.0, 0, 1.4]), np.array([-0.2, 1.0, 0])
    q3 = np.array([1.2, 0.36, 0.0])  # точка на P₁
    u3 = q3 - p2
    s = np.linspace(-1.8, 1.8, 2)
    g = np.linspace(-1.8, 1.8, 2)
    ss, tt = np.meshgrid(g, g)
    plane = p1[:, None, None] + u1[:, None, None] * ss + u2[:, None, None] * tt
    fig = plt.figure(figsize=(6.6, 6.2))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 1)

    def update(fr):
        ax.clear()
        ax.plot_surface(*plane, color=GREY, alpha=0.25)
        ax.plot(*(p1[:, None] + u1[:, None] * s), color=BLUE, lw=2.6)
        ax.plot(*(p2[:, None] + u2[:, None] * s), color=RUST, lw=2.6)
        ax.plot(*(p2[:, None] + u3[:, None] * np.linspace(-0.4, 1.4, 2)), color=GREEN, lw=2.0)
        ax.quiver(*p1, *(p2 - p1), color=GOLD, lw=2.2, arrow_length_ratio=0.12)
        ax.scatter(*np.array([p1, p2, q3]).T, color=INK, s=22)
        ax.text(*(p1 + np.array([0.05, -0.25, -0.1])), "$p_1$", fontsize=12)
        ax.text(*(p2 + np.array([0.05, 0.05, 0.1])), "$p_2$", fontsize=12)
        ax.set(xlim=(-1.8, 1.8), ylim=(-1.8, 1.8), zlim=(-0.6, 1.8))
        ax.set_box_aspect((1, 1, 0.7))
        ax.set_axis_off()
        ax.view_init(elev=16, azim=-70 + 6 * fr)
        ax.set_title(r"skew: $\overrightarrow{p_1p_2}\notin U_1+U_2$", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


TRI = np.array([[0.0, 0.0], [4.0, 0.0], [1.3, 3.2]])


@figure(
    f"{NODE}-barycentric",
    node=NODE,
    caption="Барицентричні координати (x₀, x₁, x₂) відносно p₀, p₁, p₂ (с. 282): лінії рівня xᵢ = const — прямі, паралельні стороні навпроти pᵢ. Колір — знаковий набір координат: усередині трикутника всі xᵢ > 0 (опукла комбінація), а сім областей площини відповідають сімом можливим наборам знаків (набір «− − −» неможливий, бо Σxᵢ = 1). Позначена точка має координати (−0.2, 0.5, 0.7).",
)
def barycentric(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.6, 6.4))
    xs, ys = np.meshgrid(np.linspace(-3, 7, 400), np.linspace(-2.6, 6.0, 360))
    pts = np.stack([xs.ravel(), ys.ravel()], 1)
    d = (TRI[1:] - TRI[0]).T
    rest = np.linalg.solve(d, (pts - TRI[0]).T)
    coords = np.vstack([1 - rest.sum(0), rest])
    code = ((coords > 0) * np.array([[4], [2], [1]])).sum(0).reshape(xs.shape)
    cmap = plt.matplotlib.colors.ListedColormap(
        ["white", GOLD, GREEN, BLUE, RUST, PURPLE, "#d9a3a3", "#f4f1ea"]
    )
    ax.imshow(
        code, extent=(-3, 7, -2.6, 6.0), origin="lower", cmap=cmap, vmin=0, vmax=7, alpha=0.35
    )
    for i in range(3):
        cs = ax.contour(
            xs,
            ys,
            coords[i].reshape(xs.shape),
            levels=np.arange(-1, 2.01, 0.25),
            colors=[GREY],
            linewidths=0.5,
        )
        ax.contour(xs, ys, coords[i].reshape(xs.shape), levels=[0], colors=[INK], linewidths=1.3)
        del cs
    ax.add_patch(Polygon(TRI, closed=True, fill=False, ec=INK, lw=2))
    for k, p in enumerate(TRI):
        ax.plot(*p, "o", color=INK, ms=6)
        ax.annotate(
            f"$p_{k}$",
            p,
            xytext=(-16, -14) if k == 0 else (6, -14) if k == 1 else (6, 6),
            textcoords="offset points",
            fontsize=13,
        )
    labels = {7: "+++", 3: "−++", 5: "+−+", 6: "++−", 1: "−−+", 2: "−+−", 4: "+−−"}
    for c, lab in labels.items():
        mask = code == c
        if mask.any():
            ax.text(
                xs[mask].mean(),
                ys[mask].mean(),
                lab,
                fontsize=12,
                ha="center",
                va="center",
                color=INK,
            )
    x = np.array([-0.2, 0.5, 0.7]) @ TRI
    ax.plot(*x, "*", color=RUST, ms=14)
    ax.annotate(r"$(-0.2,\,0.5,\,0.7)$", x, xytext=(8, 6), textcoords="offset points", fontsize=11)
    ax.set(xlim=(-3, 7), ylim=(-2.6, 6.0))
    _clean(ax)
    ax.set_title("barycentric coordinates: sign regions", fontsize=12)
    return fig


@figure(
    f"{NODE}-ceva-menelaus",
    node=NODE,
    caption="Приклад 1 і задача 6. Ліворуч — теорема Чеви: u, v, w ділять сторони qr, rp, pq у відношеннях λ : 1, μ : 1, ν : 1 з λ = 2, μ = 0.75, ν = 1/(λμ) = 2/3; чевіани pu, qv, rw перетинаються в одній точці (суцільні). Пунктиром — ν = 1.2: λμν ≠ 1, і третя чевіана проходить повз точку перетину перших двох. Праворуч — теорема Менелая: λ = 0.5, μ = 2/3, ν = −1/(λμ) = −3 (w на продовженні pq за точкою q), λμν = −1, і u, v, w лежать на одній прямій.",
)
def ceva_menelaus(rng: np.random.Generator) -> plt.Figure:
    p, q, r = np.array([0.0, 0]), np.array([5.0, 0]), np.array([1.6, 4.0])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 5.2))
    lam, mu = 2.0, 0.75
    for ax in (a1, a2):
        ax.add_patch(Polygon([p, q, r], closed=True, fill=False, ec=INK, lw=1.8))
        for name, pt, off in (("p", p, (-14, -12)), ("q", q, (6, -12)), ("r", r, (-4, 8))):
            ax.annotate(f"${name}$", pt, xytext=off, textcoords="offset points", fontsize=13)
    u, v, w = A.ceva_points(p, q, r, lam, mu, 1 / (lam * mu))
    for a, b, c in ((p, u, BLUE), (q, v, RUST), (r, w, GREEN)):
        a1.plot(*np.array([a, b]).T, color=c, lw=1.8)
    x = A._line_meet(p, u, q, v)
    a1.plot(*x, "o", color=INK, ms=7)
    _u, _v, w_bad = A.ceva_points(p, q, r, lam, mu, 1.2)
    a1.plot(*np.array([r, w_bad]).T, color=GREEN, lw=1.4, ls="--")
    for name, pt, off in (
        ("u", u, (6, 2)),
        ("v", v, (-16, 2)),
        ("w", w, (-4, -16)),
        ("w'", w_bad, (2, -16)),
    ):
        a1.plot(*pt, "o", color=INK, ms=4)
        a1.annotate(f"${name}$", pt, xytext=off, textcoords="offset points", fontsize=12)
    a1.set_title(r"Ceva: $\lambda\mu\nu=1$", fontsize=12)
    lam, mu = 0.5, 2 / 3
    nu = -1 / (lam * mu)  # = −3: w на продовженні pq за q
    u, v, w = A.ceva_points(p, q, r, lam, mu, nu)
    d = (w - u) / np.linalg.norm(w - u)
    a2.plot(*np.array([v - 0.8 * d, w + 0.6 * d]).T, color=PURPLE, lw=1.6, ls="--")
    a2.plot(*np.array([q, w]).T, color=GREY, lw=1.0)
    for name, pt, off in (("u", u, (6, 2)), ("v", v, (-16, 4)), ("w", w, (-4, -16))):
        a2.plot(*pt, "o", color=RUST, ms=6)
        a2.annotate(f"${name}$", pt, xytext=off, textcoords="offset points", fontsize=12)
    a2.set_title(r"Menelaus: $\lambda\mu\nu=-1$", fontsize=12)
    for ax in (a1, a2):
        ax.set(xlim=(-1.0, 8.5) if ax is a2 else (-1.0, 6.0), ylim=(-1.0, 4.6))
        _clean(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-finite-planes",
    node=NODE,
    caption="Теорема 4 і зауваження 1 на скінченних площинах. Ліворуч — AG(2, 2) = 𝔽₂²: кожна пряма складається з двох точок, тож будь-яка множина «містить пряму через будь-які дві свої точки». Проте три точки (іржаві) не утворюють площини: у 𝔽₂² є лише 4 точки, 6 прямих і вся площина — 11 площин на 15 непорожніх підмножин. Праворуч — AG(2, 3) = 𝔽₃²: 9 точок і 12 прямих по 3 точки, у 4 класах паралельності (по одному на кожен напрям 𝔽₃·u); прямі «загортаються» за модулем 3. Тут |K| = 3 > 2, і теорема 4 справджується (перевірено перебором усіх 511 підмножин).",
)
def finite_planes(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(
        1, 5, figsize=(15.0, 3.6), gridspec_kw={"width_ratios": [1, 1, 1, 1, 1]}
    )
    ax = axes[0]
    pts2 = A.fq_points(2, 2)
    for p in pts2:
        ax.plot(*p, "o", color=RUST if p != (1, 1) else INK, ms=12)
    for a, b in [(pts2[i], pts2[j]) for i in range(4) for j in range(i + 1, 4)]:
        ax.plot(*np.array([a, b]).T, color=GREY, lw=1.0)
    ax.set_title(r"$\mathbb{F}_2^2$: 6 lines", fontsize=11)
    ax.set(xlim=(-0.4, 1.4), ylim=(-0.4, 1.4))
    _clean(ax)
    dirs = [((1, 0), BLUE), ((0, 1), RUST), ((1, 1), GREEN), ((1, 2), PURPLE)]
    pts3 = A.fq_points(3, 2)
    for ax, (u, col) in zip(axes[1:], dirs, strict=True):
        for p in pts3:
            ax.plot(*p, "o", color=INK, ms=7, zorder=3)
        seen = set()
        for k, p in enumerate(pts3):
            line = A.fq_line(p, u, 3)
            if line in seen:
                continue
            seen.add(line)
            pts = sorted(line, key=lambda z, u=u: (z[0] - p[0]) % 3 if u[0] else (z[1] - p[1]) % 3)
            ls = ["-", "--", ":"][len(seen) - 1]
            for a, b in itertools.pairwise(pts):
                ax.plot(*np.array([a, b]).T, color=col, lw=2.0, ls=ls)
            del k
        ax.set_title(rf"$\mathbb{{F}}_3^2$, direction $({u[0]},{u[1]})$", fontsize=11)
        ax.set(xlim=(-0.4, 2.4), ylim=(-0.4, 2.4))
        _clean(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-fem",
    node=NODE,
    caption="Задача 8: барицентричні координати — базисні функції P1 скінченних елементів. Ліворуч — λ₀(x) на трикутнику p₀ = (0, 0), p₁ = (2, 0), p₂ = (0, 1): лінійна функція, що дорівнює 1 у p₀ і 0 на протилежній стороні. Праворуч — похибка P1-інтерполяції f(x) = x₁²: I f = Σλᵢ f(pᵢ) = 2λ₁ точно відтворює афінні функції, а для x₁² похибка I f − f = 2x₁ − x₁² = x₁(2 − x₁) ≥ 0: у точці (0.5, 0.25) з λ = (0.5, 0.25, 0.25) вона дорівнює 0.75 (зірочка), а максимум 1 — на відрізку x₁ = 1 (зокрема в середині сторони p₀p₁).",
)
def task_fem(rng: np.random.Generator) -> plt.Figure:
    tri = np.array([[0.0, 0], [2, 0], [0, 1]])
    xs, ys = np.meshgrid(np.linspace(0, 2, 300), np.linspace(0, 1, 150))
    pts = np.stack([xs.ravel(), ys.ravel()], 1)
    lam = np.array([A.barycentric_coords(tri, p) for p in pts]).T
    inside = (lam >= -1e-12).all(0).reshape(xs.shape)
    l0 = np.where(inside, lam[0].reshape(xs.shape), np.nan)
    # I f = λ₁·f(p₁) = 4λ₁; похибка I f − x₁²
    err = np.where(inside, (4 * lam[1] - pts[:, 0] ** 2).reshape(xs.shape), np.nan)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 3.8))
    for ax, z, title, cmap in (
        (a1, l0, r"$\lambda_0(x)$ — P1 hat function", "Blues"),
        (a2, err, r"$I f-f$ for $f=x_1^2$", "Oranges"),
    ):
        im = ax.contourf(xs, ys, z, levels=12, cmap=cmap)
        ax.contour(xs, ys, z, levels=12, colors=[GREY], linewidths=0.4)
        ax.add_patch(Polygon(tri, closed=True, fill=False, ec=INK, lw=1.6))
        fig.colorbar(im, ax=ax, shrink=0.85)
        ax.set_title(title, fontsize=12)
        ax.set_aspect("equal")
        ax.set(xlim=(-0.1, 2.1), ylim=(-0.1, 1.1))
        ax.spines[["top", "right"]].set_visible(False)
    a2.plot(0.5, 0.25, "*", color=INK, ms=13)
    a2.annotate("0.75", (0.5, 0.25), xytext=(8, 6), textcoords="offset points", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-set",
    node=NODE,
    caption="Задача 7: гра SET. 81 карта — точки 𝔽₃⁴ (чотири ознаки по три значення); проєкція: великі клітини — перші дві координати, малі — останні дві. «Сет» — три карти, у яких кожна ознака або однакова, або різна, тобто a + b + c = 0 в 𝔽₃⁴ — пряма афінного простору. Показано три сети: синій (змінюється лише одна ознака), іржавий (змінюються дві) і зелений (усі чотири). Прямих в AG(4, 3) — 3³·[4 1]₃ = 27·40 = 1080, через кожну карту — 40.",
)
def task_set(rng: np.random.Generator) -> plt.Figure:
    def pos(c):
        return np.array([c[0] * 3.6 + c[2] * 1.0, c[1] * 3.6 + c[3] * 1.0])

    fig, ax = plt.subplots(figsize=(7.0, 7.0))
    for c in A.fq_points(3, 4):
        ax.plot(*pos(c), "o", color=GREY, ms=7)
    for i in range(3):
        for j in range(3):
            ax.add_patch(
                plt.Rectangle((i * 3.6 - 0.5, j * 3.6 - 0.5), 3.0, 3.0, fill=False, ec=GREY, lw=0.8)
            )
    sets = [
        (((0, 0, 0, 0), (0, 0, 1, 0)), BLUE),
        (((0, 2, 0, 1), (1, 2, 1, 1)), RUST),
        (((0, 0, 0, 2), (1, 1, 2, 1)), GREEN),
    ]
    for (a, b), col in sets:
        c = tuple((-x - y) % 3 for x, y in zip(a, b, strict=True))
        assert A.is_set_triple(a, b, c)
        tri = np.array([pos(a), pos(b), pos(c)])
        ax.plot(*tri.T, "o", color=col, ms=11)
        order = tri[np.argsort(tri[:, 0] + 0.01 * tri[:, 1])]
        ax.plot(*order.T, color=col, lw=1.6, alpha=0.8)
    ax.set_title(r"SET: 81 cards $=\mathbb{F}_3^4$, sets = lines", fontsize=12)
    ax.set(xlim=(-0.8, 10.4), ylim=(-0.8, 10.4))
    _clean(ax)
    return fig
