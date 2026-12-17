"""Гл. 4 §6 Вінберга — гомоморфізми: шари гомоморфізму ℤ₁₂ → ℤ₁₂ як класи ядра, гвинтова лінія
ℝ → 𝕋 з ядром ℤ (обертова анімація), ℂ* → ℝ₊* і ℂ* → 𝕋 (теорема 1 на картинці), знак через цикли,
S₄ → S₃ через розбиття на пари (ядро V₄), обертання куба ≅ S₄ (анімація повороту на π),
орієнтація, задачі: класи обертань куба, характери ℤ₁₂, SL₂(ℤ₂) ≅ S₃."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, FancyArrowPatch, Polygon
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import groups as G
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.04.06"
GREY = "#bbbbbb"
MORE = [*PALETTE, "#6b8e9e", "#c08552", "#8a9a5b", "#9e6b8e", "#5b6b9a", "#b5a642", "#7a7a7a"]


def _clean(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _clock(ax, n, colours, labels=None, r=1.0, size=0.12):
    ang = np.pi / 2 - 2 * np.pi * np.arange(n) / n
    pts = np.c_[r * np.cos(ang), r * np.sin(ang)]
    ax.add_patch(Circle((0, 0), r, fill=False, color=GREY, lw=0.8))
    for i in range(n):
        ax.add_patch(Circle(pts[i], size, color=colours[i], zorder=3))
        ax.text(
            *pts[i],
            str(i if labels is None else labels[i]),
            ha="center",
            va="center",
            color="white",
            fontsize=8,
            weight="bold",
            zorder=4,
        )
    return pts


@figure(
    f"{NODE}-fibres",
    node=NODE,
    caption="Властивість 5 і теорема 1 на ℤ₁₂. Гомоморфізм f(x) = 3x mod 12 (зліва — аргумент, справа — значення). Шари f⁻¹(h) — суміжні класи ядра Ker f = {0, 4, 8} (однаковий колір): f(a) = f(b) ⟺ a − b ∈ Ker f. Образ Im f = {0, 3, 6, 9}, і кожна його точка «нумерує» один клас: Im f ≅ ℤ₁₂/Ker f. Наслідок теореми 1: 12 = |Im f|·|Ker f| = 4·3.",
)
def fibres(rng: np.random.Generator) -> plt.Figure:
    n = 12
    img = sorted({(3 * x) % n for x in range(n)})
    col_of = {h: MORE[i] for i, h in enumerate(img)}
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 5))
    p_left = _clock(axes[0], n, [col_of[(3 * x) % n] for x in range(n)])
    _clock(axes[1], n, [col_of.get(y, "#e3e3e3") for y in range(n)])
    for x in range(n):
        y = (3 * x) % n
        axes[0].annotate(
            "",
            xy=p_left[x] * 1.32,
            xytext=p_left[x] * 1.13,
            arrowprops={"arrowstyle": "-", "color": col_of[y], "lw": 2},
        )
    axes[0].set_title(r"$G=\mathbb{Z}_{12}$; шари $=$ класи $x+\{0,4,8\}$", fontsize=11)
    axes[1].set_title(
        r"$\mathrm{Im}\,f=\{0,3,6,9\}\cong\mathbb{Z}_{12}/\mathrm{Ker}\,f$", fontsize=11
    )
    for ax in axes:
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.45, 1.45)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.add_artist(
        FancyArrowPatch(
            (0.47, 0.5),
            (0.53, 0.5),
            transform=fig.transFigure,
            arrowstyle="-|>",
            mutation_scale=25,
            color=INK,
        )
    )
    fig.text(0.5, 0.56, r"$f(x)=3x$", ha="center", fontsize=12)
    return fig


@figure(
    f"{NODE}-helix",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Приклад 10: гомоморфізм f: ℝ → 𝕋, x ↦ cos 2πx + i sin 2πx — це проєкція гвинтової лінії (x ↦ (cos 2πx, sin 2πx, x)) на коло. Ядро — ℤ (руді точки над 1). Шари f⁻¹(h) — класи x + ℤ, вертикальні ряди точок однакового кольору. Теорема 1: ℝ/ℤ ≅ 𝕋, «пряма, намотана на коло». Так ведуть себе фаза сигналу й кут повороту.",
)
def helix(rng: np.random.Generator):
    fig = plt.figure(figsize=(6.4, 6.4))
    ax = fig.add_subplot(projection="3d")
    x = np.linspace(-1.5, 1.5, 600)
    ax.plot(np.cos(2 * np.pi * x), np.sin(2 * np.pi * x), x, color=INK, lw=1.4)
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), -2.0 + 0 * t, color=GREY, lw=2)
    for j, frac in enumerate((0.0, 0.25, 0.6)):
        col = (RUST, BLUE, GREEN)[j]
        ks = np.arange(-1, 2) + frac
        ks = ks[(ks >= -1.5) & (ks <= 1.5)]
        ax.scatter(
            np.cos(2 * np.pi * ks), np.sin(2 * np.pi * ks), ks, color=col, s=45, depthshade=False
        )
        ax.scatter(
            [np.cos(2 * np.pi * frac)],
            [np.sin(2 * np.pi * frac)],
            [-2.0],
            color=col,
            s=70,
            depthshade=False,
        )
        for k in ks:
            ax.plot(
                [np.cos(2 * np.pi * k)] * 2,
                [np.sin(2 * np.pi * k)] * 2,
                [k, -2.0],
                color=col,
                lw=0.7,
                ls=":",
            )
    ax.text(1.15, 0, -2.0, "1", color=RUST, fontsize=13)
    ax.set_box_aspect((1, 1, 1.3))
    ax.set_axis_off()
    ax.set_title(r"$\mathbb{R}/\mathbb{Z}\cong\mathbb{T}$", fontsize=14)
    ax.view_init(elev=18, azim=20)
    return spin(fig, frames=48, elev=18)


@figure(
    f"{NODE}-cstar",
    node=NODE,
    caption="Приклади 8–9: два гомоморфізми з ℂ*. Зліва z ↦ |z|: шари — кола (суміжні класи ядра 𝕋), кожне коло стягується в точку додатної півосі, тож ℂ*/𝕋 ≅ ℝ₊*. Справа z ↦ z/|z|: шари — промені (класи ядра ℝ₊*), кожен промінь стягується в точку кола, тож ℂ*/ℝ₊* ≅ 𝕋. Разом це полярний розклад z = |z|·(z/|z|): ℂ* ≅ ℝ₊* × 𝕋.",
)
def cstar(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.4))
    ax = axes[0]
    for k, r in enumerate(np.linspace(0.3, 1.8, 7)):
        col = MORE[k]
        ax.add_patch(Circle((0, 0), r, fill=False, color=col, lw=2))
        ax.scatter([r], [-2.25], color=col, s=55, zorder=4)
        ax.plot([r, r], [-r, -2.25], color=col, lw=0.6, ls=":")
    ax.plot([0, 2.1], [-2.25, -2.25], color=INK, lw=1.5)
    ax.text(2.15, -2.25, r"$\mathbb{R}_+^*$", va="center", fontsize=12)
    ax.set_title(r"$z\mapsto|z|$: кола $\to$ точки", fontsize=12)
    ax = axes[1]
    for k, phi in enumerate(np.linspace(0, 2 * np.pi, 10, endpoint=False)):
        col = MORE[k % len(MORE)]
        c, s = np.cos(phi), np.sin(phi)
        ax.plot([0.15 * c, 2.0 * c], [0.15 * s, 2.0 * s], color=col, lw=2)
        ax.scatter([c], [s], color=col, s=55, zorder=4, edgecolor=INK)
    ax.add_patch(Circle((0, 0), 1, fill=False, color=INK, lw=1.5))
    ax.text(0.72, 0.72, r"$\mathbb{T}$", fontsize=13)
    ax.set_title(r"$z\mapsto z/|z|$: промені $\to$ точки кола", fontsize=12)
    for ax in axes:
        ax.scatter([0], [0], facecolor="white", edgecolor=INK, s=40, zorder=5)
        ax.set_xlim(-2.2, 2.5)
        ax.set_ylim(-2.5, 2.2)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.tight_layout()
    return fig


def _perm_arrows(ax, p, cx, title):
    n = len(p)
    ang = np.pi / 2 - 2 * np.pi * np.arange(n) / n
    pts = np.c_[cx + 0.8 * np.cos(ang), 0.8 * np.sin(ang)]
    cyc = G.perm_cycles(p)
    for k, c in enumerate(cyc):
        col = MORE[k] if len(c) > 1 else GREY
        for i in c:
            ax.add_patch(Circle(pts[i], 0.14, color=col, zorder=3))
            ax.text(
                *pts[i],
                str(i + 1),
                ha="center",
                va="center",
                color="white",
                fontsize=9,
                weight="bold",
                zorder=4,
            )
            j = p[i]
            if j != i:
                ax.add_patch(
                    FancyArrowPatch(
                        pts[i],
                        pts[j],
                        arrowstyle="-|>",
                        mutation_scale=12,
                        color=col,
                        lw=1.5,
                        shrinkA=9,
                        shrinkB=9,
                        connectionstyle="arc3,rad=0.25",
                    )
                )
    ax.text(cx, -1.25, title, ha="center", fontsize=10)


@figure(
    f"{NODE}-sign-cycles",
    node=NODE,
    caption="Задача 1 Вінберга: sgn σ = (−1)^{m−s}, де m — кількість символів, які σ рухає, s — кількість нетривіальних циклів. Чотири підстановки з S₅ — стрілки i → σ(i), цикли різних кольорів, нерухомі точки сірі. Цикл довжини p — добуток p − 1 транспозицій, звідси знак (−1)^{p−1}. Знак — гомоморфізм S₅ → {±1}; його ядро A₅ — парні підстановки, рівно половина: 60 зі 120.",
)
def sign_cycles(rng: np.random.Generator) -> plt.Figure:
    perms = [
        G.cycle_perm(5, [0, 1, 2]),
        G.cycle_perm(5, [0, 1], [2, 3]),
        G.cycle_perm(5, [0, 1, 2, 3, 4]),
        G.cycle_perm(5, [0, 1, 2, 3], [4]),
    ]
    fig, ax = plt.subplots(figsize=(13, 3.6))
    for k, p in enumerate(perms):
        cyc = [c for c in G.perm_cycles(p) if len(c) > 1]
        m = sum(len(c) for c in cyc)
        s = len(cyc)
        sg = G.sign(p)
        _perm_arrows(ax, p, 2.3 * k, rf"$m={m},\ s={s}$: $\mathrm{{sgn}}=(-1)^{{{m - s}}}={sg:+d}$")
    ax.set_xlim(-1.1, 2.3 * 3 + 1.1)
    ax.set_ylim(-1.45, 1.1)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-pairings",
    node=NODE,
    caption="Приклад 15: S₄ переставляє три розбиття {1, 2, 3, 4} на пари — це три многочлени (18): x₁x₂ + x₃x₄, x₁x₃ + x₂x₄, x₁x₄ + x₂x₃ (кольори ребер повного графа K₄). Транспозиція (23) міняє перші два розбиття місцями і лишає третє: так отримуємо гомоморфізм f: S₄ → S₃ на всю S₃. Ядро — четверна група Клейна V₄ = {e, (12)(34), (13)(24), (14)(23)}: кожен її елемент лишає кожне розбиття на місці. S₄/V₄ ≅ S₃, 24 = 6·4.",
)
def pairings(rng: np.random.Generator) -> plt.Figure:
    pos = np.array([[-1, 1], [1, 1], [1, -1], [-1, -1]], dtype=float)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.4))
    cols = (BLUE, RUST, GREEN)

    def draw(ax, perm, title):
        for j, pr in enumerate(G.PAIRINGS):
            moved = frozenset(frozenset(perm[i] for i in pair) for pair in pr)
            tgt = G.PAIRINGS.index(moved)
            for pair in pr:
                a, b = sorted(pair)
                ax.plot(*pos[[perm[a], perm[b]]].T, color=cols[j], lw=4, alpha=0.85)
            del tgt
        for i in range(4):
            ax.add_patch(Circle(pos[i], 0.17, color=INK, zorder=3))
            ax.text(
                *pos[i], str(i + 1), ha="center", va="center", color="white", fontsize=11, zorder=4
            )
        ax.set_title(title, fontsize=11)
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)
        ax.set_aspect("equal")
        ax.axis("off")

    draw(axes[0], G.identity(4), "розбиття: синє, руде, зелене")
    draw(axes[1], (0, 2, 1, 3), r"після $(23)$: синє $\leftrightarrow$ руде")
    draw(axes[2], (1, 0, 3, 2), r"після $(12)(34)\in V_4$: усі на місці")
    return fig


def _cube_edge_list():
    v = list(itertools.product((-1, 1), repeat=3))
    return [
        (a, b)
        for a, b in itertools.combinations(v, 2)
        if sum(x != y for x, y in zip(a, b, strict=True)) == 1
    ]


def _rot(axis, theta):
    axis = np.asarray(axis, dtype=float)
    axis /= np.linalg.norm(axis)
    k = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + np.sin(theta) * k + (1 - np.cos(theta)) * k @ k


@figure(
    f"{NODE}-cube-diagonals",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Приклад 19: обертання куба переставляють 4 великі діагоналі (кольори), і це ізоморфізм Sym₊K ≅ S₄. На анімації куб повертається на π навколо осі l через середини двох протилежних ребер (пунктир). Діагоналі 1 і 2 (синя й руда) міняються місцями, 3 і 4 (зелена й фіолетова) лишаються на місці (кожна перевертається кінцями). Це транспозиція (12). Транспозиції породжують S₄, тож образ — уся S₄, а |Sym₊K| = 24 = |S₄|.",
)
def cube_diagonals(rng: np.random.Generator):
    fig = plt.figure(figsize=(6.4, 6.4))
    ax = fig.add_subplot(projection="3d")
    axis = (0, 1, 1)  # через середини ребер (·, 1, 1) і (·, −1, −1)
    diags = [np.array(d, dtype=float) for d in G.CUBE_DIAGONALS]
    cols = (BLUE, RUST, GREEN, PURPLE)
    frames = 36

    def draw(k):
        ax.clear()
        th = np.pi * min(1.0, k / (frames * 0.75))
        r = _rot(axis, th)
        segs = [[r @ np.array(a), r @ np.array(b)] for a, b in _cube_edge_list()]
        ax.add_collection3d(Line3DCollection(segs, colors=GREY, linewidths=1.3))
        for d, c in zip(diags, cols, strict=True):
            p, q = r @ d, r @ (-d)
            ax.plot(*np.c_[p, q], color=c, lw=3)
        la = np.array(axis, dtype=float) / np.linalg.norm(axis) * 2.0
        ax.plot(*np.c_[-la, la], color=INK, ls="--", lw=1.2)
        ax.text(*(la * 1.05), "l", fontsize=13)
        ax.set_xlim(-1.6, 1.6)
        ax.set_ylim(-1.6, 1.6)
        ax.set_zlim(-1.6, 1.6)
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=20, azim=35)
        ax.set_title(rf"поворот на ${th / np.pi:.2f}\pi$ навколо $l$", fontsize=12)

    return FuncAnimation(fig, draw, frames=frames)


@figure(
    f"{NODE}-orientation",
    node=NODE,
    caption="Приклади 16–17: ε = sgn∘det — гомоморфізм GL₂(ℝ) → {±1}. Трикутник ABC з обходом проти годинникової стрілки (зліва) під дією A з det A > 0 зберігає обхід, під дією B з det B < 0 (відбиття з розтягом) — змінює, а AB знову змінює: ε(AB) = ε(A)ε(B) = −1. Ядро ε — GL₂⁺(ℝ), підгрупа індексу 2: перетворення, що зберігають орієнтацію.",
)
def orientation(rng: np.random.Generator) -> plt.Figure:
    tri = np.array([[0, 0], [1, 0], [0.3, 0.8]])
    a = np.array([[1.2, -0.5], [0.4, 0.9]])
    b = np.array([[-1.0, 0.3], [0.2, 0.8]])
    fig, axes = plt.subplots(1, 4, figsize=(15, 3.9))
    for ax, (m, title) in zip(
        axes,
        (
            (np.eye(2), "ABC"),
            (a, rf"$A$, det$={np.linalg.det(a):.2f}$"),
            (b, rf"$B$, det$={np.linalg.det(b):.2f}$"),
            (a @ b, rf"$AB$, det$={np.linalg.det(a @ b):.2f}$"),
        ),
        strict=True,
    ):
        pts = tri @ m.T
        eps = 1 if np.linalg.det(m) > 0 else -1
        col = BLUE if eps > 0 else RUST
        ax.add_patch(Polygon(pts, closed=True, color=col, alpha=0.25))
        for i in range(3):
            ax.add_patch(
                FancyArrowPatch(
                    pts[i], pts[(i + 1) % 3], arrowstyle="-|>", mutation_scale=14, color=col, lw=1.6
                )
            )
            ax.text(*(pts[i] + 0.06 * (pts[i] - pts.mean(0))), "ABC"[i], fontsize=11)
        ax.set_title(title + rf"; $\varepsilon={eps:+d}$", fontsize=11)
        ax.set_aspect("equal")
        ax.set_xlim(pts[:, 0].min() - 0.3, pts[:, 0].max() + 0.3)
        ax.set_ylim(pts[:, 1].min() - 0.3, pts[:, 1].max() + 0.3)
        ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-rotation-classes",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Задача 1: 24 обертання куба за типом осі — і відповідний цикловий тип у S₄ (на діагоналях). Тотожне (1) — e; навколо осей граней на ±90° (6) — 4-цикли; на 180° (3) — пари транспозицій (12)(34), тобто V₄ ∖ {e}; навколо великих діагоналей на ±120° (8) — 3-цикли; навколо осей ребер на 180° (6) — транспозиції. Разом 1 + 6 + 3 + 8 + 6 = 24 — класи спряженості S₄.",
)
def task_rotation_classes(rng: np.random.Generator):
    fig = plt.figure(figsize=(14, 3.6))
    specs = [
        ("e: 1", None, INK),
        ("грань 90°: 6 · 4-цикл", (0, 0, 1), BLUE),
        ("грань 180°: 3 · (ab)(cd)", (0, 0, 1), GREEN),
        ("вершина 120°: 8 · 3-цикл", (1, 1, 1), RUST),
        ("ребро 180°: 6 · (ab)", (1, 0, 1), PURPLE),
    ]
    axes = []
    for k, (title, axis, col) in enumerate(specs):
        ax = fig.add_subplot(1, 5, k + 1, projection="3d")
        segs = [[np.array(a), np.array(b)] for a, b in _cube_edge_list()]
        ax.add_collection3d(Line3DCollection(segs, colors=GREY, linewidths=1.1))
        if axis is not None:
            u = np.array(axis, dtype=float) / np.linalg.norm(axis) * 1.9
            ax.plot(*np.c_[-u, u], color=col, lw=2.5)
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)
        ax.set_zlim(-1.5, 1.5)
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.set_title(title, fontsize=10)
        ax.view_init(elev=20, azim=30)
        axes.append(ax)
    return spin(fig, frames=48, elev=20, axes=axes)


@figure(
    f"{NODE}-task-characters",
    node=NODE,
    caption="Задача 2: гомоморфізми χₖ: ℤ₁₂ → 𝕋, χₖ(x) = e^{2πikx/12} (характери). Точки — значення χₖ(0), …, χₖ(11) на одиничному колі (номер x поруч). Образ — правильний многокутник з 12/(k, 12) вершин, ядро — {x : 12 | kx}, (k, 12) елементів. Добуток завжди 12 (наслідок теореми 1). Ці 12 характерів — рядки матриці ДПФ, і вони ортогональні: дискретне перетворення Фур'є розкладає сигнал за гомоморфізмами групи ℤ₁₂ у 𝕋.",
)
def task_characters(rng: np.random.Generator) -> plt.Figure:
    n = 12
    fig, axes = plt.subplots(1, 4, figsize=(15, 4))
    for ax, k in zip(axes, (1, 3, 4, 6), strict=True):
        chi = G.zn_characters(n, k)
        ax.add_patch(Circle((0, 0), 1, fill=False, color=GREY, lw=1))
        d = np.gcd(k, n)
        img = chi[: n // d]
        ax.add_patch(
            Polygon(np.c_[img.real, img.imag], closed=True, fill=False, color=BLUE, lw=1.5)
        )
        offsets: dict = {}
        for x in range(n):
            key = (round(chi[x].real, 6), round(chi[x].imag, 6))
            j = offsets.get(key, 0)
            offsets[key] = j + 1
            col = RUST if abs(chi[x] - 1) < 1e-9 else BLUE
            ax.scatter([chi[x].real], [chi[x].imag], color=col, s=50, zorder=3)
            ax.text(
                chi[x].real * (1.18 + 0.14 * j),
                chi[x].imag * (1.18 + 0.14 * j),
                str(x),
                fontsize=8,
                ha="center",
                va="center",
                color=col,
            )
        ax.set_title(
            rf"$\chi_{{{k}}}$: $|\mathrm{{Im}}|={n // d}$, $|\mathrm{{Ker}}|={d}$", fontsize=12
        )
        ax.set_xlim(-1.9, 1.9)
        ax.set_ylim(-1.9, 1.9)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-gl2",
    node=NODE,
    caption="Задачі 3 і 5 Вінберга. Зліва: |GL₂(ℤ_p)| = (p² − 1)(p² − p) — перший стовпець будь-який ненульовий, другий — не кратний першому; |SL₂(ℤ_p)| = |GL₂|/(p − 1), бо det: GL₂ → ℤ_p* сюр'єктивний з ядром SL₂ (теорема 1). Точки — перебір усіх матриць, лінії — формули. Справа: GL₂(ℤ₂) = SL₂(ℤ₂) переставляє три ненульові вектори площини 𝔽₂² і так стає S₃.",
)
def task_gl2(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    ax = axes[0]
    ps = np.array([2, 3, 5, 7, 11, 13])
    ax.plot(
        ps, [G.gl2_order(int(p)) for p in ps], "-", color=BLUE, lw=1.5, label=r"$(p^2-1)(p^2-p)$"
    )
    ax.plot(ps, [G.sl2_order(int(p)) for p in ps], "-", color=RUST, lw=1.5, label=r"$p(p^2-1)$")
    for p in (2, 3, 5):
        gl = G.gl2_mod(p)
        sl = [m for m in gl if (m[0] * m[3] - m[1] * m[2]) % p == 1]
        ax.scatter([p], [len(gl)], color=BLUE, s=50, zorder=3)
        ax.scatter([p], [len(sl)], color=RUST, s=50, zorder=3)
    ax.set_yscale("log")
    ax.set_xlabel("p")
    ax.legend(frameon=False, fontsize=10)
    ax.set_title(r"$|\mathrm{GL}_2(\mathbb{Z}_p)|$ і $|\mathrm{SL}_2(\mathbb{Z}_p)|$", fontsize=12)
    _clean(ax)
    ax = axes[1]
    pts = {(1, 0): (1, 0), (0, 1): (0, 1), (1, 1): (1, 1)}
    for x, y in itertools.product((0, 1), repeat=2):
        ax.scatter([x], [y], color=INK if (x, y) != (0, 0) else GREY, s=200, zorder=3)
        ax.text(x + 0.07, y + 0.07, f"({x},{y})", fontsize=11)
    m = (1, 1, 0, 1)
    for v in pts:
        w = G.act_mat2_on_vector(m, v, 2)
        if w != v:
            ax.add_patch(
                FancyArrowPatch(
                    v,
                    w,
                    arrowstyle="-|>",
                    mutation_scale=16,
                    color=RUST,
                    lw=1.8,
                    shrinkA=10,
                    shrinkB=10,
                    connectionstyle="arc3,rad=0.3",
                )
            )
    ax.set_title(
        r"$(x_1,x_2)\mapsto(x_1+x_2,\,x_2)$: $(0,1)\leftrightarrow(1,1)$ — транспозиція",
        fontsize=11,
    )
    ax.set_xlim(-0.4, 1.6)
    ax.set_ylim(-0.4, 1.5)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.tight_layout()
    return fig
