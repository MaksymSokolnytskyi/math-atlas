"""Т. 2, гл. V §4 Шварца (с. 58–77) — сталі коефіцієнти: зоопарк фазових портретів, корені й відгук,
формула Гевісайда, перехідне зростання, резонансна крива, нормальні коливання; жорсткі системи, фонони."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import constant_ode as C
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.05.04"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["left", "bottom"]].set_color(GREY)
    ax.tick_params(colors=INK, length=3)


@figure(
    f"{NODE}-portraits",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Фазовий портрет рівняння y' = Ay на площині визначають два корені, тобто слід і визначник. Праворуч точка (tr A, det A) обходить площину, ліворуч видно, що робиться з розв'язками: сідло → нестійкий вузол → нестійкий фокус → центр → стійкий фокус → стійкий вузол. Усі розв'язки обмежені при x → +∞ лише в зеленій чверті та на її межі (у самому нулі — залежить від матриці).",
)
def portraits(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.7), layout="constrained")
    way = np.array(
        [[1.2, -1.0], [2.6, 0.9], [1.3, 2.0], [0.0, 2.0], [-1.3, 2.0], [-2.6, 0.9], [-1.2, -1.0]]
    )
    names = [
        "сідло",
        "нестійкий вузол",
        "нестійкий фокус",
        "центр",
        "стійкий фокус",
        "стійкий вузол",
        "сідло",
    ]
    hold, move = 8, 9
    t = np.linspace(-6, 6, 241)
    ang = np.linspace(0, 2 * math.pi, 13)[:-1]
    lines = [a.plot([], [], color=BLUE, lw=1.2)[0] for _ in ang]
    heads = [a.plot([], [], "o", color=RUST, ms=4)[0] for _ in ang]
    title = a.set_title("")
    a.set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2), aspect="equal", xticks=[], yticks=[])
    for s in a.spines.values():
        s.set_visible(False)
    tr = np.linspace(-3.2, 3.2, 200)
    b.fill_between([-3.2, 0], 0, 3, color=GREEN, alpha=0.15, lw=0)
    b.plot(tr, tr**2 / 4, color=GREY, lw=1.4)
    b.axhline(0, color=INK, lw=0.8)
    b.axvline(0, color=INK, lw=0.8)
    b.text(0.2, 2.6, "$\\mathrm{tr}^2=4\\det$", color=INK, fontsize=11)
    b.plot(*way.T, color=GOLD, lw=1.2, ls="--")
    (dot,) = b.plot([], [], "o", color=RUST, ms=10)
    b.set(xlim=(-3.2, 3.2), ylim=(-1.6, 3), xlabel="$\\mathrm{tr}\\,A$", ylabel="$\\det A$")
    _spines(b)
    skew = np.array([[1, 0.35], [0.0, 1]])
    si = np.linalg.inv(skew)

    def matrix(p):
        return skew @ np.array([[p[0] / 2, -1.0], [p[1] - p[0] ** 2 / 4, p[0] / 2]]) @ si

    def update(k):
        i, r = divmod(k, hold + move)
        i = min(i, len(way) - 1)
        s = max(0, r - hold + 1) / move if i + 1 < len(way) else 0
        s = s * s * (3 - 2 * s)
        p = way[i] if s == 0 else (1 - s) * way[i] + s * way[i + 1]
        m = matrix(p)
        ew, ev = np.linalg.eig(m + 1e-9 * np.array([[0, 0], [1, 0]]))
        for q, ln, hd in zip(ang, lines, heads, strict=True):
            c = np.linalg.solve(ev, np.array([math.cos(q), math.sin(q)], complex))
            y = (ev @ (c[:, None] * np.exp(np.outer(ew, t)))).real
            y[:, np.hypot(*y) > 12] = np.nan
            ln.set_data(*y)
            j = 120 + 18
            hd.set_data(y[0, j : j + 1], y[1, j : j + 1])
        dot.set_data([p[0]], [p[1]])
        title.set_text(names[i] if s == 0 else "")
        return []

    return FuncAnimation(fig, update, frames=(len(way) - 1) * (hold + move) + hold, blit=False)


@figure(
    f"{NODE}-poles",
    node=NODE,
    caption="Корінь r характеристичного многочлена — доданок e^{rx} у розв'язку. У кожній клітинці — дійсна частина e^{rx} для r у центрі клітинки: дійсна частина r задає ріст чи згасання, уявна — частоту. Ліва півплощина згасає, права росте, на уявній осі коливання вічні.",
)
def poles(rng):
    fig, ax = plt.subplots(figsize=(8.2, 5.0), layout="constrained")
    t = np.linspace(0, 1, 160)
    for i, re in enumerate((-2.4, -1.2, 0, 0.9, 1.8)):
        for j, im in enumerate((0, 1, 2, 3)):
            y = np.exp(re * t) * np.cos(2.1 * math.pi * im * t)
            y = y / max(1, np.abs(y).max())
            col = GREEN if re < 0 else BLUE if re == 0 else RUST
            ax.plot(i + 0.84 * (t - 0.5), j + 0.36 * y, color=col, lw=1.6)
            ax.plot([i - 0.42, i + 0.42], [j, j], color=GREY, lw=0.6)
    ax.axvline(2, color=INK, lw=0.8, zorder=0, alpha=0.4)
    ax.set(
        xticks=range(5),
        xticklabels=["$\\mathrm{Re}\\,r\\ll0$", "$<0$", "$0$", "$>0$", "$\\gg0$"],
        yticks=range(4),
        yticklabels=["$\\mathrm{Im}\\,r=0$", "$\\omega$", "$2\\omega$", "$3\\omega$"],
        ylim=(-0.55, 3.55),
    )
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    return fig


@figure(
    f"{NODE}-damping",
    node=NODE,
    caption="Відгук η(x) рівняння y'' + 2γy' + y = B на одиничний поштовх (ліворуч) і корені z² + 2γz + 1 (праворуч). При γ < 1 пара спряжених коренів рухається колом — коливання. При γ = 1 вони зливаються, і з'являється множник x: η = xe^{−x}. При γ > 1 корені розходяться по дійсній осі, і один повертається до нуля: повернення сповільнюється.",
)
def damping(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(10.2, 4.2), width_ratios=(1.5, 1), layout="constrained"
    )
    x = np.linspace(0, 14, 500)
    th = np.linspace(math.pi / 2, 3 * math.pi / 2, 100)
    b.plot(np.cos(th), np.sin(th), color=GREY, lw=1)
    b.plot([-4, 0], [0, 0], color=GREY, lw=1)
    b.axvline(0, color=INK, lw=0.8)
    for g, col in ((0.0, PURPLE), (0.2, BLUE), (1.0, GREEN), (2.0, RUST)):
        if g == 1:
            roots = [(-1.0, 2)]
        else:
            r = np.roots([1, 2 * g, 1])
            roots = [(r[0], 1), (r[1], 1)]
        a.plot(x, np.real(C.impulse_response(roots)(x)), color=col, label=f"$\\gamma={g:g}$")
        rr = np.array([q for q, _ in roots], complex)
        b.plot(rr.real, rr.imag, "o", color=col, ms=10 if g == 1 else 7)
    a.axhline(0, color=GREY, lw=0.8)
    a.set(xlabel="x", ylabel="$\\eta$", ylim=(-1.1, 1.35))
    a.legend(ncols=4, loc="upper right")
    b.set(
        xlim=(-4.1, 0.6),
        ylim=(-1.5, 1.5),
        aspect="equal",
        xlabel="$\\mathrm{Re}\\,r$",
        ylabel="$\\mathrm{Im}\\,r$",
    )
    _spines(a)
    _spines(b)
    return fig


@figure(
    f"{NODE}-spiral",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Розклад на кореневі підпростори (теорема 17) у просторі ℝ³. Матриця має дійсний корінь −0,12 (вісь, руда) і пару −0,03 ± i (площина, сіра). Кожен розв'язок (синій) — сума двох незалежних рухів: згасання вздовж осі й повільно згасної спіралі в площині. Вісь і площина не перпендикулярні, але обидві інваріантні.",
)
def spiral(rng):
    fig = plt.figure(figsize=(6.6, 5.4))
    ax = fig.add_axes((0, 0, 1, 1), projection="3d", computed_zorder=False)
    axis = np.array([0.35, 0.2, 1.0])
    s = np.array([[1, 0, axis[0]], [0, 1, axis[1]], [0.0, 0.0, axis[2]]])
    a = s @ np.array([[-0.03, -1, 0], [1, -0.03, 0], [0, 0, -0.12]]) @ np.linalg.inv(s)
    h = 0.05
    step = C.expm(h * a)
    y = [np.array([0.95, 0, 0]) + 1.15 * axis]
    for _ in range(900):
        y.append(step @ y[-1])
    y = np.array(y)
    u, v = np.meshgrid(np.linspace(-1.1, 1.1, 2), np.linspace(-1.1, 1.1, 2))
    ax.plot_surface(u, v, 0 * u, color=GREY, alpha=0.25, lw=0, shade=False)
    ax.plot(*zip(-0.25 * axis, 1.3 * axis, strict=True), color=RUST, lw=2)
    c = np.linalg.solve(s, y.T)
    ax.plot(c[0], c[1], 0 * c[0], color=GOLD, lw=1, alpha=0.8)
    (ln,) = ax.plot([], [], [], color=BLUE, lw=2)
    (pt,) = ax.plot([], [], [], "o", color=BLUE, ms=8)
    (sh,) = ax.plot([], [], [], "o", color=GOLD, ms=6)
    (up,) = ax.plot([], [], [], "o", color=RUST, ms=6)
    (link,) = ax.plot([], [], [], color=GREY, lw=1, ls="--")
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-0.3, 1.4))
    ax.set_axis_off()
    ax.set_box_aspect((2, 2, 1.7), zoom=1.05)
    ax.view_init(elev=22, azim=-60)
    frames = 110

    def update(k, t):
        i = min(900, int(900 * k / (0.92 * frames)))
        ln.set_data_3d(*y[: i + 1].T)
        pt.set_data_3d(*y[i : i + 1].T)
        p = np.array([c[0, i], c[1, i], 0.0])
        q = c[2, i] * axis
        sh.set_data_3d(*p[:, None])
        up.set_data_3d(*q[:, None])
        link.set_data_3d(*np.array([p, y[i], q]).T)

    return spin(fig, frames=frames, sweep=70, rock=True, update=update)


@figure(
    f"{NODE}-transient",
    node=NODE,
    caption="Стійка система може спершу сильно вирости. Дві матриці з тими самими коренями −1 і −2: діагональна (зелена) і з недіагональним елементом 20 (руда). Ліворуч ‖exp(xA)‖: друга росте вп'ятеро, перш ніж згаснути. Праворуч причина: власні вектори майже паралельні; великі протилежні складові згасають з різною швидкістю, і їхня сума встигає вирости.",
)
def transient(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(10.2, 4.1), width_ratios=(1.4, 1), layout="constrained"
    )
    x = np.linspace(0, 6, 200)
    mats = (
        (np.diag([-1.0, -2.0]), GREEN, "нормальна"),
        (np.array([[-1, 20], [0, -2.0]]), RUST, "ненормальна"),
    )
    for m, col, name in mats:
        a.plot(x, [np.linalg.norm(C.expm(t * m), 2) for t in x], color=col, label=name)
    a.axhline(1, color=GREY, lw=0.8, ls="--")
    a.set(xlabel="x", ylabel="$\\|\\exp(xA)\\|$")
    a.legend()
    _spines(a)
    m = mats[1][0]
    y = np.array([C.expm(t * m) @ np.array([0, 1.0]) for t in x])
    b.plot(*y.T, color=RUST)
    b.plot(*y[0], "o", color=RUST)
    b.axhline(0, color=GREY, lw=0.8)
    for w, col in (((1.0, 0.0), BLUE), ((-20 / 20.025, 1 / 20.025), PURPLE)):
        w = np.array(w) * 5.4 * (1 if w[0] > 0 else -1)
        b.plot([0, w[0]], [0, w[1]], color=col, lw=2)
    b.set(xlabel="$y_1$", ylabel="$y_2$", xlim=(-0.3, 5.6), ylim=(-0.45, 1.15))
    _spines(b)
    return fig


@figure(
    f"{NODE}-resonance",
    node=NODE,
    caption="Вимушені коливання y'' + 2γy' + y = cos ωx. Ліворуч — амплітуда |1/L(iω)|: чим менше тертя, тим вищий і вужчий пік біля власної частоти. Праворуч той самий факт на комплексній площині: |1/L(z)| як рельєф; резонансна крива — його переріз уздовж уявної осі, а піки — сліди двох коренів L, що лежать поруч.",
)
def resonance(rng):
    fig = plt.figure(figsize=(10.4, 4.3))
    a = fig.add_axes((0.07, 0.15, 0.4, 0.75))
    b = fig.add_axes((0.5, 0.0, 0.5, 1.0), projection="3d")
    w = np.linspace(0, 2.4, 500)
    for g, col in ((0.05, RUST), (0.15, GOLD), (0.4, GREEN), (1.0, BLUE)):
        a.plot(w, C.gain([1, 2 * g, 1], w), color=col, label=f"$\\gamma={g:g}$")
    a.set(xlabel="$\\omega$", ylabel="амплітуда", ylim=(0, 10.5))
    a.legend()
    _spines(a)
    u, v = np.meshgrid(np.linspace(-0.9, 0, 90), np.linspace(-2, 2, 220))
    h = np.minimum(1 / abs(np.polyval([1, 0.3, 1], u + 1j * v)), 6)
    b.plot_surface(u, v, h, cmap="YlOrBr", lw=0, rcount=110, ccount=60, alpha=0.95, vmax=8)
    s = np.linspace(-2, 2, 300)
    b.plot(0 * s, s, np.minimum(C.gain([1, 0.3, 1], s), 6), color=BLUE, lw=2.6, zorder=10)
    b.set(
        xlabel="$\\mathrm{Re}\\,z$",
        ylabel="$\\mathrm{Im}\\,z$",
        zticks=[],
        xticks=[-0.8, -0.4, 0],
        yticks=[-1, 0, 1],
    )
    b.view_init(elev=28, azim=-28)
    return fig


@figure(
    f"{NODE}-modes",
    node=NODE,
    kind="webp",
    fps=16,
    caption="Нормальні коливання ланцюжка з 8 мас на пружинах. Угорі — рух після поштовху першої маси, на вигляд безладний. Нижче — три найнижчі нормальні коливання: у кожному всі маси рухаються з однією частотою. Безладний рух — сума всіх восьми таких коливань. Діагоналізація матриці K перетворює 8 зв'язаних рівнянь на 8 окремих осциляторів.",
)
def modes(rng):
    n = 8
    w, v = C.normal_modes(C.chain(n))
    fig, axs = plt.subplots(4, 1, figsize=(8.4, 5.4), layout="constrained")
    x0 = np.zeros(n)
    x0[0] = 1.0
    c = v.T @ x0
    grid = np.arange(n + 2)
    rows = []
    for k, ax in enumerate(axs):
        col = INK if k == 0 else (BLUE, RUST, GREEN)[k - 1]
        ax.axhline(0, color=GREY, lw=0.8)
        (ln,) = ax.plot([], [], "-o", color=col, ms=9, lw=1.4)
        ax.set(xlim=(-0.4, n + 1.4), ylim=(-1.1, 1.1), xticks=[], yticks=[])
        ax.set_ylabel(
            "рух" if k == 0 else f"$\\omega={w[k - 1]:.2f}$", rotation=0, ha="right", va="center"
        )
        for s in ax.spines.values():
            s.set_visible(False)
        rows.append(ln)
    frames = 144
    dt = 2 * math.pi / w[0] / frames * 1.0

    def update(f):
        t = f * dt
        y = v @ (c * np.cos(w * t))
        rows[0].set_data(grid, np.r_[0, y, 0])
        for k in range(3):
            q = v[:, k] / np.abs(v[:, k]).max() * (1 if v[0, k] > 0 else -1)
            rows[k + 1].set_data(grid, np.r_[0, 0.9 * q * math.cos(w[k] * t), 0])
        return []

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-stiff",
    node=NODE,
    caption="Жорстка система: корені −1 і −50. Точний розв'язок (сірий) після короткого шару гладкий. Явна схема Ейлера з кроком 0,042 вибухає (руда), хоча швидка складова давно згасла; неявна (синя) з тим самим кроком спокійна. Праворуч області |R(hr)| < 1 у площині hr: явна стійка лише всередині круга, неявна — на всій лівій півплощині.",
)
def stiff(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(10.4, 4.1), width_ratios=(1.4, 1), layout="constrained"
    )
    m = np.array([[-1, 0], [0, -50.0]])
    x = np.linspace(0, 1, 600)
    h = 0.042
    n = 24
    a.plot(x, np.exp(-x) + 0.6 * np.exp(-50 * x), color=GREY, lw=5, alpha=0.7, label="точний")
    for imp, col, name in ((False, RUST, "явний Ейлер"), (True, BLUE, "неявний Ейлер")):
        y = C.euler_path(m, [1, 0.6], h, n, implicit=imp).sum(axis=1)
        a.plot(h * np.arange(n + 1), y, "-o", color=col, ms=4, lw=1.3, label=name)
    a.set(xlim=(0, 1), ylim=(-3, 4.4), xlabel="x")
    a.legend(loc="upper left", ncols=3)
    _spines(a)
    t = np.linspace(0, 2 * math.pi, 200)
    b.axvspan(-3.6, 0, color=BLUE, alpha=0.12, lw=0)
    b.fill(-1 + np.cos(t), np.sin(t), color=RUST, alpha=0.4, lw=0)
    b.axhline(0, color=INK, lw=0.8)
    b.axvline(0, color=INK, lw=0.8)
    b.plot([-h, -50 * h], [0, 0], "o", color=INK, ms=7)
    b.annotate("$-50h$", (-50 * h, 0), (-50 * h - 0.2, 0.25), color=INK, ha="right")
    b.set(
        xlim=(-3.6, 1),
        ylim=(-1.8, 1.8),
        aspect="equal",
        xlabel="$\\mathrm{Re}\\,hr$",
        ylabel="$\\mathrm{Im}\\,hr$",
    )
    _spines(b)
    return fig


@figure(
    f"{NODE}-task-phonons",
    node=NODE,
    caption="До задачі 6. Ліворуч: частоти кільця з 24 однакових мас (точки) лежать на кривій ω = 2|sin(q/2)|. Для довгих хвиль ω ≈ |q|: це звук, нахил — його швидкість. Праворуч: якщо маси чергуються (1 і 2), крива розпадається на дві гілки — акустичну й оптичну, а між ними з'являється заборонена смуга частот.",
)
def task_phonons(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.0, 4.1), sharey=True, layout="constrained")
    q = np.linspace(-math.pi, math.pi, 400)
    a.plot(q, 2 * abs(np.sin(q / 2)), color=BLUE)
    k = np.arange(-12, 13)
    a.plot(2 * math.pi * k / 24, 2 * abs(np.sin(math.pi * k / 24)), "o", color=INK, ms=5)
    a.plot(q, abs(q), color=GREY, lw=1, ls="--")
    a.set(ylim=(0, 2.15), xlabel="$q$", ylabel="$\\omega$", title="однакові маси")
    m1, m2 = 1.0, 2.0
    s = 1 / m1 + 1 / m2
    r = np.sqrt(s**2 - 4 * np.sin(q / 2) ** 2 / (m1 * m2))
    lo, hi = np.sqrt(np.maximum(s - r, 0)), np.sqrt(s + r)
    b.plot(q, lo, color=BLUE)
    b.plot(q, hi, color=RUST)
    b.axhspan(lo.max(), hi.min(), color=GOLD, alpha=0.25, lw=0)
    b.text(0, 0.85 * lo.max() / 2 + 0.1, "акустична", color=BLUE, ha="center")
    b.text(0, hi.max() + 0.06, "оптична", color=RUST, ha="center")
    b.set(xlabel="$q$", title="маси 1 і 2")
    for ax in (a, b):
        ax.set_xticks([-math.pi, 0, math.pi], ["$-\\pi$", "$0$", "$\\pi$"])
        _spines(ax)
    return fig
