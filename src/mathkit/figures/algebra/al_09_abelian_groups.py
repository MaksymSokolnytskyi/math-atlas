"""Гл. 9 §1 Вінберга (с. 372–386) — абелеві групи: базиси решітки, форма Сміта, вирівняні базиси,
китайська теорема на торі, кристалографічне обмеження, обернена решітка, циклічність ℤ_p*;
застосування — група пісочниці; задача — зведення базису."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon

from mathkit.core import abelian as A
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.09.01"
GREY = "#bbbbbb"


def _blank(ax, lim=None):
    ax.set(aspect="equal", xticks=[], yticks=[])
    if lim:
        ax.set(xlim=lim[:2], ylim=lim[2:])
    for s in ax.spines.values():
        s.set_visible(False)


def _lattice(e1, e2, r=12):
    k = np.array(list(itertools.product(range(-r, r + 1), repeat=2)))
    return k @ np.array([e1, e2], float)


def _inside(p, x0, x1, y0, y1):
    return p[(p[:, 0] >= x0) & (p[:, 0] <= x1) & (p[:, 1] >= y0) & (p[:, 1] <= y1)]


def _arrow(ax, v, color, start=(0, 0), lw=2.4):
    ax.annotate(
        "",
        (start[0] + v[0], start[1] + v[1]),
        start,
        arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw, "shrinkA": 0, "shrinkB": 0},
        zorder=5,
    )


@figure(
    f"{NODE}-bases",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Одна решітка — безліч базисів. На кожному кроці до одного вектора додається інший, помножений на ціле: матриця переходу має визначник ±1. Паралелограм витягується, але площа не змінюється, і всередині ніколи не з'являється точок решітки. Наприкінці — пара з визначником 2: площа подвоїлась, у центрі з'явилася точка, отже, це базис лише підгрупи.",
)
def bases(rng):
    fig, ax = plt.subplots(figsize=(7.0, 5.4), layout="constrained")
    e = np.array([[1.0, 0.0], [0.5, 0.9]])
    pts = _lattice(*e)
    coef = [
        ((1, 0), (0, 1)),
        ((1, 0), (1, 1)),
        ((2, 1), (1, 1)),
        ((2, 1), (-1, 0)),
        ((1, 1), (-1, 0)),
        ((1, 1), (-1, 1)),
    ]
    _blank(ax, (-3.2, 4.4, -1.5, 3.6))
    ax.plot(*pts.T, "o", color=INK, ms=4)
    par = Polygon(np.zeros((4, 2)), closed=True, fc=GOLD, ec=GOLD, alpha=0.4)
    ax.add_patch(par)
    lines = [ax.plot([], [], "-o", color=c, lw=3, ms=8, markevery=[1])[0] for c in (BLUE, RUST)]
    label = ax.text(0.02, 0.97, "", transform=ax.transAxes, va="top", fontsize=14, color=INK)
    hold, move = 12, 10

    def update(k):
        i, r = divmod(k, hold + move)
        a = np.array(coef[i], float)
        s = max(0, r - hold + 1) / move if i + 1 < len(coef) else 0
        if s:
            s = s * s * (3 - 2 * s)
            a = (1 - s) * a + s * np.array(coef[i + 1], float)
        v = a @ e
        par.set_xy([(0, 0), v[0], v[0] + v[1], v[1]])
        for ln, w in zip(lines, v, strict=True):
            ln.set_data([0, w[0]], [0, w[1]])
        d = coef[i][0][0] * coef[i][1][1] - coef[i][0][1] * coef[i][1][0]
        label.set_text(f"$\\det C={d}$" if not s else "")
        return []

    n = (len(coef) - 1) * (hold + move) + 2 * hold
    return FuncAnimation(
        fig,
        lambda k: update(min(k, (len(coef) - 1) * (hold + move) + hold - 1)),
        frames=n,
        blit=False,
    )


@figure(
    f"{NODE}-smith",
    node=NODE,
    caption="Приклад 2: зведення матриці до діагонального вигляду цілими перетвореннями рядків і стовпців. Кут (рудий) зменшується, доки не поділить усе; далі робота йде в меншому блоці. Нулі світлі. Результат diag(1, 2, 20): отже, група з трьома твірними й такими співвідношеннями — ℤ₂ ⊕ ℤ₂₀.",
)
def smith_steps(rng):
    steps: list = []
    A.smith([[2, 6, 2], [2, 3, 4], [4, 2, 4]], steps)
    uniq = [m for i, m in enumerate(steps) if i == 0 or m != steps[i - 1]]
    cols = 4
    rows = -(-len(uniq) // cols)
    fig, axs = plt.subplots(rows, cols, figsize=(9.6, 2.25 * rows), layout="constrained")
    for ax in axs.flat:
        ax.set_axis_off()
    for k, (ax, m) in enumerate(zip(axs.flat, uniq, strict=False)):
        _blank(ax, (-0.1, 3.1, -3.1, 0.1))
        done = 0
        while done < 3 and all(m[done][j] == 0 == m[j][done] for j in range(3) if j != done):
            done += 1
        for i, j in itertools.product(range(3), repeat=2):
            x = m[i][j]
            col = GREEN if i == j < done else RUST if i == j == done else BLUE
            alpha = 0.0 if x == 0 else 0.45 if i == j <= done else 0.15
            ax.add_patch(
                Polygon(
                    [(j, -i), (j + 1, -i), (j + 1, -i - 1), (j, -i - 1)],
                    fc=col,
                    ec="none",
                    alpha=alpha,
                )
            )
            ax.text(
                j + 0.5,
                -i - 0.5,
                f"${x}$",
                ha="center",
                va="center",
                fontsize=14,
                color=GREY if x == 0 else INK,
            )
        if k:
            ax.text(-0.32, -1.5, "$\\to$", ha="center", va="center", fontsize=16, color=INK)
        ax.set_axis_on()
    return fig


@figure(
    f"{NODE}-aligned",
    node=NODE,
    caption="Теорема 5. Чорні точки — решітка L, кружки — підгрупа N, породжена векторами 2e₁ + 2e₂ і 4e₁ − 2e₂. Ліворуч: базиси вибрано навмання, видно лише, що індекс — 12 точок на паралелограм. Праворуч: ті самі L і N у вирівняних базисах — базис N отримано з базису L множенням на інваріантні множники 2 і 6. Отже, L/N ≅ ℤ₂ ⊕ ℤ₆.",
)
def aligned(rng):
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 5.0), layout="constrained")
    e = np.array([[1.0, 0.12], [0.35, 0.95]])
    c = [[2, 4], [2, -2]]  # стовпці — твірні N
    u, d, _ = A.smith(c)
    new = np.array(A.rational_inverse(u), float).T @ e  # новий базис L: (e)U⁻¹
    f = np.array(c, float).T @ e
    big = _lattice(*e, 14)
    sub = _lattice(*f, 14)
    for ax, (p, q), (s, t) in zip(
        axs, (e, new), (f, (d[0][0] * new[0], d[1][1] * new[1])), strict=True
    ):
        if ax is axs[1]:
            p, q, s, t = [w * (1 if w[0] >= 0 else -1) for w in (p, q, s, t)]
        ax.add_patch(Polygon([(0, 0), s, s + t, t], fc=GOLD, ec=GOLD, alpha=0.3))
        cen = (s + t) / 2
        win = (cen[0] - 5.4, cen[0] + 5.4, cen[1] - 4.6, cen[1] + 4.6)
        ax.plot(*_inside(big, *win).T, "o", color=INK, ms=3.2)
        ax.plot(*_inside(sub, *win).T, "o", mfc="none", mec=INK, ms=10, mew=1.1)
        _arrow(ax, s, RUST, lw=1.8)
        _arrow(ax, t, RUST, lw=1.8)
        _arrow(ax, p, BLUE, lw=3)
        _arrow(ax, q, BLUE, lw=3)
        _blank(ax, win)
    axs[0].set_title("довільні базиси")
    axs[1].set_title("вирівняні: $f_1=2e_1$, $f_2=6e_2$")
    return fig


@figure(
    f"{NODE}-crt-torus",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Китайська теорема про остачі на торі. Вузли сітки 3 × 5 — елементи ℤ₃ ⊕ ℤ₅, намотка — кратні елемента (1, 1): кожен крок додає одиницю в обох координатах. Оскільки 3 і 5 взаємно прості, лінія проходить через усі 15 вузлів, перш ніж замкнутися: ℤ₁₅ ≅ ℤ₃ ⊕ ℤ₅. На сітці 3 × 6 вона замкнулася б через 6 кроків, оминувши 12 вузлів.",
)
def crt_torus(rng):
    fig = plt.figure(figsize=(6.6, 5.2))
    ax = fig.add_axes((0, 0, 1, 1), projection="3d", computed_zorder=False)

    def torus(a, b, r=0.45):  # a — уздовж великого кола, b — малого
        return (1 + r * np.cos(b)) * np.cos(a), (1 + r * np.cos(b)) * np.sin(a), r * np.sin(b)

    g = np.linspace(0, 2 * math.pi, 60)
    aa, bb = np.meshgrid(g, g)
    ax.plot_surface(
        *torus(aa, bb, 0.445), color=GREY, alpha=0.16, lw=0, shade=False, rcount=40, ccount=40
    )
    tau = 2 * math.pi
    for i in range(5):
        ax.plot(*torus(np.full_like(g, i * tau / 5), g), color=GREY, lw=0.8)
    for j in range(3):
        ax.plot(*torus(g, np.full_like(g, j * tau / 3)), color=GREY, lw=0.8)
    s = np.linspace(0, 15, 1501)
    path = np.array(torus(s * tau / 5, s * tau / 3))
    n = np.arange(15)
    nodes = np.array(torus(n * tau / 5, n * tau / 3))
    (ln,) = ax.plot([], [], [], color=RUST, lw=2.4, zorder=4)
    (pt,) = ax.plot([], [], [], "o", color=BLUE, ms=9, zorder=5)
    out = np.array(torus(n * tau / 5, n * tau / 3, 0.6))
    texts = [
        ax.text(
            *out[:, k],
            str(k),
            color=INK,
            fontsize=12,
            ha="center",
            va="center",
            visible=False,
            zorder=6,
        )
        for k in n
    ]
    ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=1.2)
    ax.view_init(elev=48, azim=-60)
    frames = 120

    def update(k, t):
        m = min(15.0, 15 * k / (frames * 0.8))
        i = round(m * 100)
        ln.set_data_3d(*path[:, : i + 1])
        c = min(15, int(m) + 1)
        pt.set_data_3d(*nodes[:, :c])
        for q, tx in enumerate(texts):
            tx.set_visible(q < c)

    return spin(fig, frames=frames, sweep=40, rock=True, update=update)


@figure(
    f"{NODE}-restriction",
    node=NODE,
    caption="Чому кристал не має осі 5-го порядку. Нехай a — найкоротший вектор решітки (синій). Його образи при поворотах (сірі) теж у решітці, а отже, і їхні суми та різниці. При порядках 4 і 6 нічого коротшого не виникає. При порядку 5 сума a + g²a (руда) коротша за a, при порядку 8 коротша різниця ga − a — суперечність із вибором a.",
)
def restriction(rng):
    fig, axs = plt.subplots(1, 4, figsize=(11.2, 3.2), layout="constrained")
    for ax, n in zip(axs, (4, 6, 5, 8), strict=True):
        ang = 2 * math.pi * np.arange(n) / n + math.pi / 2
        p = np.array([np.cos(ang), np.sin(ang)]).T
        ax.add_patch(Circle((0, 0), 1, fc=GREY, ec="none", alpha=0.15))
        for q in p[1:]:
            _arrow(ax, q, GREY, lw=1.6)
        _arrow(ax, p[0], BLUE, lw=2.8)
        if n == 5:
            w = p[0] + p[2]
            ax.plot(*np.array([p[0], w, p[2]]).T, color=RUST, lw=1, ls="--")
            _arrow(ax, w, RUST, lw=2.8)
        elif n == 8:
            w = p[1] - p[0]
            _arrow(ax, w, RUST, start=p[0], lw=2.8)
        else:
            k = np.array([(i, j) for i in range(-2, 3) for j in range(-2, 3)]) @ np.array(
                [p[0], p[1]]
            )
            ax.plot(*k.T, "o", color=INK, ms=4)
        ax.set_title(f"порядок {n}", color=RUST if n in (5, 8) else GREEN)
        _blank(ax, (-1.35, 1.35, -1.35, 1.35))
    return fig


@figure(
    f"{NODE}-crystal",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Гранецентрована кубічна решітка (ліворуч; мідь, золото, алюміній) і обернена до неї — об'ємноцентрована (праворуч). Сині вектори — базис решітки, золотий паралелепіпед — фундаментальний. Його об'єм — чверть куба, бо в кубічній комірці чотири атоми. Обернену решітку бачать у дифракції рентгенівських променів: кожна її точка — напрямок яскравої плями.",
)
def crystal(rng):
    fig = plt.figure(figsize=(9.4, 4.8))
    cube = np.array(list(itertools.product((0, 1), repeat=3)), float)
    faces = np.array(
        [[0.5, 0.5, z] for z in (0, 1)]
        + [[0.5, z, 0.5] for z in (0, 1)]
        + [[z, 0.5, 0.5] for z in (0, 1)]
    )
    fcc = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) / 2
    rec = A.reciprocal(fcc) / (4 * math.pi)  # куб оберненої решітки — одиничний
    data = [
        (np.vstack([cube, faces]), fcc, "решітка"),
        (np.vstack([cube, [[0.5] * 3]]), rec, "обернена решітка"),
    ]
    axes = []
    for k, (pts, basis, name) in enumerate(data):
        ax = fig.add_axes((0.5 * k, 0, 0.5, 0.92), projection="3d", computed_zorder=False)
        origin = np.zeros(3) if k == 0 else np.array([0.5, 0.5, 0.5])
        for i, j in itertools.combinations(range(8), 2):
            if abs(cube[i] - cube[j]).sum() == 1:
                ax.plot(*zip(cube[i], cube[j], strict=True), color=GREY, lw=1.1)
        cell = np.array([origin + np.array(c) @ basis for c in itertools.product((0, 1), repeat=3)])
        idx = list(itertools.product((0, 1), repeat=3))
        for i, j in itertools.combinations(range(8), 2):
            if sum(abs(a - b) for a, b in zip(idx[i], idx[j], strict=True)) == 1:
                ax.plot(*zip(cell[i], cell[j], strict=True), color=GOLD, lw=2.2, zorder=3)
        for b in basis:
            ax.plot(*zip(origin, origin + b, strict=True), color=BLUE, lw=3.4, zorder=4)
        ax.scatter(
            *np.vstack([pts, cell]).T, s=70, color=RUST if k else INK, depthshade=False, zorder=5
        )
        lim = (0, 1.5) if k else (0, 1)
        ax.set(xlim=lim, ylim=lim, zlim=lim)
        ax.set_axis_off()
        ax.set_box_aspect((1, 1, 1), zoom=1.08 if k else 0.92)
        ax.set_title(name, color=INK)
        ax.view_init(elev=20, azim=-55)
        axes.append(ax)

    return spin(fig, axes=axes, frames=96, sweep=360)


@figure(
    f"{NODE}-discrete-log",
    node=NODE,
    caption="Група ℤ₄₁* циклічна, твірна — 6. Ліворуч: лишки 1…40 розставлено на колі за показником k у 6ᵏ; множення на 6 — поворот на один крок. Квадрати (сині) — парні показники, тобто підгрупа індексу 2; −1 = 40 стоїть навпроти одиниці. Праворуч: той самий показник як функція лишка. Порядку не видно: на цьому стоїть обмін ключами Діффі — Геллмана.",
)
def discrete_log(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.8), layout="constrained")
    p, g = 41, 6
    x = [pow(g, k, p) for k in range(p - 1)]
    for k, v in enumerate(x):
        t = math.pi / 2 - 2 * math.pi * k / (p - 1)
        col = BLUE if k % 2 == 0 else RUST
        a.plot(math.cos(t), math.sin(t), "o", color=col, ms=9)
        a.text(
            1.13 * math.cos(t),
            1.13 * math.sin(t),
            str(v),
            ha="center",
            va="center",
            fontsize=10,
            color=INK,
            fontweight="bold" if v in (1, 40, 6) else "normal",
        )
    a.add_patch(Circle((0, 0), 1, fc="none", ec=GREY, lw=0.8, zorder=0))
    a.plot([0, 0], [-0.94, 0.94], color=GREY, lw=1, ls="--")
    _blank(a, (-1.25, 1.25, -1.25, 1.25))
    k = np.arange(p - 1)
    b.scatter(x, k, c=[BLUE if i % 2 == 0 else RUST for i in k], s=26)
    b.set(xlabel="лишок $x$", ylabel="$k$: $6^k=x$")
    b.spines[["left", "bottom"]].set_color(GREY)
    return fig


def _stabilize(h):
    h = h.copy()
    while (big := h >= 4).any():
        q = h // 4 * big
        h -= 4 * q
        h[1:] += q[:-1]
        h[:-1] += q[1:]
        h[:, 1:] += q[:, :-1]
        h[:, :-1] += q[:, 1:]
    return h


@figure(
    f"{NODE}-sandpile",
    node=NODE,
    caption="Група пісочниці. У клітинках лежить 0–3 піщинки; де їх стало 4, клітинка обсипається — по одній сусідам (з краю — геть). Рекурентні конфігурації з дією «додати й обсипати» утворюють скінченну абелеву групу, фактор ℤⁿ за образом лапласіана. Тут — її нейтральний елемент на квадратах 32 × 32 і 96 × 96: нуль абелевої групи виглядає так.",
)
def sandpile(rng):
    from matplotlib.colors import ListedColormap

    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.9), layout="constrained")
    cmap = ListedColormap(["#f4efe2", GOLD, RUST, BLUE])
    for ax, n in zip(axs, (32, 96), strict=True):
        top = np.full((n, n), 6)
        e = _stabilize(top - _stabilize(top))
        ax.imshow(e, cmap=cmap, vmin=0, vmax=3, interpolation="nearest")
        _blank(ax)
        ax.set_title(f"{n} × {n}")
    return fig


@figure(
    f"{NODE}-task-reduction",
    node=NODE,
    caption="До задачі 6. Та сама решітка, два базиси. Ліворуч заданий: вектори довгі й майже паралельні, коротких векторів решітки з нього не видно. Праворуч зведений алгоритмом Лагранжа — Гаусса: найкоротший вектор уже в базисі. Площі паралелограмів рівні. У розмірності кілька сотень така задача практично нерозв'язна — на цьому стоїть постквантова криптографія.",
)
def task_reduction(rng):
    fig, axs = plt.subplots(1, 2, figsize=(10.2, 4.7), layout="constrained")
    a, b = np.array([47.0, 95.0]), np.array([215.0, 460.0])
    r = A.gauss_reduce(a, b)
    pts = _lattice(*r, 40)
    for ax, (p, q), s, name in ((axs[0], (a, b), 330, "заданий"), (axs[1], r, 75, "зведений")):
        ax.add_patch(Polygon([(0, 0), p, p + q, q], fc=GOLD, ec=GOLD, alpha=0.4))
        c = (p + q) / 2
        win = (c[0] - s, c[0] + s, c[1] - s * 0.9, c[1] + s * 0.9)
        ax.plot(*_inside(pts, *win).T, "o", color=INK, ms=2 if s > 100 else 5)
        _arrow(ax, p, BLUE)
        _arrow(ax, q, RUST)
        ax.set_title(name)
        _blank(ax, win)
    return fig
