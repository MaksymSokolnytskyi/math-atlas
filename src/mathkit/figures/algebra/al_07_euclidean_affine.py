"""Вінберг, гл. 7 §4 — евклідові афінні простори: перпендикуляр до площини й спільний перпендикуляр
мимобіжних прямих (задача 1, обертова webp), композиція двох відбиттів (рис. 11–12), розклад руху
на відбиття (задача 2), вісь руху й гвинтовий рух (теорема 1, задача 3, обертова webp),
класифікація рухів площини, композиція поворотів і пропозиція 1 (рис. 13, задача 4), платонові
тіла з порядками груп симетрій (обертова webp), прапори й правильність (означення 3), елементи
групи куба (задача 5, обертова webp), площина Мінковського й O₁,₁ (задачі 6–7)."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import motions as M
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.07.04"
GREY = "#bbbbbb"

# асиметричний «прапорець» — щоб було видно орієнтацію
FLAG = np.array(
    [
        [0, 0],
        [0, 1.0],
        [0.55, 1.0],
        [0.55, 0.8],
        [0.2, 0.8],
        [0.2, 0.6],
        [0.45, 0.6],
        [0.45, 0.4],
        [0.2, 0.4],
        [0.2, 0],
    ]
)


def _clean(ax):
    ax.set_aspect("equal")
    ax.set_axis_off()


def _flag(ax, pts, color, alpha=0.35, lw=1.6, ls="-"):
    ax.add_patch(Polygon(pts, closed=True, fc=color, alpha=alpha, ec="none"))
    ax.add_patch(Polygon(pts, closed=True, fill=False, ec=color, lw=lw, ls=ls))


def _line(ax, p, d, span=10.0, **kw):
    p, d = np.asarray(p, float), np.asarray(d, float)
    d = d / np.linalg.norm(d)
    seg = np.array([p - span * d, p + span * d])
    ax.plot(seg[:, 0], seg[:, 1], **kw)


def _mirror_line(e, c):
    """Пряма (e, x) = c у вигляді (точка, напрям)."""
    e = np.asarray(e, float)
    return c * e, np.array([-e[1], e[0]])


# ── задача 1: відстані ────────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-distance",
    node=NODE,
    caption="Відстань від точки до площини і між площинами (с. 302, задача 1). Ліворуч: точка p, площина P = p₀ + U і розклад p₀p = y + z, y ∈ U, z ∈ U^⊥; основа перпендикуляра q = p₀ + y, ρ(p, P) = |z|. Праворуч: мимобіжні прямі P₁ = p₁ + U₁ і P₂ = p₂ + U₂; відстань — довжина ортогональної складової p₁p₂ щодо U₁ + U₂, тобто довжина спільного перпендикуляра (рудий відрізок).",
    kind="webp",
    fps=12,
)
def distance(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(11.5, 5.4))
    a1 = fig.add_subplot(1, 2, 1, projection="3d", computed_zorder=False)
    a2 = fig.add_subplot(1, 2, 2, projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.92, wspace=0.0)
    p0 = np.array([0.0, 0.0, 0.0])
    basis = np.array([[1.0, 0.0], [0.3, 1.0], [0.2, -0.3]])
    p = np.array([0.6, 0.9, 1.6])
    q = M.foot_of_perpendicular(p, p0, basis)
    d = M.distance_to_plane(p, p0, basis)
    s, t = np.meshgrid(np.linspace(-1.2, 1.6, 2), np.linspace(-1.0, 1.8, 2))
    plane = p0[:, None, None] + basis[:, :1, None] * s + basis[:, 1:, None] * t
    # мимобіжні прямі
    p1, u1 = np.array([0.0, 0.0, 0.0]), np.array([1.0, 0.2, 0.0])
    p2, u2 = np.array([0.3, 0.0, 1.2]), np.array([0.1, 1.0, 0.3])
    a_mat = np.column_stack([u1, -u2])
    st_ = np.linalg.lstsq(a_mat, p2 - p1, rcond=None)[0]
    x1, x2 = p1 + st_[0] * u1, p2 + st_[1] * u2
    dist2 = M.distance_between_planes(p1, u1[:, None], p2, u2[:, None])

    def update(fr):
        for ax in (a1, a2):
            ax.clear()
        a1.plot_surface(*plane, color=BLUE, alpha=0.25, shade=False)
        a1.scatter(*p, color=RUST, s=40)
        a1.scatter(*q, color=INK, s=25)
        a1.scatter(*p0, color=BLUE, s=25)
        a1.plot(*np.array([q, p]).T, color=RUST, lw=2.4)
        a1.plot(*np.array([p0, q]).T, color=GREEN, lw=1.6, ls="--")
        a1.plot(*np.array([p0, p]).T, color=GREY, lw=1.2)
        a1.text(*p, "  $p$", fontsize=12)
        a1.text(*q, "  $q$", fontsize=12)
        a1.text(*p0, "  $p_0$", fontsize=12)
        a1.set_title(rf"$\rho(p,P)=|z|={d:.3f}$", fontsize=12)
        ts = np.linspace(-1.4, 1.4, 2)
        a2.plot(*(p1[:, None] + u1[:, None] * ts), color=BLUE, lw=2.2)
        a2.plot(*(p2[:, None] + u2[:, None] * ts), color=GREEN, lw=2.2)
        a2.plot(*np.array([x1, x2]).T, color=RUST, lw=2.6)
        a2.scatter(*np.array([x1, x2]).T, color=RUST, s=25)
        a2.text(*(p1 + 1.3 * u1), "  $P_1$", fontsize=12, color=BLUE)
        a2.text(*(p2 + 1.3 * u2), "  $P_2$", fontsize=12, color=GREEN)
        a2.set_title(
            rf"$\rho(P_1,P_2)=|\mathrm{{ort}}_{{U_1+U_2}}\,p_1p_2|={dist2:.3f}$", fontsize=12
        )
        for ax in (a1, a2):
            ax.set(xlim=(-1.2, 1.6), ylim=(-1.2, 1.6), zlim=(-0.6, 1.8))
            ax.set_box_aspect((1, 1, 0.85), zoom=1.05)
            ax.set_axis_off()
            ax.view_init(elev=18, azim=-60 + 6 * fr)

    return FuncAnimation(fig, update, frames=60)


# ── рис. 11–12: композиція відбиттів ──────────────────────────────────────────────────────


@figure(
    f"{NODE}-two-reflections",
    node=NODE,
    caption="Приклад 1 і рис. 11–12 у площині. Ліворуч: відбиття r_H відносно прямої H: p = q + λe ↦ q − λe; це невласний рух (прапорець змінює орієнтацію). Посередині: H₁ ∥ H₂ — r_{H₁} r_{H₂} = паралельний перенос на подвоєний спільний перпендикуляр (2h). Праворуч: H₁ і H₂ перетинаються під кутом φ — r_{H₁} r_{H₂} = поворот на 2φ навколо точки перетину. Сірий — вихідний прапорець, зелений — після r_{H₂}, рудий — після r_{H₁} r_{H₂}.",
)
def two_reflections(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14.0, 4.9))
    base = FLAG * 0.9 + np.array([0.4, 0.3])
    # 1. одне відбиття
    ax = axs[0]
    e = np.array([0.0, 1.0])
    _line(ax, [0, 0], [1, 0], color=BLUE, lw=2)
    r = M.reflection(e, 0.0)
    _flag(ax, base, GREY)
    _flag(ax, M.apply(*r, base), RUST)
    pt = base[2]
    ax.annotate(
        "",
        xy=M.apply(*r, pt),
        xytext=pt,
        arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1, "ls": "--"},
    )
    ax.text(-1.4, 0.08, "$H$", color=BLUE, fontsize=13)
    ax.set(xlim=(-1.5, 2.0), ylim=(-1.6, 1.6), title="$r_H$: improper")
    # 2. паралельні
    ax = axs[1]
    h = 0.6
    e = np.array([1.0, 0.0])
    r2, r1 = M.reflection(e, 0.0), M.reflection(e, h)
    for c, col, lab in ((0.0, GREEN, "$H_2$"), (h, BLUE, "$H_1$")):
        _line(ax, [c, 0], [0, 1], color=col, lw=2)
        ax.text(c + 0.05, 1.75, lab, color=col, fontsize=13)
    src = FLAG * 0.8 + np.array([-1.3, -0.3])
    _flag(ax, src, GREY)
    _flag(ax, M.apply(*r2, src), GREEN, alpha=0.2)
    f = M.compose(r1, r2)
    _flag(ax, M.apply(*f, src), RUST)
    ax.annotate(
        "",
        xy=M.apply(*f, src[0]),
        xytext=src[0],
        arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 1.5},
    )
    ax.text(-0.5, -0.55, rf"translation by $2h={2 * h:.1f}$", color=RUST, fontsize=11)
    ax.set(
        xlim=(-1.6, 1.4),
        ylim=(-0.8, 1.95),
        title=r"$H_1\parallel H_2$: $r_{H_1}r_{H_2}$ = translation",
    )
    # 3. перетин
    ax = axs[2]
    phi = 0.5
    e2, e1 = np.array([0.0, 1.0]), np.array([-np.sin(phi), np.cos(phi)])
    r2, r1 = M.reflection(e2), M.reflection(e1)
    _line(ax, [0, 0], [1, 0], color=GREEN, lw=2)
    _line(ax, [0, 0], [np.cos(phi), np.sin(phi)], color=BLUE, lw=2)
    ax.text(1.45, -0.18, "$H_2$", color=GREEN, fontsize=13)
    ax.text(1.3 * np.cos(phi), 1.3 * np.sin(phi) + 0.07, "$H_1$", color=BLUE, fontsize=13)
    src = FLAG * 0.7 + np.array([0.5, 0.1])
    _flag(ax, src, GREY)
    _flag(ax, M.apply(*r2, src), GREEN, alpha=0.2)
    f = M.compose(r1, r2)
    _flag(ax, M.apply(*f, src), RUST)
    arc = np.linspace(0, phi, 30)
    ax.plot(0.45 * np.cos(arc), 0.45 * np.sin(arc), color=INK, lw=1)
    ax.text(0.5, 0.1, r"$\varphi$", fontsize=12)
    ax.text(-1.3, -1.25, rf"rotation by $2\varphi={2 * phi:.1f}$", color=RUST, fontsize=11)
    ax.set(xlim=(-1.4, 1.6), ylim=(-1.4, 1.5), title=r"$H_1\cap H_2$: $r_{H_1}r_{H_2}$ = rotation")
    for ax in axs:
        _clean(ax)
    fig.tight_layout()
    return fig


# ── задача 2: розклад на відбиття ─────────────────────────────────────────────────────────


@figure(
    f"{NODE}-reflection-decomposition",
    node=NODE,
    caption="Задача 2: група Isom S породжується відбиттями. Алгоритм: рух f визначається образами n + 1 афінно незалежних точок (тут 0, e₁, e₂ — вершини трикутника). Якщо g(pᵢ) ≠ pᵢ, відбиваємо в серединному перпендикулярі до відрізка g(pᵢ)pᵢ; це дзеркало проходить через уже виправлені p₀, …, p_{i−1} (вони рівновіддалені від кінців), тож їх не зсуває. Не більше n + 1 = 3 кроків; тут ковзне відбиття розклалося на 3 відбиття (непарне число — рух невласний).",
)
def reflection_decomposition(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15.5, 4.4))
    tri = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0]])
    a = M.rot2(0.9) @ np.diag([1.0, -1.0])
    t = np.array([1.6, 0.9])
    mirrors = M.as_reflections(a, t)
    # послідовність g_k = r_k ∘ … ∘ r_1 ∘ f
    g = (a, t)
    states = [g]
    for e, c in mirrors:
        g = M.compose(M.reflection(e, c), g)
        states.append(g)
    cols = [RUST, PURPLE, GOLD, GREEN]
    for k, ax in enumerate(axs):
        img = M.apply(*states[k], tri) if k < len(states) else tri
        ax.add_patch(Polygon(tri, closed=True, fc=GREY, alpha=0.35, ec=INK, lw=1.2, ls="--"))
        ax.add_patch(Polygon(img, closed=True, fc=cols[k], alpha=0.35, ec=cols[k], lw=1.8))
        for j, lab in enumerate(("0", "e_1", "e_2")):
            ax.text(*(img[j] + np.array([0.05, 0.05])), f"${lab}'$", fontsize=10, color=cols[k])
        if k < len(mirrors):
            e, c = mirrors[k]
            p, d = _mirror_line(e, c)
            _line(ax, p, d, color=BLUE, lw=1.8, ls="-.")
            ax.set_title(f"step {k + 1}: reflect in bisector", fontsize=11)
        else:
            ax.set_title("identity reached", fontsize=11)
        ax.set(xlim=(-1.3, 3.0), ylim=(-1.6, 2.6))
        _clean(ax)
    axs[0].set_title(r"$f$ = glide reflection; step 1", fontsize=11)
    fig.tight_layout()
    return fig


# ── теорема 1: вісь руху ───────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-screw-axis",
    node=NODE,
    caption="Теорема 1 і задача 3 у ℝ³: власний рух f(x) = Ax + t загального вигляду — гвинтовий рух. Вісь P = p + U (U = ker(A − E) — пряма) інваріантна, f|_P — зсув на b ∈ U, а в площинах, ортогональних до осі, f діє поворотом. Траєкторії точок xₖ = fᵏ(x₀) лежать на гвинтових лініях навколо осі; рудий куб і його образи під f, f², f³. Зміщення |f(x) − x| найменше (= |b|) саме на осі.",
    kind="webp",
    fps=12,
)
def screw_axis(rng: np.random.Generator) -> FuncAnimation:
    axis_dir = np.array([0.3, 0.2, 1.0])
    axis_dir /= np.linalg.norm(axis_dir)
    k = np.array(
        [
            [0, -axis_dir[2], axis_dir[1]],
            [axis_dir[2], 0, -axis_dir[0]],
            [-axis_dir[1], axis_dir[0], 0],
        ]
    )
    th = 0.9
    a = np.eye(3) + np.sin(th) * k + (1 - np.cos(th)) * k @ k
    t = np.array([0.6, -0.4, 0.5])
    p, _u, b = M.motion_axis(a, t)
    perp = np.cross(axis_dir, [1.0, 0.0, 0.0])
    perp /= np.linalg.norm(perp)
    bhat = b / np.linalg.norm(b)  # напрям осі за зсувом (знак u з SVD довільний)
    start = p - 1.6 * bhat + 1.3 * perp
    cube = np.array(list(itertools.product([0, 0.35], repeat=3))) + start
    edges = [
        (i, j)
        for i, j in itertools.combinations(range(8), 2)
        if np.isclose(np.abs(cube[i] - cube[j]).sum(), 0.35)
    ]
    images = [cube]
    f = (np.eye(3), np.zeros(3))
    for _ in range(4):
        f = M.compose((a, t), f)
        images.append(M.apply(*f, cube))
    traj = [cube[0]]
    x = cube[0]
    for _ in range(24):
        x = M.apply(a, t, x)
        traj.append(x)
    traj = np.array(traj)
    fig = plt.figure(figsize=(6.6, 6.6))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.94)
    cols = [RUST, PURPLE, GOLD, GREEN, BLUE]
    ts = np.linspace(-2.4, 2.4, 2)
    axis_line = p[:, None] + bhat[:, None] * ts
    lo, hi = p - 2.6, p + 2.6

    def update(fr):
        ax.clear()
        ax.plot(*axis_line, color=INK, lw=2.4)
        ax.plot(*traj[:6].T, "o-", color=GREY, ms=3, lw=1)
        for img, col in zip(images, cols, strict=True):
            for i, j in edges:
                ax.plot(*img[[i, j]].T, color=col, lw=1.6)
        ax.quiver(*p, *b, color=RUST, lw=2.5, arrow_length_ratio=0.25)
        ax.set(xlim=(lo[0], hi[0]), ylim=(lo[1], hi[1]), zlim=(lo[2], hi[2]))
        ax.set_box_aspect((1, 1, 1), zoom=1.45)
        ax.set_axis_off()
        ax.view_init(elev=16, azim=-60 + 6 * fr)
        ax.set_title(
            rf"screw motion: rotation ${np.degrees(th):.0f}^\circ$, shift $|b|={np.linalg.norm(b):.2f}$",
            fontsize=12,
        )

    return FuncAnimation(fig, update, frames=60)


# ── класифікація рухів площини ─────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-plane-motions",
    node=NODE,
    caption="Рухи евклідової площини за віссю P (с. 306): dim P = 2 — паралельний перенос; dim P = 1 — відбиття або ковзне відбиття (відбиття відносно P і перенос уздовж P); dim P = 0 — поворот навколо точки P. Сірий прапорець — вихідний, рудий — образ; синім — вісь руху і вектор b. Рух власний ⇔ dim U^⊥ парна: перенос і поворот зберігають орієнтацію, відбиття й ковзне відбиття — ні.",
)
def plane_motions(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15.5, 4.3))
    src = FLAG * 0.9 + np.array([-0.4, 0.3])
    cases = [
        ("translation", (np.eye(2), np.array([1.3, 0.5]))),
        ("reflection", (np.diag([1.0, -1.0]), np.zeros(2))),
        ("glide reflection", (np.diag([1.0, -1.0]), np.array([1.4, 0.0]))),
        ("rotation", M.rotation_about([1.1, 0.1], 1.5)),
    ]
    for ax, (name, (a, t)) in zip(axs, cases, strict=True):
        _flag(ax, src, GREY)
        _flag(ax, M.apply(a, t, src), RUST)
        p, u, b = M.motion_axis(a, t)
        k = u.shape[1] if u.size else 0
        if k == 1:
            _line(ax, p, u[:, 0], color=BLUE, lw=2)
        elif k == 0:
            ax.plot(*p, "o", color=BLUE, ms=8)
        if np.linalg.norm(b) > 1e-9:
            base = p if k == 1 else np.array([-1.2, -1.3])
            ax.annotate(
                "",
                xy=base + b,
                xytext=base,
                arrowprops={"arrowstyle": "-|>", "color": BLUE, "lw": 2},
            )
        assert M.classify(a, t) == name
        ax.set_title(f"{name}  (dim $P={k}$)", fontsize=11)
        ax.set(xlim=(-1.6, 2.6), ylim=(-1.7, 1.9))
        _clean(ax)
    fig.tight_layout()
    return fig


# ── приклад 2, пропозиція 1, задача 4 ─────────────────────────────────────────────────────


@figure(
    f"{NODE}-rotation-composition",
    node=NODE,
    caption="Приклад 2, пропозиція 1 (рис. 13) і задача 4. Поворот на θ — добуток відбиттів у двох прямих під кутом θ/2. Через пряму n = pq: s_{p,α} = r_{L₂} r_n, s_{q,β} = r_n r_{L₁}, тож s_{p,α} s_{q,β} = r_{L₂} r_{L₁} — поворот на α + β навколо r = L₁ ∩ L₂ (L₂ — через p під кутом α/2 до pq, L₁ — через q під кутом β/2). У трикутнику pqr кути при p і q дорівнюють α/2 і β/2, при r — γ = π − (α + β)/2. Праворуч: прапорець під s_{q,β} (зелений), потім під s_{p,α} (рудий) — і та сама картина як один поворот навколо r.",
)
def rotation_composition(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 5.6))
    p, q = np.array([0.0, 0.0]), np.array([3.0, 0.0])
    al, be = 1.4, 1.0
    r = M.composition_center(p, al, q, be)
    for ax in (a1, a2):
        _line(ax, p, q - p, span=6, color=GREY, lw=1.2)
        ax.plot(*np.array([p, r]).T, color=BLUE, lw=2)
        ax.plot(*np.array([q, r]).T, color=GREEN, lw=2)
        ax.plot(*np.array([p, q, r]).T, "o", color=INK, ms=5)
        for pt, lab in ((p, "p"), (q, "q"), (r, "r")):
            ax.text(
                *(pt + np.array([-0.15, -0.3 if lab != "r" else 0.15])), f"${lab}$", fontsize=13
            )
    a1.add_patch(Polygon(np.array([p, q, r]), closed=True, fc=GOLD, alpha=0.15, ec="none"))
    for center, start, ang, lab in (
        (p, 0.0, al / 2, r"$\alpha/2$"),
        (q, np.pi - be / 2, be / 2, r"$\beta/2$"),
    ):
        arc = np.linspace(start, start + ang, 30)
        a1.plot(center[0] + 0.55 * np.cos(arc), center[1] + 0.55 * np.sin(arc), color=INK, lw=1)
        mid = start + ang / 2
        a1.text(
            center[0] + 0.75 * np.cos(mid) - 0.1,
            center[1] + 0.75 * np.sin(mid) - 0.05,
            lab,
            fontsize=12,
        )
    gam = np.pi - (al + be) / 2
    a1.text(r[0] - 0.25, r[1] - 0.6, rf"$\gamma={np.degrees(gam):.0f}^\circ$", fontsize=11)
    a1.text(0.2, -0.8, r"$L_2$ through $p$, $L_1$ through $q$; $r=L_1\cap L_2$", fontsize=11)
    a1.set(xlim=(-0.8, 3.8), ylim=(-1.2, 3.0), title=r"construction of the centre (Problem 4)")
    src = FLAG * 0.6 + np.array([2.3, 0.4])
    s_q = M.rotation_about(q, be)
    s_p = M.rotation_about(p, al)
    _flag(a2, src, GREY)
    mid = M.apply(*s_q, src)
    _flag(a2, mid, GREEN, alpha=0.25)
    out = M.apply(*s_p, mid)
    _flag(a2, out, RUST)
    comp = M.compose(s_p, s_q)
    assert np.allclose(M.apply(*comp, src), out)
    # дуга повороту навколо r для однієї вершини
    v0 = src[2] - r
    angs = np.linspace(0, al + be, 60)
    arc = np.array([r + M.rot2(x) @ v0 for x in angs])
    a2.plot(*arc.T, color=RUST, lw=1, ls="--")
    a2.text(
        -2.3,
        3.0,
        rf"$s_{{p,\alpha}}s_{{q,\beta}}=s_{{r,\alpha+\beta}}$, $\alpha+\beta={np.degrees(al + be):.0f}^\circ$",
        fontsize=12,
    )
    a2.set(xlim=(-2.6, 4.0), ylim=(-1.6, 3.4), title="flag: $s_{q,\\beta}$ then $s_{p,\\alpha}$")
    for ax in (a1, a2):
        _clean(ax)
    fig.tight_layout()
    return fig


# ── платонові тіла ─────────────────────────────────────────────────────────────────────────


def _poly3d(ax, verts, color, alpha=0.35):
    faces = M.faces_3d(verts)
    polys = []
    for f in faces:
        idx = list(f)
        pts = verts[idx]
        c = pts.mean(axis=0)
        n = np.cross(pts[1] - pts[0], pts[2] - pts[0])
        e1 = (pts[0] - c) / np.linalg.norm(pts[0] - c)
        e2 = np.cross(n / np.linalg.norm(n), e1)
        order = np.argsort(np.arctan2((pts - c) @ e2, (pts - c) @ e1))
        polys.append(pts[order])
    ax.add_collection3d(
        Poly3DCollection(polys, facecolor=color, alpha=alpha, edgecolor=INK, lw=1.0)
    )


PLATONIC = ("tetrahedron", "cube", "octahedron", "dodecahedron", "icosahedron")


@figure(
    f"{NODE}-platonic",
    node=NODE,
    caption="Платонові тіла (с. 308) і порядки їхніх груп симетрій: |Sym P| = число прапорів = (вершини) × (ребра з вершини) × 2. Тетраедр 4·3·2 = 24, куб 8·3·2 = 48, октаедр 6·4·2 = 48, додекаедр 20·3·2 = 120, ікосаедр 12·5·2 = 120. Двоїсті пари (куб–октаедр, додекаедр–ікосаедр) мають ту саму групу; тетраедр двоїстий сам собі. Порядки обчислено перебором ортогональних A, що переставляють вершини (`symmetry_group`).",
    kind="webp",
    fps=12,
)
def platonic(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(15.0, 3.8))
    axs = [fig.add_subplot(1, 5, i + 1, projection="3d", computed_zorder=False) for i in range(5)]
    fig.subplots_adjust(0, 0, 1, 0.88, wspace=0.0)
    data = []
    for name in PLATONIC:
        v = M.platonic(name)
        v = v / np.linalg.norm(v[0])
        data.append((name, v, len(M.symmetry_group(v))))
    cols = [RUST, BLUE, GREEN, PURPLE, GOLD]

    def update(fr):
        for ax, (name, v, order), col in zip(axs, data, cols, strict=True):
            ax.clear()
            _poly3d(ax, v, col)
            ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
            ax.set_box_aspect((1, 1, 1), zoom=1.25)
            ax.set_axis_off()
            ax.view_init(elev=20, azim=-60 + 6 * fr)
            ax.set_title(f"{name}\n|Sym| = {order}", fontsize=11)

    return FuncAnimation(fig, update, frames=60)


# ── означення 3: прапори ──────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-flags",
    node=NODE,
    caption="Означення 3: прапор многогранника — ланцюжок граней F₀ ⊂ F₁ ⊂ … ⊂ F_{n−1} (вершина ⊂ ребро ⊂ …). Многогранник правильний, якщо Sym M діє на прапорах транзитивно; рух з Sym M визначається образом одного прапора, тож тоді |Sym M| = числу прапорів. Ліворуч: квадрат має 8 прапорів (вершина ⊂ сторона) і |Sym| = |D₄| = 8 — правильний. Праворуч: прямокутник теж має 8 прапорів, але |Sym| = 4: прапори розпадаються на дві орбіти (довга й коротка сторона) — не правильний.",
)
def flags(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 5.0))
    for ax, (w, h), title in (
        (axs[0], (1.0, 1.0), "square: 8 flags, |Sym| = 8"),
        (axs[1], (1.6, 0.8), "rectangle: 8 flags, |Sym| = 4"),
    ):
        v = np.array([[-w, -h], [w, -h], [w, h], [-w, h]])
        ax.add_patch(Polygon(v, closed=True, fc=GREY, alpha=0.2, ec=INK, lw=1.5))
        for i in range(4):
            for j in ((i + 1) % 4, (i - 1) % 4):
                vi, vj = v[i], v[j]
                mid = vi + 0.45 * (vj - vi)
                inward = -0.13 * vi / np.linalg.norm(vi)
                long_side = np.linalg.norm(vj - vi) > w + h
                col = RUST if (w == h or long_side) else BLUE
                ax.annotate(
                    "",
                    xy=mid + inward,
                    xytext=vi + inward,
                    arrowprops={"arrowstyle": "-|>", "color": col, "lw": 1.8},
                )
        ax.plot(*v.T, "o", color=INK, ms=6)
        ax.set_title(title, fontsize=12)
        ax.set(xlim=(-2.0, 2.0), ylim=(-1.5, 1.5))
        _clean(ax)
    axs[1].text(-1.9, -1.4, "orbit 1 (long side)", color=RUST, fontsize=11)
    axs[1].text(0.5, -1.4, "orbit 2 (short side)", color=BLUE, fontsize=11)
    fig.tight_layout()
    return fig


# ── задача 5: група куба ──────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-cube-group",
    node=NODE,
    caption="Задача 5: 48 елементів групи симетрій куба. Власні (24): тотожний; повороти на ±90° (6) і 180° (3) навколо трьох осей через центри протилежних граней (руді); на ±120° навколо чотирьох діагоналей (8, сині); на 180° навколо шести осей через середини протилежних ребер (6, зелені). Невласні (24) — композиції власних з центральною симетрією −E: сама −E (1), 9 відбиттів (3 площини, паралельні граням, і 6 діагональних — одна показана фіолетовим), 6 дзеркальних поворотів на 90° і 8 — на 60°.",
    kind="webp",
    fps=12,
)
def cube_group(rng: np.random.Generator) -> FuncAnimation:
    v = M.platonic("cube")
    fig = plt.figure(figsize=(6.6, 6.6))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.94)
    face_axes = np.eye(3)
    vertex_axes = np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1]], float) / np.sqrt(3)
    edge_axes = np.array(
        [[1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1], [0, 1, 1], [0, 1, -1]], float
    ) / np.sqrt(2)
    diag_plane = np.array(
        [[-1.4, -1.4, -1.4], [1.4, 1.4, -1.4], [1.4, 1.4, 1.4], [-1.4, -1.4, 1.4]]
    )

    def update(fr):
        ax.clear()
        _poly3d(ax, v, GREY, alpha=0.12)
        for axes, col, ln in (
            (face_axes, RUST, 1.8),
            (vertex_axes, BLUE, 1.9),
            (edge_axes, GREEN, 1.7),
        ):
            for d in axes:
                ax.plot(*np.array([-ln * d, ln * d]).T, color=col, lw=2)
        ax.add_collection3d(
            Poly3DCollection([diag_plane], facecolor=PURPLE, alpha=0.18, edgecolor=PURPLE)
        )
        ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), zlim=(-1.6, 1.6))
        ax.set_box_aspect((1, 1, 1), zoom=1.15)
        ax.set_axis_off()
        ax.view_init(elev=20, azim=-60 + 6 * fr)
        ax.set_title("|Sym cube| = 48: axes of orders 4, 3, 2", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


# ── задачі 6–7: площина Мінковського ───────────────────────────────────────────────────────


@figure(
    f"{NODE}-minkowski",
    node=NODE,
    caption="Задачі 6–7: псевдоевклідова площина сигнатури (1, 1), q(x) = x₁² − x₂² = y₁y₂ (y₁ = x₁ + x₂, y₂ = x₁ − x₂ — ізотропні прямі, сірі). Ліворуч: «кола» q = ±1 — гіперболи; група O₁,₁ складається з гіперболічних поворотів diag(t, 1/t) у координатах y (t > 0 — компонента одиниці SO⁺₁,₁, точки рухаються вздовж гілок, руді стрілки), їх композицій з −E і з перестановкою y₁ ↔ y₂ (відбиття) — чотири компоненти. Праворуч: «третя ознака» — трикутник і його образ при гіперболічному повороті мають однакові q сторін (числа в підписі), хоча евклідові довжини різні.",
)
def minkowski(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 6.0))
    s = np.linspace(-1.6, 1.6, 200)
    for ax in (a1, a2):
        ax.plot([-3, 3], [-3, 3], color=GREY, lw=1.2)
        ax.plot([-3, 3], [3, -3], color=GREY, lw=1.2)
    for sg in (1, -1):
        a1.plot(sg * np.cosh(s), np.sinh(s), color=BLUE, lw=2)
        a1.plot(np.sinh(s), sg * np.cosh(s), color=GREEN, lw=2)
    a1.text(1.0, 2.75, "$q=0$", color=INK, fontsize=11)
    a1.text(2.3, 0.2, "$q=1$", color=BLUE, fontsize=12)
    a1.text(0.15, 2.3, "$q=-1$", color=GREEN, fontsize=12)
    phi = 0.5
    boost = np.array([[np.cosh(phi), np.sinh(phi)], [np.sinh(phi), np.cosh(phi)]])
    for s0 in (-0.9, -0.3, 0.3):
        for pt in (np.array([np.cosh(s0), np.sinh(s0)]), np.array([np.sinh(s0), np.cosh(s0)])):
            a1.annotate(
                "",
                xy=boost @ pt,
                xytext=pt,
                arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 1.6},
            )
    a1.set(xlim=(-3, 3), ylim=(-3, 3), title=r"$q=x_1^2-x_2^2$: unit 'circles' and a boost")
    _clean(a1)
    tri = np.array([[-1.6, -1.2], [0.2, -0.9], [-0.9, 0.6]])
    tri2 = tri @ boost.T + np.array([1.1, 0.4])
    _flag(a2, tri, GREY, alpha=0.4)
    _flag(a2, tri2, RUST)
    q1 = M.q_sides(tri, M.G_11)
    q2 = M.q_sides(tri2, M.G_11)
    e1 = [np.linalg.norm(tri[(i + 1) % 3] - tri[i]) for i in range(3)]
    e2 = [np.linalg.norm(tri2[(i + 1) % 3] - tri2[i]) for i in range(3)]
    a2.set_title(
        "q of sides: "
        + ", ".join(f"{x:.2f}" for x in q1)
        + "\n(image: "
        + ", ".join(f"{x:.2f}" for x in q2)
        + ")",
        fontsize=11,
    )
    a2.text(
        -2.9,
        -2.6,
        "Euclidean lengths: "
        + ", ".join(f"{x:.2f}" for x in e1)
        + "  vs  "
        + ", ".join(f"{x:.2f}" for x in e2),
        fontsize=10,
    )
    a2.set(xlim=(-3, 3), ylim=(-3, 3))
    _clean(a2)
    fig.tight_layout()
    return fig
