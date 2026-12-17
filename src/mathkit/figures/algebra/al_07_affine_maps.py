"""Вінберг, гл. 7 §2 — афінні відображення: диференціал φ(pq) = f(p)f(q) і деформація сітки,
лінії рівня афінно-лінійних функцій і барицентричні координати, спряження перенесення (12),
композиція гомотетій (задача 2), теорема 1 і інваріанти афінної геометрії, обертова webp — куб у
паралелепіпед (задача 3), шість значень простого відношення (задача 5), трикутник за точками на
сторонах (задача 6)."""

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
NODE = "al.07.02"
GREY = "#bbbbbb"
PHI = np.array([[1.1, 0.6], [-0.3, 0.9]])
SHIFT = np.array([5.5, 0.8])
F = A.affine_hom(PHI, SHIFT)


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


def _grid(ax, m, lo=-0.5, hi=3.5, color=GREY):
    for t in np.linspace(lo, hi, 9):
        for seg in (np.array([[t, lo], [t, hi]]), np.array([[lo, t], [hi, t]])):
            ax.plot(*A.apply_hom(m, seg).T, color=color, lw=0.7)


@figure(
    f"{NODE}-differential",
    node=NODE,
    caption="Означення 1, формули (4)–(6). Афінне f переводить сітку в сітку з паралелограмів (праворуч). Три пари точок p, q з однаковим вектором pq (ліворуч, синій) переходять у пари з однаковим вектором f(p)f(q) = φ(pq) (праворуч, іржавий): φ = df не залежить від точки, в якій її обчислюємо. Зеленим — вектор b = o′f(o) з векторизованої форми f(x) = φ(x) + b.",
)
def differential(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(11.0, 5.2))
    _grid(ax, np.eye(3))
    _grid(ax, F)
    v = np.array([1.2, 0.5])
    for p in (np.array([0.2, 0.4]), np.array([1.5, 2.2]), np.array([2.0, 0.6])):
        _arrow(ax, p, p + v, BLUE, lw=2)
        fp, fq = A.apply_hom(F, np.array([p, p + v]))
        _arrow(ax, fp, fq, RUST, lw=2)
    o = np.zeros(2)
    _arrow(ax, o, SHIFT, GREEN, lw=1.4, ls="--")
    ax.text(2.6, -0.1, r"$b=\overrightarrow{o'f(o)}$", color=GREEN, fontsize=12)
    ax.text(0.3, 3.8, r"$S$:  $\overrightarrow{pq}$ fixed", color=BLUE, fontsize=13)
    ax.text(
        6.6,
        4.4,
        r"$S'$:  $\overrightarrow{f(p)f(q)}=\varphi(\overrightarrow{pq})$",
        color=RUST,
        fontsize=13,
    )
    ax.plot(*o, "o", color=INK)
    ax.text(-0.35, -0.35, "$o=o'$", fontsize=11)
    _clean(ax)
    return fig


TRI = np.array([[0.0, 0.0], [4.0, 0.0], [1.3, 3.2]])


