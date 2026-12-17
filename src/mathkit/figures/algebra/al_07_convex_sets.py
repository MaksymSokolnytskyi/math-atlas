"""Вінберг, гл. 7 §3 — опуклі множини: опукла оболонка й Каратеодорі, внутрішні точки (рис. 4),
опорні гіперплощини (рис. 6–8), відокремлення й перетин півплощин (теорема 2, рис. 9), крайні
точки й контрприклади до теореми 3, H- і V-подання та полярний многогранник (теорема 4), обертова
webp — переріз куба Σxᵢ = 3/2 (задача 2), область Штейніца, проєкції многогранника Гейла з ℝ⁴,
лінійне програмування і симплекс-метод (теорема 6, рис. 10, обертова webp), транспортна задача."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon
from matplotlib.ticker import MaxNLocator
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from scipy.spatial import ConvexHull

from mathkit.core import convex as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.07.03"
GREY = "#bbbbbb"


def _clean(ax):
    ax.set_aspect("equal")
    ax.set_axis_off()


def _hull_patch(ax, pts, fc=BLUE, alpha=0.18, ec=BLUE, lw=1.6):
    h = ConvexHull(pts)
    ax.add_patch(Polygon(pts[h.vertices], closed=True, fc=fc, alpha=alpha, ec="none"))
    ax.add_patch(Polygon(pts[h.vertices], closed=True, fill=False, ec=ec, lw=lw))


def _blob(n: int = 400) -> np.ndarray:
    """Гладке опукле тіло (як на рис. 6): еліпс, трохи деформований опуклою функцією."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    r = 1 + 0.12 * np.cos(t) + 0.05 * np.sin(2 * t)
    return np.column_stack([1.3 * r * np.cos(t), r * np.sin(t)])


