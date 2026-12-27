"""§VII.6 Шварца (с. 455–501) — рівностепенева неперервність, теорема Монтеля, тощі множини,
код кривої, різницева схема, басейни методу Ньютона, корені многочленів із ±1."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap, hsv_to_rgb

from mathkit.core import function_families as F
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.07.06"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


@figure(
    f"{NODE}-family",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Смужка однакової ширини їде вздовж осі; коробка показує, наскільки в ній змінюються функції сім'ї. Ліворуч нахили обмежені разом, і коробка всюди невисока — сім'я рівностепенево неперервна. Праворуч $\\sin nx$: кожна функція неперервна, але коробка завжди на всю висоту.",
)
def family(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.0), layout="constrained")
    x = np.linspace(0, TAU, 700)
    calm = np.array(
        [0.75 * np.sin(x + c) + 0.12 * np.sin(2 * x + 3 * c) for c in np.linspace(0, 2.4, 9)]
    )
    wild = np.array([np.sin(n * x) for n in range(1, 16)])
    boxes = []
    for ax, rows, tone in zip(axes, (calm, wild), (BLUE, RUST), strict=True):
        for row in rows:
            ax.plot(x, row, color=tone, lw=0.9, alpha=0.65)
        boxes.append(
            ax.add_patch(
                plt.Rectangle((0, 0), 0.5, 0, fc=GOLD, ec=INK, alpha=0.55, lw=1.4, zorder=5)
            )
        )
        ax.set(xlim=(0, TAU), ylim=(-1.15, 1.15), xticks=[], yticks=[])

    def draw(k):
        a = (TAU - 0.5) * (0.5 - 0.5 * np.cos(TAU * k / 120))
        window = (x >= a) & (x <= a + 0.5)
        for box, rows in zip(boxes, (calm, wild), strict=True):
            part = rows[:, window]
            i = np.argmax(np.ptp(part, axis=1))
            box.set_bounds(a, part[i].min(), 0.5, np.ptp(part[i]))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-powers",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Сім'я голоморфних функцій, обмежених одиницею: $\\left(\\frac{z-a}{1-az}\\right)^2$. Колір — аргумент, темне — близько до нуля. Коли $a$ підходить до краю, усередині пунктирного кола функція стає сталою, а весь рух збирається біля однієї точки межі. Монтель обіцяє збіжність лише на компактах усередині.",
)
def powers(rng):
    fig = plt.figure(figsize=(4.2, 4.2))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_axis_off()
    x, y = np.meshgrid(np.linspace(-1.04, 1.04, 420), np.linspace(-1.04, 1.04, 420))
    z = x + 1j * y
    inside = np.clip((1 - abs(z)) * 120, 0, 1)[..., None]
    image = ax.imshow(np.zeros((420, 420, 3)), extent=(-1.04, 1.04, -1.04, 1.04), origin="lower")
    ring = np.linspace(0, TAU, 200)
    ax.plot(0.6 * np.cos(ring), 0.6 * np.sin(ring), color="white", lw=1.6, ls="--")
    paper = np.array([0.984, 0.980, 0.961])

    def draw(k):
        a = np.tanh(2.6 * np.sin(np.pi * k / 100) ** 2)
        w = ((z - a) / (1 - a * z)) ** 2
        hue = np.angle(w) / TAU % 1
        colour = hsv_to_rgb(
            np.stack([hue, 0.55 + 0 * hue, 0.12 + 0.8 * np.clip(abs(w), 0, 1) ** 0.6], -1)
        )
        image.set_data(inside * colour + (1 - inside) * paper)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-category",
    node=NODE,
    caption="Кожне раціональне число відрізка накрито інтервалом, і в кожному рядку інтервали вдвічі коротші. Кожен рядок — відкрита щільна множина. Їхній перетин для Бера — «майже все», а для довжини — ніщо: сума довжин прямує до нуля.",
)
def category(rng):
    fig, ax = plt.subplots(figsize=(7.6, 2.8), layout="constrained")
    points = [p / q for q in range(1, 60) for p in range(q + 1) if np.gcd(p, q) == 1]
    for row in range(6):
        eps = 0.5**row
        for n, a in enumerate(points[:400]):
            half = max(eps / 2 ** (n + 2), 0.0004)
            ax.fill_between(
                [max(a - half, 0), min(a + half, 1)], -row - 0.36, -row + 0.36, color=RUST, lw=0
            )
        ax.text(1.015, -row, f"$\\leq {2 * eps:.3g}$", va="center", fontsize=10)
    ax.text(1.015, 0.62, "довжина", fontsize=9)
    ax.set(xlim=(0, 1.1), ylim=(-5.5, 0.9))
    ax.set_axis_off()
    return fig


def _day():
    t = np.linspace(0, 1, 2401)
    f = 0.9 * np.sin(TAU * t) + 0.35 * np.sin(3 * TAU * t + 1) + 0.12 * np.sin(8 * TAU * t)
    f = f - f[0]
    return t, f, np.abs(np.gradient(f, t)).max()


@figure(
    f"{NODE}-bits",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Синя крива довільна, відомо лише найбільшу швидкість зміни. На кожному кроці записуємо один біт: у якій половині коридору вона зараз — у верхній чи в нижній. Іржава ламана відновлена лише за бітами і ніколи не відходить від кривої далі, ніж на ширину смуги.",
)
def bits(rng):
    t, f, rate = _day()
    count = 96
    eps = rate / count
    nodes = np.linspace(0, 1, count + 1)
    code = F.follow(np.interp(nodes[1:], t, f), eps)
    path = F.replay(code, eps)
    fig, (ax, low) = plt.subplots(
        2, 1, figsize=(7.4, 3.7), layout="constrained", height_ratios=(9, 1)
    )
    ax.plot(t, f, color=BLUE, lw=2.6)
    (line,) = ax.plot([], [], color=RUST, lw=1.8)
    band = [ax.fill_between([0], [0], [0], color=GOLD, alpha=0.35, lw=0)]
    ax.set(xlim=(0, 1), ylim=(f.min() - 0.35, f.max() + 0.35), xticks=[], yticks=[])
    cells = low.imshow(
        np.zeros((1, count)),
        extent=(0, 1, 0, 1),
        aspect="auto",
        vmin=-1,
        vmax=1,
        cmap=LinearSegmentedColormap.from_list("b", [BLUE, PAPER, RUST]),
    )
    low.set(xticks=[], yticks=[])

    def draw(k):
        m = min(k + 1, count)
        line.set_data(nodes[: m + 1], path[: m + 1])
        band[0].remove()
        band[0] = ax.fill_between(
            nodes[: m + 1], path[: m + 1] - eps, path[: m + 1] + eps, color=GOLD, alpha=0.35, lw=0
        )
        cells.set_data(np.where(np.arange(count) < m, code, 0)[None])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-courant",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Одна схема для хвилі, що їде праворуч. Угорі крок за часом малий: форма трохи розмивається. Посередині й унизу крок на чверть більший за допустимий. Гладка хвиля ще їде правильно, а хвиля з кутом вибухає.",
)
def courant(rng):
    fig, axes = plt.subplots(3, 1, figsize=(6.4, 4.8), layout="constrained")
    n = 100
    x = np.arange(n) / n

    def smooth(s):
        return np.exp(np.cos(TAU * (s - 0.3)) - 1)

    def corner(s):
        return np.maximum(0, 1 - 5 * np.abs((s - 0.3 + 0.5) % 1 - 0.5))

    rows = ((corner, 0.8, BLUE), (smooth, 1.25, GREEN), (corner, 1.25, RUST))
    lines = []
    for ax, (_, _, tone) in zip(axes, rows, strict=True):
        exact = ax.plot([], [], color=GREY, lw=4)[0]
        lines.append((exact, ax.plot([], [], color=tone, lw=1.8)[0]))
        ax.set(xlim=(0, 1), ylim=(-0.6, 1.6), xticks=[], yticks=[])

    def draw(k):
        t = 0.4 * min(k / 64, 1)
        for (exact, line), (shape, ratio, _) in zip(lines, rows, strict=True):
            steps = round(t * n / ratio)
            exact.set_data(x, shape(x - steps * ratio / n))
            line.set_data(x, F.upwind(shape(x), ratio, steps))
        return []

    return FuncAnimation(fig, draw, frames=84)


def _basins(centre, half, size):
    side = np.linspace(-half, half, size)
    x, y = np.meshgrid(side, side)
    root, time = F.newton_basin(centre + x + 1j * y, 40)
    tones = np.array(
        [[0.184, 0.365, 0.541], [0.639, 0.318, 0.169], [0.358, 0.486, 0.226], [0.1, 0.1, 0.1]]
    )
    light = 0.62 + 0.38 * np.cos(0.55 * time)[..., None]
    return np.clip(tones[root] * light + (1 - light) * 0.93, 0, 1)


@figure(
    f"{NODE}-basins",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Колір точки показує, до котрого з трьох коренів рівняння $z^3=1$ приведе метод Ньютона. Праворуч — занурення в точку межі, позначену білим кільцем. Скільки не наближай, поруч є всі три кольори.",
)
def basins(rng):
    fig = plt.figure(figsize=(7.4, 3.6))
    left, right = fig.add_axes((0.005, 0.02, 0.485, 0.96)), fig.add_axes((0.51, 0.02, 0.485, 0.96))
    centre = -(0.5 ** (1 / 3))
    left.imshow(_basins(0, 1.6, 420), extent=(-1.6, 1.6, -1.6, 1.6), origin="lower")
    left.plot([centre], [0], "o", mfc="none", mec="white", ms=11, mew=2)
    image = right.imshow(_basins(centre, 0.01, 330), origin="lower")
    for ax in (left, right):
        ax.set_axis_off()

    def draw(k):
        image.set_data(_basins(centre, 0.004 * 1.5 ** (-2 * k / 60), 330))
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-littlewood",
    node=NODE,
    caption="Усі корені всіх $65\\,536$ многочленів степеня 16 з коефіцієнтами $\\pm1$. Чим яскравіше, тим більше коренів. Вони тиснуться до одиничного кола, а ближче ніж $\\frac12$ до центра немає жодного.",
)
def littlewood(rng):
    fig = plt.figure(figsize=(5.2, 5.2))
    ax = fig.add_axes((0, 0, 1, 1))
    z = F.sign_roots(16).ravel()
    side = np.linspace(-1.75, 1.75, 701)
    count = np.histogram2d(z.imag, z.real, bins=[side, side])[0]
    glow = LinearSegmentedColormap.from_list("glow", ["#0d1420", BLUE, GOLD, "#fff7dd"])
    ax.imshow(
        np.log1p(count),
        extent=(-1.75, 1.75, -1.75, 1.75),
        origin="lower",
        cmap=glow,
        vmax=np.log1p(np.quantile(count[count > 0], 0.99)),
    )
    ax.set_axis_off()
    return fig
