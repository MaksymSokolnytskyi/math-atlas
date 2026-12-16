"""Гл. 4 §4 Вінберга — системи твірних: граф Келі D₆, пермутоедр (граф Келі S₄ у суміжних
транспозиціях, обертовий 3D), сортування бульбашкою як діаграма перетинів, кроки доведення теореми 1,
розклад матриці на елементарні, евклідів розклад у SL₂(ℤ), відбиття породжують рухи, «15»."""

from __future__ import annotations

import math
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np

from mathkit.core import gauss as GS
from mathkit.core import groups as G
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.04.04"
GREY = "#bbbbbb"

FLAG = np.array(
    [
        [0, 0],
        [0, 1.0],
        [0.6, 1.0],
        [0.6, 0.82],
        [0.18, 0.82],
        [0.18, 0.6],
        [0.45, 0.6],
        [0.45, 0.42],
        [0.18, 0.42],
        [0.18, 0],
        [0, 0],
    ]
)


@figure(
    f"{NODE}-dihedral-cayley",
    node=NODE,
    caption="Приклад 1: D₆ породжується поворотом r на 2π/6 і будь-яким відбиттям s. Граф Келі: вершини — 12 елементів групи, синє ребро x → xr, руде x → xs. Зовнішнє кільце — повороти rᵏ, внутрішнє — відбиття rᵏs; s з'єднує кільця. Одного r замало: від нього не вийти з зовнішнього кільця.",
)
def dihedral_cayley(rng: np.random.Generator) -> plt.Figure:
    n = 6
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    ang = np.pi / 2 - 2 * np.pi * np.arange(n) / n
    outer = np.column_stack([np.cos(ang), np.sin(ang)]) * 1.0
    inner = np.column_stack([np.cos(ang), np.sin(ang)]) * 0.55
    for k in range(n):
        for pts, direction in ((outer, 1), (inner, -1)):
            a, b = pts[k], pts[(k + direction) % n]
            ax.annotate(
                "",
                xy=b,
                xytext=a,
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, shrinkA=9, shrinkB=9),
            )
        ax.plot(*np.array([outer[k], inner[k]]).T, color=RUST, lw=2)
    for k in range(n):
        ax.scatter(*outer[k], s=420, color="#dbe5f1", zorder=3)
        ax.text(
            *outer[k], f"$r^{k}$" if k else "e", ha="center", va="center", fontsize=10, zorder=4
        )
        ax.scatter(*inner[k], s=420, color="#f2dfd5", zorder=3)
        ax.text(
            *inner[k], f"$r^{k}s$" if k else "s", ha="center", va="center", fontsize=9, zorder=4
        )
    ax.plot([], [], color=BLUE, lw=2, label="·r (поворот)")
    ax.plot([], [], color=RUST, lw=2, label="·s (відбиття)")
    ax.legend(loc="lower center", frameon=False, ncol=2, bbox_to_anchor=(0.5, -0.06))
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(r"$D_6 = \langle r, s\rangle$: граф Келі", fontsize=12)
    return fig


def _perm_coords(n=4):
    """Вершини пермутоедра: σ ↦ (σ⁻¹(0), …, σ⁻¹(n−1)) ∈ ℝⁿ, проєкція на гіперплощину Σ = const."""
    perms = G.symmetric_group(n)
    pts = np.array([G.inv(p) for p in perms], dtype=float)
    pts -= pts.mean(axis=0)
    # ортонормований базис гіперплощини x₁ + … + xₙ = 0
    basis = np.linalg.qr(np.vstack([np.ones(n), np.eye(n)[:-1]]).T)[0][:, 1:]
    return perms, pts @ basis


