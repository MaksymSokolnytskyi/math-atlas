"""Гл. 2 §4 Вінберга — визначники: орієнтована площа й об'єм, зсув не змінює площі (пропозиція 2),
схема трикутників (рис. 2), інверсії як перетини, лінійне відображення масштабує площу в |det| разів
(теорема 6), n! проти n³, Вандермонд, задачі: LU, x/a-матриця, формула шнурівки."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import determinants as D
from mathkit.core import gauss as G
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.02.04"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _arrow(ax, v, col, label, origin=(0, 0)):
    ax.annotate(
        "",
        xy=(origin[0] + v[0], origin[1] + v[1]),
        xytext=origin,
        arrowprops={"arrowstyle": "-|>", "color": col, "lw": 2},
    )
    ax.text(origin[0] + v[0] * 1.06, origin[1] + v[1] * 1.06 + 0.08, label, color=col, fontsize=12)


def _para(ax, a1, a2, col, alpha=0.25):
    pts = np.array([[0, 0], a1, np.add(a1, a2), a2])
    ax.add_patch(Polygon(pts, closed=True, fc=col, ec=col, alpha=alpha, lw=1.2))


@figure(
    f"{NODE}-area",
    node=NODE,
    caption="Орієнтована площа. Зліва: area(a₁, a₂) = |a₁|·h₂, де h₂ — проєкція a₂ на нормаль до a₁; вона лінійна за a₂. Звідси білінійність. У центрі: поміняли аргументи місцями — обхід за годинниковою стрілкою, знак «−». Справа: a₂ = a₁ — паралелограм вироджується, площа 0. Три властивості разом із area(e₁, e₂) = 1 однозначно дають a₁₁a₂₂ − a₁₂a₂₁.",
)
def area(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
    a1, a2 = np.array([2.0, 0.5]), np.array([0.7, 1.6])
    ax = axes[0]
    _para(ax, a1, a2, BLUE)
    _arrow(ax, a1, BLUE, "$a_1$")
    _arrow(ax, a2, BLUE, "$a_2$")
    n = np.array([-a1[1], a1[0]]) / np.linalg.norm(a1)
    h = a2 @ n
    foot = a2 - h * n
    ax.plot([foot[0], a2[0]], [foot[1], a2[1]], color=RUST, ls="--", lw=1.5)
    ax.text(foot[0] + 0.1, (foot[1] + a2[1]) / 2, "$h_2$", color=RUST, fontsize=12)
    ax.set_title(f"det = {a1[0] * a2[1] - a1[1] * a2[0]:.2f} > 0")
    ax = axes[1]
    _para(ax, a2, a1, RUST)
    _arrow(ax, a2, RUST, "перший")
    _arrow(ax, a1, RUST, "другий")
    ax.annotate(
        "",
        xy=(0.9, 0.25),
        xytext=(0.3, 0.75),
        arrowprops={"arrowstyle": "->", "color": INK, "connectionstyle": "arc3,rad=0.4"},
    )
    ax.set_title("area($a_2, a_1$) = −area($a_1, a_2$)")
    ax = axes[2]
    _arrow(ax, a1, GREEN, "$a_1 = a_2$")
    ax.set_title("area($a, a$) = 0")
    for ax in axes:
        ax.set(xlim=(-0.4, 3.2), ylim=(-0.4, 2.5), aspect="equal")
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-shear",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Пропозиція 2 геометрично. Додаємо до a₂ кратне a₁: a₂ ↦ a₂ + c·a₁. Вершина ковзає паралельно основі, висота не змінюється — площа (визначник) стала. На цьому стоїть обчислення визначника методом Гаусса: перетворення типу 1 — це зсуви, які не змінюють об'єму.",
)
def shear(rng: np.random.Generator) -> FuncAnimation:
    a1, a2 = np.array([2.0, 0.0]), np.array([0.5, 1.4])
    cs = np.concatenate(
        [np.linspace(0, 1.2, 30), np.linspace(1.2, -1.2, 60), np.linspace(-1.2, 0, 30)]
    )
    fig, ax = plt.subplots(figsize=(6, 3.4))

    def update(k):
        ax.clear()
        c = cs[k]
        b = a2 + c * a1
        _para(ax, a1, b, BLUE)
        _arrow(ax, a1, BLUE, "$a_1$")
        _arrow(ax, b, RUST, f"$a_2 + ({c:+.1f})a_1$")
        ax.axhline(a2[1], color="#bbbbbb", ls=":", lw=1)
        ax.set(xlim=(-3, 5.5), ylim=(-0.3, 2.2), aspect="equal")
        _spines(ax)
        ax.set_title(f"det = {a1[0] * b[1] - a1[1] * b[0]:.2f}")

    return FuncAnimation(fig, update, frames=len(cs), blit=False)


@figure(
    f"{NODE}-sarrus",
    node=NODE,
    caption="Рис. 2 Вінберга: які з 3! = 6 добутків визначника 3-го порядку беруться з «+» (головна діагональ і два «трикутники», паралельні їй), а які з «−» (побічна діагональ і її «трикутники»). Кожен добуток бере рівно по одному елементу з кожного рядка й стовпця — це перестановка. Знак — її парність.",
)
def sarrus(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.2))
    for ax, sgn, col in ((axes[0], 1, BLUE), (axes[1], -1, RUST)):
        perms = [p for p in itertools.permutations(range(3)) if D.sign(p) == sgn]
        for i, j in itertools.product(range(3), repeat=2):
            ax.plot(j, -i, "o", color="#cccccc", ms=26, zorder=1)
            ax.text(
                j, -i, f"$a_{{{i + 1}{j + 1}}}$", ha="center", va="center", fontsize=11, zorder=3
            )
        for t, p in enumerate(perms):
            pts = np.array([[p[i], -i] for i in range(3)], float)
            off = (t - 1) * 0.06
            ax.add_patch(
                Polygon(
                    pts + off, closed=True, fill=False, ec=[col, GREEN, PURPLE][t], lw=2, zorder=2
                )
            )
        ax.set(xlim=(-0.6, 2.6), ylim=(-2.6, 0.6), aspect="equal")
        ax.axis("off")
        ax.set_title("знак +  (парні перестановки)" if sgn > 0 else "знак −  (непарні)")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-inversions",
    node=NODE,
    caption="Інверсії як перетини. Перестановка (k₁, …, kₙ) — це з'єднання числа kᵢ зверху з позицією i знизу. Пара утворює інверсію ⇔ її лінії перетинаються, тож sgn = (−1)^{кількість перетинів}. Транспозиція сусідів додає чи прибирає рівно один перетин (пропозиція 1). Справа — повне обернення (n, …, 1): перетинаються всі C²ₙ пар.",
)
def inversions(rng: np.random.Generator) -> plt.Figure:
    perms = [(2, 3, 1), (1, 3, 2), (3, 1, 4, 2), (5, 4, 3, 2, 1)]
    fig, axes = plt.subplots(1, len(perms), figsize=(12, 3.4))
    for ax, p in zip(axes, perms, strict=True):
        n = len(p)
        for i, k in enumerate(p):
            ax.plot([k - 1, i], [1, 0], color=BLUE, lw=2)
            ax.text(k - 1, 1.08, str(k), ha="center", fontsize=12)
            ax.text(i, -0.15, str(i + 1), ha="center", fontsize=10, color="#888888")
        ax.set(xlim=(-0.5, n - 0.5), ylim=(-0.3, 1.25))
        ax.axis("off")
        inv = D.inversions(p)
        ax.set_title(f"{p}: {inv} інв., sgn = {D.sign(p):+d}", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-linear-map",
    node=NODE,
    caption="Визначник як коефіцієнт зміни площі. Лінійне відображення x ↦ Ax переводить одиничний квадрат у паралелограм на стовпцях A, і будь-яку фігуру — у фігуру з площею |det A|·площа. Знак det показує, чи зберігається орієнтація (зліва — так, у центрі — дзеркало). При det = 0 площина сплющується в пряму. Теорема 6: композиція масштабує площу в det A·det B разів.",
)
def linear_map(rng: np.random.Generator) -> plt.Figure:
    t = np.linspace(0, 2 * np.pi, 200)
    smile = np.c_[0.35 * np.cos(t) + 0.5, 0.35 * np.sin(t) + 0.5]
    flag = np.array([[0.2, 0.2], [0.2, 0.85], [0.6, 0.7], [0.2, 0.55]])
    mats = [
        (np.array([[1.5, 0.6], [0.3, 1.1]]), "det > 0"),
        (np.array([[0.4, 1.3], [1.2, 0.2]]), "det < 0: дзеркало"),
        (np.array([[1.0, 2.0], [0.5, 1.0]]), "det = 0"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
    for ax, (a, title) in zip(axes, mats, strict=True):
        ax.add_patch(Polygon(sq, fc="#eeeeee", ec="#aaaaaa", lw=1))
        ax.plot(*flag.T, color="#aaaaaa", lw=1)
        ax.add_patch(Polygon(sq @ a.T, fc=BLUE, alpha=0.25, ec=BLUE, lw=1.5))
        ax.plot(*(smile @ a.T).T, color=BLUE, lw=1)
        ax.fill(*(flag @ a.T).T, color=RUST, alpha=0.8)
        ax.set_title(f"{title}   det = {np.linalg.det(a):.2f}")
        ax.set(xlim=(-0.3, 3.2), ylim=(-0.3, 2.4), aspect="equal")
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-volume",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Орієнтований об'єм паралелепіпеда — визначник 3-го порядку. Зліва: три незалежні вектори, V = |det A| > 0. Справа: a₃ лежить у площині a₁, a₂ — паралелепіпед сплющений, det = 0 (при обертанні видно, що він плоский). Це і є теорема 2 в ℝ³: вектори незалежні ⇔ det ≠ 0.",
)
def volume(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(10, 4.6))
    a1, a2 = np.array([1.0, 0.2, 0.0]), np.array([0.3, 1.0, 0.1])
    for k, a3 in enumerate([np.array([0.2, 0.3, 1.0]), 0.6 * a1 + 0.7 * a2]):
        ax = fig.add_subplot(1, 2, k + 1, projection="3d")
        o = np.zeros(3)
        verts = [o, a1, a1 + a2, a2, a3, a1 + a3, a1 + a2 + a3, a2 + a3]
        faces = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6], [1, 2, 6, 5], [0, 3, 7, 4]]
        col = BLUE if k == 0 else RUST
        ax.add_collection3d(
            Poly3DCollection(
                [[verts[i] for i in f] for f in faces], fc=col, alpha=0.15, ec=col, lw=0.8
            )
        )
        for v, lab in zip((a1, a2, a3), ("$a_1$", "$a_2$", "$a_3$"), strict=True):
            ax.quiver(0, 0, 0, *v, color=INK, lw=1.8, arrow_length_ratio=0.12)
            ax.text(*(v * 1.12), lab, fontsize=12)
        det = np.linalg.det(np.array([a1, a2, a3]))
        ax.set_title(f"det = {det:.2f}")
        ax.set(xlim=(0, 1.9), ylim=(0, 1.9), zlim=(0, 1.3))
        ax.view_init(22, -55)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_zticks([])
    fig.tight_layout()
    return spin(fig, frames=48)


@figure(
    f"{NODE}-cost",
    node=NODE,
    caption="Чому формулою (12) не рахують. Формула має n! доданків, тобто n!·(n − 1) множень. Метод Гаусса (пропозиції 2–3) — близько n³/3. Уже при n = 20 різниця — 18 порядків: 20! ≈ 2.4·10¹⁸ проти ~2700. Формула (12) — означення й інструмент доведень, а не алгоритм.",
)
def cost(rng: np.random.Generator) -> plt.Figure:
    ns = np.arange(1, 26)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.semilogy(
        ns,
        [max(D.leibniz_cost(int(n)), 1) for n in ns],
        "o-",
        color=RUST,
        label="формула (12): n!(n−1)",
    )
    ax.semilogy(
        ns, [max(G.gauss_flops(int(n)) + n, 1) for n in ns], "o-", color=BLUE, label="Гаусс: ≈ n³/3"
    )
    ax.axhline(1e15, color="#bbbbbb", ls=":")
    ax.text(1.5, 2e15, "≈ доба на 10¹⁰ оп./с", color="#888888", fontsize=9)
    ax.set(xlabel="n", ylabel="множень")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-vandermonde",
    node=NODE,
    caption="Визначник Вандермонда (13) і інтерполяція. Многочлен степеня < n через n точок існує і єдиний ⇔ V(x₁, …, xₙ) = Π(xᵢ − xⱼ) ≠ 0 ⇔ вузли різні. Зліва — інтерполянт через 5 точок. Справа — log₁₀|V| для рівномірних вузлів на [0, 1] спадає як exp(−cn²), і чебишовські вузли майже не рятують. Мала величина V ще не означає поганої обумовленості, але тут обумовленість матриці Вандермонда справді росте експоненційно. Тому степеневий базис у чисельній інтерполяції не беруть: використовують ортогональні многочлени або барицентричну форму.",
)
def vandermonde(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    xs = np.array([-1.0, -0.4, 0.1, 0.6, 1.0])
    ys = np.array([0.5, -0.3, 0.8, 0.2, 1.0])
    c = np.linalg.solve(np.vander(xs, increasing=True), ys)
    t = np.linspace(-1.1, 1.1, 300)
    ax = axes[0]
    ax.plot(t, np.polyval(c[::-1], t), color=BLUE)
    ax.plot(xs, ys, "o", color=RUST, ms=8)
    ax.set_title(f"V = {D.vandermonde_product(xs.tolist()):.3g} ≠ 0: єдиний інтерполянт")
    _spines(ax)
    ax = axes[1]
    ns = np.arange(2, 21)
    logv = []
    for n in ns:
        nodes = np.linspace(0, 1, n)
        logv.append(sum(np.log10(nodes[i] - nodes[j]) for i in range(n) for j in range(i)))
    cheb = []
    for n in ns:
        nodes = 0.5 - 0.5 * np.cos((2 * np.arange(n) + 1) * np.pi / (2 * n))
        nodes.sort()
        cheb.append(sum(np.log10(nodes[i] - nodes[j]) for i in range(n) for j in range(i)))
    ax.plot(ns, logv, "o-", color=RUST, label="рівномірні вузли")
    ax.plot(ns, cheb, "o-", color=GREEN, label="вузли Чебишова")
    ax.set(xlabel="n", ylabel=r"$\log_{10} V(x_1, \dots, x_n)$")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-lu",
    node=NODE,
    caption="Задача 1: A = UB без перестановок. До кожного рядка додаємо комбінацію попередніх. Це можливо, поки на k-му кроці в позиції (k, k) стоїть ненуль. Цей елемент — відношення кутових мінорів Δₖ/Δₖ₋₁. Зліва — множники в U (нижня трикутна з одиницями), справа — B (верхня трикутна). Добуток діагоналі B до k-го місця дорівнює Δₖ.",
)
def lu(rng: np.random.Generator) -> plt.Figure:
    a = [[2, 1, 1, 0], [4, 3, 3, 1], [8, 7, 9, 5], [6, 7, 9, 8]]
    u, b = D.lu_no_pivot(a)
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.6))
    for ax, m, title, col in (
        (axes[0], G.as_field(a), "A", "#eeeeee"),
        (axes[1], u, "U", "#eef3fa"),
        (axes[2], b, "B", "#fdf3e7"),
    ):
        n = len(m)
        for i, j in itertools.product(range(n), repeat=2):
            v = m[i][j]
            fc = col if v != 0 else "white"
            ax.add_patch(plt.Rectangle((j, -i), 1, -1, fc=fc, ec="#bbbbbb", lw=0.6))
            s = str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
            ax.text(
                j + 0.5,
                -i - 0.5,
                s,
                ha="center",
                va="center",
                fontsize=12,
                color=INK if v != 0 else "#cccccc",
            )
        ax.set(xlim=(0, n), ylim=(-n, 0), aspect="equal")
        ax.axis("off")
        ax.set_title(title, fontsize=13)
    minors = D.leading_minors(a)
    fig.suptitle("кутові мінори Δ = " + ", ".join(str(int(m)) for m in minors), fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-constant-offdiag",
    node=NODE,
    caption="Задача 2: det матриці з x на діагоналі й a поза нею (n = 4, a = 1) — многочлен (x + 3)(x − 1)³. Корінь x = 1 кратності n − 1: матриця має ранг 1, і рангу «бракує» n − 1. Корінь x = −(n − 1)a простий: ядро натягнуте на (1, …, 1). Така матриця — коваріація рівнокорельованих величин.",
)
def constant_offdiag(rng: np.random.Generator) -> plt.Figure:
    n, a = 4, 1.0
    x = np.linspace(-4.5, 2.5, 400)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(x, D.constant_offdiag_det(n, x, a), color=BLUE, lw=2, label="(x + 3)(x − 1)³")
    xs = np.linspace(-4.5, 2.5, 15)
    ax.plot(
        xs,
        [np.linalg.det(np.array(D.constant_offdiag(n, xi, a))) for xi in xs],
        "o",
        color=RUST,
        ms=5,
        label="numpy det",
    )
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    for r, lab in ((-3, "rk 3"), (1, "rk 1")):
        ax.plot(r, 0, "s", color=GREEN, ms=8)
        ax.annotate(
            lab, (r, 0), (r + 0.2, 25), color=GREEN, arrowprops={"arrowstyle": "-", "color": GREEN}
        )
    ax.set(xlabel="x", ylabel="det", ylim=(-80, 120))
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-shoelace",
    node=NODE,
    caption="Задача 3: формула шнурівки. Площа многокутника — сума орієнтованих площ трикутників (O, vᵢ, vᵢ₊₁), тобто ½ Σ det(vᵢ, vᵢ₊₁). Трикутники з від'ємною орієнтацією (червоні) віднімаються. Те, що лежить поза многокутником, взаємно скорочується, хоч би де була точка O.",
)
def shoelace(rng: np.random.Generator) -> plt.Figure:
    poly = np.array([[1.0, 0.5], [3.0, 0.2], [3.6, 1.8], [2.4, 1.4], [2.0, 2.8], [0.6, 2.0]])
    o = np.array([0.0, 0.0])
    fig, ax = plt.subplots(figsize=(6, 4.6))
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        s = np.linalg.det(np.array([p - o, q - o]))
        ax.add_patch(
            Polygon(
                [o, p, q],
                fc=BLUE if s > 0 else RUST,
                alpha=0.18,
                ec=BLUE if s > 0 else RUST,
                lw=0.6,
            )
        )
    ax.add_patch(Polygon(poly, fill=False, ec=INK, lw=2))
    ax.plot(*o, "o", color=INK)
    ax.text(o[0] - 0.15, o[1] - 0.25, "O")
    ax.set_title(rf"площа = $\frac{{1}}{{2}}\sum \det(v_i, v_{{i+1}})$ = {D.shoelace(poly):.2f}")
    ax.set(xlim=(-0.4, 4), ylim=(-0.4, 3.1), aspect="equal")
    _spines(ax)
    fig.tight_layout()
    return fig