@figure(
    f"{NODE}-hull",
    node=NODE,
    caption="Опукла оболонка (пропозиції 1–2) і теорема Каратеодорі (вправа 1). Ліворуч: 25 випадкових точок, conv M — найменший опуклий многокутник, що їх містить; його вершини (крайні точки) — лише частина M. Посередині: точка x ∈ conv M — опукла комбінація всіх 25 точок, але Каратеодорі дає трикутник з вершинами в M, що містить x (ваги — підписи). Праворуч: симплекси розмірностей 0–3 — оболонки афінно незалежних систем; внутрішні точки — ті, чиї барицентричні координати всі додатні.",
)
def hull(rng: np.random.Generator) -> plt.Figure:
    rng = np.random.default_rng(3)
    pts = rng.normal(size=(25, 2))
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 5.0))
    for ax in axes[:2]:
        _hull_patch(ax, pts)
        ax.plot(*pts.T, "o", color=INK, ms=4)
        ax.plot(*C.hull_vertices(pts).T, "o", color=RUST, ms=7, mfc="none", mew=1.6)
    axes[0].set_title("conv M and its extreme points", fontsize=12)
    x = np.array([0.35, -0.25])
    idx, w = C.caratheodory(pts, x)
    tri = pts[idx]
    axes[1].add_patch(Polygon(tri, closed=True, fc=GOLD, alpha=0.35, ec=GOLD, lw=2))
    axes[1].plot(*x, "*", color=GREEN, ms=16)
    for p, wi in zip(tri, w, strict=True):
        axes[1].plot([x[0], p[0]], [x[1], p[1]], color=GREEN, lw=0.9, ls="--")
        axes[1].text(p[0] + 0.08, p[1] + 0.08, f"{wi:.2f}", fontsize=11, color=GOLD)
    axes[1].set_title(r"Carath$\'e$odory: $x$ from $n+1=3$ points", fontsize=12)
    ax = axes[2]
    simp = [
        np.array([[0.0, 0.0]]),
        np.array([[1.4, 0.0], [2.4, 0.6]]),
        np.array([[0.0, -2.0], [1.2, -2.0], [0.4, -1.0]]),
    ]
    ax.plot(*simp[0][0], "o", color=INK, ms=8)
    ax.plot(*simp[1].T, "-o", color=INK, ms=6, lw=2)
    ax.add_patch(Polygon(simp[2], closed=True, fc=BLUE, alpha=0.3, ec=BLUE, lw=2))
    tet = np.array([[2.0, -2.2], [3.2, -2.0], [2.5, -1.0], [2.8, -1.6]])
    for i, j in itertools.combinations(range(4), 2):
        ls = ":" if {i, j} == {0, 1} else "-"
        ax.plot(*tet[[i, j]].T, color=RUST, lw=1.6, ls=ls)
    for k, (xy, lab) in enumerate(
        (((0.0, 0.35), "0"), ((1.8, 0.65), "1"), ((0.5, -0.75), "2"), ((2.5, -0.75), "3"))
    ):
        ax.text(*xy, f"dim {lab}", fontsize=11, ha="center", color=(INK, INK, BLUE, RUST)[k])
    ax.set(xlim=(-0.6, 3.6), ylim=(-2.6, 1.1))
    ax.set_title("simplices", fontsize=12)
    for a in axes:
        _clean(a)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-interior",
    node=NODE,
    caption="Пропозиція 4 (рис. 4 Вінберга): p — внутрішня точка опуклого тіла M з кулею B(p, ρ) ⊂ M, q ∈ M — будь-яка. Гомотетія з центром q і коефіцієнтом λ переводить B(p, ρ) у кулю B(r, λρ) навколо r = λp + (1 − λ)q; кожна точка r′ цієї кулі — r′ = λp′ + (1 − λ)q з p′ ∈ B(p, ρ) ⊂ M, тож r′ ∈ M. Отже, весь півінтервал [p, q) — внутрішні точки; конус з вершиною q, обгорнутий навколо B(p, ρ), лежить у M. Сірим — тіло M.",
)
def interior(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10.0, 5.4))
    body = _blob()
    ax.add_patch(Polygon(body, closed=True, fc=GREY, alpha=0.25, ec=GREY, lw=1.5))
    p = np.array([-0.45, 0.0])
    q = np.array([1.38, -0.12])
    rho = 0.42
    ax.add_patch(Circle(p, rho, fill=False, ec=BLUE, lw=2))
    for lam, a in ((0.7, 0.9), (0.45, 0.8), (0.22, 0.7)):
        r = lam * p + (1 - lam) * q
        ax.add_patch(Circle(r, lam * rho, fill=False, ec=RUST, lw=1.4, alpha=a))
        ax.plot(*r, "o", color=RUST, ms=4)
    # дотичні з q до B(p, ρ)
    d = p - q
    dist = np.linalg.norm(d)
    ang = np.arcsin(rho / dist)
    for s in (-1, 1):
        rot = np.array([[np.cos(s * ang), -np.sin(s * ang)], [np.sin(s * ang), np.cos(s * ang)]])
        u = rot @ d / dist
        ax.plot(*np.array([q, q + u * np.sqrt(dist**2 - rho**2)]).T, color=INK, lw=0.8, ls="--")
    ax.plot(*np.array([p, q]).T, color=INK, lw=1.2)
    ax.plot(*p, "o", color=BLUE, ms=7)
    ax.plot(*q, "o", color=INK, ms=7)
    ax.text(p[0] - 0.12, p[1] + 0.06, "$p$", fontsize=14)
    ax.text(q[0] + 0.05, q[1] + 0.05, "$q$", fontsize=14)
    lam = 0.45
    r = lam * p + (1 - lam) * q
    pp = p + rho * np.array([0.2, 0.98])
    rr = lam * pp + (1 - lam) * q
    ax.plot(*np.array([pp, q]).T, color=GREEN, lw=1.0)
    ax.plot(*pp, "o", color=GREEN, ms=5)
    ax.plot(*rr, "o", color=GREEN, ms=5)
    ax.text(pp[0] - 0.05, pp[1] + 0.07, "$p'$", fontsize=13, color=GREEN)
    ax.text(rr[0] - 0.02, rr[1] + 0.07, "$r'$", fontsize=13, color=GREEN)
    ax.text(r[0] - 0.02, r[1] - 0.12, "$r$", fontsize=13, color=RUST)
    ax.text(-1.25, 0.85, "$M$", fontsize=15, color="#777777")
    ax.set(xlim=(-1.7, 1.8), ylim=(-1.15, 1.15))
    _clean(ax)
    return fig


