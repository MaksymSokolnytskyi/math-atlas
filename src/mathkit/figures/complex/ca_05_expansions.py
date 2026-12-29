"""Шабат, ч. 1, §13 — розклади цілих і мероморфних функцій: поправки Міттаг-Леффлера, множники Вейєрштрасса, порядок,
область голоморфності; тепла підлога, провід на мікросхемі, вихори в гелії, втрачені відліки."""

from __future__ import annotations

import colorsys

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.path import Path

from mathkit.core import entire as E
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.05.13"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
CIRCLE = np.exp(1j * np.linspace(0, 2 * np.pi, 361))


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


@figure(
    f"{NODE}-correct",
    node=NODE,
    caption="Навіщо поправки. Складаємо котангенс із його полюсів, беручи праворуч удвічі більше, ніж ліворуч, і малюємо похибку. Без поправок (іржава) вона прямує до $-\\frac{\\ln2}\\pi$, а не до нуля, скільки полюсів не бери. З поправками $\\frac1{k\\pi}$ (синя) порядок підсумовування вже не має значення.",
)
def correct(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.0), layout="constrained", sharey=True)
    x = np.linspace(-2.9, 2.9, 300)
    x = x[np.abs(x) > 1e-3]
    for ax, n in zip(axes, (3, 12, 100), strict=True):
        ax.axhline(0, color=GREY, lw=5)
        ax.plot(x, E.cot_series(x, n, False).real - 1 / np.tan(x), color=RUST, lw=2.4)
        ax.plot(x, E.cot_series(x, n).real - 1 / np.tan(x), color=BLUE, lw=2.4)
        ax.set(xlim=(-3, 3), ylim=(-0.45, 0.3), title=f"{3 * n + 1} полюсів")
    axes[0].set_ylabel("сума $-$ котангенс")
    return fig


@figure(
    f"{NODE}-factors",
    node=NODE,
    caption="Множник $E_p(\\zeta)=(1-\\zeta)e^{\\zeta+\\dots+\\zeta^p/p}$ має той самий єдиний нуль у точці $1$, але з ростом $p$ тримається одиниці в дедалі більшій частині круга. Зафарбовано, де $|E_p-1|<0{,}1$. Далекий нуль із таким множником майже не псує функції поблизу нуля.",
)
def factors(rng):
    fig, axes = plt.subplots(1, 4, figsize=(9.2, 2.6), layout="constrained")
    x, y = np.meshgrid(np.linspace(-1.2, 1.2, 400), np.linspace(-1.2, 1.2, 400))
    for ax, p in zip(axes, (0, 1, 4, 16), strict=True):
        with np.errstate(over="ignore", invalid="ignore"):
            off = np.nan_to_num(np.abs(E.primary(x + 1j * y, p) - 1), nan=1e9, posinf=1e9)
        ax.contourf(x, y, off, levels=[0, 0.1], colors=[BLUE], alpha=0.35)
        ax.contour(x, y, np.minimum(off, 10), levels=[0.1], colors=[BLUE], linewidths=1.4)
        ax.plot(CIRCLE.real, CIRCLE.imag, color=INK, lw=1.4)
        ax.plot([1], [0], "o", color=RUST, ms=8, mec=INK)
        ax.set_title(f"$p={p}$")
        _bare(ax, (-1.2, 1.2), (-1.2, 1.2))
    return fig


