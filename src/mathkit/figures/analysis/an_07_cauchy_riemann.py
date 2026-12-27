"""Гл. VII §1 Шварца (с. 325–332) — умови Коші — Рімана: αz + βz̄, сітки, спряжена гармонічна;
крило Жуковського, рівень Ландау, карти Землі, відновлення фази."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import LineCollection
from matplotlib.colors import hsv_to_rgb

from mathkit.core import complex_diff as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.07.01"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


def _ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def _phase_image(z, top=None):
    """Комплексна картинка: відтінок — фаза, яскравість — модуль."""
    a = abs(z) / (top or abs(z).max())
    hue = (np.angle(z) / TAU) % 1
    return hsv_to_rgb(np.stack([hue, np.full(a.shape, 0.75), np.clip(a, 0, 1)], -1))


@figure(
    f"{NODE}-linear",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Будь-яке ℝ-лінійне відображення площини — це αz + βz̄. Поки β = 0, коло (сіре) переходить у коло: поворот і розтяг, кути між стрілками збережено. Доданок βz̄ крутиться назустріч і витягує коло в еліпс із півосями |α|+|β| та |α|−|β|. Коли |β| зрівнялося з |α|, усе сплющилося у відрізок, далі орієнтація обернулася.",
)
def linear(rng):
    alpha = 1.0 * np.exp(0.5j)
    t = np.linspace(0, TAU, 200)
    marks = np.arange(12) * TAU / 12
    fig = plt.figure(figsize=(7.6, 4.4))
    ax = fig.add_axes((0.0, 0.0, 0.62, 1.0))
    ax.set(xlim=(-2.35, 2.35), ylim=(-2.1, 2.1), aspect="equal")
    ax.set_axis_off()
    side = fig.add_axes((0.7, 0.2, 0.26, 0.62))
    b = np.linspace(0, 1.4, 50)
    side.plot(b, 1 + b, color=RUST, lw=2)
    side.plot(b, abs(1 - b), color=BLUE, lw=2)
    side.set(
        xlim=(0, 1.42),
        ylim=(0, 2.5),
        xticks=(0, 1),
        yticks=(0, 1, 2),
        xlabel=r"$|\beta|$, при $|\alpha|=1$",
        ylabel="півосі",
    )
    ax.plot(np.cos(t), np.sin(t), color=GREY, lw=1.2)
    arts = []

    def draw(k):
        for art in arts:
            art.remove()
        arts.clear()
        size = 1.4 * float(_ease(k / 38)) if k < 45 else 1.4 * float(_ease((60 - k) / 15))
        beta = size * np.exp(-0.3j)
        f = lambda z: alpha * z + beta * np.conj(z)  # noqa: E731
        w = f(np.exp(1j * t))
        flipped = size > 1
        arts.extend(ax.plot(w.real, w.imag, color=PURPLE if flipped else INK, lw=2.4, zorder=3))
        for j, a in enumerate(marks):
            p = f(np.exp(1j * a))
            arts.extend(
                ax.plot(
                    [0, p.real],
                    [0, p.imag],
                    color=plt.get_cmap("twilight_shifted")(j / 12),
                    lw=2.2,
                    zorder=2,
                )
            )
            arts.append(
                ax.scatter(
                    p.real,
                    p.imag,
                    s=26,
                    color=plt.get_cmap("twilight_shifted")(j / 12),
                    edgecolor=INK,
                    lw=0.5,
                    zorder=4,
                )
            )
        arts.extend(side.plot([size, size], [1 + size, abs(1 - size)], "o", color=INK, ms=6))
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-grid",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Площину деформують дві функції з однаково великим зсувом. Ліворуч z + ¼z² + 0,08z³ — ℂ-диференційовна: сітка гнеться, але малі кружечки лишаються кружечками, а кути прямими. Праворуч те саме, але зі спряженим z̄: кружечки стають еліпсами, а де-не-де сітка згортається. Умови Коші — Рімана — це рівно «кружечок у кружечок».",
)
def grid(rng):
    def bend(z):
        return 0.25 * z**2 + 0.08 * z**3

    lines = np.linspace(-1.2, 1.2, 13)
    s = np.linspace(-1.2, 1.2, 60)
    curves = [x + 1j * s for x in lines] + [s + 1j * y for y in lines]
    nodes = [complex(x, y) for x in np.linspace(-1, 1, 6) for y in np.linspace(-1, 1, 6)]
    ring = 0.075 * np.exp(1j * np.linspace(0, TAU, 30))
    fig = plt.figure(figsize=(8.4, 4.2))
    axes = [fig.add_axes((0, 0, 0.5, 1)), fig.add_axes((0.5, 0, 0.5, 1))]
    nets, dots = [], []
    for ax in axes:
        ax.set(xlim=(-2.15, 2.55), ylim=(-2.35, 2.35), aspect="equal")
        ax.set_axis_off()
        nets.append(
            ax.add_collection(LineCollection([], colors=[BLUE] * 13 + [GREEN] * 13, lw=1.3))
        )
        dots.append([ax.fill([0], [0], color=RUST, alpha=0.85, lw=0, zorder=3)[0] for _ in nodes])

    def draw(k):
        t = float(_ease(k / 25)) if k <= 34 else float(_ease((50 - k) / 16))
        for j in range(2):
            f = (
                (lambda z, t=t: z + t * bend(z))
                if j == 0
                else (lambda z, t=t: z + t * bend(np.conj(z)))
            )
            nets[j].set_segments([np.stack([f(c).real, f(c).imag], 1) for c in curves])
            for patch, a in zip(dots[j], nodes, strict=True):
                w = f(a + ring)
                patch.set_xy(np.stack([w.real, w.imag], 1))
        return []

    return FuncAnimation(fig, draw, frames=50)


@figure(
    f"{NODE}-conjugate",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Гармонічна функція ln|z| (ліворуч) на площині без нуля. Спряжена до неї — кут (праворуч). Йдемо по одному й тому самому колу: ліворуч повертаємося на ту саму висоту, праворуч кожен обхід піднімає на 2π. Однозначної спряженої функції тут немає, бо в області є дірка.",
)
def conjugate(rng):
    r, a = np.meshgrid(np.linspace(0.18, 1, 14), np.linspace(0, TAU, 61))
    fig = plt.figure(figsize=(8.4, 4.4))
    axes = [
        fig.add_axes((x, -0.12, 0.54, 1.24), projection="3d", computed_zorder=False)
        for x in (-0.03, 0.49)
    ]
    turns = 2.0
    r2, a2 = np.meshgrid(np.linspace(0.18, 1, 10), np.linspace(0, turns * TAU, 121))
    norm = lambda h: (h - h.min()) / np.ptp(h)  # noqa: E731
    low = np.log(r)
    surfaces = [(r, a, 0.62 * low + 0.55), (r2, a2, (a2 / (turns * TAU) - 0.5) * 2.1)]
    cmap = plt.get_cmap("cividis")
    for ax, (rr, aa, h) in zip(axes, surfaces, strict=True):
        ax.plot_surface(
            rr * np.cos(aa),
            rr * np.sin(aa),
            h,
            facecolors=cmap(norm(h)),
            alpha=0.8,
            lw=0.25,
            edgecolor="#ffffff55",
            shade=False,
            rstride=1,
            cstride=1,
            zorder=1,
        )
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1.05, 1.05))
        ax.set_box_aspect((1, 1, 1), zoom=1.2)
        ax.set_axis_off()
    s = np.linspace(0, turns * TAU, 200)
    trails = [ax.plot([], [], [], color=RUST, lw=2.6, zorder=5)[0] for ax in axes]
    heads = [ax.plot([], [], [], "o", color=RUST, ms=8, mec=INK, zorder=6)[0] for ax in axes]
    q = 0.62

    def draw(k):
        n = 2 + int(197 * min(k / 52, 1))
        x, y = q * np.cos(s[:n]), q * np.sin(s[:n])
        zs = (np.full(n, 0.62 * math.log(q) + 0.55), (s[:n] / (turns * TAU) - 0.5) * 2.1)
        for ax, tr, hd, z in zip(axes, trails, heads, zs, strict=True):
            tr.set_data_3d(x, y, z + 0.02)
            hd.set_data_3d(x[-1:], y[-1:], z[-1:] + 0.02)
            ax.view_init(32, 6 * k)
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-maps",
    node=NODE,
    caption="Три карти Землі й однакові кружечки, намальовані на глобусі. Меркатор: кружечки лишаються кружечками, хоч і ростуть до полюса; кути правильні. Рівнопроміжна карта (широта й довгота як є) і рівновелика: еліпси. Число поруч — |∂f/∂z̄| : |∂f/∂z| на широті 60°, міра спотворення кутів.",
)
def maps(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 4.4), layout="constrained")
    t = np.linspace(0, TAU, 60)
    for ax, name in zip(axes, ("mercator", "plate", "equal_area"), strict=True):
        f, _ = C.CYLINDERS[name]
        top = math.radians(78)
        for lat in np.radians(np.arange(-75, 76, 15)):
            ax.plot([-np.pi / 2, np.pi / 2], [f(lat)] * 2, color=GREY, lw=0.8)
        for lon in np.radians(np.arange(-90, 91, 30)):
            ax.plot([lon, lon], [float(f(-top)), float(f(top))], color=GREY, lw=0.8)
        for lat in np.radians((-60, -30, 0, 30, 60)):
            for lon in np.radians((-60, 0, 60)):
                k, h, _ = C.tissot(name, lat)
                ax.fill(
                    lon + 0.13 * k * np.cos(t),
                    float(f(lat)) + 0.13 * h * np.sin(t),
                    color=RUST,
                    alpha=0.8,
                    lw=0,
                )
        ax.set_xlabel(f"{C.tissot(name, math.pi / 3)[2]:.2f}".replace(".", ","), fontsize=15)
        ax.set(xticks=(), yticks=(), aspect="equal", ylim=(-2.35, 2.35))
        for side in ax.spines.values():
            side.set_visible(False)
    return fig


@figure(
    f"{NODE}-wing",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Повітря обтікає крило; кольорові смужки — частинки, які стартували одночасно. Над крилом вони летять швидше й далеко випереджають нижніх: розірвані половинки смужки вже не зустрінуться. Форму крила отримано з круга відображенням ζ + 1/ζ, а всю течію — з однієї ℂ-диференційовної функції.",
)
def wing(rng):
    w = C.Wing(attack=0.16)
    lanes = np.linspace(-3.0, 1.5, 100)
    dt = 0.035
    # одна смужка: рух від z = −4.2 вправо; решта — та сама зі зсувом у часі
    s = w.to_circle(-4.6 + 1j * lanes)
    track = [s]
    for _ in range(1, 330):
        s = w.drift(s, dt)
        track.append(s)
    track = np.array(track)
    track = track + 1 / track
    fig = plt.figure(figsize=(8.4, 3.9))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(-3.7, 3.9), ylim=(-1.75, 1.78), aspect="equal")
    ax.set_axis_off()
    body = w.outline()
    ax.fill(body.real, body.imag, color="#c9d0d6", ec=INK, lw=1.6, zorder=5)
    gap, count = 44, 8
    hue = plt.get_cmap("cividis")
    clouds = [ax.scatter([], [], s=8, lw=0, zorder=3) for _ in range(count)]

    def draw(k):
        shift = round(k / 45 * gap)
        for j, cloud in enumerate(clouds):
            n = shift + j * gap
            if n < len(track):
                cloud.set_offsets(np.stack([track[n].real, track[n].imag], 1))
                cloud.set_color(hue((lanes + 2.6) / 3.6))
        return []

    return FuncAnimation(fig, draw, frames=45)


@figure(
    f"{NODE}-landau",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Електрон у магнітному полі, найнижчий рівень енергії: хвильові функції zᵐ, помножені на гаусіан. Ліворуч модуль (яскравість) і фаза (колір) m-го стану — кільце, яке фаза обходить m разів. Праворуч сума густин станів від 0 до m: виростає плоский диск. Кожен стан займає однакову площу, і полиця не залежить від кількості електронів.",
)
def landau(rng):
    g = np.linspace(-8.6, 8.6, 260)
    x, y = np.meshgrid(g, g)
    z = x + 1j * y
    r = np.linspace(0, 8.6, 300)
    fig = plt.figure(figsize=(8.2, 4.1))
    left, right = fig.add_axes((0, 0, 0.5, 1)), fig.add_axes((0.6, 0.18, 0.36, 0.68))
    left.set_axis_off()
    image = left.imshow(
        np.zeros((260, 260, 3)),
        origin="lower",
        extent=(-8.6, 8.6, -8.6, 8.6),
        interpolation="bilinear",
    )
    right.axhline(1, color=GREY, lw=1.2)
    right.set(
        xlim=(0, 8.6),
        ylim=(0, 1.35),
        xlabel="відстань від центра, магнітних довжин",
        ylabel=r"густина, одиниць $\frac{eB}{h}$",
        yticks=(0, 1),
    )
    old = [right.plot([], [], color=BLUE, lw=1, alpha=0.35)[0] for _ in range(24)]
    (line,) = right.plot([], [], color=RUST, lw=2.6)
    total = np.cumsum([C.landau_density(m, r) for m in range(24)], axis=0) * TAU

    def draw(k):
        m = min(k, 23)
        amp = np.sqrt(C.landau_density(m, abs(z)))
        image.set_data(_phase_image(amp * np.exp(1j * m * np.angle(z)), amp.max()))
        for j, art in enumerate(old):
            art.set_data((r, C.landau_density(j, r) * TAU) if j <= m else ([], []))
        line.set_data(r, total[m])
        return []

    return FuncAnimation(fig, draw, frames=28)


@figure(
    f"{NODE}-retrieval",
    node=NODE,
    caption="Угорі ліворуч невідомий об'єкт: яскравість — прозорість, колір — зсув фази. Поруч один із восьми знімків, які бачить камера: сама інтенсивність, без фаз. Далі кроки спуску вздовж ∂L/∂z̄: початкове наближення, 60, 120 і 250 кроків. Відновлено і яскравість, і фазу.",
)
def retrieval(rng):
    y, x = np.mgrid[-1:1:64j, -1:1:64j]
    r, a = np.hypot(x, y), np.arctan2(y, x)
    arms = np.clip(np.cos(2 * a - 9 * r) * 1.4, 0, 1) * np.exp(-2.2 * r**2) + 0.9 * np.exp(
        -30 * r**2
    )
    x0 = arms * np.exp(1j * (4 * r + a))
    masks = C.coded_masks(rng, 8, x0.shape)
    shots = C.intensities(x0, masks)
    path = C.wirtinger_flow(masks, shots, 250, rng)
    fig, axes = plt.subplots(2, 3, figsize=(7.6, 5.1), layout="constrained")
    images = [_phase_image(x0), None] + [
        _phase_image(C.align(path[k], x0), abs(x0).max()) for k in (0, 60, 120, 250)
    ]
    for ax, im, name in zip(
        axes.flat,
        images,
        ("об'єкт", "знімок камери", "старт", "60 кроків", "120 кроків", "250 кроків"),
        strict=True,
    ):
        if im is None:
            ax.imshow(np.log1p(np.fft.fftshift(shots[0])), cmap="gray")
        else:
            ax.imshow(im)
        ax.set_title(name, fontsize=11)
        ax.set_axis_off()
    return fig
