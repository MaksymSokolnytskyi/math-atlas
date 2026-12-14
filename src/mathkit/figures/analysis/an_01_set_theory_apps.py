"""Гл. I Теорія множин — рисунки до розділів «Застосування» (поза чистою теорією множин)."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import flows
from mathkit.core.finite_maps import Map
from mathkit.figures import figure
from mathkit.viz.diagrams import map_diagram
from mathkit.viz.style import FAINT, INK, PALETTE

# ── §2: ймовірність — випадкова величина як відображення ─────────────────────


@figure(
    "an.01.02-random-variable",
    node="an.01.02",
    caption="Випадкова величина X: Ω → ℝ, сума двох кубиків. Подія «X = 7» — це прообраз X⁻¹({7}) (діагональ); розподіл P_X(B) = P(X⁻¹(B)) — образ міри.",
)
def random_variable(rng: np.random.Generator) -> plt.Figure:
    d = np.arange(1, 7)
    a, b = np.meshgrid(d, d)
    s = a + b
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1, 1.25]})
    cmap = plt.get_cmap("Greys")
    ax.scatter(a, b, s=120, c=s, cmap=cmap, vmin=0, vmax=16, edgecolors=INK, linewidths=0.4)
    hit = s == 7
    ax.scatter(a[hit], b[hit], s=170, facecolors="none", edgecolors=PALETTE[1], linewidths=2)
    ax.plot([1, 6], [6, 1], color=PALETTE[1], lw=1, alpha=0.5)
    ax.set(xticks=d, yticks=d, xlim=(0.4, 6.6), ylim=(0.4, 6.6), aspect="equal",
           xlabel="перший кубик", ylabel="другий кубик")  # fmt: skip
    ax.set_title(r"$\Omega=\{1..6\}^2$, 36 рівноймовірних точок;" "\n" r"$X^{-1}(\{7\})$ — 6 точок",
                 fontsize=11)  # fmt: skip

    ks = np.arange(2, 13)
    counts = np.array([(s == k).sum() for k in ks])
    colors = [PALETTE[1] if k == 7 else PALETTE[0] for k in ks]
    bx.bar(ks, counts / 36, color=colors, alpha=0.8, width=0.7)
    for k, c in zip(ks, counts, strict=True):
        bx.text(k, c / 36 + 0.004, f"{c}/36", ha="center", fontsize=8.5)
    bx.set(xticks=ks, xlabel="$k$", ylabel=r"$P_X(\{k\})=P(X^{-1}(\{k\}))$")
    bx.set_title(r"розподіл $P_X = X_*P$: міра «переноситься» вперед", fontsize=11)
    fig.tight_layout()
    return fig


# ── §2: ML — ReLU-мережі «складають» простір ─────────────────────────────────


def _gap_arrow(fig: plt.Figure, left: plt.Axes, right: plt.Axes, text: str) -> None:
    """Підпис-стрілка посередині проміжку між двома панелями (після tight_layout)."""
    a = left.get_position()
    # ліва межа правої панелі — з урахуванням її підписів осі, щоб стрілка на них не лягла
    renderer = fig.canvas.get_renderer()
    x0 = right.get_tightbbox(renderer).transformed(fig.transFigure.inverted()).x0
    fig.text((a.x1 + x0) / 2, (a.y0 + a.y1) / 2, text, ha="center", va="center", fontsize=14,
             color=PALETTE[3], linespacing=2.2)  # fmt: skip


def _relu(x):
    return np.maximum(x, 0)


def _letter_f() -> np.ndarray:
    """Несиметрична фігура (літера F) у першому квадранті — щоб бачити, як її копії зливаються."""
    stroke = [(0.5, 0.4), (0.5, 2.2), (1.7, 2.2), None, (0.5, 1.35), (1.3, 1.35)]
    pts = []
    for p, q in itertools.pairwise(stroke):
        if p is None or q is None:
            continue
        tt = np.linspace(0, 1, 40)[:, None]
        pts.append(np.array(p) * (1 - tt) + np.array(q) * tt)
    return np.vstack(pts)


@figure(
    "an.01.02-relu-fold",
    node="an.01.02",
    caption="ReLU-мережі неін'єктивні: (а) прообраз відрізка під пилкою з ReLU — кілька відрізків; (б) (x, y) ↦ (|x|, |y|), де |x| = ReLU(x) + ReLU(−x), «складає» площину вчетверо: прообраз фігури — чотири її копії.",
)
def relu_fold(rng: np.random.Generator) -> plt.Figure:
    fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(13.5, 4.4))

    x = np.linspace(-3, 3, 1201)
    knots = [-2, -1, 0, 1, 2]
    g = _relu(x + 3) - sum(2 * (-1) ** i * _relu(x - k) for i, k in enumerate(knots)) - 0.0
    g = g - 2 * _relu(x - 3)
    g = g / g.max()
    lo, hi = 0.55, 0.75
    ax.plot(x, g, color=INK, lw=1.4)
    ax.axhspan(lo, hi, color=PALETTE[1], alpha=0.18)
    inside = (g >= lo) & (g <= hi)
    edges = np.flatnonzero(np.diff(np.r_[0, inside.astype(int), 0]))
    for start, stop in zip(edges[::2], edges[1::2], strict=True):
        ax.plot(
            [x[start], x[stop - 1]], [-0.08, -0.08], color=PALETTE[1], lw=5, solid_capstyle="butt"
        )
    n_pieces = len(edges) // 2
    ax.set(xlim=(-3, 3), ylim=(-0.15, 1.08), xlabel="$x$")
    ax.set_title(f"(а) $g=\\sum c_i\\,\\mathrm{{ReLU}}(x-k_i)$: $g^{{-1}}([{lo},{hi}])$ — {n_pieces} відрізків",
                 fontsize=11)  # fmt: skip

    shape = _letter_f()
    signs = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    for k, (sx, sy) in enumerate(signs):
        copy = shape * (sx, sy)
        bx.plot(copy[:, 0], copy[:, 1], ".", ms=2.5, color=PALETTE[k])
        cx.plot(
            np.abs(copy[:, 0]) + 0.03 * k,
            np.abs(copy[:, 1]) + 0.03 * k,
            ".",
            ms=2.5,
            color=PALETTE[k],
        )
    for axx, title in (
        (bx, "(б) область визначення $\\mathbb{R}^2$"),
        (cx, "образ: усе в першому квадранті"),
    ):
        axx.axhline(0, color=FAINT, lw=0.8)
        axx.axvline(0, color=FAINT, lw=0.8)
        axx.set(xlim=(-2.5, 2.5), ylim=(-2.5, 2.5), aspect="equal", xticks=[], yticks=[])
        axx.set_title(title, fontsize=11)
    cx.text(-2.3, -1.2, "чотири кольори лягли\nодин на одного\n(зсунуто на 0.03,\nщоб їх було видно)",
            fontsize=9, color=INK, va="top")  # fmt: skip
    fig.tight_layout()
    return fig


# ── §2: ML — нормалізаційні потоки: композиція бієкцій ───────────────────────


def _flow_scene(rng: np.random.Generator):
    z = rng.standard_normal((900, 2))
    hue = np.arctan2(z[:, 1], z[:, 0])
    lines = [np.c_[np.full(80, c), np.linspace(-3, 3, 80)] for c in np.linspace(-3, 3, 13)]
    lines += [np.c_[np.linspace(-3, 3, 80), np.full(80, c)] for c in np.linspace(-3, 3, 13)]
    return z, hue, lines


def _draw_flow(ax: plt.Axes, pts, hue, lines) -> list:
    arts = [ax.plot(ln[:, 0], ln[:, 1], color=FAINT, lw=0.5)[0] for ln in lines]
    arts.append(
        ax.scatter(pts[:, 0], pts[:, 1], s=4, c=hue, cmap="twilight", vmin=-np.pi, vmax=np.pi)
    )
    ax.set(xlim=(-4.2, 4.2), ylim=(-4.2, 4.2), aspect="equal")
    ax.axis("off")
    return arts


@figure(
    "an.01.02-flow",
    node="an.01.02",
    caption="Нормалізаційний потік f = f₂ ∘ f₁ з двох коупінг-шарів (бієкцій): гауссіана → «банан». Колір точки зберігається — нічого не склеюється, тож шлях назад f⁻¹ = f₁⁻¹ ∘ f₂⁻¹ існує.",
)
def flow(rng: np.random.Generator) -> plt.Figure:
    layers = flows.banana()
    z, hue, lines = _flow_scene(rng)
    stages = [(z, lines, r"$z\sim\mathcal{N}(0,I)$")]
    stages.append(
        (
            layers[0].forward(z),
            [layers[0].forward(ln) for ln in lines],
            r"$f_1(z)$: зсув $y$ на $t(x)$",
        )
    )
    stages.append((flows.forward(layers, z), [flows.forward(layers, ln) for ln in lines],
                   r"$x=f_2(f_1(z))$"))  # fmt: skip
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6))
    for ax, (pts, lns, title) in zip(axes, stages, strict=True):
        _draw_flow(ax, pts, hue, lns)
        ax.set_title(title, fontsize=11)
    fig.tight_layout(w_pad=5)
    for k, label in enumerate(("1", "2")):
        _gap_arrow(fig, axes[k], axes[k + 1], rf"$\overset{{f_{label}}}{{\longrightarrow}}$" "\n"
                   rf"$\underset{{f_{label}^{{-1}}}}{{\longleftarrow}}$")  # fmt: skip
    return fig


@figure(
    "an.01.02-flow-anim",
    node="an.01.02",
    kind="webp",
    fps=12,
    caption="Той самий потік покроково: спершу вмикається f₁, потім f₂. Сітка деформується, але не рветься і не злипається.",
)
def flow_anim(rng: np.random.Generator) -> FuncAnimation:
    layers = flows.banana()
    z, hue, lines = _flow_scene(rng)
    fig, ax = plt.subplots(figsize=(4.8, 4.8))
    arts = _draw_flow(ax, z, hue, lines)
    title = ax.set_title(" ", fontsize=11)
    fig.tight_layout()
    ramp = np.r_[np.zeros(6), np.linspace(0, 1, 24), np.ones(6)]
    schedule = [(a, 0.0) for a in ramp] + [(1.0, b) for b in ramp[6:]] + [(1.0, 1.0)] * 6

    def frame(i: int):
        a, b = schedule[i]
        current = [layers[0].with_strength(a), layers[1].with_strength(b)]
        for art, ln in zip(arts[:-1], lines, strict=True):
            moved = flows.forward(current, ln)
            art.set_data(moved[:, 0], moved[:, 1])
        arts[-1].set_offsets(flows.forward(current, z))
        title.set_text(f"$f_1$: {a:.0%}   $f_2$: {b:.0%}")
        return arts

    return FuncAnimation(fig, frame, frames=len(schedule), blit=False)


# ── §2: фізика / Scientific ML — заміна змінних ──────────────────────────────


@figure(
    "an.01.02-polar-pullback",
    node="an.01.02",
    caption="Заміна змінних u(r, θ) = (r cos θ, r sin θ). Температура T на площині і T∘u на прямокутнику (r, θ) — різні функції з однаковими значеннями у відповідних точках. Відрізок r = 0 цілком іде в початок координат: u не ін'єктивне.",
)
def polar_pullback(rng: np.random.Generator) -> plt.Figure:
    def temp(x, y):
        return np.exp(-((x - 0.9) ** 2 + (y - 0.3) ** 2) / 0.35) + 0.5 * np.exp(
            -((x + 0.7) ** 2 + (y + 0.8) ** 2) / 0.2
        )

    r = np.linspace(0, 2, 220)
    th = np.linspace(0, 2 * np.pi, 360)
    rr, tt = np.meshgrid(r, th)
    xs = np.linspace(-2, 2, 300)
    gx, gy = np.meshgrid(xs, xs)
    disk = gx**2 + gy**2 <= 4

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.5, 4.8), gridspec_kw={"width_ratios": [1.15, 1]})
    ax.contourf(rr, tt, temp(rr * np.cos(tt), rr * np.sin(tt)), levels=14, cmap="YlOrBr")
    bx.contourf(gx, gy, np.where(disk, temp(gx, gy), np.nan), levels=14, cmap="YlOrBr")
    for r0 in (0.5, 1.0, 1.5):
        ax.axvline(r0, color=PALETTE[0], lw=0.8)
        bx.plot(r0 * np.cos(th), r0 * np.sin(th), color=PALETTE[0], lw=0.8)
    for t0 in np.linspace(0, 2 * np.pi, 9)[:-1]:
        ax.axhline(t0, color=PALETTE[3], lw=0.8)
        bx.plot(r * np.cos(t0), r * np.sin(t0), color=PALETTE[3], lw=0.8)
    ax.axvline(0, color=PALETTE[1], lw=4)
    bx.plot(0, 0, "o", color=PALETTE[1], ms=7)
    ax.set(
        xlabel="$r$",
        ylabel=r"$\theta$",
        yticks=[0, np.pi, 2 * np.pi],
        yticklabels=["0", r"$\pi$", r"$2\pi$"],
    )
    ax.set_title(r"$u^*T = T\circ u$ на $[0,2]\times[0,2\pi]$", fontsize=11)
    bx.set(aspect="equal", xlabel="$x$", ylabel="$y$")
    bx.set_title(r"$T$ на крузі $x^2+y^2\leq 4$", fontsize=11)
    fig.tight_layout(w_pad=9)
    _gap_arrow(fig, ax, bx, r"$\overset{u}{\longrightarrow}$")
    return fig


# ── §2: CS — хешування і принцип Діріхле ─────────────────────────────────────


@figure(
    "an.01.02-hashing",
    node="an.01.02",
    caption="Хеш-функція h: ключі → кошики — свідомо неін'єктивне відображення; кошик — прообраз h⁻¹({b}). Якщо ключів більше, ніж кошиків, колізія неминуча (принцип Діріхле), а за парадоксом днів народження — уже при n ≈ 1.18 √m.",
)
def hashing(rng: np.random.Generator) -> plt.Figure:
    keys = ["ann", "bob", "cat", "dan", "eve", "fay", "gus"]
    buckets = [0, 1, 2, 3]
    h = Map.of(lambda k: sum(map(ord, k)) % 4, keys, buckets)
    colors = {b: PALETTE[b] for b in buckets}
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.5, 4.8), gridspec_kw={"width_ratios": [1, 1.3]})
    map_diagram(ax, h, highlight_domain={k: colors[h(k)] for k in keys}, highlight_codomain=colors,
                labels=("ключі", "кошики"),
                title=r"$h(k)=\sum\mathrm{ord}(k)\ \mathrm{mod}\ 4$" "\n" r"кошик $b$ = прообраз $h^{-1}(\{b\})$")  # fmt: skip

    n = np.arange(1, 81)
    for m, color in ((365, PALETTE[0]), (2**12, PALETTE[3])):
        p = 1 - np.exp(np.cumsum(np.log1p(-(n - 1) / m)))
        bx.plot(n, p, color=color, label=f"$m={m}$ кошиків")
    bx.axhline(0.5, color=FAINT, ls="--", lw=0.8)
    bx.axvline(23, color=PALETTE[0], ls=":", lw=1)
    bx.text(24, 0.05, "$n=23$", color=PALETTE[0])
    bx.set(xlabel="кількість ключів $n$", ylabel="P(є колізія)", ylim=(0, 1.02))
    bx.set_title("парадокс днів народження", fontsize=11)
    bx.legend(loc="lower right")
    fig.tight_layout()
    return fig
