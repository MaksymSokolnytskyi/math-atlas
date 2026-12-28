"""Арнольд, §22 — топологічні класи, еліпсоїд Ляпунова, розпрямлення спіралі, конус форм, вуса сідел,
нелінійне сідло; бар'єр із тертям, холодний кеш, плато навчання, течія в трубі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from mathkit.core import topological_type as T
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.22"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi
SOURCE = np.array([[0.55, 1.5], [-1.0, 0.25]])


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _orbits(ax, a, starts, span, tone, lim=1.6, at=0.45):
    t = np.linspace(*span, 240)
    for s in starts:
        p = np.stack([expm(q * a) @ s for q in t], 1)
        keep = np.linalg.norm(p, axis=0) < 1.6 * lim
        p = p[:, keep]
        if p.shape[1] < 12:
            continue
        ax.plot(*p, color=tone, lw=1.4)
        far = np.linalg.norm(p, axis=0)
        j = int(np.argmin(np.abs(far - at * lim * 1.4)))
        j = min(max(j, 0), p.shape[1] - 4)
        ax.annotate("", p[:, j + 3], p[:, j], arrowprops={"arrowstyle": "-|>", "color": tone})
    ax.plot(0, 0, "o", color=INK, ms=4)
    ax.set(xlim=(-lim, lim), ylim=(-lim, lim))
    ax.set_aspect("equal")
    ax.set_axis_off()


@figure(
    f"{NODE}-classes",
    node=NODE,
    caption="Для топології важить лише кількість від'ємних дійсних частин. Вузол, зірка, фокус і жорданів вузол — *одна* система ($m_-=2$); сідло ($m_-=1$) — інша: у нуль входять лише дві криві.",
)
def classes(rng):
    fig, axes = plt.subplots(1, 5, figsize=(9.4, 2.1), layout="constrained")
    ring = [1.55 * np.array([math.cos(u), math.sin(u)]) for u in np.arange(8) * TAU / 8 + 0.2]
    for ax, a in zip(
        axes,
        (
            [[-1, 0], [0, -2.4]],
            [[-1, 0], [0, -1]],
            [[-0.35, 1.5], [-1.5, -0.35]],
            [[-1, 1.6], [0, -1]],
        ),
        strict=False,
    ):
        _orbits(ax, np.array(a, dtype=float), ring if a[0][1] != 1.5 else ring[::2], (0, 8), BLUE)
    hyper = [np.array([1.5 * s, 0.08 * q]) for s in (1, -1) for q in (1, -1, 5, -5)]
    axis = [np.array(v, dtype=float) for v in ([1.5, 0], [-1.5, 0], [0, 0.02], [0, -0.02])]
    _orbits(axes[4], np.array([[-1.0, 0], [0, 1]]), hyper + axis, (0, 6), RUST)
    return fig


@figure(
    f"{NODE}-ellipse",
    node=NODE,
    caption="Одне й те саме поле $A\\mathbf x$, $\\operatorname{Re}\\lambda>0$. Ліворуч коло: на іржавих дугах поле дивиться *всередину*, тож $|x|^2$ — погана функція. Праворуч еліпс $r^2=1$ з рівняння Ляпунова: поле всюди напрямлене назовні.",
)
def ellipse(rng):
    a = np.array([[1.0, 3.6], [-0.15, 0.6]])
    p = T.lyapunov_form(a)
    w, v = np.linalg.eigh(p)
    root = v @ np.diag(w**-0.5)
    root = root / math.sqrt(abs(np.linalg.det(root)))
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.5), layout="constrained")
    s = np.linspace(0, TAU, 400)
    for ax, m, form in ((axes[0], np.eye(2), np.eye(2)), (axes[1], root, p)):
        q = m @ np.stack([np.cos(s), np.sin(s)])
        out = np.einsum("i...,ij,j...->...", q, form @ a, q) > 0
        ax.plot(*q, color=BLUE, lw=2.4)
        ax.plot(np.where(out, np.nan, q[0]), np.where(out, np.nan, q[1]), color=RUST, lw=4)
        for k in range(0, 400, 20):
            f = 0.2 * a @ q[:, k]
            ax.annotate(
                "",
                q[:, k] + f,
                q[:, k],
                arrowprops={"arrowstyle": "-|>", "color": BLUE if out[k] else RUST, "lw": 1.1},
            )
        ax.plot(0, 0, "o", color=INK, ms=4)
        ax.set(xlim=(-2.9, 2.9), ylim=(-1.5, 1.5))
        ax.set_aspect("equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-straighten",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Гомеоморфізм $h$ у дії. Еліпс $r^2=1$ стоїть на місці, кожна точка $f^tx_0$ переїжджає в $g^tx_0$: спіралі розкручуються в прямі. Точки позначають рівні проміжки часу. Кути біля нуля рвуться — $h$ там неперервне, але не гладке.",
)
def straighten(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.6), layout="constrained")
    h = T.Straightener(SOURCE)
    w, v = np.linalg.eigh(h.p)
    s = np.linspace(0, TAU, 200)
    ax.plot(*(v @ np.diag(w**-0.5) @ np.stack([np.cos(s), np.sin(s)])), color=GOLD, lw=2.4)
    starts = v @ np.diag(w**-0.5) @ np.stack([np.cos(u := np.arange(10) * TAU / 10), np.sin(u)])
    t = np.linspace(-6, 1.0, 260)
    marks = np.arange(-8, 3) * 0.45
    lines = [ax.plot([], [], color=BLUE if j else RUST, lw=1.5)[0] for j in range(10)]
    dots = ax.plot([], [], "o", color=INK, ms=2.6)[0]
    ax.plot(0, 0, "o", color=INK, ms=4)
    ax.set(xlim=(-2.6, 2.6), ylim=(-2.5, 2.5))
    ax.set_aspect("equal")
    ax.set_axis_off()

    def path(c, times):
        m = (1 - c) * SOURCE + c * np.eye(2)
        return np.stack([expm(q * m) @ starts for q in times], -1)

    def draw(k):
        c = 0.5 - 0.5 * math.cos(TAU * k / 100)
        p = path(c, t)
        for j, line in enumerate(lines):
            line.set_data(p[0, j], p[1, j])
        q = path(c, marks)
        dots.set_data(q[0].ravel(), q[1].ravel())
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-corridor",
    node=NODE,
    caption="Лема 6. Уздовж кожної траєкторії $\\rho=\\ln r^2$ росте зі швидкістю між $\\alpha$ і $\\beta$ (сірий коридор), тож рівно один раз проходить рівень $\\rho=0$. Пунктир — $\\ln|x|^2$ для звичайної довжини: на тій самій траєкторії вона часом *спадає*.",
)
def corridor(rng):
    fig, ax = plt.subplots(figsize=(7.0, 3.6), layout="constrained")
    a = np.array([[1.0, 3.6], [-0.15, 0.6]])
    p = T.lyapunov_form(a)
    alpha, beta = T.growth_bounds(a, p)
    t = np.linspace(-2.6, 2.6, 300)
    ax.fill_between(
        t,
        np.minimum(alpha * t, beta * t),
        np.maximum(alpha * t, beta * t),
        color=GREY,
        alpha=0.3,
        lw=0,
    )
    for u, tone in ((2.1, BLUE), (0.4, GREEN), (1.0, PURPLE)):
        x = np.array([math.cos(u), math.sin(u)])
        x = x / math.sqrt(x @ p @ x)
        q = np.stack([expm(s * a) @ x for s in t], 1)
        ax.plot(t, np.log(np.einsum("ik,ij,jk->k", q, p, q)), color=tone, lw=2)
        if tone == BLUE:
            plain = np.log(np.sum(q * q, 0))
            ax.plot(t, plain, color=RUST, lw=1.6, ls="--")
    ax.axhline(0, color=INK, lw=0.8)
    ax.axvline(0, color=INK, lw=0.8)
    ax.set(xlim=(-2.6, 2.6), ylim=(-8, 9), xlabel="$t$", ylabel=r"$\rho$")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-cone",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Простір квадратичних форм $ax^2+2bxy+cy^2$. Конус $b^2=ac$ ділить його на три відкриті частини: додатно визначені форми (в синій порожнині), від'ємно визначені (в іржавій) і невизначені (зовні). Зелена куля: форма, досить близька до додатної, теж додатна.",
)
def cone(rng):
    fig = plt.figure(figsize=(4.8, 4.8))
    ax = fig.add_axes([-0.16, -0.16, 1.32, 1.32], projection="3d", computed_zorder=False)
    u = np.linspace(0, TAU, 49)
    axis, e1, e2 = (
        np.array([1, 0, 1]) / math.sqrt(2),
        np.array([1, 0, -1]) / math.sqrt(2),
        np.array([0, 1, 0.0]),
    )
    # a = s + d, c = s − d: b² + d² = s², s = (a + c)/2

    def rim(s):
        return (s * math.sqrt(2) * axis)[:, None] + s * (
            math.sqrt(2) * np.outer(e1, np.cos(u)) + np.outer(e2, np.sin(u))
        )

    for sign, tone in ((1, BLUE), (-1, RUST)):
        r = rim(sign * 0.95)
        faces = [np.stack([np.zeros(3), r[:, k], r[:, k + 1]]) for k in range(48)]
        ax.add_collection3d(
            Poly3DCollection(faces, facecolor=tone, alpha=0.22, edgecolor=tone, linewidths=0.25)
        )
        ax.plot(*r, color=tone, lw=2)
    ax.plot(*np.outer(axis, [-1.6, 1.6]), color=GOLD, lw=1.6)
    th, ph = np.meshgrid(np.linspace(0, TAU, 17), np.linspace(0, np.pi, 9))
    ball = 0.17 * np.stack([np.sin(ph) * np.cos(th), np.sin(ph) * np.sin(th), np.cos(ph)])
    c = 0.62 * math.sqrt(2) * axis
    ax.plot_surface(ball[0] + c[0], ball[1] + c[1], ball[2] + c[2], color=GREEN, alpha=0.9, lw=0)
    ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), zlim=(-1.3, 1.3))
    ax.set_box_aspect((1, 1, 1), zoom=0.72)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(18, 30 + 4 * k)
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-whiskers",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чотири грубі типи в просторі: $(m_-,m_+)=(3,0),(2,1),(1,2),(0,3)$. Синє — вхідний вус, іржаве — вихідний. Якщо вус одновимірний, він складається рівно з трьох фазових кривих (точка й два промені), а якщо ширший — з нескінченної кількості: гомеоморфізм цього не змінить.",
)
def whiskers(rng):
    fig = plt.figure(figsize=(9.6, 3.0))
    axes = []
    disc = np.linspace(0, TAU, 40)
    for j, minus in enumerate((3, 2, 1, 0)):
        ax = fig.add_axes(
            [-0.045 + 0.247 * j, -0.2, 0.35, 1.4], projection="3d", computed_zorder=False
        )
        axes.append(ax)

        def arrow(v, inward, ax=ax):
            tone = BLUE if inward else RUST
            a, b = (v, -0.72 * v) if inward else (0.28 * v, 0.72 * v)
            ax.quiver(*a, *b, color=tone, lw=1.7, arrow_length_ratio=0.22)

        ring = [np.array([math.cos(q), math.sin(q), 0]) for q in np.arange(8) * TAU / 8]
        pole = [np.array([0, 0, s]) for s in (1.0, -1.0)]
        if minus in (3, 0):
            n = 14
            z = 1 - 2 * (np.arange(n) + 0.5) / n
            g = np.pi * (3 - math.sqrt(5)) * np.arange(n)
            for v in np.stack(
                [np.sqrt(1 - z * z) * np.cos(g), np.sqrt(1 - z * z) * np.sin(g), z], 1
            ):
                arrow(v, minus == 3)
        else:
            tone = BLUE if minus == 2 else RUST
            face = np.stack([np.cos(disc), np.sin(disc), 0 * disc], 1)
            ax.add_collection3d(
                Poly3DCollection([face], facecolor=tone, alpha=0.13, edgecolor=tone, linewidths=0.6)
            )
            for v in ring:
                arrow(v, minus == 2)
            for v in pole:
                arrow(v, minus == 1)
        ax.plot([0], [0], [0], "o", color=INK, ms=5)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
        ax.set_box_aspect((1, 1, 1), zoom=1.05)
        ax.set_axis_off()

    def draw(k):
        for ax in axes:
            ax.view_init(20, 10 + 4 * k)
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-hartman",
    node=NODE,
    caption="Нелінійне сідло $\\dot x=x$, $\\dot y=-y+x^2$ (ліворуч) і його лінійна частина (праворуч). Тут заміна видна явно: $h(x,y)=(x,\\,y-\\frac{x^2}{3})$. Вихідний вус — парабола $y=\\frac{x^2}{3}$ (іржава) — стає віссю.",
)
def hartman(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.7), layout="constrained")
    t = np.linspace(0, 6, 300)
    for x0 in (0.02, 0.09, 0.3, -0.02, -0.09, -0.3):
        for u0 in (1.7, -1.7):
            x, u = x0 * np.exp(t), u0 * np.exp(-t)
            for ax, y in ((axes[0], u + x * x / 3), (axes[1], u)):
                keep = np.abs(x) < 1.75
                ax.plot(x[keep], y[keep], color=BLUE, lw=1.3)
                j = min(45, keep.sum() - 5)
                ax.annotate(
                    "",
                    (x[j + 4], y[j + 4]),
                    (x[j], y[j]),
                    arrowprops={"arrowstyle": "-|>", "color": BLUE},
                )
    s = np.linspace(-1.75, 1.75, 100)
    axes[0].plot(s, s * s / 3, color=RUST, lw=2.6)
    axes[1].plot(s, 0 * s, color=RUST, lw=2.6)
    for ax in axes:
        ax.plot([0, 0], [-1.6, 1.6], color=GREEN, lw=2.6)
        ax.plot(0, 0, "o", color=INK, ms=5)
        ax.set(xlim=(-1.75, 1.75), ylim=(-1.6, 1.6))
        ax.set_aspect("equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-barrier",
    node=NODE,
    caption="Вершина бар'єра на фазовій площині: ліворуч без тертя, праворуч $\\gamma=1{,}5\\omega$. Зелена пряма — вхідний вус, межа: вище за неї — реакція відбудеться, нижче — ні. Тертя повертає її крутіше: щоб дістатися вершини з тієї самої відстані, потрібна вдвічі більша швидкість.",
)
def barrier(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.7), layout="constrained")
    for ax, g in zip(axes, (0.0, 1.5), strict=True):
        minus, plus = T.barrier_rates(g)
        a = np.array([[0.0, 1], [1, -g]])
        q = np.linspace(-1.6, 1.6, 50)
        ax.fill_between(q, minus * q, 3, color=GOLD, alpha=0.17, lw=0)
        t = np.linspace(0, 7, 300)
        for q0 in (-1.5, 1.5):
            for f in (0.35, 0.75, 0.93, 1.07, 1.3):
                p = np.stack([expm(s * a) @ [q0, minus * q0 * f] for s in t], 1)
                keep = (np.abs(p[0]) < 1.6) & (np.abs(p[1]) < 4.5)
                stop = int(np.argmin(keep)) if not keep.all() else len(t)
                p = p[:, :stop]
                over = p[0, -1] * q0 < 0
                ax.plot(*p, color=RUST if over else BLUE, lw=1.4)
                if stop > 20:
                    ax.annotate(
                        "",
                        p[:, 14],
                        p[:, 10],
                        arrowprops={"arrowstyle": "-|>", "color": RUST if over else BLUE},
                    )
        ax.plot(q, minus * q, color=GREEN, lw=2.6)
        ax.plot(q, plus * q, color=GREY, lw=1.6, ls="--")
        ax.plot(0, 0, "o", color=INK, ms=5)
        ax.set(xlim=(-1.6, 1.6), ylim=(-2.6, 2.6), xlabel="$q$", ylabel=r"$\dot q$")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-cache",
    node=NODE,
    caption="База за кешем: частка теплого кешу $c$ і черга до бази $q$. Два стійкі режими (чорні точки) розділяє вхідний вус сідла (зелений). Втрата $5\\%$ кешу (сині) заліковується сама; втрата $12\\%$ (іржаві) кидає систему в режим, з якого вона самотужки не вийде.",
)
def cache(rng):
    f = T.cache_field()
    fig, ax = plt.subplots(figsize=(7.4, 4.2), layout="constrained")
    qs, cs = 0.1613538, 0.8273908
    base = np.array([cs, math.log(qs)])
    e = 1e-6
    j = np.stack(
        [(np.array(f(0, base + e * d)) - f(0, base - e * d)) / (2 * e) for d in np.eye(2)], 1
    )
    w, v = np.linalg.eig(j)
    into = np.real(v[:, int(np.argmin(w.real))])
    for sign in (1, -1):
        r = solve_ivp(
            lambda t, y: -np.array(f(t, y)),
            (0, 2000),
            base + sign * 1e-4 * into / abs(into[1]),
            method="LSODA",
            rtol=1e-9,
            atol=1e-11,
            events=_leave,
        )
        ax.plot(r.y[0], np.exp(r.y[1]), color=GREEN, lw=2.6)
    for c0, q0 in (
        (0.85, 0.007),
        (0.95, 0.4),
        (0.78, 0.007),
        (0.6, 0.003),
        (0.3, 0.003),
        (0.88, 2.0),
        (0.7, 3.0),
    ):
        r = solve_ivp(
            f, (0, 6000), [c0, math.log(q0)], method="LSODA", rtol=1e-8, atol=1e-10, max_step=20
        )
        tone = BLUE if r.y[0, -1] > 0.5 else RUST
        ax.plot(r.y[0], np.exp(r.y[1]), color=tone, lw=1.5)
        ax.plot(c0, q0, "o", color=tone, ms=4.5)
    for c, q in ((0.8969, 0.00696), (0.0982, 1.7817)):
        ax.plot(c, q, "o", color=INK, ms=8, zorder=5)
    ax.plot(cs, qs, "o", mfc="white", mec=INK, ms=8, mew=1.8, zorder=5)
    ax.set(
        yscale="log",
        xlim=(0, 1),
        ylim=(2e-3, 5),
        xlabel="частка теплого кешу",
        ylabel="черга, тисяч запитів",
        xticks=[0, 0.5, 1],
        xticklabels=["$0$", "$0{,}5$", "$1$"],
        yticks=[0.01, 0.1, 1],
        yticklabels=["$0{,}01$", "$0{,}1$", "$1$"],
    )
    ax.minorticks_off()
    return fig


def _leave(t, y):
    return min(y[0] - 0.02, 1.0 - y[0], y[1] - math.log(1.5e-3), math.log(6) - y[1])


_leave.terminal = True


@figure(
    f"{NODE}-plateau",
    node=NODE,
    caption="Двошарова лінійна мережа $\\frac{1}{2}(w_1w_2-1)^2$. Ліворуч спуск: нуль — сідло, вхідний вус — діагональ $w_2=-w_1$, мінімуми — дві гіперболи (золоті). Праворуч похибка з початків $10^{-2}$, $10^{-4}$, $10^{-6}$: щоразу менший старт подовжує плато на ту саму величину $\\ln100$.",
)
def plateau(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.6), layout="constrained", width_ratios=(1, 1.3))
    ax = axes[0]
    s = np.linspace(0.4, 2.2, 100)
    for sign in (1, -1):
        ax.plot(sign * s, sign / s, color=GOLD, lw=3)
        ax.plot([0, sign * 2], [0, -sign * 2], color=GREEN, lw=2.4)
    for u in np.arange(20) * TAU / 20 + 0.08:
        r = solve_ivp(
            lambda _, w: T.two_layer(w),
            (0, 8),
            [2.0 * math.cos(u), 2.0 * math.sin(u)],
            rtol=1e-7,
            max_step=0.05,
        )
        ax.plot(*r.y, color=BLUE, lw=1)
    for u in (0.7, 0.9, 3.84, 4.04):
        r = solve_ivp(
            lambda _, w: T.two_layer(w),
            (0, 14),
            [0.02 * math.cos(u), 0.02 * math.sin(u)],
            rtol=1e-7,
            max_step=0.05,
        )
        ax.plot(*r.y, color=RUST, lw=1.4)
    ax.plot(0, 0, "o", color=INK, ms=5)
    ax.set(xlim=(-2, 2), ylim=(-2, 2), xlabel="$w_1$", ylabel="$w_2$")
    ax.set_aspect("equal")
    _bare(ax)
    for eps, tone in ((1e-2, BLUE), (1e-4, GREEN), (1e-6, RUST)):
        r = solve_ivp(
            lambda _, w: T.two_layer(w), (0, 20), [eps, eps], rtol=1e-9, atol=1e-13, max_step=0.05
        )
        axes[1].plot(r.t, (r.y[0] * r.y[1] - 1) ** 2 / 2, color=tone, lw=2.2)
    axes[1].set(
        xlim=(0, 20),
        ylim=(0, 0.54),
        xlabel="$t$",
        ylabel="похибка",
        xticks=[0, 10, 20],
        yticks=[0, 0.5],
        yticklabels=["$0$", "$0{,}5$"],
    )
    return fig


@figure(
    f"{NODE}-pipe",
    node=NODE,
    caption="Обидва власні числа від'ємні, але збурення спершу *зростає* в $\\frac{\\mathrm{Re}}{4}$ разів, і лише потім гасне. Криві — $\\mathrm{Re}=100$, $300$, $1000$. Топологічно це той самий вузол, що й $\\dot x=-x$; різницю сховав гомеоморфізм.",
)
def pipe(rng):
    fig, ax = plt.subplots(figsize=(6.8, 3.4), layout="constrained")
    t = np.linspace(0, 4000, 600)
    for big, tone in ((100, BLUE), (300, GREEN), (1000, RUST)):
        x = big * (np.exp(-t / big) - np.exp(-2 * t / big))
        ax.plot(t, x, color=tone, lw=2.4)
        ax.plot(big * math.log(2), big / 4, "o", color=tone, ms=6)
    ax.plot(t, np.exp(-t / 1000), color=GREY, lw=1.6)
    ax.set(
        xlim=(0, 4000),
        ylim=(0, 270),
        xlabel="$t$",
        ylabel="підсилення",
        xticks=[0, 2000, 4000],
        yticks=[0, 25, 75, 250],
    )
    return fig