@figure(
    f"{NODE}-permutohedron",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Задача 1 Вінберга: граф Келі S₄ у суміжних транспозиціях s₁ = (12), s₂ = (23), s₃ = (34) — це пермутоедр, многогранник з 24 вершинами, 6 квадратними й 8 шестикутними гранями. Колір ребра — твірна, колір вершини — кількість інверсій нижнього рядка (від 0 у id до 6 у «перевертанні» 4321). Відстань від id у графі дорівнює кількості інверсій: це мінімальна кількість суміжних транспозицій у розкладі.",
)
def permutohedron(rng: np.random.Generator):
    perms, xyz = _perm_coords(4)
    idx = {p: i for i, p in enumerate(perms)}
    fig = plt.figure(figsize=(7, 6.6))
    ax = fig.add_subplot(projection="3d")
    cols = [BLUE, RUST, GREEN]
    for p in perms:
        for k in range(3):
            q = G.mul(p, G.transposition(4, k, k + 1))
            if idx[q] > idx[p]:
                ax.plot(*np.array([xyz[idx[p]], xyz[idx[q]]]).T, color=cols[k], lw=2.2)
    inv = np.array([G.inversions(p) for p in perms])
    sc = ax.scatter(*xyz.T, c=inv, cmap="viridis", s=70, depthshade=False, zorder=5)
    for p in (G.identity(4), (3, 2, 1, 0)):
        v = xyz[idx[p]]
        ax.text(*(v * 1.18), "".join(str(i + 1) for i in p), fontsize=10)
    fig.colorbar(sc, ax=ax, shrink=0.55, label="інверсії = відстань від id")
    for k, c in enumerate(cols):
        ax.plot([], [], color=c, lw=2, label=f"$s_{k + 1}$ = ({k + 1} {k + 2})")
    ax.legend(loc="upper left", frameon=False)
    ax.set_box_aspect((1, 1, 1))
    ax.set_axis_off()
    ax.set_title("пермутоедр: граф Келі $S_4$", fontsize=12)
    return spin(fig, frames=48)


@figure(
    f"{NODE}-wiring",
    node=NODE,
    caption="Задача 1 як діаграма перетинів: сортування бульбашкою нижнього рядка σ = 3 1 4 2 5 сусідніми обмінами. Кожен «дріт» — значення, кожен перетин — одна суміжна транспозиція. Будь-які два дроти перетинаються не більше одного разу, і рівно тоді, коли пара утворює інверсію. Отже кількість транспозицій = кількість інверсій = 3, і менше не буває.",
)
def wiring(rng: np.random.Generator) -> plt.Figure:
    perm = [2, 0, 3, 1, 4]
    n = len(perm)
    cur = list(perm)
    steps = []
    changed = True
    while changed:
        changed = False
        for pos in range(n - 1):
            if cur[pos] > cur[pos + 1]:
                steps.append(pos)
                cur[pos], cur[pos + 1] = cur[pos + 1], cur[pos]
                changed = True
    cols = [BLUE, RUST, GREEN, PURPLE, GOLD]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    cur = list(perm)
    xs = np.arange(len(steps) + 1)
    paths = {v: [(0, n - 1 - i)] for i, v in enumerate(cur)}
    for t, pos in enumerate(steps, start=1):
        cur[pos], cur[pos + 1] = cur[pos + 1], cur[pos]
        for i, v in enumerate(cur):
            paths[v].append((t, n - 1 - i))
        ax.text(t - 0.5, n - 0.6, f"$s_{{{pos + 1}}}$", ha="center", fontsize=11)
    for v, pts in paths.items():
        pts = np.array(pts)
        ax.plot(pts[:, 0], pts[:, 1], color=cols[v], lw=2.4)
        ax.text(-0.25, pts[0, 1], str(v + 1), ha="right", va="center", fontsize=12, color=cols[v])
        ax.text(
            xs[-1] + 0.25,
            pts[-1, 1],
            str(v + 1),
            ha="left",
            va="center",
            fontsize=12,
            color=cols[v],
        )
    ax.set_xlim(-0.8, xs[-1] + 0.8)
    ax.set_ylim(-0.6, n - 0.2)
    ax.axis("off")
    ax.set_title(
        f"σ = 3 1 4 2 5: {len(steps)} перетини = {G.inversions(tuple(perm))} інверсії", fontsize=12
    )
    return fig


