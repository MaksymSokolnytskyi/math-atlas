"""Гл. 9 §5 Вінберга (с. 407–420) — алгебраїчні розширення: корені кубічних рівнянь, поле F₁₆ і Фробеніус,
регістр зсуву, цілі числа Ейзенштейна, ланцюжок Фібоначчі й мозаїка Пенроуза як проєкції ґраток."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import PolyCollection

from mathkit.core import algebraic_extensions as A
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.09.05"
GREY = "#bbbbbb"


def _word(a) -> str:
    return "".join(str(c) for c in reversed(a))


@figure(
    f"{NODE}-cubics",
    node=NODE,
    caption="Два незвідні над ℚ кубічні многочлени. Ліворуч x³ − 2: один корінь дійсний, два комплексні, тож поле ℚ(∛2) інших коренів не містить — степінь поля розкладу 6. Праворуч x³ − 3x + 1: корені 2cos 40°, 2cos 80°, 2cos 160°, і кожен наступний є попереднім, піднесеним до квадрата, мінус 2 (стрілки). Приєднали один — дістали всі, степінь 3. Розрізняє їх дискримінант: −108 не квадрат, 81 = 9².",
)
def cubics(rng):
    fig, (ax, bx) = plt.subplots(
        1, 2, figsize=(9.8, 4.2), layout="constrained", width_ratios=(1, 1.25)
    )
    r = 2 ** (1 / 3)
    c = np.linspace(0, 2 * np.pi, 200)
    ax.plot(r * np.cos(c), r * np.sin(c), color=GREY, lw=0.9)
    ax.axhline(0, color=GREY, lw=0.9)
    z = r * np.exp(2j * np.pi * np.arange(3) / 3)
    ax.fill(z.real, z.imag, facecolor="none", edgecolor=GREY, lw=1.2, ls=(0, (4, 3)))
    ax.plot(z.real[1:], z.imag[1:], "o", color=RUST, ms=10)
    ax.plot(z.real[:1], z.imag[:1], "o", color=BLUE, ms=10)
    ax.text(r + 0.12, 0.12, r"$\sqrt[3]{2}$", fontsize=14, color=BLUE)
    ax.set(xlim=(-1.7, 2.0), ylim=(-1.6, 1.6), aspect="equal", title="$x^3-2$,  $D=-108$")
    ax.set_axis_off()
    x = np.linspace(-2.15, 2.0, 300)
    bx.plot(x, x**3 - 3 * x + 1, color=INK, lw=1.6)
    bx.axhline(0, color=GREY, lw=0.9)
    roots = [2 * math.cos(math.radians(t)) for t in (40, 80, 160)]
    for s, t, h in zip(roots, roots[1:] + roots[:1], (0.5, 0.45, -0.35), strict=True):
        bx.annotate(
            "",
            (t, 0),
            (s, 0),
            arrowprops={
                "arrowstyle": "-|>",
                "color": RUST,
                "lw": 1.6,
                "shrinkA": 7,
                "shrinkB": 7,
                "connectionstyle": f"arc3,rad={h}",
            },
        )
    bx.plot(roots, [0] * 3, "o", color=BLUE, ms=10, zorder=5)
    bx.text(-0.95, -1.75, r"$\alpha\mapsto\alpha^2-2$", fontsize=13, color=RUST, ha="center")
    bx.set(ylim=(-2.4, 3.6), title="$x^3-3x+1$,  $D=9^2$")
    bx.set_axis_off()
    return fig


@figure(
    f"{NODE}-frobenius",
    node=NODE,
    caption="Поле F₁₆: 15 ненульових елементів — степені одного елемента x, розставлені по колу. Стрілки — відображення Фробеніуса a ↦ a², подвоєння показника. Елементи однієї орбіти мають спільний мінімальний многочлен, і довжина орбіти — його степінь. Нерухома одиниця — це F₂, разом із парою x⁵, x¹⁰ (золоті) та нулем — підполе F₄. Підполя F₈ немає: 3 не ділить 4.",
)
def frobenius(rng):
    fig, ax = plt.subplots(figsize=(6.4, 6.2), layout="constrained")
    n = 15
    z = np.exp(1j * (np.pi / 2 - 2 * np.pi * np.arange(n) / n))
    seen, cols = set(), {0: INK, 5: GOLD, 1: BLUE, 3: GREEN, 7: RUST}
    for start, col in cols.items():
        orb, k = [], start
        while k not in orb:
            orb.append(k)
            k = 2 * k % n
        seen |= set(orb)
        for a, b in zip(orb, orb[1:] + orb[:1], strict=True):
            if a != b:
                ax.annotate(
                    "",
                    (z[b].real, z[b].imag),
                    (z[a].real, z[a].imag),
                    arrowprops={
                        "arrowstyle": "-|>",
                        "color": col,
                        "lw": 1.5,
                        "alpha": 0.8,
                        "shrinkA": 10,
                        "shrinkB": 10,
                        "connectionstyle": "arc3,rad=0.12",
                    },
                )
        ax.plot(z[orb].real, z[orb].imag, "o", color=col, ms=15, zorder=4)
    for k, a in enumerate(A.GF([1, 1, 0, 0, 1], 2).powers()):
        ax.text(
            1.2 * z[k].real,
            1.2 * z[k].imag,
            _word(a),
            ha="center",
            va="center",
            fontsize=11,
            color=INK,
        )
        ax.text(
            z[k].real,
            z[k].imag,
            str(k),
            ha="center",
            va="center",
            fontsize=9,
            color="white",
            zorder=5,
        )
    ax.set(xlim=(-1.4, 1.4), ylim=(-1.35, 1.35), aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-shift-register",
    node=NODE,
    kind="webp",
    fps=5,
    caption="До задачі 3: чотири комірки, на кожному такті все зсувається вліво, а справа входить сума двох лівих за модулем 2. Стан проходить усі 15 ненульових наборів і лише тоді повторюється, бо x — твірна групи F₁₆*. Внизу — послідовність, що виходить. Праворуч її автокореляція: 15 при повному збігу й −1 при кожному іншому зсуві. На цьому піку тримається GPS.",
)
def shift_register(rng):
    fig = plt.figure(figsize=(9.4, 4.2))
    ax = fig.add_axes((0.02, 0.05, 0.56, 0.9))
    bx = fig.add_axes((0.66, 0.17, 0.32, 0.72))
    s = A.lfsr([1, 1, 0, 0], [1, 0, 0, 0], 40)
    cells, texts = [], []
    for i in range(4):
        cells.append(
            ax.add_patch(plt.Rectangle((1 + 1.5 * i, 1.2), 1.2, 1.2, fc="white", ec=INK, lw=1.6))
        )
        texts.append(
            ax.text(1.6 + 1.5 * i, 1.8, "", ha="center", va="center", fontsize=22, color=INK)
        )
    ax.plot([1.6, 1.6], [2.4, 3.3], color=RUST, lw=1.6)
    ax.plot([3.1, 3.1], [2.4, 3.05], color=RUST, lw=1.6)
    ax.plot([1.6, 2.85], [3.3, 3.3], color=RUST, lw=1.6)
    ax.plot([3.35, 7.6, 7.6], [3.3, 3.3, 1.8], color=RUST, lw=1.6)
    ax.annotate(
        "", (6.75, 1.8), (7.62, 1.8), arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 1.6}
    )
    ax.annotate(
        "", (0.25, 1.8), (0.98, 1.8), arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.6}
    )
    ax.add_patch(plt.Circle((3.1, 3.3), 0.25, fc="white", ec=RUST, lw=1.6))
    ax.text(3.1, 3.29, "+", ha="center", va="center", fontsize=15, color=RUST)
    tape = [
        ax.add_patch(plt.Rectangle((0.3 + 0.5 * k, 0), 0.44, 0.44, fc="white", ec=GREY, lw=0.8))
        for k in range(15)
    ]
    ax.set(xlim=(0, 8), ylim=(-0.3, 3.9), aspect="equal")
    ax.set_axis_off()
    v = 1 - 2 * np.array(s[:15])
    corr = [int(v @ np.roll(v, k)) for k in range(-7, 8)]
    bx.axhline(0, color=GREY, lw=0.8)
    bx.plot(range(-7, 8), corr, color=GREY, lw=1)
    bx.plot(range(-7, 8), corr, "o", color=BLUE, ms=6)
    bx.set(
        xticks=[-7, 0, 7], yticks=[-1, 15], xlabel="зсув", title="автокореляція", ylim=(-3, 16.5)
    )
    bx.spines[["left", "bottom"]].set_color(GREY)

    def update(k):
        for i in range(4):
            b = s[k + i]
            cells[i].set_facecolor(BLUE if b else "white")
            texts[i].set_text(str(b))
            texts[i].set_color("white" if b else INK)
        for j, t in enumerate(tape):
            t.set_facecolor((BLUE if s[j] else "white") if j <= k else "none")
            t.set_edgecolor(INK if j == k else GREY)
        return (*cells, *texts, *tape)

    return FuncAnimation(fig, update, frames=15, interval=200)


@figure(
    f"{NODE}-eisenstein",
    node=NODE,
    caption="Чому a + b√−3 з цілими a, b — ще не всі цілі числа поля. Сині точки — кільце ℤ[√−3], прямокутна ґратка. Руді — числа з половинками на зразок ω = (1 + √−3)/2. Воно теж ціле: ω² − ω + 1 = 0. Разом вони утворюють трикутну ґратку — кільце цілих Ейзенштейна, удвічі густіше. Дві виділені комірки мають площі √3 і √3/2.",
)
def eisenstein(rng):
    fig, ax = plt.subplots(figsize=(6.6, 5.2), layout="constrained")
    q = math.sqrt(3)
    for a2 in range(-7, 8):
        for b2 in range(-4, 5):
            if (a2 - b2) % 2:
                continue
            col = BLUE if a2 % 2 == 0 else RUST
            ax.plot([a2 / 2], [b2 * q / 2], "o", color=col, ms=9, zorder=4)
    ax.fill([-2, -1, -1, -2], [-q, -q, 0, 0], color=BLUE, alpha=0.18, lw=0)
    ax.fill([0, 1, 1.5, 0.5], [0, 0, q / 2, q / 2], color=RUST, alpha=0.22, lw=0)
    c = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(c), np.sin(c), color=GREY, lw=1)
    for k in range(6):
        ax.plot([0, math.cos(k * np.pi / 3)], [0, math.sin(k * np.pi / 3)], color=GREY, lw=1)
    ax.text(0.58, q / 2 + 0.14, r"$\omega$", fontsize=16, color=RUST)
    ax.text(0.08, q + 0.14, r"$\sqrt{-3}$", fontsize=14, color=BLUE)
    ax.set(xlim=(-2.7, 2.7), ylim=(-2.1, 2.15), aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-fibonacci",
    node=NODE,
    kind="webp",
    fps=12,
    caption="До задачі 5: ланцюжок Фібоначчі. Кожне число a + bφ — точка площини: по горизонталі саме число, по вертикалі спряжене a + bφ′. Виходить звичайна ґратка. Відбираємо точки зі смуги й проєктуємо на пряму: проміжки лише двох довжин, L і S, у порядку, що ніколи не повторюється. Смуга рухається — окремі сусіди LS міняються місцями, а порядок лишається того самого типу.",
)
def fibonacci(rng):
    fig, ax = plt.subplots(figsize=(8.8, 4.6), layout="constrained")
    m = 20
    a, b = (g.ravel() for g in np.meshgrid(np.arange(-m, m + 1), np.arange(-m, m + 1)))
    x, y = a + b * A.PHI, a + b * (1 - A.PHI)
    keep = (np.abs(x) < 10.5) & (y > -1.75) & (y < 2.4)
    ax.scatter(x[keep], y[keep], s=22, color=GREY, zorder=2)
    band = ax.axhspan(0, 1, color=GOLD, alpha=0.25, lw=0)
    pts = ax.scatter([], [], s=44, color=BLUE, zorder=4)
    drops = ax.vlines([], [], [], color=BLUE, lw=0.7, alpha=0.6)
    base = -2.6
    bars = [ax.plot([], [], lw=9, solid_capstyle="butt")[0] for _ in range(24)]
    ax.set(xlim=(-10, 10), ylim=(-3.0, 2.4))
    ax.set_axis_off()
    n = 96

    def update(k):
        s = 0.5 * math.sin(2 * math.pi * k / n) + 0.013
        p = A.fibonacci_points(-12, 12, s)
        band.set_y(s)
        pts.set_offsets(p[:, 2:])
        drops.set_segments([[(u, v), (u, base)] for u, v in p[:, 2:]])
        for i, bar in enumerate(bars):
            if i + 1 < len(p):
                u, v = p[i, 2], p[i + 1, 2]
                bar.set_data([u + 0.05, v - 0.05], [base, base])
                bar.set_color(RUST if v - u > 2 else GREEN)
            else:
                bar.set_data([], [])
        return (band, pts, drops, *bars)

    return FuncAnimation(fig, update, frames=n, interval=83)


def _rhombs(z: np.ndarray) -> tuple[list, list]:
    """Ромби на одиничних ребрах: товсті (72°) і тонкі (36°)."""
    e = A.unit_edges(z)
    nb: dict[int, list[int]] = {}
    for i, j in e:
        nb.setdefault(int(i), []).append(int(j))
        nb.setdefault(int(j), []).append(int(i))
    key = {(round(p.real, 5) + 0.0, round(p.imag, 5) + 0.0): i for i, p in enumerate(z)}
    thick, thin, seen = [], [], set()
    for i, js in nb.items():
        for u in range(len(js)):
            for v in range(u):
                p, q = z[js[u]] - z[i], z[js[v]] - z[i]
                c = (p * q.conjugate()).real
                if not (
                    abs(c - math.cos(2 * math.pi / 5)) < 1e-6
                    or abs(c - math.cos(math.pi / 5)) < 1e-6
                ):
                    continue
                w = z[i] + p + q
                k = key.get((round(w.real, 5) + 0.0, round(w.imag, 5) + 0.0))
                if k is None:
                    continue
                s = frozenset((i, js[u], js[v], k))
                if s in seen:
                    continue
                seen.add(s)
                poly = [(t.real, t.imag) for t in (z[i], z[js[u]], w, z[js[v]])]
                (thick if c < 0.5 else thin).append(poly)
    return thick, thin


@figure(
    f"{NODE}-penrose",
    node=NODE,
    kind="webp",
    fps=6,
    caption="До задачі 4: мозаїка Пенроуза. Вершини — цілі числа поля ℚ(ε₅), тобто проєкція чотиривимірної ґратки на площину; відібрано ті, чиє спряжене потрапило у вікно-п'ятикутник. П'ятикратна симетрія, заборонена для кристалів, тут законна: у чотирьох вимірах такий поворот має цілочислову матрицю. Вікно повільно рухається — і ромби подекуди перекидаються, хоча кожен кадр лишається мозаїкою Пенроуза.",
)
def penrose(rng):
    fig = plt.figure(figsize=(6.2, 6.2))
    ax = fig.add_axes((0, 0, 1, 1))
    big = PolyCollection([], facecolor=BLUE, edgecolor="white", lw=1.0)
    small = PolyCollection([], facecolor=GOLD, edgecolor="white", lw=1.0)
    ax.add_collection(big)
    ax.add_collection(small)
    ax.set(xlim=(-4.6, 4.6), ylim=(-4.6, 4.6), aspect="equal")
    ax.set_axis_off()
    n = 48

    def update(k):
        shift = 0.021 + 0.013j + 0.16 * np.exp(2j * np.pi * k / n)
        z, _ = A.penrose_vertices(7.2, shift)
        thick, thin = _rhombs(z)
        big.set_verts(thick)
        small.set_verts(thin)
        return big, small

    return FuncAnimation(fig, update, frames=n, interval=166)
