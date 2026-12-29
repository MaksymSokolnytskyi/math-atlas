"""Шабат, ч. 1, §2 — відображення z², рельєф, похідна за напрямком, кругова властивість, комплексний потенціал;
комплексний крок, приймач, збіжність меридіанів, шпунтова стінка, магніт."""

from __future__ import annotations

import colorsys
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import PolyCollection
from matplotlib.patches import Circle, Rectangle

from mathkit.core import conformal as C
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.01.02"
GREY = "#bbbbbb"
PALE = "#e6e1d3"
EARTH = "#d9cdb4"


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _xy(z) -> np.ndarray:
    return np.stack([np.real(z), np.imag(z)], -1)


def _ease(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def _cell(corner, wide, high, curve, n: int = 12):
    """Межа клітинки сітки: чотири сторони, дрібно розбиті."""
    a, b = corner
    s = np.linspace(0, 1, n)
    u = np.r_[a + wide * s, np.full(n, a + wide), a + wide * (1 - s), np.full(n, a)]
    v = np.r_[np.full(n, b), b + high * s, np.full(n, b + high), b + high * (1 - s)]
    return curve(u, v)


@figure(
    f"{NODE}-square",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Верхню півплощину розкривають, як віяло: $z\\mapsto z^{1+s}$, $s$ від $0$ до $1$; наприкінці це $w=z^2$. Ліворуч полярна сітка: півкола стають колами, кути подвоюються. Праворуч декартова: прямі стають параболами зі спільним фокусом у нулі. Обидві половини дійсної осі (іржава й зелена) зустрічаються на промені $[0,\\infty)$.",
)
def square(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 4.4), layout="constrained")
    nets = (
        [
            _cell((0.5 * j, k * np.pi / 6), 0.5, np.pi / 6, lambda r, p: r * np.exp(1j * p))
            for j in range(4)
            for k in range(6)
        ],
        [
            _cell((0.28 * k, 0.28 * j), 0.28, 0.28, lambda x, y: x + 1j * y)
            for j in range(5)
            for k in range(-5, 5)
        ],
    )
    odd = ([(j + k) % 2 for j in range(4) for k in range(6)],)
    odd += ([(j + k) % 2 for j in range(5) for k in range(-5, 5)],)
    parts = []
    for ax, net, tint, reach in zip(axes, nets, odd, (2.0, 1.4), strict=True):
        faces = [PALE if t else "#fbfaf5" for t in tint]
        body = ax.add_collection(PolyCollection([], facecolors=faces, edgecolors=BLUE, lw=1.0))
        right = ax.plot([], [], color=RUST, lw=3, solid_capstyle="round", zorder=5)[0]
        left = ax.plot([], [], color=GREEN, lw=3, solid_capstyle="round", zorder=4)[0]
        ax.plot(0, 0, "o", color=INK, ms=5, zorder=6)
        parts.append((net, body, right, left, np.linspace(0, reach, 60)))
        _bare(ax, (-4.4, 4.4), (-4.4, 4.4))

    def draw(k):
        p = 1 + _ease((k - 10) / 60) - _ease((k - 100) / 40)
        for net, body, right, left, r in parts:
            body.set_verts([_xy(np.abs(z) ** p * np.exp(1j * p * np.angle(z))) for z in net])
            right.set_data(*_xy(r**p + 0j).T)
            left.set_data(*_xy(r**p * np.exp(1j * p * np.pi)).T)
        return []

    draw(0)
    return FuncAnimation(fig, draw, frames=144)


def _tone(angle) -> np.ndarray:
    """Колір аргументу: приглушене колірне коло."""
    turn = (np.asarray(angle) / (2 * np.pi)) % 1
    flat = [colorsys.hls_to_rgb(t, 0.63, 0.42) for t in turn.ravel()]
    return np.array(flat).reshape(*turn.shape, 3)