@figure(
    f"{NODE}-level-sets",
    node=NODE,
    caption="Афінно-лінійні функції (означення 2, (9)–(11)). Ліворуч: f(x) = 0.8x₁ − 0.5x₂ + 1 — лінії рівня f = c паралельні, з напрямком ker df, і рівновіддалені при рівномірному кроці c (кольором — значення f). Праворуч — пропозиція 4: кожна барицентрична координата xᵢ відносно p₀, p₁, p₂ — афінно-лінійна функція; її лінії рівня паралельні стороні навпроти pᵢ, і xᵢ = 1 у вершині pᵢ, xᵢ = 0 на протилежній стороні.",
)
def level_sets(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 5.2))
    xs = np.linspace(-3, 3, 200)
    gx, gy = np.meshgrid(xs, xs)
    cs = a1.contourf(gx, gy, 0.8 * gx - 0.5 * gy + 1, levels=14, cmap="RdBu_r")
    a1.contour(gx, gy, 0.8 * gx - 0.5 * gy + 1, levels=14, colors=INK, linewidths=0.5)
    _arrow(a1, np.array([0.0, 0.0]), np.array([1.6, -1.0]), INK, lw=2)
    a1.text(1.6, -1.4, r"$\nabla f$", fontsize=12)
    a1.set_title(r"$f(x)=0.8x_1-0.5x_2+1$", fontsize=12)
    fig.colorbar(cs, ax=a1, shrink=0.8)
    a1.set_aspect("equal")
    a2.add_patch(Polygon(TRI, closed=True, fc="none", ec=INK, lw=1.5))
    cols = (BLUE, RUST, GREEN)
    for i in range(3):
        j, k = [t for t in range(3) if t != i]
        for c in np.linspace(-0.5, 1.5, 9):
            # пряма xᵢ = c: точки c·pᵢ + (1 − c)·((1 − s)pⱼ + s pₖ)
            s = np.array([-1.5, 2.5])
            pts = c * TRI[i] + (1 - c) * ((1 - s)[:, None] * TRI[j] + s[:, None] * TRI[k])
            a2.plot(*pts.T, color=cols[i], lw=0.8, alpha=0.7)
        a2.text(
            *(TRI[i] + np.array([-0.35, -0.35]) + 0.2 * i), f"$p_{i}$", fontsize=13, color=cols[i]
        )
    a2.set(xlim=(-1.5, 5.5), ylim=(-1.5, 4.5), title="barycentric coordinates are affine-linear")
    a2.set_aspect("equal")
    a2.set_axis_off()
    return fig


@figure(
    f"{NODE}-conjugation",
    node=NODE,
    caption="Пропозиція 5, (12): f t_a f⁻¹ = t_{df(a)}. Йдемо з точки q: f⁻¹ (сірий) переводить її в p, перенесення t_a (синій) — у p + a, f (сірий) — у f(p + a) = q + df(a). Результат — перенесення на вектор df(a) (іржавий), однаковий для всіх q. Тому Trans(S) — нормальна підгрупа GA(S), ядро гомоморфізму d: GA(S) → GL(V).",
)
def conjugation(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(11.0, 5.2))
    _grid(ax, np.eye(3))
    _grid(ax, F)
    a = np.array([1.0, 0.4])
    da = PHI @ a
    finv = np.linalg.inv(F)
    for q in (np.array([6.2, 1.4]), np.array([7.6, 2.8])):
        p = A.apply_hom(finv, q[None])[0]
        _arrow(ax, q, p, GREY, lw=1.0, ls="--")
        _arrow(ax, p, p + a, BLUE, lw=2.2)
        _arrow(ax, p + a, q + da, GREY, lw=1.0, ls="--")
        _arrow(ax, q, q + da, RUST, lw=2.4)
        ax.plot(*q, "o", color=INK, ms=4)
        ax.text(*(q + np.array([-0.3, -0.35])), "$q$", fontsize=12)
        ax.text(*(p + np.array([-0.2, -0.35])), "$p$", fontsize=12)
    ax.text(0.2, 3.8, r"$t_a$ in $S$", color=BLUE, fontsize=13)
    ax.text(6.4, 4.4, r"$ft_af^{-1}=t_{df(a)}$ in $S'$", color=RUST, fontsize=13)
    _clean(ax)
    return fig


