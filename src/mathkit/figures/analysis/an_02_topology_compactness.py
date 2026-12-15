"""Гл. II §7 — компактні простори: скінченні підпокриття (теорема 18), бісекція, некомпактні
приклади, теореми 21–22, ε-сітки, Больцано–Вейєрштрасс, lim sup; застосування й задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon, Rectangle

from mathkit.core import compactness as C
from mathkit.figures import figure
from mathkit.figures.analysis.an_02_topology_open_closed import _bare
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.07"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _delta(t):
    return 0.02 + 0.2 * t


@figure(
    f"{NODE}-cover-subcover",
    node=NODE,
    caption="Теорема 18 у дії. Кожна точка t ∈ [0, 1] дає інтервал ]t − δ(t), t + δ(t)[ з δ(t) = 0,02 + 0,2t — нескінченне (континуальне) відкрите покриття (зверху показано кожен 80-й). Жадібний вибір найдальшого правого кінця дає підпокриття з 6 інтервалів: кінці x_k = 0,1·(1,5^k − 1). Справа від нуля інтервали ростуть, зліва найвужчі; число Лебега (лема 1) — λ = δ(0) = 0,02: будь-яка куля радіуса < λ лежить в одному інтервалі.",
)
def cover_subcover(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 4.6))
    cover = C.gauge_cover(_delta, 0, 1)
    for k, (lo, hi) in enumerate(cover[::80]):
        y = 1.2 + 0.09 * k
        ax.plot([lo, hi], [y, y], color=FAINT, lw=1.2)
        ax.plot((lo + hi) / 2, y, ".", color=FAINT, ms=3)
    sub = C.greedy_subcover(cover, 0, 1)
    for k, (lo, hi) in enumerate(sub):
        y = 0.25 + 0.15 * k
        ax.plot([lo, hi], [y, y], color=BLUE, lw=3, solid_capstyle="butt")
        ax.plot([lo, lo], [y - 0.05, y + 0.05], color=BLUE, lw=1)
        ax.plot([hi, hi], [y - 0.05, y + 0.05], color=BLUE, lw=1)
        ax.text(
            hi + 0.01,
            y,
            f"$x_{k + 1} \\approx {0.1 * (1.5 ** (k + 1) - 1):.3f}$",
            fontsize=8,
            va="center",
        )
    ax.plot([0, 1], [0, 0], color=INK, lw=2.5)
    ax.plot([0, 1], [0, 0], "o", color=INK, ms=5)
    ax.text(0.5, -0.17, "$[0, 1]$", ha="center")
    ax.annotate("", (0.0, -0.32), (0.02, -0.32), arrowprops=dict(arrowstyle="<->", color=RUST))
    ax.text(0.03, -0.36, "$\\lambda = \\delta(0) = 0.02$", color=RUST, fontsize=9)
    ax.text(1.18, 2.4, "покриття\n(кожен 80-й)", color="#888888", fontsize=9, va="center")
    ax.text(1.18, 0.6, "6 інтервалів\nпідпокриття", color=BLUE, fontsize=9, va="center")
    ax.set(xlim=(-0.08, 1.4), ylim=(-0.5, 3.6), yticks=[])
    ax.spines[["top", "right", "left"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-bisection-anim",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Метод доведення теореми 18. Покриття ]1/n, 2[ відрізка ]0, 1] не має скінченного підпокриття. Ділимо навпіл і лишаємо половину, яку скінченно покрити не можна, — це завжди ліва. Відрізки [a_n, b_n] стягуються в точку α = 0. Для [0, 1] доведення закінчилося б тут суперечністю: α покрита якимсь відкритим V, а тоді V містить і всі малі [a_n, b_n]. Для ]0, 1] точка α = 0 «випала» — саме тому ]0, 1] не компактний.",
)
def bisection_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(8, 3.6))
    boxes = C.bisection_trap(lambda lo, r: lo < 1e-15, 0.0, 1.0, 9)
    for n in range(1, 14):
        y = 0.35 + 0.06 * n
        ax.plot([1 / n, 1.05], [y, y], color=FAINT, lw=1.2)
        ax.plot(1 / n, y, "o", mfc="white", mec=FAINT, ms=3)
    ax.plot([0, 1], [0, 0], color=INK, lw=2)
    ax.plot(0, 0, "o", mfc="white", mec=INK, ms=6)
    ax.plot(1, 0, "o", color=INK, ms=5)
    span = ax.plot([], [], color=RUST, lw=7, solid_capstyle="butt", alpha=0.7)[0]
    txt = ax.text(0.45, -0.25, "", fontsize=10)
    ax.text(1.07, 0.7, "$]1/n, 2[$", color="#888888")
    ax.set(xlim=(-0.05, 1.25), ylim=(-0.35, 1.25), yticks=[])
    ax.spines[["top", "right", "left"]].set_visible(False)

    def update(i):
        lo, hi = boxes[i]
        span.set_data([lo, hi], [0, 0])
        txt.set_text(f"$n = {i}$: $[a_n, b_n] = [0, {hi:.4g}]$ — не покривається скінченно")
        return span, txt

    return FuncAnimation(fig, update, frames=len(boxes), blit=False)


@figure(
    f"{NODE}-noncompact",
    node=NODE,
    caption="Три обличчя некомпактності. Ліворуч: ℝ покрито інтервалами ]n − 1, n + 1[; викиньте будь-який — точка n стане непокритою, тож жодного скінченного підпокриття немає (втеча на нескінченність). У центрі: ]0, 1] з покриттям ]1/n, 2[ — скінченне число покриває лише ]1/N, 1] (втеча до точки, якої немає). Праворуч — теорема 20 навиворіт: [n, +∞[ замкнені, спадні й непорожні, а перетин порожній; у компакті так бути не може.",
)
def noncompact(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.6))
    ax = axs[0]
    for n in range(-3, 5):
        y = 0.15 + 0.12 * ((n + 3) % 2)
        ax.plot([n - 1, n + 1], [y, y], color=BLUE if n != 1 else RUST, lw=2, alpha=0.7)
    ax.plot(1, 0, "o", color=RUST)
    ax.text(
        1, -0.15, "$n = 1$ покрито\nлише $]0, 2[$", color=RUST, ha="center", va="top", fontsize=8
    )
    ax.axhline(0, color=INK, lw=1)
    ax.set(xlim=(-3.5, 4.5), ylim=(-0.6, 0.6), yticks=[], title="$\\mathbb{R}$, $]n - 1, n + 1[$")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax = axs[1]
    for k, n in enumerate((1, 2, 3, 5, 8, 13)):
        y = 0.1 + 0.08 * k
        ax.plot([1 / n, 1.3], [y, y], color=BLUE, lw=2, alpha=0.7)
        ax.plot(1 / n, y, "o", mfc="white", mec=BLUE, ms=4)
    ax.plot([0, 1], [0, 0], color=INK, lw=2)
    ax.plot(0, 0, "o", mfc="white", mec=RUST, ms=7)
    ax.text(0.0, -0.08, "$0 \\notin$", color=RUST, ha="center", va="top")
    ax.set(xlim=(-0.1, 1.35), ylim=(-0.25, 0.65), yticks=[], title="$]0, 1]$, $]1/n, 2[$")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax = axs[2]
    for n in range(0, 6):
        y = 0.1 + 0.1 * n
        ax.plot([n, 8], [y, y], color=PURPLE, lw=3, alpha=0.75)
        ax.plot(n, y, "o", color=PURPLE, ms=4)
        ax.annotate("", (8.4, y), (8.0, y), arrowprops=dict(arrowstyle="->", color=PURPLE))
        ax.text(n, y + 0.03, f"$[{n}, +\\infty[$", fontsize=7, color=PURPLE)
    ax.text(4, -0.12, "$\\bigcap_n [n, +\\infty[ = \\varnothing$", ha="center", fontsize=11)
    ax.set(xlim=(-0.5, 9), ylim=(-0.25, 0.8), yticks=[], title="спадні замкнені в $\\mathbb{R}$")
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-compact-closed",
    node=NODE,
    caption="Теорема 21 (метричний випадок). Ліворуч: F компактна, a — точка її замикання. Множини F_n = F ∩ B'(a, 1/n) замкнені в F, спадні й непорожні (a — точка прикосновення), тож за наслідком 2 теореми 20 мають спільну точку — а це може бути лише a. Отже, a ∈ F. Праворуч: F = ]0, 1] не компактна — F_n = ]0, 1/n] спадають, непорожні, замкнені в F, але перетин порожній: точка 0 ∉ F.",
)
def compact_closed(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    ax = axs[0]
    t = np.linspace(0, 2 * np.pi, 300)
    blob = np.c_[1.3 * np.cos(t) + 0.25 * np.cos(3 * t), 0.9 * np.sin(t)]
    ax.add_patch(Polygon(blob, closed=True, fc=BLUE, alpha=0.12, ec=BLUE, lw=1.5))
    a = blob[40]
    for r, al in ((0.9, 0.08), (0.45, 0.14), (0.22, 0.22), (0.11, 0.3)):
        ax.add_patch(Circle(a, r, fc=RUST, alpha=al, ec=RUST, lw=0.8))
    ax.plot(*a, "o", color=INK, ms=5)
    ax.text(a[0] + 0.1, a[1] + 0.12, "$a$")
    ax.text(-0.5, -0.1, "$F$", color=BLUE, fontsize=14)
    ax.text(1.3, -0.7, "$F_n = F \\cap B'(a, 1/n)$", color=RUST)
    _bare(ax, ((-1.8, 2.3), (-1.3, 1.6)))
    ax = axs[1]
    for k, n in enumerate((1, 2, 4, 8)):
        y = 0.1 + 0.12 * k
        ax.plot([0, 1 / n], [y, y], color=RUST, lw=3, alpha=0.8)
        ax.plot(0, y, "o", mfc="white", mec=RUST, ms=5)
        ax.plot(1 / n, y, "o", color=RUST, ms=4)
        ax.text(1 / n + 0.02, y, "$]0, 1]$" if n == 1 else f"$]0, 1/{n}]$", fontsize=8, va="center")
    ax.plot([0, 1], [0, 0], color=INK, lw=2)
    ax.plot(0, 0, "o", mfc="white", mec=INK, ms=7)
    ax.text(
        0.5, -0.12, "$\\bigcap_n\\, ]0, 1/n] = \\varnothing$", ha="center", va="top", fontsize=11
    )
    ax.set(xlim=(-0.1, 1.2), ylim=(-0.3, 0.6), yticks=[])
    ax.spines[["top", "right", "left"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-eps-net",
    node=NODE,
    caption="Лема 2: компакт покривається скінченним числом куль будь-якого радіуса ε. Ліворуч — жадібна ε-сітка з доведення: беремо точку, не покриту вже вибраними кулями; центри попарно на відстані ≥ ε, тож у компакті процес обривається. Праворуч — ціна розмірності: мінімальна кількість sup-куль радіуса ε, що покривають [0, 1]^d, дорівнює ⌈1/(2ε)⌉^d. Скінченна при кожному d (компактність), але росте як ε^{−d}. У нескінченновимірній кулі сітки немає взагалі: e_n в ℓ² попарно на відстані √2.",
)
def eps_net(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.6))
    ax = axs[0]
    th = rng.uniform(0, 2 * np.pi, 6000)
    rr = np.sqrt(rng.uniform(0, 1, 6000))
    pts = np.c_[1.4 * rr * np.cos(th), rr * np.sin(th)]
    pts = pts[(pts[:, 0] + 0.2) ** 2 + (pts[:, 1] - 0.1) ** 2 > 0.12]
    net = C.greedy_net(pts, 0.3)
    ax.plot(pts[:, 0], pts[:, 1], ".", color=BLUE, ms=1, alpha=0.4, rasterized=True)
    for c in net:
        ax.add_patch(Circle(c, 0.3, fc="none", ec=RUST, lw=0.7, alpha=0.8))
    ax.plot(net[:, 0], net[:, 1], "o", color=RUST, ms=3)
    ax.text(-1.5, 1.2, f"ε = 0.3: {len(net)} куль", color=RUST)
    _bare(ax, ((-1.8, 1.8), (-1.35, 1.35)))
    ax = axs[1]
    eps = np.geomspace(0.01, 0.5, 200)
    for d, col in ((1, BLUE), (2, GREEN), (3, GOLD), (10, RUST)):
        ax.plot(
            eps, [C.cube_covering_number(e, d) for e in eps], color=col, lw=1.8, label=f"$d = {d}$"
        )
    ax.set(
        xscale="log",
        yscale="log",
        xlabel="$\\varepsilon$",
        ylabel="$N(\\varepsilon)$ для $[0, 1]^d$",
    )
    ax.axvline(0.1, color=FAINT, lw=0.8, ls=":")
    ax.text(0.105, 3e12, "$\\varepsilon = 0.1$:\n$5, 25, 125, \\ldots, 5^{10}$", fontsize=8)
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-bolzano",
    node=NODE,
    caption="Задача 2: Больцано–Вейєрштрасс бісекцією для x_n = sin n. Ліворуч — члени (сірі) і вибрана підпослідовність (руда): на кожному кроці лишаємо ту половину відрізка, де лежить більше членів хвоста, і беремо наступний номер у ній. Праворуч — вкладені відрізки довжини 2/2^k. Оскільки n mod 2π щільні в колі, кожна точка [−1, 1] — точка згущення sin n, і бісекція знаходить одну з них.",
)
def bolzano(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4), gridspec_kw=dict(width_ratios=[3, 1]))
    x = np.sin(np.arange(1, 200001))
    boxes, idx = C.bw_bisection(x, -1.0, 1.0, 12)
    ax = axs[0]
    n = np.arange(1, 401)
    ax.plot(n, x[:400], ".", color=FAINT, ms=3)
    sel = [i for i in idx if i < 400]
    ax.plot(np.array(sel) + 1, x[sel], "o", color=RUST, ms=4)
    ax.set(xlabel="$n$", ylabel="$\\sin n$", xlim=(0, 400))
    ax.text(5, 1.08, f"номери: {', '.join(str(i + 1) for i in idx[:7])}, …", color=RUST, fontsize=9)
    _spines(ax)
    ax = axs[1]
    for k, (lo, hi) in enumerate(boxes):
        ax.plot([k, k], [lo, hi], color=BLUE, lw=5, solid_capstyle="butt", alpha=0.7)
    ax.set(xlabel="крок $k$", ylim=(-1.05, 1.05))
    ax.text(1, 0.6, "довжина $2/2^k$", fontsize=9, color=BLUE)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-limsup",
    node=NODE,
    caption="Задача 4: x_n = (1 + (−1)^n)/2 + (−1)^n/n. Точки згущення — 0 і 1 (компактність ℝ̄ гарантує, що вони є). Верхня межа хвоста s_n = sup_{k≥n} x_k спадає до lim sup = 1, нижня — зростає до lim inf = 0. Не плутати з sup = 3/2 (при n = 2) і inf = −1 (при n = 1): вони визначаються першими членами, а lim sup / lim inf — лише хвостом.",
)
def limsup(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 4.2))
    n = np.arange(1, 61)
    y = (1 + (-1.0) ** n) / 2 + (-1.0) ** n / n
    ax.plot(n, y, "o", color=BLUE, ms=4)
    ax.step(
        n,
        C.tail_sups(np.r_[y, np.ones(400)])[:60],
        where="post",
        color=RUST,
        lw=1.6,
        label="$\\sup_{k \\geq n} x_k$",
    )
    ax.step(
        n,
        C.tail_infs(np.r_[y, np.zeros(400)])[:60],
        where="post",
        color=GREEN,
        lw=1.6,
        label="$\\inf_{k \\geq n} x_k$",
    )
    ax.axhline(1, color=RUST, lw=0.6, ls=":")
    ax.axhline(0, color=GREEN, lw=0.6, ls=":")
    ax.annotate(
        "$\\sup = 3/2$",
        (2, 1.5),
        (6, 1.45),
        arrowprops=dict(arrowstyle="->", color=INK),
        fontsize=9,
    )
    ax.annotate(
        "$\\inf = -1$", (1, -1), (5, -0.9), arrowprops=dict(arrowstyle="->", color=INK), fontsize=9
    )
    ax.text(61, 1, "lim sup = 1", color=RUST, va="center")
    ax.text(61, 0, "lim inf = 0", color=GREEN, va="center")
    ax.set(xlabel="$n$", xlim=(0, 70))
    ax.legend(frameon=False, loc="lower right")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-norm-constants",
    node=NODE,
    caption="Задача 5 і теорема 23: N(x) = |x₁| + 2|x₂| + |x₁ − x₂|. Одинична куля {N ≤ 1} (синій шестикутник) затиснута між квадратами |x|_∞ ≤ 1/5 і |x|_∞ ≤ 1/2. Отже, 2|x|_∞ ≤ N(x) ≤ 5|x|_∞, і константи точні: торкання в (±1/2, 0) і (±1/5, ∓1/5). У доведенні Шварца нижня константа береться з компактності «сфери» |x|_∞ = 1: N на ній додатна й неперервна, тож відокремлена від нуля.",
)
def norm_constants(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.2, 5.6))
    t = np.linspace(0, 2 * np.pi, 2000)
    d = np.c_[np.cos(t), np.sin(t)]
    r = 1 / C.problem_norm(d)
    ax.fill(r * d[:, 0], r * d[:, 1], color=BLUE, alpha=0.15)
    ax.plot(r * d[:, 0], r * d[:, 1], color=BLUE, lw=2, label="$N(x) = 1$")
    for s, col, lab in ((0.5, RUST, "$|x|_\\infty = 1/2$"), (0.2, GREEN, "$|x|_\\infty = 1/5$")):
        ax.add_patch(Rectangle((-s, -s), 2 * s, 2 * s, fc="none", ec=col, lw=1.6, label=lab))
    for p in ((0.5, 0), (-0.5, 0), (0.2, -0.2), (-0.2, 0.2)):
        ax.plot(*p, "o", color=INK, ms=4)
    ax.axhline(0, color=FAINT, lw=0.5)
    ax.axvline(0, color=FAINT, lw=0.5)
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    _bare(ax, ((-0.65, 0.65), (-0.6, 0.6)))
    return fig


@figure(
    f"{NODE}-branch-and-bound",
    node=NODE,
    caption="Застосування: глобальна оптимізація гілками й межами — та сама бісекція, що в теоремі 18. Для f(t) = sin 3t + 0,3t² з константою Ліпшиця L ділимо [−4, 4] навпіл і відкидаємо відрізок, якщо нижня оцінка f(c) − L·(довжина)/2 вже гірша за найкраще знайдене. Смужки внизу — оброблені відрізки за глибиною: подрібнення йде лише біля кандидатів у мінімум. Компактність гарантує, що мінімум існує і що кожен рівень дерева скінченний.",
)
def branch_and_bound(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(
        2, 1, figsize=(10, 5.6), sharex=True, gridspec_kw=dict(height_ratios=[2, 1.3])
    )
    f = lambda t: math.sin(3 * t) + 0.3 * t * t  # noqa: E731
    lip = 3 + 0.6 * 4
    grid = np.linspace(-4, 4, 2000)
    axs[0].plot(grid, np.sin(3 * grid) + 0.3 * grid**2, color=BLUE, lw=1.8)
    xs, fs, _ = C.branch_and_bound(f, lip, -4, 4, 1e-4)
    axs[0].plot(xs, fs, "o", color=RUST)
    axs[0].text(xs + 0.2, fs - 0.3, f"$t^* \\approx {xs:.3f}$", color=RUST)
    axs[0].set(ylabel="$f(t)$")
    _spines(axs[0])
    best = min(f(t) for t in grid)
    stack, depth_boxes = [(-4.0, 4.0, 0)], []
    while stack:
        lo, hi, dpt = stack.pop()
        c = (lo + hi) / 2
        depth_boxes.append((lo, hi, dpt))
        if f(c) - lip * (hi - lo) / 2 > best - 1e-4 or dpt > 13:
            continue
        stack += [(lo, c, dpt + 1), (c, hi, dpt + 1)]
    for lo, hi, dpt in depth_boxes:
        axs[1].plot([lo, hi], [dpt, dpt], color=PURPLE, lw=3, solid_capstyle="butt", alpha=0.6)
    axs[1].set(ylabel="глибина", xlabel="$t$")
    axs[1].invert_yaxis()
    _spines(axs[1])
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-problem-cube",
    node=NODE,
    caption="Задача 3: [0, 1]² покривають 25 замкнених sup-куль радіуса 0,1 (квадрати 0,2 × 0,2), а менше — не можна: 25 точок ґратки з кроком 1/4 > 0,2 попарно віддалені більше ніж на 2ε, і жодна куля діаметра 2ε не містить двох із них.",
)
def problem_cube(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(5.4, 5.4))
    for i in range(5):
        for j in range(5):
            ax.add_patch(
                Rectangle(
                    (0.2 * i, 0.2 * j),
                    0.2,
                    0.2,
                    fc=BLUE,
                    alpha=0.08 + 0.06 * ((i + j) % 2),
                    ec=BLUE,
                    lw=0.8,
                )
            )
            ax.plot(0.2 * i + 0.1, 0.2 * j + 0.1, "+", color=BLUE, ms=5)
    g = np.linspace(0, 1, 5)
    gx, gy = np.meshgrid(g, g)
    ax.plot(gx, gy, "o", color=RUST, ms=5)
    ax.add_patch(Rectangle((0, 0), 1, 1, fc="none", ec=INK, lw=1.5))
    _bare(ax, ((-0.05, 1.05), (-0.05, 1.05)))
    return fig
