"""Шабат, ч. 1, §9 — ріманові поверхні: розгортання поверхні кореня, арксинус, циліндр і тор, періоди sn;
тінь екрана, маятник в уявному часі, мозаїка на торі, клітини-ґратки."""

from __future__ import annotations

import colorsys

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import hsv_to_rgb
from scipy.special import ellipj, ellipk

from mathkit.core import riemann_surfaces as R
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.03.09"
GREY = "#bbbbbb"
PALE = "#e6e1d3"


def _ease(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def _paint(angle, light=0.63, rich=0.42):
    hue = (np.asarray(angle) / (2 * np.pi)) % 1
    return np.array([colorsys.hls_to_rgb(t, light, rich) for t in hue.ravel()]).reshape(
        *hue.shape, 3
    )


PLAIN = {"rstride": 1, "cstride": 1, "lw": 0, "antialiased": False, "shade": False}


@figure(
    f"{NODE}-unfold",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Поверхня кореня — це просто площина $w$, яку вкладено у простір інакше. Плоский круг $|w|\\leq1$ згортається так, щоб над кожною точкою $z=w^2$ опинилися обидва її корені. Лінія самоперетину — вада тривимірного простору: у самій поверхні її немає.",
)
def unfold(rng):
    fig = plt.figure(figsize=(6.4, 4.8), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    p, r = np.meshgrid(np.linspace(0, 2 * np.pi, 145), np.linspace(0, 1, 14))
    w = r * np.exp(1j * p)
    paint = _paint(p)

    def draw(k):
        ax.clear()
        s = _ease((k - 8) / 60) if k < 90 else 1 - _ease((k - 128) / 26)
        z = (1 - s) * w + s * w * w
        ax.plot_surface(z.real, z.imag, s * 0.75 * w.real, facecolors=paint, **PLAIN)
        for q in (3, 7, 10, 13):
            ax.plot(
                z.real[q], z.imag[q], s * 0.75 * w.real[q] + 0.004, color=INK, lw=0.7, alpha=0.6
            )
        ax.set(xlim=(-0.9, 0.9), ylim=(-0.9, 0.9), zlim=(-0.7, 0.7))
        ax.set_box_aspect((1, 1, 0.78))
        ax.set_axis_off()
        ax.view_init(30, -65 + 2.4 * k)
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-arcsine",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Поверхня арксинуса: над точкою $z$ відкладено $\\operatorname{Re}w$, де $\\sin w=z$. Листів нескінченно багато (показано чотири). Сусідні з'єднано по черзі: через розріз праворуч від $1$, потім ліворуч від $-1$, як сходи, що звертають то в один бік, то в другий.",
)
def arcsine(rng):
    fig = plt.figure(figsize=(5.8, 5.6), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    for k in range(4):
        x, y = np.meshgrid(
            np.linspace(-np.pi / 2, np.pi / 2, 60) + k * np.pi, np.linspace(-1.35, 1.35, 60)
        )
        z = np.sin(x + 1j * y)
        tone = colorsys.hls_to_rgb((0.58 + 0.5 * k * 0.33) % 1, 0.68, 0.45)
        ax.plot_surface(
            z.real,
            z.imag,
            x,
            color=tone,
            alpha=0.9,
            rstride=2,
            cstride=2,
            lw=0.15,
            edgecolor="#555555",
        )
    for k in range(5):
        ax.plot([(-1) ** (k + 1)], [0], [-np.pi / 2 + k * np.pi], "o", color=INK, ms=6, zorder=10)
    ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-np.pi / 2, 3.5 * np.pi))
    ax.set_box_aspect((1, 1, 1.25))
    ax.set_axis_off()
    ax.view_init(18, -70)
    return spin(fig, frames=100, sweep=360)


