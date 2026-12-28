"""Арнольд, §26 — граничне положення площини, биття й резонанс, амплітудно-фазова характеристика, період маятника;
віброізоляція, згасання чорної діри, дерево рекурсії, теплове розширення."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import quasi_polynomials as Q
from mathkit.core.trajectories import trajectory
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.26"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


@figure(
    f"{NODE}-plane",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Функції як вектори: $f\\mapsto(f(0),f(1),f(2))$. Крива — усі експоненти $e^{\\lambda t}$. Дві з них (сині) натягують площину. Коли $\\lambda_2\\to\\lambda_1$, вектори зливаються, а площина не зникає: вона прямує до дотичної, натягнутої на $e^{\\lambda t}$ і $te^{\\lambda t}$ (іржавий).",
)
def plane(rng):
    s = np.array([0.0, 1.0, 2.0])
    fig = plt.figure(figsize=(5.8, 4.6))
    ax = fig.add_axes([-0.18, -0.3, 1.36, 1.4], projection="3d", computed_zorder=False)
    lam = np.linspace(-1.6, 0.28, 120)
    curve = np.exp(np.outer(lam, s))
    ax.plot(*curve.T, color=GREY, lw=2)
    base = -0.35
    u = np.exp(base * s)
    limit = s * np.exp(base * s)
    ax.plot(*np.stack([0 * u, u]).T, color=BLUE, lw=2.4, zorder=5)
    ax.plot(*np.stack([0 * u, limit]).T, color=RUST, lw=2.4, zorder=5)
    other = ax.plot([], [], [], color=BLUE, lw=2.4, zorder=5)[0]
    tip = ax.plot([], [], [], "o", color=BLUE, ms=6, zorder=6)[0]
    ax.plot(*u[:, None], "o", color=BLUE, ms=6, zorder=6)
    sheet = Poly3DCollection(
        [np.zeros((4, 3))], facecolor=BLUE, alpha=0.16, edgecolor=BLUE, linewidths=0.8
    )
    ax.add_collection3d(sheet)
    e1 = u / np.linalg.norm(u)
    ax.set(xlim=(-0.3, 1.2), ylim=(-0.3, 1.2), zlim=(-0.3, 1.2))
    ax.set_box_aspect((1, 1, 1), zoom=0.86)
    for a in np.eye(3):
        ax.plot(*np.stack([0 * a, 1.2 * a]).T, color=PALE, lw=1)
    ax.set_axis_off()

    def draw(k):
        h = 0.62 * (0.5 + 0.5 * math.cos(TAU * k / 120))
        v = np.exp((base + h) * s)
        other.set_data_3d(*np.stack([0 * v, v]).T)
        tip.set_data_3d(*v[:, None])
        w = (v - u) / h if h > 1e-6 else limit
        e2 = w - (w @ e1) * e1
        e2 = e2 / np.linalg.norm(e2)
        sheet.set_verts([np.array([0 * u, 1.5 * e1 - 0.5 * e2, 1.5 * e1 + 1.0 * e2, 1.0 * e2])])
        ax.view_init(22, 24 + 40 * math.sin(TAU * k / 120))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-beats",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Маятник без тертя зі спокою під силою $\\cos\\nu t$. Поки $\\nu\\ne\\omega$, розмах то росте, то спадає — биття. Коли $\\nu\\to\\omega$, биття стають довшими й вищими; у границі залишається тільки зростання $\\frac t2\\sin t$.",
)
def beats(rng):
    fig, ax = plt.subplots(figsize=(8.4, 3.2), layout="constrained")
    t = np.linspace(0, 120, 3000)
    line = ax.plot([], [], color=BLUE, lw=1.1)[0]
    hull = [ax.plot([], [], color=RUST, lw=1.4)[0] for _ in range(2)]
    note = ax.text(3, 43, "", va="center")
    ax.set(xlim=(0, 120), ylim=(-50, 50), xlabel="$t$", yticks=[0], xticks=[])

    def draw(k):
        d = 0.16 * (0.5 + 0.5 * math.cos(TAU * k / 80)) ** 1.5
        nu = 1 - d
        line.set_data(t, Q.from_rest(t, nu))
        e = t / (1 + nu) * np.sinc(d / 2 * t / math.pi)
        hull[0].set_data(t, e)
        hull[1].set_data(t, -e)
        note.set_text(f"$\\nu/\\omega={nu:.3f}$".replace(".", "{,}"))
        return []

    return FuncAnimation(fig, draw, frames=80)


@figure(
    f"{NODE}-response",
    node=NODE,
    caption="Маятник із тертям $k=0{,}1$; $0{,}2$; $0{,}4$. Ліворуч амплітуда й посередині відставання фази залежно від частоти сили. Праворуч те саме однією кривою: комплексна амплітуда $C(\\nu)$ пробігає майже коло діаметра $\\frac{1}{k\\omega}$, і майже весь обхід припадає на вузький окіл резонансу.",
)
def response(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 3.2), layout="constrained")
    nu = np.concatenate(
        [np.linspace(0, 0.8, 200), np.linspace(0.8, 1.2, 900), np.linspace(1.2, 2.2, 200)]
    )
    for k, tone in ((0.1, RUST), (0.2, GOLD), (0.4, BLUE)):
        c = Q.amplitude(nu, 1, k)
        axes[0].plot(nu, np.abs(c), color=tone, lw=1.9)
        axes[1].plot(nu, -np.angle(c), color=tone, lw=1.9)
        axes[2].plot(c.real, c.imag, color=tone, lw=1.9)
        axes[2].plot(0, -1 / k, "o", color=tone, ms=5)
    axes[0].set(
        xlim=(0, 2.2), ylim=(0, 10.5), xticks=[0, 1, 2], yticks=[1, 5, 10], xlabel="$\\nu/\\omega$"
    )
    axes[1].set(
        xlim=(0, 2.2),
        ylim=(0, 3.3),
        xticks=[0, 1, 2],
        yticks=[0, np.pi / 2, np.pi],
        yticklabels=["$0$", "$\\pi/2$", "$\\pi$"],
        xlabel="$\\nu/\\omega$",
    )
    axes[2].axhline(0, color=GREY, lw=1)
    axes[2].axvline(0, color=GREY, lw=1)
    axes[2].set_aspect("equal")
    axes[2].set(xlim=(-6, 6), ylim=(-10.6, 1), xticks=[0], yticks=[-10, -5, 0])
    return fig


@figure(
    f"{NODE}-period",
    node=NODE,
    caption="Ліворуч період маятника відносно малих коливань: точний (синій) і $1+\\frac{A^2}{16}$ (іржавий). Праворуч сам рух при $A=60^\\circ$: лінійний розв'язок (сірий) поспішає, поправка $A^3x_3$ (іржава) спершу точна, та згодом її член $t\\sin t$ росте й усе псує.",
)
def period(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.2), layout="constrained", width_ratios=(1, 1.7))
    a = np.linspace(0, math.radians(120), 200)
    axes[0].plot(np.degrees(a), Q.pendulum_period(a) / TAU, color=BLUE, lw=2.2)
    axes[0].plot(np.degrees(a), 1 + a**2 / 16, color=RUST, lw=1.8, ls="--")
    axes[0].set(
        xlim=(0, 120),
        ylim=(1, 1.4),
        xticks=[0, 30, 60, 90, 120],
        xticklabels=[f"${d}^\\circ$" for d in (0, 30, 60, 90, 120)],
        yticks=[1, 1.2, 1.4],
        yticklabels=["$1$", "$1{,}2$", "$1{,}4$"],
    )
    amp = math.radians(60)
    t = np.linspace(0, 60, 1501)
    p = trajectory(lambda s: np.stack([s[1], -np.sin(s[0])]), [amp, 0.0], t, 8)
    axes[1].plot(t, amp * np.cos(t), color=GREY, lw=1.2)
    axes[1].plot(t, Q.pendulum_cubic(amp, t), color=RUST, lw=1.4)
    axes[1].plot(t, p[0], color=BLUE, lw=1.8)
    axes[1].set(xlim=(0, 60), ylim=(-4.6, 4.6), xlabel="$t$", yticks=[0], xticks=[0, 20, 40, 60])
    return fig


@figure(
    f"{NODE}-isolation",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Пральна машина на пружинах. Ліворуч частка сили, що доходить до підлоги; усі криві перетинаються в точці $(\\sqrt2,1)$. Праворуч машина набирає оберти: у резонансі її трусить, а на робочій швидкості (утричі вище) підлога майже нічого не відчуває (стрілка).",
)
def isolation(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.6), layout="constrained", width_ratios=(1.35, 1))
    ax = axes[0]
    nu = np.linspace(0, 4, 600)
    for k, tone in ((0.2, RUST), (0.6, GOLD), (1.6, BLUE)):
        ax.plot(nu, Q.transmission(nu, k), color=tone, lw=2)
    ax.plot(math.sqrt(2), 1, "o", color=INK, ms=6)
    ax.axhline(1, color=GREY, lw=1, ls="--")
    ax.set(
        xlim=(0, 4),
        ylim=(0, 5.3),
        xticks=[0, 1, math.sqrt(2), 3],
        xticklabels=["$0$", "$1$", "$\\sqrt{2}$", "$3$"],
        yticks=[0, 1, 5],
        xlabel="$\\nu/\\omega$",
    )
    now = ax.plot([], [], "o", color=RUST, ms=9)[0]
    n, k = 160, 0.2
    t = np.linspace(0, 70, 3201)
    rate = np.interp(t, [0, 60, 70], [0.3, 3.2, 3.2])
    phase = np.concatenate([[0], np.cumsum((rate[1:] + rate[:-1]) / 2 * np.diff(t))])
    x, v, xs, f = 0.0, 0.0, [], []
    h = t[1] - t[0]
    for j in range(len(t)):
        xs.append(x)
        f.append(x + k * v)
        v += h * (math.cos(phase[j]) - k * v - x)
        x += h * v
    xs, f = np.array(xs) * 0.075, np.array(f) * 0.12
    ax = axes[1]
    ax.fill_between([-1.3, 1.3], -0.2, 0, color=GREY, lw=0)
    body = ax.fill([0], [0], color=BLUE, alpha=0.8, lw=0)[0]
    drum = ax.plot([], [], color="white", lw=2)[0]
    load = ax.plot([], [], "o", color=GOLD, ms=8)[0]
    springs = [ax.plot([], [], color=INK, lw=1.4)[0] for _ in range(2)]
    push = ax.plot([], [], color=RUST, lw=5, solid_capstyle="butt")[0]
    ax.set(xlim=(-1.4, 1.4), ylim=(-0.85, 2.6))
    ax.set_aspect("equal")
    ax.set_axis_off()
    s = np.linspace(0, TAU, 60)

    def draw(i):
        j = 20 * i
        y = 0.6 + xs[j]
        body.set_xy(np.array([[-0.75, y], [0.75, y], [0.75, y + 1.4], [-0.75, y + 1.4]]))
        drum.set_data(0.5 * np.cos(s), y + 0.7 + 0.5 * np.sin(s))
        load.set_data([0.36 * math.sin(phase[j])], [y + 0.7 + 0.36 * math.cos(phase[j])])
        for sp, x0 in zip(springs, (-0.5, 0.5), strict=True):
            z = np.linspace(0, y, 13)
            sp.set_data(
                x0
                + 0.09
                * np.where(np.arange(13) % 2, 1, -1)
                * ((np.arange(13) > 0) & (np.arange(13) < 12)),
                z,
            )
        push.set_data([0, 0], [-0.22, -0.22 - abs(f[j])])
        now.set_data([rate[j]], [float(Q.transmission(rate[j], k))])
        return []

    return FuncAnimation(fig, draw, frames=n)


@figure(
    f"{NODE}-ringdown",
    node=NODE,
    caption="Модельний сигнал: новонароджена чорна діра дзвенить на $251$ Гц і згасає за $4$ мс (точки — із шумом). Крива — знайдена з точок експонента. Праворуч шістнадцять коренів рекурентного рівняння: іржава пара — та, чия амплітуда найбільша, це і є мода; решта забирають на себе шум.",
)
def ringdown(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.3), layout="constrained", width_ratios=(1.7, 1))
    step = 1 / 4096
    t = np.arange(60) * step
    x = np.exp(-t / 0.004) * np.cos(TAU * 251 * t + 0.6) + np.random.default_rng(4).normal(
        0, 0.01, 60
    )
    lam, c = Q.prony(x, 16, step)
    j = int(np.argmax(np.where(lam.imag > 0, np.abs(c), 0)))
    s = np.linspace(0, t[-1], 600)
    axes[0].plot(1000 * s, 2 * (c[j] * np.exp(lam[j] * s)).real, color=RUST, lw=2)
    axes[0].plot(1000 * t, x, "o", color=BLUE, ms=4)
    axes[0].axhline(0, color=GREY, lw=1)
    axes[0].set(xlim=(0, 1000 * t[-1]), xlabel="мс", yticks=[0], xticks=[0, 5, 10])
    a = np.linspace(0, TAU, 200)
    axes[1].plot(np.cos(a), np.sin(a), color=GREY, lw=1.2)
    z = np.exp(lam * step)
    axes[1].plot(z.real, z.imag, "o", color=BLUE, ms=5)
    axes[1].plot([z[j].real] * 2, [z[j].imag, -z[j].imag], "o", color=RUST, ms=9)
    axes[1].set_aspect("equal")
    axes[1].set_axis_off()
    return fig


@figure(
    f"{NODE}-recursion",
    node=NODE,
    caption="Робота за рівнями рекурсії, $n=2^{10}$ (корінь дерева зверху, листя внизу). Ліворуч $T=2T(n/2)+n^2$: усе вирішує корінь. Посередині $2T(n/2)+n$: кожен рівень коштує однаково — резонанс, звідси $\\log n$. Праворуч $4T(n/2)+n$: усе вирішує листя.",
)
def recursion(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.1), layout="constrained")
    for ax, (a, p, tone) in zip(axes, ((2, 2, BLUE), (2, 1, RUST), (4, 1, GREEN)), strict=True):
        w = Q.divide_and_conquer(a, p, 10)
        ax.barh(range(11), w / w.max(), color=tone, height=0.8)
        ax.invert_yaxis()
        ax.set(xlim=(0, 1.05), xticks=[], yticks=[0, 10], yticklabels=["корінь", "листя"])
    return fig


@figure(
    f"{NODE}-expansion",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому тіла розширюються. Ліворуч яма взаємодії двох атомів: праворуч вона пологіша, тож середина коливань (іржава риска) з енергією зсувається до більших відстаней. Праворуч середня довжина зв'язку при температурі $T$ (синя) і наша формула (іржава).",
)
def expansion(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.5), layout="constrained")
    ax = axes[0]
    r = np.linspace(0.86, 1.8, 400)
    ax.plot(r, Q.lennard_jones(r)[0], color=GREY, lw=2)
    ax.set(xlim=(0.84, 1.7), ylim=(-1.08, 0.15), xlabel="відстань", yticks=[-1, 0], xticks=[1])
    n = 120
    runs = []
    for e in (0.06, 0.28, 0.55):
        lo = r[np.argmax(Q.lennard_jones(r)[0] < -1 + e)]
        x0 = float(lo)
        t = np.linspace(0, 8, 8 * n + 1)
        p = trajectory(lambda s: np.stack([s[1], -Q.lennard_jones(s[0])[1]]), [x0, 0.0], t, 3)
        back = np.flatnonzero((p[1, 1:-1] < 0) & (p[1, 2:] >= 0))
        end = int(back[0]) + 2 if len(back) else len(t)
        mean = p[0, :end].mean()
        ax.plot([p[0].min(), p[0].max()], [-1 + e] * 2, color=PALE, lw=1.4)
        ax.plot([mean, mean], [-1 + e - 0.05, -1 + e + 0.05], color=RUST, lw=3)
        runs.append((p[0], -1 + e, end))
    dots = [ax.plot([], [], "o", color=BLUE, ms=9)[0] for _ in runs]
    ax = axes[1]
    temp = np.linspace(0.002, 0.1, 40)
    ax.plot(temp, [Q.mean_bond(float(q)) for q in temp], color=BLUE, lw=2.2)
    ax.plot(temp, 1 + 7 / 48 * temp, color=RUST, lw=1.8, ls="--")
    ax.set(
        xlim=(0, 0.1),
        ylim=(1, 1.024),
        xticks=[0, 0.05, 0.1],
        xticklabels=["$0$", "$0{,}05$", "$0{,}1$"],
        yticks=[1, 1.01, 1.02],
        yticklabels=["$1$", "$1{,}01$", "$1{,}02$"],
        xlabel="$kT/\\varepsilon$",
    )

    def draw(k):
        for dot, (x, y, end), turns in zip(dots, runs, (4, 3, 2), strict=True):
            j = int(turns * end * k / n) % end
            dot.set_data([x[j]], [y])
        return []

    return FuncAnimation(fig, draw, frames=n)
