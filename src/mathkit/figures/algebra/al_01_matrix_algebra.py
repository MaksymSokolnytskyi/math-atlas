"""Гл. 1 §8 Вінберга — алгебра матриць: «рядок на стовпчик», матриці як перетворення площини
(некомутативність, композиція), матричні одиниці й нільпотенти, порядок множення (ланцюжки,
лінійна увага), степені матриці Фібоначчі."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

from mathkit.core import linear as L
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.01.08"


def _grid(ax, m, n, x0, y0, values, hi_row=None, hi_col=None, hi_cell=None, title=""):
    for i in range(m):
        for j in range(n):
            fc = "white"
            if hi_row is not None and i == hi_row:
                fc = "#c6dbef"
            if hi_col is not None and j == hi_col:
                fc = "#fdd0a2"
            if hi_cell == (i, j):
                fc = "#a1d99b"
            ax.add_patch(Rectangle((x0 + j, y0 - i), 1, -1, fc=fc, ec=INK, lw=0.8))
            ax.text(x0 + j + 0.5, y0 - i - 0.5, str(values[i][j]), ha="center", va="center")
    ax.text(x0 + n / 2, y0 + 0.4, title, ha="center", fontsize=12)


@figure(
    f"{NODE}-row-column",
    node=NODE,
    caption="Приклад 1 Вінберга: c_ik — скалярний добуток i-го рядка A (синій) на k-й стовпчик B (помаранчевий). Тут c₁₂ = 1·(−1) + 0·5 + 2·1 = 1. Добуток означений лише тоді, коли кількість стовпців A дорівнює кількості рядків B: (2 × 3)·(3 × 2) = 2 × 2.",
)
def row_column(rng: np.random.Generator) -> plt.Figure:
    a = [[1, 0, 2], [0, -1, 3]]
    b = [[2, -1], [0, 5], [1, 1]]
    c = L.matmul(a, b)
    fig, ax = plt.subplots(figsize=(9, 3.6))
    _grid(ax, 2, 3, 0, 3, a, hi_row=0, title="$A$")
    ax.text(3.5, 2, "·", fontsize=24, ha="center", va="center")
    _grid(ax, 3, 2, 4, 3.5, b, hi_col=1, title="$B$")
    ax.text(6.6, 2, "=", fontsize=20, ha="center", va="center")
    _grid(ax, 2, 2, 7.2, 3, c, hi_cell=(0, 1), title="$AB$")
    ax.text(0, -0.4, "$c_{12} = 1\\cdot(-1) + 0\\cdot 5 + 2\\cdot 1 = 1$", fontsize=12)
    ax.set(xlim=(-0.5, 9.8), ylim=(-0.8, 4.3), aspect="equal")
    ax.axis("off")
    return fig


def _shape():
    """«Будиночок» з віконцем — несиметрична фігура, щоб було видно відбиття й порядок."""
    house = np.array([[0, 0], [1, 0], [1, 0.8], [0.5, 1.3], [0, 0.8], [0, 0]], float)
    window = np.array([[0.6, 0.3], [0.85, 0.3], [0.85, 0.55], [0.6, 0.55], [0.6, 0.3]])
    return house, window


def _draw_shape(ax, m, color, lw=2.0, alpha=1.0):
    for part in _shape():
        p = part @ np.asarray(m, float).T
        ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, alpha=alpha)


def _plane(ax, lim=2.2):
    ax.axhline(0, color=FAINT, lw=0.6)
    ax.axvline(0, color=FAINT, lw=0.6)
    ax.set(aspect="equal", xlim=(-lim, lim), ylim=(-lim, lim), xticks=[], yticks=[])


@figure(
    f"{NODE}-transformations",
    node=NODE,
    caption="Матриця 2 × 2 — лінійне перетворення площини: стовпці — образи базисних векторів. A — поворот на 90°, B — розтяг уздовж x удвічі. Добуток AB — «спочатку B, потім A» (бо (AB)x = A(Bx)), BA — навпаки. Результати різні: L₂(ℝ) не комутативна. Сірим — вихідна фігура.",
)
def transformations(rng: np.random.Generator) -> plt.Figure:
    a = L.rotation(np.pi / 2)
    b = np.diag([2.0, 1.0])
    fig, axs = plt.subplots(1, 4, figsize=(14, 3.8))
    for ax, m, title, c in [(axs[0], a, "$A$: поворот на $90^\\circ$", BLUE),
                            (axs[1], b, "$B$: розтяг по $x$", GREEN),
                            (axs[2], a @ b, "$AB$: спочатку $B$, потім $A$", RUST),
                            (axs[3], b @ a, "$BA$: спочатку $A$, потім $B$", PURPLE)]:  # fmt: skip
        _plane(ax)
        _draw_shape(ax, np.eye(2), "#bbbbbb", lw=1.2)
        _draw_shape(ax, m, c)
        ax.set_title(title, fontsize=10)
    return fig


@figure(
    f"{NODE}-composition-anim",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Мотивація Вінберга для формули добутку: якщо y = Ax і x = Bz, то y = (AB)z. Добуток матриць — це композиція лінійних перетворень. Анімація: спершу діє зсув B = [[1, 1], [0, 1]], потім поворот A на 60°. Підсумок збігається з одним перетворенням AB (пунктир). Асоціативність (9) — це асоціативність композиції відображень.",
)
def composition_anim(rng: np.random.Generator) -> FuncAnimation:
    b = np.array([[1.0, 1.0], [0.0, 1.0]])
    a = L.rotation(np.pi / 3)
    ab = a @ b
    fig, ax = plt.subplots(figsize=(5.6, 5.4))
    frames = np.r_[np.zeros(6), np.linspace(0, 2, 50), np.full(14, 2.0)]

    def interp(m, t):
        return (1 - t) * np.eye(2) + t * m

    def rot_interp(t):
        return L.rotation(np.pi / 3 * t)

    def update(s):
        ax.clear()
        _plane(ax, 2.4)
        _draw_shape(ax, np.eye(2), "#cccccc", lw=1.2)
        _draw_shape(ax, ab, RUST, lw=1.2, alpha=0.6)
        if s <= 1:
            m, label = interp(b, s), "$B$: зсув"
        else:
            m, label = rot_interp(s - 1) @ b, "$A$: поворот (після $B$)"
        _draw_shape(ax, m, BLUE)
        ax.text(-2.3, 2.05, label, fontsize=11)
        ax.text(-2.3, -2.25, "пунктир: $AB$", color=RUST, fontsize=10)
        for line in ax.lines[-2 - 2 : -2]:
            line.set_linestyle("--")

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-negative",
    node=NODE,
    caption="«Негативні» властивості L₂(K). E₁₁ — проєкція на вісь x: вона склеює точки, тож не оборотна. E₁₂ переводить e₂ в e₁, а e₁ у нуль: образ — вісь x, і E₁₂² = 0 (нільпотент). Добутки: E₁₁E₁₂ = E₁₂, але E₁₂E₁₁ = 0 — некомутативність і дільники нуля одночасно. Необоротність дільника нуля: якби E₁₂ мала обернену, з E₁₂E₁₂ = 0 випливало б E₁₂ = 0.",
)
def negative(rng: np.random.Generator) -> plt.Figure:
    e11 = np.array(L.unit(2, 0, 0), float)
    e12 = np.array(L.unit(2, 0, 1), float)
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.8))
    for ax, m, title in [(axs[0], e11, "$E_{11}$: проєкція"), (axs[1], e12, "$E_{12}$: $e_2\\mapsto e_1$, $e_1\\mapsto 0$"),
                         (axs[2], e12 @ e12, "$E_{12}^2 = 0$")]:  # fmt: skip
        _plane(ax, 1.6)
        pts = rng.uniform(-1, 1, (300, 2))
        ax.scatter(*pts.T, s=4, color="#cccccc")
        img = pts @ m.T
        ax.scatter(*img.T, s=6, color=RUST)
        ax.set_title(title, fontsize=10)
    return fig


def _nticks(ax, ns):
    ax.set_xticks(ns, [str(n) for n in ns])
    ax.xaxis.set_minor_locator(plt.NullLocator())


@figure(
    f"{NODE}-attention",
    node=NODE,
    caption="ML: асоціативність (9) як оптимізація. Увага в трансформері — Q Kᵀ V, де Q, K, V мають розмір n × d (n — довжина послідовності, d — розмірність). Порядок (QKᵀ)V коштує ≈ 2n²d множень, Q(KᵀV) — ≈ 2nd². За асоціативністю результат той самий! Звичайна softmax-увага змушена рахувати n × n матрицю (softmax між множеннями ламає асоціативність). «Лінійна увага» (Katharopoulos et al., 2020) прибирає softmax і переставляє дужки — лінійна складність за n. Ліворуч — кількість множень, праворуч — пам'ять під проміжну матрицю: n × n проти d × d (d = 64).",
)
def attention(rng: np.random.Generator) -> plt.Figure:
    d = 64
    ns = np.array([128, 256, 512, 1024, 2048, 4096])
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 3.9))
    ax = axs[0]
    ax.loglog(ns, 2 * ns**2 * d, "o-", color=RUST, label="$(QK^\\top)V$: $2n^2d$")
    ax.loglog(ns, 2 * ns * d**2, "o-", color=BLUE, label="$Q(K^\\top V)$: $2nd^2$")
    ax.set(xlabel="довжина $n$", ylabel="множень")
    _nticks(ax, ns)
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    ax = axs[1]
    q, k, v = (rng.normal(size=(256, d)) for _ in range(3))
    assert np.allclose((q @ k.T) @ v, q @ (k.T @ v))  # асоціативність (9) на ділі
    mb = 4 / 2**20
    ax.loglog(ns, ns**2 * mb, "o-", color=RUST, label="$QK^\\top$: $n\\times n$")
    ax.loglog(ns, np.full(len(ns), d * d * mb), "o-", color=BLUE, label="$K^\\top V$: $d\\times d$")
    ax.set(xlabel="довжина $n$", ylabel="проміжна матриця, МБ (float32)")
    _nticks(ax, ns)
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-fibonacci",
    node=NODE,
    caption="Задача 1: степені матриці F = [[1, 1], [1, 0]] дають числа Фібоначчі: Fⁿ = [[F_{n+1}, F_n], [F_n, F_{n−1}]]. Асоціативність дозволяє рахувати Fⁿ двійковим піднесенням до степеня за O(log n) множень, як 2¹⁰⁰ mod 125 у §01.05. Логарифмічна шкала: F_n росте як φⁿ/√5, φ = (1 + √5)/2. Це найбільше власне число F — пояснення буде в розділі про власні вектори.",
)
def fibonacci(rng: np.random.Generator) -> plt.Figure:
    f = [[1, 1], [1, 0]]
    p = L.identity(2)
    vals = []
    for _ in range(40):
        p = L.matmul(p, f)
        vals.append(p[0][1])
    n = np.arange(1, 41)
    phi = (1 + 5**0.5) / 2
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.semilogy(n, vals, "o", color=BLUE, ms=4, label="$F_n$ з $F^n$")
    ax.semilogy(n, phi**n / 5**0.5, color=RUST, lw=1, label="$\\varphi^n/\\sqrt{5}$")
    ax.set(xlabel="$n$")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    return fig
