"""Гл. II §1 — метричні простори: нерівність трикутника, кулі ℓᵖ, дискретна метрика, метрика arctan,
Коші — Буняковський — Шварц, застосування і задачі."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, FancyArrowPatch, Polygon

from mathkit.core import metrics as mt
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.01"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _arrow(ax, a, b, color=FAINT, rad=0.0, lw=1.0, scale=10):
    ax.add_patch(
        FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=scale, shrinkA=3, shrinkB=3,
                        color=color, lw=lw, connectionstyle=f"arc3,rad={rad}")
    )  # fmt: skip


def _lp_curve(p: float, n: int = 721) -> tuple[np.ndarray, np.ndarray]:
    """Межа одиничної кулі ℓᵖ у ℝ²: |x|ᵖ + |y|ᵖ = 1."""
    t = np.linspace(0, 2 * np.pi, n)
    c, s = np.cos(t), np.sin(t)
    if math.isinf(p):
        r = 1 / np.maximum(np.abs(c), np.abs(s))
    else:
        r = (np.abs(c) ** p + np.abs(s) ** p) ** (-1 / p)
    return r * c, r * s


def _clean(ax):
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


# ── (II, 1; 2), (II, 1; 3) ───────────────────────────────────────────────────


@figure(
    f"{NODE}-triangle",
    node=NODE,
    caption="Ліворуч (II, 1; 2): якщо z пробігає сферу радіуса d(y, z) з центром y, відстань d(x, z) лежить між |d(x, y) − d(y, z)| (найближча точка) і d(x, y) + d(y, z) (найдальша). Обидві межі — наслідки нерівності трикутника, і обидві досягаються. Праворуч (II, 1; 3): ламана не коротша за відрізок між кінцями.",
)
def triangle(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    ax = axs[0]
    x, y, r = np.array([0.0, 0.0]), np.array([3.0, 0.0]), 1.4
    t = np.linspace(0, 2 * np.pi, 400)
    zs = y + r * np.c_[np.cos(t), np.sin(t)]
    dist = np.linalg.norm(zs - x, axis=1)
    sc = ax.scatter(zs[:, 0], zs[:, 1], c=dist, cmap="Blues", s=6, vmin=1.0, vmax=4.6)
    cb = fig.colorbar(sc, ax=ax, fraction=0.04)
    cb.set_label("$d(x, z)$")
    for p, lab in ((x, "$x$"), (y, "$y$")):
        ax.plot(*p, "o", color=INK, ms=5)
        ax.text(p[0] - 0.1, p[1] + 0.2, lab, fontsize=13)
    near, far = y + np.array([-r, 0]), y + np.array([r, 0])
    ax.plot([x[0], near[0]], [0, 0], color=GREEN, lw=2.2)
    ax.plot([x[0], far[0]], [-0.12, -0.12], color=RUST, lw=1.2)
    ax.text(0.5, 0.25, "$|d(x,y)-d(y,z)|$", color=GREEN, fontsize=10.5)
    ax.text(1.0, -0.55, "$d(x,y)+d(y,z)$", color=RUST, fontsize=10.5)
    zz = y + r * np.array([np.cos(2.0), np.sin(2.0)])
    ax.plot([x[0], zz[0], y[0]], [x[1], zz[1], y[1]], color=INK, lw=0.8, ls="--")
    ax.plot(*zz, "o", color=INK, ms=4)
    ax.text(zz[0] - 0.2, zz[1] + 0.2, "$z$", fontsize=13)
    ax.set(xlim=(-0.6, 5.0), ylim=(-1.9, 1.9), aspect="equal", xticks=[], yticks=[])
    ax.set_title("(II, 1; 2)")
    for s in ax.spines.values():
        s.set_visible(False)
    ax = axs[1]
    pts = np.array([[0, 0], [1, 1.2], [2.2, 0.4], [2.8, 1.6], [4.0, 0.9], [5, 0.2]])
    ax.plot(pts[:, 0], pts[:, 1], "o-", color=BLUE, lw=1.4)
    ax.plot([pts[0, 0], pts[-1, 0]], [pts[0, 1], pts[-1, 1]], color=RUST, lw=1.6)
    for i, p in enumerate(pts):
        ax.text(p[0], p[1] + 0.15, f"$x_{i + 1}$", ha="center", fontsize=11)
    seg = sum(np.linalg.norm(b - a) for a, b in itertools.pairwise(pts))
    ax.text(2.5, -0.5, f"$\\sum d(x_i, x_{{i+1}}) = {seg:.2f}$   $\\geq$   $d(x_1, x_6) = {np.linalg.norm(pts[-1] - pts[0]):.2f}$",
            ha="center", fontsize=10.5)  # fmt: skip
    ax.set(xlim=(-0.4, 5.4), ylim=(-0.9, 2.0), aspect="equal", xticks=[], yticks=[])
    ax.set_title("(II, 1; 3)")
    for s in ax.spines.values():
        s.set_visible(False)
    return fig


# ── кулі норм Шварца і p < 1 ──────────────────────────────────────────────────


@figure(
    f"{NODE}-unit-balls",
    node=NODE,
    caption="Одиничні кулі трьох норм Шварца на ℝ² (с. 43): Σ|xᵢ| — ромб, (Σ|xᵢ|²)^{1/2} — круг, max|xᵢ| — квадрат. Кожна опукла (II, 1; 7): відрізок між двома точками кулі лишається в ній. Праворуч «куля» (|x|^{1/2} + |y|^{1/2})² ≤ 1 — не опукла: середина відрізка між (1, 0) і (0, 1) виходить назовні. Тому p < 1 не дає норми: порушено умову опуклості (II, 1; 4) 3).",
)
def unit_balls(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(12, 3.4))
    specs = [(1, "$\\|x\\|_1 = \\sum |x_i|$", BLUE), (2, "$\\|x\\|_2$", GREEN),
             (math.inf, "$\\|x\\|_\\infty = \\max |x_i|$", PURPLE), (0.5, "$p = 1/2$: не норма", RUST)]  # fmt: skip
    for ax, (p, title, c) in zip(axs, specs, strict=True):
        xs, ys = _lp_curve(p)
        ax.fill(xs, ys, color=c, alpha=0.15)
        ax.plot(xs, ys, color=c, lw=1.5)
        a, b = (
            (np.array([1.0, 0.0]), np.array([0.0, 1.0]))
            if p == 0.5
            else (np.array([0.75, -0.6]), np.array([-0.3, 0.9]))
        )
        if p != 0.5:
            a, b = a / mt.lp_norm(a, p), b / mt.lp_norm(b, p)
        ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=1.2)
        mid = (a + b) / 2
        ax.plot(*mid, "o", color=RUST if p == 0.5 else INK, ms=5)
        if p == 0.5:
            ax.text(mid[0] + 0.05, mid[1] + 0.12, "$\\|\\cdot\\| = 2$", color=RUST, fontsize=10)
        ax.axhline(0, color="#dddddd", lw=0.6)
        ax.axvline(0, color="#dddddd", lw=0.6)
        ax.set(
            xlim=(-1.25, 1.25),
            ylim=(-1.25, 1.25),
            aspect="equal",
            xticks=[],
            yticks=[],
            title=title,
        )
        for s in ax.spines.values():
            s.set_visible(False)
    return fig


@figure(
    f"{NODE}-lp-morph-anim",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Одинична куля ‖x‖ₚ ≤ 1 у ℝ² при p від 0.4 до ∞. При p ≥ 1 вона опукла і задає норму; при p < 1 (руде) межа прогинається всередину, і нерівність трикутника ламається. Площа росте від 2/3·… до 4; у p = 2 — π.",
)
def lp_morph_anim(rng: np.random.Generator) -> FuncAnimation:
    ps = (
        list(np.geomspace(0.4, 1, 10))
        + list(np.geomspace(1, 2, 8))[1:]
        + list(np.geomspace(2, 30, 14))[1:]
        + [math.inf]
    )
    fig, ax = plt.subplots(figsize=(5.2, 5.2))

    def frame(k: int):
        ax.clear()
        p = ps[k]
        c = RUST if p < 1 - 1e-9 else BLUE
        for q, cc in ((1, "#cccccc"), (2, "#cccccc"), (math.inf, "#cccccc")):
            xs, ys = _lp_curve(q)
            ax.plot(xs, ys, color=cc, lw=0.8)
        xs, ys = _lp_curve(p)
        ax.fill(xs, ys, color=c, alpha=0.18)
        ax.plot(xs, ys, color=c, lw=2)
        lab = "\\infty" if math.isinf(p) else f"{p:.2f}"
        ax.set_title(f"$p = {lab}$,  площа {mt.lp_ball_area(p):.3f}" + ("  — не опукла" if p < 1 - 1e-9 else ""),
                     color=c, fontsize=12)  # fmt: skip
        ax.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), aspect="equal", xticks=[], yticks=[])
        for s in ax.spines.values():
            s.set_visible(False)
        return ()

    frames = list(range(len(ps))) + [len(ps) - 1] * 5
    return FuncAnimation(fig, frame, frames=frames, blit=False)


# ── дискретна метрика і метрика arctan ───────────────────────────────────────


@figure(
    f"{NODE}-discrete",
    node=NODE,
    caption="Дискретна метрика (приклад 4°): усі різні точки на відстані 1. Відкрита куля B₀(a, 1) — лише центр, замкнена B(a, 1) — увесь простір, сфера радіуса 2 — порожня для кожного центра (тож сфери з різними центрами збігаються). Куля не визначає ні центра, ні радіуса: B(a, 1) = B(b, 7). Простір обмежений, хоч і нескінченний.",
)
def discrete(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.6))
    k = 7
    ang = np.linspace(0, 2 * np.pi, k, endpoint=False) + np.pi / 2
    pts = np.c_[np.cos(ang), np.sin(ang)]
    labels = list("abcdefg")
    titles = ["$B_0(a, 1) = \\{a\\}$", "$B(a, 1) = E$", "$S(a, 2) = \\varnothing$"]
    for idx, ax in enumerate(axs):
        for i, j in itertools.combinations(range(k), 2):
            ax.plot(*zip(pts[i], pts[j], strict=True), color="#e2e2e2", lw=0.7)
        inside = [0] if idx == 0 else (list(range(k)) if idx == 1 else [])
        for i, p in enumerate(pts):
            on = i in inside
            ax.plot(
                *p,
                "o",
                ms=13,
                color=BLUE if on else "white",
                mec=BLUE if on else FAINT,
                mew=1.2,
                alpha=0.85,
            )
            ax.text(
                p[0],
                p[1],
                labels[i],
                ha="center",
                va="center",
                fontsize=10,
                color="white" if on else INK,
            )
        ax.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), aspect="equal", title=titles[idx])
        ax.axis("off")
    axs[0].text(0, -1.35, "усі ребра — довжини 1", ha="center", fontsize=9.5, color=FAINT)
    return fig


@figure(
    f"{NODE}-arctan",
    node=NODE,
    caption="Приклад 2° з F = arctan: d(x, y) = |arctan x − arctan y|. Кулі радіуса 0.15 з центрами 0, 1, 2.5 і 5 (угорі — на осі значень F, унизу — на ℝ). Чим далі центр, тим довша й несиметричніша куля; куля радіуса 0.2 з центром 5 вже необмежена праворуч. Уся ℝ лежить у B₀(0, π/2): у цій метриці ℝ обмежена, хоча топологія та сама.",
)
def arctan(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 1, figsize=(10.5, 5.2), gridspec_kw={"height_ratios": [1.6, 1]})
    ax = axs[0]
    x = np.linspace(-12, 40, 1000)
    ax.plot(x, np.arctan(x), color=INK, lw=1.3)
    ax.axhline(np.pi / 2, color=FAINT, ls="--", lw=0.8)
    ax.axhline(-np.pi / 2, color=FAINT, ls="--", lw=0.8)
    r = 0.15
    centers = [(0, BLUE), (1, GREEN), (2.5, PURPLE), (5, RUST)]
    for a, c in centers:
        lo, hi = np.arctan(a) - r, np.arctan(a) + r
        xl, xh = np.tan(lo), np.tan(hi) if hi < np.pi / 2 else 40
        ax.axhspan(lo, hi, xmin=0, xmax=0.02, color=c, alpha=0.8)
        ax.fill_between([xl, xh], [lo, lo], [hi, hi], color=c, alpha=0.12)
        ax.plot([a], [np.arctan(a)], "o", color=c, ms=4)
        axs[1].plot([xl, xh], [a, a], color=c, lw=5, alpha=0.6, solid_capstyle="butt")
        axs[1].plot([a], [a], "|", color=INK, ms=12)
        axs[1].text(
            min(xh, 39) + 0.4,
            a,
            f"$B_0({a}, {r})$ = ]{xl:.2f}; {xh:.2f}[",
            va="center",
            fontsize=9,
            color=c,
        )
    ax.text(-11, np.pi / 2 + 0.08, "$\\pi/2$", fontsize=10, color=FAINT)
    ax.set(xlim=(-12, 40), ylim=(-1.8, 1.9), ylabel="$\\arctan x$")
    _clean(ax)
    axs[1].set(xlim=(-12, 40), ylim=(-1, 6.5), yticks=[], xlabel="$x \\in \\mathbb{R}$")
    axs[1].spines[["left"]].set_visible(False)
    _clean(axs[1])
    return fig


# ── Коші — Буняковський — Шварц ──────────────────────────────────────────────


@figure(
    f"{NODE}-cauchy-schwarz",
    node=NODE,
    caption="Нерівність Коші — Буняковського — Шварца (II, 1; 10) геометрично. Тотожність Лагранжа: ‖a‖²‖b‖² − ⟨a, b⟩² = Σ(aᵢbⱼ − aⱼbᵢ)² — квадрат площі паралелограма на a і b (у ℝ² — один доданок). Різниця нуль ⇔ паралелограм вироджений ⇔ a і b пропорційні. Звідси |⟨a, b⟩| ≤ ‖a‖‖b‖ і кут між векторами в ℝⁿ.",
)
def cauchy_schwarz(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.3))
    a, b = np.array([3.0, 1.0]), np.array([1.2, 2.2])
    ax = axs[0]
    ax.add_patch(Polygon([[0, 0], a, a + b, b], closed=True, fc=GOLD, alpha=0.25, ec=GOLD))
    for v, c, lab in ((a, BLUE, "$a$"), (b, RUST, "$b$")):
        _arrow(ax, (0, 0), tuple(v), c, lw=1.8, scale=14)
        ax.text(v[0] * 1.04, v[1] * 1.04 + 0.1, lab, color=c, fontsize=14)
    proj = a * (a @ b) / (a @ a)
    ax.plot([b[0], proj[0]], [b[1], proj[1]], color=INK, ls=":", lw=1)
    area = a[0] * b[1] - a[1] * b[0]
    ax.text(2.0, 1.9, f"площа $= |a_1 b_2 - a_2 b_1| = {area:.2f}$", fontsize=10.5)
    ax.text(0.2, -0.5, f"$\\|a\\|^2\\|b\\|^2 - \\langle a,b\\rangle^2 = {a @ a * (b @ b) - (a @ b) ** 2:.2f} = {area**2:.2f}$",
            fontsize=10.5)  # fmt: skip
    ax.set(xlim=(-0.3, 4.8), ylim=(-0.8, 3.6), aspect="equal", xticks=[], yticks=[])
    for s in ax.spines.values():
        s.set_visible(False)
    ax = axs[1]
    theta = np.linspace(0, 2 * np.pi, 400)
    ax.plot(
        theta,
        np.cos(theta) * 1.0,
        color=BLUE,
        label="$\\langle a,b\\rangle / \\|a\\|\\|b\\| = \\cos\\theta$",
    )
    ax.plot(
        theta, np.sin(theta) ** 2, color=GOLD, label="$1 - \\cos^2\\theta$ (Лагранж, нормовано)"
    )
    ax.axhline(1, color=FAINT, lw=0.6, ls="--")
    ax.axhline(-1, color=FAINT, lw=0.6, ls="--")
    ax.set(
        xlabel="кут $\\theta$ між $a$ і $b$",
        xticks=[0, np.pi, 2 * np.pi],
        xticklabels=["0", "$\\pi$", "$2\\pi$"],
    )
    ax.legend(fontsize=9, loc="lower left")
    _clean(ax)
    return fig


# ── застосування ─────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-lasso",
    node=NODE,
    caption="Чому ℓ¹-регуляризація (lasso) дає розріджені розв'язки. Еліпси — лінії рівня квадратичної втрати, кулі — обмеження ‖w‖ ≤ t. Розв'язок — перша точка дотику. Ромб ℓ¹ має кути на осях, тож дотик найчастіше в куті: одна координата дорівнює нулю. Круг ℓ² кутів не має, і обидві координати ненульові (ridge).",
)
def lasso(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.6))
    center = np.array([2.0, 0.3])
    A = np.array([[1.0, 0.3], [0.3, 1.2]])
    g = np.linspace(-1.5, 3, 400)
    X, Y = np.meshgrid(g, g)
    D = np.stack([X - center[0], Y - center[1]], axis=-1)
    Q = np.einsum("...i,ij,...j->...", D, A, D)
    for ax, p, title in (
        (axs[0], 1, "$\\ell^1$ (lasso): $w_2 = 0$"),
        (axs[1], 2, "$\\ell^2$ (ridge): обидві $\\neq 0$"),
    ):
        xs, ys = _lp_curve(p)
        ax.fill(xs, ys, color=BLUE, alpha=0.15)
        ax.plot(xs, ys, color=BLUE, lw=1.4)
        ax.contour(X, Y, Q, levels=[0.1, 0.3, 0.6, 1.0, 1.6], colors=FAINT, linewidths=0.7)
        cand = np.c_[xs, ys]
        dd = cand - center
        qv = np.einsum("ij,jk,ik->i", dd, A, dd)
        best = cand[np.argmin(qv)]
        ax.contour(X, Y, Q, levels=[qv.min()], colors=RUST, linewidths=1.4)
        ax.plot(*best, "o", color=RUST, ms=7)
        ax.plot(*center, "+", color=INK, ms=10)
        ax.text(center[0] + 0.08, center[1] + 0.08, "МНК", fontsize=9)
        ax.axhline(0, color="#dddddd", lw=0.6)
        ax.axvline(0, color="#dddddd", lw=0.6)
        ax.set(
            xlim=(-1.4, 2.6), ylim=(-1.4, 2.0), aspect="equal", xticks=[], yticks=[], title=title
        )
        for s in ax.spines.values():
            s.set_visible(False)
    return fig


@figure(
    f"{NODE}-pivot",
    node=NODE,
    caption="Пошук у метричному просторі з опорною точкою p (pivot, як у VP-деревах і LAESA). Запит: усі o з d(q, o) ≤ r. За (II, 1; 2) d(q, o) ≥ |d(q, p) − d(p, o)|, тож усе поза кільцем |d(p, o) − d(q, p)| ≤ r відкидаємо, не рахуючи d(q, o) (сірі точки). Перевіряємо лише кільце (сині), відповідь — руді. Нічого не губиться — це теорема, а не евристика.",
)
def pivot(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.4, 6.0))
    objs = rng.random((700, 2))
    q, p, r = np.array([0.62, 0.55]), np.array([0.08, 0.1]), 0.09
    cand, hits = mt.pivot_survivors(q, r, p, objs)
    ax.scatter(*objs[~cand].T, s=5, color="#cfcfcf")
    ax.scatter(*objs[cand & ~hits].T, s=8, color=BLUE)
    ax.scatter(*objs[hits].T, s=14, color=RUST)
    dqp = np.linalg.norm(q - p)
    for rr in (dqp - r, dqp + r):
        ax.add_patch(Circle(p, rr, fc="none", ec=BLUE, lw=0.9, ls="--"))
    ax.add_patch(Circle(q, r, fc="none", ec=RUST, lw=1.4))
    ax.plot(*p, "s", color=INK, ms=7)
    ax.plot(*q, "*", color=RUST, ms=12)
    ax.text(p[0] + 0.02, p[1] - 0.04, "$p$", fontsize=13)
    ax.text(q[0] + 0.02, q[1] + 0.03, "$q$", fontsize=13, color=RUST)
    ax.set(xlim=(0, 1), ylim=(0, 1), aspect="equal", xticks=[], yticks=[],
           title=f"обчислено {cand.sum()} відстаней з {len(objs)}")  # fmt: skip
    return fig


@figure(
    f"{NODE}-high-dim",
    node=NODE,
    caption="Метрики у високій розмірності. Ліворуч: (max − min)/min відстаней від випадкової точки до 500 точок куба [0, 1]ⁿ — контраст падає як 1/√n, і «найближчий сусід» втрачає сенс (Beyer et al., 1999). Праворуч: ‖x‖₂/√n для гауссових x концентрується біля 1, а ‖x‖₁/‖x‖₂ — біля √(2n/π), далеко від граничних 1 і √n із задачі 3.",
)
def high_dim(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.0))
    ns = np.unique(np.geomspace(2, 4000, 22).astype(int))
    con = [np.mean([mt.distance_contrast(int(n), 500, rng) for _ in range(5)]) for n in ns]
    ax = axs[0]
    ax.loglog(ns, con, "o-", color=BLUE, ms=4)
    ax.loglog(ns, 3.0 / np.sqrt(ns), ":", color=FAINT, label="$\\sim 1/\\sqrt{n}$")
    ax.set(xlabel="розмірність $n$", title="контраст відстаней")
    ax.legend(fontsize=9)
    _clean(ax)
    ax = axs[1]
    for n, c in zip((2, 10, 100, 1000), (GOLD, GREEN, BLUE, PURPLE), strict=True):
        x = rng.normal(size=(3000, n))
        ax.hist(np.linalg.norm(x, axis=1) / np.sqrt(n), bins=60, range=(0, 2.2), density=True, histtype="step",
                color=c, lw=1.4, label=f"n = {n}")  # fmt: skip
    ax.set(xlabel="$\\|x\\|_2 / \\sqrt{n}$", title="концентрація норми")
    ax.legend(fontsize=9)
    _clean(ax)
    return fig


@figure(
    f"{NODE}-hamming-cube",
    node=NODE,
    caption="Метрика Геммінга на {0, 1}³ — довжина найкоротшого шляху по ребрах куба. Код повторення {000, 111} має мінімальну відстань 3, тож кулі радіуса 1 навколо кодових слів (синя і руда) не перетинаються — нерівність трикутника — і покривають увесь куб. Одна помилка в біті виправляється: найближче кодове слово єдине.",
)
def hamming_cube(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.0, 5.4))
    proj = {0: np.array([1.0, 0.0]), 1: np.array([0.45, 0.55]), 2: np.array([0.0, 1.0])}
    verts = list(itertools.product((0, 1), repeat=3))

    def pos(v):
        return sum(proj[i] * v[i] for i in range(3))

    for u, v in itertools.combinations(verts, 2):
        if mt.hamming(u, v) == 1:
            ax.plot(*zip(pos(u), pos(v), strict=True), color="#cccccc", lw=1.2)
    for v in verts:
        c = BLUE if mt.hamming(v, (0, 0, 0)) <= 1 else RUST
        code = v in ((0, 0, 0), (1, 1, 1))
        ax.plot(*pos(v), "o", ms=26 if code else 20, color=c, alpha=0.9 if code else 0.35)
        ax.text(
            *pos(v),
            "".join(map(str, v)),
            ha="center",
            va="center",
            fontsize=10,
            color="white" if code else INK,
        )
    ax.set(xlim=(-0.35, 1.8), ylim=(-0.35, 1.9), aspect="equal")
    ax.axis("off")
    ax.text(0.7, -0.3, "$d(000, 111) = 3$: кулі радіуса 1 — розбиття", ha="center", fontsize=10.5)
    return fig


@figure(
    f"{NODE}-grid-metrics",
    node=NODE,
    caption="Три норми Шварца на ґратці ℤ² як «скільки ходів»: ℓ¹ — кроки лише по осях (тура по одній клітинці, манхеттенська метрика, роботи на складах), ℓ∞ — ходи короля (Чебишевська метрика, 8-зв'язність у обробці зображень), ℓ² — справжня відстань. Лінії рівня — сфери Шварца: ромби, квадрати, кола.",
)
def grid_metrics(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.8))
    g = np.arange(-6, 7)
    X, Y = np.meshgrid(g, g)
    for ax, (p, name) in zip(axs, ((1, "$\\ell^1$: тура / таксі"), (math.inf, "$\\ell^\\infty$: король"), (2, "$\\ell^2$: евклідова")), strict=True):  # fmt: skip
        if math.isinf(p):
            D = np.maximum(np.abs(X), np.abs(Y))
        elif p == 1:
            D = np.abs(X) + np.abs(Y)
        else:
            D = np.sqrt(X**2 + Y**2)
        ax.imshow(D, cmap="Blues", origin="lower", extent=(-6.5, 6.5, -6.5, 6.5))
        for i in range(len(g)):
            for j in range(len(g)):
                if abs(g[i]) <= 3 and abs(g[j]) <= 3:
                    ax.text(g[j], g[i], f"{D[i, j]:.0f}" if p != 2 else f"{D[i, j]:.1f}", ha="center", va="center",
                            fontsize=6.5, color=INK)  # fmt: skip
        ax.set(title=name, xticks=[], yticks=[])
    return fig


# ── задачі ───────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-problem-phi",
    node=NODE,
    caption="Задача 1: d(x, y) = φ(|x − y|) — метрика, якщо φ(0) = 0, φ > 0, φ неспадна і субадитивна. Угнуті φ (t/(1+t), √t, min(t, 1), ln(1+t)) — годяться: їхня хорда з нуля спадає. φ(t) = t² — опукла: φ(2) = 4 > φ(1) + φ(1) = 2 (руда пара стовпчиків). sin t — не монотонна, і навіть не додатна.",
)
def problem_phi(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.0))
    t = np.linspace(0, 4, 400)
    ax = axs[0]
    for f, lab, c in ((t / (1 + t), "$t/(1+t)$", BLUE), (np.sqrt(t), "$\\sqrt{t}$", GREEN), (np.minimum(t, 1), "$\\min(t, 1)$", PURPLE),
                      (np.log1p(t), "$\\ln(1+t)$", GOLD), (t**2, "$t^2$ — ні", RUST), (np.sin(t), "$\\sin t$ — ні", FAINT)):  # fmt: skip
        ax.plot(t, f, color=c, lw=1.5, label=lab)
    ax.set(ylim=(-0.8, 3.2), xlabel="$t = |x - y|$", title="кандидати $\\varphi$")
    ax.legend(fontsize=9, ncol=2)
    _clean(ax)
    ax = axs[1]
    names = ["$t/(1+t)$", "$\\sqrt{t}$", "$\\ln(1+t)$", "$t^2$"]
    fs = [lambda s: s / (1 + s), math.sqrt, math.log1p, lambda s: s * s]
    for i, (_n, f) in enumerate(zip(names, fs, strict=True)):
        lhs, rhs = f(2.0), 2 * f(1.0)
        c = RUST if lhs > rhs else BLUE
        ax.bar(i - 0.18, lhs, width=0.34, color=c, alpha=0.8)
        ax.bar(i + 0.18, rhs, width=0.34, color=c, alpha=0.35)
    ax.set(
        xticks=range(4),
        xticklabels=names,
        title="$\\varphi(2)$ (темне) проти $\\varphi(1) + \\varphi(1)$",
    )
    _clean(ax)
    return fig


@figure(
    f"{NODE}-problem-lp-area",
    node=NODE,
    caption="Задача 2: площа одиничної кулі ℓᵖ у ℝ² — S(p) = 4Γ(1 + 1/p)²/Γ(1 + 2/p) (лінія) і квадратура (точки). S(1/2) = 2/3, S(1) = 2, S(2) = π, S(∞) = 4. Руда зона p < 1 — «кулі» не опуклі, і нерівність трикутника порушена на e₁, e₂: ‖e₁ + e₂‖ₚ = 2^{1/p} > 2.",
)
def problem_lp_area(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.0), gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axs[0]
    ps = np.geomspace(0.25, 60, 300)
    ax.semilogx(ps, [mt.lp_ball_area(p) for p in ps], color=BLUE, lw=1.6)
    pp = [0.3, 0.5, 1, 1.5, 2, 4, 10, 40]
    ax.semilogx(pp, [mt.lp_ball_area_quad(p, 20000) for p in pp], "o", color=INK, ms=4)
    ax.axvspan(0.25, 1, color=RUST, alpha=0.1)
    for p, lab in ((0.5, "2/3"), (1, "2"), (2, "$\\pi$")):
        ax.annotate(
            lab, (p, mt.lp_ball_area(p)), xytext=(p * 1.12, mt.lp_ball_area(p) - 0.4), fontsize=10
        )
    ax.axhline(4, color=FAINT, ls="--", lw=0.8)
    ax.set(xlabel="$p$", ylabel="$S(p)$", ylim=(0, 4.4), title="площа кулі $\\|x\\|_p \\leq 1$")
    _clean(ax)
    ax = axs[1]
    for p, c in ((0.5, RUST), (1, BLUE), (2, GREEN), (6, PURPLE)):
        xs, ys = _lp_curve(p)
        ax.plot(xs, ys, color=c, lw=1.3, label=f"p = {p}")
    ax.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), aspect="equal", xticks=[], yticks=[])
    ax.legend(fontsize=8.5, loc="center", frameon=False)
    for s in ax.spines.values():
        s.set_visible(False)
    return fig


@figure(
    f"{NODE}-problem-equivalence",
    node=NODE,
    caption="Задача 3: найкращі сталі еквівалентності норм на ℝⁿ. Ліворуч (n = 2): ‖x‖∞ ≤ ‖x‖₂ ≤ ‖x‖₁, тож B₁ ⊂ B₂ ⊂ B∞; і навпаки B∞ ⊂ √2·B₂ ⊂ 2·B₁. Межі досягаються на e₁ і (1, 1). Праворуч ‖x‖₁/‖x‖₂ для 4000 гауссових x ∈ ℝⁿ: завжди в [1, √n], але зосереджено біля √(2n/π).",
)
def problem_equivalence(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    ax = axs[0]
    for p, s, c, ls in ((1, 1, BLUE, "-"), (2, 1, GREEN, "-"), (math.inf, 1, PURPLE, "-"), (2, math.sqrt(2), GREEN, "--"), (1, 2, BLUE, "--")):  # fmt: skip
        xs, ys = _lp_curve(p)
        ax.plot(s * xs, s * ys, color=c, ls=ls, lw=1.3)
    ax.plot([1, 1], [0, 1], color=FAINT, lw=0.6)
    ax.plot([1], [1], "o", color=RUST, ms=5)
    ax.plot([1], [0], "o", color=RUST, ms=5)
    ax.text(1.05, 1.05, "$(1,1)$", fontsize=10, color=RUST)
    ax.text(1.05, -0.15, "$e_1$", fontsize=10, color=RUST)
    ax.text(
        -1.95,
        1.75,
        "суцільні: $B_1 \\subset B_2 \\subset B_\\infty$\nштрих: $\\sqrt{2}B_2$, $2B_1$",
        fontsize=9.5,
    )
    ax.set(xlim=(-2.1, 2.1), ylim=(-2.1, 2.1), aspect="equal", xticks=[], yticks=[])
    for s in ax.spines.values():
        s.set_visible(False)
    ax = axs[1]
    for n, c in zip((4, 16, 64, 256), (GOLD, GREEN, BLUE, PURPLE), strict=True):
        x = rng.normal(size=(4000, n))
        r = np.abs(x).sum(axis=1) / np.linalg.norm(x, axis=1)
        ax.hist(r / np.sqrt(n), bins=60, range=(0, 1.02), density=True, histtype="step", color=c, lw=1.3,
                label=f"n = {n}")  # fmt: skip
    ax.axvline(np.sqrt(2 / np.pi), color=INK, ls=":", lw=1)
    ax.text(np.sqrt(2 / np.pi) + 0.01, ax.get_ylim()[1] * 0.9, "$\\sqrt{2/\\pi}$", fontsize=10)
    ax.set(xlabel="$\\|x\\|_1 / (\\sqrt{n}\\,\\|x\\|_2)$  (межі: $1/\\sqrt{n}$ і 1)")
    ax.legend(fontsize=9, loc="upper left")
    _clean(ax)
    return fig


@figure(
    f"{NODE}-problem-ellipsoid",
    node=NODE,
    caption="Задача 4: мінімум x² + 2y² + 3z² на площині x + y + z = 1 — еліпсоїд-рівень 6/11 дотикається площини в точці (6/11, 3/11, 2/11). У цій точці градієнт (2x, 4y, 6z) = (12/11)(1, 1, 1) перпендикулярний до площини — рівність у нерівності КБШ.",
)
def problem_ellipsoid(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(7.5, 6.2))
    ax = fig.add_subplot(projection="3d")
    lev = 6 / 11
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 60), np.linspace(0, np.pi, 30))
    ax.plot_surface(np.sqrt(lev) * np.cos(u) * np.sin(v), np.sqrt(lev / 2) * np.sin(u) * np.sin(v),
                    np.sqrt(lev / 3) * np.cos(v), color=BLUE, alpha=0.25, linewidth=0)  # fmt: skip
    s, t = np.meshgrid(np.linspace(0.0, 1.0, 20), np.linspace(0.0, 1.0, 20))
    z = 1 - s - t
    z = np.where(z >= -0.25, z, np.nan)
    ax.plot_surface(s, t, z, color=GOLD, alpha=0.18, linewidth=0)
    p = np.array([6, 3, 2]) / 11
    ax.scatter(*p, color=RUST, s=45, depthshade=False)
    ax.quiver(*p, 0.3, 0.3, 0.3, color=RUST, lw=1.6)
    ax.text(*(p + np.array([0.1, -0.05, 0.42])), "(6/11, 3/11, 2/11)", fontsize=10, color=RUST)
    ax.text(0.9, 0.9, -0.6, "$x + y + z = 1$", fontsize=10, color=GOLD)
    ax.set(
        xlabel="x",
        ylabel="y",
        zlabel="z",
        xlim=(-0.8, 1.0),
        ylim=(-0.8, 1.0),
        zlim=(-0.8, 1.0),
        xticks=[-0.5, 0, 0.5, 1],
        yticks=[-0.5, 0, 0.5, 1],
        zticks=[-0.5, 0, 0.5, 1],
    )
    ax.view_init(elev=16, azim=-58)
    ax.set_box_aspect((1, 1, 1))
    return fig


@figure(
    f"{NODE}-problem-hamming",
    node=NODE,
    caption="Задача 5: код Геммінга [7, 4]. Ліворуч — попарні відстані між 16 кодовими словами: мінімум 3 (поза діагоналлю лише 3, 4 і 7). Праворуч — кожне з 128 слів {0, 1}⁷ потрапляє рівно в одну кулю радіуса 1 навколо кодового слова: 16 · (1 + 7) = 128, межа Геммінга досягнута — код досконалий.",
)
def problem_hamming(rng: np.random.Generator) -> plt.Figure:
    code = mt.hamming_74()
    D = np.array([[mt.hamming(u, v) for v in code] for u in code])
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1, 1.25]})
    ax = axs[0]
    im = ax.imshow(D, cmap="Blues")
    for i in range(16):
        for j in range(16):
            ax.text(
                j,
                i,
                str(D[i, j]),
                ha="center",
                va="center",
                fontsize=6.5,
                color="white" if D[i, j] > 5 else INK,
            )
    ax.set(xticks=[], yticks=[], title="$d(c_i, c_j)$")
    fig.colorbar(im, ax=ax, fraction=0.046)
    ax = axs[1]
    cube = list(itertools.product((0, 1), repeat=7))
    owner = np.array([min(range(16), key=lambda k: mt.hamming(code[k], w)) for w in cube])
    dist = np.array([mt.hamming(code[o], w) for o, w in zip(owner, cube, strict=True)])
    grid = owner.reshape(8, 16)
    ax.imshow(grid, cmap="tab20", alpha=0.75)
    for k in range(128):
        i, j = divmod(k, 16)
        ax.text(
            j,
            i,
            "●" if dist[k] == 0 else "·",
            ha="center",
            va="center",
            fontsize=9 if dist[k] == 0 else 12,
            color=INK,
        )
    ax.set(xticks=[], yticks=[], title="128 слів: колір — найближче кодове слово (● — саме воно)")
    return fig
