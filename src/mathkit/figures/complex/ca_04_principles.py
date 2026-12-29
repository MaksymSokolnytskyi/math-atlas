"""Шабат, ч. 1, §10 — геометричні принципи: оберти образу, теорема Руше, рельєф модуля, відкритість, лема Шварца;
вібрація верстата, округлення коефіцієнтів, спалахи, екстраполяція."""

from __future__ import annotations

import colorsys

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy import signal

from mathkit.core import geometric_principles as G
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.04.10"
GREY = "#bbbbbb"
CIRCLE = np.exp(1j * np.linspace(0, 2 * np.pi, 1201))


def _bare(ax, size, centre=0j):
    ax.set(
        xlim=(centre.real - size, centre.real + size), ylim=(centre.imag - size, centre.imag + size)
    )
    ax.set_aspect("equal")
    ax.set_axis_off()


@figure(
    f"{NODE}-turns",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Коло росте й проходить через нулі (кружечки) і полюс (хрестик). Праворуч — крива, яку описує $f(z)$ (модуль стиснуто, кут справжній). Кількість її обертів навколо нуля стрибає рівно тоді, коли коло перетинає нуль ($+1$) чи полюс ($-1$).",
)
def turns(rng):
    zeros, pole = np.array([0.35 + 0.2j, -0.75 + 0.3j, 0.5 - 1.1j]), -0.6 - 1.4j
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 4.2), layout="constrained")
    _bare(a, 2.05)
    _bare(b, 1.12)
    a.plot(zeros.real, zeros.imag, "o", mfc="white", mec=INK, ms=9, mew=1.8, zorder=4)
    a.plot([pole.real], [pole.imag], "x", color=INK, ms=9, mew=2.4, zorder=4)
    b.plot([0], [0], "+", color=INK, ms=13, mew=2)
    (ring,) = a.plot([], [], color=BLUE, lw=2.6)
    (image,) = b.plot([], [], color=RUST, lw=2)
    label = b.text(0.5, 1.0, "", ha="center", va="top", transform=b.transAxes, fontsize=14)

    def f(z):
        return np.prod([z - q for q in zeros], axis=0) / (z - pole)

    def draw(k):
        r = 0.15 + 1.75 * (0.5 - 0.5 * np.cos(2 * np.pi * k / 120))
        r += 0.012 * (min(abs(r - abs(q)) for q in (*zeros, pole)) < 0.012)
        z = r * np.exp(1j * np.linspace(0, 2 * np.pi, 6001))
        w = f(z)
        ring.set_data(z.real, z.imag)
        shown = np.abs(w) ** 0.45
        shown = w / np.abs(w) * (0.18 + 0.82 * shown / shown.max())
        image.set_data(shown.real, shown.imag)
        label.set_text(f"обертів: {round(G.turns(w))}")
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-leash",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Теорема Руше: собака на повідку. Господар ($f=z^3$, синій) обходить стовп тричі. Собака ($f+g$, іржавий) бігає на повідку $|g|$, коротшому за відстань господаря до стовпа, тому намотає стільки ж обертів.",
)
def leash(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.8), layout="constrained")
    _bare(ax, 1.9)
    f = CIRCLE**3 * (1 + 0.22 * np.cos(np.angle(CIRCLE)))
    g = 0.62 * CIRCLE.conj() ** 4 * np.exp(0.6j) + 0.1 * CIRCLE
    ax.plot(f.real, f.imag, color=BLUE, lw=1.3, alpha=0.5)
    ax.plot((f + g).real, (f + g).imag, color=RUST, lw=1.3, alpha=0.5)
    ax.plot([0], [0], "o", color=INK, ms=11)
    (rope,) = ax.plot([], [], color=INK, lw=1.4)
    (man,) = ax.plot([], [], "o", color=BLUE, ms=13, mec=INK)
    (dog,) = ax.plot([], [], "o", color=RUST, ms=9, mec=INK)

    def draw(k):
        p, q = f[k * 8], (f + g)[k * 8]
        rope.set_data([p.real, q.real], [p.imag, q.imag])
        man.set_data([p.real], [p.imag])
        dog.set_data([q.real], [q.imag])
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-landscape",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рельєф $|f|$ для $f=z^3-z+\\frac12$. Вершин немає взагалі. Западини сягають лише рівня нуль, і це корені. Між ними перевали (чорні точки), де $f'=0$. Найвище місце — завжди на краю. Знизу — карта висот.",
)
def landscape(rng):
    fig = plt.figure(figsize=(6.0, 4.9), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    r, t = np.meshgrid(np.linspace(0, 1.12, 110), np.linspace(0, 2 * np.pi, 181))
    z = r * np.exp(1j * t)
    f = lambda q: q**3 - q + 0.5  # noqa: E731
    h = np.abs(f(z))
    level = np.clip(h / 1.6, 0, 1)
    band = np.where(np.floor(h / 0.15) % 2 == 0, 0.0, 0.07)
    paint = np.array(
        [
            colorsys.hls_to_rgb(0.58 - 0.5 * v, 0.5 + 0.18 * v - q, 0.5)
            for v, q in zip(level.ravel(), band.ravel(), strict=True)
        ]
    )
    paint = paint.reshape(*h.shape, 3)
    ax.plot_surface(
        z.real,
        z.imag,
        h,
        facecolors=paint,
        rstride=1,
        cstride=1,
        lw=0,
        antialiased=False,
        shade=False,
    )
    ax.contourf(
        z.real,
        z.imag,
        h,
        levels=np.arange(0, 4, 0.1),
        zdir="z",
        offset=-1.1,
        cmap="Blues_r",
        vmax=2.2,
        alpha=0.9,
    )
    s = np.array([1, -1]) / np.sqrt(3)
    ax.plot(s, 0 * s, np.abs(f(s)) + 0.05, "o", color=INK, ms=7, zorder=10)
    ax.set_box_aspect((1, 1, 0.85))
    ax.set_axis_off()
    ax.set(zlim=(-1.1, 1.9))
    ax.view_init(48, 0)
    return spin(fig, frames=100, sweep=360)


@figure(
    f"{NODE}-fold",
    node=NODE,
    caption="Образ круга. Голоморфна $z^2$ нічого не складає: навколо кожної точки образу є ще точки образу (накриття подвійне, центр — розгалуження). Гладка, але не голоморфна $x^2+iy$ складає круг навпіл, і складка (іржава) стає краєм, що належить образу.",
)
def fold(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.3), layout="constrained")
    maps = (
        ("$z$", lambda x, y: (x, y)),
        ("$z^2$", lambda x, y: (x * x - y * y, 2 * x * y)),
        ("$x^2+iy$", lambda x, y: (x * x, y)),
    )
    s = np.linspace(-1, 1, 200)
    for ax, (name, f) in zip(axes, maps, strict=True):
        for c in np.linspace(-0.9, 0.9, 13):
            q = s * np.sqrt(1 - c * c)
            for x, y, tone in ((c + 0 * s, q, BLUE), (q, c + 0 * s, GREEN)):
                ax.plot(*f(x, y), color=tone, lw=1.0, alpha=0.8)
        ax.plot(*f(0 * s, s), color=RUST, lw=2.8)
        ax.set_title(name, pad=9)
        _bare(ax, 1.08, 0.45 + 0j if name == "$x^2+iy$" else 0j)
    return fig


