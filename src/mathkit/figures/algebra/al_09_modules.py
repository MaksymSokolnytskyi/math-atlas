"""Гл. 9 §3 Вінберга (с. 395–403) — оператор як модуль: графи операторів над ℤ₂, форма Сміта для tI − A,
примарний та інваріантний розклади, циклічний підмодуль (Крилов), розчеплення системи рівнянь."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import pid_modules as M
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.09.03"
GREY = "#bbbbbb"


def _tex(f) -> str:
    """Многочлен у TeX."""
    out = ""
    for k in range(len(f) - 1, -1, -1):
        c = f[k]
        if not c:
            continue
        mon = "" if k == 0 else "t" if k == 1 else f"t^{k}"
        mag = "" if abs(c) == 1 and k else str(abs(c))
        out += ("-" if c < 0 else "+" if out else "") + mag + mon
    return out or "0"


def _graph(ax, f: list[int], cx: float, cy: float, scale: float):
    """Функціональний граф: цикли — кола, дерева — назовні."""
    n = len(f)
    alive = set(range(n))
    while (im := {f[x] for x in alive}) != alive:
        alive = im
    kids = {x: [y for y in range(n) if f[y] == x and y not in alive] for x in range(n)}

    def size(x):
        return max(1, sum(size(y) for y in kids[x]))

    def arrow(p, q, bend=0.0):
        ax.annotate(
            "",
            q,
            p,
            arrowprops={
                "arrowstyle": "-|>",
                "color": GREY,
                "lw": 0.9,
                "shrinkA": 3,
                "shrinkB": 3,
                "mutation_scale": 7,
                "connectionstyle": f"arc3,rad={bend}",
            },
            zorder=1,
        )

    def grow(x, p, a0, a1, r):
        tot = sum(size(y) for y in kids[x]) or 1
        a = a0
        for y in kids[x]:
            w = (a1 - a0) * size(y) / tot
            th = a + w / 2
            q = (p[0] + r * math.cos(th), p[1] + r * math.sin(th))
            arrow(q, p)
            ax.plot(*q, "o", color=GREEN, ms=5, zorder=2)
            grow(y, q, th - w / 2, th + w / 2, r * 0.8)
            a += w

    cycles, left = [], set(alive)
    while left:
        x = min(left)
        c = [x]
        left.discard(x)
        while f[c[-1]] != x:
            c.append(f[c[-1]])
            left.discard(c[-1])
        cycles.append(c)
    cycles.sort(key=len, reverse=True)
    trees = any(kids[x] for x in alive)
    if len(cycles) == 1:
        spots = [(-0.45, 0.0)]
    elif len(cycles) == 16:
        spots = [(-0.75 + 0.5 * (k % 4), -0.75 + 0.5 * (k // 4)) for k in range(16)]
    elif len(cycles[0]) == 15:
        spots = [(0, 0), (0, 0)]
    elif trees:
        spots = [(-0.05, 0.42), (-0.2, -0.66)]
    else:
        spots = [
            (
                0.58 * math.cos(math.pi / 2 + 2 * math.pi * k / (len(cycles) - 1)),
                0.58 * math.sin(math.pi / 2 + 2 * math.pi * k / (len(cycles) - 1)),
            )
            for k in range(len(cycles) - 1)
        ] + [(0, 0)]
    for c, (sx, sy) in zip(cycles, spots, strict=True):
        ox, oy = cx + scale * sx, cy + scale * sy
        r = 0 if len(c) == 1 else scale * (0.88 if len(c) == 15 else 0.33 if len(c) >= 5 else 0.24)
        pos = [
            (
                ox + r * math.cos(2 * math.pi * k / len(c)),
                oy + r * math.sin(2 * math.pi * k / len(c)),
            )
            for k in range(len(c))
        ]
        for k, x in enumerate(c):
            if len(c) > 1:
                arrow(pos[k], pos[(k + 1) % len(c)], 0.15)
            ax.plot(*pos[k], "o", color=RUST if x == 0 else BLUE, ms=7 if x == 0 else 5.5, zorder=3)
            th = 2 * math.pi * k / len(c)
            span = math.pi if len(c) == 1 else 0.7
            grow(x, pos[k], th - span, th + span, scale * (0.42 if len(c) == 1 else 0.28))


@figure(
    f"{NODE}-f2-graphs",
    node=NODE,
    caption="Оператор множення на t у модулі ℤ₂[t]/(h) як динамічна система на 16 векторах: стрілка веде з x у tx, рудий — нуль. Незвідний h дає самі цикли; для h = t⁴ + t + 1 усі 15 ненульових векторів — один цикл. Степінь t дає дерево, що стікає в нуль (нільпотентна клітина). Змішаний h — цикли з деревами: пряма сума двох поведінок.",
)
def f2_graphs(rng):
    hs = [
        ([1, 1, 0, 0, 1], "t^4+t+1"),
        ([1, 1, 1, 1, 1], "t^4+t^3+t^2+t+1"),
        ([1, 0, 1, 0, 1], "(t^2+t+1)^2"),
        ([0, 0, 0, 0, 1], "t^4"),
        ([0, 0, 1, 1, 1], "t^2(t^2+t+1)"),
        (None, "(t+1),(t+1),(t+1),(t+1)"),
    ]
    fig, axs = plt.subplots(2, 3, figsize=(9.6, 6.6), layout="constrained")
    for ax, (h, name) in zip(axs.ravel(), hs, strict=True):
        a = np.eye(4, dtype=int) if h is None else M.companion(h, 2)
        _graph(ax, M.state_map(a), 0, 0, 1.0)
        ax.set(xlim=(-1.15, 1.15), ylim=(-1.12, 1.12), aspect="equal")
        ax.set_title(f"${name}$", fontsize=12)
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-smith-steps",
    node=NODE,
    caption="Форма Сміта матриці tI − A для A з задачі 1. На кожному кроці елемент найменшого степеня йде в кут, його рядок і стовпець очищаються діленням з остачею. Кінець: 1, t − 2, (t − 2)(t − 3) = t² − 5t + 6. Це повний паспорт оператора: V ≅ K[t]/(t − 2) ⊕ K[t]/((t − 2)(t − 3)).",
)
def smith_steps(rng):
    steps: list = []
    M.smith_poly(M.characteristic_matrix([[3, 1, -1], [1, 3, -1], [1, 1, 1]]), None, steps)
    fig, axs = plt.subplots(2, 3, figsize=(8.4, 6.0), layout="constrained")
    for k, (ax, m) in enumerate(zip(axs.ravel(), steps, strict=True)):
        for i in range(3):
            for j in range(3):
                f = m[i][j]
                done = (
                    i == j
                    and not any(m[i][q] for q in range(3) if q != i)
                    and not any(m[q][i] for q in range(3) if q != i)
                )
                ax.add_patch(
                    plt.Rectangle(
                        (j, -i - 1),
                        1,
                        1,
                        fc=GOLD if done else BLUE if f else "none",
                        alpha=0.35 if done else 0.1 if f else 0,
                        ec="none",
                    )
                )
                ax.text(
                    j + 0.5,
                    -i - 0.5,
                    f"${_tex([int(c) for c in f])}$",
                    ha="center",
                    va="center",
                    fontsize=12,
                    color=INK if f else GREY,
                )
        ax.set(xlim=(0, 3), ylim=(-3, 0), aspect="equal", title="$tI-A$" if k == 0 else f"крок {k}")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-two-decompositions",
    node=NODE,
    caption="Два розклади одного модуля. Стовпець — простий множник p, клітинки — його степінь. Рядки, вирівняні вниз за розміром, — інваріантні множники: uᵢ — добуток рядка, і кожен ділить наступний. Кожен відрізок клітинок одного кольору — примарний доданок K[t]/(pᵏ), тобто жорданова клітина порядку k. Останній рядок — мінімальний многочлен, усі клітинки разом — характеристичний.",
)
def two_decompositions(rng):
    primes = [("t-1", BLUE, [1, 2, 3]), ("t-2", RUST, [0, 2, 2]), ("t-3", GREEN, [0, 0, 1])]
    fig, ax = plt.subplots(figsize=(8.6, 3.3), layout="constrained")
    names = ["t-1", "(t-1)^2(t-2)^2", "(t-1)^3(t-2)^2(t-3)"]
    x0 = 0.0
    for name, col, ks in primes:
        for i, k in enumerate(ks):
            for c in range(k):
                ax.add_patch(
                    plt.Rectangle(
                        (x0 + c + 0.05, -i - 0.85), 0.9, 0.7, fc=col, alpha=0.55, ec="none"
                    )
                )
        ax.text(x0 + max(ks) / 2, 0.25, f"$p={name}$", ha="center", color=col, fontsize=13)
        x0 += max(ks) + 0.8
    for i, n in enumerate(names):
        ax.text(x0 + 0.1, -i - 0.5, f"$u_{i + 1}={n}$", va="center", fontsize=13, color=INK)
    ax.set(xlim=(-0.2, x0 + 4.2), ylim=(-3.1, 0.7), aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-krylov",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Циклічний підмодуль, породжений вектором b: лінійна оболонка b, Ab, A²b (синій, рудий, зелений). Початковий вектор b рухається. Поки паралелепіпед має об'єм, b породжує весь простір — модуль циклічний, система керована. Коли b потрапляє в інваріантну площину (сіра), уся його орбіта лишається в ній, і паралелепіпед сплющується.",
)
def krylov(rng):
    a = np.array([[0.55, -0.75, 0.0], [0.75, 0.55, 0.0], [0, 0, 0.35]])
    fig = plt.figure(figsize=(6.4, 5.2))
    ax = fig.add_axes((-0.3, -0.33, 1.5, 1.5), projection="3d", computed_zorder=False)
    g = 1.15
    ax.add_collection3d(
        Poly3DCollection(
            [[(-g, -g, 0), (g, -g, 0), (g, g, 0), (-g, g, 0)]], facecolor=GREY, alpha=0.25, zorder=0
        )
    )
    ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-0.9, 1.1))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 0.9), zoom=0.86)
    ax.view_init(elev=20, azim=-50)
    txt = fig.text(0.5, 0.94, "", ha="center", fontsize=13, color=INK)
    keep = []
    n = 100

    def update(k, _t):
        while keep:
            keep.pop().remove()
        h = 0.95 * math.cos(2 * math.pi * k / n) ** 2
        b = np.array([0.7, -0.35, 0.8 * h])
        w = M.krylov(a, b)
        vol = abs(np.linalg.det(w))
        o = np.zeros(3)
        x, y, z = w.T
        faces = []
        for p, q, s in ((x, y, z), (y, z, x), (x, z, y)):
            faces += [[o, p, p + q, q], [s, s + p, s + p + q, s + q]]
        poly = Poly3DCollection(faces, facecolor=GOLD, alpha=0.22, edgecolor=GOLD, lw=0.8, zorder=2)
        ax.add_collection3d(poly)
        keep.append(poly)
        for v, col in zip(w.T, (BLUE, RUST, GREEN), strict=True):
            keep.append(ax.quiver(0, 0, 0, *v, color=col, lw=2.6, arrow_length_ratio=0.1, zorder=5))
        txt.set_text(f"об'єм {vol:.2f}".replace(".", ","))

    return spin(fig, frames=n, sweep=80, rock=True, update=update)


@figure(
    f"{NODE}-task-decouple",
    node=NODE,
    caption="До задачі 2. Зв'язана система x'' + 3x − 2y = 0, y'' − x + 2y = 0. Рух кожної змінної здається заплутаним, але форма Сміта каже: система рівносильна одному рівнянню (D² + 1)(D² + 4)z = 0. Тому обидва графіки — суми тих самих двох коливань, із частотами 1 (синє) і 2 (руде).",
)
def task_decouple(rng):
    t = np.linspace(0, 14, 600)
    slow, fast = 0.7 * np.cos(t), 0.6 * np.sin(2 * t + 0.5)
    fig, axs = plt.subplots(2, 1, figsize=(9.2, 4.4), sharex=True, layout="constrained")
    for ax, s, f, name in zip(axs, (slow, slow), (fast, -fast / 2), ("$x$", "$y$"), strict=True):
        ax.plot(t, s, color=BLUE, lw=1.1, alpha=0.7)
        ax.plot(t, f, color=RUST, lw=1.1, alpha=0.7)
        ax.plot(t, s + f, color=INK, lw=2.2)
        ax.axhline(0, color=GREY, lw=0.7)
        ax.set_ylabel(name, rotation=0, fontsize=14)
        ax.set(ylim=(-1.45, 1.45))
        ax.spines[["left", "bottom"]].set_color(GREY)
        ax.tick_params(colors=INK, length=3)
    axs[1].set_xlabel("час")
    return fig
