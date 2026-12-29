"""Шабат, ч. 2, §6 — інтегральні зображення: ядра на сфері, остов полікруга, умова Севері;
перевірка квантового процесора, прихований резонанс, рівноваги квадратичних систем, два острови."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import integral_kernels as K
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.07.06"
GREY = "#bbbbbb"
PALE = "#e3e8e6"


@figure(
    f"{NODE}-kernels",
    node=NODE,
    kind="webp",
    fps=15,
    caption="З якою вагою точки межі входять у $f(z)$, коли $z$ близько до межі. Показано переріз сфери $|\\zeta|=1$ у $\\mathbb C^2$, дійсну сферу; $z$ стоїть навпроти яскравої точки. Ліворуч Мартінеллі — Бохнер: пляма кругла, рахується лише відстань. Праворуч Лере: пляма витягнута вздовж комплексної дотичної.",
)
def kernels(rng):
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 121), np.linspace(0, np.pi, 61))
    x, y, s = np.sin(v) * np.cos(u), np.sin(v) * np.sin(u), np.cos(v)
    nodes = np.stack([x + 1j * y, s + 0j], axis=-1).reshape(-1, 2)
    fig = plt.figure(figsize=(7.4, 3.7))
    fig.subplots_adjust(0, 0, 1, 1, wspace=0)
    axes = []
    for n, kernel in enumerate((K.martinelli_bochner, K.leray)):
        weight = np.log(np.abs(kernel(nodes, [0.75, 0]))).reshape(x.shape)
        weight = (weight - weight.min()) / (weight.max() - weight.min())
        ax = fig.add_subplot(1, 2, n + 1, projection="3d")
        ax.plot_surface(
            x,
            y,
            s,
            facecolors=plt.cm.YlGnBu(weight),
            rcount=60,
            ccount=120,
            linewidth=0,
            antialiased=False,
            shade=False,
        )
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
        ax.set_box_aspect((1, 1, 1), zoom=1.45)
        ax.set_axis_off()
        axes.append(ax)

    def draw(n):
        for ax in axes:
            ax.view_init(elev=18, azim=55 * np.sin(2 * np.pi * n / 90))
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-skeleton",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Межа полікруга в $\\mathbb C^2$ — тривимірна сфера; тут її спроєктовано в простір. Одна грань — нутро бублика (іржаве коло — його вісь), друга — все зовні (синя вісь проходить через нескінченність). Обидві тривимірні, а спільне ребро, сам бублик, двовимірне. По ньому й береться інтеграл Вейля.",
)
def skeleton(rng):
    a, b = np.meshgrid(np.linspace(0, 2 * np.pi, 73), np.linspace(0, 2 * np.pi, 37))
    fig = plt.figure(figsize=(5.4, 4.2))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    r = 1 / (np.sqrt(2) - np.cos(b))
    ax.plot([0, 0], [0, 0], [-2.2, 2.2], color=BLUE, lw=3)
    t = np.linspace(0, 2 * np.pi, 120)
    ax.plot(np.cos(t), np.sin(t), 0 * t, color=RUST, lw=3)
    ax.plot_surface(
        r * np.cos(a),
        r * np.sin(a),
        r * np.sin(b),
        color=GOLD,
        alpha=0.3,
        linewidth=0.3,
        edgecolor="#77777766",
        rcount=37,
        ccount=73,
        shade=False,
    )
    ax.set(xlim=(-2.4, 2.4), ylim=(-2.4, 2.4), zlim=(-1.8, 1.8))
    ax.set_box_aspect((2.4, 2.4, 1.8), zoom=1.45)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=24 + 10 * np.sin(2 * np.pi * n / 100), azim=1.8 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-severi",
    node=NODE,
    caption="Інтеграл Мартінеллі — Бохнера вздовж променя, що виходить із кулі. Для $f=1+\\zeta_1$, яка задовольняє умову Севері, він дорівнює $f$ всередині й точно нулю зовні (синє). Для $f=1+\\bar\\zeta_1$ зовні лишається хвіст (іржаве): це не межові значення голоморфної функції.",
)
def severi(rng):
    nodes, w = K.sphere_rule(120, 160)
    s = np.concatenate([np.linspace(0, 0.93, 40), np.linspace(1.07, 2.5, 50)])
    z = s[:, None] * np.array([0.8, 0.6])
    fig, ax = plt.subplots(figsize=(6.4, 3.5), layout="constrained")
    for f, color in ((1 + np.conj(nodes[:, 0]), RUST), (1 + nodes[:, 0], BLUE)):
        value = np.array([(w * f * K.martinelli_bochner(nodes, q)).sum().real for q in z])
        for part in (s < 1, s > 1):
            ax.plot(s[part], value[part], color=color, lw=2.6)
    ax.axvline(1, color=GREY, lw=1.2, ls="--")
    ax.set(xlim=(0, 2.5), ylim=(-0.6, 2), xlabel="відстань від центра", ylabel="інтеграл")
    return fig


@figure(
    f"{NODE}-quantum",
    node=NODE,
    caption="Ліворуч: ймовірності результатів випадкового квантового стану (синє) розкидано за показниковим законом (чорна лінія); зіпсований процесор дає всі результати порівну (іржаве). Праворуч: оцінка якості за вимірами з похибками для процесора, що працює правильно в $10\\%$ запусків, залежно від кількості запусків.",
)
def quantum(rng):
    size = 2**12
    p = np.abs(K.random_state(rng, size)) ** 2
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.5), layout="constrained")
    axes[0].hist(size * p, bins=np.linspace(0, 6, 31), density=True, color=BLUE, alpha=0.6)
    x = np.linspace(0, 6, 100)
    axes[0].plot(x, np.exp(-x), color=INK, lw=2)
    axes[0].axvline(1, color=RUST, lw=3)
    axes[0].set(xlim=(0, 6), xlabel="ймовірність · $N$", ylabel="частка результатів")
    shots = np.geomspace(100, 1e6, 13).astype(int)
    got = np.array([K.cross_entropy(p, K.noisy_outcomes(rng, p, 0.1, m)) for m in shots])
    axes[1].errorbar(shots, got[:, 0], got[:, 1], fmt="o", color=BLUE, capsize=3, lw=1.6)
    axes[1].axhline(0.1, color=GREEN, lw=2)
    axes[1].axhline(0, color=RUST, lw=2)
    axes[1].set(
        xscale="log", ylim=(-0.25, 0.4), xlabel="запусків", ylabel="$N\\langle p\\rangle-1$"
    )
    return fig


@figure(
    f"{NODE}-shell",
    node=NODE,
    caption="Найменше значення визначника на сфері радіуса $R$. Один комплексний параметр (іржаве): нуль видно лише на своєму радіусі, далі він ховається всередині. Два параметри (синє): коли нуль уже потрапив у кулю, кожна більша сфера його бачить.",
)
def shell(rng):
    m = [[0.5, 0.9], [0.6, -0.4]]
    r = np.linspace(0.02, 3.5, 60)
    two = [K.smallest_on_sphere(lambda a, b: K.loop_determinant(m, a, b), q) for q in r]
    fig, ax = plt.subplots(figsize=(6.4, 3.4), layout="constrained")
    ax.plot(r, np.abs(1 - 0.5 * r), color=RUST, lw=2.4)
    ax.plot(r, two, color=BLUE, lw=3)
    ax.set(
        xlim=(0, 3.5),
        ylim=(-0.02, 1.05),
        xlabel="радіус сфери $R$",
        ylabel="$\\min|\\det|$ на сфері",
    )
    return fig


@figure(
    f"{NODE}-saddles",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Два види змагаються за їжу; повзе сила змагання $a=b$. Чотири рівноваги: сідла (іржаві) та вузли (сині). Поки вони утворюють опуклий чотирикутник, сідла стоять навхрест, і всі траєкторії йдуть до співіснування. Щойно четверта точка опиняється всередині трикутника, сідлом стає вона, і виживає хтось один.",
)
def saddles(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.8), layout="constrained")
    start = np.array(
        [
            [u, w]
            for u in np.linspace(0.05, 1.25, 7)
            for w in np.linspace(0.05, 1.25, 7)
            if u + w < 0.35 or u + w > 1.3
        ]
    ).T

    def draw(n):
        a = np.exp(0.8 * np.cos(2 * np.pi * (n + 0.5) / 90))
        p, q = K.competition(a, a)
        ax.clear()
        s, line = start.copy(), [start.copy()]
        for _ in range(500):
            s = s + 0.03 * np.array([K.quadratic(p, *s), K.quadratic(q, *s)])
            line.append(s)
        line = np.array(line)
        ax.plot(line[:, 0], line[:, 1], color=GREY, lw=1)
        e = np.array([[0, 0], [1, 0], [0, 1], [1 / (1 + a), 1 / (1 + a)]])
        hull = e[[0, 1, 3, 2, 0]] if a < 1 else e[[0, 1, 2, 0]]
        ax.plot(*hull.T, color=GOLD, lw=2.4)
        color = [RUST if K.jacobian(p, q, *z) < 0 else BLUE for z in e]
        ax.scatter(*e.T, color=color, s=150, edgecolor=INK, zorder=4)
        ax.set(
            xlim=(-0.06, 1.3),
            ylim=(-0.06, 1.3),
            aspect="equal",
            xlabel="перший вид",
            ylabel="другий вид",
            xticks=[0, 1],
            yticks=[0, 1],
        )
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-islands",
    node=NODE,
    caption="Ліворуч області $|z^2-1|<r$: при $r<1$ їх дві, і «$-1$ на лівій, $+1$ на правій» — голоморфна функція. Праворуч її наближення многочленами — часткові суми ряду за степенями $z^2-1$ (від світлого до темного). Іржаві проміжки — де лежить спектр; щілина між ними многочленам не заважає.",
)
def islands(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
    x, y = np.meshgrid(np.linspace(-1.6, 1.6, 401), np.linspace(-1.1, 1.1, 281))
    level = np.abs((x + 1j * y) ** 2 - 1)
    axes[0].contourf(
        x, y, level, levels=[0, 0.4, 0.7, 1.0], colors=["#2f5d8a", "#7fa3c0", "#cfdde6"]
    )
    axes[0].contour(x, y, level, levels=[1.0], colors=[INK], linewidths=1.6)
    axes[0].set(aspect="equal", xticks=[-1, 0, 1], yticks=[])
    t = np.linspace(-1.45, 1.45, 600)
    for terms, shade in ((1, 0.35), (2, 0.5), (4, 0.65), (10, 0.8), (40, 1.0)):
        axes[1].plot(t, K.sign_series(t, terms), color=plt.cm.YlGnBu(shade), lw=2)
    for left in (-1.3, 0.55):
        axes[1].plot([left, left + 0.75], [-1.45, -1.45], color=RUST, lw=6, solid_capstyle="butt")
    axes[1].set(xlim=(-1.45, 1.45), ylim=(-1.55, 1.55), xticks=[-1, 0, 1], yticks=[-1, 0, 1])
    return fig