@figure(
    f"{NODE}-rolling",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Ототожнюємо точки, що відрізняються на період. Один період склеює дві сторони прямокутника в циліндр (на ньому живе $e^z$), два періоди — всі чотири сторони в тор (на ньому живуть еліптичні функції).",
)
def rolling(rng):
    fig = plt.figure(figsize=(6.4, 4.8), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    u, v = np.meshgrid(np.linspace(-np.pi, np.pi, 90), np.linspace(-np.pi, np.pi, 45))
    paint = _paint(u, 0.68, 0.45)
    paint[(np.arange(45) // 5) % 2 == 0] *= 0.86
    small = 0.42

    def roll(t, bend, radius):
        """Відрізок [−π, π]·radius, зігнутий у дугу; bend = 1 — повне коло."""
        if bend < 1e-3:
            return radius * t, 0 * t
        return radius / bend * np.sin(bend * t), radius / bend * (1 - np.cos(bend * t))

    def draw(k):
        ax.clear()
        a, b = _ease((k - 6) / 40), _ease((k - 58) / 50)
        if k > 125:
            a, b = 1 - _ease((k - 138) / 14), 1 - _ease((k - 125) / 14)
        y, h = roll(v, a, small)
        h = h - small * a  # вісь трубки на висоті 0
        x, back = roll(u, b, 1.0)
        # згинаємо вісь трубки в площині (x, y); y відлічуємо від осі
        angle = b * u
        px, py = x - y * np.sin(angle), back + y * np.cos(angle)
        ax.plot_surface(px, py - b, h, facecolors=paint, **PLAIN)
        size = 2.5 - 1.25 * b
        ax.set(xlim=(-size, size), ylim=(-size, size), zlim=(-size * 0.7, size * 0.7))
        ax.set_box_aspect((1, 1, 0.7))
        ax.set_axis_off()
        ax.view_init(34, -62 + 0.4 * k)
        return []

    return FuncAnimation(fig, draw, frames=154)


@figure(
    f"{NODE}-periods",
    node=NODE,
    caption="Еліптичний синус на площині; колір — аргумент. Чорним обведено прямокутник періодів $4K\\times2K'$. У ньому *два* нулі (кружечки) і *два* полюси (квадрати), тож кожне значення функція набуває двічі. Однолиста вона лише на половині прямокутника.",
)
def periods(rng):
    fig, ax = plt.subplots(figsize=(8.0, 4.0), layout="constrained")
    m = 0.5
    a, b = ellipk(m), ellipk(1 - m)
    x = np.linspace(-1.4 * a, 5.4 * a, 760)
    y = np.linspace(-0.55 * b, 2.75 * b, 380)
    with np.errstate(all="ignore"):
        w = R.jacobi_sn(x + 1j * y[::-1, None], m)
    level = np.log2(np.abs(w) + 1e-12) % 1
    rgb = hsv_to_rgb(
        np.stack([np.angle(w) / (2 * np.pi) % 1, np.full(w.shape, 0.42), 0.76 + 0.22 * level], -1)
    )
    ax.imshow(np.nan_to_num(rgb), extent=(x[0], x[-1], y[0], y[-1]), interpolation="bilinear")
    low = -0.25 * b
    ax.plot(
        np.array([-1, 3, 3, -1, -1]) * a, low + np.array([0, 0, 2, 2, 0]) * b, color=INK, lw=2.6
    )
    ax.plot([a, a], [low, low + 2 * b], color=INK, lw=1.4, ls="--")
    for n in range(-1, 6):
        for j in (0, 1, 2):
            if n % 2 == 0:
                ax.plot(
                    [n * a],
                    [j * b],
                    "o" if j % 2 == 0 else "s",
                    color="white",
                    mec=INK,
                    ms=8,
                    mew=1.6,
                )
    ax.set(xlim=(x[0], x[-1]), ylim=(y[0], y[-1]))
    ax.set_xticks([-a, 0, a, 2 * a, 3 * a], ["$-K$", "$0$", "$K$", "$2K$", "$3K$"])
    ax.set_yticks([0, b, 2 * b], ["$0$", "$iK'$", "$2iK'$"])
    return fig


@figure(
    f"{NODE}-screen",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Звук трьохсот герц натрапляє на стіну (чорна). Точний розв'язок Зоммерфельда: хвиля живе на поверхні $\\sqrt z$ з точкою розгалуження на краю стіни. За стіною тінь, але не повна: край світиться, як окреме джерело.",
)
def screen(rng):
    fig, ax = plt.subplots(figsize=(7.2, 4.6), layout="constrained")
    k = 2 * np.pi * 300 / 343
    x, y = np.meshgrid(np.linspace(-6, 10, 420), np.linspace(-6, 4, 262))
    r, angle = (
        np.hypot(x, y),
        np.arctan2(-x, -y) % (2 * np.pi),
    )  # 0 — униз уздовж стіни, проти руху до джерела
    field = R.behind_screen(k, r, angle, np.pi / 2)
    image = ax.imshow(
        field.real,
        extent=(-6, 10, -6, 4),
        origin="lower",
        cmap="RdBu_r",
        vmin=-1.7,
        vmax=1.7,
        interpolation="bilinear",
    )
    ax.plot([0, 0], [-6, 0], color=INK, lw=6, solid_capstyle="round")
    ax.set(xlabel="м", ylabel="висота над краєм стіни, м")

    def draw(j):
        image.set_data((field * np.exp(-2j * np.pi * j / 24)).real)
        return []

    return FuncAnimation(fig, draw, frames=24)


@figure(
    f"{NODE}-pendulum",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Той самий маятник, відпущений з кута $150$ градусів. Синій — у звичайному часі. Іржавий — розв'язок уздовж уявної осі часу: він поводиться так, ніби сила тяжіння діє вгору, і гойдається навколо верхньої точки. Праворуч обидва кути як функції часу.",
)
def pendulum(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(8.8, 3.9), layout="constrained", width_ratios=(1, 1.7)
    )
    alpha = np.radians(150)
    real, _ = R.pendulum_periods(alpha)
    m = np.sin(alpha / 2) ** 2
    t = np.linspace(0, 2 * real, 281)

    def angle(s, q):
        _, cn, dn, _ = ellipj(s, q)
        return 2 * np.arcsin(np.sqrt(q) * cn / dn)

    first, second = angle(t, m), np.pi - angle(t, 1 - m)
    a.plot([0], [0], "o", color=INK, ms=6, zorder=5)
    c = np.linspace(0, 2 * np.pi, 100)
    a.plot(np.cos(c), np.sin(c), color=GREY, lw=0.8)
    a.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25))
    a.set_aspect("equal")
    a.set_axis_off()
    rods = [
        a.plot([], [], "-o", color=tone, lw=3, ms=11, markevery=[1])[0] for tone in (BLUE, RUST)
    ]
    b.axhline(180, color=GREY, lw=1, ls="--")
    b.plot(t, np.degrees(first), color=BLUE, lw=2.2)
    b.plot(t, np.degrees(second), color=RUST, lw=2.2)
    heads = [b.plot([], [], "o", color=tone, ms=8, mec=INK)[0] for tone in (BLUE, RUST)]
    b.set(
        xlabel="час (звичайний або уявний)",
        ylabel="кут, градуси",
        yticks=[-150, 0, 150, 180, 210],
        xlim=(0, t[-1]),
    )

    def draw(j):
        for rod, head, q in zip(rods, heads, (first, second), strict=True):
            rod.set_data([0, np.sin(q[2 * j])], [0, -np.cos(q[2 * j])])
            head.set_data([t[2 * j]], [np.degrees(q[2 * j])])
        return []

    return FuncAnimation(fig, draw, frames=140)


@figure(
    f"{NODE}-tiles",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Бублик $R=5$, $r=3$, викладений $32\\times24$ плитками. Кожна плитка — квадрат, хоч і різного розміру: зовні вони вчетверо більші, ніж усередині. Рівне число рядів виходить не завжди, а лише коли $\\frac r{\\sqrt{R^2-r^2}}$ раціональне.",
)
def tiles(rng):
    fig = plt.figure(figsize=(6.4, 4.6), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    n, m, fine = 32, 24, 4
    xi = np.linspace(0, 2 * np.pi, n * fine + 1)
    eta = np.linspace(-1, 1, m * fine + 1) * np.pi * 0.75
    psi = R.torus_angle(5, 3, eta)
    psi[0], psi[-1] = -np.pi, np.pi
    p, q = np.meshgrid(xi, psi)
    s = R.torus_point(5, 3, p, q)
    i, j = np.meshgrid(np.arange(n * fine) // fine, np.arange(m * fine) // fine)
    light = 0.5 + 0.5 * np.cos(q[:-1, :-1] - 0.9)
    base = np.where(
        ((i + j) % 2 == 0)[..., None],
        colorsys.hls_to_rgb(0.58, 0.5, 0.4),
        colorsys.hls_to_rgb(0.12, 0.86, 0.5),
    )
    ax.plot_surface(
        s[..., 0],
        s[..., 1],
        s[..., 2],
        facecolors=np.clip(base * (0.62 + 0.42 * light[..., None]), 0, 1),
        **PLAIN,
    )
    ax.set(xlim=(-7, 7), ylim=(-7, 7), zlim=(-4.2, 4.2))
    ax.set_box_aspect((1, 1, 0.6), zoom=1.25)
    ax.set_axis_off()
    ax.view_init(42, 0)
    return spin(fig, frames=90, sweep=360 / n * 8)


@figure(
    f"{NODE}-cells",
    node=NODE,
    caption="Де щур? Кожна група клітин-ґраток знає місце лише з точністю до свого періоду: перші три карти — можливі місця за однією групою. Остання карта — усі чотири групи разом: лишилося одне місце (кружечок — справжнє).",
)
def cells(rng):
    rng = np.random.default_rng(3)
    fig, axes = plt.subplots(1, 4, figsize=(9.8, 2.8), layout="constrained")
    g = np.arange(0, 400, 2.0)
    places = g + 1j * g[:, None]
    z, scales, total = 251 + 142j, (40, 56, 78, 110), 0
    for k, scale in enumerate(scales):
        seen = R.phases(z, scale) + 0.03 * rng.standard_normal(2)
        score = np.cos(2 * np.pi * (R.phases(places, scale) - seen)).sum(-1)
        total = total + score
        if k < 3:
            axes[k].imshow(
                np.exp(3 * (score - 2)), origin="lower", extent=(0, 4, 0, 4), cmap="Blues", vmin=0
            )
            axes[k].set_title(f"період {scale} см")
    axes[3].imshow(
        np.exp(0.9 * (total - total.max())),
        origin="lower",
        extent=(0, 4, 0, 4),
        cmap="Oranges",
        vmin=0,
    )
    axes[3].set_title("усі разом")
    for ax in axes:
        ax.plot([z.real / 100], [z.imag / 100], "o", mfc="none", mec=INK, ms=11, mew=1.5)
        ax.set(xticks=[0, 4], yticks=[0, 4])
    axes[0].set_ylabel("м")
    return fig