@figure(
    f"{NODE}-schwarz",
    node=NODE,
    caption="Лема Шварца. Круг відображено у круг, центр на місці. Образ кожного кола (кольорові криві) лежить усередині такого самого кола (пунктир): відображення лише стискають. Рівність бодай в одній точці означає, що це поворот, як ліворуч.",
)
def schwarz(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.3), layout="constrained")
    maps = (
        ("поворот", lambda z: np.exp(0.7j) * z),
        (r"$z\,\frac{z-a}{1-\bar{a}z}$", lambda z: z * (z - 0.6 - 0.2j) / (1 - (0.6 - 0.2j) * z)),
        (r"$\frac{1}{2}\left(z+z^4\right)$", lambda z: (z + z**4) / 2),
    )
    for ax, (name, f) in zip(axes, maps, strict=True):
        ax.plot(CIRCLE.real, CIRCLE.imag, color=INK, lw=1.8)
        for r, tone in ((0.4, GREEN), (0.65, BLUE), (0.85, RUST)):
            w = f(r * CIRCLE)
            ax.plot(r * CIRCLE.real, r * CIRCLE.imag, color=tone, lw=1.2, ls="--")
            ax.plot(w.real, w.imag, color=tone, lw=2.2)
        ax.set_title(name, pad=9)
        _bare(ax, 1.06)
    return fig


