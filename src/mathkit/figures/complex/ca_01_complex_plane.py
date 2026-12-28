"""Шабат, ч. 1, §1 — сфера Рімана, сферична метрика, шляхи й довжина, порядок зв'язності; зоряний знімок,
лінія зміни дат, довжина треку, лабіринт."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Rectangle

from mathkit.core import riemann_sphere as R
from mathkit.core.bounded_variation import path_length
from mathkit.core.cardinality import cantor_function
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.01.01"
GREY = "#bbbbbb"
PALE = "#e6e1d3"


def _view(spin: float, tilt: float) -> np.ndarray:
    """Ортогональна камера: рядки — праворуч, угору, до глядача."""
    c, s, e, f = math.cos(spin), math.sin(spin), math.cos(tilt), math.sin(tilt)
    return np.array([[-s, c, 0], [-f * c, -f * s, e], [e * c, e * s, f]])


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _flat(z) -> np.ndarray:
    z = np.asarray(z, dtype=complex)
    return np.stack([z.real, z.imag, np.zeros(z.shape)], -1)


@figure(
    f"{NODE}-sphere",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Стереографічна проєкція. Точка $z$ тікає площиною на нескінченність, а її образ $Z$ на сфері наближається до північного полюса $N$. Кола $|z|=\\mathrm{const}$ стають паралелями, промені з нуля — меридіанами. Коло $|z|=1$ — екватор.",
)
def sphere(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.4), layout="constrained")
    turn = np.exp(1j * np.linspace(0, 2 * np.pi, 121))
    far = np.r_[np.linspace(0, 2.4, 40), np.geomspace(2.5, 200, 40)]
    rings = [r * turn for r in (0.5, 1, 2)]
    rays = [far * np.exp(1j * np.pi * k / 4) for k in range(8)]
    tones = [RUST if k == 1 else BLUE for k in range(3)] + [GREEN] * 8
    ground, front, back = [], [], []
    for tone in tones:
        ground.append(ax.plot([], [], color=tone, lw=0.9, alpha=0.55)[0])
        back.append(ax.plot([], [], color=tone, lw=0.8, alpha=0.3, zorder=3)[0])
        front.append(ax.plot([], [], color=tone, lw=1.4, zorder=5)[0])
    ball = ax.add_patch(
        Circle((0, 0), 0.5, facecolor=PALE, alpha=0.75, edgecolor=INK, lw=1.2, zorder=2)
    )
    beam = ax.plot([], [], color=INK, lw=1.2, zorder=7)[0]
    dots = [
        ax.plot([], [], "o", color=c, ms=8, mec=INK, mew=0.7, zorder=8)[0]
        for c in (INK, PURPLE, GOLD)
    ]
    names = [ax.text(0, 0, t, fontsize=14, zorder=9) for t in ("$N$", "$z$", "$Z$")]
    _bare(ax, (-2.45, 2.45), (-1.25, 1.35))

    def draw(k):
        t = k / 120
        m = _view(0.5 + 2 * np.pi * t / 4, 0.42)
        mid = m @ [0, 0, 0.5]
        ball.center = mid[:2]
        for z, g, a, b in zip(rings + rays, ground, front, back, strict=True):
            g.set_data(*(_flat(z[np.abs(z) <= 2.41]) @ m.T).T[:2])
            q = (R.to_sphere(z) @ m.T).T
            near = q[2] > mid[2]
            a.set_data(np.where(near, q[0], np.nan), q[1])
            b.set_data(np.where(near, np.nan, q[0]), q[1])
        s = 0.5 - 0.5 * math.cos(2 * np.pi * t)
        z = (0.35 + 2.0 * s) * np.exp(1j * (1.0 + 2.2 * np.pi * t))
        top, p, q = m @ [0, 0, 1], m @ _flat(z), m @ R.to_sphere(z)
        beam.set_data([top[0], p[0]], [top[1], p[1]])
        for dot, name, w in zip(dots, names, (top, p, q), strict=True):
            dot.set_data([w[0]], [w[1]])
            name.set_position((w[0] + 0.09, w[1] + 0.07))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-balls",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Одна й та сама куля $\\rho(z,a)<0{,}45$, коли центр $a$ їде дійсною віссю через нескінченність. На сфері це завжди однаковий «капелюшок». На площині він круг, потім півплощина, потім зовнішність круга: окіл точки $\\infty$ нічим не гірший за інші.",
)
def balls(rng):
    eps = 0.45
    fig, (flat, ball) = plt.subplots(1, 2, figsize=(8.2, 4.0), layout="constrained")
    g = np.linspace(-4, 4, 321)
    plane = g + 1j * g[:, None]
    m = _view(0.9, 0.3)
    h = np.linspace(-0.53, 0.53, 321)
    u, v = np.meshgrid(h, h)
    deep = 0.25 - u**2 - v**2
    inside = deep > 0
    space = np.stack([u, v, np.sqrt(np.maximum(deep, 0))], -1) @ m + [0, 0, 0.5]
    on_ball = np.where(inside, R.from_sphere(np.where(inside[..., None], space, 0)), 0)
    mark = np.array([*plt.matplotlib.colors.to_rgb(BLUE), 0.55])
    base = np.zeros((*u.shape, 4))
    base[inside] = [*plt.matplotlib.colors.to_rgb(PALE), 1]
    left = flat.imshow(np.zeros((*plane.shape, 4)), extent=(-4, 4, -4, 4), origin="lower")
    right = ball.imshow(base, extent=(-0.53, 0.53, -0.53, 0.53), origin="lower")
    flat.axhline(0, color=GREY, lw=0.8)
    flat.axvline(0, color=GREY, lw=0.8)
    flat.add_patch(Circle((0, 0), 1, fill=False, color=RUST, lw=1))
    ball.add_patch(Circle((0, 0), 0.5, fill=False, color=INK, lw=1.2))
    for z, tone in (
        (np.exp(1j * np.linspace(0, 2 * np.pi, 200)), RUST),
        (np.tan(np.linspace(-1.5705, 1.5705, 300)), GREY),
    ):
        q = ((R.to_sphere(z) - [0, 0, 0.5]) @ m.T).T
        ball.plot(np.where(q[2] > 0, q[0], np.nan), q[1], color=tone, lw=1)
    top = m @ [0, 0, 0.5]
    ball.plot(*top[:2], "o", color=INK, ms=5)
    ball.text(top[0] + 0.02, top[1] + 0.02, "$\\infty$", fontsize=14)
    here = [
        ax.plot([], [], "o", color=PURPLE, ms=7, mec=INK, mew=0.7, zorder=9)[0]
        for ax in (flat, ball)
    ]
    _bare(flat, (-4, 4), (-4, 4))
    _bare(ball, (-0.56, 0.56), (-0.56, 0.6))

    def draw(k):
        a = complex(math.tan(np.pi * (k + 0.5) / 120))
        paint = np.zeros((*plane.shape, 4))
        paint[R.chordal(plane, a) < eps] = mark
        left.set_data(paint)
        cap = base.copy()
        cap[inside & (R.chordal(on_ball, a) < eps)] = mark
        right.set_data(cap)
        here[0].set_data([a.real], [0])
        q = m @ (R.to_sphere(a) - [0, 0, 0.5])
        here[1].set_data([q[0]], [q[1]])
        here[1].set_alpha(1 if q[2] > 0 else 0.25)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-distance",
    node=NODE,
    caption="Чому в теоремі 1 потрібна замкненість саме в $\\overline{\\mathbb C}$. Ліворуч гіпербола $xy=1$ і дійсна вісь: обидві замкнені в $\\mathbb C$, не перетинаються, а проміжок $\\frac1x$ як завгодно малий. Праворуч видно причину: на сфері обидві доходять до полюса, тобто в них спільна гранична точка $\\infty$.",
)
def distance(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(8.6, 3.6), layout="constrained", width_ratios=(1.5, 1)
    )
    x = np.geomspace(1 / 400, 400, 800)
    near = (x < 8.2) & (x > 0.24)
    a.plot([-0.6, 8.2], [0, 0], color=BLUE, lw=2)
    a.plot(x[near], 1 / x[near], color=RUST, lw=2)
    for c in (1, 2, 4, 7):
        a.plot([c, c], [0, 1 / c], color=INK, lw=1, ls=":")
        a.text(c + 0.08, 0.5 / c + 0.12, f"$1/{c}$" if c > 1 else "$1$", fontsize=11)
    a.text(0.5, 2.6, "$xy=1$", color=RUST, fontsize=13)
    _bare(a, (-0.7, 8.4), (-0.6, 4.2))
    m = _view(0.75, 0.55)
    b.add_patch(Circle((0, 0), 0.5, facecolor=PALE, edgecolor=INK, lw=1.2))
    line = np.tan(np.linspace(-1.5705, 1.5705, 500))
    for z, tone in ((line, BLUE), (x + 1j / x, RUST)):
        q = ((R.to_sphere(z) - [0, 0, 0.5]) @ m.T).T
        seen = q[2] > 0
        b.plot(np.where(seen, q[0], np.nan), q[1], color=tone, lw=2)
        b.plot(np.where(seen, np.nan, q[0]), q[1], color=tone, lw=1, alpha=0.4)
    top = m @ [0, 0, 0.5]
    b.plot(*top[:2], "o", color=INK, ms=7, zorder=9)
    b.text(top[0] - 0.03, top[1] + 0.05, "$\\infty$", fontsize=15)
    _bare(b, (-0.55, 0.55), (-0.55, 0.62))
    return fig


@figure(
    f"{NODE}-paths",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чотири шляхи з тим самим образом — відрізком $[0,1]$. Угорі сам рух, унизу графік $z$ від параметра. $\\gamma_1$ і $\\gamma_2$ рухаються по-різному, але в тому самому порядку: це одна крива. $\\gamma_3$ іде навпаки, $\\gamma_4$ — туди й назад.",
)
def paths(rng):
    fig, axes = plt.subplots(
        2, 4, figsize=(9.6, 3.6), layout="constrained", height_ratios=(1, 3), sharex="row"
    )
    s = np.linspace(0, 1, 121)
    laws = (
        ("$\\gamma_1:\\ z=t$", s, BLUE),
        ("$\\gamma_2:\\ z=\\sin t$", np.sin(np.pi / 2 * s), BLUE),
        ("$\\gamma_3:\\ z=\\cos t$", np.cos(np.pi / 2 * s), RUST),
        ("$\\gamma_4:\\ z=\\sin t$", np.sin(np.pi * s), GREEN),
    )
    parts = []
    for up, low, (name, z, tone) in zip(axes[0], axes[1], laws, strict=True):
        up.plot([0, 1], [0, 0], color=GREY, lw=5, solid_capstyle="round")
        up.set(xlim=(-0.12, 1.12), ylim=(-1, 1), title=name)
        up.set_axis_off()
        low.plot(s, z, color=tone, lw=1, alpha=0.4)
        low.set(xlim=(-0.03, 1.03), ylim=(-0.06, 1.1), xticks=[0, 1], yticks=[0, 1])
        low.set_xticklabels(["$\\alpha$", "$\\beta$"])
        parts.append(
            (
                z,
                up.plot([], [], "o", color=tone, ms=11, mec=INK, mew=0.7)[0],
                low.plot([], [], color=tone, lw=2.4)[0],
                low.plot([], [], "o", color=tone, ms=7, mec=INK, mew=0.7)[0],
            )
        )

    def draw(k):
        n = min(k, 120)
        for z, ball, trail, tip in parts:
            ball.set_data([z[n]], [0])
            trail.set_data(s[: n + 1], z[: n + 1])
            tip.set_data([s[n]], [z[n]])
        return []

    return FuncAnimation(fig, draw, frames=136)


def _lengths():
    """(назва, шлях, відрізок, ∫|z′|)"""
    t = np.linspace(0, 2 * np.pi, 20001)
    rose = float(np.trapezoid(np.sqrt(1 + 3 * np.sin(2 * t) ** 2), t))
    return (
        (
            "троянда",
            lambda t: np.array([math.cos(2 * t) * math.cos(t), math.cos(2 * t) * math.sin(t)]),
            0,
            2 * np.pi,
            rose,
        ),
        ("вістря", lambda t: np.array([t**3, t**2]), -1, 1, 2 * (13**1.5 - 8) / 27),
        (
            "коливання",
            lambda t: np.array([t, t * math.sin(1 / t) if t else 0.0]),
            -1 / np.pi,
            1 / np.pi,
            math.inf,
        ),
        ("драбина Кантора", lambda t: np.array([t, cantor_function(t)]), 0, 1, 1.0),
    )


@figure(
    f"{NODE}-lengths",
    node=NODE,
    caption="Угорі чотири шляхи, унизу довжина вписаної ламаної з $n$ ланок; штрихова лінія — $\\int|z'|\\,dt$. Для троянди й вістря вони збігаються. Для $t+it\\sin\\frac1t$ довжина росте без межі. А для драбини Кантора інтеграл дає $1$, хоча справжня довжина $2$: похідна існує майже всюди, але підйому вона не бачить.",
)
def lengths(rng):
    fig, axes = plt.subplots(
        2, 4, figsize=(10.2, 4.6), layout="constrained", height_ratios=(1.25, 1)
    )
    ns = np.unique(np.geomspace(4, 6000, 22).astype(int))
    for up, low, (name, path, a, b, whole), tone in zip(
        axes[0], axes[1], _lengths(), (GREEN, BLUE, RUST, PURPLE), strict=True
    ):
        z = np.array([path(t) for t in np.linspace(a, b, 6001)])
        up.plot(*z.T, color=tone, lw=1.4)
        up.set_title(name)
        up.margins(0.08)
        up.set_axis_off()
        if name != "коливання":
            up.set_aspect("equal")
        low.semilogx(
            ns, [path_length(path, a, b, n=int(n)) for n in ns], "o-", color=tone, ms=3.5, lw=1.2
        )
        if math.isfinite(whole):
            low.axhline(whole, color=INK, ls="--", lw=1.1)
        low.set_xlabel("$n$")
        low.set_ylim(0, 1.12 * low.get_ylim()[1])
    axes[1, 0].set_ylabel("довжина ламаної")
    axes[1, 3].set_ylim(0, 2.2)
    return fig


@figure(
    f"{NODE}-domains",
    node=NODE,
    caption="Межа вирішує, скільки «дірок». Кожна компонента межі — свого кольору. а) Нутро лемніскати: дві частини, не область. б) Між дотичними колами: межа — одна зв'язна вісімка, область однозв'язна. в) Чотири компоненти: коло з відрізком, внутрішнє коло, дві точки. г) Нескінченно багато відрізків, що згущуються до сторони квадрата.",
)
def domains(rng):
    fig, axes = plt.subplots(1, 4, figsize=(10.2, 2.9), layout="constrained")
    t = np.linspace(0, 2 * np.pi, 400)
    a, b, c, d = axes
    r = np.sqrt(np.maximum(2 * np.cos(2 * t), 0))
    a.fill(r * np.cos(t), r * np.sin(t), color=PALE)
    a.plot(r * np.cos(t), r * np.sin(t), color=BLUE, lw=2)
    _bare(a, (-1.6, 1.6), (-1.35, 1.35))
    b.add_patch(Circle((0, 0), 1, facecolor=PALE, edgecolor=BLUE, lw=2))
    b.add_patch(Circle((0.45, 0), 0.55, facecolor="white", edgecolor=BLUE, lw=2))
    _bare(b, (-1.15, 1.15), (-1.15, 1.15))
    c.add_patch(Circle((0, 0), 1, facecolor=PALE, edgecolor=BLUE, lw=2))
    c.plot([0, 0], [1, 0.35], color=BLUE, lw=2)
    c.add_patch(Circle((0, -0.35), 0.38, facecolor="white", edgecolor=RUST, lw=2))
    c.plot(-0.5, 0.35, "o", color=GREEN, ms=6)
    c.plot(0.5, 0.35, "o", color=PURPLE, ms=6)
    _bare(c, (-1.15, 1.15), (-1.15, 1.15))
    d.add_patch(Rectangle((0, 0), 1, 1, facecolor=PALE, edgecolor=BLUE, lw=2))
    for n in range(1, 9):
        d.plot(
            [2.0**-n] * 2,
            [1 / 3, 2 / 3],
            color=(RUST, GREEN, PURPLE, GOLD)[n % 4],
            lw=2 if n < 5 else 1,
        )
    _bare(d, (-0.08, 1.08), (-0.08, 1.08))
    for ax, name in zip(axes, "абвг", strict=True):
        ax.set_title(f"{name})", fontsize=12)
    return fig


@figure(
    f"{NODE}-sky",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Сузір'я за ніч перетинає кадр. Ліворуч матриця фотоапарата зі стереографічним об'єктивом: біля краю сузір'я більшає. Праворуч кут між двома позначеними зорями: «міліметри поділити на фокус» (іржавий) гуляє, формула $2\\arcsin\\rho$ (синя) стоїть на місці.",
)
def sky(rng):
    f = 8.0
    shape = np.radians(np.array([[0, 0], [9, 5], [17, 2], [25, 7], [33, 1], [36, -9], [24, -8]]))
    lon, lat = shape.T
    stars = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], 1)
    tip = 0.45
    tilt = np.array(
        [[math.cos(tip), 0, math.sin(tip)], [0, 1, 0], [-math.sin(tip), 0, math.cos(tip)]]
    )

    def plate(day):
        c, s = math.cos(day), math.sin(day)
        p = stars @ np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]]) @ tilt.T
        alpha = np.arccos(np.clip(p[:, 0], -1, 1))
        r = 2 * f * np.tan(alpha / 2)
        w = np.hypot(p[:, 1], p[:, 2])
        return np.stack([-r * p[:, 1] / w, r * p[:, 2] / w], 1)

    days = np.linspace(-1.6, 1.0, 110)
    shots = [plate(x) for x in days]
    naive = [math.degrees(math.dist(q[0], q[4]) / f) for q in shots]
    exact = [math.degrees(R.sky_angle(q[0], q[4], f)) for q in shots]
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.0), layout="constrained")
    for deg in (30, 60, 90):
        a.add_patch(
            Circle((0, 0), 2 * f * math.tan(math.radians(deg / 2)), fill=False, color=GREY, lw=0.9)
        )
        a.text(
            0,
            -2 * f * math.tan(math.radians(deg / 2)) + 0.4,
            f"{deg}°",
            color=FAINT,
            fontsize=9,
            ha="center",
        )
    line = a.plot([], [], color=GREY, lw=1.2)[0]
    dots = a.plot([], [], "*", color=INK, ms=9)[0]
    pair = a.plot([], [], "*--", color=PURPLE, ms=14, lw=1.4)[0]
    _bare(a, (-18, 18), (-17, 17))
    b.plot(days, naive, color=RUST, lw=1, alpha=0.35)
    b.plot(days, exact, color=BLUE, lw=1, alpha=0.35)
    runs = [b.plot([], [], color=c, lw=2.4)[0] for c in (RUST, BLUE)]
    b.set(xlabel="час", ylabel="кут, градуси", xticks=[], ylim=(20, max(naive) + 4))

    def draw(k):
        n = min(k, 109)
        q = shots[n]
        line.set_data(*q.T)
        dots.set_data(*q.T)
        pair.set_data(*q[[0, 4]].T)
        for run, y in zip(runs, (naive, exact), strict=True):
            run.set_data(days[: n + 1], y[: n + 1])
        return []

    return FuncAnimation(fig, draw, frames=122)


PLACES = {
    "Наді": (-17.755, 177.443),
    "Апіа": (-13.830, -172.008),
    "Нукуалофа": (-21.241, -175.150),
    "Нумеа": (-22.015, 166.213),
    "Окленд": (-37.008, 174.792),
}


@figure(
    f"{NODE}-dateline",
    node=NODE,
    caption="Аеропорти біля лінії зміни дат. Ліворуч координати як числа на площині: від Наді (Фіджі) до Апіа (Самоа) — через усю мапу. Праворуч та сама п'ятірка на кулі; штрихове коло — $1300$ км від Наді. Апіа і Нукуалофа виявляються сусідами.",
)
def dateline(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.6, 3.9), layout="constrained", width_ratios=(1.7, 1)
    )
    names = list(PLACES)
    spots = np.array([PLACES[n] for n in names])
    home = spots[0]
    side = {"Наді": (-6, 5, "right"), "Нумеа": (-6, -12, "right"), "Окленд": (-6, -12, "right")}
    for n, (lat, lon) in PLACES.items():
        tone = RUST if n == "Наді" else BLUE
        a.plot(lon, lat, "o", color=tone, ms=7, mec=INK, mew=0.6, zorder=5)
        dx, dy, ha = side.get(n, (7, 4 if n == "Апіа" else -12, "left"))
        a.annotate(n, (lon, lat), (dx, dy), textcoords="offset points", ha=ha, fontsize=10)
    for n in ("Апіа", "Нукуалофа"):
        a.plot([home[1], PLACES[n][1]], [home[0], PLACES[n][0]], color=RUST, lw=1, ls=":")
    a.set(
        xlim=(-183, 183),
        ylim=(-60, 40),
        xticks=[-180, -90, 0, 90, 180],
        xlabel="довгота",
        ylabel="широта",
    )
    a.grid(color=GREY, lw=0.4)
    m = _view(math.radians(home[1] + 4), math.radians(home[0] - 3))
    b.add_patch(Circle((0, 0), 0.5, facecolor=PALE, edgecolor=INK, lw=1.2))
    s = np.linspace(-180, 180, 361)
    nets = [(np.full(361, v), s, GREY) for v in range(-75, 90, 15)]
    nets += [(s / 2, np.full(361, v), RUST if v == 180 else GREY) for v in range(-165, 195, 15)]
    for la, lo, tone in nets:
        q = (R.place(la, lo) @ m.T).T
        b.plot(np.where(q[2] > 0, q[0], np.nan), q[1], color=tone, lw=0.6 if tone == GREY else 1.4)
    centre = R.place(*home) * 2
    e1 = np.cross(centre, [0, 0, 1.0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(centre, e1)
    w, t = 1300 / R.EARTH, np.linspace(0, 2 * np.pi, 200)[:, None]
    ring = 0.5 * (math.cos(w) * centre + math.sin(w) * (np.cos(t) * e1 + np.sin(t) * e2))
    b.plot(*(ring @ m.T).T[:2], color=INK, ls="--", lw=1.2)
    for n, p in zip(names, R.place(*spots.T) @ m.T, strict=True):
        b.plot(*p[:2], "o", color=RUST if n == "Наді" else BLUE, ms=7, mec=INK, mew=0.6, zorder=6)
        off = {"Наді": (-7, 6, "right"), "Нумеа": (0, -14, "center")}.get(n, (7, 4, "left"))
        b.annotate(n, p[:2], off[:2], textcoords="offset points", ha=off[2], fontsize=9, zorder=7)
    _bare(b, (-0.22, 0.22), (-0.24, 0.2))
    return fig


@figure(
    f"{NODE}-track",
    node=NODE,
    caption="Скільки метрів у колі стадіону? Ліворуч справжнє коло радіуса $40$ м і виміряні точки (похибка $1$ м) через $3$ м і через $14$ м. Праворуч довжина ламаної, поділена на справжню: часті точки додають зайве, рідкі зрізають повороти. Крок $14$ м вгадує.",
)
def track(rng):
    fig, axes = plt.subplots(
        1, 3, figsize=(10.0, 3.3), layout="constrained", width_ratios=(1, 1, 1.35)
    )
    t = np.linspace(0, 2 * np.pi, 300)
    for ax, step, tone in ((axes[0], 3, RUST), (axes[1], 14, BLUE)):
        n = round(80 * np.pi / step)
        z = (
            40 * np.exp(2j * np.pi * np.arange(n) / n)
            + rng.normal(size=n)
            + 1j * rng.normal(size=n)
        )
        z = np.r_[z, z[0]]
        ax.plot(40 * np.cos(t), 40 * np.sin(t), color=GREY, lw=5)
        ax.plot(z.real, z.imag, "o-", color=tone, ms=3, lw=1.3)
        ax.set_title(f"крок {step} м", fontsize=11)
        _bare(ax, (-45, 45), (-45, 45))
    ax = axes[2]
    d = np.geomspace(2.6, 60, 200)
    ax.semilogx(d, R.track_theory(d, 40, 1), color=INK, lw=1.4)
    dots = np.array([3, 4, 5, 7, 10, 14, 20, 28, 40, 55])
    ax.semilogx(
        dots, [R.track_ratio(x, 40, 1, points=40_000) for x in dots], "o", color=GREEN, ms=6
    )
    ax.axhline(1, color=GREY, lw=1)
    ax.axvline(R.best_step(40, 1), color=BLUE, lw=1.2, ls="--")
    ax.set(xlabel="крок між точками, м", ylabel="виміряне / справжнє")
    ax.set_xticks([3, 5, 14, 40], ["3", "5", "14", "40"])
    ax.minorticks_off()
    return fig


@figure(
    f"{NODE}-maze",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Правило «права рука на стіні». Ліворуч усі стіни з'єднані з огорожею, коридори однозв'язні, і рука приводить до мети (зірка). Праворуч навколо центра зроблено кільцевий коридор: стіни біля мети — окремі острови (кольорові), рука їх ніколи не торкнеться.",
)
def maze(rng):
    from scipy.ndimage import label

    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.3), layout="constrained")
    parts = []
    for ax, ring in zip(axes, (None, 3), strict=True):
        free = R.labyrinth(11, 2, ring)
        tags, count = label(~free, structure=np.ones((3, 3)))
        colour = np.ones((*free.shape, 4))
        colour[free] = [1, 1, 1, 0]
        tones = [INK, *(RUST, GREEN, PURPLE, GOLD, BLUE) * 4]
        for k in range(1, count + 1):
            colour[tags == k] = plt.matplotlib.colors.to_rgba(
                tones[0 if k == tags[0, 0] else k - 1]
            )
        ax.imshow(colour, interpolation="nearest")
        ax.plot(11, 11, "*", color=GOLD, ms=17, mec=INK, mew=0.8, zorder=6)
        ax.set_axis_off()
        path = np.array(R.right_hand(free))
        trail = ax.plot([], [], color=BLUE, lw=3, alpha=0.35, zorder=4)[0]
        walker = ax.plot([], [], "o", color=BLUE, ms=8, mec=INK, mew=0.7, zorder=7)[0]
        hit = np.flatnonzero((path == 11).all(1))
        parts.append((path[: hit[0] + 1] if len(hit) else path, trail, walker))
    longest = max(len(p) for p, *_ in parts)

    def draw(k):
        n = 3 * k
        for path, trail, walker in parts:
            m = min(n, len(path) - 1)
            trail.set_data(path[: m + 1, 1], path[: m + 1, 0])
            walker.set_data([path[m, 1]], [path[m, 0]])
        return []

    return FuncAnimation(fig, draw, frames=longest // 3 + 14)
