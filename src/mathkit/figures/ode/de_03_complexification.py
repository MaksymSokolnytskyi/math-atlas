"""Арнольд, §18 — множення на i та спряження, блоки ᴿA і спектр, розклад az + bz̄, похідна кривої;
обертове поле мотора, гравітаційна лінза, уявний крок, дзеркальна частота."""

from __future__ import annotations

import cmath
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import complexification as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.18"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _vec(ax, z, tone, w=2.4, start=0j):
    ax.annotate(
        "",
        (start.real + z.real, start.imag + z.imag),
        (start.real, start.imag),
        arrowprops={
            "arrowstyle": "-|>",
            "color": tone,
            "lw": w,
            "mutation_scale": 16,
            "shrinkA": 0,
            "shrinkB": 0,
        },
    )


@figure(
    f"{NODE}-structure",
    node=NODE,
    caption="Комплексифікація $\\mathbb R^n$ — дві його копії, дійсна й уявна. Ліворуч: множення на $i$ переводить дійсну копію в уявну, а уявну — в дійсну з мінусом. Праворуч: спряження $\\sigma$ — дзеркало, що тримає дійсну копію на місці.",
)
def structure(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.6), layout="constrained")
    for ax in axes:
        ax.plot([-1.3, 1.3], [0, 0], color=BLUE, lw=2.4)
        ax.plot([0, 0], [-1.3, 1.3], color=RUST, lw=2.4)
        ax.text(1.14, 0.09, r"$\mathbb{R}^n$", fontsize=14, color=BLUE)
        ax.text(0.08, 1.14, r"$i\mathbb{R}^n$", fontsize=14, color=RUST)
        ax.set(xlim=(-1.45, 1.6), ylim=(-1.35, 1.4))
        ax.set_aspect("equal")
        ax.set_axis_off()
    z = 0.95 * cmath.exp(0.45j)
    for k, tone in enumerate((INK, GREEN, GREEN, GREEN)):
        _vec(axes[0], z * 1j**k, tone, 2.6 if k < 2 else 1.4)
        s = np.linspace(0.45 + k * TAU / 4 + 0.1, 0.45 + (k + 1) * TAU / 4 - 0.16, 30)
        if k < 3:
            axes[0].plot(0.45 * np.cos(s), 0.45 * np.sin(s), color=GREY, lw=1.3)
            axes[0].annotate(
                "",
                (0.45 * math.cos(s[-1]), 0.45 * math.sin(s[-1])),
                (0.45 * math.cos(s[-4]), 0.45 * math.sin(s[-4])),
                arrowprops={"arrowstyle": "-|>", "color": GREY},
            )
    axes[0].text(0.95, 0.5, r"$z$", fontsize=14)
    axes[0].text(-0.62, 0.86, r"$Iz$", fontsize=14)
    axes[0].text(-1.2, -0.52, r"$-z$", fontsize=14)
    _vec(axes[1], z, INK, 2.6)
    _vec(axes[1], z.conjugate(), GREEN, 2.6)
    axes[1].plot([z.real] * 2, [-z.imag, z.imag], color=GREY, lw=1.3, ls="--")
    axes[1].text(0.93, 0.45, r"$z$", fontsize=14)
    axes[1].text(0.93, -0.53, r"$\sigma z=\bar z$", fontsize=14)
    return fig


@figure(
    f"{NODE}-blocks",
    node=NODE,
    caption="Комплексна матриця $A=\\alpha+i\\beta$ розміром $6\\times6$ після оречевлення стає дійсною $12\\times12$ з повтореними блоками $\\alpha$, $-\\beta$, $\\beta$, $\\alpha$. Праворуч спектр: до власних чисел $A$ (кружки) додаються їхні дзеркальні копії (кільця).",
)
def blocks(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.2), layout="constrained")
    a = (rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))) / math.sqrt(6)
    a = a + 0.35j * np.eye(6)
    top = 0.95
    pair = np.concatenate([a.real, np.full((6, 1), np.nan), a.imag], axis=1)
    axes[0].imshow(pair, cmap="RdBu", vmin=-top, vmax=top)
    axes[0].set(xlabel=r"$\alpha$ і $\beta$")
    axes[1].imshow(C.realify(a), cmap="RdBu", vmin=-top, vmax=top)
    axes[1].axhline(5.5, color=INK, lw=1.6)
    axes[1].axvline(5.5, color=INK, lw=1.6)
    axes[1].set(xlabel=r"${}^{\mathbb{R}}\!A$")
    w = np.linalg.eigvals(a)
    ax = axes[2]
    ax.axhline(0, color=GREY, lw=1)
    ax.plot(w.real, w.imag, "o", color=BLUE, ms=9)
    ax.plot(w.real, -w.imag, "o", mfc="none", mec=RUST, ms=9, mew=1.8)
    r = 1.15 * np.abs(w).max()
    ax.set(xlim=(-r, r), ylim=(-r, r), xlabel=r"$\lambda$ і $\bar\lambda$")
    ax.set_aspect("equal")
    for ax in axes:
        _bare(ax)
    for side in axes[0].spines.values():
        side.set_visible(False)
    return fig