@figure(
    f"{NODE}-theorem1-steps",
    node=NODE,
    caption="Доведення теореми 1 крок за кроком для σ = 4 1 5 2 3 (нижній рядок). Множення зліва на транспозицію (ij) міняє місцями значення i та j у нижньому рядку. Ставимо 1 на перше місце, потім 2 на друге й т. д.; кожен рядок — результат чергового кроку, рамка — значення, що мінялися. Після s ≤ n − 1 кроків маємо id, тож σ = τ₁τ₂⋯τₛ.",
)
def theorem1_steps(rng: np.random.Generator) -> plt.Figure:
    perm = (3, 0, 4, 1, 2)
    word = G.transposition_word(perm)
    rows = [list(perm)]
    cur = list(perm)
    for a, b in word:
        cur = [b if x == a else a if x == b else x for x in cur]
        rows.append(cur)
    fig, ax = plt.subplots(figsize=(7, 0.9 * len(rows) + 0.6))
    for r, row in enumerate(rows):
        y = -r
        swapped = set(word[r - 1]) if r else set()
        for c, v in enumerate(row):
            hl = v in swapped
            ax.add_patch(
                plt.Rectangle(
                    (c - 0.4, y - 0.35),
                    0.8,
                    0.7,
                    fill=hl,
                    color=GOLD if hl else INK,
                    alpha=0.35 if hl else 1,
                    lw=0 if hl else 0.6,
                )
            )
            ax.text(c, y, str(v + 1), ha="center", va="center", fontsize=13)
        a, b = word[r - 1] if r else (0, 0)
        lab = (
            r"$\sigma$"
            if r == 0
            else rf"$\tau_{{{r}}}\cdots\tau_1\sigma$,   $\tau_{{{r}}} = ({a + 1}\ {b + 1})$"
        )
        ax.text(len(row) + 0.1, y, lab, va="center", fontsize=11)
    ax.set_xlim(-0.6, len(perm) + 4.5)
    ax.set_ylim(-len(rows) + 0.4, 0.6)
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-elementary",
    node=NODE,
    caption="Теорема 2: невироджена A — добуток елементарних матриць. Для A = [[2, 1], [1, 1]] зведення Гаусса — Жордана дає U₄U₃U₂U₁A = E, тож A = U₁⁻¹U₂⁻¹U₃⁻¹U₄⁻¹: два розтяги осей і два зсуви. На панелях — образ одиничного квадрата й прапорця після кожного множника (справа наліво, як діють матриці). Кожна елементарна матриця — зсув, перестановка осей або розтяг уздовж осі.",
)
def elementary(rng: np.random.Generator) -> plt.Figure:
    a = [[2, 1], [1, 1]]
    ops = GS.rref(a).ops
    factors = [np.array(GS.elementary_matrix(2, GS.inverse_op(op)), dtype=float) for op in ops]
    # A = F₁F₂⋯Fₖ; дія на вектор: спершу Fₖ, потім … F₁
    seq = [np.eye(2)]
    for f in reversed(factors):
        seq.append(f @ seq[-1])
    fig, axes = plt.subplots(1, len(seq), figsize=(3.6 * len(seq), 3.8))
    sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], dtype=float)
    names = [f"$U_{{{k + 1}}}^{{-1}}$" for k in range(len(factors))]
    for k, (ax, m) in enumerate(zip(axes, seq, strict=True)):
        s = sq @ m.T
        ax.fill(*s.T, color=BLUE, alpha=0.2)
        ax.plot(*s.T, color=BLUE, lw=1.5)
        f = (FLAG * 0.6 + 0.15) @ m.T
        ax.fill(*f.T, color=RUST, alpha=0.8, lw=0)
        ax.set_xlim(-0.5, 3.5)
        ax.set_ylim(-0.5, 2.5)
        ax.set_aspect("equal")
        ax.axhline(0, color=GREY, lw=0.6)
        ax.axvline(0, color=GREY, lw=0.6)
        ax.set_xticks([])
        ax.set_yticks([])
        if k == 0:
            ax.set_title("E", fontsize=12)
        else:
            op = ops[len(factors) - k]
            ax.set_title(
                f"після {names[len(factors) - k]}: {_op_name(GS.inverse_op(op))}", fontsize=11
            )
    axes[-1].set_title(axes[-1].get_title() + "  = A", fontsize=11)
    fig.tight_layout()
    return fig


def _op_name(op) -> str:
    if op[0] == "add":
        return f"зсув, $r_{op[1] + 1}$ += {op[3]}$\\cdot r_{op[2] + 1}$"
    if op[0] == "swap":
        return f"перестановка $r_{op[1] + 1}, r_{op[2] + 1}$"
    return f"розтяг $r_{op[1] + 1}$ ×{op[2]}"