@figure(
    f"{NODE}-relief",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рельєф функції $f(z)=\\frac1{1+z^2}$: висота — $|f|$, колір — аргумент. Над $z=\\pm i$ дві нескінченні вежі (зрізано). Уздовж дійсної осі, чорної лінії, — невинний горбик $\\frac1{1+x^2}$, з якого про вежі не здогадатися.",
)
def relief(rng):
    fig = plt.figure(figsize=(6.6, 5.0), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    x, y = np.meshgrid(np.linspace(-1.7, 1.7, 86), np.linspace(-2.3, 2.3, 116))
    with np.errstate(divide="ignore", invalid="ignore"):
        w = 1 / (1 + (x + 1j * y) ** 2)
    top = 3.2
    high = np.minimum(np.nan_to_num(np.abs(w), nan=top, posinf=top), top)
    ax.plot_surface(
        x,
        y,
        high,
        facecolors=_tone(np.angle(np.nan_to_num(w))),
        rstride=1,
        cstride=1,
        lw=0,
        antialiased=False,
        shade=False,
    )
    s = np.linspace(-1.7, 1.7, 80)
    ax.plot(s, 0 * s, 1 / (1 + s**2) + 0.03, color=INK, lw=2.4, zorder=10)
    ax.set(xlabel="$x$", ylabel="$y$", zlim=(0, top), xticks=[-1, 0, 1], yticks=[-2, -1, 0, 1, 2])
    ax.set_zticks([0, 1, 2, 3])
    ax.set_box_aspect((1.7, 2.3, 1.5))
    ax.view_init(28, 20)
    return spin(fig, frames=90)


@figure(
    f"{NODE}-hodograph",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Похідна за напрямком. Ліворуч точка підходить до $z_0$ під кутом $\\vartheta$, праворуч — границя $\\frac{\\Delta f}{\\Delta z}$. Для $x+2iy$ вона пробігає коло, удвічі швидше й у зворотний бік; для $\\bar z$ — одиничне коло. Для $z^2$ у точці $z_0=0{,}2+0{,}6i$ стоїть на місці: це і є комплексна диференційовність.",
)
def hodograph(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.0), layout="constrained")
    z0 = 0.2 + 0.6j
    laws = (
        ("$x+2iy$", lambda z: z.real + 2j * z.imag, BLUE),
        ("$\\bar z$", np.conj, RUST),
        ("$z^2$", lambda z: z * z, GREEN),
    )
    turn = np.linspace(0, 2 * np.pi, 121)
    a.add_patch(Circle((0, 0), 1, fill=False, color=GREY, lw=1))
    a.plot([-1.2, 1.2], [0, 0], color=GREY, lw=0.8)
    ray = a.annotate("", (0, 0), (1, 0), arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.8})
    arc = a.plot([], [], color=PURPLE, lw=2)[0]
    a.plot(0, 0, "o", color=INK, ms=6)
    a.text(-0.12, -0.22, "$z_0$", fontsize=14)
    name = a.text(0, 0, "$\\vartheta$", fontsize=14, color=PURPLE)
    _bare(a, (-1.35, 1.35), (-1.3, 1.3))
    b.axhline(0, color=GREY, lw=0.8)
    b.axvline(0, color=GREY, lw=0.8)
    dots = []
    for text, f, tone in laws:
        w = C.directional_derivative(f, z0, turn)
        b.plot(w.real, w.imag, color=tone, lw=1.4, alpha=0.6)
        dots.append((w, b.plot([], [], "o", color=tone, ms=9, mec=INK, mew=0.7, zorder=5)[0]))
        spot = {BLUE: (1.5, 0.62), RUST: (-0.75, 1.0), GREEN: (0.4, 1.38)}[tone]
        b.text(*spot, text, color=tone, fontsize=14, ha="center")
    _bare(b, (-1.35, 2.35), (-1.35, 1.75))

    def draw(k):
        t = turn[k]
        tip = 1.0 * np.exp(1j * t)
        ray.set_position((tip.real, tip.imag))
        s = np.linspace(0, t, 40)
        arc.set_data(0.32 * np.cos(s), 0.32 * np.sin(s))
        name.set_position((0.45 * math.cos(t / 2) - 0.05, 0.45 * math.sin(t / 2) - 0.05))
        for w, dot in dots:
            dot.set_data([w[k].real], [w[k].imag])
        return []

    return FuncAnimation(fig, draw, frames=120)


def _bend(z):
    return z + 0.45 * z**2 - 0.25j * z**3