@figure(
    f"{NODE}-support",
    node=NODE,
    caption="Опорні гіперплощини (теорема 1, зауваження 2, рис. 6–8). Ліворуч: через граничну точку гладкого тіла проходить єдина опорна пряма — дотична. Посередині: у кутовій точці їх нескінченно багато — віяло між двома односторонніми дотичними (нормалі заповнюють нормальний конус). Праворуч: опорна пряма може містити цілу сторону тіла — тоді M ∩ H — відрізок (грань), а не точка. У кожному випадку M лежить в одному замкненому півпросторі H⁺ і H ∩ M° = ∅ (пропозиція 5).",
)
def support(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 5.0))
    body = _blob()
    ax = axes[0]
    ax.add_patch(Polygon(body, closed=True, fc=BLUE, alpha=0.18, ec="none"))
    ax.add_patch(Polygon(body, closed=True, fill=False, ec=BLUE, lw=1.6))
    k = 60
    p = body[k]
    tang = body[k + 1] - body[k - 1]
    tang /= np.linalg.norm(tang)
    ax.plot(*np.array([p - 1.3 * tang, p + 1.3 * tang]).T, color=RUST, lw=2)
    ax.plot(*p, "o", color=RUST, ms=7)
    ax.set_title("one tangent", fontsize=12)
    ax = axes[1]
    # краплина з кутом (рис. 7): опукла оболонка круга і точки
    t = np.linspace(0, 2 * np.pi, 300)
    pts = np.vstack([np.column_stack([np.cos(t), np.sin(t)]), [[2.2, -0.9]]])
    _hull_patch(ax, pts)
    corner = np.array([2.2, -0.9])
    ang = np.linspace(-0.25, 1.05, 7)
    base = np.arctan2(-0.9, 2.2) + np.pi / 2
    for a in ang:
        u = np.array([np.cos(base + a), np.sin(base + a)])
        nrm = np.array([-u[1], u[0]])
        if np.all(pts @ nrm <= corner @ nrm + 1e-9) or np.all(pts @ nrm >= corner @ nrm - 1e-9):
            ax.plot(*np.array([corner - 1.6 * u, corner + 1.6 * u]).T, color=RUST, lw=1.1)
    ax.plot(*corner, "o", color=RUST, ms=7)
    ax.set_title("a fan of supporting lines", fontsize=12)
    ax = axes[2]
    sq = np.vstack(
        [
            np.column_stack([np.cos(t[:150]) * 1.1, 0.2 + np.abs(np.sin(t[:150])) * 1.2]),
            [[-1.1, -0.6], [1.1, -0.6]],
        ]
    )
    _hull_patch(ax, sq)
    ax.plot([-1.8, 1.8], [-0.6, -0.6], color=RUST, lw=2)
    ax.plot([-1.1, 1.1], [-0.6, -0.6], color=GREEN, lw=4)
    ax.set_title(r"$H\cap M$ is a segment", fontsize=12)
    for ax in axes:
        ax.set(xlim=(-2.0, 3.2), ylim=(-1.9, 1.9))
        _clean(ax)
    axes[2].set(xlim=(-2.0, 2.0))
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-separation",
    node=NODE,
    caption="Теорема 2: замкнене опукле M — перетин своїх опорних півпросторів. Ліворуч (рис. 9): точку q ∉ M відокремлює опорна пряма через найближчу точку r ∈ M (нормаль q − r); f ≤ 0 на M, f(q) > 0. Праворуч: перетин 6, 12 і 48 опорних півплощин до гладкого тіла — описані многокутники, що прямують до M. Скінченного числа півплощин не досить: тіло — не многогранник (означення 5).",
)
def separation(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 5.6))
    body = _blob()
    a1.add_patch(Polygon(body, closed=True, fc=BLUE, alpha=0.18, ec="none"))
    a1.add_patch(Polygon(body, closed=True, fill=False, ec=BLUE, lw=1.6))
    for q in (np.array([2.3, 1.4]), np.array([-1.6, -1.5])):
        r = C.nearest_point(body, q)
        n = q - r
        u = np.array([-n[1], n[0]]) / np.linalg.norm(n)
        a1.plot(*np.array([r - 1.7 * u, r + 1.7 * u]).T, color=RUST, lw=1.8)
        a1.plot(*np.array([q, r]).T, color=INK, lw=1, ls="--")
        a1.plot(*q, "o", color=INK, ms=7)
        a1.plot(*r, "o", color=RUST, ms=6)
        a1.text(q[0] + 0.08, q[1], "$q$", fontsize=14)
        a1.text(r[0] - 0.25, r[1] - 0.05, "$r$", fontsize=14, color=RUST)
    a1.text(-0.3, 0.0, "$M$", fontsize=16, color=BLUE)
    a1.set(xlim=(-2.6, 3.0), ylim=(-2.2, 2.2))
    _clean(a1)
    a2.add_patch(Polygon(body, closed=True, fc=BLUE, alpha=0.25, ec=BLUE, lw=1.6))
    for m, col in ((6, GOLD), (12, GREEN), (48, RUST)):
        idx = np.linspace(0, len(body), m, endpoint=False).astype(int)
        a_rows, b_rows = [], []
        for k in idx:
            tang = body[(k + 1) % len(body)] - body[k - 1]
            nrm = np.array([tang[1], -tang[0]])
            nrm /= np.linalg.norm(nrm)
            a_rows.append(nrm)
            b_rows.append(np.max(body @ nrm))
        v = C.vertices_from_h(np.array(a_rows), np.array(b_rows))
        h = ConvexHull(v)
        a2.add_patch(Polygon(v[h.vertices], closed=True, fill=False, ec=col, lw=1.4, label=f"{m}"))
    a2.legend(frameon=False, title="half-planes", fontsize=11)
    a2.set(xlim=(-2.2, 2.2), ylim=(-1.9, 1.9))
    _clean(a2)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-extreme",
    node=NODE,
    caption="Крайні точки (означення 6, теорема 3). Многокутник: крайні — вершини (пропозиція 6). Круг: крайні — усі точки кола, і круг — оболонка кола (теорема 3 без многогранності). Контрприклади на умови теореми 3: замкнена півсмуга y ≥ 0, |x| ≤ 1 (необмежена) має лише дві крайні точки (±1, 0), а їх оболонка — відрізок; відкритий круг (обмежений, але не замкнений) не має жодної крайньої точки.",
)
def extreme(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 4, figsize=(16.0, 4.4))
    poly = np.array([[0, 0], [2, -0.3], [2.6, 1.0], [1.4, 2.0], [-0.2, 1.4]], float)
    axes[0].add_patch(Polygon(poly, closed=True, fc=BLUE, alpha=0.2, ec="none"))
    axes[0].add_patch(Polygon(poly, closed=True, fill=False, ec=BLUE, lw=1.6))
    axes[0].plot(*poly.T, "o", color=RUST, ms=8)
    axes[0].set_title("polygon: vertices", fontsize=12)
    t = np.linspace(0, 2 * np.pi, 300)
    axes[1].add_patch(Circle((0, 0), 1, fc=BLUE, alpha=0.2, ec=RUST, lw=3))
    axes[1].set_title("disc: the whole circle", fontsize=12)
    ax = axes[2]
    ax.add_patch(Polygon([[-1, 0], [1, 0], [1, 2.4], [-1, 2.4]], fc=BLUE, alpha=0.2, ec="none"))
    ax.plot([-1, -1], [0, 2.4], color=BLUE, lw=1.6)
    ax.plot([1, 1], [0, 2.4], color=BLUE, lw=1.6)
    ax.plot([-1, 1], [0, 0], color=GOLD, lw=3)
    ax.plot([-1, 1], [0, 0], "o", color=RUST, ms=8)
    ax.text(0, 2.5, r"$\vdots$", ha="center", fontsize=14)
    ax.set_title("unbounded: conv E(M) = [-1, 1]", fontsize=12)
    ax = axes[3]
    ax.add_patch(Circle((0, 0), 1, fc=BLUE, alpha=0.2, ec=BLUE, lw=1.6, ls="--"))
    ax.plot(*(0.999 * np.array([np.cos(t), np.sin(t)])), color="none")
    ax.set_title("open disc: E(M) = Ø", fontsize=12)
    for ax, lim in zip(
        axes,
        (
            (-0.6, 3.1, -0.7, 2.4),
            (-1.3, 1.3, -1.3, 1.3),
            (-1.6, 1.6, -0.4, 2.8),
            (-1.3, 1.3, -1.3, 1.3),
        ),
        strict=True,
    ):
        ax.set(xlim=lim[:2], ylim=lim[2:])
        _clean(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-minkowski-weyl",
    node=NODE,
    caption="Теорема 4 (Мінковський — Вейль) у ℝ². Ліворуч: V-подання — оболонка 9 точок (вершини червоні). Посередині: H-подання того самого многокутника — перетин 5 півплощин (штрихи — їх межі, стрілки — напрям «≤»). Праворуч: доведення п. 2 — полярний многогранник M* = {f : f(pᵢ) ≥ 0, Σf(pᵢ) = 1} у площині коефіцієнтів c афінно-лінійних f(x) = c·x + c₀ (c₀ виражено через c). Кожна точка pᵢ дає півплощину в M* (сірі прямі), а вершини M* (червоні) — це рівно ті нерівності, що задають M: прямій і полярній задачам відповідають ті самі числа.",
)
def minkowski_weyl(rng: np.random.Generator) -> plt.Figure:
    rng = np.random.default_rng(11)
    pts = rng.normal(size=(9, 2))
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 5.0))
    _hull_patch(axes[0], pts)
    axes[0].plot(*pts.T, "o", color=INK, ms=4)
    axes[0].plot(*C.hull_vertices(pts).T, "o", color=RUST, ms=8)
    axes[0].set_title("V: conv of points", fontsize=12)
    a, b = C.h_from_vertices_dual(pts)
    ax = axes[1]
    _hull_patch(ax, pts, alpha=0.25)
    lim = 3.0
    xs = np.linspace(-lim, lim, 2)
    for row, bi in zip(a, b, strict=True):
        if abs(row[1]) > 1e-9:
            ax.plot(xs, (bi - row[0] * xs) / row[1], color=GREY, lw=1, ls="--")
        else:
            ax.axvline(bi / row[0], color=GREY, lw=1, ls="--")
        foot = row * bi / (row @ row)
        ax.annotate(
            "",
            xy=foot - 0.4 * row / np.linalg.norm(row),
            xytext=foot,
            arrowprops={"arrowstyle": "-|>", "color": GREEN, "lw": 1.4},
        )
    ax.set_title(r"H: $\bigcap\{a_i\cdot x\leq b_i\}$", fontsize=12)
    for ax in axes[:2]:
        ax.set(xlim=(-lim, lim), ylim=(-lim, lim))
        _clean(ax)
    ax = axes[2]
    k = len(pts)
    centre = pts.mean(axis=0)
    ad, bd = -(pts - centre), np.full(k, 1.0 / k)
    vd = C.vertices_from_h(ad, bd)
    h = ConvexHull(vd)
    ax.add_patch(Polygon(vd[h.vertices], closed=True, fc=PURPLE, alpha=0.2, ec=PURPLE, lw=1.6))
    span = np.abs(vd).max() * 1.6
    xs = np.linspace(-span, span, 2)
    for row, bi in zip(ad, bd, strict=True):
        if abs(row[1]) > 1e-9:
            ax.plot(xs, (bi - row[0] * xs) / row[1], color=GREY, lw=0.8)
    ax.plot(*vd.T, "o", color=RUST, ms=8)
    ax.set(xlim=(-span, span), ylim=(-span, span))
    ax.set_title(r"$M^*$ in the plane of $c$", fontsize=12)
    _clean(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-cube-section",
    node=NODE,
    caption="Задача 2 і приклад 3: переріз куба 0 ≤ xᵢ ≤ 1 гіперплощиною x₁ + x₂ + x₃ = 3/2 — правильний шестикутник. Його вершини — середини шести ребер куба, а сторони лежать у шести гранях: це й є грані перерізу M ∩ H (теорема 5 — грані задаються заміною частини нерівностей рівностями). У ℝ⁴ та сама конструкція (Σxᵢ = 2) дає октаедр з 6 вершинами (точки з двома одиницями), 12 ребрами й 8 гранями.",
    kind="webp",
    fps=12,
)
def cube_section(rng: np.random.Generator) -> FuncAnimation:
    verts = np.array(list(itertools.product((0, 1), repeat=3)), dtype=float)
    edges = [
        (i, j)
        for i, j in itertools.combinations(range(8), 2)
        if np.abs(verts[i] - verts[j]).sum() == 1
    ]
    mids = np.array(
        [(verts[i] + verts[j]) / 2 for i, j in edges if verts[i].sum() + verts[j].sum() == 3]
    )
    centre = np.full(3, 0.5)
    e1 = np.array([1, -1, 0]) / np.sqrt(2)
    e2 = np.array([1, 1, -2]) / np.sqrt(6)
    order = np.argsort(np.arctan2((mids - centre) @ e2, (mids - centre) @ e1))
    hexa = mids[order]
    fig = plt.figure(figsize=(6.4, 6.2))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 1)

    def update(fr):
        ax.clear()
        for i, j in edges:
            ax.plot(*verts[[i, j]].T, color=BLUE, lw=1.6)
        ax.add_collection3d(
            Poly3DCollection([hexa], facecolor=RUST, alpha=0.45, edgecolor=RUST, lw=2)
        )
        ax.scatter(*hexa.T, color=RUST, s=30)
        ax.set(xlim=(0, 1), ylim=(0, 1), zlim=(0, 1))
        ax.set_box_aspect((1, 1, 1), zoom=1.05)
        ax.set_axis_off()
        ax.view_init(elev=22, azim=-60 + 6 * fr)
        ax.set_title(r"$x_1+x_2+x_3=3/2$", fontsize=13)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-steinitz",
    node=NODE,
    caption="Теорема Штейніца: пари (a₀, a₂) = (вершини, грані) тривимірних многогранників — це рівно цілі точки клина 4 ≤ a₀ ≤ 2a₂ − 4, 4 ≤ a₂ ≤ 2a₀ − 4 (тоді a₁ = a₀ + a₂ − 2 за Ейлером). Точки — f-вектори опуклих оболонок 5–40 випадкових точок у ℝ³ і правильних многогранників; нижня межа a₂ = 2a₀ − 4 — симпліційні многогранники (усі грані трикутні, як в оболонки точок загального положення), верхня a₀ = 2a₂ − 4 — прості (з кожної вершини три ребра: куб, додекаедр).",
)
def steinitz(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.0, 6.4))
    n = np.arange(4, 26)
    ax.fill_between(n, (n + 4) / 2, 2 * n - 4, color=BLUE, alpha=0.12)
    ax.plot(n, 2 * n - 4, color=BLUE, lw=1.5, label="simplicial: $a_2=2a_0-4$")
    ax.plot(n, (n + 4) / 2, color=GREEN, lw=1.5, label="simple: $a_0=2a_2-4$")
    for i in range(4, 26):
        for j in range(4, 26):
            if C.steinitz_ok(i, i + j - 2, j):
                ax.plot(i, j, ".", color=GREY, ms=4)
    rng = np.random.default_rng(5)
    seen = set()
    for k in range(5, 41, 3):
        for _ in range(3):
            seen.add(C.f_vector_3d(rng.normal(size=(k, 3))))
    for f in seen:
        if f[0] <= 25 and f[2] <= 25:
            ax.plot(f[0], f[2], "o", color=RUST, ms=6)
    named = {"tetra": (4, 4), "cube": (8, 6), "octa": (6, 8), "dodeca": (20, 12), "icosa": (12, 20)}
    for name, (f0, f2) in named.items():
        ax.plot(f0, f2, "s", color=GOLD, ms=8)
        ax.text(f0 + 0.3, f2 + 0.3, name, fontsize=10, color=GOLD)
    ax.set(xlabel="$a_0$ (vertices)", ylabel="$a_2$ (facets)", xlim=(3, 25.5), ylim=(3, 25.5))
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_aspect("equal")
    ax.legend(frameon=False, loc="upper left", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-gale",
    node=NODE,
    caption="Многогранник Гейла M = conv{(tᵢ, tᵢ², tᵢ³, tᵢ⁴)} ⊂ ℝ⁴ (7 точок моментної кривої): кожні дві вершини суміжні — граф ребер повний, K₇ (ліворуч, 21 ребро). Чотиривимірний многогранник показано проєкціями на координатні площини (посередині — (x₁, x₂), праворуч — (x₃, x₄) після центрування): у проєкціях частина ребер «ховається» всередину, хоча в ℝ⁴ кожен відрізок pᵢpⱼ — ребро (LP-перевірка в тестах). У ℝ³ так буває лише в тетраедра.",
)
def gale(rng: np.random.Generator) -> plt.Figure:
    ts = np.array([-1.5, -1.0, -0.4, 0.1, 0.6, 1.1, 1.6])
    p = C.moment_curve(ts, 4)
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 5.0))
    ang = np.linspace(0, 2 * np.pi, len(ts), endpoint=False) + np.pi / 2
    ring = np.column_stack([np.cos(ang), np.sin(ang)])
    for i, j in itertools.combinations(range(len(ts)), 2):
        col = RUST if C.is_edge(p, i, j) else GREY
        axes[0].plot(*ring[[i, j]].T, color=col, lw=1.2)
    axes[0].plot(*ring.T, "o", color=INK, ms=8)
    axes[0].set_title("edge graph = $K_7$", fontsize=12)
    _clean(axes[0])
    pc = (p - p.mean(axis=0)) / p.std(axis=0)
    for ax, (u, v) in zip(axes[1:], ((0, 1), (2, 3)), strict=True):
        q = pc[:, [u, v]]
        h = ConvexHull(q)
        ax.add_patch(Polygon(q[h.vertices], closed=True, fc=BLUE, alpha=0.12, ec="none"))
        for i, j in itertools.combinations(range(len(ts)), 2):
            ax.plot(*q[[i, j]].T, color=RUST, lw=0.9, alpha=0.8)
        ax.plot(*q.T, "o", color=INK, ms=6)
        ax.set_title(f"projection to $(x_{u + 1}, x_{v + 1})$", fontsize=12)
        _clean(ax)
    fig.tight_layout()
    return fig


