"""Гл. IV §10 Шварца (с. 742–759) — заміна змінних у кратних інтегралах: сітка під дифеоморфізмом і
якобіан як локальний коефіцієнт площі (наслідок 6, анімація), полярні координати й нульова межа
(IV, 10; 17), сферичні координати й ортонормований репер (i, j, k) (19)–(20) (обертова webp),
контрприклад t ↦ t² і кратність ν (12), (23₂), збірка Вітні і образ критичних точок (теорема 102₂),
об'єм = основа × висота і визначник Грама (теорема 104, обертова webp), нерівність Адамара (28₂),
площа проєкції × cos θ (теорема 105, обертова webp); задача — об'єм n-кулі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import change_of_variables as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.10"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _xi_demo(t):
    """Демонстраційний дифеоморфізм: поворотне скручування плюс розтяг."""
    x, y = t
    return np.array([x + 0.35 * math.sin(1.3 * y), y + 0.25 * x * x])


@figure(
    f"{NODE}-jacobian-grid",
    node=NODE,
    caption="Теорема 102 і наслідок 6. Ліворуч — сітка квадратиків у площині t, праворуч — їхні образи під дифеоморфізмом ξ(x, y) = (x + 0,35 sin 1,3y, y + 0,25x²). Колір — |det ξ'(t)|. Малий квадрат зі стороною h переходить майже в паралелограм, натягнутий на h·∂ξ/∂t₁ і h·∂ξ/∂t₂ (зауваження після наслідку 6), тож відношення площ → |det ξ'(a)|. Анімація стягує виділений квадрат A до точки a: число над ним — mes ξ(A)/mes A, яке прямує до якобіана в a.",
    kind="webp",
    fps=10,
)
def jacobian_grid(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 5.6))
    a = np.array([0.6, 0.4])
    jac_a = abs(C.jac_det(_xi_demo, a))
    n = 12
    ticks = np.linspace(-1.5, 1.5, n + 1)
    cells = [(ticks[i], ticks[j]) for i in range(n) for j in range(n)]
    h = ticks[1] - ticks[0]
    colors = [abs(C.jac_det(_xi_demo, np.array([x + h / 2, y + h / 2]))) for x, y in cells]
    norm = plt.Normalize(min(colors), max(colors))
    cmap = plt.get_cmap("viridis")
    rs = np.geomspace(0.6, 0.02, 40)

    def edge(x0, y0, s, k=12):
        e = np.linspace(0, 1, k)
        return np.concatenate(
            [
                np.column_stack([x0 + s * e, np.full(k, y0)]),
                np.column_stack([np.full(k, x0 + s), y0 + s * e]),
                np.column_stack([x0 + s - s * e, np.full(k, y0 + s)]),
                np.column_stack([np.full(k, x0), y0 + s - s * e]),
            ]
        )

    def update(fr):
        for ax in axs:
            ax.clear()
        for (x, y), c in zip(cells, colors, strict=True):
            sq = edge(x, y, h)
            axs[0].fill(sq[:, 0], sq[:, 1], color=cmap(norm(c)), alpha=0.55, lw=0.3, ec="white")
            img = np.array([_xi_demo(p) for p in sq])
            axs[1].fill(img[:, 0], img[:, 1], color=cmap(norm(c)), alpha=0.55, lw=0.3, ec="white")
        r = rs[fr]
        sq = edge(a[0] - r / 2, a[1] - r / 2, r, 30)
        img = np.array([_xi_demo(p) for p in sq])
        axs[0].plot(sq[:, 0], sq[:, 1], color=RUST, lw=2)
        axs[1].plot(img[:, 0], img[:, 1], color=RUST, lw=2)
        area = 0.5 * abs(
            np.dot(img[:, 0], np.roll(img[:, 1], 1)) - np.dot(img[:, 1], np.roll(img[:, 0], 1))
        )
        axs[0].set_title(rf"$A$: square of side {r:.3f} around $a$", fontsize=12)
        axs[1].set_title(
            rf"$\mathrm{{mes}}\,\xi(A)/\mathrm{{mes}}\,A={area / r**2:.4f}$  vs  $|\det\xi'(a)|={jac_a:.4f}$",
            fontsize=12,
        )
        for ax in axs:
            ax.set_aspect("equal")
            _spines(ax)
        axs[0].set(xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), xlabel="$t_1$", ylabel="$t_2$")
        axs[1].set(xlim=(-2.1, 2.1), ylim=(-1.9, 2.4), xlabel="$x_1$", ylabel="$x_2$")

    fig.tight_layout()
    return FuncAnimation(fig, update, frames=len(rs))


@figure(
    f"{NODE}-polar",
    node=NODE,
    caption="(IV, 10; 16)–(17): полярні координати. Прямокутник Ω = ]0, R[ × ]0, 2π[ у площині (r, φ) переходить у круг без розрізу {y = 0, x ≥ 0} — тому P — дифеоморфізм лише на Ω. Однаковим прямокутникам dr dφ відповідають криволінійні клітинки площі ≈ r dr dφ (якобіан r): біля центру вони дрібніші. Межа Ω̇ (руда) і розріз (теж рудий) мають міру нуль, тож інтеграл по Ω̄ і по всьому ℝ² той самий.",
)
def polar(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 5.2), gridspec_kw={"width_ratios": [1.3, 1]})
    R = 1.0
    nr, nphi = 6, 16
    cmap = plt.get_cmap("viridis")
    for i in range(nr):
        for j in range(nphi):
            r0, r1 = R * i / nr, R * (i + 1) / nr
            p0, p1 = 2 * math.pi * j / nphi, 2 * math.pi * (j + 1) / nphi
            col = cmap((r0 + r1) / 2 / R)
            axs[0].fill(
                [r0, r1, r1, r0], [p0, p0, p1, p1], color=col, alpha=0.6, ec="white", lw=0.5
            )
            ph = np.linspace(p0, p1, 20)
            xs = np.concatenate([r0 * np.cos(ph), r1 * np.cos(ph[::-1])])
            ys = np.concatenate([r0 * np.sin(ph), r1 * np.sin(ph[::-1])])
            axs[1].fill(xs, ys, color=col, alpha=0.6, ec="white", lw=0.5)
    axs[0].plot([0, 0, R, R, 0], [0, 2 * math.pi, 2 * math.pi, 0, 0], color=RUST, lw=2)
    axs[1].plot([0, R], [0, 0], color=RUST, lw=2.5)
    axs[1].plot(0, 0, "o", color=RUST, ms=6)
    axs[0].set(
        xlabel="$r$",
        ylabel=r"$\varphi$",
        title=r"$\Omega=\,]0,R[\times]0,2\pi[$ (boundary in rust)",
    )
    axs[1].set(xlabel="$x$", ylabel="$y$", title=r"$P(\Omega)$: disk minus the cut $y=0,\ x\geq 0$")
    axs[1].set_aspect("equal")
    for ax in axs:
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-spherical",
    node=NODE,
    caption="(IV, 10; 18)–(20): сферичні координати й геометричне обчислення якобіана. У точці M = P(r, θ, φ) частинні похідні ∂P/∂r = i (радіальний), ∂P/∂θ = r·j (дотичний до меридіана), ∂P/∂φ = r sin θ·k (дотичний до паралелі); i, j, k — ортонормований репер. Тому «цеглинка» dr × r dθ × r sin θ dφ має об'єм r² sin θ dr dθ dφ. Біля полюсів (sin θ → 0) цеглинки сплющуються — звідси множник sin θ.",
    kind="webp",
    fps=12,
)
def spherical(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(7.2, 6.8))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.93)
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 40), np.linspace(0, np.pi, 20))
    r, th, ph = 1.0, 0.95, 0.7
    M = C.spherical([r, th, ph])
    J = C.spherical_partials(r, th, ph)
    dr, dth, dph = 0.25, 0.25, 0.3

    def brick():
        rs, ts, ps = [r, r + dr], [th, th + dth], [ph, ph + dph]
        corners = {
            (i, j, k): C.spherical([rs[i], ts[j], ps[k]])
            for i in (0, 1)
            for j in (0, 1)
            for k in (0, 1)
        }
        faces = []
        for axis in range(3):
            for s in (0, 1):
                idx = [
                    (i, j, k)
                    for i in (0, 1)
                    for j in (0, 1)
                    for k in (0, 1)
                    if (i, j, k)[axis] == s
                ]
                a, b, c, d = idx[0], idx[1], idx[3], idx[2]
                faces.append([corners[a], corners[b], corners[c], corners[d]])
        return faces

    faces = brick()

    def update(fr):
        ax.clear()
        ax.plot_wireframe(
            np.sin(v) * np.cos(u), np.sin(v) * np.sin(u), np.cos(v), color=GREY, lw=0.4, alpha=0.5
        )
        ax.add_collection3d(
            Poly3DCollection(faces, facecolor=GOLD, edgecolor=INK, alpha=0.55, lw=0.6)
        )
        for col, vec, lab in zip(
            (RUST, BLUE, GREEN),
            J.T,
            (
                r"$\partial P/\partial r=i$",
                r"$\partial P/\partial\theta=rj$",
                r"$\partial P/\partial\varphi=r\sin\theta\,k$",
            ),
            strict=True,
        ):
            ax.quiver(*M, *(0.6 * vec), color=col, lw=2.2, arrow_length_ratio=0.15)
            ax.text(*(M + 0.7 * vec), lab, color=col, fontsize=10)
        ax.plot([0, M[0]], [0, M[1]], [0, M[2]], color=INK, lw=1)
        ax.scatter(*M, color=INK, s=20)
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-1.1, 1.1))
        ax.set_box_aspect((1, 1, 1), zoom=1.15)
        ax.set_axis_off()
        ax.view_init(elev=20, azim=20 + 6 * fr)
        ax.set_title(r"volume element $r^2\sin\theta\,dr\,d\theta\,d\varphi$", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-square-map",
    node=NODE,
    caption="Зауваження після наслідку 1 (IV, 10; 12) і наслідок 2 (23₂). Відображення t ↦ x = t² на ]−1, 1[ не ін'єктивне: кожна x ∈ ]0, 1[ має ν(x) = 2 прообрази. Тому ∫2|t| dt = 2 ≠ 1 = ∫dx — формула (1) без бієктивності хибна, але правильна з кратністю: ∫ f(x) ν(x) dx = ∫ f(t²)|2t| dt. Орієнтована одновимірна формула (теорема 93) натомість дає ∫₋₁¹ 2t dt = 0 — внески двох гілок скорочуються.",
)
def square_map(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 4.8))
    ts = np.linspace(-1, 1, 400)
    ax = axs[0]
    ax.plot(ts, ts**2, color=INK, lw=2)
    for x0 in (0.16, 0.49, 0.81):
        r = math.sqrt(x0)
        ax.plot([-r, r], [x0, x0], color=GREY, lw=1, ls="--")
        ax.plot([-r, r], [x0, x0], "o", color=RUST, ms=6)
    ax.fill_between(ts, 0, 2 * np.abs(ts), color=BLUE, alpha=0.2, label=r"$|\xi'(t)|=2|t|$: area 2")
    ax.set(
        xlabel="$t$", ylabel="$x=t^2$", title=r"$\xi(t)=t^2$: two preimages of each $x\in\,]0,1[$"
    )
    ax.legend(frameon=False, loc="upper center")
    _spines(ax)
    ax = axs[1]
    xs = np.linspace(0, 1, 300)
    grid = np.linspace(-1, 1, 2001)
    nu = [C.multiplicity_1d(lambda t: t * t, x, grid) for x in xs]
    ax.step(xs, nu, where="mid", color=RUST, lw=2, label=r"$\nu(x)=\#\xi^{-1}(x)$")
    ax.fill_between(xs, 0, 1, color=GREY, alpha=0.4, label=r"$1\,dx$: area 1")
    ax.set(xlabel="$x$", ylim=(0, 2.5), title=r"$\int\nu\,dx=2=\int 2|t|\,dt$  (23$_2$)")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-cusp",
    node=NODE,
    caption="Теорема 102₂ на прикладі збірки Вітні ξ(x, y) = (x, y³ + xy), det ξ' = 3y² + x. Ліворуч — площина (x, y) з критичною параболою x = −3y² (руда), на якій якобіан нульовий. Праворуч — образ: критична парабола переходить у криву з вістрям (u, v) = (−3y², −2y³) — множину міри нуль, як і стверджує теорема. Колір — кількість прообразів ν(u, v): 3 усередині вістря, 1 зовні. Це «складка» відображення: формула (23₂) рахує кожну точку стільки разів, скільки листів над нею.",
)
def cusp(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 5.0))
    ys = np.linspace(-1.2, 1.2, 400)
    ax = axs[0]
    X, Y = np.meshgrid(np.linspace(-3, 1.5, 300), np.linspace(-1.2, 1.2, 300))
    ax.contourf(X, Y, 3 * Y**2 + X, levels=[-10, 0, 10], colors=[BLUE, GOLD], alpha=0.25)
    ax.plot(-3 * ys**2, ys, color=RUST, lw=2.4, label=r"$\det\xi'=3y^2+x=0$")
    ax.set(xlabel="$x$", ylabel="$y$", title="source: critical set (rust)", xlim=(-3, 1.5))
    ax.legend(frameon=False, loc="lower right")
    _spines(ax)
    ax = axs[1]
    U, V = np.meshgrid(np.linspace(-3, 1.5, 220), np.linspace(-2.2, 2.2, 220))
    nu = np.vectorize(C.cusp_preimage_count)(U, V)
    ax.contourf(U, V, nu, levels=[0, 2, 4], colors=[GOLD, BLUE], alpha=0.3)
    img = C.cusp_critical_image(ys)
    ax.plot(img[:, 0], img[:, 1], color=RUST, lw=2.4)
    ax.text(-2.4, 0.0, r"$\nu=3$", fontsize=13, color=BLUE)
    ax.text(0.5, 1.2, r"$\nu=1$", fontsize=13, color=INK)
    ax.set(
        xlabel="$u$",
        ylabel="$v$",
        title=r"image: cusp $(-3y^2,-2y^3)$ has measure 0",
        xlim=(-3, 1.5),
        ylim=(-2.2, 2.2),
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-parallelepiped",
    node=NODE,
    caption="Теорема 104 і наслідок 5₂: об'єм паралелепіпеда, натягнутого на X₁, X₂, X₃, дорівнює площі основи (паралелограм X₁, X₂ — синій) на довжину висоти Y₃ — складової X₃, ортогональної до основи (руда). Він дорівнює |det(X₁, X₂, X₃)| і √det((Xᵢ|Xⱼ)) (визначник Грама (25)) — останнє не залежить від системи координат. Анімація обертає паралелепіпед і зсуває X₃ паралельно основі: об'єм не змінюється, бо висота та сама (принцип Кавальєрі).",
    kind="webp",
    fps=12,
)
def parallelepiped(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(7.4, 6.6))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.92)
    X1, X2 = np.array([1.4, 0.0, 0.0]), np.array([0.4, 1.1, 0.0])
    frames = 60

    def faces(X3):
        o = np.zeros(3)
        V = [o, X1, X1 + X2, X2]
        top = [v + X3 for v in V]
        fs = [V, top]
        for i in range(4):
            fs.append([V[i], V[(i + 1) % 4], top[(i + 1) % 4], top[i]])
        return fs

    def update(fr):
        ax.clear()
        s = math.sin(2 * math.pi * fr / frames)
        X3 = np.array([0.3 + 0.6 * s, 0.4 - 0.3 * s, 1.0])
        ax.add_collection3d(
            Poly3DCollection(faces(X3), facecolor=GOLD, edgecolor=INK, alpha=0.25, lw=0.8)
        )
        ax.add_collection3d(Poly3DCollection([faces(X3)[0]], facecolor=BLUE, alpha=0.45))
        for vec, col, lab in ((X1, INK, "$X_1$"), (X2, INK, "$X_2$"), (X3, PURPLE, "$X_3$")):
            ax.quiver(0, 0, 0, *vec, color=col, lw=2, arrow_length_ratio=0.08)
            ax.text(*(1.05 * vec), lab, color=col, fontsize=11)
        foot = np.array([X3[0], X3[1], 0.0])
        ax.plot(*np.column_stack([foot, X3]), color=RUST, lw=2.4)
        vol = C.parallelepiped_volume([X1, X2, X3])
        base, h = C.base_and_height([X1, X2, X3])
        ax.set_title(rf"$|\det|={vol:.3f}$ = base ${base:.2f}$ × height ${h:.2f}$", fontsize=12)
        ax.set(xlim=(-0.2, 2.4), ylim=(-0.2, 2.0), zlim=(0, 1.4))
        ax.set_box_aspect((2.6, 2.2, 1.4), zoom=1.05)
        ax.set_axis_off()
        ax.view_init(elev=22, azim=-60 + 3 * fr)

    return FuncAnimation(fig, update, frames=frames)


@figure(
    f"{NODE}-hadamard",
    node=NODE,
    caption="Наслідки 1–2 теореми 104 (нерівність Адамара (28₂)). Ліворуч — паралелограм на векторах X₁, X₂ фіксованих довжин при різних кутах: площа |X₁||X₂| sin α ≤ |X₁||X₂|, рівність лише для ортогональних. Праворуч — для 2000 випадкових матриць 4 × 4 відношення |det| до добутку довжин рядків: завжди ≤ 1, а 1 досягається лише на матрицях з ортогональними рядками (руда риска — матриця Адамара ±1 порядку 4, |det| = 16 = 2⁴).",
)
def hadamard(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 4.8))
    ax = axs[0]
    l1, l2 = 1.6, 1.0
    for alpha, col in ((0.4, GREY), (0.9, BLUE), (math.pi / 2, RUST), (2.3, GREEN)):
        X1 = np.array([l1, 0.0])
        X2 = l2 * np.array([math.cos(alpha), math.sin(alpha)])
        P = np.array([[0, 0], X1, X1 + X2, X2, [0, 0]])
        ax.plot(
            P[:, 0],
            P[:, 1],
            color=col,
            lw=2,
            label=rf"$\alpha={alpha:.2f}$: area ${l1 * l2 * math.sin(alpha):.2f}$",
        )
    ax.set(title=r"$S=|X_1||X_2|\sin\alpha\leq|X_1||X_2|=1.6$", ylim=(-0.1, 1.7))
    ax.set_aspect("equal")
    ax.legend(frameon=False, fontsize=9, loc="upper left", ncol=2)
    _spines(ax)
    ax = axs[1]
    ratios = [abs(np.linalg.det(M)) / C.hadamard_bound(M) for M in rng.normal(size=(2000, 4, 4))]
    ax.hist(ratios, bins=50, color=BLUE, alpha=0.7)
    ax.axvline(1.0, color=RUST, lw=2.5)
    ax.text(0.97, ax.get_ylim()[1] * 0.85, "Hadamard matrix", color=RUST, ha="right")
    ax.set(
        xlim=(0, 1.05),
        xlabel=r"$|\det M|\,/\,\prod_i\|M_{i\cdot}\|$",
        title="random 4×4 matrices: ratio ≤ 1",
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-projection",
    node=NODE,
    caption="Теорема 105: площа ортогональної проєкції плоскої фігури з площини F на площину G дорівнює площі фігури × cos θ, де θ — гострий кут між площинами (= кут між нормалями). Доведення: у реперах, узгоджених з лінією перетину H = F ∩ G, проєкція має матрицю diag(1, cos θ), а її визначник — коефіцієнт зміни площі (наслідок 5). Анімація повертає F навколо H: при θ = 90° проєкція вироджується у відрізок.",
    kind="webp",
    fps=12,
)
def projection(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(7.4, 6.4))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.92)
    t = np.linspace(0, 2 * np.pi, 80)
    shape = np.column_stack(
        [0.9 * np.cos(t) + 0.25 * np.cos(3 * t), 0.6 * np.sin(t) + 0.6]
    )  # (h, f)
    area = 0.5 * abs(
        np.dot(shape[:, 0], np.roll(shape[:, 1], 1)) - np.dot(shape[:, 1], np.roll(shape[:, 0], 1))
    )
    frames = 60
    thetas = np.linspace(0.0, math.pi / 2 * 0.98, frames // 2)
    thetas = np.concatenate([thetas, thetas[::-1]])

    def update(fr):
        ax.clear()
        th = thetas[fr]
        h = np.array([1.0, 0.0, 0.0])
        f = np.array([0.0, math.cos(th), math.sin(th)])  # напрям F ⊥ H
        pts = np.outer(shape[:, 0], h) + np.outer(shape[:, 1], f)
        proj = pts.copy()
        proj[:, 2] = 0
        gx, gy = np.meshgrid(np.linspace(-1.4, 1.4, 2), np.linspace(-0.2, 1.6, 2))
        ax.plot_surface(gx, gy, np.zeros_like(gx), color=GREY, alpha=0.2, shade=False)
        ax.add_collection3d(Poly3DCollection([pts], facecolor=BLUE, alpha=0.5, edgecolor=BLUE))
        ax.add_collection3d(Poly3DCollection([proj], facecolor=RUST, alpha=0.5, edgecolor=RUST))
        for p in pts[::10]:
            ax.plot([p[0], p[0]], [p[1], p[1]], [p[2], 0], color=GREY, lw=0.6)
        ax.plot([-1.4, 1.4], [0, 0], [0, 0], color=INK, lw=2)
        ax.text(1.45, 0, 0, "$H$", fontsize=12)
        parea = 0.5 * abs(
            np.dot(proj[:, 0], np.roll(proj[:, 1], 1)) - np.dot(proj[:, 1], np.roll(proj[:, 0], 1))
        )
        ax.set_title(
            rf"$\theta={math.degrees(th):.0f}°$: proj {parea:.3f} = {area:.3f} × cos θ ({area * math.cos(th):.3f})",
            fontsize=11,
        )
        ax.set(xlim=(-1.4, 1.4), ylim=(-0.2, 1.6), zlim=(0, 1.4))
        ax.set_box_aspect((2.8, 1.8, 1.4), zoom=1.1)
        ax.set_axis_off()
        ax.view_init(elev=24, azim=-55 + 1.5 * fr)

    return FuncAnimation(fig, update, frames=frames)


@figure(
    f"{NODE}-task-ball",
    node=NODE,
    caption="Задача 3: об'єм одиничної кулі ω_n = π^{n/2}/Γ(n/2 + 1) (сферичні координати в ℝⁿ або рекурсія ω_n = ω_{n−2}·2π/n) і площа одиничної сфери n·ω_n. Об'єм найбільший при n = 5, площа — при n = 7, далі обидва швидко прямують до 0. Праворуч — частка об'єму кулі в оболонці 0,9 ≤ r ≤ 1, тобто 1 − 0,9ⁿ: у високій розмірності майже весь об'єм — біля поверхні (концентрація міри).",
)
def task_ball(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 4.6))
    ns = np.arange(1, 26)
    ax = axs[0]
    ax.plot(ns, [C.ball_volume(n) for n in ns], "o-", color=BLUE, label=r"volume $\omega_n$")
    ax.plot(ns, [C.sphere_area(n) for n in ns], "s-", color=RUST, label=r"sphere area $n\omega_n$")
    ax.axvline(5, color=BLUE, lw=0.8, ls="--")
    ax.axvline(7, color=RUST, lw=0.8, ls="--")
    ax.set(xlabel="dimension $n$", title="unit ball and sphere in $\\mathbb{R}^n$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    ns2 = np.arange(1, 101)
    ax.plot(ns2, 1 - 0.9**ns2, color=GREEN, lw=2)
    ax.set(
        xlabel="dimension $n$",
        ylabel="fraction",
        title=r"volume in the shell $0.9\leq r\leq1$: $1-0.9^n$",
        ylim=(0, 1.05),
    )
    _spines(ax)
    fig.tight_layout()
    return fig