@figure(
    f"{NODE}-circles",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Кругова властивість. Ліворуч коло з центром $z_0$ і дві криві, посередині їхні образи. Праворуч образ кола, збільшений у $\\frac1{|f'(z_0)|\\,r}$ разів. Коли радіус $r$ зменшується, він прилягає до справжнього кола, а кут між кривими лишається $60°$.",
)
def circles(rng):
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.6), layout="constrained")
    t = np.linspace(0, 2 * np.pi, 241)
    s = np.linspace(0, 1, 60)
    gammas = (
        (s * np.exp(1j * (0.2 + 0.5 * s)), BLUE),
        (s * np.exp(1j * (0.2 + np.pi / 3 + 0.35 * s)), RUST),
    )
    rings, tracks = [], []
    for ax in axes:
        rings.append(ax.plot([], [], color=INK, lw=1.8)[0])
        tracks.append([ax.plot([], [], color=c, lw=2.2)[0] for _, c in gammas])
        ax.plot(0, 0, "o", color=INK, ms=5, zorder=6)
    axes[2].add_patch(Circle((0, 0), 1, fill=False, color=GREEN, lw=1.6, ls="--"))
    for ax, title in zip(axes, ("$z$", "$w=f(z)$", "образ під лупою"), strict=True):
        ax.set_title(title, fontsize=12)
        _bare(ax, (-1.35, 1.75), (-1.45, 1.55))

    def draw(k):
        r = 0.7 * (0.04 / 0.7) ** _ease((k - 8) / 80)
        circle = r * np.exp(1j * t)
        for ring, z in zip(rings, (circle, _bend(circle), _bend(circle) / r), strict=True):
            ring.set_data(z.real, z.imag)
        for j, (g, _) in enumerate(gammas):
            for track, z in zip(tracks, (g, _bend(g), _bend(r * g) / r), strict=True):
                track[j].set_data(z.real, z.imag)
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-spiral",
    node=NODE,
    caption="Шлях $z=t^3e^{i/t}$ неперервно диференційовний, але навколо початку робить нескінченно багато обертів. Відношення хорди до дуги (іржаве) прямує до нуля, а не до одиниці. Коефіцієнт розтягу $\\frac{\\Delta s^*}{\\Delta s}$ (синій) усе одно прямує до $|f'(z_0)|$; тут $f(z)=2z+z^2$.",
)
def spiral(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(8.8, 3.6), layout="constrained", width_ratios=(1, 1.35)
    )
    t = np.linspace(0.02, 0.5, 60001)
    z = t**3 * np.exp(1j / t)
    size = np.cbrt(np.abs(z))  # радіус показано як t: інакше внутрішніх витків не видно
    a.plot(size * np.cos(1 / t), size * np.sin(1 / t), color=BLUE, lw=0.9)
    a.plot(0, 0, "o", color=RUST, ms=5)
    a.set_title("$z=t^3e^{i/t}$ (радіус розтягнуто)", fontsize=11)
    _bare(a, (-0.52, 0.52), (-0.52, 0.52))
    speed = np.sqrt(9 * t**4 + t**2)
    gap = np.diff(t)
    arc = np.r_[0, np.cumsum((speed[1:] + speed[:-1]) / 2 * gap)] + t[0] ** 2 / 2
    fast = np.abs(2 + 2 * z) * speed
    image = np.r_[0, np.cumsum((fast[1:] + fast[:-1]) / 2 * gap)] + t[0] ** 2
    b.plot(t, np.abs(z) / arc, color=RUST, lw=2, label="$|\\Delta z|/\\Delta s$")
    b.plot(t, image / arc, color=BLUE, lw=2, label="$\\Delta s^*/\\Delta s$")
    b.axhline(2, color=INK, lw=1, ls="--")
    b.axhline(1, color=GREY, lw=1)
    b.set(xlabel="$t$", ylim=(0, 2.35), xlim=(0, 0.5))
    b.legend(loc="center right", fontsize=11)
    return fig


