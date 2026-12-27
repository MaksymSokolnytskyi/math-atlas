"""Гл. V §2 Шварца (т. 2, с. 8–37) — існування та єдиність: послідовні наближення (V, 2; 13), система
безпеки, неєдиність без умови Ліпшиця (15)–(16₂), апріорна оцінка (36), залежність від початкових даних
(58), перший інтеграл, поле на сфері (теорема 8₂)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

from mathkit.core import cauchy_problem as C
from mathkit.core import ode as D
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.05.02"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-picard",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Послідовні наближення для y' = cos(3x) − y·sin x, y(0) = 1. Починаємо зі сталої f₀ ≡ 1, далі fₙ = 1 + ∫₀ˣ L(ξ, fₙ₋₁) dξ. Кожне наближення виправляє попереднє: біля точки 0 крива стоїть на місці вже за кілька кроків, а правильна ділянка росте вшир. Сіра лінія — справжній розв'язок. Похибка спадає як (kx)ⁿ/n!, тож добуток k·x може бути й більшим за 1.",
)
def picard(rng):
    xs = np.linspace(0, 6, 301)
    fs = [f[:, 0] for f in C.picard(lambda x, y: np.cos(3 * x) - y * np.sin(x), xs, 0, 1.0, 9)]
    true = C.picard(lambda x, y: np.cos(3 * x) - y * np.sin(x), xs, 0, 1.0, 40)[-1][:, 0]
    fig, ax = plt.subplots(figsize=(7, 4.4), layout="constrained")
    ax.plot(xs, true, color=GREY, lw=5, alpha=0.6)
    ax.plot(0, 1, "o", color=RUST, ms=7, zorder=5)
    old = [ax.plot([], [], color=BLUE, lw=1, alpha=0.3)[0] for _ in fs]
    (cur,) = ax.plot([], [], color=RUST, lw=2.4)
    lab = ax.text(0.97, 0.93, "", transform=ax.transAxes, ha="right", fontsize=13, color=RUST)
    ax.set(xlim=(0, 6), ylim=(-1.8, 2.4), xlabel="$x$")
    _spines(ax)
    per = 11

    def update(k):
        n, r = divmod(k, per)
        n = min(n, len(fs) - 1)
        s = min(1.0, r / 6)
        s = s * s * (3 - 2 * s)
        nxt = fs[min(n + 1, len(fs) - 1)]
        cur.set_data(xs, (1 - s) * fs[n] + s * nxt)
        for i, ln in enumerate(old):
            ln.set_data(xs, fs[i]) if i <= n else ln.set_data([], [])
        lab.set_text(rf"$f_{{{min(n + (s > 0.5), len(fs) - 1)}}}$")
        return cur, lab, *old

    return FuncAnimation(fig, update, frames=per * (len(fs) - 1) + 10)


@figure(
    f"{NODE}-safety",
    node=NODE,
    caption="Система безпеки для y' = 1 + y², y(0) = 0. Ліворуч: у смузі |y| ≤ R нахил не більший за M = 1 + R², тож крива лежить між прямими нахилів ±M (сірий клин) і не може вийти зі смуги раніше ніж за R/M. Праворуч: довжина R/(1 + R²) залежно від R; найкраща — 1/2 при R = 1. Справжній розв'язок tg x живе довше, до π/2: інтервал безпеки гарантований, але не найбільший.",
)
def safety(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(10, 4.2), width_ratios=(1.35, 1), layout="constrained"
    )
    x = np.linspace(-1.35, 1.35, 300)
    a.add_patch(Rectangle((-0.5, -1), 1, 2, facecolor=BLUE, alpha=0.13, edgecolor=BLUE, lw=1.4))
    t = np.array([0, 0.5])
    for s in (-1, 1):
        a.fill_between(s * t, -2 * t, 2 * t, color=GREY, alpha=0.45, lw=0)
    a.plot(x, np.tan(x), color=RUST, lw=2.4)
    a.axvline(math.pi / 2, color=GREY, ls="--")
    a.axvline(-math.pi / 2, color=GREY, ls="--")
    a.plot(0, 0, "o", color=INK, ms=6)
    a.text(-0.5, 1.12, r"$J\times B$", color=BLUE, fontsize=12)
    a.text(math.pi / 2 - 0.05, -2.6, r"$\pi/2$", ha="right", color=INK)
    a.set(xlim=(-1.75, 1.75), ylim=(-3, 3), xlabel="$x$", ylabel="$y$")
    r = np.linspace(0, 4, 200)
    b.plot(r, r / (1 + r * r), color=BLUE, lw=2)
    b.plot(1, 0.5, "o", color=RUST, ms=8)
    b.axhline(math.pi / 2, color=GREY, ls="--")
    b.text(3.9, math.pi / 2 + 0.03, r"$\pi/2$", ha="right", color=INK)
    b.set(xlabel="$R$", ylabel="$R/M(R)$", ylim=(0, 1.75), xlim=(0, 4))
    for ax in (a, b):
        _spines(ax)
    return fig


@figure(
    f"{NODE}-uniqueness",
    node=NODE,
    caption="Дві перешкоди. Ліворуч: y' = 3y^{2/3}, умова Ліпшиця порушена на осі. З точки (0, 0) можна йти по осі як завгодно довго і зійти з неї будь-де, тож у момент x = 1 досяжні всі значення з [0, 1] (рудий відрізок). Праворуч: y' = −y², поле гладке, розв'язки єдині й не перетинаються, але кожен ненульовий тікає на нескінченність за скінченний час в один із боків (пунктир — x = c для чотирьох розв'язків).",
)
def uniqueness(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
    x = np.linspace(-1.3, 1.45, 400)
    for s in np.linspace(0, 1.2, 7):
        a.plot(x, C.cubic_family(x, -1e9, s), color=BLUE, lw=1.4)
    for s in np.linspace(-1, 0, 6):
        a.plot(x, C.cubic_family(x, s, 1e9), color=GREEN, lw=1.4)
    a.plot([1, 1], [0, 1], color=RUST, lw=5, solid_capstyle="round", zorder=4)
    a.plot(0, 0, "o", color=INK, ms=7, zorder=5)
    a.set(xlim=(-1.3, 1.45), ylim=(-1.6, 1.9), title=r"$y'=3y^{2/3}$", xlabel="$x$")
    x = np.linspace(-3, 3, 1201)
    for c, col in ((-2, BLUE), (-1, BLUE), (-0.4, BLUE), (0.4, GREEN), (1, GREEN), (2, GREEN)):
        y = 1 / (x - c)
        keep = (x > c) if c < 0 else (x < c)
        b.plot(x[keep], y[keep], color=col, lw=1.6)
        if abs(c) != 0.4:
            b.axvline(c, color=col, ls=":", lw=1)
    b.axhline(0, color=PURPLE, lw=1.8)
    b.axvline(0, color=GREY, lw=0.8)
    b.set(xlim=(-3, 3), ylim=(-4, 4), title=r"$y'=-y^2$", xlabel="$x$")
    for ax in (a, b):
        _spines(ax)
    return fig


@figure(
    f"{NODE}-a-priori",
    node=NODE,
    caption="Апріорна оцінка. Сині криві — норми розв'язків 40 випадкових систем на площині з тією самою оцінкою ‖L(x, y)‖ ≤ μ‖y‖ + ν, μ = 0,8, ν = 0,5, і ‖y₀‖ = 1. Жодної системи ми не розв'язували «в загальному вигляді», але всі вони лежать під рудою кривою (1 + ν/μ)e^{μx} − ν/μ — розв'язком одного скалярного рівняння z' = μz + ν.",
)
def a_priori(rng):
    mu, nu = 0.8, 0.5
    fig, ax = plt.subplots(figsize=(6.6, 4.3), layout="constrained")
    for _ in range(40):
        q = rng.normal(size=(2, 2))
        q *= mu / np.linalg.norm(q, 2)
        v = rng.normal(size=2)
        v *= nu / np.linalg.norm(v)
        w, ph = rng.uniform(0.2, 2.5), rng.uniform(0, 6)
        y0 = rng.normal(size=2)
        y0 /= np.linalg.norm(y0)
        xs, z = D.rk4(
            lambda x, y, q=q, v=v, w=w, ph=ph: q @ y * math.cos(w * x + ph) + v * math.sin(w * x),
            0,
            y0,
            3.0,
            200,
        )
        ax.plot(xs, np.linalg.norm(z, axis=1), color=BLUE, lw=0.9, alpha=0.6)
    xs = np.linspace(0, 3, 200)
    ax.plot(xs, C.gronwall(1, mu, nu, xs), color=RUST, lw=2.6)
    ax.text(2.35, 11.5, "$g(x)$", color=RUST, ha="right", fontsize=13)
    ax.set(xlabel="$x$", ylabel=r"$\|f(x)\|$", xlim=(0, 3), ylim=(0, 17))
    _spines(ax)
    return fig


@figure(
    f"{NODE}-flow",
    node=NODE,
    kind="webp",
    fps=16,
    caption="Неперервна залежність від початкових даних. Коло початкових станів маятника рухається разом із розв'язками: у кожен момент це замкнена крива без самоперетинів (єдиність), вона неперервно деформується (теорема 5) і лежить у крузі радіуса δe^{kt} навколо руху центра (сіре коло, k = 1, швидко виходить за рамку). Оцінка Гронуолла правильна, але дуже груба: насправді коло сильно витягується вздовж потоку, а площа не змінюється.",
)
def flow(rng):
    fig, ax = plt.subplots(figsize=(7.6, 4.6), layout="constrained")
    gx, gy = np.meshgrid(np.linspace(-3.6, 3.6, 21), np.linspace(-2.6, 2.6, 13))
    ax.quiver(gx, gy, gy, -np.sin(gx), color=GREY, width=0.0022, scale=60)
    t = np.linspace(0, 2 * math.pi, 161)
    d, n = 0.35, 90
    start = np.stack([1.9 + d * np.cos(t), d * np.sin(t)], 1)
    start = np.concatenate([[[1.9, 0]], start])
    path = np.array([D.rk4(D.pendulum, 0, z, 6.0, n)[1] for z in start])  # точка × час × 2
    ax.plot(*path[0].T, color=BLUE, lw=1, ls="--", alpha=0.7)
    (poly,) = ax.fill(*start[1:].T, color=RUST, alpha=0.45, lw=0)
    (edge,) = ax.plot([], [], color=RUST, lw=2)
    (mid,) = ax.plot([], [], "o", color=INK, ms=5)
    disc = plt.Circle((0, 0), d, fill=False, color=GREY, lw=1.4)
    ax.add_patch(disc)
    ax.set(
        xlim=(-3.6, 3.6), ylim=(-2.6, 2.6), xlabel=r"$\theta$", ylabel=r"$\theta'$", aspect="equal"
    )
    _spines(ax)

    def update(k):
        k = min(k, n)
        z = path[1:, k]
        poly.set_xy(z)
        edge.set_data(*z.T)
        mid.set_data([path[0, k, 0]], [path[0, k, 1]])
        disc.center = tuple(path[0, k])
        disc.set_radius(d * math.exp(6.0 * k / n))
        return poly, edge, mid, disc

    return FuncAnimation(fig, update, frames=n + 10)


@figure(
    f"{NODE}-first-integral",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Перший інтеграл рівнянь Лотки — Вольтерри x' = x(1 − y), y' = y(x − 1): функція H = x − ln x + y − ln y стала вздовж кожного розв'язку. Розв'язки — лінії рівня поверхні H. Лінії рівня замкнені й обмежені, тож розв'язки існують при всіх t і періодичні, хоча умова зростання теореми 4 тут не виконана.",
)
def first_integral(rng):
    fig = plt.figure(figsize=(6.4, 5.2))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    # сітка з променів від точки рівноваги (1, 1) до лінії рівня H = 4, щоб край поверхні був гладким
    ang = np.linspace(0, 2 * math.pi, 121)
    rim = []
    for p in ang:
        lo, hi = (
            0.0,
            min(1 / max(-math.cos(p), 1e-9), 1 / max(-math.sin(p), 1e-9), 20.0) * (1 - 1e-12),
        )
        for _ in range(60):
            m = (lo + hi) / 2
            z = np.array([1 + m * math.cos(p), 1 + m * math.sin(p)])
            lo, hi = (m, hi) if C.lotka_volterra_integral(z) < 4 else (lo, m)
        rim.append(lo)
    r = np.linspace(1e-3, 1, 30)[:, None] * np.array(rim)
    x, y = 1 + r * np.cos(ang), 1 + r * np.sin(ang)
    h = C.lotka_volterra_integral(np.stack([x, y], -1))
    ax.plot_surface(x, y, h, color=BLUE, alpha=0.2, lw=0, rcount=30, ccount=121, shade=False)
    for x0, c in ((1.5, GREEN), (2.2, GOLD), (3.0, RUST)):
        _, z = D.rk4(C.lotka_volterra, 0, [x0, 1.0], 12, 3000)
        k = np.flatnonzero((z[:-1, 1] < 1) & (z[1:, 1] >= 1))
        z = z[: k[0] + 2]
        lev = C.lotka_volterra_integral(z)
        ax.plot(z[:, 0], z[:, 1], lev, color=c, lw=2.4, zorder=5)
        ax.plot(z[:, 0], z[:, 1], 1.2 * np.ones(len(z)), color=c, lw=1.4, alpha=0.8, zorder=1)
    ax.plot([1, 1], [1, 1], [1.2, 2], color=GREY, lw=1, ls=":")
    ax.set(xlabel="$x$", ylabel="$y$", zlabel="$H$", zlim=(1.2, 4.6))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    ax.view_init(elev=28, azim=-60)
    fig.subplots_adjust(0, 0, 1, 1)
    return spin(fig, frames=72, sweep=360)


@figure(
    f"{NODE}-sphere",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Поле на многовиді: x' = 𝒜x − (𝒜x, x)x дотичне до сфери, тож розв'язки з неї не сходять (наслідок теореми 8₂), а через компактність живуть вічно. Рудим — стійка вісь: власний вектор найбільшого власного числа, зеленим — нестійка вісь найменшого. Майже всі траєкторії течуть від зелених точок до рудих: це неперервний степеневий метод, він же правило Ойї для головної компоненти.",
)
def sphere(rng):
    fig = plt.figure(figsize=(5.6, 5.4))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    a = np.diag([1.0, 0.35, -0.8])
    u, v = np.meshgrid(np.linspace(0, 2 * math.pi, 40), np.linspace(0, math.pi, 22))
    ax.plot_surface(
        np.cos(u) * np.sin(v),
        np.sin(u) * np.sin(v),
        np.cos(v),
        color=BLUE,
        alpha=0.1,
        lw=0,
        shade=False,
    )
    for sgn in (-1, 1):
        for p in np.linspace(0, 2 * math.pi, 14, endpoint=False) + 0.2:
            z0 = np.array([0.08 * math.cos(p), 0.08 * math.sin(p), sgn])
            z0 /= np.linalg.norm(z0)
            z = np.array([C.oja_solution(a, z0, t) for t in np.linspace(0, 9, 120)])
            ax.plot(*z.T, color=BLUE, lw=1.3, alpha=0.8, zorder=2)
    ax.plot([-1, 1], [0, 0], [0, 0], "o", color=RUST, ms=10, zorder=5)
    ax.plot([0, 0], [0, 0], [-1, 1], "o", color=GREEN, ms=8, zorder=5)
    ax.plot([0, 0], [-1, 1], [0, 0], "o", color=GOLD, ms=7, zorder=5)
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=1.35)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.view_init(elev=22, azim=-50)
    fig.subplots_adjust(0, 0, 1, 1)
    return spin(fig, frames=72, sweep=360)