@figure(
    f"{NODE}-homotheties",
    node=NODE,
    caption="Приклад 2 і задача 2: композиція гомотетій H(c₂, μ)H(c₁, λ). Ліворуч: λ = 2, μ = −0.75, λμ = −1.5 ≠ 1 — результат знову гомотетія, коефіцієнт λμ, центр c (зелений) на прямій c₁c₂; трикутник (сірий) → після H₁ (синій) → після H₂ (іржавий). Праворуч: λ = 2, μ = ½, λμ = 1 — диференціал тотожний, нерухомої точки немає, і композиція — нетривіальне перенесення на (1 − μ)·c₁c₂ (зелена стрілка). Так «згортаються» гомотетії в групі GA: {гомотетії} ∪ {перенесення} — підгрупа, df = λE.",
)
def homotheties(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(12.0, 5.4))
    c1, c2 = np.array([0.0, 0.0]), np.array([3.0, 1.0])
    tri = np.array([[0.6, 0.8], [1.4, 0.7], [1.0, 1.5]])
    for ax, (lam, mu) in zip(axes, ((2.0, -0.75), (2.0, 0.5)), strict=True):
        h1, h2 = A.homothety(c1, lam), A.homothety(c2, mu)
        t1 = A.apply_hom(h1, tri)
        t2 = A.apply_hom(h2, t1)
        for t, col in ((tri, GREY), (t1, BLUE), (t2, RUST)):
            ax.add_patch(Polygon(t, closed=True, fc=col, alpha=0.35, ec=col, lw=1.5))
        for q in t1:
            ax.plot(*np.array([c1, q]).T, color=BLUE, lw=0.5, ls=":")
        for p, q in zip(t1, t2, strict=True):
            ax.plot(*np.array([c2, p]).T, color=RUST, lw=0.5, ls=":")
            ax.plot(*np.array([c2, q]).T, color=RUST, lw=0.5, ls=":")
        kind, _k, data = A.classify_scalar(h2 @ h1)
        ax.plot(*np.array([c1, c2]).T, color=INK, lw=0.8)
        ax.plot(*c1, "o", color=BLUE)
        ax.plot(*c2, "o", color=RUST)
        ax.text(*(c1 + np.array([-0.5, -0.4])), "$c_1$", fontsize=12)
        ax.text(*(c2 + np.array([0.1, -0.4])), "$c_2$", fontsize=12)
        if kind == "homothety":
            ax.plot(*data, "o", color=GREEN, ms=8)
            ax.plot(*np.array([data, c1]).T, color=GREEN, lw=0.8, ls="--")
            ax.text(*(data + np.array([0.15, 0.2])), "$c$", fontsize=12, color=GREEN)
            for p, q in zip(tri, t2, strict=True):
                ax.plot(*np.array([data, p]).T, color=GREEN, lw=0.5, ls="--")
                ax.plot(*np.array([data, q]).T, color=GREEN, lw=0.5, ls="--")
            ax.set_title(rf"$\lambda\mu={lam * mu:g}$: homothety with centre $c$", fontsize=12)
        else:
            _arrow(ax, tri[0], tri[0] + data, GREEN, lw=2.2)
            ax.set_title(
                r"$\lambda\mu=1$: translation by $(1-\mu)\,\overrightarrow{c_1c_2}$", fontsize=12
            )
        _clean(ax)
    return fig


@figure(
    f"{NODE}-invariants",
    node=NODE,
    caption="Теорема 1 і предмет афінної геометрії (с. 288). Афінне перетворення, що переводить трикутник p₀p₁p₂ у q₀q₁q₂, єдине; разом з трикутником воно переводить квадрат у паралелограм, коло — в еліпс, середини сторін — у середини, медіани — в медіани, центр мас — у центр мас (зелена точка), а паралельні прямі — у паралельні. Не зберігаються довжини, кути, «квадратність», «круглість». Тому в афінній геометрії всі трикутники (і всі паралелограми, і всі еліпси) рівні.",
)
def invariants(rng: np.random.Generator) -> plt.Figure:
    src = np.array([[0.0, 0.0], [2.0, 0.0], [0.0, 2.0]])
    dst = np.array([[5.0, 0.5], [8.0, 1.5], [6.0, 3.6]])
    m = A.affine_through(src, dst)
    fig, ax = plt.subplots(figsize=(12.0, 4.8))
    square = np.array([[1.1, 1.1], [1.9, 1.1], [1.9, 1.9], [1.1, 1.9]]) + np.array([0.3, 0.3])
    t = np.linspace(0, 2 * np.pi, 100)
    circle = np.column_stack([-0.9 + 0.6 * np.cos(t), 1.0 + 0.6 * np.sin(t)])
    for shape_src, col in ((src, BLUE), (square, RUST), (circle, PURPLE)):
        shape_dst = A.apply_hom(m, shape_src)
        for shp in (shape_src, shape_dst):
            ax.add_patch(Polygon(shp, closed=True, fc=col, alpha=0.2, ec=col, lw=1.5))
    for tri in (src, dst):
        mids = (tri + np.roll(tri, -1, axis=0)) / 2
        for v, mpt in zip(tri, np.roll(mids, -1, axis=0), strict=True):
            ax.plot(*np.array([v, mpt]).T, color=INK, lw=0.7, ls="--")
        ax.plot(*tri.mean(axis=0), "o", color=GREEN, ms=7)
    for i, (p, q) in enumerate(zip(src, dst, strict=True)):
        ax.text(*(p + np.array([-0.25, -0.3])), f"$p_{i}$", fontsize=12)
        ax.text(*(q + np.array([0.08, -0.3])), f"$q_{i}$", fontsize=12)
    _arrow(ax, np.array([2.7, 0.3]), np.array([4.6, 0.3]), INK, lw=1.5)
    ax.text(3.5, 0.5, "$f$", fontsize=14)
    ax.set(xlim=(-1.8, 10.0), ylim=(-0.6, 5.6))
    _clean(ax)
    return fig