@figure(
    f"{NODE}-flows",
    node=NODE,
    caption="Чотири голоморфні функції як течії. Сині лінії — лінії течії $\\psi=\\mathrm{const}$, іржаві — однакового потенціалу $\\varphi=\\mathrm{const}$; скрізь, де $f'\\neq0$, вони перетинаються під прямим кутом. Стрілки — швидкість $V=\\overline{f'(z)}$. У $z^2$ і $z+\\frac1z$ видно точки застою, де $f'=0$ і лінії розходяться.",
)
def flows(rng):
    fig, axes = plt.subplots(1, 4, figsize=(11.0, 3.0), layout="constrained")
    g = np.linspace(-2, 2, 401)
    z = g + 1j * g[:, None]
    h = np.linspace(-1.7, 1.7, 7)
    spots = h + 1j * h[:, None]
    laws = (
        ("$f=z$", lambda z: z, lambda z: 1 + 0 * z, 0),
        ("$f=z^2$", lambda z: z * z, lambda z: 2 * z, 0),
        ("$f=z+\\frac{1}{z}$", lambda z: z + 1 / z, lambda z: 1 - 1 / z**2, 1),
        ("$f=\\frac{1}{z}$", lambda z: 1 / z, lambda z: -1 / z**2, 0.45),
    )
    for ax, (name, f, slope, hole) in zip(axes, laws, strict=True):
        with np.errstate(divide="ignore", invalid="ignore"):
            w = np.where(np.abs(z) < hole, np.nan, f(z))
        rows = np.arange(-3.9, 4, 0.6 if hole != 0.45 else 0.3)
        ax.contour(g, g, w.imag, rows, colors=BLUE, linewidths=1.3, linestyles="-")
        ax.contour(g, g, w.real, rows, colors=RUST, linewidths=0.7, linestyles="-")
        if hole:
            ax.add_patch(Circle((0, 0), hole, facecolor=PALE, edgecolor=INK, lw=1))
        p = spots[np.abs(spots) > max(hole * 1.1, 0.2)]
        v = np.conj(slope(p))
        v = v / np.abs(v) ** 0.6
        ax.quiver(p.real, p.imag, v.real, v.imag, color=INK, width=0.009, scale=14, zorder=4)
        ax.set_title(name, fontsize=13)
        _bare(ax, (-2, 2), (-2, 2))
    return fig


@figure(
    f"{NODE}-wall",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Течія над перешкодою висоти $h$: $w=\\sqrt{z^2+h^2}$. Ліворуч справжня область, праворуч її образ, де течія рівномірна. Ті самі частинки на обох рисунках. Біля вістря стінки (темне) швидкість необмежена, біля підніжжя (світле) течія завмирає.",
)
def wall(rng):
    h = 1.0
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.0, 3.3), layout="constrained")
    x, y = np.linspace(-3, 3, 361), np.linspace(0.004, 2.6, 157)
    fast = np.abs(C.wall_velocity(x + 1j * y[:, None], h))
    a.pcolormesh(x, y, np.minimum(fast, 2.0), cmap="Blues", vmin=0, vmax=3.4, rasterized=True)
    levels = np.arange(0.15, 2.6, 0.3)
    s = np.linspace(-3, 3, 400)
    for v in levels:
        a.plot(s, C.streamline(s, v, h), color=BLUE, lw=0.9, alpha=0.7)
        b.plot([-3, 3], [v, v], color=BLUE, lw=0.9, alpha=0.7)
    for ax in (a, b):
        ax.add_patch(Rectangle((-3, -0.16), 6, 0.16, facecolor=EARTH, edgecolor="none"))
        ax.plot([-3, 3], [0, 0], color=INK, lw=1.4)
        _bare(ax, (-3, 3), (-0.16, 2.6))
    a.plot([0, 0], [0, h], color=INK, lw=4, solid_capstyle="butt")
    b.plot([-h, h], [0, 0], color=INK, lw=5, solid_capstyle="butt")
    a.set_title("$z$", fontsize=12)
    b.set_title("$w$: стінка лягла на дно", fontsize=12)
    lines = np.repeat(levels, 9)
    start = np.tile(np.arange(9), len(levels)) * 0.8 + np.repeat(0.31 * np.arange(len(levels)), 9)
    left = a.plot([], [], "o", color=RUST, ms=4, zorder=5)[0]
    right = b.plot([], [], "o", color=RUST, ms=4, zorder=5)[0]

    def draw(k):
        w = (start + 0.8 * k / 40) % 7.2 - 3.6 + 1j * lines
        z = C.upper_root(w * w - h * h)
        left.set_data(z.real, z.imag)
        right.set_data(w.real, w.imag)
        return []

    return FuncAnimation(fig, draw, frames=40)


def _probe(x):
    return np.exp(x) / np.sqrt(np.sin(x) ** 3 + np.cos(x) ** 3)


