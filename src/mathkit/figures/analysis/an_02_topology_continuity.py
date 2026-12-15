"""Гл. II §3 — неперервні відображення й гомеоморфізми: чотири означення, прообрази, образи,
гомеоморфізми областей, неперервна бієкція з розривним оберненим; застосування й задачі."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon, Rectangle

from mathkit.core import continuity as C
from mathkit.figures import figure
from mathkit.figures.analysis.an_02_topology_open_closed import _arrow, _bare
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.03"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


# ── означення ───────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-definitions",
    node=NODE,
    caption="Неперервність у точці a трьома мовами Шварца. Ліворуч — метрична: для смуги ширини 2ε навколо f(a) є η, з яким графік над [a − η, a + η] лежить у смузі. Праворуч — мова околів: прообраз будь-якого околу 𝒱 точки f(a) — окіл точки a (може бути не інтервалом). Для 1/x у точці a = 0,5 найкраще η = εa²/(1 + εa) асиметричне: лівий край ближчий.",
)
def definitions(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.3))
    f = lambda x: 1 / x  # noqa: E731
    a, eps = 0.5, 0.6
    eta = C.eta_for(f, a, eps, hi=a / 2)
    x = np.linspace(0.25, 1.4, 400)
    ax = axs[0]
    ax.plot(x, f(x), color=INK, lw=1.6)
    ax.axhspan(f(a) - eps, f(a) + eps, color=BLUE, alpha=0.15)
    ax.axvspan(a - eta, a + eta, color=RUST, alpha=0.18)
    xx = np.linspace(a - eta, a + eta, 100)
    ax.plot(xx, f(xx), color=RUST, lw=3)
    ax.plot([a], [f(a)], "o", color=INK)
    ax.text(1.0, f(a) + eps + 0.1, "$f(a) \\pm \\varepsilon$", color=BLUE)
    ax.text(a - eta, 0.45, "$a - \\eta$", color=RUST, ha="right", fontsize=10)
    ax.text(a + eta, 0.45, "$a + \\eta$", color=RUST, fontsize=10)
    ax.set(
        ylim=(0.3, 4),
        xlim=(0.25, 1.4),
        title=f"$1/x$: $a = {a}$, $\\varepsilon = {eps}$, $\\eta \\approx {eta:.3f}$",
    )
    _spines(ax)
    ax = axs[1]
    g = lambda x: np.sin(3 * x) + 0.4 * x  # noqa: E731
    x = np.linspace(-2, 3, 800)
    ax.plot(x, g(x), color=INK, lw=1.4)
    lo, hi = 0.55, 1.05
    ax.axhspan(lo, hi, color=BLUE, alpha=0.15)
    mask = (g(x) > lo) & (g(x) < hi)
    runs = []
    inside = False
    for xi, m in zip(x, mask, strict=True):
        if m and not inside:
            s0 = xi
            inside = True
        if not m and inside:
            runs.append((s0, xi))
            inside = False
    for s0, s1 in runs:
        ax.plot([s0, s1], [-1.5, -1.5], color=RUST, lw=4, solid_capstyle="butt")
        ax.axvspan(s0, s1, color=RUST, alpha=0.08)
    ax.text(-1.9, hi + 0.1, "відкрита $V$", color=BLUE)
    ax.text(-1.9, -1.35, "$f^{-1}(V)$ — відкрита (об'єднання інтервалів)", color=RUST, fontsize=10)
    ax.set(ylim=(-1.8, 2.4), title="теорема 7: прообраз відкритого відкритий")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-step-preimage",
    node=NODE,
    caption="Розривна функція — та, для якої теорема 7 ламається. Для «сходинки» H (0 при x < 0, 1 при x ≥ 0) прообраз відкритого інтервалу ]1/2, 3/2[ — промінь [0, +∞[: він не відкритий, бо в точці 0 жодна куля не лежить у ньому. Саме в точці 0 H розривна. У нейромережах це причина, з якої порогові активації замінюють сигмоїдою або ReLU.",
)
def step_preimage(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.5, 3.8))
    ax.plot([-2, 0], [0, 0], color=INK, lw=2)
    ax.plot([0, 2], [1, 1], color=INK, lw=2)
    ax.plot([0], [0], "o", color="white", mec=INK, ms=7)
    ax.plot([0], [1], "o", color=INK, ms=7)
    ax.axhspan(0.5, 1.5, color=BLUE, alpha=0.15)
    ax.plot([0, 2], [-0.45, -0.45], color=RUST, lw=5, solid_capstyle="butt")
    ax.plot([0], [-0.45], "o", color=RUST, ms=8)
    ax.add_patch(Circle((0, -0.45), 0.18, fc="none", ec=RUST, ls="--"))
    ax.text(
        0.25,
        -0.75,
        "$H^{-1}(]1/2, 3/2[) = [0, +\\infty[$ — не відкрита в 0",
        color=RUST,
        fontsize=10,
    )
    ax.text(-1.9, 1.3, "$V = ]1/2, 3/2[$", color=BLUE)
    ax.set(xlim=(-2, 2), ylim=(-1, 1.7), yticks=[0, 1])
    _spines(ax)
    return fig


@figure(
    f"{NODE}-images",
    node=NODE,
    caption="Зауваження с. 53–54 і задача 3: неперервне відображення не зобов'язане переводити відкрите у відкрите чи замкнене в замкнене. Ліворуч — x²(]−1, 1[) = [0, 1[. Посередині — arctan(ℝ) = ]−π/2, π/2[: образ замкненого ℝ не замкнений. Праворуч — проєкція замкненої гіперболи xy = 1 на вісь x дає ℝ ∖ {0}, яка не замкнена. Прообрази при цьому завжди «правильні» (теореми 7–8).",
)
def images(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.9))
    ax = axs[0]
    x = np.linspace(-1, 1, 300)
    ax.plot(x, x**2, color=INK)
    ax.plot([-1, 1], [-0.15, -0.15], color=BLUE, lw=4, solid_capstyle="butt")
    ax.plot([-1, 1], [-0.15, -0.15], "o", color="white", mec=BLUE, ms=6)
    ax.plot([-0.15, -0.15], [0, 1], color=RUST, lw=4, solid_capstyle="butt", transform=ax.transData)
    ax.plot([-0.15], [0], "o", color=RUST, ms=6)
    ax.plot([-0.15], [1], "o", color="white", mec=RUST, ms=6)
    ax.set(xlim=(-1.2, 1.2), ylim=(-0.3, 1.2), title="$x^2(]-1, 1[) = [0, 1[$")
    _spines(ax)
    ax = axs[1]
    x = np.linspace(-8, 8, 400)
    ax.plot(x, np.arctan(x), color=INK)
    for s in (-1, 1):
        ax.axhline(s * np.pi / 2, color=RUST, ls=":", lw=1)
    ax.set(title="$\\arctan(\\mathbb{R}) = ]-\\pi/2, \\pi/2[$", ylim=(-2, 2))
    _spines(ax)
    ax = axs[2]
    for s in (-1, 1):
        x = s * np.geomspace(0.15, 4, 200)
        ax.plot(x, 1 / x, color=INK)
    ax.plot([-4, -0.02], [0, 0], color=RUST, lw=4, solid_capstyle="butt")
    ax.plot([0.02, 4], [0, 0], color=RUST, lw=4, solid_capstyle="butt")
    ax.plot([0], [0], "o", color="white", mec=RUST, ms=7)
    ax.set(
        xlim=(-4, 4),
        ylim=(-6.5, 6.5),
        title="проєкція $\\{xy = 1\\}$: $\\mathbb{R} \\setminus \\{0\\}$",
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-composition",
    node=NODE,
    caption="Теорема 10 у мові околів: щоб прообраз околу 𝒲 точки c = h(a) при h = g ∘ f був околом a, беремо 𝒱 = g⁻¹(𝒲) — окіл b = f(a) (неперервність g), а потім 𝒰 = f⁻¹(𝒱) — окіл a (неперервність f). Бо h⁻¹(𝒲) = f⁻¹(g⁻¹(𝒲)).",
)
def composition(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(11, 3.6))
    centres = [(0, 0), (4, 0), (8, 0)]
    names = ["$E$", "$F$", "$G$"]
    nb = [
        ("$\\mathcal{U} = f^{-1}(\\mathcal{V})$", 0.8, GREEN),
        ("$\\mathcal{V} = g^{-1}(\\mathcal{W})$", 0.9, RUST),
        ("$\\mathcal{W}$", 1.0, BLUE),
    ]
    pts = ["$a$", "$b = f(a)$", "$c = g(b)$"]
    for (cx, cy), nm, (lab, r, col), pt in zip(centres, names, nb, pts, strict=True):
        ax.add_patch(Rectangle((cx - 1.6, cy - 1.5), 3.2, 3.0, fc="#f6f6f6", ec=FAINT))
        ax.text(cx - 1.5, cy + 1.25, nm, fontsize=13)
        blob = (
            np.c_[np.cos(np.linspace(0, 2 * np.pi, 60)), np.sin(np.linspace(0, 2 * np.pi, 60))] * r
        )
        blob *= 1 + 0.15 * np.sin(3 * np.linspace(0, 2 * np.pi, 60) + cx)[:, None]
        ax.add_patch(Polygon(blob + np.array([cx, cy]), fc=col, alpha=0.2, ec=col))
        ax.plot([cx], [cy], "o", color=INK, ms=4)
        ax.text(cx + 0.08, cy + 0.1, pt, fontsize=10)
        ax.text(cx, cy - 1.35, lab, fontsize=10, ha="center", color=col)
    _arrow(ax, (1.7, 0.6), (2.3, 0.6), color=INK, scale=12)
    ax.text(2.0, 0.8, "$f$", ha="center", fontsize=12)
    _arrow(ax, (5.7, 0.6), (6.3, 0.6), color=INK, scale=12)
    ax.text(6.0, 0.8, "$g$", ha="center", fontsize=12)
    _arrow(ax, (0.5, 1.6), (7.5, 1.6), color=PURPLE, rad=-0.15, scale=12)
    ax.text(4, 2.25, "$h = g \\circ f$", ha="center", color=PURPLE, fontsize=12)
    _bare(ax, ((-2, 10), (-1.8, 2.7)))
    return fig


# ── гомеоморфізми ─────────────────────────────────────────────────────────────


def _polar_grid(n_r=8, n_t=24, m=200):
    lines = []
    for r in np.linspace(0.12, 0.98, n_r):
        t = np.linspace(0, 2 * np.pi, m)
        lines.append(np.c_[r * np.cos(t), r * np.sin(t)])
    for t in np.linspace(0, 2 * np.pi, n_t, endpoint=False):
        r = np.linspace(0, 0.98, m)
        lines.append(np.c_[r * np.cos(t), r * np.sin(t)])
    return lines


@figure(
    f"{NODE}-homeomorphisms",
    node=NODE,
    caption="Приклад с. 55: гомеоморфні області площини. Угорі: полярна сітка круга і її образи в трикутнику (x ↦ x‖x‖/μ(x), μ — функціонал Мінковського трикутника) і в усій площині (x ↦ x/(1 − ‖x‖)). Унизу: півплощина y > 0, область над параболою й область під нею; гомеоморфізми — вертикальні зсуви (x, y) ↦ (x, y + x²) і (x, y) ↦ (x, 2x² − y).",
)
def homeomorphisms(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 3, figsize=(12, 7.6))
    grid = _polar_grid()
    maps = [
        (lambda p: p, "круг"),
        (C.disc_to_polygon, "трикутник"),
        (C.disc_to_plane, "$\\mathbb{R}^2$ (обрізано)"),
    ]
    for ax, (f, t) in zip(axs[0], maps, strict=True):
        for k, ln in enumerate(grid):
            q = f(ln)
            ax.plot(*q.T, color=BLUE if k < 8 else RUST, lw=0.7)
        ax.set_title(t)
        lim = 1.1 if t != "$\\mathbb{R}^2$ (обрізано)" else 6
        _bare(ax, ((-lim, lim), (-lim, lim)))
    xs = np.linspace(-2, 2, 17)
    ys = np.linspace(0.05, 4, 12)
    for ax, (f, t) in zip(
        axs[1],
        [(lambda p: p, "$y > 0$"), (lambda p: np.c_[p[:, 0], p[:, 1] + p[:, 0] ** 2], "$y > x^2$"),
         (lambda p: C.above_to_below(np.c_[p[:, 0], p[:, 1] + p[:, 0] ** 2]), "$y < x^2$")],
        strict=True,
    ):  # fmt: skip
        for x0 in xs:
            p = np.c_[np.full(100, x0), np.linspace(0.02, 4, 100)]
            ax.plot(*f(p).T, color=RUST, lw=0.7)
        for y0 in ys:
            p = np.c_[np.linspace(-2, 2, 200), np.full(200, y0)]
            ax.plot(*f(p).T, color=BLUE, lw=0.7)
        xx = np.linspace(-2.2, 2.2, 200)
        if t != "$y > 0$":
            ax.plot(xx, xx**2, color=INK, lw=1.2, ls="--")
        else:
            ax.axhline(0, color=INK, lw=1.2, ls="--")
        ax.set_title(t)
        _bare(ax, ((-2.3, 2.3), (-4.5, 7)))
    return fig


@figure(
    f"{NODE}-disc-square-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Гомеоморфізм відкритого круга на відкритий квадрат (задача 1) як неперервна деформація: x ↦ x·((1 − s) + s‖x‖₂/‖x‖_∞), s від 0 до 1 і назад. Кожен проміжний крок — гомеоморфізм; кола радіуса r стають квадратами ‖x‖_∞ = r, промені з центру лишаються на місці.",
)
def disc_square_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(4.8, 4.8))
    grid = _polar_grid(n_r=7, n_t=16)
    ss = np.r_[np.linspace(0, 1, 24), np.ones(6), np.linspace(1, 0, 24), np.zeros(6)]

    def frame(k):
        s = ss[k]
        ax.clear()
        for j, ln in enumerate(grid):
            q = C.disc_to_square(ln)
            ax.plot(*((1 - s) * ln + s * q).T, color=BLUE if j < 7 else RUST, lw=0.8)
        ax.set_title(f"$s = {s:.2f}$")
        _bare(ax, ((-1.1, 1.1), (-1.1, 1.1)))
        return ()

    return FuncAnimation(fig, frame, frames=len(ss), blit=False)


@figure(
    f"{NODE}-continuous-bijection",
    node=NODE,
    caption="Неперервна бієкція — не обов'язково гомеоморфізм. Ліворуч — зауваження Шварца: тотожне відображення ℝ з дискретною метрикою на ℝ звичайну. Будь-яке відображення з дискретного простору неперервне, але обернене переводить відкриту в дискретному {0} у невідкриту {0}. Праворуч — задача 4: t ↦ (cos t, sin t) з [0, 2π[ на коло; обернене «рве» коло в точці (1, 0): близькі точки (руді) мають прообрази на відстані майже 2π.",
)
def continuous_bijection(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    xs = np.linspace(-2, 2, 25)
    ax.plot(xs, np.full_like(xs, 1), "o", color=BLUE, ms=4)
    ax.plot([-2, 2], [0, 0], color=INK, lw=2)
    for x in xs[::3]:
        _arrow(ax, (x, 0.9), (x, 0.08), color=FAINT, scale=7)
    ax.plot([0], [1], "o", color=RUST, ms=8)
    ax.add_patch(Circle((0, 1), 0.12, fc="none", ec=RUST))
    ax.text(
        -2,
        1.2,
        "$(\\mathbb{R}, d_{\\mathrm{disc}})$: $\\{0\\} = B_0(0, 1/2)$ відкрита",
        fontsize=10,
        color=BLUE,
    )
    ax.text(-2, -0.35, "$(\\mathbb{R}, |\\cdot|)$: $\\{0\\}$ не відкрита", fontsize=10)
    _bare(ax, ((-2.3, 2.3), (-0.6, 1.5)))
    ax = axs[1]
    t = np.linspace(0, 2 * np.pi, 400, endpoint=False)
    ax.plot(t, np.full_like(t, -1.8), color=BLUE, lw=3)
    ax.plot([0], [-1.8], "o", color=BLUE, ms=6)
    ax.plot([2 * np.pi], [-1.8], "o", color="white", mec=BLUE, ms=6)
    c = np.array([np.pi, 1.2])
    ax.plot(c[0] + np.cos(t), c[1] + np.sin(t), color=BLUE, lw=2)
    d = 0.25
    for tt in (d, 2 * np.pi - d):
        p = c + np.array([np.cos(tt), np.sin(tt)])
        ax.plot(*p, "o", color=RUST, ms=6)
        ax.plot([tt], [-1.8], "o", color=RUST, ms=6)
        _arrow(ax, (tt, -1.65), p, color=RUST, rad=0.0, scale=8)
    ax.text(np.pi, -2.35, "$[0, 2\\pi[$", ha="center")
    ax.text(c[0] + 1.15, c[1], "$(1, 0)$", fontsize=10, va="center")
    ax.set(xlim=(-0.3, 2 * np.pi + 0.8), ylim=(-2.6, 2.5), aspect="equal")
    _bare(ax)
    return fig


# ── застосування ─────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-neural-ode",
    node=NODE,
    caption="Потік ОДР x′ = v(x, t) — гомеоморфізм: траєкторії не перетинаються, тож у 1D порядок точок зберігається. Тому Neural ODE не може розділити класи, що чергуються на прямій (сині, руді, сині): ліворуч траєкторії довільного потоку, праворуч — вихід, де чергування лишилося. Augmented Neural ODE додає вимір, щоб обійти обмеження.",
)
def neural_ode(rng: np.random.Generator) -> plt.Figure:
    x0 = np.sort(
        np.r_[rng.uniform(-2, -0.8, 12), rng.uniform(-0.5, 0.5, 12), rng.uniform(0.8, 2, 12)]
    )
    cls = np.where(np.abs(x0) < 0.65, 1, 0)
    traj = C.flow_1d(x0, lambda x, t: 1.5 * np.sin(2 * x) - 0.8 * x * np.cos(3 * t))
    t = np.linspace(0, 1, traj.shape[0])
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.6, 1]})
    ax = axs[0]
    for j in range(len(x0)):
        ax.plot(t, traj[:, j], color=RUST if cls[j] else BLUE, lw=1)
    ax.set(xlabel="$t$", ylabel="$x(t)$")
    _spines(ax)
    ax = axs[1]
    for y, xs, lab in ((1, x0, "вхід"), (0, traj[-1], "вихід")):
        ax.scatter(xs, np.full_like(xs, y), c=[RUST if c else BLUE for c in cls], s=25)
        ax.text(xs.min() - 0.2, y, lab, ha="right", va="center", fontsize=10)
    ax.set(ylim=(-0.6, 1.6), yticks=[], title="порядок класів той самий")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-angle-wrap",
    node=NODE,
    caption="Чому мережі передбачають кут як (cos θ, sin θ), а не θ. Відображення коло → [0, 2π[ розривне (задача 4), тож неперервна мережа, що має видавати θ, мусить «перескочити» поблизу θ = 0 ≡ 2π: ліворуч — найкраще неперервне наближення кута з шумних даних, його помилка (як кута на колі) велика біля розриву. Праворуч — ціль (cos θ, sin θ) неперервна, і проблема зникає. Те саме з поворотами в 3D: кватерніони чи 6D-подання замість кутів Ейлера.",
)
def angle_wrap(rng: np.random.Generator) -> plt.Figure:
    th = np.sort(rng.uniform(0, 2 * np.pi, 300))
    x = np.c_[np.cos(th), np.sin(th)] + rng.normal(scale=0.05, size=(300, 2))
    phi = np.arctan2(x[:, 1], x[:, 0])
    feats = np.c_[np.ones_like(phi), *[f(k * phi) for k in range(1, 6) for f in (np.cos, np.sin)]]
    coef, *_ = np.linalg.lstsq(feats, th, rcond=None)
    pred = feats @ coef
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.9))
    ax = axs[0]
    ax.plot(th, pred, ".", color=RUST, ms=3, label="неперервна регресія на $\\theta$")
    ax.plot([0, 2 * np.pi], [0, 2 * np.pi], color=INK, lw=0.8, label="ідеал")
    ax2 = ax.twinx()
    ax2.plot(th, C.angle_regression_error(th, pred), color=PURPLE, lw=0.8)
    ax2.set_ylabel("помилка кута", color=PURPLE)
    ax.set(xlabel="справжній $\\theta$", ylabel="передбачений")
    ax.legend(fontsize=8, loc="upper left")
    ax = axs[1]
    pc = feats @ np.linalg.lstsq(feats, np.cos(th), rcond=None)[0]
    ps = feats @ np.linalg.lstsq(feats, np.sin(th), rcond=None)[0]
    err = C.angle_regression_error(th, np.arctan2(ps, pc))
    ax.plot(th, err, color=GREEN, lw=0.8)
    ax.set(
        xlabel="справжній $\\theta$",
        ylabel="помилка кута",
        title="ціль $(\\cos\\theta, \\sin\\theta)$",
        ylim=(0, 3.2),
    )
    _spines(ax)
    fig.subplots_adjust(wspace=0.55)
    return fig


@figure(
    f"{NODE}-ill-posed",
    node=NODE,
    caption="Некоректні задачі (Адамар): пряме відображення неперервне й ін'єктивне, а обернене — ні. Рівняння теплопровідності за час t множить моду sin kx на e^{−k²t}; обернення («відновити початковий стан») множить на e^{k²t}. Похибка 10⁻⁶ у k-й моді виросте до 10⁻⁶·e^{k²t}. Регуляризація (Тихонов, обрізання спектра) робить обернене неперервним ціною зсуву.",
)
def ill_posed(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.9))
    k = np.arange(1, 16)
    ax = axs[0]
    for t, col in ((0.01, BLUE), (0.05, RUST), (0.1, GREEN)):
        ax.semilogy(k, np.exp(-(k**2) * t), "o-", color=col, ms=3, label=f"пряме, $t = {t}$")
        ax.semilogy(k, C.backward_heat_amplification(k, t), "s--", color=col, ms=3)
    ax.set(xlabel="мода $k$", ylabel="множник")
    ax.legend(fontsize=8)
    _spines(ax)
    ax = axs[1]
    x = np.linspace(0, np.pi, 400)
    u0 = np.sin(x) + 0.3 * np.sin(3 * x)
    t = 0.05
    ut = np.exp(-t) * np.sin(x) + 0.3 * np.exp(-9 * t) * np.sin(3 * x)
    noise = 1e-4 * np.sin(14 * x)
    back = (
        np.sin(x)
        + 0.3 * np.sin(3 * x)
        + 1e-4 * C.backward_heat_amplification(14, t) * np.sin(14 * x)
    )
    ax.plot(x, u0, color=INK, lw=1.5, label="$u_0$")
    ax.plot(x, ut + noise, color=BLUE, lw=1.2, label="$u(t)$ + шум $10^{-4}$")
    ax.plot(x, back, color=RUST, lw=1, label="наївне обернення")
    ax.set(ylim=(-2, 2.5))
    ax.legend(fontsize=8)
    _spines(ax)
    return fig


# ── задачі ───────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-problem-matrices",
    node=NODE,
    caption="Задача 2: GL₂(ℝ) відкрита. Для A = [[2, 1], [1, 2]] радіус найбільшої кулі (у спектральній нормі), що лежить у GL, — σ_min(A) = 1. Переріз площиною A + s E₁ + t E₂ (E₁, E₂ — напрямки найменшого й найбільшого сингулярного числа): вироджені матриці (руда крива det = 0) не підходять ближче, ніж на σ_min; найближча вироджена — A − σ_min u vᵀ (Еккарт–Янг).",
)
def problem_matrices(rng: np.random.Generator) -> plt.Figure:
    a = np.array([[2.0, 1.0], [1.0, 2.0]])
    u, s, vt = np.linalg.svd(a)
    e1 = np.outer(u[:, -1], vt[-1])
    e2 = np.outer(u[:, 0], vt[0])
    ss, tt = np.meshgrid(np.linspace(-4, 2, 400), np.linspace(-4, 2, 400))
    det = np.vectorize(lambda x, y: np.linalg.det(a + x * e1 + y * e2))(ss, tt)
    fig, ax = plt.subplots(figsize=(6.2, 5.6))
    ax.contourf(ss, tt, np.sign(det), levels=[-1.5, 0, 1.5], colors=["#f4d6cc", "#dbe9f6"])
    ax.contour(ss, tt, det, levels=[0], colors=RUST, linewidths=1.6)
    ax.add_patch(Circle((0, 0), C.gl_radius(a), fc="none", ec=BLUE, lw=1.4, ls="--"))
    ax.plot([0], [0], "o", color=INK)
    ax.text(0.08, 0.1, "$A$", fontsize=12)
    ax.plot([-s[-1]], [0], "o", color=RUST)
    ax.text(-s[-1] - 0.1, 0.15, "$A - \\sigma_{\\min} u v^T$", color=RUST, ha="right", fontsize=10)
    ax.set(
        xlabel="$s$ (уздовж $u_{\\min} v_{\\min}^T$)",
        ylabel="$t$ (уздовж $u_{\\max} v_{\\max}^T$)",
        aspect="equal",
    )
    ax.text(0.9, -2.5, "$\\det > 0$", color=BLUE)
    ax.text(-3.9, 1.6, "$\\det < 0$", color=RUST)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-problem-whiskers",
    node=NODE,
    caption="Задача 5 (рис. 1 Шварца): E — коло з зовнішнім «вусом», F — з внутрішнім. Відображення, тотожне на колі й дзеркальне на вусі ((0, y) ↦ (0, 2 − y)), — гомеоморфізм E на F (кольори показують відповідність точок). Але гомеоморфізму всієї площини, що переводить E в F, немає: вус E лежить у необмеженій компоненті ℝ² ∖ коло, вус F — в обмеженій.",
)
def problem_whiskers(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4.6))
    s = np.linspace(0, 2, 801)
    cmap = plt.get_cmap("viridis")
    for ax, f, t in ((axs[0], C.whisker_E, "$E$"), (axs[1], C.whisker_F, "$F$")):
        p = f(s)
        circ = s < 1
        ax.scatter(*p[circ].T, c=s[circ], cmap=cmap, s=3, vmin=0, vmax=2)
        ax.scatter(*p[~circ].T, c=s[~circ], cmap=cmap, s=6, vmin=0, vmax=2)
        ax.set_title(t, fontsize=13)
        _bare(ax, ((-1.4, 1.4), (-1.3, 2.2)))
    _arrow(axs[0], (1.3, 0.5), (1.9, 0.5), color=INK, scale=14)
    return fig
