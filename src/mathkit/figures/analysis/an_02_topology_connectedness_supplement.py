"""Гл. II §10 — доповнення про зв'язність: компоненти, локальна зв'язність, критерії
негомеоморфності, обернена до монотонної, метрики на ℝ̄; застосування й задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon
from scipy.ndimage import label

from mathkit.core import connectedness as C
from mathkit.figures import figure
from mathkit.figures.analysis.an_02_topology_open_closed import _bare
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.10"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _blob(cx, cy, sx, sy, k=0.2, ph=0.0, n=300):
    t = np.linspace(0, 2 * np.pi, n)
    r = 1 + k * np.sin(3 * t + ph)
    return np.c_[cx + sx * r * np.cos(t), cy + sy * r * np.sin(t)]


@figure(
    f"{NODE}-components",
    node=NODE,
    caption="Ліворуч — теорема 36₂: зв'язні A₁, A₂, A₃ попарно перетинаються, тож їх об'єднання зв'язне (спільної для всіх точки не потрібно). Праворуч — компоненти зв'язності: E розпадається на класи «x і y лежать в одній зв'язній частині». Кожна компонента — найбільша зв'язна множина, що містить свою точку, і вона замкнена (теорема 36₅). Тут їх три; ізольована точка — теж компонента.",
)
def components(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
    ax = axs[0]
    for (cx, cy, ph), col, lab in (
        ((-0.5, 0.0, 0.0), BLUE, "A_1"),
        ((0.6, 0.3, 1.0), RUST, "A_2"),
        ((0.1, -0.8, 2.0), GREEN, "A_3"),
    ):
        ax.add_patch(
            Polygon(_blob(cx, cy, 1.0, 0.6, ph=ph), closed=True, fc=col, alpha=0.18, ec=col, lw=1.5)
        )
        ax.text(cx - 0.4, cy + 0.1, f"${lab}$", color=col, fontsize=12)
    _bare(ax, ((-2, 2), (-1.8, 1.3)))
    ax.set_title("36₂: попарні перетини $\\Rightarrow$ зв'язне")
    ax = axs[1]
    for (cx, cy, sx, sy, ph), col in (
        ((-1.3, 0.3, 0.7, 0.9, 0.0), BLUE),
        ((0.6, -0.2, 0.9, 0.5, 1.5), RUST),
    ):
        ax.add_patch(
            Polygon(_blob(cx, cy, sx, sy, ph=ph), closed=True, fc=col, alpha=0.18, ec=col, lw=1.5)
        )
    ax.plot(1.8, 0.9, "o", color=GREEN, ms=6)
    ax.text(-1.4, 0.3, "$E_x$", color=BLUE, fontsize=12)
    ax.text(0.5, -0.2, "$E_y$", color=RUST, fontsize=12)
    ax.text(1.9, 1.0, "$E_z = \\{z\\}$", color=GREEN)
    _bare(ax, ((-2.3, 2.6), (-1.5, 1.5)))
    ax.set_title("три компоненти")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-local-connectedness",
    node=NODE,
    caption="Зв'язність і локальна зв'язність незалежні (приклади Шварца, с. 94). Ліворуч: дві паралельні прямі y = 0, y = 1 — не зв'язні, але локально зв'язні: кожен малий окіл містить зв'язний інтервал. Праворуч: прямі, паралельні Ox, з раціональними ординатами, разом з віссю Oy. Будь-які дві точки з'єднує шлях з трьох відрізків (руда ламана), тож множина лінійно зв'язна. Але малий окіл точки (a, b), a ≠ 0, розпадається на смужки, і зв'язного околу немає.",
)
def local_connectedness(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
    ax = axs[0]
    for y in (0, 1):
        ax.plot([-3, 3], [y, y], color=BLUE, lw=2)
    ax.add_patch(Circle((1, 1), 0.3, fc="none", ec=RUST, lw=1.2))
    ax.plot([0.7, 1.3], [1, 1], color=RUST, lw=3)
    ax.set(
        xlim=(-3, 3),
        ylim=(-0.8, 1.8),
        yticks=[0, 1],
        aspect="equal",
        title="не зв'язна, локально зв'язна",
    )
    _spines(ax)
    ax = axs[1]
    qs = sorted({p / q for q in range(1, 9) for p in range(-2 * q, 2 * q + 1)})
    for y in qs:
        ax.plot([-3, 3], [y, y], color=BLUE, lw=0.5, alpha=0.6)
    ax.plot([0, 0], [-2.2, 2.2], color=BLUE, lw=2)
    path = C.comb_path((2.2, 1 / 3), (-1.5, -1.25))
    ax.plot(path[:, 0], path[:, 1], color=RUST, lw=2)
    ax.plot(*path[0], "o", color=RUST)
    ax.plot(*path[-1], "o", color=RUST)
    ax.add_patch(Circle((1.7, 0.85), 0.2, fc="white", ec=INK, lw=1.2, zorder=3))
    for y in qs:
        if abs(y - 0.85) < 0.2:
            h = math.sqrt(0.04 - (y - 0.85) ** 2)
            ax.plot([1.7 - h, 1.7 + h], [y, y], color=BLUE, lw=1.5, zorder=4)
    ax.set(xlim=(-3, 3), ylim=(-2.2, 2.2), title="лінійно зв'язна, не локально зв'язна")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-non-homeomorphic",
    node=NODE,
    caption="Критерій негомеоморфності через зв'язність. Гомеоморфізм h: X → Y переводить X ∖ {x} у Y ∖ {h(x)}, тож кількість компонент після вилучення точки — інваріант. Зверху: ℝ ∖ {0} розпадається на два шматки, а ℝ² ∖ {p} лінійно зв'язна (обхід навколо p), тож ℝ ≇ ℝ². Знизу: [a, b] без середини розпадається, а коло без будь-якої точки — дуга, зв'язна; тож [a, b] ≇ S¹, хоча обидва компактні.",
)
def non_homeomorphic(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 2, figsize=(11, 6.4))
    ax = axs[0, 0]
    ax.plot([-2, -0.05], [0, 0], color=BLUE, lw=3)
    ax.plot([0.05, 2], [0, 0], color=RUST, lw=3)
    ax.plot(0, 0, "o", mfc="white", mec=INK, ms=8)
    ax.set_title("$\\mathbb{R} \\setminus \\{0\\}$: 2 компоненти")
    _bare(ax, ((-2.2, 2.2), (-0.6, 0.6)))
    ax = axs[0, 1]
    ax.add_patch(plt.Rectangle((-2, -1), 4, 2, fc=BLUE, alpha=0.12))
    ax.plot(0, 0, "o", mfc="white", mec=INK, ms=8)
    t = np.linspace(0, 1, 100)
    ax.plot(-1.5 + 3 * t, 0.6 * np.sin(np.pi * t), color=RUST, lw=2)
    ax.plot([-1.5, 1.5], [0, 0], "o", color=RUST)
    ax.set_title("$\\mathbb{R}^2 \\setminus \\{p\\}$: зв'язна")
    _bare(ax, ((-2.2, 2.2), (-1.1, 1.1)))
    ax = axs[1, 0]
    ax.plot([-2, -0.05], [0, 0], color=BLUE, lw=3)
    ax.plot([0.05, 2], [0, 0], color=RUST, lw=3)
    ax.plot([-2, 2], [0, 0], "o", color=INK, ms=5)
    ax.plot(0, 0, "o", mfc="white", mec=INK, ms=8)
    ax.set_title("$[a, b] \\setminus \\{c\\}$: 2 компоненти")
    _bare(ax, ((-2.2, 2.2), (-0.6, 0.6)))
    ax = axs[1, 1]
    th = np.linspace(0.08, 2 * np.pi - 0.08, 300)
    ax.plot(np.cos(th), np.sin(th), color=BLUE, lw=3)
    ax.plot(1, 0, "o", mfc="white", mec=INK, ms=8)
    ax.set_title("$S^1 \\setminus \\{p\\}$: дуга, зв'язна")
    _bare(ax, ((-1.6, 1.6), (-1.2, 1.2)))
    fig.tight_layout()
    return fig


_LETTER_GEOM: dict[str, list[list[tuple[float, float]]]] = {
    "I": [[(0, -1), (0, 1)]],
    "T": [[(-0.8, 1), (0.8, 1)], [(0, 1), (0, -1)]],
    "Y": [[(-0.7, 1), (0, 0)], [(0.7, 1), (0, 0)], [(0, 0), (0, -1)]],
    "X": [[(-0.8, 1), (0.8, -1)], [(-0.8, -1), (0.8, 1)]],
    "P": [[(0, -1), (0, 1)], [(0, 1), (0.6, 1), (0.8, 0.6), (0.6, 0.2), (0, 0.2)]],
    "O": [[(0.8 * math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)]],
    "8": [
        [(0.5 * math.cos(t), 0.5 + 0.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)],
        [(0.6 * math.cos(t), -0.5 + 0.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)],
    ],
    "A": [[(-0.8, -1), (0, 1), (0.8, -1)], [(-0.45, -0.1), (0.45, -0.1)]],
}
_CUTS: dict[str, list[tuple[tuple[float, float], int]]] = {
    "I": [((0, 0), 2)],
    "T": [((0, 1), 3), ((0, 0), 2)],
    "Y": [((0, 0), 3), ((0, -0.5), 2)],
    "X": [((0, 0), 4), ((0.4, 0.5), 2)],
    "P": [((0, 0.2), 2), ((0, -0.5), 2), ((0.8, 0.6), 1)],
    "O": [((0.8, 0), 1)],
    "8": [((0, 0), 2), ((0.5, 0.5), 1)],
    "A": [((-0.45, -0.1), 2), ((0, 1), 1), ((-0.6, -0.6), 2)],
}


@figure(
    f"{NODE}-letters",
    node=NODE,
    caption="Задача 3: які літери гомеоморфні (як множини на площині)? Біля точок — скільки компонент лишається після їх вилучення: 1 (зелена), 2 (синя), 3 (руда), 4 (фіолетова). Набір цих чисел — інваріант гомеоморфізму. Він збігається лише для T і Y (обидві — «тринога»: одна точка розрізає на 3 частини). Решта попарно негомеоморфні: I, X, O, P, 8, A різняться набором «розрізальних» точок.",
)
def letters(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, len(_LETTER_GEOM), figsize=(14, 2.8))
    colors = {1: GREEN, 2: BLUE, 3: RUST, 4: PURPLE}
    for ax, (name, parts) in zip(axs, _LETTER_GEOM.items(), strict=True):
        for part in parts:
            arr = np.array(part)
            ax.plot(arr[:, 0], arr[:, 1], color=INK, lw=3, solid_capstyle="round")
        for (x, y), k in _CUTS[name]:
            ax.plot(x, y, "o", color=colors[k], ms=8, zorder=3)
            ax.text(x + 0.12, y + 0.08, str(k), color=colors[k], fontsize=10, zorder=4)
        _bare(ax, ((-1.1, 1.3), (-1.3, 1.3)))
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-level-components",
    node=NODE,
    caption="Задача 2: компоненти відкритої множини {f > c} для f = sin πx · sin πy на ]0, 4[ × ]0, 3[. При c = 0,5 — шість «островів» над додатними клітинками шахівниці; при c = 0 — ті самі шість (лінії нулів не входять). При c = −0,3 лінії нулів входять, і все зливається в одну компоненту. Відкрита множина площини локально лінійно зв'язна, тож кожна її компонента відкрита й лінійно зв'язна (теорема 36₇).",
)
def level_components(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    x = np.linspace(0, 4, 500)
    y = np.linspace(0, 3, 380)
    X, Y = np.meshgrid(x, y)
    F = np.sin(np.pi * X) * np.sin(np.pi * Y)
    for ax, c in zip(axs, (0.5, -0.3), strict=True):
        lab, k = label(F > c)
        show = np.ma.masked_where(lab == 0, lab)
        im = ax.pcolormesh(X, Y, show, cmap="tab10", shading="auto", alpha=0.7)
        im.set_rasterized(True)
        cs = ax.contour(X, Y, F, levels=[c], colors=[INK], linewidths=0.8)
        cs.set_rasterized(True)
        ax.set(
            aspect="equal",
            title=f"$c = {c}$: {k} компонент" if k != 1 else f"$c = {c}$: 1 компонента",
        )
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-monotone-inverse",
    node=NODE,
    caption="Теорема 37 і задача 5. Ліворуч: строго зростаюча неперервна f: ]a, b[ → ]α, β[ — гомеоморфізм; графік оберненої — дзеркальне відображення відносно y = x, і вона теж неперервна. Продовження кінцями (f(a) = α, f(b) = β) — гомеоморфізм замкнених інтервалів. Праворуч — рівняння Кеплера E − e·sin E = M. Ліва частина строго зростає при e < 1, тож ексцентрична аномалія E(M) існує, єдина й неперервна. При e → 1 графік E(M) стає все крутішим біля M = 0 (перицентр).",
)
def monotone_inverse(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    ax = axs[0]
    x = np.linspace(-6, 6, 500)
    fx = np.arctan(x) * 2 / math.pi * 3
    ax.plot(x, fx, color=BLUE, lw=2, label="$f$")
    ax.plot(fx, x, color=RUST, lw=2, label="$f^{-1}$")
    ax.plot([-6, 6], [-6, 6], color=FAINT, ls=":")
    ax.axhline(3, color=BLUE, lw=0.6, ls="--")
    ax.axvline(3, color=RUST, lw=0.6, ls="--")
    ax.set(xlim=(-6, 6), ylim=(-6, 6), aspect="equal")
    ax.legend(frameon=False, loc="upper left")
    _spines(ax)
    ax = axs[1]
    ms = np.linspace(0, 2 * math.pi, 300)
    for e, col in ((0.0, FAINT), (0.5, BLUE), (0.9, GREEN), (0.99, RUST)):
        ax.plot(ms, [C.kepler_E(m, e) for m in ms], color=col, lw=1.8, label=f"$e = {e}$")
    ax.plot(1.0, C.kepler_E(1.0, 0.5), "o", color=INK)
    ax.text(1.1, C.kepler_E(1.0, 0.5) - 0.35, "$E(1) \\approx 1.4987$", fontsize=9)
    ax.set(xlabel="$M$", ylabel="$E$")
    ax.legend(frameon=False, loc="lower right")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-ext-metrics",
    node=NODE,
    caption="Теорема 38 і задача 4: метрики d(x, y) = |f̃(x) − f̃(y)| на ℝ̄ для f = arctg, th, x/(1 + |x|) задають ту саму топологію, але кулі навколо +∞ дуже різні. Куля радіуса 0,01 — це ]A, +∞] з A ≈ 100 для arctg, A ≈ 2,65 для th, A = 99 для x/(1 + |x|) (вертикальні лінії). Праворуч — застосування: перетворення через функцію розподілу (Φ — нормальна CDF) стискає ℝ у ]0, 1[, і вибірка з важкими хвостами стає рівномірною. Це метрика (II, 10; 3) з h = щільність.",
)
def ext_metrics(rng: np.random.Generator) -> plt.Figure:
    from scipy.stats import t

    fig, axs = plt.subplots(1, 3, figsize=(14, 4.2), gridspec_kw={"width_ratios": [1.4, 1, 1]})
    ax = axs[0]
    x = np.linspace(-10, 150, 4000)
    for (name, (f, s)), col in zip(C.SQUASH.items(), (BLUE, RUST, GREEN), strict=True):
        ax.plot(x, f(x) / s, color=col, lw=1.8, label=f"{name}")
        ax.axvline(C.ball_at_infinity(name, 0.01), color=col, lw=0.8, ls=":")
    ax.set(
        xscale="symlog",
        xlabel="$x$",
        ylim=(-1.05, 1.1),
        title="$\\tilde f / \\sup f$; пунктир — межа кулі $B(+\\infty, 0.01)$",
    )
    ax.set_xscale("symlog", linthresh=5)
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    _spines(ax)
    sample = t.rvs(df=1.5, size=4000, random_state=rng)
    axs[1].hist(np.clip(sample, -15, 15), bins=60, density=True, color=BLUE, alpha=0.6)
    axs[1].set(title="вибірка з важкими хвостами (обрізано до ±15)")
    axs[2].hist(t.cdf(sample, df=1.5), bins=30, density=True, color=RUST, alpha=0.6)
    axs[2].set(title="після $F$: рівномірна на $]0, 1[$", xlim=(0, 1))
    for ax in axs[1:]:
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-image-labeling",
    node=NODE,
    caption="Застосування: розмітка компонент зв'язності на зображенні (connected-component labeling). Двійкова маска (ліворуч) розкладається на компоненти: з 4-сусідством (по сторонах пікселя) їх більше — діагональні дотики не з'єднують; з 8-сусідством — менше. Вибір сусідства — це вибір топології на ґратці. Неперервний аналог — компоненти відкритої множини площини, де обидва підходи дають одне й те саме.",
)
def image_labeling(rng: np.random.Generator) -> plt.Figure:
    img = np.zeros((40, 60), dtype=int)
    yy, xx = np.mgrid[:40, :60]
    img[(xx - 12) ** 2 + (yy - 12) ** 2 < 60] = 1
    img[(xx - 40) ** 2 / 3 + (yy - 28) ** 2 < 50] = 1
    for k in range(10):
        img[30 - k, 5 + k] = 1  # діагональний ланцюжок
    img[5:12, 45:55] = 1
    img[12:16, 55:58] = 1
    img[16, 58] = 1
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.4))
    axs[0].imshow(img, cmap="Greys", interpolation="nearest")
    axs[0].set_title("маска")
    l4, k4 = label(img)
    l8, k8 = label(img, structure=np.ones((3, 3)))
    for ax, lab, k, ttl in ((axs[1], l4, k4, "4-сусідство"), (axs[2], l8, k8, "8-сусідство")):
        ax.imshow(np.ma.masked_where(lab == 0, lab), cmap="tab20", interpolation="nearest")
        ax.set_title(f"{ttl}: {k} компонент")
    for ax in axs:
        ax.set(xticks=[], yticks=[])
    fig.tight_layout()
    return fig