@figure(
    f"{NODE}-step",
    node=NODE,
    caption="Похибка числової похідної $\\frac{e^x}{\\sqrt{\\sin^3x+\\cos^3x}}$ у точці $x=1{,}5$. Різниці спершу точнішають, а потім псуються: віднімання майже рівних чисел з'їдає цифри. Комплексний крок нічого не віднімає і доходить до межі точності комп'ютера.",
)
def step(rng):
    fig, ax = plt.subplots(figsize=(6.6, 3.7), layout="constrained")
    h = 10.0 ** -np.arange(1, 19)
    exact = float(C.complex_step(_probe, 1.5))
    tries = (
        ("$\\frac{f(x+h)-f(x)}{h}$", (_probe(1.5 + h) - _probe(1.5)) / h, RUST),
        ("$\\frac{f(x+h)-f(x-h)}{2h}$", (_probe(1.5 + h) - _probe(1.5 - h)) / (2 * h), GOLD),
        (
            "$\\frac{1}{h}\\,\\mathrm{Im}\\,f(x+ih)$",
            np.array([C.complex_step(_probe, 1.5, v) for v in h]),
            BLUE,
        ),
    )
    for name, value, tone in tries:
        ax.loglog(
            h, np.maximum(np.abs(value / exact - 1), 1e-16), "o-", color=tone, label=name, ms=4
        )
    ax.invert_xaxis()
    ax.set(xlabel="крок $h$", ylabel="відносна похибка", ylim=(3e-17, 30))
    ax.legend(loc="upper left", bbox_to_anchor=(1.0, 1.0), fontsize=13, labelspacing=1.0)
    return fig


@figure(
    f"{NODE}-receiver",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Приймач зі скошеними каналами: $y=\\alpha x+\\beta\\bar x$. Ліворуч сітка з $16$ символів стає паралелограмом. Праворуч спектр: сильна станція (синя) кидає дзеркальну тінь (іржава) на слабку (зелена). Потім приймач сам оцінює $c$ за прийнятим сигналом, віднімає $c\\bar y$ — і квадрат повертається.",
)
def receiver(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.0), layout="constrained")
    grid = np.array([-3, -1, 1, 3]) / math.sqrt(10)
    x = rng.choice(grid, 2400) + 1j * rng.choice(grid, 2400)
    x = x + 0.028 * (rng.normal(size=2400) + 1j * rng.normal(size=2400))
    cloud = a.plot([], [], ".", color=BLUE, ms=2.6, alpha=0.6)[0]
    a.plot(*_xy((grid + 1j * grid[:, None]).ravel()).T, "+", color=INK, ms=8, mew=1.1)
    _bare(a, (-1.9, 1.9), (-2.0, 2.0))
    f = np.linspace(-1, 1, 500)

    def bump(at):
        return np.exp(-(((f - at) / 0.13) ** 2) * 2)

    strong = b.fill_between(f, 0, bump(0.5), color=BLUE, alpha=0.7, lw=0)
    b.fill_between(f, 0, 0.12 * bump(-0.5), color=GREEN, lw=0)
    ghost = b.plot([], [], color=RUST, lw=2.2)[0]
    strong.set_zorder(1)
    b.set(xlabel="частота відносно несної", ylim=(-0.02, 1.08), xticks=[-0.5, 0, 0.5], yticks=[])
    b.set_xticklabels(["$-f$", "$0$", "$f$"])
    label = a.set_title(" ", fontsize=12)

    def draw(k):
        bad = _ease((k - 8) / 34)
        alpha, beta = C.imbalance(1 + 0.42 * bad, math.radians(20) * bad)
        y = alpha * x + beta * np.conj(x)
        fix = _ease((k - 62) / 34)
        c = fix * C.mirror_share(y[:800])
        out = C.unmix(y, c)
        out = out / (1 + fix * (alpha - c * np.conj(beta) - 1))
        cloud.set_data(out.real, out.imag)
        ghost.set_data(f, abs(beta - c * np.conj(alpha)) * bump(-0.5))
        label.set_text("розбаланс" if k < 62 else "після виправлення")
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-north",
    node=NODE,
    caption="Ліворуч сітка меридіанів і паралелей у поперечній проєкції Меркатора (показано $\\pm40°$ від осьового меридіана, щоб було видно вигин); кути всюди прямі. Іржава стрілка — справжня північ, синя — «угору за сіткою карти»; кут між ними — $\\arg f'$. Праворуч цей кут для України на широті $49°$: зони по $6°$, на межах він стрибає.",
)
def north(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.4, 3.9), layout="constrained", width_ratios=(1.25, 1)
    )
    lat, lon = np.radians(np.linspace(10, 78, 90)), np.radians(np.linspace(-40, 40, 90))
    for deg in range(-40, 50, 10):
        w = C.transverse_mercator(lat, np.radians(deg))
        a.plot(w.imag, w.real, color=RUST if deg == 0 else GREY, lw=1.6 if deg == 0 else 0.9)
    for deg in range(10, 80, 10):
        w = C.transverse_mercator(np.radians(deg), lon)
        a.plot(w.imag, w.real, color=GREY, lw=0.9)
    for la, lo in ((50, -30), (50, 30), (50, 0), (25, 25)):
        p = C.transverse_mercator(*np.radians([la, lo]))
        turn = C.grid_factors(*np.radians([la, lo]))[1]
        for way, tone in ((1, BLUE), (np.exp(1j * turn), RUST)):
            tip = p + 0.24 * way
            a.annotate(
                "",
                (tip.imag, tip.real),
                (p.imag, p.real),
                arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 2},
            )
        a.plot(p.imag, p.real, "o", color=INK, ms=5, zorder=6)
    _bare(a, (-0.74, 0.74), (0.12, 1.42))
    for zone in range(21, 42, 6):
        s = np.linspace(zone - 3, zone + 3, 60)
        turn = np.degrees(C.grid_factors(np.radians(49), np.radians(s - zone))[1])
        b.plot(s, -turn, color=BLUE, lw=2)
        b.axvline(zone + 3, color=GREY, lw=0.8, ls=":")
    b.axhline(0, color=INK, lw=0.8)
    for city, la, lo, dx in (
        ("Львів", 49.84, 24.03, 6),
        ("Київ", 50.45, 30.52, 6),
        ("Харків", 49.99, 36.23, 6),
    ):
        zone = 6 * math.floor(lo / 6) + 3
        turn = -math.degrees(C.grid_factors(math.radians(la), math.radians(lo - zone))[1])
        b.plot(lo, turn, "o", color=RUST, ms=7, mec=INK, mew=0.6, zorder=5)
        b.annotate(city, (lo, turn), (dx, -4), textcoords="offset points", fontsize=11)
    b.set(
        xlabel="довгота, градуси",
        ylabel="поворот сітки, градуси",
        xlim=(22, 40.5),
        ylim=(-2.9, 2.9),
    )
    return fig


