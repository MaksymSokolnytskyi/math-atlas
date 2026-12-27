"""Гл. 9 §2 Вінберга (с. 386–395) — ідеали як підрешітки, поле чи ні, три площини ℝ[t]/(t² + pt + q),
функції на колі як факторалгебра, згортка й Фур'є, ідеали ℤ₁₂; ящик з виродженням, код Геммінга."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

from mathkit.core import ideals as I
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.09.02"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["left", "bottom"]].set_color(GREY)
    ax.tick_params(colors=INK, length=3)


@figure(
    f"{NODE}-gaussian-quotient",
    node=NODE,
    caption="Факторкільце ℤ[i]/(u) для трьох u. Вузли одного кольору — один суміжний клас; обведені вузли — сам ідеал (u), повернута й розтягнута копія решітки. Класів рівно N(u) = |u|² — стільки, скільки вузлів у квадраті зі сторонами u та iu. Для u = 2 + i класів 5, і вони утворюють поле ℤ₅.",
)
def gaussian_quotient(rng):
    fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.9), layout="constrained")
    cols = [RUST, BLUE, GOLD, GREEN, PURPLE, "#6fa8a0", "#c98a9b", "#8a8a5c", "#7a6a9b"]
    for ax, u, name in zip(axs, ((1, 1), (2, 1), (3, 0)), ("1+i", "2+i", "3"), strict=True):
        reps = [(0, 0)]
        for a in range(-4, 5):
            for b in range(-4, 5):
                same = [I.g_divmod((a - r[0], b - r[1]), u)[1] == (0, 0) for r in reps]
                if not any(same):
                    reps.append((a, b))
                    same.append(True)
                k = same.index(True)
                ax.plot(a, b, "o", color=cols[k], ms=9)
                if k == 0:
                    ax.plot(a, b, "o", mfc="none", mec=INK, ms=14, mew=1.3)
        sq = np.array([(0, 0), u, (u[0] - u[1], u[1] + u[0]), (-u[1], u[0]), (0, 0)])
        ax.fill(*sq.T, color=INK, alpha=0.08, lw=0)
        ax.plot(*sq.T, color=INK, lw=1.4)
        ax.set(
            title=f"$u={name}$: класів {I.g_norm(u)}",
            aspect="equal",
            xticks=[],
            yticks=[],
            xlim=(-4.6, 4.6),
            ylim=(-4.6, 4.6),
        )
        for s in ax.spines.values():
            s.set_visible(False)
    return fig


@figure(
    f"{NODE}-field-or-not",
    node=NODE,
    caption="Теорема 4 на таблицях множення: ℤ₂[t]/(f), 8 елементів, номер елемента — його двійкові коефіцієнти. Ліворуч f = t³ + t + 1 незвідний: у кожному рядку ненульової частини кожен елемент трапляється рівно раз — поле. Праворуч f = t³ + 1 = (t + 1)(t² + t + 1): чорні клітинки — добутки ненульових елементів, що дорівнюють нулю.",
)
def field_or_not(rng):
    fig, axs = plt.subplots(1, 2, figsize=(8.8, 4.4), layout="constrained")
    cmap = ListedColormap([INK] + [plt.cm.YlOrBr(0.08 + 0.085 * k) for k in range(7)])
    for ax, f, name in zip(axs, ([1, 1, 0, 1], [1, 0, 0, 1]), ("t^3+t+1", "t^3+1"), strict=True):
        t = I.quotient_table(f, 2)[1:, 1:]
        ax.imshow(t, cmap=cmap, vmin=0, vmax=7)
        for i in range(7):
            for j in range(7):
                ax.text(
                    j,
                    i,
                    str(t[i, j]),
                    ha="center",
                    va="center",
                    fontsize=11,
                    color="white" if t[i, j] == 0 else INK,
                )
        ax.set(
            title=f"$f={name}$",
            xticks=range(7),
            yticks=range(7),
            xticklabels=range(1, 8),
            yticklabels=range(1, 8),
        )
        ax.tick_params(length=0, colors=INK)
        for s in ax.spines.values():
            s.set_visible(False)
    return fig


@figure(
    f"{NODE}-three-planes",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Три факторалгебри ℝ[t]/(t² + 1), ℝ[t]/(t²), ℝ[t]/(t² − 1) — та сама площина {a + bt} з трьома різними множеннями. Множимо сітку на exp(θt) при зростанні θ. Перша дає поворот (комплексні числа), друга — зсув (дуальні числа, перетворення Галілея), третя — гіперболічний поворот (перетворення Лоренца). Руда крива — орбіта одиниці: коло, пряма, гіпербола.",
)
def three_planes(rng):
    fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.9), layout="constrained")
    g = np.linspace(-1, 1, 5)
    segs = [np.array([[x, x], [-1, 1]]) for x in g] + [np.array([[-1, 1], [y, y]]) for y in g]
    th = np.linspace(-1.25, 1.25, 120)
    mats = [
        lambda s: np.array([[math.cos(s), -math.sin(s)], [math.sin(s), math.cos(s)]]),
        lambda s: np.array([[1, 0], [s, 1.0]]),
        lambda s: np.array([[math.cosh(s), math.sinh(s)], [math.sinh(s), math.cosh(s)]]),
    ]
    titles = ("$t^2=-1$", "$t^2=0$", "$t^2=1$")
    art = []
    for k, (ax, m, name) in enumerate(zip(axs, mats, titles, strict=True)):
        for s in segs:
            ax.plot(*s, color=GREY, lw=0.7)
        orb = np.array([m(s * (2.6 if k == 0 else 1))[:, 0] for s in th])
        ax.plot(*orb.T, color=RUST, lw=1.4, alpha=0.8)
        if k == 2:
            ax.plot([-2, 2], [-2, 2], color=GOLD, lw=0.9, ls="--")
            ax.plot([-2, 2], [2, -2], color=GOLD, lw=0.9, ls="--")
        lines = [ax.plot([], [], color=BLUE, lw=1.3)[0] for _ in segs]
        (dot,) = ax.plot([], [], "o", color=RUST, ms=8)
        ax.set(title=name, xlim=(-2, 2), ylim=(-2, 2), aspect="equal", xticks=[], yticks=[])
        for s in ax.spines.values():
            s.set_visible(False)
        art.append((m, lines, dot))
    n = 96

    def update(f):
        s = 0.95 * math.sin(2 * math.pi * f / n)
        for k, (m, lines, dot) in enumerate(art):
            a = m(s * (1.6 if k == 0 else 1))
            for ln, sg in zip(lines, segs, strict=True):
                ln.set_data(*(a @ sg))
            dot.set_data([a[0, 0]], [a[1, 0]])
        return []

    return FuncAnimation(fig, update, frames=n, blit=False)


@figure(
    f"{NODE}-functions-on-circle",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Чому факторалгебра ℝ[x, y]/(x² + y² − 1) — це многочлени на колі. Синя поверхня — f = x² − y² + 0,3x, руда — f + g·(x² + y² − 1) з різними g. Поверхні різні, але над колом (золоте) збігаються: у факторалгебрі це один елемент. Дужка (I) забуває все, що відбувається поза колом.",
)
def functions_on_circle(rng):
    fig = plt.figure(figsize=(6.4, 5.2))
    ax = fig.add_axes((0, 0, 1, 1), projection="3d", computed_zorder=False)
    r, t = np.meshgrid(np.linspace(0, 1.28, 16), np.linspace(0, 2 * math.pi, 61))
    x, y = r * np.cos(t), r * np.sin(t)
    base = x**2 - y**2 + 0.3 * x
    ax.plot_surface(
        x, y, base, color=BLUE, alpha=0.3, lw=0, shade=False, rcount=61, ccount=16, zorder=1
    )
    s = np.linspace(0, 2 * math.pi, 200)
    ax.plot(np.cos(s), np.sin(s), np.cos(2 * s) + 0.3 * np.cos(s), color=GOLD, lw=4, zorder=9)
    ax.plot(np.cos(s), np.sin(s), 0 * s - 1.9, color=GREY, lw=1.5, zorder=0)
    ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.9, 1.9))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=1.15)
    ax.view_init(elev=24, azim=-55)
    keep = []
    n = 96

    def update(k, _t):
        while keep:
            keep.pop().remove()
        a = 2 * math.pi * k / n
        g = 0.9 * math.sin(a) + 0.8 * math.sin(2 * a) * y
        keep.append(
            ax.plot_wireframe(
                x,
                y,
                base + g * (x**2 + y**2 - 1),
                color=RUST,
                lw=0.7,
                alpha=0.85,
                rcount=30,
                ccount=8,
                zorder=5,
            )
        )

    return spin(fig, frames=n, sweep=60, rock=True, update=update)


@figure(
    f"{NODE}-convolution",
    node=NODE,
    caption="ℂ[t]/(tⁿ − 1) ≅ ℂⁿ на сигналі з 64 відліків. Угорі: зашумлений сигнал (сірий) і його циклічна згортка з вікном (синій) — добуток у факторалгебрі. Внизу те саме за теоремою 5: значення многочленів у коренях з одиниці (спектри) просто перемножуються поточково. Зелене — спектр вікна, він пригнічує високі частоти.",
)
def convolution(rng):
    n = 64
    x = np.arange(n)
    sig = (
        np.sin(2 * math.pi * 2 * x / n)
        + 0.5 * np.sin(2 * math.pi * 5 * x / n)
        + rng.normal(size=n) * 0.45
    )
    ker = np.zeros(n)
    ker[[0, 1, 2, -1, -2]] = [0.34, 0.23, 0.1, 0.23, 0.1]
    fs, fk = np.fft.fft(sig), np.fft.fft(ker)
    fig, (a, b) = plt.subplots(2, 1, figsize=(9.2, 4.6), layout="constrained")
    a.plot(x, sig, color=GREY, lw=1.4, marker="o", ms=3)
    a.plot(x, np.fft.ifft(fs * fk).real, color=BLUE, lw=2.2)
    a.set(xlabel="відлік", xlim=(0, n - 1))
    w = np.arange(n) - n // 2
    b.bar(w - 0.2, np.fft.fftshift(abs(fs)), width=0.4, color=GREY)
    b.bar(w + 0.2, np.fft.fftshift(abs(fs * fk)), width=0.4, color=BLUE)
    b.plot(w, 32 * np.fft.fftshift(fk.real), color=GREEN, lw=1.6)
    b.set(xlabel="номер кореня з одиниці", xlim=(-n // 2 - 0.5, n // 2 - 0.5))
    _spines(a)
    _spines(b)
    return fig


@figure(
    f"{NODE}-ideals-z12",
    node=NODE,
    caption="Усі ідеали кільця ℤ₁₂. Лінія вгору — «міститься в». Кожен ідеал головний, (d) для дільника d числа 12; більший дільник — менший ідеал. У клітинках кола зафарбовано елементи ідеалу. Перетин відповідає НСК, сума — НСД. Безпосередньо під усім кільцем — максимальні ідеали (2) і (3): лише за ними факторкільце буде полем.",
)
def ideals_z12(rng):
    fig, ax = plt.subplots(figsize=(7.4, 5.6), layout="constrained")
    pos = {1: (0, 3), 2: (-1.3, 2), 3: (1.3, 2), 4: (-1.9, 1), 6: (0.35, 1), 12: (-0.6, 0)}
    for a, b in ((1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)):
        ax.plot(*zip(pos[a], pos[b], strict=True), color=GREY, lw=1.4, zorder=0)
    for d, (x, y) in pos.items():
        ax.add_patch(plt.Circle((x, y), 0.4, fc="#fbfaf5", ec="none", zorder=1))
        col = RUST if d in (2, 3) else BLUE
        for k in range(12):
            th = math.pi / 2 - 2 * math.pi * k / 12
            on = k % d == 0
            ax.plot(
                x + 0.3 * math.cos(th),
                y + 0.3 * math.sin(th),
                "o",
                color=col if on else GREY,
                ms=9 if on else 3.5,
                zorder=2,
            )
        ax.text(
            x,
            y,
            "$(0)$" if d == 12 else f"$({d})$",
            ha="center",
            va="center",
            fontsize=13,
            color=INK,
            zorder=3,
        )
    ax.set(xlim=(-2.5, 1.9), ylim=(-0.5, 3.5), aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-task-levels",
    node=NODE,
    caption="До задачі 1. Ліворуч: рівні частинки у квадратному ящику E = n² + m² і їхня кратність; найвищий стовпчик до 1200 — рівень 1105 з кратністю 8. Праворуч чому: стани (n, m) з цією енергією — цілі точки на колі радіуса √1105, їх вісім у першій чверті, бо 1105 = 5·13·17.",
)
def task_levels(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(10.2, 4.5), width_ratios=(1.5, 1), layout="constrained"
    )
    count: dict[int, int] = {}
    for n in range(1, 35):
        for m in range(1, 35):
            e = n * n + m * m
            if e <= 1200:
                count[e] = count.get(e, 0) + 1
    for e, c in count.items():
        a.plot(
            [e, e],
            [0, c],
            color=RUST if c >= 8 else GOLD if c >= 5 else BLUE,
            lw=2.6 if c >= 5 else 0.9,
        )
    for e in (325, 425, 650, 725, 850, 925, 1025, 1105):
        if count[e] >= 6:
            a.text(e, count[e] + 0.12, str(e), ha="center", color=INK, fontsize=10)
    a.set(xlabel="$E=n^2+m^2$", ylabel="кратність рівня", ylim=(0, 9), xlim=(0, 1220))
    _spines(a)
    g = np.arange(1, 36)
    gx, gy = np.meshgrid(g, g)
    b.plot(gx.ravel(), gy.ravel(), ".", color=GREY, ms=2)
    t = np.linspace(0, math.pi / 2, 100)
    r = math.sqrt(1105)
    b.plot(r * np.cos(t), r * np.sin(t), color=BLUE, lw=1.2)
    pts = [(x, y) for x, y in I.representations(1105) if x > 0 and y > 0]
    b.plot(*zip(*pts, strict=True), "o", color=RUST, ms=8)
    b.set(xlabel="$n$", ylabel="$m$", aspect="equal", xlim=(0, 36), ylim=(0, 36))
    _spines(b)
    return fig


@figure(
    f"{NODE}-task-code",
    node=NODE,
    caption="До задачі 6. Ідеал (t³ + t + 1) у ℤ₂[t]/(t⁷ − 1): усі 16 кодових слів, темна клітинка — одиниця. Слова згруповано за циклічними зсувами: множення на t зсуває слово на крок і лишає його в ідеалі. Будь-які два слова різняться щонайменше у трьох позиціях, тож одну помилку видно й можна виправити.",
)
def task_code(rng):
    code = {tuple(int(v) for v in w) for w in I.cyclic_code([1, 1, 0, 1], 7)}
    groups = []
    while code:
        w = min(code, key=lambda v: (sum(v), v[::-1]))
        orb = []
        while w in code:
            code.remove(w)
            orb.append(w)
            w = (w[-1], *w[:-1])
        groups.append(orb)
    fig, axs = plt.subplots(1, 4, figsize=(9.0, 3.9), layout="constrained")
    for ax, orb in zip(axs, groups, strict=True):
        m = np.array(orb)
        ax.imshow(np.ma.masked_equal(m, 0), cmap=ListedColormap([BLUE]), extent=(0, 7, len(orb), 0))
        for i in range(len(orb) + 1):
            ax.plot([0, 7], [i, i], color=GREY, lw=0.7)
        for j in range(8):
            ax.plot([j, j], [0, len(orb)], color=GREY, lw=0.7)
        ax.set(
            xlim=(-0.1, 7.1),
            ylim=(7.1, -0.1),
            aspect="equal",
            yticks=[],
            title=f"одиниць: {sum(orb[0])}",
        )
        ax.set_xticks(
            np.arange(7) + 0.5, ["1", "$t$", *[f"$t^{k}$" for k in range(2, 7)]], fontsize=9
        )
        ax.tick_params(length=0, colors=INK)
        for s in ax.spines.values():
            s.set_visible(False)
    return fig