@figure(
    f"{NODE}-cube",
    node=NODE,
    caption="Задача 3: усі паралелепіпеди афінно рівні. Афінне f з f(o) = o′ і φ(eᵢ) = aᵢ (теорема 1 для вершини o і трьох сусідніх) переводить куб (синій) у паралелепіпед на векторах a₁, a₂, a₃ (іржавий): вершина o + Σεᵢeᵢ (εᵢ ∈ {0, 1}) переходить в o′ + Σεᵢaᵢ. Діагоналі (сірі) переходять у діагоналі й перетинаються в центрі мас — образі центра куба.",
    kind="webp",
    fps=12,
)
def cube(rng: np.random.Generator) -> FuncAnimation:
    verts = np.array(list(itertools.product((0, 1), repeat=3)), dtype=float)
    edges = [
        (i, j)
        for i, j in itertools.combinations(range(8), 2)
        if np.abs(verts[i] - verts[j]).sum() == 1
    ]
    a = np.array([[1.6, 0.3, 0.0], [0.7, 1.2, 0.1], [0.4, 0.5, 1.3]]).T
    o2 = np.array([1.8, 0.0, 0.0])
    m = A.affine_hom(a, o2)
    par = A.apply_hom(m, verts)
    fig = plt.figure(figsize=(6.6, 6.2))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 1)

    def update(fr):
        ax.clear()
        for pts, col in ((verts, BLUE), (par, RUST)):
            for i, j in edges:
                ax.plot(*np.array([pts[i], pts[j]]).T, color=col, lw=2)
            for i in range(4):
                ax.plot(*np.array([pts[i], pts[7 - i]]).T, color=GREY, lw=0.8)
            ax.scatter(*pts.mean(axis=0), color=GREEN, s=30)
        ax.set(xlim=(-0.2, 4.6), ylim=(-1.0, 3.0), zlim=(-0.6, 2.0))
        ax.set_box_aspect((4.8, 3.0, 2.2), zoom=1.1)
        ax.set_axis_off()
        ax.view_init(elev=18, azim=-70 + 6 * fr)
        ax.set_title(r"cube $\to$ parallelepiped", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-ratio-orbit",
    node=NODE,
    caption="Задача 5: просте відношення (p₁, p₂, p₃) = c при шести перестановках точок набуває значень c, 1/c, −(1 + c), −1/(1 + c), −(1 + c)/c, −c/(1 + c) — шість графіків над віссю c. Вертикаль при довільному c перетинає їх у шести різних точках, а при c = 1 (p₃ — середина відрізка p₁p₂), c = −2 і c = −½ (одна з точок — середина відрізка між двома іншими) — лише у трьох. Це мінімум над ℝ; над ℂ при c² + c + 1 = 0 значень два, над 𝔽₃ — одне.",
)
def ratio_orbit(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10.0, 5.6))
    cs = np.linspace(-4, 4, 4001)
    funcs = (
        (lambda c: c, "$c$"),
        (lambda c: 1 / c, "$1/c$"),
        (lambda c: -(1 + c), "$-(1+c)$"),
        (lambda c: -1 / (1 + c), "$-1/(1+c)$"),
        (lambda c: -(1 + c) / c, "$-(1+c)/c$"),
        (lambda c: -c / (1 + c), "$-c/(1+c)$"),
    )
    colors = (BLUE, RUST, GREEN, PURPLE, GOLD, INK)
    with np.errstate(divide="ignore", invalid="ignore"):
        for (fn, lab), col in zip(funcs, colors, strict=True):
            y = fn(cs)
            y[np.abs(y) > 6] = np.nan
            ax.plot(cs, y, color=col, lw=1.8, label=lab)
    for c in (1.0, -2.0, -0.5):
        ax.axvline(c, color=GREY, lw=1, ls="--")
        for v in A.ratio_orbit(c):
            ax.plot(c, float(v), "o", color=INK, ms=6)
    ax.axvline(2.5, color=GREY, lw=1)
    for v in A.ratio_orbit(2.5):
        ax.plot(2.5, float(v), "s", color=RUST, ms=5)
    ax.set(
        xlim=(-4, 4),
        ylim=(-6, 6),
        xlabel="$c$",
        title="six permutations: 6 values, 3 at $c=1,-2,-1/2$",
    )
    ax.legend(frameon=False, ncol=3, loc="lower left", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-task-triangle",
    node=NODE,
    caption="Задача 6: відновити трикутник pqr за точками u ∈ qr, v ∈ rp, w ∈ pq, що ділять сторони у відношеннях λ:1, μ:1, ν:1 (тут 2, ½, 3). Гомотетії з центрами u, v, w і коефіцієнтами −λ, −μ, −ν переводять r ↦ q, p ↦ r, q ↦ p, тож їхня композиція H_u H_v H_w — гомотетія з коефіцієнтом −λμν = −3 і нерухомою точкою q. Знайшовши q як центр, отримуємо p = H_w(q) і r = H_v(p). Якщо −λμν = 1 (умова Менелая λμν = −1), композиція — перенесення, і розв'язку немає або їх безліч.",
)
def task_triangle(rng: np.random.Generator) -> plt.Figure:
    p, q, r = np.array([0.0, 0]), np.array([4.0, 0]), np.array([1.0, 3])
    lam, mu, nu = 2.0, 0.5, 3.0
    u, v, w = (q + lam * r) / (1 + lam), (r + mu * p) / (1 + mu), (p + nu * q) / (1 + nu)
    pp, qq, rr = A.triangle_from_ratios(u, v, w, lam, mu, nu)
    fig, ax = plt.subplots(figsize=(7.4, 5.6))
    ax.add_patch(Polygon(np.array([pp, qq, rr]), closed=True, fc=BLUE, alpha=0.12, ec=BLUE, lw=1.8))
    for a, b, c, col in ((r, q, u, RUST), (p, r, v, GREEN), (q, p, w, PURPLE)):
        _arrow(ax, a + 0.05 * (b - a), b - 0.05 * (b - a), col, lw=1.2, ls="--")
        ax.plot(*c, "o", color=col, ms=8)
    for pt, name, off in ((pp, "p", (-0.3, -0.3)), (qq, "q", (0.1, -0.3)), (rr, "r", (0.0, 0.12))):
        ax.text(*(pt + off), f"${name}$", fontsize=14)
    for pt, name, off in ((u, "u", (0.12, 0.05)), (v, "v", (-0.35, 0.05)), (w, "w", (-0.1, -0.35))):
        ax.text(*(pt + off), f"${name}$", fontsize=14)
    ax.text(2.6, 2.6, r"$H_u: r\mapsto q$  ($-\lambda$)", color=RUST, fontsize=11)
    ax.text(-1.2, 2.2, r"$H_v: p\mapsto r$  ($-\mu$)", color=GREEN, fontsize=11)
    ax.text(1.0, -0.8, r"$H_w: q\mapsto p$  ($-\nu$)", color=PURPLE, fontsize=11)
    ax.set(xlim=(-1.6, 5.2), ylim=(-1.1, 3.5))
    _clean(ax)
    return fig


