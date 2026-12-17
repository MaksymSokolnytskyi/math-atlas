"""Вінберг, гл. 7 §5 — квадрики: перетин прямих з конікою (пропозиція 1) і рис. 15, центр і
перенос початку (лема 1, означення 2), поверхні другого порядку (рис. 16, таблиця 1, обертова
webp), прямолінійні твірні (обертова webp), циліндрична квадрика X = X₀ + U (рис. 14, обертова
webp), контрприклад над 𝔽₃ (зауваження 1), параболоїд: особливий напрям, вісь і вершина (рис. 17,
задача 2, пропозиція 6), транзитивність G(X) (теорема 2, webp)."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import quadrics as Qd
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.07.05"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)


def _tex(form: str) -> str:
    """'x1^2-x2^2 = 1' → '$x_1^2-x_2^2=1$'."""
    for i in range(9, 0, -1):
        form = form.replace(f"x{i}", f"x_{i}")
    return "$" + form.replace(" ", "") + "$"


def _zero_set(ax, Q, lim=3.0, color=INK, lw=2.0, n=500):
    xs = np.linspace(-lim, lim, n)
    X, Y = np.meshgrid(xs, xs)
    Z = Q.A[0, 0] * X**2 + 2 * Q.A[0, 1] * X * Y + Q.A[1, 1] * Y**2 + Q.b[0] * X + Q.b[1] * Y + Q.c
    ax.contour(X, Y, Z, levels=[0], colors=[color], linewidths=lw)


@figure(
    f"{NODE}-conics",
    node=NODE,
    caption="Рис. 15 і пропозиція 1: чотири типи невироджених дійсних конік — еліпс x² + y²/… = 1, гіпербола x² − y² = 1, пара прямих x² − y² = 0, парабола x² = y. Кожна пряма або лежить на квадриці, або перетинає її не більш ніж у двох точках: на кожному рисунку показано прямі з 0, 1 і 2 точками перетину (вони — корені квадратного рівняння (23) t²q(x) + tl(x) + c = 0), а для пари прямих — пряму, що лежить на квадриці цілком. Для параболи вертикаль (особливий напрям Ker q) перетинає її рівно в одній точці.",
)
def conics(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15.5, 4.2))
    quads = [
        ("ellipse", Qd.AffQuad.make(np.diag([1 / 4, 1]), None, -1)),
        ("hyperbola", Qd.AffQuad.make(np.diag([1, -1]), None, -1)),
        ("pair of lines", Qd.AffQuad.make(np.diag([1, -1]))),
        ("parabola", Qd.AffQuad.make(np.diag([1, 0]), [0, -1], 0)),
    ]
    lines = {
        "ellipse": [((-3, 0.5), (1, 0.1)), ((-3, 1.0), (1, 0.0)), ((-3, 1.6), (1, -0.15))],
        "hyperbola": [((-3, -2.4), (1, 0.9)), ((0, -2.5), (0, 1)), ((-3, 0.5), (1, 0.0))],
        "pair of lines": [((-3, -3), (1, 1)), ((-3, 1.0), (1, 0.0)), ((-3, -1.2), (1, 0.1))],
        "parabola": [((-3, 1.0), (1, 0.0)), ((1.5, -1), (0, 1)), ((-3, -1.0), (1, 0.15))],
    }
    for ax, (name, Q) in zip(axs, quads, strict=True):
        _zero_set(ax, Q)
        for (p, v), col in zip(lines[name], (BLUE, GREEN, RUST), strict=True):
            p, v = np.array(p, float), np.array(v, float)
            seg = p + np.outer(np.linspace(-10, 10, 2), v)
            ax.plot(*seg.T, color=col, lw=1.3)
            res = Qd.line_intersection(Q, p, v)
            if res == "line":
                ax.text(-2.8, 2.55, "line on X", color=col, fontsize=9)
            else:
                for t in res:
                    ax.plot(*(p + t * v), "o", color=col, ms=6)
        ax.set(xlim=(-3, 3), ylim=(-3, 3), title=f"{name}: {_tex(Qd.classify(Q).normal_form())}")
        ax.set_aspect("equal")
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-center",
    node=NODE,
    caption="Лема 1 і означення 2. Лінії рівня афінно-квадратичної функції Q(x, y) = x² + 2xy + 3y² − 2x + 2y − 1: центр o — розв'язок системи ∂Q/∂x = ∂Q/∂y = 0 (22), і Q(o + x) = Q(o − x) — лінії рівня центрально-симетричні відносно o. Ліворуч — у вихідних координатах (лінійна частина l ≠ 0), праворуч — після переносу початку в центр (лема 1): q не змінилася, l′ = 2q̇(a, ·) + l = 0, c′ = Q(a). Нульова лінія рівня — квадрика X(Q) (еліпс).",
)
def center(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 5.4))
    Q = Qd.AffQuad.make([[1, 1], [1, 3]], [-2, 2], -1)
    o, _ = Qd.centers(Q)
    Qs = Qd.shift(Q, o)
    xs = np.linspace(-3, 5, 400)
    X, Y = np.meshgrid(xs, xs - 2)
    for ax, F, off, ttl in (
        (axs[0], Q, np.zeros(2), "original origin: $l\\neq0$"),
        (axs[1], Qs, o, "origin moved to the centre: $l'=0$"),
    ):
        Z = np.vectorize(lambda x, y, F=F, off=off: F(np.array([x, y]) - off))(X, Y)
        ax.contour(X, Y, Z, levels=np.linspace(-2.5, 8, 12), cmap="Blues_r", linewidths=1)
        ax.contour(X, Y, Z, levels=[0], colors=[RUST], linewidths=2.4)
        ax.plot(*o, "o", color=INK, ms=7)
        ax.annotate("$o$", o + np.array([0.12, 0.12]), fontsize=13)
        for v in (np.array([1.4, -0.9]), np.array([-0.5, 1.1])):
            ax.plot(*np.array([o + v, o - v]).T, color=GREEN, lw=1, ls="--")
            ax.plot(*(o + v), "s", color=GREEN, ms=5)
            ax.plot(*(o - v), "s", color=GREEN, ms=5)
        ax.axhline(off[1], color=GREY, lw=0.8)
        ax.axvline(off[0], color=GREY, lw=0.8)
        ax.set(xlim=(-3, 5), ylim=(-5, 3), title=ttl)
        ax.set_aspect("equal")
        _spines(ax)
    fig.tight_layout()
    return fig


def _surface(ax, kind, col):
    u = np.linspace(0, 2 * np.pi, 40)
    if kind == "ellipsoid":
        v = np.linspace(0, np.pi, 20)
        U, V = np.meshgrid(u, v)
        X, Y, Z = 1.2 * np.cos(U) * np.sin(V), 0.9 * np.sin(U) * np.sin(V), 0.7 * np.cos(V)
        parts = [(X, Y, Z)]
    elif kind == "one-sheet hyperboloid":
        v = np.linspace(-1.2, 1.2, 20)
        U, V = np.meshgrid(u, v)
        parts = [(np.cosh(V) * np.cos(U) * 0.7, np.cosh(V) * np.sin(U) * 0.7, np.sinh(V) * 0.7)]
    elif kind == "two-sheet hyperboloid":
        v = np.linspace(0, 1.3, 16)
        U, V = np.meshgrid(u, v)
        X, Y, Z = np.sinh(V) * np.cos(U) * 0.7, np.sinh(V) * np.sin(U) * 0.7, np.cosh(V) * 0.6
        parts = [(X, Y, Z), (X, Y, -Z)]
    elif kind == "quadratic cone":
        v = np.linspace(-1.2, 1.2, 21)
        U, V = np.meshgrid(u, v)
        parts = [(V * np.cos(U), V * np.sin(U), V)]
    elif kind == "elliptic paraboloid":
        r = np.linspace(0, 1.2, 16)
        U, R = np.meshgrid(u, r)
        parts = [(R * np.cos(U), 0.8 * R * np.sin(U), R**2 - 0.6)]
    else:
        s = np.linspace(-1.1, 1.1, 21)
        X, Y = np.meshgrid(s, s)
        parts = [(X, Y, X**2 - Y**2)]
    for X, Y, Z in parts:
        ax.plot_surface(X, Y, Z, color=col, alpha=0.35, linewidth=0, shade=True)
        ax.plot_wireframe(X, Y, Z, color=col, lw=0.4, rstride=2, cstride=3, alpha=0.8)


SURFACES = (
    ("ellipsoid", "$x^2+y^2+z^2=1$"),
    ("one-sheet hyperboloid", "$x^2+y^2-z^2=1$"),
    ("two-sheet hyperboloid", "$z^2-x^2-y^2=1$"),
    ("quadratic cone", "$x^2+y^2-z^2=0$"),
    ("elliptic paraboloid", "$x^2+y^2=z$"),
    ("hyperbolic paraboloid", "$x^2-y^2=z$"),
)


@figure(
    f"{NODE}-surfaces",
    node=NODE,
    caption="Рис. 16 і таблиця 1: шість невироджених дійсних поверхонь другого порядку з точністю до афінних перетворень — тип I (центральні неконічні: еліпсоїд k = 3, однопорожнинний гіперболоїд k = 2, двопорожнинний k = 1), тип II (квадратичний конус), тип III (нецентральні: еліптичний параболоїд k = 2, гіперболічний k = 1). Нормальні форми (30)–(32) — під назвами. Конус — єдина конічна (має вершину 0, усі прямі через вершину і точку конуса лежать на ньому — пропозиція 2).",
    kind="webp",
    fps=12,
)
def surfaces(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(12.0, 7.6))
    axs = [fig.add_subplot(2, 3, i + 1, projection="3d") for i in range(6)]
    fig.subplots_adjust(0, 0, 1, 0.95, wspace=0.0, hspace=0.08)
    cols = [BLUE, GREEN, PURPLE, RUST, GOLD, BLUE]

    def update(fr):
        for ax, (kind, eq), col in zip(axs, SURFACES, cols, strict=True):
            ax.clear()
            _surface(ax, kind, col)
            ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
            ax.set_box_aspect((1, 1, 1), zoom=1.15)
            ax.set_axis_off()
            ax.view_init(elev=18, azim=-60 + 6 * fr)
            ax.set_title(f"{kind}\n{eq}", fontsize=10)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-rulings",
    node=NODE,
    caption="Пропозиція 1, випадок «пряма лежить на квадриці»: однопорожнинний гіперболоїд x² + y² − z² = 1 і гіперболічний параболоїд x² − y² = z — лінійчаті поверхні. Через кожну їхню точку проходять дві прямі, що цілком лежать на поверхні (сині й руді — дві сім'ї твірних). Для гіперболоїда: (cos θ, sin θ, 0) + t(−sin θ, cos θ, ±1); для параболоїда: (s, ±s, 0) + t(1, ∓1, 4s). Звідси — вежа Шухова й «прінглс»: вигнута поверхня з прямих балок.",
    kind="webp",
    fps=12,
)
def rulings(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(11.0, 5.4))
    axs = [fig.add_subplot(1, 2, i + 1, projection="3d") for i in range(2)]
    fig.subplots_adjust(0, 0, 1, 0.93, wspace=0.0)
    hyp = Qd.AffQuad.make(np.diag([1, 1, -1]), None, -1)
    hp = Qd.AffQuad.make(np.diag([1, -1, 0]), [0, 0, -1], 0)

    def update(fr):
        ax = axs[0]
        ax.clear()
        u = np.linspace(0, 2 * np.pi, 40)
        v = np.linspace(-1.3, 1.3, 14)
        U, V = np.meshgrid(u, v)
        ax.plot_surface(
            np.cosh(V) * np.cos(U), np.cosh(V) * np.sin(U), np.sinh(V), color=GREY, alpha=0.18, lw=0
        )
        ts = np.linspace(-1.7, 1.7, 2)
        for th in np.linspace(0, 2 * np.pi, 16, endpoint=False):
            for sg, col in ((1, BLUE), (-1, RUST)):
                p, w = Qd.ruling_lines_hyperboloid(th, sg)
                assert Qd.line_intersection(hyp, p, w) == "line"
                seg = p + np.outer(ts, w)
                ax.plot(*seg.T, color=col, lw=1.1)
        ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-1.8, 1.8))
        ax.set_box_aspect((1, 1, 1), zoom=1.2)
        ax.set_axis_off()
        ax.view_init(elev=15, azim=-60 + 6 * fr)
        ax.set_title("one-sheet hyperboloid: two rulings", fontsize=11)
        ax = axs[1]
        ax.clear()
        s = np.linspace(-1, 1, 21)
        X, Y = np.meshgrid(s, s)
        ax.plot_surface(X, Y, X**2 - Y**2, color=GREY, alpha=0.18, lw=0)
        for c in np.linspace(-0.5, 0.5, 9):
            for sg, col in ((1, BLUE), (-1, RUST)):
                p = np.array([c, sg * c, 0.0])
                w = np.array([1.0, -sg, 4 * c])
                assert Qd.line_intersection(hp, p, w) == "line"
                tt = np.linspace(-1 + abs(c), 1 - abs(c), 2)  # |x|, |y| ≤ 1
                seg = p + np.outer(tt, w)
                ax.plot(*seg.T, color=col, lw=1.1)
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-1.1, 1.1))
        ax.set_box_aspect((1, 1, 1), zoom=1.2)
        ax.set_axis_off()
        ax.view_init(elev=22, azim=-60 + 6 * fr)
        ax.set_title("hyperbolic paraboloid: two rulings", fontsize=11)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-cylinder",
    node=NODE,
    caption="Рис. 14, пропозиції 4–5: циліндрична квадрика. Якщо U = Ker Q = Ker q ∩ Ker l ≠ 0, то Q інваріантна щодо переносів на U, і X = X₀ + U, де X₀ = X ∩ S₀ — квадрика в площині S₀ меншої розмірності. Еліптичний (x² + y²/… = 1), гіперболічний (x² − y² = 1) і параболічний (x² = y) циліндри: U = ⟨e₃⟩, X₀ (рудий) — коніка в площині z = 0. Невироджена квадрика має не більше одного центру: у циліндрів центри утворюють пряму (еліптичний, гіперболічний) або їх немає (параболічний).",
    kind="webp",
    fps=12,
)
def cylinder(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(13.0, 4.8))
    axs = [fig.add_subplot(1, 3, i + 1, projection="3d") for i in range(3)]
    fig.subplots_adjust(0, 0, 1, 0.92, wspace=0.0)
    u = np.linspace(0, 2 * np.pi, 60)
    s = np.linspace(-1.3, 1.3, 40)
    curves = [
        ("elliptic cylinder", [np.array([np.cos(u), 0.6 * np.sin(u)])]),
        (
            "hyperbolic cylinder",
            [np.array([np.cosh(s), np.sinh(s)]), np.array([-np.cosh(s), np.sinh(s)])],
        ),
        ("parabolic cylinder", [np.array([s, s**2 - 0.8])]),
    ]
    z = np.linspace(-1.2, 1.2, 2)

    def update(fr):
        for ax, (name, cs) in zip(axs, curves, strict=True):
            ax.clear()
            for c in cs:
                X = np.repeat(c[0][None, :], 2, axis=0)
                Y = np.repeat(c[1][None, :], 2, axis=0)
                Z = np.repeat(z[:, None], c.shape[1], axis=1)
                ax.plot_surface(X, Y, Z, color=BLUE, alpha=0.25, lw=0)
                for k in range(0, c.shape[1], 4):
                    ax.plot([c[0][k]] * 2, [c[1][k]] * 2, z, color=BLUE, lw=0.6)
                ax.plot(c[0], c[1], 0 * c[0], color=RUST, lw=2.4)
            sq = np.array([[-2, -2, 0], [2, -2, 0], [2, 2, 0], [-2, 2, 0], [-2, -2, 0]])
            ax.plot(*sq.T, color=GREY, lw=0.8)
            ax.plot([0, 0], [0, 0], [-1.4, 1.4], color=INK, lw=1.2)
            ax.text(0.05, 0.05, 1.45, "$U$", fontsize=11)
            ax.text(1.7, 1.7, 0.0, "$S_0$", fontsize=11, color=GREY)
            ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-1.5, 1.5))
            ax.set_box_aspect((1, 1, 0.8), zoom=1.2)
            ax.set_axis_off()
            ax.view_init(elev=20, azim=-60 + 6 * fr)
            ax.set_title(name, fontsize=11)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-f3",
    node=NODE,
    caption="Зауваження 1: над 𝔽₃ теорема 1 хибна. Рівняння x₁² + x₁x₂ + 1 = 0 (сині кола) і x₂² + x₁x₂ + 1 = 0 (руді хрестики) мають у 𝔽₃² ті самі розв'язки (1, 1) і (2, 2) = (−1, −1), хоча коефіцієнти (1, 1, 0, 1) і (0, 1, 1, 1) непропорційні. Над нескінченним полем так не буває: множина точок квадрики визначає рівняння з точністю до множника (праворуч — над ℝ простір квадратичних функцій, що обертаються в нуль на 60 точках еліпса, одновимірний: сингулярні числа матриці мономів, одне з них нуль).",
)
def f3(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.0, 4.6))
    c1 = {(2, 0): 1, (1, 1): 1, (0, 0): 1}
    c2 = {(0, 2): 1, (1, 1): 1, (0, 0): 1}
    p1, p2 = Qd.points_mod_p(c1, 3), Qd.points_mod_p(c2, 3)
    for i in range(3):
        for j in range(3):
            a1.plot(i, j, "o", color=GREY, ms=7)
    for x, y in p1:
        a1.plot(x, y, "o", mfc="none", mec=BLUE, ms=20, mew=2.2)
    for x, y in p2:
        a1.plot(x, y, "x", color=RUST, ms=14, mew=2.5)
    a1.set(
        xticks=[0, 1, 2],
        yticks=[0, 1, 2],
        xlim=(-0.5, 2.5),
        ylim=(-0.5, 2.5),
        xlabel="$x_1$",
        ylabel="$x_2$",
        title=r"$\mathbb{F}_3^2$: same conic, two equations",
    )
    a1.set_aspect("equal")
    _spines(a1)
    Q = Qd.AffQuad.make(np.diag([1 / 4, 1]), None, -1)
    pts = Qd.sample_points(Q, 60, seed=1)
    sv = np.linalg.svd(Qd.veronese(pts), compute_uv=False)
    a2.semilogy(range(1, len(sv) + 1), sv + 1e-17, "o-", color=BLUE)
    a2.set(
        xlabel="index",
        ylabel="singular value",
        title="over $\\mathbb{R}$: 1-dim kernel (Theorem 1)",
        xticks=range(1, 7),
    )
    _spines(a2)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-paraboloid",
    node=NODE,
    caption="Рис. 17, задача 2, пропозиція 6. Ліворуч: парабола y = x²; прямі особливого напряму Ker q (вертикальні, руді) перетинають її рівно в одній точці і трансверсально, а для кожного неособливого напряму (сині) є пряма цього напряму, що параболу не перетинає. Праворуч: параболоїд у евклідовій площині після повороту й переносу, x′ = R(x, x²·0.5) + t. Вершина — єдина точка, де нормаль паралельна особливому напряму (пропозиція 6); пряма через вершину особливого напряму — вісь. Знайдено функцією `paraboloid_vertex`.",
)
def paraboloid(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 5.2))
    Q = Qd.AffQuad.make(np.diag([1.0, 0.0]), [0, -1], 0)
    _zero_set(a1, Q, lim=3)
    for x0 in (-1.5, -0.5, 0.7, 1.6):
        a1.axvline(x0, color=RUST, lw=1.0)
        a1.plot(x0, x0**2, "o", color=RUST, ms=5)
    for slope, icpt in ((0.6, -1.0), (-1.2, -1.2), (2.0, -1.6)):
        xs = np.array([-3, 3])
        a1.plot(xs, slope * xs + icpt, color=BLUE, lw=1.0)
        assert Qd.line_intersection(Q, [0, icpt], [1, slope]) == []
    a1.set(xlim=(-3, 3), ylim=(-2, 4), title="special direction meets once; others can miss")
    a1.set_aspect("equal")
    _spines(a1)
    th = 0.6
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    t = np.array([1.0, -0.5])
    Q0 = Qd.AffQuad.make(np.diag([0.5, 0.0]), [0, -1], 0)
    Qm = Q0.transform(R.T, -R.T @ t)
    _zero_set(a2, Qm, lim=4)
    v, e = Qd.paraboloid_vertex(Qm)
    if e @ (R @ [0, 1]) < 0:
        e = -e
    a2.plot(*v, "o", color=RUST, ms=8)
    a2.plot(*np.array([v - 3 * e, v + 4 * e]).T, color=RUST, lw=1.2, ls="--")
    n = Qm.grad(v)
    n = n / np.linalg.norm(n)
    a2.annotate(
        "", xy=v - 0.9 * n, xytext=v, arrowprops={"arrowstyle": "-|>", "color": GREEN, "lw": 1.8}
    )
    tang = np.array([-n[1], n[0]])
    a2.plot(*np.array([v - 2 * tang, v + 2 * tang]).T, color=GREEN, lw=1)
    for p in Qd.sample_points(Qm, 3, seed=4, box=2):
        g = Qm.grad(p)
        g = g / np.linalg.norm(g)
        a2.annotate(
            "", xy=p - 0.7 * g, xytext=p, arrowprops={"arrowstyle": "-|>", "color": GREY, "lw": 1.2}
        )
    a2.text(*(v + 3.2 * e + np.array([0.1, 0.0])), "axis", color=RUST)
    a2.text(*(v + np.array([0.15, -0.45])), "vertex", color=RUST)
    a2.set(xlim=(-4, 4), ylim=(-4, 4), title="vertex: normal $\\parallel$ Ker $q$ (Prop. 6)")
    a2.set_aspect("equal")
    _spines(a2)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-transitivity",
    node=NODE,
    caption="Теорема 2: група G(X) афінних перетворень, що зберігають квадрику, транзитивна. Ліворуч — гіпербола x² − y² = 1: лоренцеві «бусти» з O(1, 1) рухають точки вздовж гілки, а відбиття x ↦ −x міняє гілки (V = ⟨x⟩ ⊕ ⟨x⟩^⊥, φ — ізоморфізм псевдоевклідових просторів). Посередині — конус x² − y² = 0 (пара прямих): O(1, 1) транзитивна на точках без вершини 0, а вершину нікуди не переводить. Праворуч — парабола y = x²: перетворення f_a(y + te) = y + a + (t + 2u̇(a, y) + u(a))e переносять параболу вздовж себе.",
    kind="webp",
    fps=12,
)
def transitivity(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.6))
    s = np.linspace(-2.2, 2.2, 200)
    base = np.linspace(-1.2, 1.2, 7)

    def boost(phi):
        return np.array([[np.cosh(phi), np.sinh(phi)], [np.sinh(phi), np.cosh(phi)]])

    def update(fr):
        phi = 0.9 * np.sin(2 * np.pi * fr / 60)
        for ax in axs:
            ax.clear()
        ax = axs[0]
        ax.plot(np.cosh(s), np.sinh(s), color=INK, lw=2)
        ax.plot(-np.cosh(s), np.sinh(s), color=INK, lw=2)
        pts = np.array([[np.cosh(b), np.sinh(b)] for b in base])
        moved = pts @ boost(phi).T
        ax.plot(*moved.T, "o", color=RUST, ms=7)
        ax.plot(*(-moved).T, "o", color=BLUE, ms=7)
        ax.set_title(f"hyperbola, boost $\\varphi={phi:+.2f}$", fontsize=11)
        ax = axs[1]
        ax.plot(1.5 * s, 1.5 * s, color=INK, lw=2)
        ax.plot(1.5 * s, -1.5 * s, color=INK, lw=2)
        pts = np.array(
            [[b, b] for b in base if abs(b) > 1e-9] + [[b, -b] for b in base if abs(b) > 1e-9]
        )
        ax.plot(*(pts @ boost(phi).T).T, "o", color=GREEN, ms=6)
        ax.plot(0, 0, "s", color=RUST, ms=8)
        ax.set_title("cone $x^2-y^2=0$: vertex fixed", fontsize=11)
        ax = axs[2]
        ax.plot(s, s**2, color=INK, lw=2)
        a = 1.0 * np.sin(2 * np.pi * fr / 60)
        ys = base
        for y in ys:
            y2, t2 = Qd.paraboloid_shift([1.0], [a], [y], y * y)
            ax.plot(y2[0], t2, "o", color=PURPLE, ms=7)
        ax.set_title(f"parabola, $f_a$, $a={a:+.2f}$", fontsize=11)
        for ax in axs:
            ax.set(xlim=(-3.2, 3.2), ylim=(-3.2, 3.2))
            ax.set_aspect("equal")
            ax.axhline(0, color=GREY, lw=0.6)
            ax.axvline(0, color=GREY, lw=0.6)
            _spines(ax)
        axs[2].set_ylim(-0.6, 5.8)
        axs[2].set_xlim(-3.2, 3.2)

    return FuncAnimation(fig, update, frames=60)
