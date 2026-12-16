"""Гл. 4 §1 Вінберга — групи: добуток підстановок, таблиці Келі (група Клейна, S₃, задача 2),
O₂ — повороти й відбиття, дві компоненти O₂ ⊂ ℝ⁴ (обертова проєкція), Dₙ, гомеоморфізми відрізка,
Sym f для «квадратних» многочленів, композиція відбиттів."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

from mathkit.core import groups as G
from mathkit.core.mvpoly import mv
from mathkit.core.structures import Magma, isomorphisms
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.04.01"
GREY = "#bbbbbb"
SIX = ListedColormap([BLUE, RUST, GREEN, PURPLE, GOLD, "#8c8c8c"])

# Несиметрична «прапорцева» фігура: показує і поворот, і відбиття (у літери F немає симетрій).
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


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _plain(ax, lim=1.6):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")


def _flag(ax, m=np.eye(2), color=BLUE, alpha=0.85, shift=(0.0, 0.0), scale=1.0):
    pts = (FLAG * scale) @ np.asarray(m).T + np.asarray(shift)
    ax.fill(pts[:, 0], pts[:, 1], color=color, alpha=alpha, lw=0)


def _table(ax, m: Magma, order, title, labels=None):
    mat = np.array(m.matrix(order))
    ax.imshow(mat, cmap=SIX, vmin=0, vmax=5, alpha=0.8)
    labels = labels or [str(x) for x in order]
    for i in range(len(order)):
        for j in range(len(order)):
            ax.text(j, i, labels[mat[i, j]], ha="center", va="center", color="white", fontsize=12)
    ax.set_xticks(range(len(order)), labels)
    ax.set_yticks(range(len(order)), labels)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(title, pad=24)


@figure(
    f"{NODE}-perm-product",
    node=NODE,
    caption="Приклад 1: добуток підстановок σ = (1234 / 3412) і τ = (1234 / 4321). Добуток στ — це композиція: спершу τ (нижній ярус стрілок), потім σ (верхній). Ліворуч простежуємо кожне число знизу вгору: 1 → 4 → 2, 2 → 3 → 1, 3 → 2 → 4, 4 → 1 → 3. Праворуч — результат στ = (1234 / 2143). Вінберг переписує σ зі стовпчиками в порядку 4, 3, 2, 1 — тоді верхній рядок σ збігається з нижнім рядком τ, і добуток читається «наскрізь».",
)
def perm_product(rng: np.random.Generator) -> plt.Figure:
    s = G.two_row((1, 2, 3, 4), (3, 4, 1, 2))
    t = G.two_row((1, 2, 3, 4), (4, 3, 2, 1))
    st = G.mul(s, t)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.6), gridspec_kw={"width_ratios": [1.25, 1]})
    cols = [BLUE, RUST, GREEN, PURPLE]
    for ax, levels, maps, names in (
        (a1, (0, 1, 2), (t, s), ("τ", "σ")),
        (a2, (0, 2), (st,), ("στ",)),
    ):
        for lv in levels:
            for k in range(4):
                ax.plot(k, lv, "o", color=INK, ms=7, zorder=3)
                ax.text(k - 0.17, lv + 0.05, str(k + 1), fontsize=12, ha="right")
        for i in range(4):
            x = i
            for (lo, hi), p in zip(_pairs(levels), maps, strict=True):
                ax.annotate(
                    "",
                    xy=(p[x], hi),
                    xytext=(x, lo),
                    arrowprops={
                        "arrowstyle": "-|>",
                        "color": cols[i],
                        "lw": 1.8,
                        "shrinkA": 6,
                        "shrinkB": 6,
                    },
                )
                x = p[x]
        for (lo, hi), nm in zip(_pairs(levels), names, strict=True):
            ax.text(3.55, (lo + hi) / 2, nm, fontsize=15, va="center")
        ax.set_xlim(-0.6, 4)
        ax.set_ylim(-0.3, max(levels) + 0.3)
        ax.axis("off")
    a1.set_title("спершу τ, потім σ")
    a2.set_title("στ = (1234 / 2143)")
    return fig


def _pairs(levels):
    return list(itertools.pairwise(levels))


@figure(
    f"{NODE}-cayley",
    node=NODE,
    caption="Таблиці Келі (рядок — лівий множник). Ліворуч група Клейна з прикладу 7: таблиця симетрична відносно діагоналі (група абелева), на діагоналі лише e (кожен елемент сам собі обернений). Праворуч S₃ (σ — підстановка в однорядковому записі образів 1, 2, 3): таблиця несиметрична, бо S₃ неабелева, і це найменша неабелева група. В обох таблицях кожен рядок і стовпчик — перестановка елементів: рівняння ax = b і xa = b мають єдині розв'язки a⁻¹b і ba⁻¹.",
)
def cayley(rng: np.random.Generator) -> plt.Figure:
    els = "eabc"
    rows = {"e": "eabc", "a": "aecb", "b": "bcea", "c": "cbae"}
    klein = Magma(tuple(els), {(x, y): rows[x][els.index(y)] for x in els for y in els})
    order = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (1, 0, 2), (0, 2, 1), (2, 1, 0)]
    s3 = Magma.of(order, G.mul)
    lab = ["".join(str(i + 1) for i in p) for p in order]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 5.4), gridspec_kw={"width_ratios": [1, 1.4]})
    _table(a1, klein, list(els), "група Клейна V₄ (абелева)")
    _table(a2, s3, order, "S₃ (неабелева)", lab)
    return fig


@figure(
    f"{NODE}-o2",
    node=NODE,
    caption="Рис. 1 Вінберга, переказ. Рух площини, що лишає на місці початок o, задається образами f₁, f₂ базисних векторів e₁, e₂ — ортонормованою парою. Ліворуч пара орієнтована додатно: це поворот на кут α, матриця (3), det = 1. Праворуч — від'ємно: це відбиття відносно прямої l під кутом α/2, матриця (4), det = −1. Несиметричний «прапорець» показує різницю: поворот зберігає орієнтацію фігури, відбиття — дзеркалить.",
)
def o2_actions(rng: np.random.Generator) -> plt.Figure:
    al = 1.0
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    for ax, det, title in (
        (axes[0], 1, "поворот: (3), det = 1"),
        (axes[1], -1, "відбиття: (4), det = −1"),
    ):
        m = G.o2(al, det)
        _plain(ax, 1.5)
        ax.axhline(0, color=GREY, lw=0.8)
        ax.axvline(0, color=GREY, lw=0.8)
        _flag(ax, np.eye(2), GREY, 0.45, scale=0.9)
        _flag(ax, m, BLUE if det == 1 else RUST, 0.8, scale=0.9)
        for v, nm, c in (((1, 0), "e₁", INK), ((0, 1), "e₂", INK)):
            ax.annotate(
                "", xy=v, xytext=(0, 0), arrowprops={"arrowstyle": "-|>", "color": c, "lw": 1.5}
            )
            ax.text(v[0] + 0.04, v[1] + 0.04, nm, fontsize=12)
        for k, nm in ((0, "f₁"), (1, "f₂")):
            v = m[:, k]
            ax.annotate(
                "", xy=v, xytext=(0, 0), arrowprops={"arrowstyle": "-|>", "color": GREEN, "lw": 2}
            )
            ax.text(v[0] * 1.12, v[1] * 1.12, nm, fontsize=12, color=GREEN)
        if det == -1:
            u = np.array([math.cos(al / 2), math.sin(al / 2)])
            ax.plot([-1.5 * u[0], 1.5 * u[0]], [-1.5 * u[1], 1.5 * u[1]], "--", color=PURPLE)
            ax.text(1.35 * u[0], 1.35 * u[1] + 0.08, "l", fontsize=13, color=PURPLE)
        ax.set_title(title)
    return fig


def _o2_projection() -> np.ndarray:
    """Лінійна проєкція ℝ⁴ → ℝ³, під якою обидва кола O₂ лишаються неперетинними."""
    p = np.array([[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
    p[0, 3] = 0.45
    p[1, 2] = -0.35
    p[2, 1] = 0.3
    return p


@figure(
    f"{NODE}-o2-components",
    node=NODE,
    kind="webp",
    fps=12,
    caption="O₂ як множина в ℝ⁴: матриця (a b; c d) — точка (a, b, c, d). Умови (2) вирізають два кола на сфері радіуса √2. Синє коло — повороти (3) (det = 1, підгрупа SO₂, містить E — чорна точка). Руде — відбиття (4) (det = −1, не підгрупа: немає E, а добуток двох відбиттів — поворот). Показано лінійну проєкцію ℝ⁴ → ℝ³, під якою кола не злипаються, і камера обертається, щоб це було видно. Неперервна функція det набуває лише значень ±1, тому неперервно перейти від повороту до відбиття не можна: O₂ має дві компоненти зв'язності.",
)
def o2_components(rng: np.random.Generator):
    t = np.linspace(0, 2 * np.pi, 300)
    proj = _o2_projection()
    fig = plt.figure(figsize=(7, 6.4))
    ax = fig.add_subplot(projection="3d")
    for det, col, nm in ((1, BLUE, "повороти, det = 1"), (-1, RUST, "відбиття, det = −1")):
        pts = np.array([G.o2(a, det).reshape(-1) for a in t]) @ proj.T
        ax.plot(*pts.T, color=col, lw=2.6, label=nm)
        marks = np.array([G.o2(a, det).reshape(-1) for a in np.arange(6) * np.pi / 3]) @ proj.T
        ax.scatter(*marks.T, color=col, s=18)
    e = np.eye(2).reshape(-1) @ proj.T
    ax.scatter(*e, color=INK, s=60, zorder=5)
    ax.text(*(e + 0.08), "E", fontsize=13)
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.set_zlim(-1.4, 1.4)
    ax.set_box_aspect((1, 1, 1))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    ax.legend(loc="upper left", frameon=False)
    ax.set_title(r"$\mathrm{O}_2 \subset \mathbb{R}^4$: дві компоненти (проєкція в $\mathbb{R}^3$)")
    return spin(fig, frames=48)


@figure(
    f"{NODE}-dihedral",
    node=NODE,
    caption="Приклад 11: група діедра D₄ — симетрії квадрата, 2·4 = 8 рухів. Верхній ряд — повороти на 0, π/2, π, 3π/2; нижній — відбиття відносно двох діагоналей і двох серединних перпендикулярів (пунктир). Сірий прапорець — вихідне положення, кольоровий — образ. Під кожним рухом — підстановка вершин 1, 2, 3, 4: так Dₙ стає підгрупою Sₙ порядку 2n (для n = 4 це 8 з 24).",
)
def dihedral(rng: np.random.Generator) -> plt.Figure:
    n = 4
    verts = np.array(
        [[math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)] for k in range(n)]
    )
    fig, axes = plt.subplots(2, n, figsize=(12, 6.4))
    for row, det in enumerate((1, -1)):
        for k in range(n):
            ax = axes[row, k]
            m = G.o2(2 * math.pi * k / n, det)
            _plain(ax, 1.35)
            ax.fill(*np.vstack([verts, verts[:1]]).T, color="#f2f2f2", ec=GREY)
            for i, v in enumerate(verts):
                ax.text(*(1.18 * v), str(i + 1), ha="center", va="center", fontsize=11)
            _flag(ax, np.eye(2), GREY, 0.5, shift=(0.12, 0.08), scale=0.45)
            _flag(
                ax, m, BLUE if det == 1 else RUST, 0.8, shift=m @ np.array([0.12, 0.08]), scale=0.45
            )
            img = verts @ m.T
            perm = [int(np.argmin(np.linalg.norm(verts - w, axis=1))) + 1 for w in img]
            if det == -1:
                u = np.array([math.cos(math.pi * k / n), math.sin(math.pi * k / n)])
                ax.plot(
                    [-1.3 * u[0], 1.3 * u[0]], [-1.3 * u[1], 1.3 * u[1]], "--", color=PURPLE, lw=1
                )
                nm = f"відбиття {k}·π/{n}"
            else:
                nm = f"поворот {k}·π/2" if k else "id"
            ax.set_title(f"{nm}\n(1234 / {''.join(map(str, perm))})", fontsize=10)
    return fig


@figure(
    f"{NODE}-homeomorphisms",
    node=NODE,
    caption="Задача 1 Вінберга: зростаючі неперервні f: [0, 1] → [0, 1] з f(0) = 0, f(1) = 1 утворюють групу перетворень відрізка. Композиція f∘g знову така (зелена), обернена f⁻¹ — дзеркальний образ графіка f відносно діагоналі (пунктир). Без неперервності чи строгої монотонності властивість зламається: функція зі стрибком не сюр'єктивна, а нестрого зростаюча — не ін'єктивна. Такі «перепараметризації часу» — групою — шукає динамічне програмування в алгоритмі DTW (вирівнювання часових рядів).",
)
def homeomorphisms(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(0, 1, 801)
    f = x**2
    g = (np.exp(3 * x) - 1) / (np.exp(3) - 1)
    fig, ax = plt.subplots(figsize=(6.4, 6))
    ax.plot(x, x, color=GREY, lw=1, label="id")
    ax.plot(x, f, color=BLUE, lw=2, label="f(x) = x²")
    ax.plot(x, g, color=RUST, lw=2, label=r"$g(x) = (e^{3x} - 1)/(e^3 - 1)$")
    ax.plot(x, G.compose_on_grid(f, g, x), color=GREEN, lw=2, label=r"$f\circ g$")
    ax.plot(x, G.monotone_inverse(f, x), "--", color=BLUE, lw=1.6, label=r"$f^{-1}(x) = \sqrt{x}$")
    ax.set_aspect("equal")
    _spines(ax)
    ax.legend(frameon=False, loc="upper left")
    ax.set_title("група гомеоморфізмів [0, 1], що зберігають кінці")
    return fig


@figure(
    f"{NODE}-table-iso",
    node=NODE,
    caption="Задача 1 (задача 2 Вінберга). Ліворуч — таблиця множення на {А, Б, В, Г, Д, Е} зі с. 158, клітинки пофарбовано за значенням. Праворуч — таблиця S₃, де кожна підстановка стоїть на місці свого прообразу при знайденому ізоморфізмі: Е ↦ id, Б, Г ↦ 3-цикли, А, В, Д ↦ транспозиції. Візерунки кольорів збігаються клітинка в клітинку — це і є ізоморфізм. Таких ізоморфізмів рівно 6 = |Aut S₃|.",
)
def table_iso(rng: np.random.Generator) -> plt.Figure:
    m = Magma(tuple(G.PROBLEM2_ELEMENTS), G.problem2_table())
    s3 = Magma.of(G.symmetric_group(3), G.mul)
    iso = isomorphisms(m, s3)[0]
    order = list("ЕБГАВД")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5.6))
    _table(a1, m, order, "таблиця Вінберга (задача 2)")
    perms = [iso[x] for x in order]
    _table(
        a2, s3, perms, "S₃ після перейменування", ["".join(str(i + 1) for i in p) for p in perms]
    )
    return fig


@figure(
    f"{NODE}-sym-square",
    node=NODE,
    caption="Задача 2. Многочлен — граф на вершинах 1–4: кожен моном xᵢxⱼ — ребро. Sym f — підстановки, що переводять граф у себе (його автоморфізми). Ліворуч f = x₁x₂ + x₂x₃ + x₃x₄ + x₄x₁ — цикл, тобто квадрат 1-2-3-4, і Sym f = D₄. Праворуч приклад 8 Вінберга: x₁x₂ + x₃x₄ — дві «діагоналі» квадрата 1-3-2-4. Автоморфізми того самого квадрата зберігають і його діагоналі, тож Sym f — знову D₄, але інша копія в S₄: спряжена першій перейменуванням 2 ↔ 3. Спільні в цих двох копій 4 елементи.",
)
def sym_square(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    pos_c = {0: (-1, 1), 1: (1, 1), 2: (1, -1), 3: (-1, -1)}
    pos_f = {0: (-1, 1), 2: (1, 1), 1: (1, -1), 3: (-1, -1)}
    cyc_edges = [(k, (k + 1) % 4) for k in range(4)]
    for ax, pos, edges, ghost, title in (
        (axes[0], pos_c, cyc_edges, [], "x₁x₂ + x₂x₃ + x₃x₄ + x₄x₁: квадрат 1-2-3-4"),
        (
            axes[1],
            pos_f,
            [(0, 1), (2, 3)],
            [(0, 2), (2, 1), (1, 3), (3, 0)],
            "x₁x₂ + x₃x₄: діагоналі квадрата 1-3-2-4",
        ),
    ):
        for i, j in ghost:
            ax.plot(*zip(pos[i], pos[j], strict=True), ":", color=GREY, lw=1.5)
        for i, j in edges:
            ax.plot(*zip(pos[i], pos[j], strict=True), color=BLUE, lw=3)
        for k, (x, y) in pos.items():
            ax.plot(x, y, "o", color=RUST, ms=22, zorder=3)
            ax.text(
                x, y, str(k + 1), color="white", ha="center", va="center", fontsize=13, zorder=4
            )
        _plain(ax, 1.5)
        ax.set_title(title, fontsize=11)
    f1 = mv([(1, tuple(int(i in e) for i in range(4))) for e in cyc_edges])
    f2 = mv([(1, (1, 1, 0, 0)), (1, (0, 0, 1, 1))])
    axes[0].text(0, -1.45, f"|Sym f| = {len(G.poly_stabilizer(f1, 4))}", ha="center")
    axes[1].text(0, -1.45, f"|Sym f| = {len(G.poly_stabilizer(f2, 4))}", ha="center")
    return fig


@figure(
    f"{NODE}-reflections",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Задача 3. Відбиття S_γ відносно нерухомої прямої під кутом γ (сіра), потім S_β відносно прямої під кутом β, що обертається (фіолетова). Сірий прапорець — вихідний, рудий — після S_γ (дзеркальний), синій — після S_β S_γ: знову «прямий», тобто це поворот. Кут повороту 2(β − γ): коли пряма β проходить кут π, синій прапорець робить повний оберт 2π. Звідси кожен поворот — добуток двох відбиттів, і O₂ породжується відбиттями.",
)
def reflections(rng: np.random.Generator):
    gamma = 0.25
    frames = 48
    fig, ax = plt.subplots(figsize=(6.2, 6.2))

    def draw(k):
        ax.clear()
        _plain(ax, 1.6)
        beta = gamma + math.pi * k / frames
        for ang, col in ((gamma, GREY), (beta, PURPLE)):
            u = np.array([math.cos(ang), math.sin(ang)])
            ax.plot([-1.6 * u[0], 1.6 * u[0]], [-1.6 * u[1], 1.6 * u[1]], "-", color=col, lw=1.4)
        sg, sb = G.o2(2 * gamma, -1), G.o2(2 * beta, -1)
        off = np.array([0.35, 0.15])
        _flag(ax, np.eye(2), GREY, 0.5, shift=off, scale=0.6)
        _flag(ax, sg, RUST, 0.6, shift=sg @ off, scale=0.6)
        _flag(ax, sb @ sg, BLUE, 0.8, shift=sb @ sg @ off, scale=0.6)
        ax.set_title(
            f"β − γ = {math.degrees(beta - gamma):5.1f}°,  поворот на 2(β − γ) = {math.degrees(2 * (beta - gamma)):5.1f}°",
            fontsize=11,
        )
        return []

    return FuncAnimation(fig, draw, frames=frames, blit=False)