@figure(
    f"{NODE}-task-newton",
    node=NODE,
    caption="Задача 4: афінна інваріантність методу Ньютона. Функція f(x) = x₁⁴ + x₁x₂ + x₂² у координатах x (праворуч) і та сама функція g(y) = f(Py + q) у «перекошених» координатах y (ліворуч). Ітерації Ньютона (іржаві) з y₀ і з x₀ = Py₀ + q відповідають одна одній точку в точку: x_k = Py_k + q. Градієнтний спуск (сині) з тим самим кроком η = 0.02 — ні: у координатах y він повзе вздовж витягнутої долини зовсім іншим шляхом (пунктир — образ y-траєкторії в x-координатах). Через це Ньютон і його наближення (natural gradient, K-FAC, Adam як діагональне передобумовлення) нечутливі до масштабу параметрів.",
)
def task_newton(rng: np.random.Generator) -> plt.Figure:
    def f(x1, x2):
        return x1**4 + x1 * x2 + x2**2

    def f_grad(x):
        return np.array([4 * x[0] ** 3 + x[1], x[0] + 2 * x[1]])

    def f_hess(x):
        return np.array([[12 * x[0] ** 2, 1.0], [1.0, 2.0]])

    p = np.array([[1.5, 0.8], [0.3, 0.9]])
    q = np.array([0.3, -0.2])

    def g_grad(y):
        return p.T @ f_grad(p @ y + q)

    def g_hess(y):
        return p.T @ f_hess(p @ y + q) @ p

    x0 = np.array([1.2, -1.2])
    y0 = np.linalg.solve(p, x0 - q)
    yn, xn = A.newton_path(g_grad, g_hess, y0, 7), A.newton_path(f_grad, f_hess, x0, 7)
    yg, xg = A.gd_path(g_grad, y0, 0.02, 80), A.gd_path(f_grad, x0, 0.02, 80)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 5.2))
    lo, hi = np.vstack([yn, yg]).min(axis=0) - 0.4, np.vstack([yn, yg]).max(axis=0) + 0.4
    gy1, gy2 = np.meshgrid(np.linspace(lo[0], hi[0], 300), np.linspace(lo[1], hi[1], 300))
    xx1 = p[0, 0] * gy1 + p[0, 1] * gy2 + q[0]
    xx2 = p[1, 0] * gy1 + p[1, 1] * gy2 + q[1]
    a1.contour(gy1, gy2, np.log1p(f(xx1, xx2) + 0.1), levels=25, colors=GREY, linewidths=0.6)
    xs = np.linspace(-1.6, 1.6, 300)
    gx1, gx2 = np.meshgrid(xs, xs)
    a2.contour(gx1, gx2, np.log1p(f(gx1, gx2) + 0.1), levels=25, colors=GREY, linewidths=0.6)
    for ax, npath, gpath, title in (
        (a1, yn, yg, "coordinates $y$: $g(y)=f(Py+q)$"),
        (a2, xn, xg, "coordinates $x$"),
    ):
        ax.plot(*npath.T, "o-", color=RUST, lw=1.8, ms=4, label="Newton")
        ax.plot(*gpath.T, "-", color=BLUE, lw=1.6, label="gradient descent")
        ax.set_title(title, fontsize=12)
        ax.legend(frameon=False, loc="upper right")
        ax.spines[["top", "right"]].set_visible(False)
    a2.plot(*(yg @ p.T + q).T, "--", color=BLUE, lw=1.0)
    a2.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6))
    a2.set_aspect("equal")
    return fig
