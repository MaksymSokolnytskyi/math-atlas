"""Гл. 10 §5 Вінберга (с. 461–465) — прості групи: композиційний ряд як стискання графа Келі,
розміри класів, прийом «спряжи й поділи», простота SO₃; тасування M₁₂, код Геммінга, вентилі, луна."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

from mathkit.core import simple_groups as G
from mathkit.core.group_actions import axis_rotation, conjugacy_classes, fullerene
from mathkit.core.groups import identity, inv, mul, symmetric_group
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.10.05"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


def _space(fig, rect, zoom=1.0, box=1.0):
    ax = fig.add_axes(rect, projection="3d", computed_zorder=False)
    ax.set(xlim=(-box, box), ylim=(-box, box), zlim=(-box, box))
    ax.set_box_aspect((1, 1, 1), zoom=zoom)
    ax.set_axis_off()
    ax.patch.set_alpha(0)
    return ax


def _eye(el, az):
    e, a = math.radians(el), math.radians(az)
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def _ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def _ball(ax):
    u, v = np.meshgrid(np.linspace(0, TAU, 49), np.linspace(0, np.pi, 25))
    ax.plot_surface(
        np.cos(u) * np.sin(v),
        np.sin(u) * np.sin(v),
        np.cos(v),
        color="#dde5ea",
        alpha=0.35,
        lw=0,
        shade=False,
        zorder=0,
    )


@figure(
    f"{NODE}-collapse",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Ліворуч 24 елементи групи S₄; ребра — множення на сусідні транспозиції. Група складена: спершу склеюються четвірки одного кольору (суміжні класи групи Клейна) і лишається шестикутник S₃, потім він стискається до двох точок, потім до однієї. Щоразу ребра йдуть у ребра. Праворуч 60 елементів A₅, вони ж вершини молекули C₆₀. Її так не склеїти: група проста.",
)
def collapse(rng):
    group = symmetric_group(4)
    index = {g: k for k, g in enumerate(group)}
    klein = [g for g in G.alternating(4) if mul(g, g) == identity(4)]
    swaps = [(1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2)]
    basis = np.array([[1, -1, 0, 0], [1, 1, -2, 0], [1, 1, 1, -3]], float)
    basis /= np.linalg.norm(basis, axis=1)[:, None]
    solid = (np.array(group) - 1.5) @ basis.T
    solid /= np.linalg.norm(solid[0])
    # шестикутник S₃: обхід, що чергує дві транспозиції
    place, g = np.zeros(24, int), identity(4)
    for k in range(6):
        for h in klein:
            place[index[mul(h, g)]] = k
        g = mul(swaps[k % 2], g)
    a = TAU * place / 6
    hexagon = np.stack([np.cos(a), np.sin(a), 0 * a], 1) * 0.9
    pair = np.stack([np.where(place % 2, 0.7, -0.7), 0 * a, 0 * a], 1)
    stages = [solid, hexagon, pair, 0 * pair]
    edges = [
        (k, index[mul(s, g)], j == 1)
        for g, k in index.items()
        for j, s in enumerate(swaps)
        if k < index[mul(s, g)]
    ]
    colours = np.array([BLUE, RUST, GREEN, PURPLE, GOLD, "#7d8790"])[place]
    cage, bonds = fullerene()
    cage = cage / np.linalg.norm(cage[0])

    fig = plt.figure(figsize=(8.2, 4.2))
    left, right = (
        _space(fig, (-0.02, -0.02, 0.52, 1.04), 1.25),
        _space(fig, (0.49, -0.02, 0.52, 1.04), 1.3),
    )
    arts = []

    def net(ax, pts, pairs, cols, eye, size):
        near = pts @ eye
        for i, j, c in pairs:
            deep = (near[i] + near[j]) / 2
            arts.extend(
                ax.plot(
                    *pts[[i, j]].T,
                    color=c,
                    lw=1.7,
                    alpha=0.95 if deep > -0.05 else 0.35,
                    zorder=2 if deep > 0 else 1,
                )
            )
        front = near > -0.05
        for mask, z, al in ((~front, 1, 0.45), (front, 4, 1)):
            if mask.any():
                c = cols[mask] if isinstance(cols, np.ndarray) else cols
                arts.append(
                    ax.scatter(
                        *pts[mask].T,
                        s=size,
                        c=c,
                        edgecolor=INK,
                        lw=0.6,
                        alpha=al,
                        zorder=z,
                        depthshade=False,
                    )
                )

    def draw(k):
        for art in arts:
            art.remove()
        arts.clear()
        t = k / 60 * 3.9
        s = min(int(t), 3)
        w = _ease((t - s - 0.45) / 0.55) if s < 3 else 0
        pts = (1 - w) * stages[s] + w * stages[min(s + 1, 3)]
        az = 30 + 6 * k
        el = 24 + 40 * float(_ease((t - 0.45) / 0.55))
        left.view_init(el, az)
        right.view_init(20, -az)
        net(left, pts, [(i, j, BLUE if c else INK) for i, j, c in edges], colours, _eye(el, az), 60)
        net(right, cage, [(i, j, INK) for i, j in bonds], GOLD, _eye(20, -az), 30)
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-classes",
    node=NODE,
    caption="Нормальна підгрупа складається з цілих класів спряженості, і серед них є клас одиниці. Риски — усі суми розмірів класів разом з одиницею, кружечки — дільники порядку групи. Порядком нормальної підгрупи може бути лише дільник, що збігся з рискою (заповнений). У A₄ всередині є збіг: 1+3=4, група Клейна. В A₅, A₆ і групі порядку 168 збіглися тільки краї.",
)
def classes(rng):
    groups = [
        ("$A_4$", G.alternating(4)),
        ("$A_5$", G.alternating(5)),
        ("$GL_3(2)$", G.fano_group()),
        ("$A_6$", G.alternating(6)),
    ]
    fig, ax = plt.subplots(figsize=(8.6, 3.9), layout="constrained")
    for row, (name, group) in enumerate(groups):
        n, y = len(group), -row
        sizes = sorted(len(c) for c in conjugacy_classes(group))
        sums = {1}
        for s in sizes[1:]:
            sums |= {s + r for r in sums}
        ax.plot([1 / n, 1], [y, y], color=GREY, lw=0.8, zorder=0)
        ax.vlines(np.array(sorted(sums)) / n, y - 0.17, y + 0.17, color=BLUE, lw=1.1, zorder=1)
        ok = G.union_orders(sizes)
        for d in (d for d in range(1, n + 1) if n % d == 0):
            hit = d in ok
            ax.plot(
                d / n,
                y,
                "o",
                ms=9 if hit else 7,
                mfc=RUST if hit else PAPER,
                mec=RUST,
                mew=1.4,
                zorder=3,
            )
            if hit:
                ax.text(d / n, y + 0.27, str(d), ha="center", va="bottom", fontsize=10, color=RUST)
        ax.text(1.32, y, name, va="center", fontsize=14)
        ax.text(
            0.75 / n,
            y,
            "+".join(map(str, sizes)),
            va="center",
            ha="right",
            fontsize=9.5,
            color="#666666",
        )
    ax.set(xscale="log", xlim=(0.00025, 3), ylim=(-3.5, 0.65))
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-trick",
    node=NODE,
    caption="Три випадки доведення (рядки). Ліворуч підстановка σ, посередині її спряжена gσg⁻¹: майже всі стрілки ті самі, нові — іржаві. Праворуч «частка» gσg⁻¹σ⁻¹: усе спільне скоротилося, лишився потрійний цикл або пара транспозицій. Обидві підстановки ліворуч лежать у нормальній підгрупі, отже, і праворуч теж.",
)
def trick(rng):
    cases = [
        ((1, 2, 3, 4, 5, 6, 0), (1, 2, 0, 3, 4, 5, 6)),
        ((1, 2, 0, 4, 5, 3), (3, 4, 2, 0, 1, 5)),
        ((1, 0, 3, 2, 5, 4, 7, 6), (1, 2, 0, 3, 4, 5, 6, 7)),
    ]
    fig, axes = plt.subplots(3, 3, figsize=(7.4, 7.4), layout="constrained")

    def arrows(ax, p, colour):
        n = len(p)
        a = np.pi / 2 - TAU * np.arange(n) / n
        pts = np.stack([np.cos(a), np.sin(a)], 1)
        for i, j in enumerate(p):
            if i == j:
                continue
            ax.add_patch(
                FancyArrowPatch(
                    pts[i], pts[j], arrowstyle="-|>", mutation_scale=13, shrinkA=7, shrinkB=7, lw=1.9,
                    color=colour(i, j), connectionstyle="arc3,rad=0.22", zorder=2,
                )
            )  # fmt: skip
        still = np.array([i == j for i, j in enumerate(p)])
        ax.scatter(
            *pts.T, s=np.where(still, 50, 120), c=[GREY if s else INK for s in still], zorder=3
        )
        ax.set(xlim=(-1.35, 1.35), ylim=(-1.3, 1.3), aspect="equal")
        ax.set_axis_off()

    for row, (s, g) in zip(axes, cases, strict=True):
        t = G.conjugate(g, s)
        arrows(row[0], s, lambda i, j: BLUE)
        arrows(row[1], t, lambda i, j, s=s: BLUE if s[i] == j else RUST)
        arrows(row[2], mul(t, inv(s)), lambda i, j: GREEN)
    for ax, name in zip(
        axes[0],
        (r"$\sigma$", r"$g\sigma g^{-1}$", r"$g\sigma g^{-1}\cdot\sigma^{-1}$"),
        strict=True,
    ):
        ax.set_title(name, fontsize=15)
    return fig


def _arc(a, b, n=40, r=1.0):
    w = math.acos(np.clip(a @ b, -1, 1))
    t = np.linspace(0, 1, n)[:, None]
    if w < 1e-6:
        return np.repeat(a[None], n, 0) * r
    return (np.sin((1 - t) * w) * a + np.sin(t * w) * b) / math.sin(w) * r


@figure(
    f"{NODE}-tilt",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому SO₃ проста. Нехай нормальна підгрупа містить поворот s на кут α = 100° навколо вертикальної осі. Беремо вісь m (синя) і її образ sm (іржава); тоді в підгрупі лежить і поворот на 2γ, де γ — кут між ними. Опускаємо m від полюса до екватора: γ неперервно росте від 0 до α. Отже, в підгрупі є повороти на всі кути від 0 до 2α, а їхні степені — вже всі повороти взагалі.",
)
def tilt(rng):
    alpha = math.radians(100)
    fig = plt.figure(figsize=(8.4, 4.4))
    ax = _space(fig, (-0.08, -0.12, 0.66, 1.24), 1.15)
    _ball(ax)
    side = fig.add_axes((0.62, 0.17, 0.34, 0.68))
    th = np.linspace(0, np.pi / 2, 120)
    side.plot(
        np.degrees(th),
        [math.degrees(4 * math.asin(math.sin(alpha / 2) * math.sin(x))) for x in th],
        color=PURPLE,
        lw=2.4,
    )
    side.set(xlim=(0, 92), ylim=(0, 210), xticks=(0, 45, 90), yticks=(0, 100, 200))
    side.set_xlabel(r"$\theta$, °")
    side.set_ylabel(r"$2\gamma$, °")
    (dot,) = side.plot([], [], "o", color=RUST, ms=9, zorder=5)
    pole = np.array([0, 0, 1.0])
    ax.plot([0, 0], [0, 0], [-1.35, 1.45], color=INK, lw=1.3, zorder=1)
    ring = np.stack([np.cos(th * 4), np.sin(th * 4), 0 * th])
    ax.plot(*ring, color=GREY, lw=1.1, zorder=1)
    ax.view_init(24, 78)
    arts = []

    def draw(k):
        for art in arts:
            art.remove()
        arts.clear()
        theta = (
            np.pi / 2 * float(_ease(k / 36)) if k <= 42 else np.pi / 2 * float(_ease((60 - k) / 17))
        )
        m, sm, _ = G.tilt(alpha, theta)
        for v, c in ((m, BLUE), (sm, RUST)):
            arts.extend(ax.plot(*np.stack([0 * v, 1.32 * v]).T, color=c, lw=2.6, zorder=4))
            arts.extend(ax.plot(*_arc(pole, v).T, color=c, lw=1.5, ls="--", zorder=3))
            arts.append(ax.scatter(*v, s=38, color=c, zorder=5, depthshade=False))
        arts.extend(ax.plot(*_arc(m, sm).T, color=PURPLE, lw=3.6, zorder=5))
        dot.set_data(
            [math.degrees(theta)],
            [math.degrees(4 * math.asin(math.sin(alpha / 2) * math.sin(theta)))],
        )
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-shuffles",
    node=NODE,
    caption="Ліворуч два прості рухи зі стосом із 12 карт: тасування Монжа і перевертання. Праворуч — скільки карт лишається на місці після випадкового елемента групи, яку вони породжують (іржаві), і після справді випадкового розкладу (сині). У групі лише 95 040 розкладів із 479 001 600. П'ять карт на місці — і вже всі дванадцять на місці.",
)
def shuffles(rng):
    fig, axes = plt.subplots(
        1, 3, figsize=(9.0, 4.0), layout="constrained", width_ratios=(1, 1, 1.9)
    )
    t = np.linspace(0, 1, 40)
    for ax, p in zip(axes, (G.monge(), G.flip()), strict=False):
        for i, j in enumerate(p):
            c = plt.get_cmap("cividis")(i / 11)
            ax.plot(t, -(i + (j - i) * _ease(t)), color=c, lw=2.6, solid_capstyle="round")
            for x, y in ((0, i), (1, j)):
                ax.add_patch(
                    Rectangle((x - 0.07, -y - 0.36), 0.14, 0.72, fc=c, ec=INK, lw=0.7, zorder=3)
                )
        ax.set(xlim=(-0.12, 1.12), ylim=(-11.6, 0.6))
        ax.set_axis_off()
    ax = axes[2]
    m = np.bincount(G.fixed_points(G.close([G.flip(), G.monge()])), minlength=13)
    gap = [round(math.factorial(k) / math.e) if k else 1 for k in range(13)]
    s = np.array([math.comb(12, k) * gap[12 - k] for k in range(13)])
    x = np.arange(13)
    ax.bar(x - 0.2, s / s.sum(), 0.38, color=BLUE)
    ax.bar(x + 0.2, m / m.sum(), 0.38, color=RUST)
    ax.set(
        yscale="log",
        ylim=(1e-7, 1),
        xticks=x,
        xlabel="карт на своєму місці",
        ylabel="частка розкладів",
    )
    return fig


@figure(
    f"{NODE}-gates",
    node=NODE,
    kind="webp",
    fps=10,
    caption="Куди можна перевести стан кубіта (верхній полюс) двома фіксованими поворотами H і T. Колір — скільки разів використано T, від 0 до 8. Спершу досяжні шість точок, далі їх щокроку вдвічі більше. Кути між ними як завгодно малі, і врешті точки заповнюють сферу щільно: двох вентилів досить на всі.",
)
def gates(rng):
    levels = G.gate_words(8)
    seen, clouds = set(), []
    for lev in levels:
        pts = []
        for r in lev:
            v = r[:, 2]
            if (key := tuple(np.round(v, 5) + 0.0)) not in seen:
                seen.add(key)
                pts.append(v)
        clouds.append(np.array(pts).reshape(-1, 3))
    fig = plt.figure(figsize=(5.6, 5.4))
    ax = _space(fig, (-0.2, -0.2, 1.4, 1.4), 1.02)
    _ball(ax)
    cmap = plt.get_cmap("cividis")
    arts = []

    def draw(k):
        for art in arts:
            art.remove()
        arts.clear()
        az = 6 * k
        ax.view_init(22, az)
        eye, level = _eye(22, az), min(k // 5, 8)
        for j in range(level + 1):
            p = clouds[j]
            for mask, al, z in ((p @ eye <= 0, 0.12, 1), (p @ eye > 0, 1, 4)):
                if mask.any():
                    arts.append(
                        ax.scatter(
                            *p[mask].T,
                            s=130 * 0.66**j + 3,
                            color=cmap(j / 8),
                            alpha=al,
                            lw=0,
                            zorder=z + (8 - j) / 10,
                            depthshade=False,
                        )
                    )
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-fano",
    node=NODE,
    caption="Площина Фано: сім точок, сім прямих (одну намальовано колом), на кожній прямій три точки. Праворуч шістнадцять слів коду Геммінга, рядок — слово. Сім слів з трьома одиницями — це сім прямих, того самого кольору. Перестановок семи точок, що зберігають прямі, рівно 168, і вони утворюють просту групу.",
)
def fano(rng):
    at = {
        1: (0, 1.0),
        2: (-0.866, -0.5),
        4: (0.866, -0.5),
        3: (-0.433, 0.25),
        5: (0.433, 0.25),
        6: (0, -0.5),
        7: (0, 0),
    }
    hues = [BLUE, RUST, GREEN, PURPLE, GOLD, "#7d8790", "#3a8f8a"]
    fig, (ax, table) = plt.subplots(
        1, 2, figsize=(8.2, 4.3), layout="constrained", width_ratios=(1.25, 1)
    )
    colour = {}
    for line, c in zip(G.fano_lines(), hues, strict=True):
        colour[frozenset(line)] = c
        p = np.array([at[k] for k in line])
        d = np.linalg.norm(p[:, None] - p[None], axis=2)
        i, j = np.unravel_index(d.argmax(), d.shape)
        if abs(np.cross(np.append(p[1] - p[0], 0), np.append(p[2] - p[0], 0))[2]) > 1e-3:
            ax.add_patch(Circle((0, 0), 0.5, fill=False, ec=c, lw=3.2))
        else:
            ax.plot(*p[[i, j]].T, color=c, lw=3.2, zorder=1)
    for k, (x, y) in at.items():
        ax.scatter(x, y, s=430, color=PAPER, edgecolor=INK, lw=1.6, zorder=3)
        ax.text(x, y - 0.012, str(k), ha="center", va="center", fontsize=13, zorder=4)
    ax.set(xlim=(-1.05, 1.05), ylim=(-0.72, 1.2), aspect="equal")
    ax.set_axis_off()
    words = sorted(G.hamming_code(), key=lambda w: (sum(w), tuple(-b for b in w)))
    for row, w in enumerate(words):
        ones = frozenset(k for k, b in enumerate(w, 1) if b)
        c = colour.get(ones, INK if sum(w) != 4 else GREY)
        y = -row - 0.5 * sum(sum(w) > t for t in (0, 3, 4))
        for k, b in enumerate(w):
            table.add_patch(Rectangle((k, y), 0.88, 0.88, fc=c if b else "#eef1f4", ec="none"))
    for k in range(7):
        table.text(k + 0.44, 1.25, str(k + 1), ha="center", fontsize=11)
    table.set(xlim=(-0.6, 7.6), ylim=(-16.8, 2.2), aspect="equal")
    table.set_axis_off()
    return fig


@figure(
    f"{NODE}-echo",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Спінова луна. Стрілки-спіни стартують разом, але крутяться з різною, невідомою швидкістю й розходяться віялом; сумарний сигнал (праворуч) гасне. Посередині — один поворот усього на 180° навколо синьої осі. Швидкості ті самі, але тепер відсталі попереду. Віяло складається, і сигнал повертається.",
)
def echo(rng):
    speed = np.linspace(-1, 1, 21) * 2.6
    spins = np.stack([np.ones(21), 0 * speed, 0 * speed], 1)
    weight = np.exp(-(np.linspace(-1.9, 1.9, 21) ** 2) / 2)
    axis = np.array([1.0, 0, 0])
    fig = plt.figure(figsize=(8.4, 4.2))
    ax = _space(fig, (-0.08, -0.14, 0.62, 1.28), 1.25)
    _ball(ax)
    ax.plot(*np.stack([-1.3 * axis, 1.3 * axis]).T, color=BLUE, lw=2, zorder=1)
    a = np.linspace(0, TAU, 90)
    ax.plot(np.cos(a), np.sin(a), 0 * a, color=GREY, lw=1.1, zorder=1)
    ax.view_init(34, 32)
    side = fig.add_axes((0.6, 0.2, 0.36, 0.6))
    side.set(xlim=(0, 2.05), ylim=(0, 1.08), xticks=(0, 1, 2), yticks=(0, 1))
    side.set_xticklabels(("0", r"$\tau$", r"$2\tau$"))
    side.set_ylabel("сигнал")
    side.axvline(1, color=BLUE, lw=1.6, ls="--")
    (line,) = side.plot([], [], color=RUST, lw=2.6)
    cmap = plt.get_cmap("cividis")

    def state(k):  # 24 кадри розходження, 10 — імпульс, 24 — сходження
        t1, p, t2 = min(k / 24, 1), np.clip((k - 24) / 10, 0, 1), np.clip((k - 34) / 24, 0, 1)
        out = np.empty_like(spins)
        for i, w in enumerate(speed):
            z = np.array([0, 0, 1.0])
            out[i] = (
                axis_rotation(z, w * t2)
                @ axis_rotation(axis, np.pi * p)
                @ axis_rotation(z, w * t1)
                @ spins[i]
            )
        return t1 + t2, out

    history = [state(k) for k in range(59)]
    signal = [np.linalg.norm(weight @ s) / weight.sum() for _, s in history]
    arts = []

    def draw(k):
        k = min(k, 58)
        for art in arts:
            art.remove()
        arts.clear()
        for i, v in enumerate(history[k][1]):
            arts.extend(ax.plot(*np.stack([0 * v, v]).T, color=cmap(i / 20), lw=2.2, zorder=4))
            arts.append(ax.scatter(*v, s=22, color=cmap(i / 20), zorder=5, depthshade=False))
        line.set_data([h[0] for h in history[: k + 1]], signal[: k + 1])
        return []

    return FuncAnimation(fig, draw, frames=66)