@figure(
    f"{NODE}-seepage",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Вода обходить шпунтову стінку знизу. Ліворуч рівень води вищий, праворуч осушений котлован; колір — напір, лінії однакового напору перетинають лінії течії під прямим кутом. Біля самої стінки вода виходить найшвидше: там ґрунт може «закипіти». Праворуч градієнт на виході вздовж дна котловану для трьох глибин стінки.",
)
def seepage(rng):
    s = 1.0
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.8, 3.9), layout="constrained", width_ratios=(1.55, 1)
    )
    x, y = np.linspace(-2.4, 2.4, 481), np.linspace(0.002, 2.4, 241)
    z = x + 1j * y[:, None]
    a.pcolormesh(x, -y, C.head(z, s, 1.0), cmap="BrBG", vmin=-0.45, vmax=1.45, rasterized=True)
    f = C.seepage(z, s)
    cut = np.where((np.abs(x) < 0.012) & (y[:, None] < s), np.nan, f)
    a.contour(
        x,
        -y,
        cut.real,
        np.linspace(-np.pi / 2, np.pi / 2, 11)[1:-1],
        colors=RUST,
        linewidths=0.8,
        linestyles="-",
    )
    a.contour(x, -y, cut.imag, np.arange(0.2, 1.7, 0.2), colors=BLUE, linewidths=0.9)
    a.add_patch(Rectangle((-2.4, 0), 2.4, 0.62, facecolor=BLUE, alpha=0.35, lw=0))
    a.plot([-2.4, 0], [0.62, 0.62], color=BLUE, lw=1.6)
    a.plot([-2.4, 2.4], [0, 0], color=INK, lw=1.4)
    a.plot([0, 0], [-s, 0.85], color=INK, lw=4, solid_capstyle="butt")
    dots = a.plot([], [], "o", color=INK, ms=3.6, zorder=6)[0]
    _bare(a, (-2.4, 2.4), (-2.4, 0.9))
    levels = np.arange(0.1, 1.7, 0.2)
    run = []
    for v in levels:  # рух частинки: dφ/dt = |f′|²
        p = np.linspace(-np.pi / 2, np.pi / 2, 1501)[1:-1]
        w = np.sin(p + 1j * v) * s
        spot = C.upper_root(w * w - s * s)
        pace = np.abs(s * s + spot * spot)  # 1/|f′|²
        time = np.r_[0, np.cumsum((pace[1:] + pace[:-1]) / 2 * np.diff(p))]
        run.append((time, spot))
    unit = 1.2
    x = np.linspace(0, 3, 200)
    for depth, tone in ((0.5, RUST), (1.0, GOLD), (2.0, BLUE)):
        b.plot(x, C.exit_gradient(x, depth, 1.0), color=tone, lw=2.2, label=f"$s={depth:g}$")
    b.set(
        xlabel="відстань від стінки, $x$", ylabel="градієнт на виході", ylim=(0, 0.7), xlim=(0, 3)
    )
    b.legend(fontsize=11)

    def draw(k):
        spots = []
        for time, spot in run:
            t = np.arange(k / 48 * unit, time[-1], unit)
            spots.append(np.interp(t, time, spot.real) + 1j * np.interp(t, time, spot.imag))
        p = np.concatenate(spots)
        dots.set_data(p.real, -p.imag)
        return []

    return FuncAnimation(fig, draw, frames=48)


