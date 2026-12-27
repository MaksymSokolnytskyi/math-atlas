"""Гл. 9 §6 Вінберга (с. 420–431) — афінні многовиди: проєкції гіперболи (лема Нетер), скручена кубіка
з прямою, комплексні точки перетину, розмірність за точками, орбіти Кеплера, модель незалежності."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import affine_varieties as V
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.09.06"
GREY = "#bbbbbb"


@figure(
    f"{NODE}-projections",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Лема Нетер для гіперболи xy = 1. Проєктуємо криву на вісь x уздовж паралельних прямих. Коли прямі похилі, кожна перетинає криву в двох точках (разом із комплексними), і алгебра кривої ціла над K[y₁]. Коли прямі стають вертикальними — паралельними асимптоті, — одна з двох точок тікає в нескінченність, а над нулем не лишається жодної. Праворуч: найдальша точка перетину віддаляється як 1/|a|. Поганий напрямок скінченно багато разів трапляється для будь-якої кривої, тому майже кожен зсув годиться.",
)
def projections(rng):
    fig, (ax, bx) = plt.subplots(
        1, 2, figsize=(9.4, 4.6), layout="constrained", width_ratios=(1.35, 1)
    )
    for s in (-1, 1):
        t = s * np.geomspace(0.12, 9, 300)
        ax.plot(t, 1 / t, color=INK, lw=2)
    ax.axhline(0, color=GREY, lw=1)
    ax.set(xlim=(-4.4, 4.4), ylim=(-5, 5), aspect="equal")
    ax.set_axis_off()
    base = np.linspace(-3.6, 3.6, 9)
    rays = [ax.plot([], [], color=BLUE, lw=0.9, alpha=0.75)[0] for _ in base]
    pts = ax.scatter([], [], s=42, color=RUST, zorder=5)
    feet = ax.scatter(base, 0 * base, s=20, color=BLUE, zorder=4)
    grid = np.linspace(-1, 1, 401)
    with np.errstate(divide="ignore"):
        bx.plot(grid, 1 / np.abs(grid), color=GREY, lw=1.6)
    dot = bx.plot([], [], "o", color=RUST, ms=9)[0]
    bx.axvline(0, color=INK, lw=0.8, ls=(0, (4, 3)))
    bx.set(
        xlim=(-1, 1),
        ylim=(0, 16),
        xlabel="нахил $a$",
        title="$1/|a|$ — старший коефіцієнт $f_0(a,1)=a$",
    )
    bx.spines[["top", "right"]].set_visible(False)
    label = ax.set_title("")

    def update(k):
        a = 0.8 * np.cos(2 * np.pi * (k + 0.5) / 72)
        found = []
        for ray, x0 in zip(rays, base, strict=True):
            ray.set_data([x0 - 6 * a, x0 + 6 * a], [-6, 6])
            roots = np.roots([a, x0, -1])
            found += [(x0 + a * y.real, y.real) for y in roots if abs(y.imag) < 1e-9]
        pts.set_offsets(np.array(found) if found else np.empty((0, 2)))
        dot.set_data([a], [1 / abs(a)])
        label.set_text(f"$x=y_1+a\\,y_2$,  $a={a:+.2f}$".replace("-", "−"))
        return [*rays, pts, feet, dot, label]

    return FuncAnimation(fig, update, frames=72, blit=False)


@figure(
    f"{NODE}-twisted-cubic",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Перетин двох поверхонь другого степеня: параболічного циліндра y = x² (синій) і конуса xz = y² (золотий). Перетин складається з двох незвідних компонент: скрученої кубіки (t, t², t³) (іржава) і прямої x = y = 0 (зелена). Два рівняння на криву в просторі — а розв'язок розпався на шматки, яких ніхто не замовляв.",
)
def twisted_cubic(rng):
    fig = plt.figure(figsize=(6.4, 5.6))
    ax = fig.add_axes((-0.2, -0.22, 1.4, 1.4), projection="3d", computed_zorder=False)
    x, z = np.meshgrid(np.linspace(-1.15, 1.15, 30), np.linspace(-1.5, 1.5, 30))
    ax.plot_surface(x, x**2, z, color=BLUE, alpha=0.22, linewidth=0, zorder=1)
    # конус xz = y²: x = ρ cos²φ, z = ρ sin²φ, y = ρ cosφ sinφ
    r, p = np.meshgrid(np.linspace(-1.5, 1.5, 40), np.linspace(0, np.pi, 60))
    cx, cy, cz = r * np.cos(p) ** 2, r * np.cos(p) * np.sin(p), r * np.sin(p) ** 2
    ax.plot_surface(cx, cy, cz, color=GOLD, alpha=0.25, linewidth=0, zorder=2)
    t = np.linspace(-1.145, 1.145, 200)
    ax.plot(t, t**2, t**3, color=RUST, lw=3, zorder=6)
    ax.plot([0, 0], [0, 0], [-1.5, 1.5], color=GREEN, lw=3, zorder=5)
    ax.scatter([0], [0], [0], color=INK, s=30, zorder=7)
    ax.set(xlim=(-1.2, 1.2), ylim=(-0.8, 1.4), zlim=(-1.5, 1.5))
    ax.set_box_aspect((2.4, 2.2, 3), zoom=0.72)
    ax.set_axis_off()

    def update(k):
        ax.view_init(18 + 8 * np.sin(2 * np.pi * k / 90), -60 + 4 * k)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-complex-points",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Коло x² + y² = 1 і пряма x + y = c. Над ℝ пряма спершу перетинає коло двічі, потім дотикається, потім виходить з кола — розв'язки зникають. Праворуч абсциси розв'язків у комплексній площині: їх завжди два. У момент дотику вони зіштовхуються (алгебра дістає нільпотентний елемент) і розходяться вгору та вниз. Над ℂ система сумісна для кожного c, тому сертифіката несумісності не існує.",
)
def complex_points(rng):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.4, 4.6), layout="constrained")
    c = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(c), np.sin(c), color=INK, lw=2)
    line = ax.plot([], [], color=BLUE, lw=2)[0]
    real = ax.scatter([], [], s=70, color=RUST, zorder=5)
    ax.set(xlim=(-1.6, 2.3), ylim=(-1.6, 2.3), aspect="equal")
    ax.set_axis_off()
    head = ax.set_title("")
    bx.axhline(0, color=GREY, lw=1)
    bx.axvline(0, color=GREY, lw=1)
    cs = np.linspace(-0.4, 2.4, 40)
    path = np.array([V.line_circle(v) for v in np.linspace(-0.4, 2.4, 6000)])
    for j in (0, 1):
        bx.plot(path[:, j].real, path[:, j].imag, color=GREY, lw=1.2)
    dots = bx.scatter([], [], s=90, color=RUST, zorder=5)
    bx.set(xlim=(-1.3, 1.6), ylim=(-1.25, 1.25), aspect="equal", title=r"$x\in\mathbb{C}$")
    bx.set_axis_off()
    order = np.concatenate([cs, cs[::-1]])

    def update(k):
        v = order[k]
        roots = V.line_circle(v)
        line.set_data([-3, 4], [v + 3, v - 4])
        seen = [(r.real, v - r.real) for r in roots if abs(r.imag) < 1e-9]
        real.set_offsets(np.array(seen) if seen else np.empty((0, 2)))
        dots.set_offsets(np.stack([roots.real, roots.imag], axis=1))
        colour = RUST if seen else PURPLE
        dots.set_color(colour)
        head.set_text(f"$x+y={v:.2f}$".replace("-", "−"))
        return [line, real, dots, head]

    return FuncAnimation(fig, update, frames=len(order), blit=False)


@figure(
    f"{NODE}-dimension",
    node=NODE,
    caption="Розмірність як швидкість росту. Беремо точки кривої та рахуємо, скільки лінійно незалежних функцій дають на них многочлени степеня ≤ d. Для кола виходить 2d + 1, для вісімки 4d − 2 — ріст лінійний, розмірність 1. На спіралі не зникає жоден многочлен, і лічильник росте як на всій площині: (d+1)(d+2)/2. Найменша алгебраїчна множина, що містить спіраль, — уся площина.",
)
def dimension(rng):
    fig, axes = plt.subplots(
        1, 4, figsize=(11.6, 3.3), layout="constrained", width_ratios=(1, 1, 1, 1.7)
    )
    t = np.linspace(0, 2 * np.pi, 400, endpoint=False)
    s = np.linspace(0.3, 6 * np.pi, 600)
    curves = [
        ("коло", np.stack([np.cos(t), np.sin(t)], 1), BLUE),
        ("вісімка", np.stack([np.cos(t), np.sin(2 * t)], 1), GREEN),
        ("спіраль", np.stack([s * np.cos(s), s * np.sin(s)], 1), RUST),
    ]
    ds = np.arange(1, 8)
    bx = axes[3]
    for ax, (name, pts, colour) in zip(axes, curves, strict=False):
        ax.plot(*pts.T, color=colour, lw=2)
        ax.set(aspect="equal", title=name)
        ax.set_axis_off()
        h = [V.hilbert_function(pts, d) for d in ds]
        bx.plot(ds, h, "o-", color=colour, lw=1.6, ms=6)
        bx.text(ds[-1] + 0.15, h[-1], name, color=colour, va="center")
    bx.set(xlim=(0.7, 8.6), xlabel="степінь $d$", title="незалежні функції на кривій")
    bx.set_xticks(ds)
    bx.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-kepler",
    node=NODE,
    kind="webp",
    fps=16,
    caption="Ліворуч — точний закон Кеплера: крім енергії й моменту зберігається вектор Лапласа — Рунге — Ленца (стрілка), що дивиться на перицентр. П'ять незалежних інтегралів у шестивимірному фазовому просторі лишають руху один вимір, тож орбіта замкнена. Праворуч до сили додано малу поправку: стрілка повертається, орбіта перетворюється на розетку й заповнює кільце. Так повертається перигелій Меркурія, лише в мільйони разів повільніше.",
)
def kepler(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.9), layout="constrained")
    frames, sub = 120, 6
    times = np.linspace(0, 75, frames * sub + 1)
    start = [1.0, 0.0, 0.0, 1.22]
    runs = []
    for ax, delta, title in zip(axes, (0.0, 0.025), ("$-1/r$", r"$-1/r-\delta/r^3$"), strict=True):
        states = V.orbit(start, times, delta)
        arrow = V.lrl_vector(states)
        trace = ax.plot([], [], color=BLUE, lw=1.3)[0]
        body = ax.plot([], [], "o", color=RUST, ms=9, zorder=5)[0]
        vec = ax.quiver(
            0, 0, 1, 0, color=GREEN, angles="xy", scale_units="xy", scale=1, width=0.011, zorder=4
        )
        ax.plot(0, 0, "o", color=GOLD, ms=15)
        ax.set(xlim=(-3.3, 3.3), ylim=(-3.3, 3.3), aspect="equal", title=title)
        ax.set_axis_off()
        runs.append((states, arrow, trace, body, vec))

    def update(k):
        i = k * sub
        for states, arrow, trace, body, vec in runs:
            trace.set_data(states[: i + 1, 0], states[: i + 1, 1])
            body.set_data([states[i, 0]], [states[i, 1]])
            u = 1.6 * arrow[i]
            vec.set_UVC(u[0], u[1])
        return []

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-independence",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Усі розподіли двох ознак 0/1 — точки тетраедра: чотири ймовірності із сумою 1. Незалежні ознаки утворюють поверхню p₀₀p₁₁ = p₀₁p₁₀, зіткану з двох сімей прямих. Прихований клас змішує дві точки поверхні (іржаві) — суміш лежить на хорді між ними. Хорди заповнюють увесь тетраедр, і через кожну точку їх проходить безліч: із двох ознак клас не відновити.",
)
def independence(rng):
    fig = plt.figure(figsize=(6.2, 5.8))
    ax = fig.add_axes((-0.2, -0.2, 1.4, 1.4), projection="3d", computed_zorder=False)
    corners = V.tetrahedron(np.eye(4))
    for i in range(4):
        for j in range(i):
            ax.plot(*np.stack([corners[i], corners[j]]).T, color=INK, lw=1.3, zorder=3)
    a, b = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 25))
    p = np.stack([(1 - a) * (1 - b), (1 - a) * b, a * (1 - b), a * b], axis=-1)
    q = V.tetrahedron(p)
    ax.plot_surface(q[..., 0], q[..., 1], q[..., 2], color=BLUE, alpha=0.3, linewidth=0, zorder=1)
    for k in range(0, 25, 3):
        ax.plot(*q[k].T, color=BLUE, lw=0.9, zorder=2)
        ax.plot(*q[:, k].T, color=GREEN, lw=0.9, zorder=2)
    target = V.hidden_class([0.5, 0.85, 0.8, 0.2, 0.15], 2)
    m = V.tetrahedron(target)
    for spread in (0.32, 0.42):
        # інший клас із тими самими спостереженнями: p, q симетричні навколо середніх
        mean = np.array([target[2] + target[3], target[1] + target[3]])
        cov = target[3] - mean[0] * mean[1]
        d = np.array([spread, cov / spread])
        ends = [V.tetrahedron(V.hidden_class([1.0, *(mean + s * d), 0, 0], 2)) for s in (-1, 1)]
        ax.plot(*np.stack(ends).T, color=RUST, lw=2, zorder=5)
        ax.scatter(*np.stack(ends).T, color=RUST, s=34, zorder=6)
    ax.scatter(*m, color=GOLD, s=80, edgecolor=INK, zorder=7)
    names = ("$00$", "$01$", "$10$", "$11$")
    for c, name in zip(corners, names, strict=True):
        ax.text(*(1.14 * c), name, ha="center", va="center", fontsize=13)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=0.62)
    ax.set_axis_off()

    def update(k):
        ax.view_init(20, 4 * k)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)
