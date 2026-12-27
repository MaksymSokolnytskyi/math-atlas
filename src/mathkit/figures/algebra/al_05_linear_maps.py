"""Гл. 5 §2 Вінберга — лінійні відображення: лінійність повороту, стовпці матриці = образи
базисних векторів, ядро й шари a + Ker φ (обертова 3D-анімація), матриця диференціювання,
тетраедр «ребра → грані» (обертова анімація), композиція поворотів; задачі: матриця інцидентності
графа, лінійне «вузьке горло», похідна на e^(ax)cos bx, e^(ax)sin bx."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import linear_maps as L
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.05.02"
GREY = "#bbbbbb"


def _plain(ax, lim=1.6):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")


def _arrow(ax, v, c, lab=None, off=(0.06, 0.06), lw=2.0, start=(0, 0), ls="-"):
    ax.annotate(
        "",
        tuple(np.add(start, v)),
        tuple(start),
        arrowprops={"arrowstyle": "-|>", "color": c, "lw": lw, "ls": ls},
    )
    if lab:
        ax.text(start[0] + v[0] + off[0], start[1] + v[1] + off[1], lab, color=c, fontsize=13)


@figure(
    f"{NODE}-linearity",
    node=NODE,
    caption="Означення 1 і приклад 1 (рисунок 3 Вінберга). Поворот переводить паралелограм на a, b у паралелограм на φ(a), φ(b), тож φ(a + b) = φ(a) + φ(b). Розтяг a у λ разів переходить у розтяг φ(a) у λ разів: φ(λa) = λφ(a). Ліворуч — вектори до повороту, праворуч — після.",
)
def linearity(rng: np.random.Generator) -> plt.Figure:
    a, b = np.array([1.0, 0.15]), np.array([0.45, 0.8])
    lam = 1.6
    R = L.rotation(0.9)
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    for ax, M, tag in ((axes[0], np.eye(2), ""), (axes[1], R, r"\varphi")):
        _plain(ax, 1.9)
        ax.set_xlim(-1.3, 2.0)
        ax.set_ylim(-0.4, 2.2)
        pa, pb = M @ a, M @ b
        name = (lambda s, t=tag: rf"${t}({s})$") if tag else (lambda s: f"${s}$")
        ax.fill(
            [0, pa[0], pa[0] + pb[0], pb[0]],
            [0, pa[1], pa[1] + pb[1], pb[1]],
            color=GOLD,
            alpha=0.18,
        )
        _arrow(ax, lam * pa, GREY, name(r"\lambda a"), lw=1.5)
        _arrow(ax, pa, BLUE, name("a"), off=(0.04, -0.18))
        _arrow(ax, pb, GREEN, name("b"), off=(-0.3, 0.05))
        _arrow(ax, pa + pb, RUST, name("a+b"))
        ax.plot([pa[0], pa[0] + pb[0]], [pa[1], pa[1] + pb[1]], color=GREY, ls=":", lw=1)
        ax.plot([pb[0], pa[0] + pb[0]], [pb[1], pa[1] + pb[1]], color=GREY, ls=":", lw=1)
    axes[0].set_title("до повороту", fontsize=11)
    axes[1].set_title(r"після повороту $\varphi$", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-matrix-columns",
    node=NODE,
    caption="Матриця лінійного відображення: j-й стовпець — координати φ(eⱼ). Тут A = (1,5 0,6; 0,3 1): одиничний квадрат переходить у паралелограм на стовпцях A, а вся координатна сітка — у сітку паралелограмів. Точка x = (1, 1,5) переходить у Y = AX — ту саму комбінацію образів базисних векторів: φ(x) = 1·φ(e₁) + 1,5·φ(e₂).",
)
def matrix_columns(rng: np.random.Generator) -> plt.Figure:
    A = np.array([[1.5, 0.6], [0.3, 1.0]])
    x = np.array([1.0, 1.5])
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5))
    for ax, M in zip(axes, (np.eye(2), A), strict=True):
        _plain(ax, 3)
        ax.set_xlim(-0.6, 3.4)
        ax.set_ylim(-0.6, 3.0)
        for t in np.arange(-1, 5):
            p0, p1 = M @ [t, -1], M @ [t, 4]
            q0, q1 = M @ [-1, t], M @ [4, t]
            ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=GREY, lw=0.6)
            ax.plot([q0[0], q1[0]], [q0[1], q1[1]], color=GREY, lw=0.6)
        sq = M @ np.array([[0, 1, 1, 0], [0, 0, 1, 1]])
        ax.fill(sq[0], sq[1], color=GOLD, alpha=0.3)
        e1, e2 = M @ [1, 0], M @ [0, 1]
        tag = r"\varphi" if M is A else ""
        _arrow(ax, e1, BLUE, rf"${tag}(e_1)$" if tag else "$e_1$", off=(0.05, -0.25))
        _arrow(ax, e2, GREEN, rf"${tag}(e_2)$" if tag else "$e_2$", off=(-0.45, 0.05))
        px = M @ x
        _arrow(ax, x[0] * e1, BLUE, lw=1.2, ls="--")
        _arrow(ax, x[1] * e2, GREEN, lw=1.2, ls="--", start=x[0] * e1)
        ax.plot(*px, "o", color=RUST, ms=8)
        ax.text(
            px[0] + 0.08,
            px[1] + 0.08,
            r"$\varphi(x)=Ax$" if tag else "$x$",
            color=RUST,
            fontsize=13,
        )
    axes[0].set_title("$V$, базис $e_1, e_2$", fontsize=11)
    axes[1].set_title(r"стовпці $A$: $\varphi(e_1)$, $\varphi(e_2)$", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-kernel-fibers-3d",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Образ, ядро і шари. φ: ℝ³ → ℝ², φ(x, y, z) = (x + z, y + z) — проєкція на площину z = 0 уздовж прямої Ker φ = ⟨(1, 1, −1)⟩ (руда). Повний прообраз кожної точки b образу — паралельна ядру пряма a + Ker φ (суміжний клас). Шари розбивають ℝ³, і кожен «стягується» в одну точку: dim Im φ + dim Ker φ = 2 + 1 = 3 (теорема 2).",
)
def kernel_fibers_3d(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.6, 6))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    k = np.array([1.0, 1.0, -1.0])
    s = np.linspace(-1.6, 1.6, 2)
    X, Y = np.meshgrid(s, s)
    pts = [(x, y) for x in (-1.0, 0.0, 1.0) for y in (-1.0, 0.0, 1.0)]
    cols = [BLUE, GREEN, PURPLE, GOLD, RUST, BLUE, GREEN, PURPLE, GOLD]

    def update(fr):
        ax.clear()
        ax.plot_surface(X, Y, 0 * X, color=BLUE, alpha=0.12, edgecolor="none")
        t = np.linspace(-1.3, 1.3, 2)
        for (x, y), c in zip(pts, cols, strict=True):
            base = np.array([x, y, 0.0])
            line = base[:, None] + np.outer(k, t)
            if (x, y) == (0.0, 0.0):
                ax.plot(*line, color=RUST, lw=3)
            else:
                ax.plot(*line, color=c, lw=1.3, alpha=0.8)
            ax.scatter(*base, color=c if (x, y) != (0, 0) else RUST, s=30)
        ax.text(1.1, 1.1, -1.35, r"$\mathrm{Ker}\,\varphi$", color=RUST, fontsize=13)
        ax.text(1.5, -1.6, 0.05, r"$\mathrm{Im}\,\varphi$", color=BLUE, fontsize=13)
        ax.text(-1.0, 1.0, 1.35, r"$a+\mathrm{Ker}\,\varphi$", color=GREEN, fontsize=12)
        ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), zlim=(-1.4, 1.4))
        ax.set_box_aspect((1, 1, 0.9))
        ax.set_axis_off()
        ax.view_init(elev=18, azim=-60 + 6 * fr)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-derivative",
    node=NODE,
    caption="Приклад 7 у скінченновимірному варіанті: d/dx на многочленах степеня ≤ 4 у базисі 1, x, …, x⁴. Матриця має числа 1, 2, 3, 4 над діагоналлю (ліворуч). Ядро — сталі: зсув графіка вгору не змінює похідну (праворуч, сірі криві мають ту саму похідну). Образ — многочлени степеня ≤ 3, тож dim Im + dim Ker = 4 + 1 = 5.",
)
def derivative(rng: np.random.Generator) -> plt.Figure:
    d = np.array(L.derivative_matrix(4), dtype=float)
    fig, (ax0, ax1) = plt.subplots(
        1, 2, figsize=(11.5, 4.4), gridspec_kw={"width_ratios": [1, 1.4]}
    )
    ax0.imshow(d, cmap="Blues", vmin=-1, vmax=5)
    for i in range(5):
        for j in range(5):
            ax0.text(
                j,
                i,
                f"{int(d[i, j])}",
                ha="center",
                va="center",
                fontsize=12,
                color=INK if d[i, j] else GREY,
            )
    labs = ["1", "$x$", "$x^2$", "$x^3$", "$x^4$"]
    ax0.set_xticks(range(5), labs)
    ax0.set_yticks(range(5), labs)
    ax0.set_title(r"матриця $D$: стовпець $j$ = координати $(x^j)'$", fontsize=10)
    xs = np.linspace(-1.5, 1.5, 300)
    p = lambda x: 0.4 * x**4 - x**2 + 0.3 * x  # noqa: E731
    dp = lambda x: 1.6 * x**3 - 2 * x + 0.3  # noqa: E731
    for c in (-1.0, -0.5, 0.5, 1.0):
        ax1.plot(xs, p(xs) + c, color=GREY, lw=1)
    ax1.plot(xs, p(xs), color=BLUE, lw=2, label="$p$ (і $p$ + стала)")
    ax1.plot(xs, dp(xs), color=RUST, lw=2, label="$p'$")
    ax1.axhline(0, color=GREY, lw=0.6)
    ax1.legend(frameon=False, fontsize=10)
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.set_title(r"$\mathrm{Ker}\,D$ = сталі", fontsize=11)
    fig.tight_layout()
    return fig


_TETRA = np.array([[0, 0, 1.25], [-1, -0.58, 0], [1, -0.58, 0], [0, 1.15, 0]])


@figure(
    f"{NODE}-tetrahedron",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Приклад 8 (рисунок 5 Вінберга). Функція на ребрах тетраедра ↦ функція на гранях: значення на грані — сума по трьох її ребрах. Ліворуч — прообраз δ-функції нижньої грані BCD: ½ на двох ребрах нижньої грані через вершину B, −½ на ребрі AB, 0 на решті; кожна бічна грань містить або 0, або ½ і −½. Посередині й праворуч — базис ядра: ±1 по черзі вздовж 4-циклу ребер; кожна грань містить два сусідні ребра циклу, сума 0. dim Ker φ = 6 − 4 = 2.",
)
def tetrahedron(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(13, 4.8))
    axes = [fig.add_subplot(1, 3, i + 1, projection="3d") for i in range(3)]
    fig.subplots_adjust(0, 0, 1, 0.92)
    bottom = L.TETRA_FACES.index((1, 2, 3))
    funcs = [L.tetra_delta_explicit(bottom), *L.tetra_cycle_functions()[:2]]
    titles = [
        r"$\varphi(f)=\delta_{BCD}$",
        r"$\mathrm{Ker}\,\varphi$: цикл 1",
        r"$\mathrm{Ker}\,\varphi$: цикл 2",
    ]

    def fmt(v):
        v = float(v)
        if v == 0:
            return ""
        return {0.5: "1/2", -0.5: "−1/2", 1.0: "1", -1.0: "−1"}[v]

    def update(fr):
        for ax, f, ttl in zip(axes, funcs, titles, strict=True):
            ax.clear()
            ax.plot_trisurf(_TETRA[1:, 0], _TETRA[1:, 1], _TETRA[1:, 2], color=GOLD, alpha=0.25)
            for (i, j), v in zip(L.TETRA_EDGES, f, strict=True):
                p, q = _TETRA[i], _TETRA[j]
                col = GREY if v == 0 else (BLUE if v > 0 else RUST)
                ax.plot(*np.c_[p, q], color=col, lw=3 if v else 1.2)
                if v:
                    m = (p + q) / 2
                    ax.text(*m, fmt(v), color=col, fontsize=14, ha="center")
            for name, pt in zip(L.TETRA_VERTICES, _TETRA, strict=True):
                ax.text(*(pt * 1.12), name, color=INK, fontsize=11)
            ax.set_title(ttl, fontsize=12)
            ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-0.2, 1.3))
            ax.set_box_aspect((1, 1, 0.75))
            ax.set_axis_off()
            ax.view_init(elev=15, azim=-70 + 6 * fr)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-rotation-composition",
    node=NODE,
    caption="Приклад 9. Поворот на β, а потім на α — поворот на α + β (геометрично очевидно). У матрицях це R(α)R(β) = R(α + β). Перший стовпець добутку — (cos α cos β − sin α sin β, sin α cos β + cos α sin β), тож рівність стовпців і є формулами косинуса й синуса суми.",
)
def rotation_composition(rng: np.random.Generator) -> plt.Figure:
    a, b = 0.7, 0.55
    fig, ax = plt.subplots(figsize=(6.2, 5.8))
    _plain(ax, 1.35)
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(th), np.sin(th), color=GREY, lw=0.8)
    e1 = np.array([1.0, 0.0])
    v1 = L.rotation(b) @ e1
    v2 = L.rotation(a) @ v1
    _arrow(ax, e1, INK, "$e_1$", off=(0.03, -0.12))
    _arrow(ax, v1, GREEN, r"$R(\beta)e_1$", off=(0.05, 0.0))
    _arrow(ax, v2, RUST, r"$R(\alpha)R(\beta)e_1=R(\alpha+\beta)e_1$", off=(-1.1, 0.08))
    for r, t0, t1, c, lab in ((0.3, 0, b, GREEN, r"$\beta$"), (0.45, b, a + b, BLUE, r"$\alpha$")):
        t = np.linspace(t0, t1, 40)
        ax.plot(r * np.cos(t), r * np.sin(t), color=c, lw=1.6)
        tm = (t0 + t1) / 2
        ax.text((r + 0.08) * np.cos(tm), (r + 0.08) * np.sin(tm), lab, color=c, fontsize=13)
    ax.plot([v2[0], v2[0]], [0, v2[1]], color=GREY, ls=":", lw=1)
    ax.text(v2[0] - 0.05, -0.12, r"$\cos(\alpha+\beta)$", fontsize=10, ha="center")
    ax.text(v2[0] + 0.04, v2[1] / 2, r"$\sin(\alpha+\beta)$", fontsize=10)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-incidence",
    node=NODE,
    caption="Задача 3: матриця інцидентності графа δ: F(V) → F(E), (δf)(u→v) = f(v) − f(u). Ядро — функції, сталі на кожній компоненті зв'язності (кольори), тож dim Ker δ = c — кількість компонент, і rk δ = |V| − c. Тут |V| = 9, c = 4 (ізольована вершина — окрема компонента), rk δ = 5.",
)
def task_incidence(rng: np.random.Generator) -> plt.Figure:
    pos = {
        0: (0, 0),
        1: (1, 0.2),
        2: (0.5, 0.9),
        3: (2.2, 0.1),
        4: (2.8, 0.8),
        5: (3.8, 0.0),
        6: (4.4, 0.7),
        7: (5.0, 0.0),
        8: (5.9, 0.5),
    }
    edges = [(0, 1), (1, 2), (2, 0), (3, 4), (5, 6), (6, 7)]
    comp = {0: 0, 1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 2, 7: 2, 8: 3}
    cols = [BLUE, GREEN, PURPLE, GOLD]
    fig, (ax0, ax1) = plt.subplots(
        1, 2, figsize=(12.5, 3.8), gridspec_kw={"width_ratios": [1.6, 1]}
    )
    for u, v in edges:
        ax0.annotate("", pos[v], pos[u], arrowprops={"arrowstyle": "-|>", "color": GREY, "lw": 1.5})
    for v, (x, y) in pos.items():
        ax0.scatter(x, y, s=260, color=cols[comp[v]], zorder=3)
        ax0.text(
            x, y, str(comp[v] + 1), ha="center", va="center", color="white", fontsize=10, zorder=4
        )
    ax0.set_xlim(-0.4, 6.3)
    ax0.set_ylim(-0.4, 1.2)
    ax0.axis("off")
    ax0.set_title(
        r"$f\in\mathrm{Ker}\,\delta$ $\Leftrightarrow$ $f$ стала на кожній компоненті", fontsize=11
    )
    d = np.array(L.incidence_matrix(9, edges))
    ax1.imshow(d, cmap="RdBu", vmin=-1.6, vmax=1.6)
    ax1.set_xticks(range(9))
    ax1.set_yticks(range(6), [rf"{u}$\to${v}" for u, v in edges])
    r, k = L.rank_nullity(d.tolist())
    ax1.set_title(rf"$\delta$: rk = {r}, dim Ker = {k}", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-bottleneck",
    node=NODE,
    caption="Задача 4: лінійна мережа без нелінійностей 10 → 3 → 10 — одне лінійне відображення W₂W₁, і за задачею 2 його ранг ≤ 3. Ліворуч — сингулярні числа добутку: рівно три ненульові (у випадкової матриці 10×10 — десять). Праворуч — LoRA: оновлення ΔW = BA ранґу r = 2 до матриці 12×12 — сума двох «шарів» uvᵀ.",
)
def task_bottleneck(rng: np.random.Generator) -> plt.Figure:
    w1 = rng.standard_normal((3, 10))
    w2 = rng.standard_normal((10, 3))
    full = rng.standard_normal((10, 10))
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12, 4.3))
    s1 = np.linalg.svd(w2 @ w1, compute_uv=False)
    s2 = np.linalg.svd(full, compute_uv=False)
    ax0.semilogy(
        range(1, 11), np.maximum(s1, 1e-17), "o-", color=RUST, label=r"$W_2W_1$ (10$\to$3$\to$10)"
    )
    ax0.semilogy(range(1, 11), s2, "s-", color=BLUE, label="випадкова 10×10")
    ax0.axvline(3.5, color=GREY, ls="--", lw=1)
    ax0.set_xlabel("номер сингулярного числа")
    ax0.legend(frameon=False, fontsize=9)
    ax0.spines[["top", "right"]].set_visible(False)
    B = rng.standard_normal((12, 2))
    A = rng.standard_normal((2, 12))
    ax1.imshow(B @ A, cmap="RdBu", vmin=-4, vmax=4)
    ax1.set_title(
        r"$\Delta W=BA$, $B\in\mathbb{R}^{12\times2}$, $A\in\mathbb{R}^{2\times12}$: rk = 2",
        fontsize=10,
    )
    ax1.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-exp-trig",
    node=NODE,
    caption="Задача 5: d/dx переводить площину ⟨e^(ax)cos bx, e^(ax)sin bx⟩ у себе і має в цьому базисі матрицю (a b; −b a) = r·(поворот), r = √(a² + b²). Ліворуч — базисні функції (a = −0,3, b = 2). Праворуч — дія D на коефіцієнти (c, s) функції c·e^(ax)cos bx + s·e^(ax)sin bx: кожен вектор (суцільний) повертається на той самий кут і розтягується в r ≈ 2,02 раза (пунктир). Тому D оборотне, і первісна в цьому класі шукається оберненою матрицею",
)
def task_exp_trig(rng: np.random.Generator) -> plt.Figure:
    a, b = -0.3, 2.0
    xs = np.linspace(0, 8, 600)
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12, 4.5))
    ax0.plot(xs, np.exp(a * xs) * np.cos(b * xs), color=BLUE, lw=1.8, label=r"$e^{ax}\cos bx$")
    ax0.plot(xs, np.exp(a * xs) * np.sin(b * xs), color=GREEN, lw=1.8, label=r"$e^{ax}\sin bx$")
    ax0.plot(xs, np.exp(a * xs), color=GREY, ls="--", lw=1)
    ax0.plot(xs, -np.exp(a * xs), color=GREY, ls="--", lw=1)
    ax0.legend(frameon=False, fontsize=10)
    ax0.spines[["top", "right"]].set_visible(False)
    m = L.exp_trig_derivative(a, b)
    _plain(ax1, 2.4)
    for ang, c in zip(
        np.linspace(0, 2 * np.pi, 7)[:-1], [BLUE, GREEN, PURPLE, GOLD, RUST, INK], strict=True
    ):
        v = np.array([math.cos(ang), math.sin(ang)])
        _arrow(ax1, v, c, lw=1.4)
        _arrow(ax1, m @ v, c, lw=1.4, ls="--")
    th = np.linspace(0, 2 * np.pi, 200)
    r = math.hypot(a, b)
    ax1.plot(np.cos(th), np.sin(th), color=GREY, lw=0.6)
    ax1.plot(r * np.cos(th), r * np.sin(th), color=GREY, lw=0.6, ls=":")
    ax1.set_title(rf"$D$ = (a  b; −b  a):  $|Dv|={r:.2f}\,|v|$", fontsize=11)
    fig.tight_layout()
    return fig