@figure(
    f"{NODE}-lobes",
    node=NODE,
    caption="Ліворуч: де різання спокійне (світле), а де верстат затрясе (іржаве). Нижче від пунктира спокійно за будь-якої швидкості. Праворуч: крива $\\frac{F(iy)}{(iy+1)^2}$ для двох точок поблизу нуля. Синя нуль не обходить; іржава обходить двічі — два корені, що ростуть.",
)
def lobes(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.0, 3.9), layout="constrained", width_ratios=(1.7, 1)
    )
    cut, phase = G.border(
        0.03, np.concatenate([np.linspace(1.0004, 1.2, 4000), np.linspace(1.2, 2.2, 1000)])
    )
    w = np.concatenate([np.linspace(1.0004, 1.2, 4000), np.linspace(1.2, 2.2, 1000)])
    for j in range(7):
        speed = 30000 / ((phase + 2 * np.pi * j) / (2 * np.pi) / w * 2)
        a.fill(
            np.append(speed, speed[-1]),
            np.append(cut, 9) / 0.0618 * 2,
            color=RUST,
            alpha=0.32,
            lw=0,
        )
        a.plot(speed, cut / 0.0618 * 2, color=RUST, lw=1.6)
    a.axhline(2, color=INK, lw=1.2, ls="--")
    points = ((15000, 6, BLUE), (10000, 6, RUST))
    for speed, depth, tone in points:
        a.plot([speed], [depth], "o", color=tone, ms=9, mec=INK, zorder=6)
        y = np.concatenate([np.linspace(0, 3, 6001), np.geomspace(3, 400, 3000)[1:]])
        y = np.concatenate([y[:0:-1], -y])
        v = (
            G.chatter(1j * y, 0.03, depth / 2 * 0.0618, 2 * np.pi * 15000 / speed)
            / (1j * y + 1) ** 2
        )
        b.plot(v.real, v.imag, color=tone, lw=2)
    b.plot([0], [0], "+", color=INK, ms=13, mew=2)
    b.set(xlim=(-0.09, 0.27), ylim=(-0.32, 0.32))
    b.set_aspect("equal")
    a.set(xlim=(4000, 24000), ylim=(0, 14), xlabel="оберти за хвилину", ylabel="ширина різання, мм")
    return fig


@figure(
    f"{NODE}-rounding",
    node=NODE,
    caption="Полюси того самого фільтра після округлення коефіцієнтів до $B$ двійкових знаків. Суцільним (одним многочленом шостого степеня) фільтр виходить за одиничне коло навіть при $16$ знаках. Розбитий на три ланки другого порядку, він спокійний уже при $8$.",
)
def rounding(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.2), layout="constrained")
    a = signal.butter(6, 0.04)[1]
    parts = signal.butter(6, 0.04, output="sos")[:, 3:]
    true = np.roots(a)
    sets = (
        ("суцільний, 12 знаків", np.roots(G.rounded(a, 12))),
        ("суцільний, 16 знаків", np.roots(G.rounded(a, 16))),
        ("три ланки, 8 знаків", np.concatenate([np.roots(G.rounded(q, 8)) for q in parts])),
    )
    for ax, (name, poles) in zip(axes, sets, strict=True):
        ax.fill(CIRCLE.real, CIRCLE.imag, color="#e3e8e6", lw=0)
        ax.plot(CIRCLE.real, CIRCLE.imag, color=INK, lw=1.4)
        ax.plot(true.real, true.imag, "o", mfc="none", mec=GREY, ms=11, mew=1.8)
        bad = np.abs(poles) >= 1
        ax.plot(poles[~bad].real, poles[~bad].imag, "x", color=BLUE, ms=8, mew=2.2)
        ax.plot(poles[bad].real, poles[bad].imag, "x", color=RUST, ms=10, mew=2.8)
        ax.set_title(name, pad=9)
        _bare(ax, 0.34, 0.95 + 0j)
    return fig


