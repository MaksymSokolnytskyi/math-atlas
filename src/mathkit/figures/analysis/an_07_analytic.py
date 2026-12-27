"""Гл. VII §3 Шварца (с. 343–372) — наслідки формули Коші: круги збіжності, аналітичний ландшафт,
ряд Кеплера, похідні з кола, балансування стрижня, степені матриць."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LogNorm

from mathkit.core import analytic as A
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.07.03"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


def _ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


@figure(
    f"{NODE}-disks",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Часткові суми ряду Тейлора функції 1/(1 + z²). Колір — похибка: темне мала, світле велика. Зі зростанням кількості доданків темна область заповнює круг, але за найближчий полюс (хрестик) не виходить. Центр розкладу (точка) рухається: радіус щоразу дорівнює відстані до найближчого полюса.",
)
def disks(rng):
    fig, ax = plt.subplots(figsize=(5.0, 4.4), layout="constrained")
    x, y = np.meshgrid(np.linspace(-2.2, 2.2, 260), np.linspace(-1.9, 1.9, 220))
    z = x + 1j * y

    def f(w):
        return 1 / (1 + w * w)

    exact = f(z)
    centres = [0, 1.0, -0.6 - 0.5j]
    im = ax.imshow(
        np.ones_like(x),
        extent=(-2.2, 2.2, -1.9, 1.9),
        origin="lower",
        cmap="cividis",
        norm=LogNorm(1e-8, 1e2),
    )
    ax.plot([0, 0], [1, -1], "x", color=RUST, ms=11, mew=3)
    (dot,) = ax.plot([], [], "o", color="white", mec=INK, ms=8)
    s = np.linspace(0, TAU, 200)
    (ring,) = ax.plot([], [], color="white", lw=1.8)
    ax.set_axis_off()
    coefficients = [
        [
            0.5j * ((-1) ** n / (a + 1j) ** (n + 1) - (-1) ** n / (a - 1j) ** (n + 1))
            for n in range(61)
        ]
        for a in centres
    ]
    orders = [*range(1, 12), *range(13, 30, 2), *range(33, 61, 4)]

    def draw(k):
        c, j = divmod(k, len(orders) + 5)
        n = orders[min(j, len(orders) - 1)]
        a = centres[c]
        with np.errstate(over="ignore"):
            err = abs(A.partial_sum(coefficients[c][: n + 1], z - a) - exact)
        im.set_data(np.clip(err, 1e-8, 1e2))
        r = min(abs(a - 1j), abs(a + 1j))
        ring.set_data(np.real(a) + r * np.cos(s), np.imag(a) + r * np.sin(s))
        dot.set_data([np.real(a)], [np.imag(a)])
        return []

    return FuncAnimation(fig, draw, frames=3 * (len(orders) + 5))


@figure(
    f"{NODE}-landscape",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Модуль многочлена z³ − 0.6z + 0.5 над кругом. Ями — рівно в коренях і дістають до нуля. Вершин усередині немає: найвища точка лежить на краю. Є лише сідла. Це принцип максимуму, і з нього ж випливає, що ями мусять бути, тобто корені існують.",
)
def landscape(rng):
    fig = plt.figure(figsize=(5.6, 4.6))
    ax = fig.add_axes((-0.12, -0.2, 1.24, 1.42), projection="3d", computed_zorder=False)
    r, t = np.meshgrid(np.linspace(0, 1.15, 40), np.linspace(0, TAU, 145))
    z = r * np.exp(1j * t)
    h = abs(z**3 - 0.6 * z + 0.5)
    ax.plot_surface(
        z.real,
        z.imag,
        h,
        facecolors=plt.get_cmap("cividis")(h / h.max()),
        rstride=1,
        cstride=1,
        lw=0,
        shade=False,
        antialiased=False,
    )
    s = np.exp(1j * np.linspace(0, TAU, 200)) * 1.15
    edge = abs(s**3 - 0.6 * s + 0.5)
    ax.plot(s.real, s.imag, edge, color=INK, lw=2.2, zorder=4)
    k = edge.argmax()
    ax.plot([s[k].real], [s[k].imag], [edge[k]], "o", color=RUST, ms=9, zorder=6)
    ax.set_box_aspect((1, 1, 0.7), zoom=0.95)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(38, 6 * k)
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-kepler",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Планета на еліпсі з ексцентриситетом 0.4 (ліворуч) і 0.8 (праворуч). Чорна — точний розв'язок рівняння Кеплера. Кольорові — часткові суми ряду за степенями e: 3, 10 і 30 доданків. Ліворуч більше доданків — точніше. Праворуч навпаки: ряд розбігається, хоча саме рівняння нічим не особливе.",
)
def kepler(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 4.0), layout="constrained")
    m = np.linspace(-np.pi, np.pi, 121)
    s = np.linspace(0, TAU, 300)
    parts = []
    for ax, e in zip(axes, (0.4, 0.8), strict=True):
        ax.plot(*A.orbit(s, e), color=GREY, lw=1.4)
        ax.plot(0, 0, "o", color=GOLD, ms=15, mec=INK)
        ax.set(xlim=(-1.95, 1.0), ylim=(-1.12, 1.12), aspect="equal")
        ax.set_axis_off()
        dots = []
        for n, c in ((3, GREEN), (10, BLUE), (30, RUST)):
            dots.append(
                (
                    ax.plot([], [], "o", color=c, ms=10, alpha=0.9)[0],
                    A.orbit(A.kepler_series(m, e, n), e),
                )
            )
        dots.append((ax.plot([], [], "o", color=INK, ms=6)[0], A.orbit(A.kepler(m, e), e)))
        parts += dots

    def draw(k):
        for d, q in parts:
            d.set_data([q[0, k]], [q[1, k]])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-singular",
    node=NODE,
    caption="Чому саме 0.6627. Для кожної середньої аномалії M розв'язок рівняння Кеплера, продовжений на комплексні e, має особливі точки. Криві — їхні сліди, коли M пробігає всі значення (колір — M). Найближче до нуля вони підходять на уявній осі, при M = 90°. Круг цього радіуса — спільна область збіжності.",
)
def singular(rng):
    fig, ax = plt.subplots(figsize=(5.8, 4.6), layout="constrained")
    ms = np.linspace(0.02, np.pi - 0.02, 160)
    e = np.array([A.kepler_singularities(m)[:2] for m in ms])
    for sign in (1, -1):
        w = e[:, 0].real + 1j * sign * abs(e[:, 0].imag)
        p = ax.scatter(w.real, w.imag, c=np.degrees(ms), cmap="cividis", s=16, zorder=3)
    r = A.laplace_limit()
    s = np.linspace(0, TAU, 200)
    ax.fill(r * np.cos(s), r * np.sin(s), color=BLUE, alpha=0.18, lw=0)
    ax.plot(r * np.cos(s), r * np.sin(s), color=BLUE, lw=1.8)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)
    for x, name in ((0.0167, "Земля"), (0.2056, "Меркурій"), (0.967, "Галлей")):
        ax.plot(x, 0, "o", color=RUST, ms=7, zorder=4)
        ax.annotate(
            name,
            (x, 0),
            {"Земля": (0, -16), "Меркурій": (4, 9), "Галлей": (10, 12)}[name],
            textcoords="offset points",
            ha="center",
            fontsize=10,
        )
    ax.set(
        xlim=(-1.15, 1.15),
        ylim=(-0.95, 0.95),
        aspect="equal",
        xticks=(-1, 0, 1),
        yticks=(-0.5, 0, 0.5),
    )
    fig.colorbar(p, ax=ax, label="M, градуси", ticks=(30, 90, 150), shrink=0.8)
    return fig


@figure(
    f"{NODE}-steps",
    node=NODE,
    caption="Десята похідна в нулі функції exp(z)/(1 + z²): відносна похибка. Ліворуч — різниці на дійсній осі залежно від кроку: у найкращому разі дві правильні цифри. Праворуч — 64 точки на колі залежно від радіуса: при вдалому радіусі чотирнадцять правильних цифр. Вертикальна лінія — відстань до полюсів.",
)
def steps(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.4, 3.4), layout="constrained", sharey=True)

    def f(z):
        return np.exp(z) / (1 + z * z)

    n = 10
    exact = sum((-1) ** k / math.factorial(n - 2 * k) for k in range(n // 2 + 1))
    hs = np.geomspace(1e-3, 0.5, 220)
    left.loglog(
        hs,
        [abs(A.central_difference(f, 0, h, n) / math.factorial(n) / exact - 1) for h in hs],
        color=RUST,
        lw=1.6,
    )
    rs = np.linspace(0.06, 1.12, 260)
    right.semilogy(
        rs, [abs(A.taylor(f, 0, r, 64)[n] / exact - 1) + 1e-17 for r in rs], color=BLUE, lw=1.6
    )
    right.axvline(1, color=GREY, lw=1.4, ls="--")
    left.set(
        xlabel="крок", ylabel="похибка", ylim=(1e-17, 1e4), yticks=(1e-16, 1e-12, 1e-8, 1e-4, 1)
    )
    right.set(xlabel="радіус кола", xticks=(0, 0.5, 1))
    return fig


@figure(
    f"{NODE}-stick",
    node=NODE,
    caption="У скільки разів щонайменше підсилюється похибка ока, коли тримаєш стрижень на долоні. Нижче кривої не опуститься жоден лінійний регулятор. Затримка реакції 0.2 с (синя) і 0.1 с (іржава). Мітлу втримати легко, олівець — значно важче; з коротшою затримкою межа нижча.",
)
def stick(rng):
    fig, ax = plt.subplots(figsize=(6.6, 3.7), layout="constrained")
    length = np.geomspace(0.04, 2.2, 200)
    for tau, c in ((0.2, BLUE), (0.1, RUST)):
        b = A.balance_bound(length, tau)
        ax.loglog(length, b, color=c, lw=2.2)
        if tau == 0.2:
            ax.fill_between(length, 1, b, color=c, alpha=0.12, lw=0)
    for x, name in ((0.18, "олівець"), (0.6, "лінійка"), (1.4, "мітла")):
        y = float(A.balance_bound(x, 0.2))
        ax.plot(x, y, "o", color=INK, ms=7)
        ax.annotate(name, (x, y), (6, 6), textcoords="offset points", fontsize=11)
    ax.set(xlabel="довжина, м", ylabel="підсилення", ylim=(1, 25), xlim=(0.04, 2.2))
    ax.set_xticks([0.05, 0.1, 0.2, 0.5, 1, 2], ["0.05", "0.1", "0.2", "0.5", "1", "2"])
    ax.set_yticks([1, 2, 5, 10, 20], ["1", "2", "5", "10", "20"])
    ax.minorticks_off()
    return fig


@figure(
    f"{NODE}-powers",
    node=NODE,
    caption="Дві матриці з тими самими власними числами 0.9 і 0.8. Ліворуч норми степенів: симетрична (синя) одразу згасає, несиметрична (іржава) спершу зростає в тринадцять разів. Праворуч для несиметричної — норма резольвенти. Лінії рівня далеко виходять за одиничне коло (пунктир): це й попереджає про сплеск.",
)
def powers(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.4, 3.7), layout="constrained")
    a = np.array([[0.9, 5.0], [0, 0.8]])
    k = np.arange(45)
    left.plot(k, A.power_norms(np.diag([0.9, 0.8]), 45), color=BLUE, lw=2)
    left.plot(k, A.power_norms(a, 45), color=RUST, lw=2)
    left.axhline(A.kreiss_constant(a), color=INK, lw=1.2, ls=":")
    left.set(xlabel="степінь", ylabel="норма", ylim=(0, 14.5), xlim=(0, 44), yticks=(0, 1, 5, 10))
    x, y = np.meshgrid(np.linspace(-0.4, 2.1, 220), np.linspace(-1.2, 1.2, 210))
    v = A.resolvent_norm(a, x + 1j * y + 1e-9j)
    levels = [2, 4, 8, 16, 32, 64, 128]
    right.contourf(x, y, v, levels=[1e-3, *levels, 1e12], norm=LogNorm(1, 300), cmap="cividis")
    s = np.linspace(0, TAU, 200)
    right.plot(np.cos(s), np.sin(s), color="white", lw=2, ls="--")
    right.plot([0.8, 0.9], [0, 0], "o", color=RUST, ms=6)
    right.set(
        xlim=(-0.4, 2.1), ylim=(-1.2, 1.2), aspect="equal", xticks=(0, 1, 2), yticks=(-1, 0, 1)
    )
    return fig