@figure(
    f"{NODE}-sl2-euclid",
    node=NODE,
    caption="Задача 2 Вінберга і задача 3 нотатки: розклад M = [[17, 5], [10, 3]] ∈ SL₂(ℤ) у слово в S і T — це алгоритм Евкліда на першому стовпці (17, 10). Tᵠ зліва віднімає від першої координати q-кратне другої, S повертає вектор на π/2: (a, c) ↦ (−c, a). Ламана — шлях стовпця до (±1, 0) на цілочисельній ґратці; кроків стільки ж, скільки в алгоритмі Евкліда. Оскільки R = ST, система {R, S} теж породжує SL₂(ℤ).",
)
def sl2_euclid(rng: np.random.Generator) -> plt.Figure:
    m = ((17, 5), (10, 3))
    cur = m
    pts = [(cur[0][0], cur[1][0])]
    labels = []
    while cur[1][0] != 0:
        q = cur[0][0] // cur[1][0]
        if q:
            cur = G.mat2_mul(G.mat2_pow(G.SL2_T, -q), cur)
            pts.append((cur[0][0], cur[1][0]))
            labels.append(f"$T^{{{-q}}}$")
        cur = G.mat2_mul(G.mat2_pow(G.SL2_S, -1), cur)
        pts.append((cur[0][0], cur[1][0]))
        labels.append("$S^{-1}$")
    pts = np.array(pts)
    fig, ax = plt.subplots(figsize=(8, 6))
    xs = np.arange(-12, 19)
    ys = np.arange(-12, 12)
    gx, gy = np.meshgrid(xs, ys)
    ax.scatter(gx, gy, s=2, color=GREY)
    ax.plot(*pts.T, color=BLUE, lw=1.6, zorder=3)
    for k, (p, lab) in enumerate(zip(pts[1:], labels, strict=True)):
        ax.annotate(
            "",
            xy=p,
            xytext=pts[k],
            arrowprops=dict(arrowstyle="-|>", color=RUST if "S" in lab else BLUE, lw=1.6),
        )
        mid = (p + pts[k]) / 2
        ax.text(mid[0] + 0.3, mid[1] + 0.3, lab, fontsize=10, color=RUST if "S" in lab else BLUE)
    for p in pts:
        ax.scatter(*p, color=INK, s=18, zorder=4)
    ax.text(pts[0][0] + 0.3, pts[0][1] + 0.3, "(17, 10)", fontsize=11)
    ax.scatter([0], [0], color=INK, marker="+", s=60)
    ax.set_aspect("equal")
    ax.set_xlim(-12, 19)
    ax.set_ylim(-12, 12)
    ax.axis("off")
    ax.set_title("перший стовпець M під дією $T^{-q}$ і $S^{-1}$: Евклід на ґратці", fontsize=12)
    return fig


def _reflect(p, theta, c):
    n = np.array([math.cos(theta), math.sin(theta)])
    return p - 2 * ((p @ n) - c)[:, None] * n