@figure(
    f"{NODE}-product",
    node=NODE,
    kind="webp",
    fps=8,
    caption="Синус за його нулями. Кожен новий множник $1-\\frac{x^2}{n^2\\pi^2}$ прибиває криву до осі ще у двох точках $\\pm n\\pi$. Між прибитими точками вона поволі сідає на синусоїду (сіра).",
)
def product(rng):
    x = np.linspace(-20, 20, 1600)
    steps = [1, 2, 3, 4, 5, 6, 8, 10, 14, 20, 30, 50, 100, 200, 400]

    def curve(n, more, part):
        k = np.arange(1, more + 1)
        weight = np.where(k <= n, 1.0, part)
        return x * np.prod(1 - weight * (x[:, None] / (k * np.pi)) ** 2, axis=1)

    fig, ax = plt.subplots(figsize=(7.6, 3.2), layout="constrained")

    def draw(j):
        ax.clear()
        i = min(j // 4, len(steps) - 1)
        part = (j % 4) / 4 if i < len(steps) - 1 else 0
        y = np.clip(curve(steps[i], steps[min(i + 1, len(steps) - 1)], part), -40, 40)
        ax.plot(x, np.sin(x), color=GREY, lw=5)
        ax.axhline(0, color=INK, lw=0.8)
        ax.plot(x, y, color=BLUE, lw=2)
        n = min(steps[i], 6)
        ax.plot(np.arange(-n, n + 1) * np.pi, np.zeros(2 * n + 1), "o", color=RUST, ms=7, mec=INK)
        ax.set(xlim=(-20, 20), ylim=(-3, 3), title=f"множників: {steps[i]}")
        ax.set_xticks(
            np.arange(-6, 7, 2) * np.pi, [f"${k}\\pi$" if k else "0" for k in range(-6, 7, 2)]
        )
        ax.set_yticks([-1, 0, 1])
        return []

    return FuncAnimation(fig, draw, frames=4 * len(steps) + 8)


@figure(
    f"{NODE}-order",
    node=NODE,
    caption="Порядок росту — нахил. По осях: логарифм радіуса й подвійний логарифм максимуму. $\\cos\\sqrt z$ має порядок $\\frac12$, $\\sin z$ — $1$, $e^{z^2}$ — $2$. Крива $e^{e^z}$ загинається вгору: її порядок нескінченний. Порядок обмежує, як густо можуть стояти нулі.",
)
def order(rng):
    fig, ax = plt.subplots(figsize=(6.0, 3.7), layout="constrained")
    r = np.geomspace(3, 100, 200)
    cases = (
        (np.log(np.cosh(np.sqrt(r))), BLUE, "$\\cos\\sqrt{z}$"),
        (r + np.log((1 - np.exp(-2 * r)) / 2), GREEN, "$\\sin z$"),
        (r**2, PURPLE, "$e^{z^2}$"),
    )
    for y, c, name in cases:
        ax.plot(np.log(r), np.log(y), color=c, lw=2.6)
        ax.text(np.log(r[-1]) + 0.06, np.log(y[-1]), name, color=c, va="center", fontsize=13)
    q = np.linspace(3, 9.6, 60)
    ax.plot(np.log(q), q, color=RUST, lw=2.6)
    ax.text(np.log(9.6) + 0.08, 9.4, "$e^{e^z}$", color=RUST, va="center", fontsize=13)
    ax.set(xlim=(np.log(3), 5.4), ylim=(-0.3, 10), xlabel="$\\ln R$", ylabel="$\\ln\\ln M(R)$")
    return fig


@figure(
    f"{NODE}-fence",
    node=NODE,
    caption="Паркан із нулів. Функцію побудовано за формулою (16): нулі (темні точки, до яких збігаються всі кольори) сидять дедалі густіше біля межі. Колір — аргумент функції. Усередині вона голоморфна, а продовжити її не можна через жодну точку межі.",
)
def fence(rng):
    t = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
    edge = (np.exp(1j * t) + 0.22 * np.exp(-2j * t) + 0.08j * np.exp(3j * t)) * 0.92
    normal = np.gradient(edge)
    normal = 1j * normal / np.abs(normal)
    posts, zeros = [], []
    for depth, count in (
        (0.2, 9),
        (0.1, 19),
        (0.05, 39),
        (0.025, 79),
        (0.0125, 159),
        (0.00625, 319),
    ):
        i = np.linspace(0, len(t), count, endpoint=False).astype(int)
        posts.append(edge[i])
        zeros.append(edge[i] + depth * normal[i])
    posts, zeros = np.concatenate(posts), np.concatenate(zeros)
    n = 520
    x, y = np.meshgrid(np.linspace(-1.3, 1.3, n), np.linspace(-1.3, 1.3, n))
    z = x + 1j * y
    inside = (
        Path(np.c_[edge.real, edge.imag])
        .contains_points(np.c_[x.ravel(), y.ravel()])
        .reshape(x.shape)
    )
    log = np.zeros(z.shape, dtype=complex)
    q = z[inside]
    total = np.zeros(q.shape, dtype=complex)
    for a, b in zip(zeros, posts, strict=True):
        w = (a - b) / (q - b)
        total += np.log(1 - w) + w + w**2 / 2
    log[inside] = total
    hue = (log.imag / (2 * np.pi)) % 1
    size = 1 / (1 + np.exp(-1.6 * (log.real + 0.3)))
    table = np.array(
        [
            [colorsys.hls_to_rgb(h, 0.16 + 0.62 * v, 0.5) for h in np.linspace(0, 1, 241)]
            for v in np.linspace(0, 1, 161)
        ]
    )
    image = table[(size * 160).round().astype(int), (hue * 240).round().astype(int)]
    fig, ax = plt.subplots(figsize=(4.9, 4.9), layout="constrained")
    ax.imshow(
        np.dstack([image, inside]),
        extent=(-1.3, 1.3, -1.3, 1.3),
        origin="lower",
        interpolation="bilinear",
    )
    ax.plot(np.append(edge, edge[0]).real, np.append(edge, edge[0]).imag, color=INK, lw=1.8)
    _bare(ax, (-1.25, 1.25), (-1.3, 1.2))
    return fig


@figure(
    f"{NODE}-floor",
    node=NODE,
    caption="Тепла підлога в розрізі: труби (кружечки) в стяжці, лінії — ізотерми. Біля труб поле смугасте, а вже на поверхні смуги майже зникли: вони гаснуть як $e^{-2\\pi h/d}$. Праворуч — температура поверхні над повітрям кімнати для кроку $15$, $20$ і $30$ см на глибині $5$ см.",
)
def floor(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.0, 3.3), layout="constrained", width_ratios=(1.15, 1)
    )
    d, h, lam, film, power = 0.2, 0.05, 1.4, 11.0, 100.0
    x, y = np.meshgrid(np.linspace(-0.3, 0.3, 500), np.linspace(0, 0.09, 200))
    k = 2 * np.pi * np.arange(1, 120) / d
    mirror = (lam * k - film) / (lam * k + film)
    u = power / film + power / lam * np.minimum(y, h)
    for q, m in zip(k, mirror, strict=True):
        u += (
            power
            / (lam * q)
            * (np.exp(-q * np.abs(y - h)) + m * np.exp(-q * (y + h)))
            * np.cos(q * x)
        )
    a.contourf(100 * x, -100 * y, u, levels=np.linspace(8, 20, 25), cmap="YlOrBr", extend="both")
    a.contour(100 * x, -100 * y, u, levels=np.arange(8, 20, 0.5), colors=[INK], linewidths=0.6)
    a.plot([-20, 0, 20], [-5, -5, -5], "o", color=RUST, ms=13, mec=INK, mew=1.4)
    a.plot([-30, 30], [0, 0], color=INK, lw=3)
    a.set(xlim=(-30, 30), ylim=(-9, 0.2), xlabel="см", ylabel="глибина, см")
    x = np.linspace(-30, 30, 600)
    for step, c in ((0.15, GREEN), (0.2, BLUE), (0.3, RUST)):
        b.plot(x, E.floor_temperature(x / 100, step, h, power), color=c, lw=2.4)
    b.set(xlim=(-30, 30), ylim=(6, 12), xlabel="см", ylabel="перегрів, °C")
    return fig


