"""Гл. III §10 — умовні екстремуми: дотик ліній рівня (анімація), множники Лагранжа, вироджена
в'язь, нормалі до еліпса й еволюта, кулі ‖·‖_p, середні порядку p, lasso/ridge, задачі."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

from mathkit.core import constrained as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

NODE = "an.03.10"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _p_sphere(p: float, n: int = 2000) -> np.ndarray:
    """Одинична сфера ‖·‖_p у ℝ²: (sgn c·|c|^{2/p}, sgn s·|s|^{2/p}) — рівномірно й біля вершин."""
    t = np.linspace(0, 2 * np.pi, n)
    c, s = np.cos(t), np.sin(t)
    if np.isinf(p):
        m = np.maximum(np.abs(c), np.abs(s))
        return np.c_[c / m, s / m]
    return np.c_[np.sign(c) * np.abs(c) ** (2 / p), np.sign(s) * np.abs(s) ** (2 / p)]


@figure(
    f"{NODE}-tangency",
    node=NODE,
    caption="Теорема 34, геометричний зміст (с. 354). Шукаємо екстремуми f(x, y) = (x − 1)² + (y − 0.6)² на еліпсі g = x²/4 + y² − 1 = 0. Сірі — лінії рівня f. У точках умовного екстремуму лінія рівня f дотикається до в'язі, тобто ∇f ∥ ∇g: f'(a) = λ g'(a) (III, 10; 2). Синім — ∇g (нормаль до в'язі), червоним — ∇f. У звичайній точці (ліворуч унизу) ∇f має ненульову дотичну складову, і f можна зменшити, рухаючись уздовж в'язі.",
)
def tangency(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.2, 5))
    xx, yy = np.meshgrid(np.linspace(-2.6, 2.6, 400), np.linspace(-1.6, 1.6, 300))
    f = (xx - 1) ** 2 + (yy - 0.6) ** 2
    ax.contour(xx, yy, f, levels=np.linspace(0.02, 9, 24), colors="#c8c8c8", linewidths=0.7)
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(2 * np.cos(t), np.sin(t), color=INK, lw=2)
    tt = np.linspace(0, 2 * np.pi, 20001)
    vals = (2 * np.cos(tt) - 1) ** 2 + (np.sin(tt) - 0.6) ** 2
    dv = np.diff(np.r_[vals, vals[0]])
    crit = np.where(np.sign(dv) != np.sign(np.roll(dv, 1)))[0]
    for i in crit:
        p = np.array([2 * np.cos(tt[i]), np.sin(tt[i])])
        gg = np.array([p[0] / 2, 2 * p[1]])
        gf = 2 * (p - [1, 0.6])
        is_min = vals[i] < vals[(i + 50) % len(vals)]
        ax.scatter(*p, color=GREEN if is_min else PURPLE, s=45, zorder=5)
        ax.annotate(
            "",
            p + 0.35 * gg / np.linalg.norm(gg),
            p,
            arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.6},
        )
        ax.annotate(
            "",
            p + 0.55 * gf / np.linalg.norm(gf),
            p,
            arrowprops={"arrowstyle": "->", "color": RUST, "lw": 1.3},
        )
        ax.contour(
            xx, yy, f, levels=[vals[i]], colors=[GREEN if is_min else PURPLE], linewidths=1.2
        )
    p = np.array([2 * np.cos(3.9), np.sin(3.9)])
    gg = np.array([p[0] / 2, 2 * p[1]])
    gf = 2 * (p - [1, 0.6])
    ax.scatter(*p, color=INK, s=25)
    ax.annotate(
        "",
        p + 0.35 * gg / np.linalg.norm(gg),
        p,
        arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.6},
    )
    ax.annotate(
        "",
        p + 0.55 * gf / np.linalg.norm(gf),
        p,
        arrowprops={"arrowstyle": "->", "color": RUST, "lw": 1.3},
    )
    ax.text(
        p[0] + 0.25, p[1] - 0.05, "$\\nabla f$ не $\\parallel$ $\\nabla g$", fontsize=9, ha="left"
    )
    ax.set(
        aspect="equal",
        xlim=(-2.6, 2.6),
        ylim=(-1.6, 1.6),
        title="екстремуми f на {g = 0}: лінія рівня дотикається",
    )
    ax.text(-2.5, 1.4, "зелене — умовний min,  фіолетове — умовний max", fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-level-anim",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Множники Лагранжа в русі. Лінія рівня f = x + 2y = c ковзає площиною, а в'язь — коло x² + y² = 1. Поки пряма перетинає коло у двох точках, значення c досяжне на в'язі, але не екстремальне: рухаючись по колу, можна і збільшити, і зменшити f. Останнє досяжне c — дотик, де ∇f = (1, 2) ∥ ∇g = 2(x, y). Звідси x* = ±(1, 2)/√5, f = ±√5, λ = ±√5/2.",
)
def level_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(6, 5.4))
    cs = np.r_[np.linspace(-2.6, 2.6, 26), np.full(5, np.sqrt(5))]
    t = np.linspace(0, 2 * np.pi, 300)
    line = np.linspace(-2, 2, 2)

    def update(i):
        ax.clear()
        c = cs[i]
        ax.plot(np.cos(t), np.sin(t), color=INK, lw=2)
        touch = abs(abs(c) - np.sqrt(5)) < 1e-9
        ax.plot(line, (c - line) / 2, color=GREEN if touch else RUST, lw=1.6)
        # перетини: x² + ((c − x)/2)² = 1  ⇔  5x² − 2cx + c² − 4 = 0
        disc = 80 - 16 * c**2
        if disc >= -1e-9:
            for s in (-1, 1):
                x = (2 * c + s * np.sqrt(max(disc, 0))) / 10
                ax.scatter(x, (c - x) / 2, color=GREEN if touch else RUST, s=30, zorder=5)
        if touch:
            p = np.array([1, 2]) / np.sqrt(5)
            ax.annotate("", p * 1.6, p, arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.8})
            ax.text(*(p * 1.65), "$\\nabla f\\ \\parallel\\ \\nabla g$", color=BLUE, fontsize=10)
        ax.set(
            xlim=(-2, 2),
            ylim=(-2, 2),
            aspect="equal",
            title=f"$x+2y={c:.2f}$" + ("  — дотик: max" if touch else ""),
        )
        _spines(ax)

    return FuncAnimation(fig, update, frames=len(cs), blit=False)


@figure(
    f"{NODE}-degenerate",
    node=NODE,
    caption="Умова незалежності g'ᵢ(a) суттєва (зауваження с. 356–357). Ліворуч — вістря g = y² − x³ = 0. Функція f = x досягає на ньому мінімуму в (0, 0), але ∇f = (1, 0), а ∇g(0) = 0, тож рівність ∇f = λ∇g неможлива ні за якого λ. Метод Лагранжа цю точку пропускає. Праворуч — плоский варіант прикладу Шварца: g = x² задає вісь y, але g' = 0 на всій в'язі. f = x + (y − 1)² має на осі мінімум у (0, 1), бо ∂f/∂y = 0. Формальне ∇f = λ∇g вимагало б ∇f = 0, а тут ∇f = (1, 0).",
)
def degenerate(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.4))
    ax = axs[0]
    x = np.linspace(0, 1.4, 200)
    ax.plot(x, x**1.5, color=INK, lw=2)
    ax.plot(x, -(x**1.5), color=INK, lw=2)
    for c in np.linspace(-0.4, 1.4, 10):
        ax.axvline(c, color="#cccccc", lw=0.7)
    ax.axvline(0, color=RUST, lw=1.4)
    ax.scatter(0, 0, color=RUST, s=45, zorder=5)
    ax.annotate("", (0.45, 0), (0, 0), arrowprops={"arrowstyle": "->", "color": RUST, "lw": 1.6})
    ax.text(0.2, 0.08, "$\\nabla f=(1,0)$", color=RUST)
    ax.text(0.05, -0.35, "$\\nabla g(0)=0$", color=BLUE)
    ax.set(
        xlim=(-0.4, 1.4),
        ylim=(-1.4, 1.4),
        aspect="equal",
        title="min x на $y^2=x^3$: множника немає",
    )
    _spines(ax)
    ax = axs[1]
    xx, yy = np.meshgrid(np.linspace(-1, 1, 300), np.linspace(-0.5, 2.5, 300))
    ax.contour(
        xx,
        yy,
        xx + (yy - 1) ** 2,
        levels=np.linspace(-1, 2.2, 17),
        colors="#c8c8c8",
        linewidths=0.7,
    )
    ax.axvline(0, color=PURPLE, lw=2)
    ax.scatter(0, 1, color=RUST, s=50, zorder=5)
    ax.annotate("", (0.4, 1), (0, 1), arrowprops={"arrowstyle": "->", "color": RUST, "lw": 1.6})
    ax.text(0.08, 1.1, "$\\nabla f=(1,0)$", color=RUST)
    ax.text(
        0.05, 2.15, "A = {g = x² = 0}: вісь y,\n$\\nabla g=(2x,0)=0$ на A", color=PURPLE, fontsize=9
    )
    ax.set(
        aspect="equal",
        xlim=(-1, 1),
        ylim=(-0.5, 2.5),
        title="$f=x+(y-1)^2$: умовний min в (0, 1)",
        xlabel="x",
        ylabel="y",
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-normals-ellipse",
    node=NODE,
    caption="Найближча точка гіперповерхні (III, 10; 8–9). Шукана точка — основа нормалі, проведеної з b. Для еліпса x²/4 + y² = 1 з точки b всередині еволюти (золота астроїда) виходять 4 нормалі. Вони дають умовні min і max відстані та дві сідлові (локальні max/min вздовж в'язі) критичні точки — застереження 1° Шварца. Ззовні еволюти нормалей лише дві: глобальні min і max.",
)
def normals_ellipse(rng: np.random.Generator) -> plt.Figure:
    a, b = 2.0, 1.0
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.3))
    t = np.linspace(0, 2 * np.pi, 400)
    ev = a * a - b * b
    for ax, pt in zip(axs, (np.array([0.5, 0.25]), np.array([1.6, 1.3])), strict=True):
        ax.plot(a * np.cos(t), b * np.sin(t), color=INK, lw=2)
        ax.plot(ev / a * np.cos(t) ** 3, ev / b * np.sin(t) ** 3, color=GOLD, lw=1.2)
        feet = C.closest_point_ellipse(a, b, pt)
        d = [np.linalg.norm(f - pt) for f in feet]
        for f, di in zip(feet, d, strict=True):
            col = GREEN if di == min(d) else (PURPLE if di == max(d) else BLUE)
            ax.plot(*np.c_[pt, f], color=col, lw=1.4)
            ax.scatter(*f, color=col, s=35, zorder=5)
        ax.scatter(*pt, color=RUST, s=45, zorder=6)
        ax.text(pt[0] + 0.05, pt[1] + 0.08, "b", color=RUST, fontsize=12)
        ax.set(aspect="equal", xlim=(-2.4, 2.4), ylim=(-1.5, 1.6), title=f"{len(feet)} нормалі з b")
        _spines(ax)
    axs[0].text(-2.3, -1.45, "зелена — min, фіолетова — max, сині — інші критичні", fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-p-balls",
    node=NODE,
    caption="Одиничні кулі ‖X‖_p ≤ 1 у ℝ² (c₁ = c₂ = 1). При p ≥ 1 куля опукла, і це рівнозначно нерівності Мінковського (теорема 35). При p < 1 куля неопукла («зірка»), і нерівність трикутника порушується. Приклад з виноски с. 361: X = (1, 0), Y = (0, 1) лежать на сфері ‖·‖_{1/2} = 1, а X + Y = (1, 1) має ‖X + Y‖_{1/2} = 4 > 2. При p → ∞ кулі прямують до квадрата ‖·‖_∞ (III, 10; 12).",
)
def p_balls(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.8, 5.6))
    cols = [RUST, GOLD, GREEN, BLUE, PURPLE, INK]
    for p, col in zip((0.5, 1, 1.5, 2, 4, np.inf), cols, strict=True):
        b = _p_sphere(p)
        ax.plot(
            b[:, 0],
            b[:, 1],
            color=col,
            lw=1.8,
            label=f"p = {p:g}" if np.isfinite(p) else "p = ∞",
        )
    ax.scatter([1, 0, 0.5], [0, 1, 0.5], color=RUST, s=30, zorder=5)
    ax.plot([1, 0], [0, 1], color=RUST, lw=0.8, ls="--")
    ax.text(0.52, 0.55, "(X+Y)/2: поза кулею p = ½", color=RUST, fontsize=9)
    ax.legend(loc="upper left", bbox_to_anchor=(1.0, 1.0), frameon=False, fontsize=9)
    ax.set(aspect="equal", xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), title="кулі $\\|X\\|_p\\leq 1$")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-power-means",
    node=NODE,
    caption="Наслідок 2: при Σcᵢ = 1 середнє порядку p ‖X‖_p — неспадна функція p. Воно росте від середнього геометричного Π|Xᵢ|^{cᵢ} при p → 0 (III, 10; 16–17) через арифметичне (p = 1) і квадратичне (p = 2) до max|Xᵢ| при p → ∞ (III, 10; 12). Пунктир — сталі середні рівних чисел: лише тоді зростання нестроге (III, 10; 42). Наслідок 2₂ — нерівність СГ ≤ СА — це порівняння лівого краю з точкою p = 1.",
)
def power_means(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    ps = np.r_[0, np.geomspace(1e-3, 60, 300)]
    sets = [
        (np.array([1.0, 2.0, 4.0, 8.0]), np.full(4, 0.25), BLUE, "X = (1, 2, 4, 8), $c_i=1/4$"),
        (
            np.array([1.0, 2.0, 4.0, 8.0]),
            np.array([0.55, 0.25, 0.15, 0.05]),
            RUST,
            "ті самі X, ваги до малих",
        ),
        (np.array([3.0, 3.0, 3.0, 3.0]), np.full(4, 0.25), GREEN, "X = (3, 3, 3, 3)"),
    ]
    for x, c, col, lab in sets:
        m = C.power_mean_curve(x, c, ps)
        ax.plot(ps[1:], m[1:], color=col, lw=2, ls="--" if np.ptp(x) == 0 else "-", label=lab)
        ax.scatter([1e-3], [m[0]], color=col, s=20)
        ax.axhline(x.max(), color=col, lw=0.5, ls=":")
    ax.axvline(1, color="#bbbbbb", lw=0.8)
    ax.axvline(2, color="#bbbbbb", lw=0.8)
    ax.text(1.05, 0.6, "СА", fontsize=9)
    ax.text(2.1, 0.6, "СКв", fontsize=9)
    ax.text(1.2e-3, 1.2, "СГ", fontsize=9)
    ax.set(
        xscale="log",
        xlabel="p",
        ylabel="$\\|X\\|_p$",
        ylim=(0.5, 8.5),
        title="середні порядку p зростають від СГ до max",
    )
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-lasso-ridge",
    node=NODE,
    caption="Застосування: регуляризація як умовний екстремум. Мінімізуємо квадратичні втрати L(w) (еліпси) за умови ‖w‖_p ≤ t. Оптимум — точка дотику лінії рівня L з кулею: ∇L = −λ∇‖w‖_p, множник Лагранжа λ ≥ 0 — коефіцієнт регуляризації. Для p = 2 (ridge) дотик загальний, обидві ваги ненульові. Для p = 1 (lasso) дотик найімовірніше у вершині, тож w₁ = 0 — розрідженість. Для p = ½ ефект ще сильніший, але задача неопукла (кулі з рис. «p-balls»).",
)
def lasso_ridge(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(12, 4.2))
    w0 = np.array([0.4, 1.9])
    h = np.array([[1.0, 0.3], [0.3, 1.0]])
    xx, yy = np.meshgrid(np.linspace(-1.5, 2.2, 300), np.linspace(-1.5, 2.6, 300))
    d = np.stack([xx - w0[0], yy - w0[1]], -1)
    loss = np.einsum("...i,ij,...j->...", d, h, d)
    for ax, p in zip(axs, (2, 1, 0.5), strict=True):
        ball = _p_sphere(p, 20000)
        dd = ball - w0
        lv = np.einsum("ni,ij,nj->n", dd, h, dd)
        k = int(np.argmin(lv))
        ax.contour(xx, yy, loss, levels=np.linspace(0.05, 6, 14), colors="#c8c8c8", linewidths=0.7)
        ax.contour(xx, yy, loss, levels=[lv[k]], colors=[RUST], linewidths=1.4)
        ax.fill(ball[:, 0], ball[:, 1], color=BLUE, alpha=0.18)
        ax.plot(ball[:, 0], ball[:, 1], color=BLUE, lw=1.5)
        ax.scatter(*w0, color=INK, s=20)
        ax.text(w0[0] + 0.05, w0[1] + 0.08, "$\\hat w$", fontsize=11)
        ax.scatter(*ball[k], color=GREEN, s=50, zorder=5)
        ax.text(
            ball[k][0] + 0.07,
            ball[k][1] - 0.2,
            f"w* = ({abs(ball[k][0]) if abs(ball[k][0]) < 5e-3 else ball[k][0]:.2f}, {ball[k][1]:.2f})",
            fontsize=9,
            color=GREEN,
        )
        ax.axhline(0, color="#dddddd", lw=0.6)
        ax.axvline(0, color="#dddddd", lw=0.6)
        ax.set(
            aspect="equal",
            xlim=(-1.5, 2.2),
            ylim=(-1.5, 2.6),
            title={2: "ridge, p = 2", 1: "lasso, p = 1", 0.5: "p = ½ (неопукло)"}[p],
        )
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-box-ellipse",
    node=NODE,
    caption="Задача 1, плоский аналог. Найбільший прямокутник 4xy, вписаний в еліпс x²/a² + y²/b² = 1, має вершину (a/√2, b/√2): гіпербола xy = const дотикається до еліпса. У просторі те саме дає x = a/√3, y = b/√3, z = c/√3 і V = 8abc/(3√3).",
)
def box_ellipse(rng: np.random.Generator) -> plt.Figure:
    a, b = 3.0, 2.0
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(a * np.cos(t), b * np.sin(t), color=INK, lw=2)
    xs, ys = a / np.sqrt(2), b / np.sqrt(2)
    ax.add_patch(Rectangle((-xs, -ys), 2 * xs, 2 * ys, fill=True, color=BLUE, alpha=0.18))
    ax.add_patch(Rectangle((-xs, -ys), 2 * xs, 2 * ys, fill=False, color=BLUE, lw=1.6))
    x = np.linspace(0.3, 3.3, 300)
    for c in (1.5, xs * ys, 4.5):
        ax.plot(
            x, c / x, color=RUST if c == xs * ys else "#c8c8c8", lw=1.4 if c == xs * ys else 0.8
        )
    ax.scatter(xs, ys, color=GREEN, s=50, zorder=5)
    ax.text(xs + 0.1, ys + 0.1, "$(a/\\sqrt{2},\\ b/\\sqrt{2})$", color=GREEN)
    ax.set(
        aspect="equal",
        xlim=(-3.4, 3.6),
        ylim=(-2.3, 2.6),
        title="max 4xy на еліпсі: xy = const дотикається",
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-maxent",
    node=NODE,
    caption="Задача 2: принцип максимуму ентропії. На симплексі трьох станів (p₁ + p₂ + p₃ = 1) показано ентропію H(p) = −Σ pᵢ ln pᵢ (світліше — більше) і лінію в'язі Σ pᵢEᵢ = U, E = (0, 1, 2). Максимум H на лінії — точка дотику, де pᵢ ∝ e^{−βEᵢ} (розподіл Гіббса, softmax). Множник Лагранжа при енергії — обернена температура β.",
)
def maxent(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.4, 5.4))
    corners = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]])
    n = 220
    i, j = np.meshgrid(np.arange(n + 1), np.arange(n + 1))
    m = i + j <= n
    p1, p2 = i[m] / n, j[m] / n
    p3 = 1 - p1 - p2
    pts = np.c_[p1, p2, p3]
    with np.errstate(divide="ignore", invalid="ignore"):
        h = -np.nansum(np.where(pts > 0, pts * np.log(pts), 0), axis=1)
    xy = pts @ corners
    ax.tricontourf(xy[:, 0], xy[:, 1], h, levels=20, cmap="Greys_r", alpha=0.8)
    e = np.array([0.0, 1.0, 2.0])
    u = 0.7
    # лінія Σ pᵢEᵢ = U на симплексі: p₂ + 2p₃ = U
    s = np.linspace(0, 1, 400)
    line = np.c_[1 - s - (u - s) / 2, s, (u - s) / 2]
    ok = np.all(line >= -1e-12, axis=1)
    lxy = line[ok] @ corners
    ax.plot(lxy[:, 0], lxy[:, 1], color=RUST, lw=2)
    beta = _solve_beta(e, u)
    ps = np.exp(-beta * e) / np.exp(-beta * e).sum()
    ax.scatter(*(ps @ corners), color=GREEN, s=60, zorder=5)
    ax.text(*(ps @ corners + [0.03, 0.03]), f"Гіббс, β = {beta:.2f}", color=GREEN)
    ax.scatter(*(np.full(3, 1 / 3) @ corners), color=GOLD, s=30)
    ax.text(
        *(np.full(3, 1 / 3) @ corners + [0.02, 0.02]), "рівномірний (max H)", fontsize=8, color=GOLD
    )
    for k, lab in enumerate(("E = 0", "E = 1", "E = 2")):
        ax.text(*(corners[k] + [[-0.08, -0.05], [0.02, -0.05], [-0.03, 0.03]][k]), lab, fontsize=9)
    ax.set(
        aspect="equal",
        xlim=(-0.12, 1.12),
        ylim=(-0.1, 0.95),
        title="max H на $\\{\\sum p_iE_i=U\\}$",
    )
    ax.set_axis_off()
    return fig


def _solve_beta(e, u):
    lo, hi = -20.0, 20.0
    for _ in range(100):
        mid = (lo + hi) / 2
        p = np.exp(-mid * e) / np.exp(-mid * e).sum()
        if p @ e > u:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


@figure(
    f"{NODE}-rayleigh",
    node=NODE,
    caption="Задача 3: відношення Релея. Екстремуми q(x) = xᵀAx на колі ‖x‖ = 1 — точки дотику еліпсів q = const з колом. Там 2Ax = λ·2x, тобто x — власний вектор, а множник λ — власне число, яке й дорівнює q(x). Max — λ_max, min — λ_min. Це варіаційний принцип, на якому стоять PCA, спектральна кластеризація і метод Рітца.",
)
def rayleigh(rng: np.random.Generator) -> plt.Figure:
    a = np.array([[2.0, 0.8], [0.8, 0.8]])
    w, v = np.linalg.eigh(a)
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.4), gridspec_kw={"width_ratios": [1, 1.3]})
    ax = axs[0]
    xx, yy = np.meshgrid(np.linspace(-1.6, 1.6, 300), np.linspace(-1.6, 1.6, 300))
    q = a[0, 0] * xx**2 + 2 * a[0, 1] * xx * yy + a[1, 1] * yy**2
    ax.contour(xx, yy, q, levels=np.linspace(0.1, 4, 14), colors="#c8c8c8", linewidths=0.7)
    ax.contour(xx, yy, q, levels=list(w), colors=[BLUE, RUST], linewidths=1.4)
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=INK, lw=2)
    for k, col in ((0, BLUE), (1, RUST)):
        for s in (-1, 1):
            ax.scatter(*(s * v[:, k]), color=col, s=40, zorder=5)
    ax.set(aspect="equal", xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), title="q = λ дотикається до кола")
    _spines(ax)
    ax = axs[1]
    ax.plot(
        t,
        np.einsum("in,ij,jn->n", np.c_[np.cos(t), np.sin(t)].T, a, np.c_[np.cos(t), np.sin(t)].T),
        color=INK,
        lw=1.8,
    )
    ax.axhline(w[0], color=BLUE, lw=1, ls="--")
    ax.axhline(w[1], color=RUST, lw=1, ls="--")
    ax.text(0.1, w[1] - 0.15, f"$\\lambda_{{\\max}}$ = {w[1]:.3f}", color=RUST)
    ax.text(0.1, w[0] + 0.05, f"$\\lambda_{{\\min}}$ = {w[0]:.3f}", color=BLUE)
    ax.set(xlabel="кут θ", ylabel="q(cos θ, sin θ)", title="значення q на колі")
    _spines(ax)
    fig.tight_layout()
    return fig