@figure(
    f"{NODE}-reflections",
    node=NODE,
    caption="Задача 3 Вінберга: рухи площини породжуються відбиттями. Зліва: два відбиття відносно паралельних прямих на відстані d — перенесення на 2d перпендикулярно до них. Посередині: відносно прямих, що перетинаються під кутом α, — поворот на 2α навколо точки перетину. Сірий прапорець — вихідний, зелений — після першого відбиття, синій — після другого. Справа: ковзне відбиття (відбиття + перенесення вздовж осі) змінює орієнтацію й не має нерухомих точок — йому потрібні три відбиття. За теоремою Картана — Дьєдонне трьох завжди досить.",
)
def reflections(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.8))
    f0 = FLAG * 0.8 + np.array([-1.9, -0.4])
    # перенесення
    ax = axes[0]
    for c in (0.0, 0.8):
        ax.axvline(c, color=GREY, ls="--")
    f1 = _reflect(f0, 0.0, 0.0)
    f2 = _reflect(f1, 0.0, 0.8)
    for f, col, a in ((f0, INK, 0.5), (f1, GREEN, 0.4), (f2, BLUE, 0.85)):
        ax.fill(*f.T, color=col, alpha=a, lw=0)
    ax.annotate(
        "",
        xy=(f2[0, 0], -0.7),
        xytext=(f0[0, 0], -0.7),
        arrowprops=dict(arrowstyle="-|>", color=RUST, lw=1.6),
    )
    ax.text(-0.4, -0.95, "2d", color=RUST, fontsize=11)
    ax.set_title("паралельні прямі: перенесення", fontsize=11)
    # поворот
    ax = axes[1]
    alpha = math.pi / 5
    for th in (math.pi / 2, math.pi / 2 + alpha):
        d = np.array([-math.sin(th), math.cos(th)])
        ax.plot(*np.array([-2.5 * d, 2.5 * d]).T, color=GREY, ls="--")
    g0 = FLAG * 0.8 + np.array([0.6, 0.2])
    g1 = _reflect(g0, math.pi / 2, 0.0)
    g2 = _reflect(g1, math.pi / 2 + alpha, 0.0)
    for f, col, a in ((g0, INK, 0.5), (g1, GREEN, 0.4), (g2, BLUE, 0.85)):
        ax.fill(*f.T, color=col, alpha=a, lw=0)
    ax.scatter(0, 0, color=RUST, s=40, zorder=5)
    ax.set_title("прямі під кутом α: поворот на 2α", fontsize=11)
    # ковзне
    ax = axes[2]
    ax.axhline(0, color=GREY, ls="--")
    h0 = FLAG * 0.8 + np.array([-2.0, 0.3])
    h1 = _reflect(h0, math.pi / 2, 0.0) + np.array([1.8, 0.0])
    for f, col, a in ((h0, INK, 0.5), (h1, PURPLE, 0.85)):
        ax.fill(*f.T, color=col, alpha=a, lw=0)
    ax.annotate(
        "",
        xy=(0.1, -1.3),
        xytext=(-1.7, -1.3),
        arrowprops=dict(arrowstyle="-|>", color=RUST, lw=1.6),
    )
    ax.set_title("ковзне відбиття: три відбиття", fontsize=11)
    for ax in axes:
        ax.set_xlim(-2.6, 2.6)
        ax.set_ylim(-2.2, 2.2)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-mahonian",
    node=NODE,
    caption="До задачі 1 нотатки: скільки підстановок Sₙ на відстані k від id у графі Келі суміжних транспозицій — тобто з k інверсіями. Для n = 4: 1, 3, 5, 6, 5, 3, 1; для n = 5 і 6 — справа. Розподіл симетричний (σ ↦ σ·w₀ міняє k на n(n−1)/2 − k) і дорівнює коефіцієнтам многочлена (1)(1 + q)(1 + q + q²)⋯(1 + q + … + qⁿ⁻¹).",
)
def mahonian(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.8))
    for ax, n, col in zip(axes, (4, 5, 6), (BLUE, GREEN, RUST), strict=True):
        cnt = Counter(G.inversions(p) for p in G.symmetric_group(n))
        ks = sorted(cnt)
        ax.bar(ks, [cnt[k] for k in ks], color=col, alpha=0.8)
        ax.set_title(
            f"$S_{n}$: {math.factorial(n)} елементів, діаметр {n * (n - 1) // 2}", fontsize=11
        )
        ax.set_xlabel("інверсії k")
        ax.xaxis.set_major_locator(plt.MaxNLocator(integer=True))
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("кількість σ")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-fifteen",
    node=NODE,
    caption="До задачі 2 нотатки: «п'ятнашки». Зліва — початкова позиція, справа — позиція Ллойда з переставленими 14 і 15. Кожен хід — транспозиція порожньої клітинки з сусідньою фішкою, і він міняє колір порожньої клітинки на шаховій дошці. Щоб порожня повернулась у кут, ходів має бути парна кількість, тож досяжні лише парні підстановки 15 фішок. Обмін 14 ↔ 15 — непарна підстановка, тому недосяжний.",
)
def fifteen(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.6))
    boards = [[*range(1, 16), 0], [*range(1, 14), 15, 14, 0]]
    for ax, b, ttl in zip(
        axes, boards, ("початкова: парна", "Ллойд: 14, 15 переставлені — непарна"), strict=True
    ):
        for k, v in enumerate(b):
            r, c = divmod(k, 4)
            dark = (r + c) % 2 == 1
            ax.add_patch(
                plt.Rectangle((c, 3 - r), 1, 1, color="#e8e2d5" if dark else "#f7f4ee", ec=GREY)
            )
            if v:
                hl = v in (14, 15) and b is boards[1]
                ax.text(
                    c + 0.5,
                    3 - r + 0.5,
                    str(v),
                    ha="center",
                    va="center",
                    fontsize=15,
                    color=RUST if hl else INK,
                )
        ax.set_xlim(0, 4)
        ax.set_ylim(0, 4)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(ttl, fontsize=12)
    fig.tight_layout()
    return fig