@figure(
    f"{NODE}-wire",
    node=NODE,
    caption="Ліворуч: на вході дроту стрибок напруги, а на виході вона піднімається з запізненням. Половини сягає через $0{,}38\\,RC$; спочатку не відбувається майже нічого. Праворуч: затримка росте як квадрат довжини (іржава), а з повторювачами — лише пропорційно (синя).",
)
def wire(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.2), layout="constrained")
    t = np.linspace(0.002, 1.6, 400)
    a.plot([-0.1, 0, 0, 1.6], [0, 0, 1, 1], color=GREY, lw=2)
    a.plot(np.r_[-0.1, t], np.r_[0, E.wire_step(t)], color=BLUE, lw=2.6)
    a.plot([0.379], [0.5], "o", color=RUST, ms=8, mec=INK, zorder=5)
    a.plot([0.379, 0.379, -0.1], [0, 0.5, 0.5], color=GREY, lw=1, ls="--")
    a.set(xlim=(-0.1, 1.6), ylim=(0, 1.08), xlabel="час / $RC$", ylabel="напруга")
    length = np.linspace(0.2, 10, 120)
    b.plot(length, 380 * 0.2 * length**2 / 1000, color=RUST, lw=2.4)
    b.plot(
        length, [1e9 * E.best_split(q, 1e3, 0.2e-12, 15e-12)[1] for q in length], color=BLUE, lw=2.4
    )
    b.set(xlim=(0, 10), ylim=(0, 3), xlabel="довжина, мм", ylabel="затримка, нс")
    return fig