@figure(
    f"{NODE}-outbreak",
    node=NODE,
    caption="Ліворуч: ланцюжки заражень, що почалися з одного завезеного випадку, при $R=0{,}75$. Праворуч: частка спалахів, не менших за заданий розмір; крапки — моделювання, лінії — ряд Лагранжа. Чим ближче $R$ до одиниці, тим важчий хвіст.",
)
def outbreak(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.0, 3.6), layout="constrained")
    rng = np.random.default_rng(11)
    x = 0.0
    for _ in range(22):
        row, level = [x], 0
        width = [x]
        while row and level < 14:
            kids = []
            for p in row:
                n = rng.poisson(0.75)
                for j in range(n):
                    q = p + (j - (n - 1) / 2) * 0.55 * 0.92**level + 0.12 * (level % 2)
                    a.plot([p, q], [-level, -level - 1], color=GREY, lw=1.1, zorder=1)
                    kids.append(q)
            a.plot(row, [-level] * len(row), "o", color=RUST if level == 0 else BLUE, ms=5)
            width += kids
            row, level = kids, level + 1
        x = max(width) + 0.8
    a.set_axis_off()
    n = np.arange(1, 4000)
    for rate, tone in ((0.5, GREEN), (0.75, BLUE), (0.9, RUST)):
        tail = 1 - np.concatenate([[0], np.cumsum(G.outbreak(rate, n))])[:-1]
        b.plot(n, tail, color=tone, lw=2, label=f"$R={rate}$".replace(".", "{,}"))
        s = np.sort(G.simulate_outbreaks(rate, 4000, 5000, rng))
        marks = np.unique(np.geomspace(1, 200, 14).astype(int))
        share = 1 - np.searchsorted(s, marks) / len(s)
        b.plot(marks[share > 0], share[share > 0], "o", color=tone, ms=5, mec=INK, mew=0.5)
    b.set(
        xscale="log",
        yscale="log",
        xlim=(0.9, 300),
        ylim=(5e-4, 1.3),
        xlabel="розмір спалаху",
        ylabel="частка не менших",
    )
    b.legend(frameon=False)
    return fig


@figure(
    f"{NODE}-forecast",
    node=NODE,
    caption="Десять років даних (крапки) і прогноз на два роки многочленами степенів $1$, $3$, $8$. Кожна лінія — той самий ряд з іншим випадковим шумом у $2\\%$. На відрізку даних усі добре згодні. За ним пучок розходиться у стільки разів, у скільки дозволяє многочлен Чебишова.",
)
def forecast(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 3.2), layout="constrained", sharey=True)
    t = np.linspace(0, 10, 41)
    trend = lambda s: 1 + 0.05 * s + 0.12 * np.sin(0.6 * s)  # noqa: E731
    s = np.linspace(0, 12, 300)
    rng = np.random.default_rng(4)
    for ax, degree, tone in zip(axes, (1, 3, 8), (GREEN, BLUE, RUST), strict=True):
        ax.axvspan(10, 12, color="#e3e8e6", lw=0)
        for _ in range(25):
            p = np.polynomial.Polynomial.fit(
                t, trend(t) + 0.02 * rng.standard_normal(t.size), degree, domain=[0, 10]
            )
            ax.plot(s, p(s), color=tone, lw=0.8, alpha=0.5)
        ax.plot(t, trend(t), "o", color=INK, ms=2.5)
        ax.set(xlim=(0, 12), ylim=(0.7, 2.3), xlabel="роки", title=f"степінь {degree}")
    return fig