def _lp_polytope() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(21)
    d = rng.normal(size=(16, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    pts = d * rng.uniform(0.85, 1.15, size=(16, 1)) * np.array([1.3, 1.0, 0.9])
    a, b = C.h_rep_from_hull(pts)
    return pts, a, b


@figure(
    f"{NODE}-simplex-method",
    node=NODE,
    caption="Теорема 6 і симплекс-метод (рис. 10). Многогранник у ℝ³, функція f(x) = c·x (c — синя стрілка). З вершини P₀ рухаємося по ребрах у сусідню вершину з найбільшим f, поки f зростає (іржава ламана); остання вершина — максимум f на M (зелена), і площина f = max — опорна. Теорема 6 гарантує, що максимум досягається у вершині: кожна точка — опукла комбінація вершин, а f(Σλᵢpᵢ) = Σλᵢf(pᵢ) ≤ max f(pᵢ).",
    kind="webp",
    fps=12,
)
def simplex_method(rng: np.random.Generator) -> FuncAnimation:
    pts, a, b = _lp_polytope()
    c = np.array([0.08, 0.05, 1.0])
    h = ConvexHull(pts)
    v = C.vertices_from_h(a, b)
    start = v[np.argmin(v @ c)]
    path = np.array(C.simplex_walk(a, b, c, start))
    best = path[-1]
    fig = plt.figure(figsize=(6.6, 6.4))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 1)
    edges = set()
    for s in h.simplices:
        for i, j in itertools.combinations(s, 2):
            edges.add((min(i, j), max(i, j)))
    # прибрати діагоналі всередині плоских граней
    eqs = h.equations
    real = []
    for i, j in edges:
        on = np.flatnonzero(
            (np.abs(eqs[:, :3] @ pts[i] + eqs[:, 3]) < 1e-9)
            & (np.abs(eqs[:, :3] @ pts[j] + eqs[:, 3]) < 1e-9)
        )
        normals = np.unique(np.round(eqs[on], 7), axis=0)
        if len(normals) >= 2:
            real.append((i, j))
    level = best @ c
    e1 = np.cross(c, [0, 1, 0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(c, e1)
    e2 /= np.linalg.norm(e2)
    plane = [best + 0.9 * (s1 * e1 + s2 * e2) for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    del level

    def update(fr):
        ax.clear()
        ax.add_collection3d(
            Poly3DCollection(pts[h.simplices], facecolor=BLUE, alpha=0.08, edgecolor="none")
        )
        for i, j in real:
            ax.plot(*pts[[i, j]].T, color=BLUE, lw=0.9)
        ax.plot(*path.T, color=RUST, lw=3, marker="o", ms=5)
        ax.scatter(*start, color=INK, s=50)
        ax.scatter(*best, color=GREEN, s=80)
        ax.add_collection3d(Poly3DCollection([plane], facecolor=GREEN, alpha=0.18, edgecolor=GREEN))
        ax.quiver(*(start - 0.1), *(0.8 * c / np.linalg.norm(c)), color=BLUE, lw=2)
        ax.text(*(start - 0.25), "$P_0$", fontsize=13)
        ax.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), zlim=(-1.4, 1.4))
        ax.set_box_aspect((1, 1, 1), zoom=1.1)
        ax.set_axis_off()
        ax.view_init(elev=6, azim=-50 + 6 * fr)
        ax.set_title(r"simplex method: $f=c\cdot x\to\max$", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-lp-production",
    node=NODE,
    caption="Приклад 4 (максимальний прибуток): два ресурси, x₁ + 2x₂ ≤ 8 і 3x₁ + x₂ ≤ 9, x ≥ 0; прибуток f = 3x₁ + 2x₂. Допустима множина — чотирикутник; лінії рівня f — паралельні прямі, і максимум 12 досягається у вершині (2, 3), де обидва ресурси використано повністю. Симплекс-метод іде (0, 0) → (3, 0) → (2, 3) уздовж ребер (іржаві стрілки). Праворуч — транспортна задача (приклад 5): 2 постачальники (20, 30), 3 споживачі (10, 25, 15); товщина ліній — оптимальні перевезення xᵢⱼ, підписи — вартості cᵢⱼ; мінімальна вартість 465. Оптимальний план використовує лише m + n − 1 = 4 маршрути — це вершина многогранника планів.",
)
def lp_production(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(14.0, 5.6))
    a = np.array([[1, 2], [3, 1], [-1, 0], [0, -1]], float)
    b = np.array([8, 9, 0, 0], float)
    c = np.array([3.0, 2.0])
    v = C.vertices_from_h(a, b)
    h = ConvexHull(v)
    a1.add_patch(Polygon(v[h.vertices], closed=True, fc=BLUE, alpha=0.2, ec=BLUE, lw=1.8))
    gx, gy = np.meshgrid(np.linspace(0, 5, 200), np.linspace(0, 5, 200))
    cs = a1.contour(gx, gy, 3 * gx + 2 * gy, levels=[3, 6, 9, 12, 15], colors=GREY, linewidths=0.9)
    a1.clabel(cs, fontsize=9)
    path = C.simplex_walk(a, b, c, [0, 0])
    for p, q in itertools.pairwise(path):
        a1.annotate("", xy=q, xytext=p, arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2})
    a1.plot(*path[-1], "o", color=GREEN, ms=10)
    a1.text(path[-1][0] + 0.1, path[-1][1] + 0.1, "max f = 12 at (2, 3)", fontsize=11, color=GREEN)
    a1.set(xlim=(-0.2, 5), ylim=(-0.2, 5), xlabel="$x_1$", ylabel="$x_2$")
    a1.set_aspect("equal")
    a1.spines[["top", "right"]].set_visible(False)
    sa, db = [20, 30], [10, 25, 15]
    cost = np.array([[8, 6, 10], [9, 12, 13]], float)
    val, x = C.transport_plan(sa, db, cost)
    left = np.array([[0.0, 1.5], [0.0, -0.5]])
    right = np.array([[3.0, 2.0], [3.0, 0.5], [3.0, -1.0]])
    for i, j in itertools.product(range(2), range(3)):
        lw = 0.6 + 0.35 * x[i, j]
        col = RUST if x[i, j] > 1e-9 else GREY
        a2.plot(*np.array([left[i], right[j]]).T, color=col, lw=lw, alpha=0.85)
        mid = 0.82 * left[i] + 0.18 * right[j]
        a2.text(*mid, f"{cost[i, j]:.0f}", fontsize=10, color=INK, ha="center", va="bottom")
        if x[i, j] > 1e-9:
            m2 = 0.18 * left[i] + 0.82 * right[j]
            a2.text(*m2, f"{x[i, j]:.0f}", fontsize=11, color=RUST, ha="center", va="top")
    for i, s in enumerate(sa):
        a2.plot(*left[i], "s", color=BLUE, ms=14)
        a2.text(
            left[i][0] - 0.3, left[i][1], f"$A_{i + 1}$: {s}", fontsize=12, ha="right", va="center"
        )
    for j, d in enumerate(db):
        a2.plot(*right[j], "o", color=GREEN, ms=14)
        a2.text(right[j][0] + 0.3, right[j][1], f"$B_{j + 1}$: {d}", fontsize=12, va="center")
    a2.set_title(
        f"transport: costs $c_{{ij}}$ (black), flows $x_{{ij}}$ (rust); min = {val:.0f}",
        fontsize=12,
    )
    a2.set(xlim=(-1.8, 4.4), ylim=(-1.6, 2.6))
    _clean(a2)
    fig.tight_layout()
    return fig