@figure(
    f"{NODE}-helium",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Відро з надплинним гелієм. Кожна точка — вихор, навколо якого рідина тече без завихреності. Вихори стають у трикутну ґратку й обертаються разом, як тверде тіло. Праворуч — швидкість уздовж радіуса: зблизька вихори видно, але в середньому (пряма) гелій обертається, як звичайна вода.",
)
def helium(rng):
    size = 6.2
    spots = E.lattice(size)
    x = np.linspace(0.02, 7.5, 900)
    along = E.vortex_velocity(x * np.exp(0.21j), spots)
    speed = (along * np.exp(-0.21j)).imag
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.9), layout="constrained")
    b.plot(x, speed, color=BLUE, lw=1.4)
    b.plot(
        [0, size, *np.linspace(size, 7.5, 40)],
        [0, size / 2, *(size**2 / 2 / np.linspace(size, 7.5, 40))],
        color=RUST,
        lw=2.2,
    )
    b.set(xlim=(0, 7.5), ylim=(0, 4.2), xlabel="радіус", ylabel="швидкість")

    def draw(j):
        a.clear()
        turn = np.exp(1j * np.pi / 3 * j / 60)
        p = spots * turn
        q = np.linspace(-7, 7, 170)
        xx, yy = np.meshgrid(q, q)
        z = xx + 1j * yy
        level = (
            np.log(np.abs(z[..., None] - p)).sum(-1) - np.pi * np.minimum(np.abs(z), size) ** 2 / 2
        )
        a.contour(
            xx,
            yy,
            np.where(np.abs(z) < size, level, np.nan),
            levels=10,
            colors=[BLUE],
            linewidths=0.6,
            linestyles="solid",
        )
        a.plot(p.real, p.imag, "o", color=RUST, ms=4.5, mec=INK, mew=0.6)
        a.plot((size + 0.35) * CIRCLE.real, (size + 0.35) * CIRCLE.imag, color=INK, lw=3)
        mark = (size + 0.35) * turn * np.exp(1j * np.pi / 3 * np.arange(6))
        a.plot(mark.real, mark.imag, "o", color=GOLD, ms=10, mec=INK)
        _bare(a, (-7, 7), (-7, 7))
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-lost",
    node=NODE,
    caption="Ліворуч: чотири відліки пропали (іржаві хрестики — нулі на їх місці), сигнал удвічі вужчий за межу Найквіста; відновлені точки (сині) лежать на правильній кривій. Праворуч: у скільки разів прогалина підсилює шум. Для музики на компакт-диску (іржава) вже три відліки підряд безнадійні.",
)
def lost(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.0, 3.3), layout="constrained")
    n = np.arange(1200)
    f, c, s = rng.uniform(0.02, 0.24, 9), rng.normal(size=9), rng.uniform(0, 6, 9)

    def wave(t):
        return (c * np.cos(2 * np.pi * f * np.asarray(t, dtype=float)[..., None] + s)).sum(-1) / 3

    gap = np.array([599, 600, 601, 602])
    x = wave(n) + 1e-3 * rng.standard_normal(len(n))
    y = E.restore(x, gap, 0.5)
    t = np.linspace(588, 613, 800)
    a.plot(t, wave(t), color=GREY, lw=3)
    good = np.setdiff1d(np.arange(588, 614), gap)
    a.plot(good, x[good], "o", color=INK, ms=5)
    a.plot(gap, 0 * gap, "x", color=RUST, ms=9, mew=2.4)
    a.plot(gap, y[gap], "o", color=BLUE, ms=8, mec=INK, zorder=5)
    a.set(xlim=(588, 613), xlabel="номер відліку", yticks=[])
    w = np.arange(1, 9)
    for q, tone in ((0.25, GREEN), (0.5, BLUE), (0.907, RUST)):
        b.semilogy(
            w, [min(E.gap_gain(k, q), 1e14) for k in w], "o-", color=tone, lw=2, ms=6, mec=INK
        )
    b.set(
        xlim=(0.7, 8.3), ylim=(1, 1e10), xlabel="втрачено відліків підряд", ylabel="підсилення шуму"
    )
    b.set_yticks([1, 1e2, 1e4, 1e6, 1e8, 1e10])
    return fig