@figure(
    f"{NODE}-split",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Будь-який дійсний лінійний оператор площини — це $z\\mapsto az+b\\bar z$. Коли $z$ обходить коло, $az$ (синій) крутиться в один бік, $b\\bar z$ (іржавий) — в інший, і кінець малює еліпс. Півосі $|a|+|b|$ і $|a|-|b|$: де стрілки співнапрямлені й де протилежні.",
)
def split(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.9), layout="constrained", width_ratios=(1, 1.45))
    m = np.array([[1.5, 0.75], [-0.05, 0.85]])
    a, b = C.split(m)
    s = np.linspace(0, TAU, 240)
    z = np.exp(1j * s)
    image = a * z + b * z.conj()
    axes[0].plot(z.real, z.imag, color=GREY, lw=2)
    ray = axes[0].plot([], [], "-o", color=INK, lw=2, ms=7, markevery=[1])[0]
    axes[1].plot(image.real, image.imag, color=PALE, lw=3.4)
    top = np.exp(0.5j * (cmath.phase(b) - cmath.phase(a)))
    for u in (top, top * 1j):
        p = a * u + b * np.conj(u)
        axes[1].plot([-p.real, p.real], [-p.imag, p.imag], color=GREY, lw=1, ls="--")
    trail = axes[1].plot([], [], color=INK, lw=2)[0]
    one = axes[1].plot([], [], color=BLUE, lw=3)[0]
    two = axes[1].plot([], [], color=RUST, lw=3)[0]
    end = axes[1].plot([], [], "o", color=INK, ms=7)[0]
    for ax, r in zip(axes, (1.25, 1.95), strict=True):
        ax.plot(0, 0, "o", color=INK, ms=4)
        ax.set(xlim=(-r, r), ylim=(-1.35, 1.35))
        ax.set_aspect("equal")
        ax.set_axis_off()

    def draw(k):
        u = cmath.exp(1j * TAU * k / 100)
        p, q = a * u, b * u.conjugate()
        ray.set_data([0, u.real], [0, u.imag])
        one.set_data([0, p.real], [0, p.imag])
        two.set_data([p.real, (p + q).real], [p.imag, (p + q).imag])
        end.set_data([(p + q).real], [(p + q).imag])
        n = int(240 * k / 100) + 1
        trail.set_data(image[:n].real, image[:n].imag)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-motor",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Три нерухомі котушки, струми зсунуті на третину періоду. Кожна дає поле лише вздовж своєї осі (кольорові стрілки), а сума (чорна) — вектор сталої довжини, що рівномірно обертається. Праворуч — те саме з одною котушкою: поле лише хитається, тобто є сумою двох зустрічних обертань (сірі).",
)
def motor(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.9), layout="constrained")
    ax = axes[0]
    s = np.linspace(0, TAU, 200)
    ax.plot(1.5 * np.cos(s), 1.5 * np.sin(s), color=PALE, lw=2)
    tones = (BLUE, GREEN, GOLD)
    arms = []
    for k, tone in enumerate(tones):
        u = cmath.exp(1j * TAU * k / 3)
        for sign in (1, -1):
            c = sign * 1.85 * u
            turn = 1j * u * 0.2
            ax.plot(
                [(c - turn).real, (c + turn).real],
                [(c - turn).imag, (c + turn).imag],
                color=tone,
                lw=9,
                solid_capstyle="butt",
            )
        arms.append(ax.plot([], [], color=tone, lw=3.2)[0])
    links = [ax.plot([], [], color=GREY, lw=1, ls="--")[0] for _ in range(1)]
    total = ax.plot([], [], color=INK, lw=4.5, solid_capstyle="round")[0]
    head = ax.plot([], [], "o", color=INK, ms=8)[0]
    ax2 = axes[1]
    ax2.plot(0.5 * np.cos(s), 0.5 * np.sin(s), color=PALE, lw=1.4)
    for sign in (1, -1):
        ax2.plot([1.85 * sign] * 2, [-0.2, 0.2], color=BLUE, lw=9, solid_capstyle="butt")
    pair = [ax2.plot([], [], color=GREY, lw=3)[0] for _ in range(2)]
    swing = ax2.plot([], [], color=INK, lw=4.5, solid_capstyle="round")[0]
    for a in axes:
        a.set(xlim=(-2.1, 2.1), ylim=(-2.0, 2.0))
        a.set_aspect("equal")
        a.set_axis_off()

    def draw(k):
        t = TAU * k / 90
        at = 0j
        chain = [0j]
        for j, arm in enumerate(arms):
            v = math.cos(t - TAU * j / 3) * cmath.exp(1j * TAU * j / 3)
            arm.set_data([0, v.real], [0, v.imag])
            at += v
            chain.append(at)
        links[0].set_data([p.real for p in chain], [p.imag for p in chain])
        total.set_data([0, at.real], [0, at.imag])
        head.set_data([at.real], [at.imag])
        for sign, line in zip((1, -1), pair, strict=True):
            v = 0.5 * cmath.exp(1j * sign * t)
            line.set_data([0, v.real], [0, v.imag])
        swing.set_data([0, math.cos(t)], [0, 0])
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-lens",
    node=NODE,
    caption="Ділянка неба до і після слабкої лінзи (зсув тут перебільшено до $0{,}15$). Кожна галактика й сама витягнута в якийсь бік, тому на окремій нічого не видно. Але середня витягнутість, що ліворуч майже нульова, праворуч показує напрямок (стрілка-риска в кутку).",
)
def lens(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.0), layout="constrained")
    n = 110
    own = 0.22 * np.sqrt(rng.random(n)) * np.exp(1j * TAU * rng.random(n))
    place = []
    while len(place) < n:
        p = rng.uniform(-1, 1, 2)
        if all(np.hypot(*(p - q)) > 0.12 for q in place) and (p[0] > -0.7 or p[1] > -0.62):
            place.append(p)
        if len(place) < n and rng.random() < 0.0005:
            break
    s = np.linspace(0, TAU, 40)
    ring = np.exp(1j * s)
    shear = 0.15 * cmath.exp(2j * math.radians(35))
    for ax, g in zip(axes, (0j, shear), strict=True):
        view = np.linalg.inv(C.join(1, -g))
        total = 0
        for p, e in zip(place, own, strict=False):
            m = view @ C.join(1, e)
            total += C.ellipticity(m)
            a, b = C.split(m)
            q = 0.045 * (a * ring + b * ring.conj())
            ax.fill(
                p[0] + q.real, p[1] + q.imag, color=plt.cm.YlOrBr(0.15 + 0.4 * rng.random()), lw=0
            )
        mean = total / len(place)
        u = 1.1 * abs(mean) / 0.15 * 0.13 * cmath.exp(0.5j * cmath.phase(mean))
        ax.plot(
            [-0.86 - u.real, -0.86 + u.real],
            [-0.82 - u.imag, -0.82 + u.imag],
            color=RUST,
            lw=5,
            solid_capstyle="round",
        )
        ax.set(xlim=(-1.06, 1.06), ylim=(-1.02, 1.02))
        ax.set_aspect("equal")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-step",
    node=NODE,
    caption="Похибка чисельної похідної залежно від кроку $h$. Звичайна різниця (іржава) і центральна (золота) спершу поліпшуються, а потім гинуть: віднімаються майже рівні числа. Уявний крок $\\operatorname{Im}f(x+ih)/h$ (синій) нічого не віднімає — і доходить до точності машини.",
)
def step(rng):
    fig, ax = plt.subplots(figsize=(6.6, 3.8), layout="constrained")

    def f(x):
        return np.exp(x) / (np.cos(x) ** 3 + np.sin(x) ** 3) ** 0.5

    x = 0.7
    exact = C.complex_step(f, x)
    h = 10.0 ** np.linspace(-20, -1, 77)
    floor = 1e-17
    ax.loglog(h, np.abs((f(x + h) - f(x)) / h - exact) + floor, color=RUST, lw=2, label="різниця")
    ax.loglog(
        h,
        np.abs((f(x + h) - f(x - h)) / (2 * h) - exact) + floor,
        color=GOLD,
        lw=2,
        label="центральна",
    )
    ax.loglog(
        h,
        [abs(C.complex_step(f, x, u) - exact) + floor for u in h],
        color=BLUE,
        lw=2.6,
        label="уявний крок",
    )
    ax.set(
        xlabel="$h$",
        ylabel="похибка",
        xticks=[1e-20, 1e-15, 1e-10, 1e-5, 1e-1],
        yticks=[1e-16, 1e-8, 1],
        ylim=(3e-18, 30),
    )
    ax.minorticks_off()
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.0, 0.72))
    return fig


