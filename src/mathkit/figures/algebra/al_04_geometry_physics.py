"""Гл. 4 §2 Вінберга — групи в геометрії й фізиці: класи рівних фігур для Trans ⊂ рухи ⊂ GA₂,
орбіти лінійних груп, формула (5), розклад руху, «всі трикутники рівні», відношення поділу,
простір-час Галілея й Мінковського, однорідні координати, ґратка NaCl, рисунки до задач."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import affine as A
from mathkit.core import groups as G
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.04.02"
GREY = "#bbbbbb"

TRI = np.array([[0.0, 0.0], [1.0, 0.0], [0.25, 0.8]])
FLAG = np.array(
    [
        [0, 0],
        [0, 1.0],
        [0.6, 1.0],
        [0.6, 0.82],
        [0.18, 0.82],
        [0.18, 0.6],
        [0.45, 0.6],
        [0.45, 0.42],
        [0.18, 0.42],
        [0.18, 0],
        [0, 0],
    ]
)


def _plain(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")


def _poly(ax, pts, color, alpha=0.75, **kw):
    pts = np.asarray(pts)
    ax.fill(pts[:, 0], pts[:, 1], color=color, alpha=alpha, lw=0, **kw)


def _grid_lines(ax, m, lim=2.0, n=9, color=GREY, lw=0.7):
    s = np.linspace(-lim, lim, n)
    t = np.linspace(-lim, lim, 50)
    for c in s:
        for line in (
            np.column_stack([np.full_like(t, c), t]),
            np.column_stack([t, np.full_like(t, c)]),
        ):
            img = A.apply_hom(m, line)
            ax.plot(img[:, 0], img[:, 1], color=color, lw=lw, zorder=0)


@figure(
    f"{NODE}-erlangen",
    node=NODE,
    caption="Ерлангенська програма: що вважати «рівними» фігурами, залежить від групи. Сірий трикутник F і його образи під дією випадкових елементів трьох груп. Паралельні перенесення зберігають і форму, і напрям; рухи — лише форму (відстані, кути); афінна група GA₂ переводить F у будь-який невироджений трикутник (задача 1). Чим більша група, тим більші класи рівних фігур і тим менше інваріантів.",
)
def erlangen(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6))
    titles = [
        (r"$\mathrm{Trans}(\mathbb{R}^2)$", "інваріанти: відстані, кути, напрями"),
        (r"рухи $= \mathrm{Trans}\cdot\mathrm{O}_2$", "інваріанти: відстані, кути"),
        (
            r"$\mathrm{GA}_2(\mathbb{R}) = \mathrm{Trans}\cdot\mathrm{GL}_2$",
            "інваріанти: паралельність, відношення",
        ),
    ]
    cols = [BLUE, GREEN, RUST]
    for k, ax in enumerate(axes):
        _plain(ax, (-3.2, 3.2), (-3.2, 3.2))
        for _ in range(7):
            shift = rng.uniform(-2.3, 2.3, 2)
            if k == 0:
                lin = np.eye(2)
            elif k == 1:
                lin = G.o2(rng.uniform(0, 2 * np.pi), int(rng.choice([1, -1])))
            else:
                while True:
                    lin = rng.normal(size=(2, 2)) * 0.9
                    if abs(np.linalg.det(lin)) > 0.25:
                        break
            img = A.apply_hom(A.affine_hom(lin, shift), TRI - TRI.mean(axis=0))
            _poly(ax, img, cols[k], 0.55)
        _poly(ax, TRI - TRI.mean(axis=0), GREY, 0.95)
        ax.text(0, -0.05, "F", ha="center", va="center", fontsize=12, color=INK)
        ax.set_title(titles[k][0] + "\n" + titles[k][1], fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-orbits",
    node=NODE,
    caption="Транзитивність — це одна орбіта. Орбіти чотирьох груп на площині (кожен колір — окрема орбіта, точка 0 — завжди своя орбіта для лінійної групи). O₂: кола |x| = r. Діагональні матриці з додатними елементами: чотири відкриті квадранти, чотири півосі, початок. Гіперболічні повороти SO⁺₁,₁ (бусти): гілки гіпербол x² − t² = c (кожна гілка — окрема орбіта, бо бусти не міняють знак t на верхній і нижній гілках та знак x на бічних) і чотири промені світлового конуса. SL₂(ℝ): лише дві орбіти — {0} і все інше. Жодна лінійна група не транзитивна на ℝ², тому Вінберг і додає перенесення (пропозиція 1).",
)
def orbits(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 4, figsize=(15, 4.2))
    lim = 2.0
    th = np.linspace(0, 2 * np.pi, 200)
    cyc = [BLUE, RUST, GREEN, PURPLE, GOLD]
    ax = axes[0]
    for i, r in enumerate(np.linspace(0.3, 1.9, 6)):
        ax.plot(r * np.cos(th), r * np.sin(th), color=cyc[i % 5], lw=1.8)
    ax.set_title(r"$\mathrm{O}_2$: кола", fontsize=11)
    ax = axes[1]
    for i, (sx, sy) in enumerate([(1, 1), (-1, 1), (-1, -1), (1, -1)]):
        ax.fill(
            [0, sx * lim, sx * lim, 0], [0, 0, sy * lim, sy * lim], color=cyc[i], alpha=0.25, lw=0
        )
    for i, (dx, dy) in enumerate([(1, 0), (0, 1), (-1, 0), (0, -1)]):
        ax.plot([0, dx * lim], [0, dy * lim], color=cyc[i], lw=2.5)
    ax.set_title("діагональні, елементи > 0:\n4 квадранти, 4 півосі, 0", fontsize=11)
    ax = axes[2]
    s = np.linspace(-1.6, 1.6, 120)
    for i, c in enumerate([0.3, 0.8, 1.4]):
        for sgn in (1, -1):
            ax.plot(sgn * c * np.cosh(s), c * np.sinh(s), color=cyc[i], lw=1.6)
            ax.plot(c * np.sinh(s), sgn * c * np.cosh(s), color=cyc[i + 2 if i < 2 else 0], lw=1.6)
    for d in (1, -1):
        ax.plot([-lim, lim], [-d * lim, d * lim], color=INK, lw=1.2, ls="--")
    ax.set_title(r"бусти $\mathrm{SO}^+_{1,1}$: гіперболи" + "\nі світловий конус", fontsize=11)
    ax = axes[3]
    ax.fill([-lim, lim, lim, -lim], [-lim, -lim, lim, lim], color=BLUE, alpha=0.2, lw=0)
    x = np.array([0.6, 0.3])
    ax.scatter(*x, color=RUST, s=40, zorder=6)
    ax.text(x[0] + 0.08, x[1] - 0.25, "x", color=RUST, fontsize=12)
    for y in rng.uniform(-1.8, 1.8, size=(9, 2)):
        # g ∈ SL₂ з g x = y: g = Y X⁻¹, де X = [x, x⊥/|x|²], Y = [y, y⊥/|y|²]
        mx = np.column_stack([x, np.array([-x[1], x[0]]) / (x @ x)])
        my = np.column_stack([y, np.array([-y[1], y[0]]) / (y @ y)])
        g = my @ np.linalg.inv(mx)
        ax.annotate("", xy=g @ x, xytext=x, arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2))
    ax.set_title(
        r"$\mathrm{SL}_2(\mathbb{R})$: $\{0\}$ і $\mathbb{R}^2\setminus\{0\}$", fontsize=11
    )
    for ax in axes:
        _plain(ax, (-lim, lim), (-lim, lim))
        ax.scatter(0, 0, color=INK, s=30, zorder=5)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-conjugation",
    node=NODE,
    caption="Формула (5): φ t_a φ⁻¹ = t_{φ(a)}. Іти від x «назад» через φ⁻¹, зсунути на a і повернутися через φ — те саме, що одразу зсунути x на φ(a). Тут φ — поворот на π/2 навколо 0, a — горизонтальний вектор, φ(a) — вертикальний. Тому перенесення лежать у GAₙ «нормально»: спряження переводить перенесення в перенесення.",
)
def conjugation(rng: np.random.Generator) -> plt.Figure:
    phi = np.array([[0.0, -1.0], [1.0, 0.0]])  # поворот на π/2
    a = np.array([1.5, 0.0])
    x = np.array([2.0, 1.0])
    p1 = np.linalg.solve(phi, x)
    p2 = p1 + a
    p3 = phi @ p2
    fig, ax = plt.subplots(figsize=(6.6, 6.6))
    _grid_lines(ax, A.affine_hom(np.eye(2), [0, 0]), lim=4, n=9, color="#eeeeee")
    ax.scatter(0, 0, color=INK, s=20)
    ax.text(-0.3, -0.3, "0", fontsize=11)
    pts = {"x": x, r"$\varphi^{-1}x$": p1, r"$\varphi^{-1}x+a$": p2, r"$x+\varphi(a)$": p3}
    for (nm, p), off in zip(
        pts.items(), [(0.15, -0.15), (-0.6, -0.45), (0.1, -0.45), (0.15, 0.1)], strict=True
    ):
        ax.scatter(*p, color=INK, s=30, zorder=5)
        ax.text(p[0] + off[0], p[1] + off[1], nm, fontsize=12)

    def arr(u, v, col, lab, pos, **kw):
        ax.annotate("", xy=v, xytext=u, arrowprops=dict(arrowstyle="-|>", color=col, lw=2, **kw))
        m = (u + v) / 2
        ax.text(m[0] + pos[0], m[1] + pos[1], lab, color=col, fontsize=13)

    arr(x, p1, PURPLE, r"$\varphi^{-1}$", (-0.75, 0.1), connectionstyle="arc3,rad=0.35")
    arr(p1, p2, GREEN, r"$t_a$", (-0.1, -0.4))
    arr(p2, p3, PURPLE, r"$\varphi$", (0.45, 0), connectionstyle="arc3,rad=0.35")
    arr(x, p3, RUST, r"$t_{\varphi(a)}$", (-0.75, 0))
    _plain(ax, (-1.0, 3.8), (-2.8, 3.2))
    ax.set_title(r"$\varphi\, t_a\, \varphi^{-1} = t_{\varphi(a)}$", fontsize=13)
    return fig


@figure(
    f"{NODE}-motion",
    node=NODE,
    caption="Пропозиція 2: будь-який рух f площини — це t_a φ, де a = f(o), а φ = t_a⁻¹ f — рух із нерухомою точкою o, тобто елемент O₂ (поворот або відбиття). Сірий прапорець F, синій f(F); штрихований φ(F) отримуємо, відсунувши f(F) назад на −a. Зліва f зберігає орієнтацію (φ — поворот), справа — ні (φ — відбиття).",
)
def motion(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.2))
    for ax, det, t in ((axes[0], 1, 2.2), (axes[1], -1, 1.0)):
        phi = G.o2(t, det)
        a = np.array([2.2, 1.4])
        _poly(ax, FLAG, GREY, 0.9)
        _poly(ax, FLAG @ phi.T, GREEN, 0.35, hatch="//")
        _poly(ax, FLAG @ phi.T + a, BLUE, 0.8)
        ax.scatter(0, 0, color=INK, s=30, zorder=5)
        ax.text(-0.15, -0.25, "o", fontsize=12)
        ax.annotate("", xy=a, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=RUST, lw=2))
        ax.text(a[0] + 0.05, a[1] - 0.3, "a = f(o)", color=RUST, fontsize=11)
        ax.text(0.3, 0.5, "F", fontsize=12)
        c = (FLAG @ phi.T).mean(axis=0)
        ax.text(c[0] - 0.6, c[1] - 0.2, r"$\varphi(F)$", color=GREEN, fontsize=12)
        c = (FLAG @ phi.T + a).mean(axis=0)
        ax.text(c[0] + 0.35, c[1], "f(F)", color=BLUE, fontsize=12)
        ax.set_title(
            "φ — поворот (det = 1)" if det == 1 else "φ — відбиття (det = −1)", fontsize=11
        )
        _plain(ax, (-1.6, 3.6), (-1.4, 3.2))
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-all-triangles",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Задача 1: в афінній геометрії всі трикутники рівні. Стандартний трикутник (0, e₁, e₂) неперервно переходить у довільний невироджений трикутник pqr разом із сіткою: лінійна частина φ має стовпці q − p, r − p, перенесення — p. Середини сторін ідуть у середини, медіани — у медіани, центроїд — у центроїд: теорема про медіани афінна, і досить довести її для одного трикутника.",
)
def all_triangles(rng: np.random.Generator):
    std = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0]])
    targets = [
        np.array([[-0.8, -0.5], [1.6, -0.2], [0.9, 1.4]]),
        np.array([[-1.0, 0.8], [0.2, -1.0], [1.5, 1.2]]),
        std,
    ]
    keys = [A.affine_hom(np.eye(2), [0, 0])] + [A.affine_through(std, t) for t in targets]
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    seg = 30

    def draw(k):
        ax.clear()
        i, s = divmod(k, seg)
        s = 0.5 - 0.5 * math.cos(math.pi * s / seg)
        m = (1 - s) * keys[i] + s * keys[i + 1]
        _grid_lines(ax, m, lim=2, n=9)
        tri = A.apply_hom(m, std)
        _poly(ax, tri, BLUE, 0.35)
        ax.plot(*np.vstack([tri, tri[:1]]).T, color=BLUE, lw=2)
        mids = (tri + np.roll(tri, -1, axis=0)) / 2
        for j in range(3):
            ax.plot(
                [tri[j, 0], mids[(j + 1) % 3, 0]],
                [tri[j, 1], mids[(j + 1) % 3, 1]],
                color=RUST,
                lw=1.2,
            )
        ax.scatter(*mids.T, color=RUST, s=18, zorder=5)
        ax.scatter(*tri.mean(axis=0), color=INK, s=40, zorder=6)
        _plain(ax, (-2.2, 2.4), (-2.0, 2.4))
        ax.set_title("всі трикутники рівні в афінній геометрії", fontsize=12)

    return FuncAnimation(fig, draw, frames=seg * (len(keys) - 1), blit=False)


@figure(
    f"{NODE}-division-ratio",
    node=NODE,
    caption="Задача 2 і що ще зберігає афінне перетворення. Зліва — вихідна фігура, справа — її образ під f(x) = φx + a. Точка c ділить відрізок pq у відношенні 1 : 2, і f(c) ділить f(p)f(q) так само; паралельні прямі лишаються паралельними; коло стає еліпсом; відношення площ (зафарбовані трикутники) зберігається, бо всі площі множаться на det φ. А от довжини непаралельних відрізків і кути змінюються.",
)
def division_ratio(rng: np.random.Generator) -> plt.Figure:
    f = A.affine_hom(np.array([[1.6, 0.9], [0.2, 0.8]]), [0.4, -0.2])
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.0))
    p, q = np.array([-1.5, -0.8]), np.array([1.5, 0.7])
    c = (2 * p + q) / 3
    th = np.linspace(0, 2 * np.pi, 200)
    circ = np.column_stack([0.55 * np.cos(th) - 0.9, 0.55 * np.sin(th) + 1.0])
    tris = [
        np.array([[0.4, -1.4], [1.4, -1.4], [0.4, -0.6]]),
        np.array([[1.0, 1.0], [1.8, 1.0], [1.4, 1.9]]),
    ]
    lines = [np.array([[-1.8, -1.7], [0.2, -1.9]]), np.array([[-1.8, -1.2], [0.2, -1.4]])]
    for ax, m, ttl in ((axes[0], A.affine_hom(np.eye(2), [0, 0]), "F"), (axes[1], f, "f(F)")):
        pq = A.apply_hom(m, [p, q, c])
        ax.plot(pq[:2, 0], pq[:2, 1], color=INK, lw=2)
        ax.scatter(*pq.T, color=[INK, INK, RUST], s=[30, 30, 50], zorder=5)
        for lab, pt, off in zip(
            ("p", "q", "c"), pq, ((-0.25, 0), (0.08, 0), (0.05, -0.3)), strict=True
        ):
            ax.text(pt[0] + off[0], pt[1] + off[1], lab, fontsize=12)
        ax.text(*(pq[0] + pq[2]) / 2 + np.array([-0.1, 0.12]), "1", color=RUST, fontsize=11)
        ax.text(*(pq[2] + pq[1]) / 2 + np.array([-0.1, 0.12]), "2", color=RUST, fontsize=11)
        cc = A.apply_hom(m, circ)
        ax.plot(cc[:, 0], cc[:, 1], color=GREEN, lw=2)
        for col, t in zip((BLUE, PURPLE), tris, strict=True):
            img = A.apply_hom(m, t)
            _poly(ax, img, col, 0.45)
        s1 = abs(A.signed_area(*A.apply_hom(m, tris[0])))
        s2 = abs(A.signed_area(*A.apply_hom(m, tris[1])))
        for ln in lines:
            img = A.apply_hom(m, ln)
            ax.plot(img[:, 0], img[:, 1], color=GOLD, lw=2)
        ax.set_title(f"{ttl}:   площі {s1:.2f} і {s2:.2f}, відношення {s1 / s2:.3f}", fontsize=11)
        _plain(ax, (-2.6, 3.6) if ttl == "F" else (-2.4, 5.3), (-2.6, 2.6))
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-spacetime",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Простір-час (z, t) у двох механіках. Зліва — галілеєве перетворення з H: (z, t) ↦ (z + vt, t). Горизонталі t = const лишаються на місці — час абсолютний, одночасність не залежить від системи відліку. Справа — перетворення Лоренца (z, t) ↦ (z ch a + t sh a, z sh a + t ch a): сітка стискається до світлового конуса z = ±t (пунктир), який лишається на місці; точки ковзають по гіперболах z² − t² = const; лінії одночасності нахиляються — час не абсолютний.",
)
def spacetime(rng: np.random.Generator):
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.6))
    frames = 36
    s = np.linspace(-1.2, 1.2, 100)

    def draw(k):
        par = 0.9 * math.sin(2 * math.pi * k / frames)
        mats = [
            np.array([[1.0, par], [0.0, 1.0]]),
            np.array([[math.cosh(par), math.sinh(par)], [math.sinh(par), math.cosh(par)]]),
        ]
        for ax, m, ttl in zip(
            axes, mats, ("Галілей: $z' = z + vt,\\ t' = t$", f"Лоренц: a = {par:+.2f}"), strict=True
        ):
            ax.clear()
            _grid_lines(ax, A.affine_hom(np.eye(2), [0, 0]), lim=2, n=7, color="#eeeeee")
            _grid_lines(ax, A.affine_hom(m, [0, 0]), lim=2, n=7, color=BLUE, lw=0.8)
            t = np.linspace(-2, 2, 50)
            sim = A.apply_hom(A.affine_hom(m, [0, 0]), np.column_stack([t, np.zeros_like(t)]))
            ax.plot(sim[:, 0], sim[:, 1], color=RUST, lw=2.2, label="одночасні з подією 0")
            for d in (1, -1):
                ax.plot([-2, 2], [-2 * d, 2 * d], color=INK, lw=1, ls="--")
            for c in (0.6, 1.2):
                ax.plot(c * np.cosh(s), c * np.sinh(s), color=GREY, lw=1)
                ax.plot(c * np.sinh(s), c * np.cosh(s), color=GREY, lw=1)
            ax.set_xlabel("z")
            ax.set_ylabel("t")
            ax.set_xlim(-2, 2)
            ax.set_ylim(-2, 2)
            ax.set_aspect("equal")
            ax.set_xticks([])
            ax.set_yticks([])
            ax.set_title(ttl, fontsize=11)
            ax.legend(loc="lower right", fontsize=8, frameon=False)
        fig.tight_layout()

    return FuncAnimation(fig, draw, frames=frames, blit=False)


@figure(
    f"{NODE}-homogeneous",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Однорідні координати: афінне перетворення площини x ↦ φx + a — це лінійне перетворення ℝ³ з матрицею [[φ, a], [0, 1]], що переводить площину z = 1 у себе. Сірий трикутник на площині z = 1 і його образ (синій) — образ тієї самої лінійної дії; промені з початку показують, що «перенесення» в ℝ² — це зсув (лінійний!) у ℝ³. Так GA₂ стає підгрупою GL₃ — звідси матриці 3×3 (4×4 у 3D) у комп'ютерній графіці й робототехніці.",
)
def homogeneous(rng: np.random.Generator):
    m = A.affine_hom(np.array([[0.8, -0.6], [0.6, 0.8]]) * 1.2, [0.8, 0.5])
    tri = np.array([[-0.6, -0.4], [0.4, -0.5], [0.0, 0.5]])
    img = A.apply_hom(m, tri)
    fig = plt.figure(figsize=(7, 6.4))
    ax = fig.add_subplot(projection="3d")
    xx, yy = np.meshgrid(np.linspace(-1.5, 1.8, 2), np.linspace(-1.5, 1.8, 2))
    ax.plot_surface(xx, yy, np.ones_like(xx), color=GOLD, alpha=0.15)
    for pts, col in ((tri, GREY), (img, BLUE)):
        p3 = np.column_stack([pts, np.ones(3)])
        loop = np.vstack([p3, p3[:1]])
        ax.plot(*loop.T, color=col, lw=2.5)
        for v in p3:
            ax.plot([0, v[0]], [0, v[1]], [0, v[2]], color=col, lw=0.8, alpha=0.7)
    ax.scatter(0, 0, 0, color=INK, s=30)
    ax.text(0.05, 0.05, -0.15, "0", fontsize=11)
    ax.text(1.6, 1.6, 1.05, "z = 1", fontsize=11)
    ax.set_xlim(-1.5, 1.8)
    ax.set_ylim(-1.5, 1.8)
    ax.set_zlim(0, 1.3)
    ax.set_box_aspect((1, 1, 0.55))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    ax.set_title(
        r"$\mathrm{GA}_2 \subset \mathrm{GL}_3$: афінне в площині z = 1 = лінійне в просторі"
    )
    return spin(fig, frames=48)


@figure(
    f"{NODE}-nacl",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Кристалографія (рис. 2 Вінберга): ґратка кухонної солі NaCl — йони Na⁺ (сині) і Cl⁻ (руді) у вершинах кубічної ґратки, що чергуються. Група симетрії кристала містить перенесення на вектори ґратки й повороти навколо осей куба на кути, кратні π/2; вона й визначає фізичні властивості (наприклад, ізотропію теплопровідності кубічних кристалів).",
)
def nacl(rng: np.random.Generator):
    fig = plt.figure(figsize=(6.6, 6.4))
    ax = fig.add_subplot(projection="3d")
    pts = np.array(list(itertools.product(range(3), repeat=3)), dtype=float)
    kind = pts.sum(axis=1) % 2
    for i, j in itertools.combinations(range(len(pts)), 2):
        if math.isclose(np.linalg.norm(pts[i] - pts[j]), 1.0):
            ax.plot(*np.array([pts[i], pts[j]]).T, color=GREY, lw=0.8)
    ax.scatter(*pts[kind == 0].T, color=BLUE, s=80, depthshade=False, label=r"Na$^+$")
    ax.scatter(*pts[kind == 1].T, color=RUST, s=200, depthshade=False, label=r"Cl$^-$")
    ax.set_box_aspect((1, 1, 1))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    ax.legend(loc="upper left", frameon=False)
    ax.set_title("NaCl: кубічна ґратка", fontsize=12)
    return spin(fig, frames=48)


@figure(
    f"{NODE}-medians",
    node=NODE,
    caption="До задачі 1 нотатки: медіани стандартного трикутника перетинаються в (1/3, 1/3); афінне f переводить середини сторін у середини, медіани — у медіани, тож і в довільному трикутнику медіани перетинаються в образі цієї точки — центроїді (p + q + r)/3.",
)
def medians(rng: np.random.Generator) -> plt.Figure:
    std = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0]])
    tgt = np.array([[-0.5, -0.3], [2.0, 0.2], [0.6, 1.6]])
    f = A.affine_through(std, tgt)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
    for ax, tri in ((axes[0], std), (axes[1], A.apply_hom(f, std))):
        _poly(ax, tri, BLUE, 0.2)
        ax.plot(*np.vstack([tri, tri[:1]]).T, color=BLUE, lw=2)
        mids = (tri + np.roll(tri, -1, axis=0)) / 2
        for j in range(3):
            o = mids[(j + 1) % 3]
            ax.plot([tri[j, 0], o[0]], [tri[j, 1], o[1]], color=RUST, lw=1.4)
        ax.scatter(*tri.mean(axis=0), color=INK, s=40, zorder=5)
        lo, hi = tri.min(axis=0) - 0.3, tri.max(axis=0) + 0.3
        _plain(ax, (lo[0], hi[0]), (lo[1], hi[1]))
    axes[0].set_title("стандартний: центроїд (1/3, 1/3)", fontsize=11)
    axes[1].set_title("образ під f: центроїд (p + q + r)/3", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-velocities",
    node=NODE,
    caption="До задачі 2 нотатки: бусти Лоренца складаються додаванням «швидкостей» a (рапідностей), а фізичні швидкості v = th a — за формулою (u + v)/(1 + uv). Зліва: u ⊕ v для u = 0.6 (суцільна) порівняно з галілеєвим u + v (пунктир); сума ніколи не перевищує 1 = c. Справа: v = th a — рапідність адитивна, швидкість ні.",
)
def velocities(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4))
    v = np.linspace(0, 1, 200)
    ax = axes[0]
    ax.plot(
        v,
        [A.add_velocities(0.6, x) for x in v],
        color=BLUE,
        lw=2.2,
        label="Лоренц: (u + v)/(1 + uv)",
    )
    ax.plot(v, 0.6 + v, color=RUST, lw=1.8, ls="--", label="Галілей: u + v")
    ax.axhline(1, color=INK, lw=0.8)
    ax.scatter([0.6], [15 / 17], color=INK, zorder=5)
    ax.annotate(r"$0.6 \oplus 0.6 = 15/17$", (0.6, 15 / 17), (0.62, 0.62), fontsize=10)
    ax.set_xlabel("v (у частках c)")
    ax.set_ylabel(r"$u \oplus v$, u = 0.6")
    ax.legend(frameon=False, fontsize=9)
    ax = axes[1]
    a = np.linspace(-3, 3, 200)
    ax.plot(a, np.tanh(a), color=GREEN, lw=2.2)
    ax.axhline(1, color=INK, lw=0.8, ls=":")
    ax.axhline(-1, color=INK, lw=0.8, ls=":")
    ax.set_xlabel("рапідність a")
    ax.set_ylabel("v = th a")
    for axx in axes:
        axx.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-ellipse-triangle",
    node=NODE,
    caption="До задачі 3 нотатки: найбільший трикутник, вписаний в еліпс x²/a² + y²/b² = 1, — образ правильного трикутника, вписаного в одиничне коло, під diag(a, b). Афінне перетворення множить усі площі на det = ab і переводить вписані трикутники у вписані, тож максимум — 3√3/4 · ab. Пунктир — інший вписаний трикутник і його прообраз: площі в тій самій пропорції.",
)
def ellipse_triangle(rng: np.random.Generator) -> plt.Figure:
    a, b = 2.0, 1.0
    th = np.linspace(0, 2 * np.pi, 200)
    eq = np.array(
        [[math.cos(t), math.sin(t)] for t in (0.3, 0.3 + 2 * math.pi / 3, 0.3 + 4 * math.pi / 3)]
    )
    other = np.array([[math.cos(t), math.sin(t)] for t in (1.0, 2.2, 4.9)])
    m = A.affine_hom(np.diag([a, b]), [0, 0])
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    for ax, mat, ttl in (
        (axes[0], A.affine_hom(np.eye(2), [0, 0]), "коло"),
        (axes[1], m, "еліпс = diag(a, b)·коло"),
    ):
        c = A.apply_hom(mat, np.column_stack([np.cos(th), np.sin(th)]))
        ax.plot(c[:, 0], c[:, 1], color=GREEN, lw=2)
        t1, t2 = A.apply_hom(mat, eq), A.apply_hom(mat, other)
        _poly(ax, t1, BLUE, 0.35)
        ax.plot(*np.vstack([t1, t1[:1]]).T, color=BLUE, lw=2)
        ax.plot(*np.vstack([t2, t2[:1]]).T, color=RUST, lw=1.5, ls="--")
        s1, s2 = abs(A.signed_area(*t1)), abs(A.signed_area(*t2))
        ax.set_title(f"{ttl}: площі {s1:.3f} і {s2:.3f}", fontsize=11)
        _plain(ax, (-2.3, 2.3), (-1.3, 1.3))
    fig.tight_layout()
    return fig
