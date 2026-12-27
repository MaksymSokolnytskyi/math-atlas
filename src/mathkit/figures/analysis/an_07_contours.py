"""§VII.5 Шварца (с. 427–455) — замикання контуру, половина полюса, розріз, поворот променя;
орбіта, поїзд на рейці, гірка Абеля, потенціал Юкави, світлячки Курамото."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap

from mathkit.core import contours as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.07.05"
GREY = "#bbbbbb"
TAU = 2 * np.pi
SKY = LinearSegmentedColormap.from_list("sky", ["#fbfaf5", "#cfd9e2", BLUE])


@figure(
    f"{NODE}-closing",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Інтеграл від $e^{ix}/(1+x^2)$ по дійсній осі. Тло — величина функції на комплексній площині: у верхній півплощині вона швидко гасне, у нижній вибухає. Контур росте вгору, дуга потрапляє в порожнечу. Праворуч: внесок відрізка (синій) і дуги (іржавий). Щойно контур обійшов полюс, їхня сума (пунктир) вже не змінюється.",
)
def closing(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(8.2, 3.9), layout="constrained", width_ratios=(1.25, 1)
    )
    x, y = np.meshgrid(np.linspace(-5, 5, 260), np.linspace(-1.6, 5, 180))
    z = x + 1j * y
    size = np.log10(np.abs(np.exp(1j * z) / (1 + z * z)))
    left.imshow(size, extent=(-5, 5, -1.6, 5), origin="lower", cmap=SKY, vmin=-3.2, vmax=1)
    left.axhline(0, color=INK, lw=0.8)
    left.plot([0, 0], [1, -1], "x", color=INK, ms=9, mew=2)
    (base,) = left.plot([], [], color=BLUE, lw=3.5)
    (arc,) = left.plot([], [], color=RUST, lw=3.5)
    left.set(xlim=(-5, 5), ylim=(-1.6, 5))
    left.set_axis_off()
    radii = np.linspace(0.15, 4.7, 200)
    t = np.linspace(-1, 1, 1601)
    theta = np.linspace(0, np.pi, 1601)

    def f(w):
        return np.exp(1j * w) / (1 + w * w)

    flat = np.array([np.trapezoid(f(a * t) * a, t).real for a in radii])
    bend = np.array(
        [
            np.trapezoid(f(a * np.exp(1j * theta)) * 1j * a * np.exp(1j * theta), theta).real
            for a in radii
        ]
    )
    right.axhline(np.pi / np.e, color=GREY, lw=1)
    lines = [
        right.plot([], [], color=c, lw=2.4, ls=s)[0]
        for c, s in ((BLUE, "-"), (RUST, "-"), (INK, "--"))
    ]
    right.set(
        xlim=(0, 4.8),
        ylim=(-2, 3),
        xlabel="радіус",
        yticks=[0, np.pi / np.e],
        yticklabels=["0", r"$\pi/e$"],
    )

    def draw(k):
        n = int(199 * (0.5 - 0.5 * np.cos(TAU * k / 150)))
        a = radii[n]
        base.set_data([-a, a], [0, 0])
        arc.set_data(a * np.cos(theta), a * np.sin(theta))
        keep = np.abs(radii[: n + 1] - 1) > 0.06
        r = np.where(keep, radii[: n + 1], np.nan)
        for line, v in zip(lines, (flat, bend, flat + bend), strict=True):
            line.set_data(r, v[: n + 1])
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-halves",
    node=NODE,
    caption="Величина інтеграла від $e^{ix}/(x-a)$, коли полюс $a$ опускається згори вниз. Поки він над віссю, внесок повний; щойно під віссю — жодного. На самій осі інтеграл розбіжний, але головне значення є, і воно рівно посередині.",
)
def halves(rng):
    fig, ax = plt.subplots(figsize=(6, 2.9), layout="constrained")
    h = np.linspace(0, 2, 100)
    ax.plot(h, TAU * np.exp(-h), color=BLUE, lw=2.6)
    ax.plot(-h, 0 * h, color=BLUE, lw=2.6)
    ax.plot([0, 0], [TAU, 0], "o", color=BLUE, mfc="white", ms=8)
    ax.plot(0, np.pi, "o", color=RUST, ms=10)
    ax.axvline(0, color=GREY, lw=0.8, zorder=0)
    ax.set(
        xlim=(2, -2),
        xlabel=r"$\mathrm{Im}\,a$",
        yticks=[0, np.pi, TAU],
        yticklabels=["0", r"$\pi$", r"$2\pi$"],
    )
    return fig


@figure(
    f"{NODE}-keyhole",
    node=NODE,
    caption="Фаза функції $z^{-0.4}/(1+z)$ з розрізом уздовж додатної півосі. На двох берегах розрізу кольори різні: значення відрізняються сталим множником. Тому два зустрічні проходи не знищуються, а разом дають інтеграл, помножений на цей множник без одиниці. Усередині лишається один полюс — ліворуч.",
)
def keyhole(rng):
    fig, ax = plt.subplots(figsize=(4.4, 4.2), layout="constrained")
    x, y = np.meshgrid(np.linspace(-2.6, 2.6, 520), np.linspace(-2.6, 2.6, 520))
    z = x + 1j * y
    ax.imshow(
        np.angle(C.power(z, -0.4) / (1 + z)),
        extent=(-2.6, 2.6, -2.6, 2.6),
        origin="lower",
        cmap="twilight",
        alpha=0.75,
    )
    big, small, gap = 2.25, 0.32, 0.12
    a, b = np.arcsin(gap / big), np.arcsin(gap / small)
    outer = big * np.exp(1j * np.linspace(a, TAU - a, 300))
    inner = small * np.exp(1j * np.linspace(TAU - b, b, 100))
    path = np.concatenate([outer, inner, outer[:1]])
    ax.plot(path.real, path.imag, color=INK, lw=2.2)
    for p, d in (
        (big * np.exp(2.2j), 1j * np.exp(2.2j)),
        (1.3 + 1j * gap, 1),
        (1.3 - 1j * gap, -1),
    ):
        q = p + 0.25 * d
        ax.annotate(
            "",
            (q.real, q.imag),
            (p.real, p.imag),
            arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 2},
        )
    ax.plot([0, 2.6], [0, 0], color="white", lw=2)
    ax.plot(-1, 0, "x", color=INK, ms=10, mew=2.5)
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-ray",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Те, що інтегрують у формулі для $\\Gamma(0{,}6)$, коли промінь повертається від дійсної осі до уявної. По осі пружини — відстань від нуля, упоперек — комплексне значення. Спершу це крива, що просто спадає, наприкінці — спіраль, яка ледве згасає. Інтеграл весь час той самий.",
)
def ray(rng):
    fig = plt.figure(figsize=(6.6, 3.9))
    ax = fig.add_axes((-0.1, -0.22, 1.2, 1.44), projection="3d", computed_zorder=False)
    r = np.geomspace(0.45, 26, 900)
    ax.plot(r, 0 * r, 0 * r, color=INK, lw=0.9)
    (curve,) = ax.plot([], [], [], color=RUST, lw=2)
    (shade,) = ax.plot([], [], [], color=GREY, lw=1)
    ax.set(xlim=(0, 26), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
    ax.set_box_aspect((3, 1, 1), zoom=1.5)
    ax.set_axis_off()

    def draw(k):
        u = np.exp(1j * np.pi / 2 * (0.5 - 0.5 * np.cos(TAU * k / 120)))
        v = np.exp(-r * u) * r**-0.4 * u**0.6
        curve.set_data_3d(r, v.real, v.imag)
        shade.set_data_3d(r, v.real, 0 * r - 1.2)
        ax.view_init(20, -62 + 14 * np.sin(TAU * k / 120))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-orbit",
    node=NODE,
    caption="Три орбіти з однаковою великою піввіссю, тобто з однаковим роком. Точки поставлено через рівні проміжки часу. Що витягнутіша орбіта, то більше часу планета проводить далеко від зорі. Та все ж тепла за рік вона отримує більше.",
)
def orbit(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.9), layout="constrained")
    for ax, e, c in zip(axes, (0.0, 0.5, 0.9), (BLUE, GREEN, RUST), strict=True):
        p = C.orbit(e, 400)
        ax.plot(*p.T, color=GREY, lw=1)
        ax.plot(*C.orbit(e, 40).T, "o", color=c, ms=4.5)
        ax.plot(0, 0, "o", color=GOLD, mec=INK, ms=12)
        ax.set(
            xlim=(-2.05, 1.15),
            ylim=(-1.2, 1.2),
            aspect="equal",
            title=f"$e = {e:g}$ · тепла ×{1 / np.sqrt(1 - e * e):.2f}",
        )
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-train",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рейка під вантажем, що їде праворуч дедалі швидше (прогин збільшено). Нижче — чотири полюси на площині хвильових чисел. Поки вони далеко від дійсної осі, прогин місцевий. Біля критичної швидкості полюси підходять до осі, і рейка розгойдується. Далі полюси лежать майже на осі: попереду біжить коротка хвиля, позаду тягнеться довга.",
)
def train(rng):
    fig, (top, low) = plt.subplots(
        2, 1, figsize=(7, 4.8), layout="constrained", height_ratios=(1.5, 1)
    )
    x = np.concatenate([np.linspace(-26, -0.05, 240), np.linspace(0.05, 26, 240)])
    (rail,) = top.plot([], [], color=BLUE, lw=2.6)
    (load,) = top.plot([], [], "v", color=RUST, ms=15)
    top.axhline(0, color=GREY, lw=0.8)
    top.set(xlim=(-26, 26), ylim=(-2.1, 2.1))
    top.set_axis_off()
    low.axhline(0, color=INK, lw=0.8)
    low.axvline(0, color=GREY, lw=0.6)
    (up,) = low.plot([], [], "o", color=RUST, ms=10)
    (down,) = low.plot([], [], "o", color=BLUE, ms=10)
    title = low.set_title("", fontsize=11)
    low.set(xlim=(-2, 2), ylim=(-0.9, 0.9), xticks=[-1, 1], yticks=[])

    def draw(k):
        c = 1.3 * (0.5 - 0.5 * np.cos(TAU * k / 140))
        w = C.deflection(x, c, 0.12)
        rail.set_data(x, -2 * w)
        load.set_data([0], [-2 * w[240] + 0.22])
        p = C.beam_poles(c, 0.12)
        up.set_data(p[p.imag > 0].real, p[p.imag > 0].imag)
        down.set_data(p[p.imag < 0].real, p[p.imag < 0].imag)
        title.set_text(f"швидкість {c:.2f} від критичної")
        return []

    return FuncAnimation(fig, draw, frames=140)


@figure(
    f"{NODE}-hill",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Кульки з різних висот без тертя. Згори — пряма гірка: хто нижче, той швидше внизу. Знизу — гірка, яку дає формула Абеля для сталого часу: усі приходять одночасно, хоч би звідки стартували. Це дуга циклоїди.",
)
def hill(rng):
    fig, axes = plt.subplots(2, 1, figsize=(6.2, 5), layout="constrained")
    r, g = 0.5, 9.81
    whole = np.pi * np.sqrt(r / g)
    phi = np.linspace(0, np.pi, 200)
    cx, cy = r * (phi + np.sin(phi)), r * (1 - np.cos(phi))
    ends = (cx[-1], cy[-1])
    starts = np.array([0.15, 0.4, 0.7, 1.0])
    colours = (GOLD, GREEN, BLUE, RUST)
    steep = np.hypot(*ends) / ends[1]
    dots = []
    for ax, (x, y) in zip(
        axes, ((np.array([0, ends[0]]), np.array([0, ends[1]])), (cx, cy)), strict=True
    ):
        ax.plot(x, y, color=INK, lw=2.4)
        ax.plot([-0.35, 0], [0, 0], color=INK, lw=2.4)
        dots.append([ax.plot([], [], "o", color=c, mec=INK, ms=13)[0] for c in colours])
        ax.set(xlim=(-0.4, 1.75), ylim=(-0.08, 1.12), aspect="equal")
        ax.set_axis_off()

    def draw(k):
        t = 1.55 * whole * min(max(k - 8, 0) / 75, 1)
        for h, line, cycloid in zip(starts, *dots, strict=True):
            left = max(steep * h - g / steep * t * t / 2, 0) / steep
            line.set_data([left * ends[0]], [left + 0.05])
            s = np.sqrt(8 * r * h) * np.cos(np.pi / 2 * min(t / whole, 1))
            p = 2 * np.arcsin(np.clip(s / (4 * r), 0, 1))
            cycloid.set_data([r * (p + np.sin(p))], [r * (1 - np.cos(p)) + 0.05])
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-yukawa",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Енергія притягання навколо джерела на площині. Коли переносник сили безмасовий, лійка широка і сягає як завгодно далеко. Маса переносника зростає — і краї лійки розрівнюються: сила лишається тільки поблизу.",
)
def yukawa(rng):
    fig = plt.figure(figsize=(5.4, 4.2))
    ax = fig.add_axes((-0.2, -0.3, 1.4, 1.44), projection="3d", computed_zorder=False)
    r, t = np.meshgrid(np.geomspace(0.28, 4, 26), np.linspace(0, TAU, 49))
    x, y = r * np.cos(t), r * np.sin(t)

    def draw(k):
        for old in list(ax.collections):
            old.remove()
        m = 1.6 * (0.5 - 0.5 * np.cos(TAU * k / 120))
        z = -np.exp(-m * r) / r
        ax.plot_surface(
            x,
            y,
            z,
            color=PURPLE,
            alpha=0.55,
            shade=False,
            linewidth=0.35,
            edgecolor="white",
            rasterized=True,
            rcount=49,
            ccount=26,
        )
        ax.view_init(24, 3 * k)
        return []

    ax.set(xlim=(-4, 4), ylim=(-4, 4), zlim=(-3.6, 0.2))
    ax.set_box_aspect((1.5, 1.5, 1), zoom=1.02)
    ax.set_axis_off()
    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-fireflies",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Чотириста світлячків, кожен зі своїм ритмом; точка на колі — фаза, стрілка — середнє. Праворуч: злагодженість під час повільного посилення зв'язку. До порога (сіра риска) кожен блимає сам. Після нього більшість збирається в один гурт. Чорна крива — теорія, одне рівняння замість чотирьохсот.",
)
def fireflies(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.6, 3.6), layout="constrained")
    width, dt, steps = 0.5, 0.05, 3200
    w = C.cauchy_sample(400, width)[rng.permutation(400)]
    start = np.pi * (2 * np.arange(400) + 1) / 400

    def coupling(t):
        return 0.2 + 2.6 * t / (steps * dt)

    path = C.kuramoto(start, w, coupling, dt, steps)
    z = np.exp(1j * path).mean(1)
    k = coupling(dt * np.arange(steps + 1))
    ring = np.linspace(0, TAU, 200)
    left.plot(np.cos(ring), np.sin(ring), color=GREY, lw=0.8)
    offset = 1 + 0.09 * rng.uniform(-1, 1, 400)
    dots = left.scatter(
        [0] * 400, [0] * 400, s=16, c=np.clip(w, -2, 2), cmap="coolwarm", alpha=0.85, linewidths=0
    )
    (arrow,) = left.plot([], [], color=INK, lw=4, solid_capstyle="round")
    left.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), aspect="equal")
    left.set_axis_off()
    right.axvline(2 * width, color=GREY, lw=1.2)
    right.plot(k, C.order_steady(k, width), color=INK, lw=1.6)
    (trace,) = right.plot([], [], color=RUST, lw=2)
    right.set(
        xlim=(0.2, 2.8),
        ylim=(0, 1),
        xlabel="сила зв'язку",
        ylabel="злагодженість",
        xticks=[1],
        yticks=[0, 1],
    )

    def draw(n):
        i = min(n * 16, steps)
        q = path[i]
        dots.set_offsets(np.stack([offset * np.cos(q), offset * np.sin(q)], -1))
        arrow.set_data([0, z[i].real], [0, z[i].imag])
        trace.set_data(k[: i + 1], np.abs(z[: i + 1]))
        return []

    return FuncAnimation(fig, draw, frames=200)