@figure(
    f"{NODE}-image",
    node=NODE,
    caption="Спектр на виході приймача. Ідеально (ліворуч) є одна станція, на частоті $+f$. Якщо канал $Q$ підсилено на $5\\%$ більше і зсунуто на $3^\\circ$, з'являється дзеркальний привид на $-f$, на $29$ дБ слабший.",
)
def image(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.0), layout="constrained", sharey=True)
    n = 4096
    t = np.arange(n) / n
    noise = (rng.normal(size=n) + 1j * rng.normal(size=n)) * 0.012
    z = np.exp(2j * np.pi * 600 * t) * (1 + 0.5 * np.cos(2 * np.pi * 40 * t)) + noise
    win = np.hanning(n)
    for ax, (g, d), tone in zip(
        axes, ((1.0, 0.0), (1.05, math.radians(3))), (BLUE, RUST), strict=True
    ):
        a, b = C.receiver(g, d)
        y = a * z + b * z.conj()
        p = 20 * np.log10(np.abs(np.fft.fftshift(np.fft.fft(y * win))) / win.sum())
        ax.plot(np.arange(-n // 2, n // 2), p, color=tone, lw=0.9)
        ax.set(
            xlim=(-1000, 1000),
            ylim=(-85, 5),
            xticks=[-600, 0, 600],
            xticklabels=["$-f$", "$0$", "$f$"],
            yticks=[-80, -40, 0],
        )
    axes[0].set(ylabel="дБ")
    return fig