@figure(
    f"{NODE}-magnet",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Квадрупольний магніт прискорювача в розрізі. Датчик їде по колу й записує дві складові поля (праворуч). З цих чисел визначено многочлен $F=B_y+iB_x$, а з нього — поле всередині. Нуль поля (зірка) не збігається з центром труби (хрестик): магніт стоїть криво. Зсув тут перебільшено.",
)
def magnet(rng):
    c = np.array([-0.4 + 0.3j, 1.7, 0.12])  # радіус кола прийнято за одиницю
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.2, 3.9), layout="constrained", width_ratios=(1, 1.35)
    )
    g = np.linspace(-1.3, 1.3, 161)
    field = np.polynomial.polynomial.polyval(g + 1j * g[:, None], c)
    a.streamplot(
        g, g, field.imag, field.real, color=GREY, linewidth=0.9, density=1.0, arrowsize=0.9
    )
    a.add_patch(Circle((0, 0), 1, fill=False, color=INK, lw=1.4, ls="--"))
    a.plot(0, 0, "+", color=INK, ms=12, mew=1.8)
    axis = C.magnet_axis(c)
    star = a.plot(axis.real, axis.imag, "*", color=GOLD, ms=17, mec=INK, mew=0.8, zorder=7)[0]
    coil = a.plot([], [], "o", color=PURPLE, ms=10, mec=INK, mew=0.7, zorder=8)[0]
    arrow = a.quiver([0], [0], [0], [0], color=PURPLE, scale=9, width=0.014, zorder=7)
    _bare(a, (-1.3, 1.3), (-1.3, 1.3))
    t = np.linspace(0, 2 * np.pi, 121)
    on = np.polynomial.polynomial.polyval(np.exp(1j * t), c)
    curves = []
    for y, tone, name in ((on.real, BLUE, "$B_y$"), (on.imag, RUST, "$B_x$")):
        b.plot(np.degrees(t), y, color=tone, lw=0.8, alpha=0.35)
        curves.append((y, b.plot([], [], color=tone, lw=2.3, label=name)[0]))
    b.axhline(0, color=GREY, lw=0.8)
    b.set(
        xlabel="кут датчика, градуси",
        ylabel="поле, Тл",
        xticks=[0, 90, 180, 270, 360],
        ylim=(-2.5, 2.5),
    )
    b.legend(loc="upper right", ncols=2)

    def draw(k):
        n = min(k, 120)
        p = np.exp(1j * t[n])
        coil.set_data([p.real], [p.imag])
        arrow.set_offsets([[p.real, p.imag]])
        arrow.set_UVC([on[n].imag], [on[n].real])
        for y, curve in curves:
            curve.set_data(np.degrees(t[: n + 1]), y[: n + 1])
        star.set_visible(k > 120)
        return []

    return FuncAnimation(fig, draw, frames=150)
