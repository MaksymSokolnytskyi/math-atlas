"""Гл. VII §4 Шварца (с. 372–426) — кільця Лорана, істотна особливість, лишок на сфері Рімана,
розклади, кільцевий полімер, петля з затримкою, вихори, точка злиття частот."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap, LogNorm, hsv_to_rgb
from scipy.ndimage import map_coordinates

from mathkit.core import residues as R
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.07.04"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


def _ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


@figure(
    f"{NODE}-laurent",
    node=NODE,
    caption="Одна функція 1/((z − 1)(z − 2)), один центр 0 і три різні розклади за степенями z: у внутрішньому крузі, у кільці між полюсами й зовні. Показано похибку сум із 24 доданків: темне — мала. Кожен розклад працює лише у своєму кільці.",
)
def laurent(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.0), layout="constrained")
    x, y = np.meshgrid(np.linspace(-3.4, 3.4, 260), np.linspace(-3.4, 3.4, 260))
    z = x + 1j * y

    def f(w):
        return 1 / ((w - 1) * (w - 2))

    for ax, radius in zip(axes, (0.5, 1.45, 3.0), strict=True):
        orders = np.arange(-25, 25)
        c = R.laurent(f, 0, radius, orders, 512)
        c[np.abs(c) < 1e-9] = 0
        orders, c = orders[c != 0][:48], c[c != 0][:48]
        near = np.argsort(np.abs(orders))[: 48 if radius == 1.45 else 24]
        s = sum(c[k] * z ** float(orders[k]) for k in near)
        ax.imshow(
            np.clip(np.abs(s - f(z)), 1e-5, 1e3),
            extent=(-3.4, 3.4, -3.4, 3.4),
            origin="lower",
            cmap="cividis",
            norm=LogNorm(1e-5, 1e2),
        )
        t = np.linspace(0, TAU, 200)
        for r in (1, 2):
            ax.plot(r * np.cos(t), r * np.sin(t), color="white", lw=1.2, ls="--")
        ax.plot([1, 2], [0, 0], "x", color=RUST, ms=10, mew=3)
        ax.set_axis_off()
    return fig


def _phase(w: np.ndarray) -> np.ndarray:
    m = np.log2(np.maximum(np.abs(w), 1e-300))
    v = 0.72 + 0.28 * (m - np.floor(m))
    return hsv_to_rgb(np.dstack([(np.angle(w) / TAU) % 1, np.full(w.shape, 0.5), v]))


@figure(
    f"{NODE}-essential",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Наближаємося до особливої точки. Колір — аргумент значення, смуги — подвоєння модуля. Ліворуч полюс 1/z²: скільки не наближай, картина та сама. Праворуч істотна особливість exp(1/z): смуг дедалі більше, і в найменшому околі трапляються всі кольори й усі яскравості.",
)
def essential(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6), layout="constrained")
    u, v = np.meshgrid(np.linspace(-1, 1, 320), np.linspace(-1, 1, 320))
    unit = u + 1j * v
    blank = np.ones((320, 320, 3))
    images = [ax.imshow(blank, extent=(-1, 1, -1, 1), origin="lower") for ax in axes]
    for ax in axes:
        ax.set_axis_off()

    def draw(k):
        r = 1.6 * 0.2 ** (0.5 - 0.5 * np.cos(TAU * k / 120))
        z = r * unit
        images[0].set_data(_phase(0.09 / z**2))
        with np.errstate(over="ignore"):
            images[1].set_data(_phase(np.exp(np.clip((1 / z).real, -600, 600) + 1j * (1 / z).imag)))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-sphere",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Сфера Рімана: верхня точка — нескінченність. Контур (синій) розширюється, минає екватор і стискається навколо нескінченності. Полюси (іржаві) він не перетинає, тож інтеграл не змінюється. Його можна порахувати з будь-якого боку: за полюсами під контуром або за єдиною точкою над ним.",
)
def sphere(rng):
    fig = plt.figure(figsize=(4.8, 4.4))
    ax = fig.add_axes((-0.16, -0.18, 1.32, 1.36), projection="3d", computed_zorder=False)
    s, t = np.meshgrid(np.linspace(0, TAU, 49), np.linspace(0, np.pi, 25))
    ax.plot_surface(
        np.cos(s) * np.sin(t),
        np.sin(s) * np.sin(t),
        np.cos(t),
        color="#e9e4d4",
        alpha=0.45,
        shade=False,
        linewidth=0,
        rasterized=True,
    )
    ax.plot_wireframe(
        np.cos(s) * np.sin(t),
        np.sin(s) * np.sin(t),
        np.cos(t),
        rstride=4,
        cstride=6,
        color=GREY,
        lw=0.5,
    )

    def lift(z):
        d = np.abs(z) ** 2 + 1
        return np.array([2 * z.real / d, 2 * z.imag / d, (np.abs(z) ** 2 - 1) / d])

    poles = np.array([0.25 + 0.1j, -0.3 + 0.2j, 0.05 - 0.35j])
    pole_dots = ax.plot(*lift(poles), "o", color=RUST, ms=9)[0]
    top = ax.plot([0], [0], [1], "o", color=INK, ms=9)[0]
    a = np.linspace(0, TAU, 200)
    (back,) = ax.plot([], [], [], color=BLUE, lw=1.4, alpha=0.4)
    (front,) = ax.plot([], [], [], color=BLUE, lw=3.4)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=1.12)
    ax.set_axis_off()

    def draw(k):
        azim = -60 + 360 * k / 160
        ax.view_init(8, azim)
        r = math.exp(
            math.log(0.6) + (math.log(7) - math.log(0.6)) * (0.5 - 0.5 * np.cos(TAU * k / 160))
        )
        p = lift(r * np.exp(1j * a))
        e, z = np.radians(8), np.radians(azim)
        eye = np.array([np.cos(e) * np.cos(z), np.cos(e) * np.sin(z), np.sin(e)])
        near = eye @ p > 0
        back.set_data_3d(*p)
        front.set_data_3d(*np.where(near, p, np.nan))
        for dot, q in ((pole_dots, lift(poles)), (top, np.array([[0.0], [0], [1]]))):
            dot.set_alpha(1.0 if (eye @ q).mean() > 0 else 0.55)
        return []

    return FuncAnimation(fig, draw, frames=160)


@figure(
    f"{NODE}-expansions",
    node=NODE,
    caption="Ліворуч: котангенс (чорний) збирають із його полюсів: один доданок (сірий), три (синій), двадцять (іржавий). Праворуч: синус (чорний) збирають із його нулів: добуток із двох, шести й сорока множників. Поблизу нуля вистачає кількох.",
)
def expansions(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.6, 3.2), layout="constrained")
    x = np.linspace(-2.5, 2.5, 2001) + 1e-9
    exact = np.pi / np.tan(np.pi * x)
    for terms, colour in ((0, GREY), (1, BLUE), (10, RUST)):
        s = R.cot_sum(x, terms)
        left.plot(x, np.where(np.abs(s) < 14, s, np.nan), color=colour, lw=2)
    left.plot(x, np.where(np.abs(exact) < 14, exact, np.nan), color=INK, lw=1.2)
    left.set(ylim=(-10, 10), xlim=(-2.5, 2.5), xlabel="$z$", ylabel=r"$\pi\,\mathrm{ctg}\,\pi z$")
    x = np.linspace(0, 4, 800)
    for terms, colour in ((1, GREY), (3, BLUE), (20, RUST)):
        right.plot(x, R.sin_product(x, terms), color=colour, lw=2)
    right.plot(x, np.sin(np.pi * x), color=INK, lw=1.2)
    right.set(ylim=(-2, 2), xlim=(0, 4), xlabel="$z$", ylabel=r"$\sin\pi z$")
    return fig


@figure(
    f"{NODE}-beads",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Протон у зв'язку O–H за кімнатної температури як кільце з 32 намистин, з'єднаних пружинами. Сірий кружок — розмах, який мала б одна класична частинка. Кільце тремтить і займає значно більше місця: це квантова невизначеність.",
)
def beads(rng):
    fig, ax = plt.subplots(figsize=(4.6, 4.0), layout="constrained")
    theta, count = 16.3, 32
    keys = np.stack([R.ring_sample(theta, count, 9, rng) for _ in range(2)], -1)
    keys = np.concatenate([keys, keys[:1]])
    a = np.linspace(0, TAU, 100)
    ax.fill(np.cos(a), np.sin(a), color="#dedbd0")
    (line,) = ax.plot([], [], "-", color=BLUE, lw=1.3)
    (dots,) = ax.plot([], [], "o", color=RUST, ms=7)
    ax.set(xlim=(-9.5, 9.5), ylim=(-8.3, 8.3), aspect="equal")
    ax.set_axis_off()

    def draw(k):
        i, f = divmod(k / 14, 1)
        c, s = np.cos(np.pi / 2 * f), np.sin(np.pi / 2 * f)
        p = c * keys[int(i)] + s * keys[int(i) + 1]
        line.set_data(*np.vstack([p, p[:1]]).T)
        dots.set_data(*p.T)
        return []

    return FuncAnimation(fig, draw, frames=126)


@figure(
    f"{NODE}-energy",
    node=NODE,
    caption="Середня енергія осцилятора (в одиницях кванта) залежно від температури. Сіра пряма — класична теорія, чорна крива — квантова: внизу вона виходить на половину кванта. Кольорові — кільця з 2, 8 і 32 намистин. Пунктир — зв'язок O–H за кімнатної температури.",
)
def energy(rng):
    fig, ax = plt.subplots(figsize=(6.2, 3.4), layout="constrained")
    t = np.linspace(0.01, 0.8, 300)
    ax.plot(t, t, color=GREY, lw=2)
    for n, colour in ((2, GREEN), (8, BLUE), (32, RUST)):
        ax.plot(t, [u * R.ring_energy(1 / u, n) for u in t], color=colour, lw=2)
    ax.plot(t, [u * R.quantum_energy(1 / u) for u in t], color=INK, lw=1.6)
    ax.axvline(1 / 16.3, color=INK, lw=1, ls=":")
    ax.set(
        xlim=(0, 0.8),
        ylim=(0, 0.95),
        xlabel="температура $kT/\\hbar\\omega$",
        ylabel="енергія $/\\hbar\\omega$",
    )
    return fig


@figure(
    f"{NODE}-howl",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Ліворуч: крива підсилення за один обхід, коли частота пробігає всі значення; гучність поступово зростає. Праворуч: корені рівняння. Щойно петля кривої охоплює одиницю (чорна точка), пара коренів переходить у праву половину, і з'являється свист на новій частоті.",
)
def howl(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.0, 3.7), layout="constrained")
    centre, delay = 1000 * np.pi, 0.01
    w = np.linspace(0, 6 * centre, 6000)
    base = R.loop_gain(1j * w, 1.0, delay, centre, centre)
    (curve,) = left.plot([], [], color=BLUE, lw=1.1)
    left.plot(1, 0, "o", color=INK, ms=8, zorder=5)
    left.set(xlim=(-1.75, 1.75), ylim=(-1.75, 1.75), aspect="equal")
    left.set_axis_off()
    right.axvline(0, color=INK, lw=1)
    right.axvspan(0, 80, color="#f3e3da", lw=0)
    (stable,) = right.plot([], [], "o", color=BLUE, ms=8)
    (bad,) = right.plot([], [], "o", color=RUST, ms=9)
    right.set(
        xlim=(-80, 80), ylim=(150, 950), xlabel="швидкість наростання, 1/с", ylabel="частота, Гц"
    )

    def draw(k):
        gain = 1.15 - 0.5 * np.cos(TAU * k / 130)
        curve.set_data((gain * base).real, (gain * base).imag)
        roots = np.array(
            [_newton(1j * TAU * f0, gain, delay, centre) for f0 in range(200, 1000, 100)]
        )
        out = roots.real > 0
        stable.set_data(roots.real[~out], roots.imag[~out] / TAU)
        bad.set_data(roots.real[out], roots.imag[out] / TAU)
        return []

    return FuncAnimation(fig, draw, frames=130)


def _newton(s, gain, delay, centre):
    for _ in range(40):
        s = s + (1 - R.loop_gain(s, gain, delay, centre, centre)) / R.loop_slope(
            s, gain, delay, centre, centre
        )
    return s


@figure(
    f"{NODE}-pairing",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Межа двох потоків, що ковзають один по одному, — ряд однакових вихорів (чорні). Їх ледь зсунуто по черзі вгору й униз. Зсув наростає, сусіди закручуються один навколо одного, і шари рідини (кольори) намотуються в рулони.",
)
def pairing(rng):
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.set_position((0, 0, 1, 1))
    n, shape = 4, (161, 320)
    cores = np.arange(n) + 0.0 + 1j * 0.02 * (-1.0) ** np.arange(n)
    x, y = np.meshgrid(np.arange(shape[1]) * n / shape[1], np.linspace(-1.05, 1.05, shape[0]))
    grid, dye = (x + 1j * y).ravel(), np.tanh(y / 0.03)
    history = [(cores, dye)]
    for _ in range(119):
        for _ in range(3):
            cores = R.vortex_step(cores, n, np.ones(n), n, 0.018)
        back = np.concatenate([cores, grid])
        for _ in range(3):
            back = R.vortex_step(back, n, np.ones(n), n, -0.018)
        q = back[n:]
        # фарба в точці — така, якою була там, звідки прийшла рідина
        rows = np.clip((q.imag + 1.05) / 2.1, 0, 1) * (shape[0] - 1)
        columns = np.mod(q.real, n) * shape[1] / n
        padded = np.concatenate([dye[:, -4:], dye, dye[:, :4]], axis=1)
        dye = map_coordinates(padded, [rows, columns + 4], order=1).reshape(shape)
        history.append((cores, dye))
    shades = LinearSegmentedColormap.from_list("dye", ["#dfb79a", "#fbfaf5", BLUE])
    image = ax.imshow(dye, extent=(0, n, -1.05, 1.05), origin="lower", cmap=shades, vmin=-1, vmax=1)
    (dots,) = ax.plot([], [], "o", color=INK, ms=8)
    ax.set(xlim=(0, n), ylim=(-1, 1), aspect="auto")
    ax.set_axis_off()

    def draw(k):
        c, d = history[k]
        image.set_data(np.roll(d, shape[1] // 8, axis=1))
        dots.set_data(np.mod(c.real + 0.5, n), c.imag)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-street",
    node=NODE,
    caption="Ліворуч: доріжка Кармана — два ряди вихорів протилежного знаку й лінії течії між ними. Праворуч: як швидко розвалюється доріжка залежно від відношення відстані між рядами до кроку. Є єдина точка, де збурення не наростає: 0.281.",
)
def street(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(8.8, 3.1), layout="constrained", width_ratios=(1.35, 1)
    )
    z, s = R.street(4, 0.281)
    x, y = np.meshgrid(np.linspace(-0.3, 3.7, 240), np.linspace(-0.75, 0.75, 90))
    w = R.vortex_velocity(x + 1j * y, z, s, 4)
    left.streamplot(x, y, w.real, -w.imag, color=GREY, density=1.5, linewidth=0.8, arrowsize=0.7)
    for sign, colour in ((-1, BLUE), (1, RUST)):
        c = np.concatenate([z[s == sign] + d for d in (-4, 0, 4)])
        left.plot(c.real, c.imag, "o", color=colour, ms=10)
    left.set(xlim=(-0.3, 3.7), ylim=(-0.75, 0.75), aspect="equal")
    left.set_axis_off()
    b = np.linspace(0, 0.8, 300)
    right.plot(b, R.street_rate(b), color=INK, lw=2.2)
    best = math.acosh(math.sqrt(2)) / np.pi
    right.plot(best, 0, "o", color=RUST, ms=9, clip_on=False, zorder=5)
    right.set(xlim=(0, 0.8), ylim=(0, 0.85), xlabel="відношення $b/a$", ylabel="швидкість розпаду")
    return fig


@figure(
    f"{NODE}-swap",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Частоти двох зв'язаних резонаторів над площиною (розстроювання, втрати). Обходимо один раз точку злиття (чорна): мода, що стартувала як висока (іржава), стає низькою, і навпаки. Щоб усе повернулося, треба обійти двічі.",
)
def swap(rng):
    fig = plt.figure(figsize=(5.2, 4.4))
    ax = fig.add_axes((-0.12, -0.14, 1.24, 1.28), projection="3d", computed_zorder=False)
    r, t = np.meshgrid(np.linspace(0, 0.95, 24), np.linspace(-np.pi / 2, 1.5 * np.pi, 97))
    d, g = 2 * r * np.cos(t), 1 + r * np.sin(t)
    sheet = np.sqrt(R.pair_modes(d, g))
    top = np.abs(sheet.real)
    for h, colour in ((top, "#e6c3ac"), (-top, "#b9cbe0")):
        ax.plot_surface(d, g, h, color=colour, alpha=0.5, shade=False, linewidth=0, rasterized=True)
    turns = np.linspace(0, 2 * TAU, 401) + 0.5 * np.pi / 2
    pd, pg = 2 * 0.6 * np.cos(turns), 1 + 0.6 * np.sin(turns)
    branch = R.follow(R.pair_modes(pd, pg))
    ax.plot([0, 0], [1, 1], [0, 0], "o", color=INK, ms=8)
    lines = [ax.plot([], [], [], color=c, lw=3)[0] for c in (RUST, BLUE)]
    dots = [ax.plot([], [], [], "o", color=c, ms=11)[0] for c in (RUST, BLUE)]
    ax.set(xlim=(-1.9, 1.9), ylim=(0.05, 1.95), zlim=(-1.3, 1.3))
    ax.set_box_aspect((1.2, 1.2, 1), zoom=1.05)
    ax.set_axis_off()

    def draw(k):
        i = round(200 * _ease(k / 110)) if k < 120 else 200 + round(200 * _ease((k - 120) / 110))
        ax.view_init(24, -62 + 25 * np.sin(TAU * k / 240))
        first = max(0, i - 90)
        for sign, line, dot in zip((1, -1), lines, dots, strict=True):
            h = sign * branch.real
            line.set_data_3d(pd[first : i + 1], pg[first : i + 1], h[first : i + 1])
            dot.set_data_3d([pd[i]], [pg[i]], [h[i]])
        return []

    return FuncAnimation(fig, draw, frames=240)
