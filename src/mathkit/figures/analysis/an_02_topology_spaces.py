"""Гл. II §4 — метричні й топологічні простори: еквівалентні норми й метрики, обмежена метрика,
топології на скінченних множинах, аксіоми відокремлюваності, розширена пряма; застосування й задачі."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Ellipse, Polygon
from scipy.spatial import ConvexHull

from mathkit.core import topologies as T
from mathkit.figures import figure
from mathkit.figures.analysis.an_02_topology_open_closed import _arrow, _bare
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.04"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _lp_ball(p: float, r: float = 1.0, m: int = 400):
    t = np.linspace(0, 2 * np.pi, m)
    c, s = np.cos(t), np.sin(t)
    if np.isinf(p):
        nrm = np.maximum(np.abs(c), np.abs(s))
    else:
        nrm = (np.abs(c) ** p + np.abs(s) ** p) ** (1 / p)
    return r * c / nrm, r * s / nrm


# ── теорема 12: норми на ℝⁿ ──────────────────────────────────────────────────


@figure(
    f"{NODE}-norm-balls",
    node=NODE,
    caption="Теорема 12 і наслідок у ℝ². Ліворуч — кулі трьох норм, вкладені одна в одну з константами (II, 4; 2): B₁(1) ⊂ B₂(1) ⊂ B_∞(1) ⊂ B₂(√2) ⊂ B₁(2). Праворуч — чому з цього випливає однаковість відкритих множин: якщо відкрита U містить ℓ¹-кулю навколо a, то вона містить і ℓ²-кулю, вписану в неї (радіус менший у k″ разів), і навпаки.",
)
def norm_balls(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 5))
    ax = axs[0]
    rows = [
        (1, 1, BLUE, "$B_1(1)$"),
        (2, 1, GREEN, "$B_2(1)$"),
        (np.inf, 1, RUST, "$B_\\infty(1)$"),
        (2, np.sqrt(2), PURPLE, "$B_2(\\sqrt{2})$"),
        (1, 2, GOLD, "$B_1(2)$"),
    ]
    for p, r, col, lab in rows:
        x, y = _lp_ball(p, r)
        ax.plot(x, y, color=col, lw=1.8, label=lab)
    ax.legend(loc="upper left", fontsize=9, frameon=False, bbox_to_anchor=(0.92, 1.0))
    _bare(ax, ((-2.2, 2.2), (-2.2, 2.2)))
    ax.axhline(0, color=FAINT, lw=0.5)
    ax.axvline(0, color=FAINT, lw=0.5)
    ax.set_title("вкладені кулі трьох норм")
    ax = axs[1]
    t = np.linspace(0, 2 * np.pi, 300)
    blob = np.c_[2.0 * np.cos(t) + 0.4 * np.cos(3 * t), 1.6 * np.sin(t) + 0.3 * np.sin(2 * t)]
    ax.add_patch(Polygon(blob, closed=True, fc=BLUE, alpha=0.08, ec=BLUE, lw=1.4))
    a = np.array([0.6, 0.3])
    ax.plot(*a, "o", color=INK)
    ax.text(a[0] + 0.05, a[1] + 0.08, "$a$")
    r1 = 0.9
    x, y = _lp_ball(1, r1)
    ax.plot(x + a[0], y + a[1], color=RUST, lw=1.8)
    x, y = _lp_ball(2, r1 / np.sqrt(2))
    ax.plot(x + a[0], y + a[1], color=GREEN, lw=1.8)
    ax.text(-1.9, 1.5, "відкрита $U$", color=BLUE)
    ax.text(a[0] + r1 + 0.05, a[1] - 0.1, "$B_1(a, R)$", color=RUST)
    ax.text(a[0] - 0.3, a[1] - 0.95, "$B_2(a, R/k'')$", color=GREEN)
    _bare(ax, ((-2.6, 2.6), (-2.2, 2.2)))
    ax.set_title("$U$ відкрита для $\\|\\cdot\\|_1$ $\\Rightarrow$ і для $\\|\\cdot\\|_2$")
    return fig


@figure(
    f"{NODE}-lp-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Одинична куля норми ℓᵖ у ℝ² при p від 1 до ∞ (ромб → круг → квадрат). Пунктирні кола — найбільша вписана й найменша описана евклідові кулі: їхні радіуси min(1, 2^{1/2 − 1/p}) і max(1, 2^{1/2 − 1/p}) і є константами еквівалентності з ‖·‖₂. Константи скінченні при кожному p — у скінченній вимірності всі норми еквівалентні (теорема 13).",
)
def lp_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(5, 5))
    ps = np.r_[np.geomspace(1, 12, 40), np.full(6, np.inf), np.geomspace(12, 1, 40)]
    (ball,) = ax.plot([], [], color=BLUE, lw=2.2)
    (inner,) = ax.plot([], [], color=GREEN, lw=1.2, ls="--")
    (outer,) = ax.plot([], [], color=RUST, lw=1.2, ls="--")
    txt = ax.text(-1.45, 1.4, "", fontsize=12)
    _bare(ax, ((-1.6, 1.6), (-1.6, 1.6)))
    ax.axhline(0, color=FAINT, lw=0.5)
    ax.axvline(0, color=FAINT, lw=0.5)

    def update(i):
        p = ps[i]
        k = 2 ** (0.5 - (0 if np.isinf(p) else 1 / p))
        ball.set_data(*_lp_ball(p))
        inner.set_data(*_lp_ball(2, min(1, k)))
        outer.set_data(*_lp_ball(2, max(1, k)))
        ptxt = "\\infty" if np.isinf(p) else f"{p:.2f}"
        txt.set_text(f"$p = {ptxt}$")
        return ball, inner, outer, txt

    return FuncAnimation(fig, update, frames=len(ps), blit=False)


# ── обмежена метрика ─────────────────────────────────────────────────────────


@figure(
    f"{NODE}-bounded-metric",
    node=NODE,
    caption="Будь-яку метрику можна зробити обмеженою, не змінивши топології (с. 57). Ліворуч — d′ = min(d, 1) і d/(1 + d) як функції від d: обидві збігаються з d поблизу нуля (а тому дають ті самі малі кулі) і обмежені. Праворуч — кулі на ℝ навколо 0 для d′ = min(|x − y|, 1): радіус 0,5 — той самий інтервал, що й для |·|, радіус 1,5 — уся пряма. Обмеженість — метрична, а не топологічна властивість.",
)
def bounded_metric(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    d = np.linspace(0, 4, 400)
    ax.plot(d, d, color=FAINT, lw=1, label="$d$")
    ax.plot(d, np.minimum(d, 1), color=BLUE, lw=2, label="$\\min(d, 1)$")
    ax.plot(d, d / (1 + d), color=RUST, lw=2, label="$d/(1+d)$")
    ax.axhline(1, color=FAINT, lw=0.6, ls=":")
    ax.set(xlabel="$d(x, y)$", ylim=(0, 2.2), xlim=(0, 4))
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    rows = [
        (0.5, "$|x-y|$, $r = 0.5$", BLUE, (-0.5, 0.5)),
        (0.5, "$\\min(|x-y|,1)$, $r = 0.5$", BLUE, (-0.5, 0.5)),
    ]
    rows += [
        (1.5, "$|x-y|$, $r = 1.5$", RUST, (-1.5, 1.5)),
        (1.5, "$\\min(|x-y|,1)$, $r = 1.5$", RUST, (-4, 4)),
    ]
    for k, (_, lab, col, (lo, hi)) in enumerate(rows):
        y = -k
        ax.plot([-4, 4], [y, y], color=FAINT, lw=0.8)
        ax.plot([lo, hi], [y, y], color=col, lw=5, solid_capstyle="butt")
        ax.text(-4, y + 0.22, lab, fontsize=10)
        if hi >= 4:
            ax.text(4.05, y - 0.08, "уся $\\mathbb{R}$", fontsize=10, color=col)
    ax.plot([0] * 4, [0, -1, -2, -3], "|", color=INK, ms=10)
    ax.set(xlim=(-4.3, 5), ylim=(-3.6, 0.7), yticks=[])
    for s in ("left", "top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title("кулі $B_0(0, r)$")
    return fig


# ── нескінченновимірний контрприклад ───────────────────────────────────────


@figure(
    f"{NODE}-sup-vs-l1",
    node=NODE,
    caption="Теорема 13 не переноситься на нескінченну вимірність. На C[0, 1] шапочки висоти 1 і ширини 2/n мають ‖f‖_∞ = 1, а ‖f‖₁ = 1/n. Тож нерівність ‖f‖_∞ ≤ k‖f‖₁ не може виконуватися з жодним k: відношення росте як n. Куля B_∞(0, 1/2) відкрита в sup-нормі, але не містить жодної L¹-кулі: в кожній є висока вузька шапочка.",
)
def sup_vs_l1(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    x = np.linspace(0, 1, 2000)
    for n, col in zip((2, 4, 16, 64), PALETTE, strict=False):
        ax.plot(x, T.tent(x, n), color=col, lw=1.6, label=f"$n = {n}$: $\\|f\\|_1 = 1/{n}$")
    ax.set(xlabel="$x$", ylim=(0, 1.15))
    ax.legend(frameon=False, fontsize=9)
    ax.set_title("$\\|f_n\\|_\\infty = 1$ для всіх $n$")
    _spines(ax)
    ax = axs[1]
    ns = np.array([2, 4, 8, 16, 32, 64, 128, 256])
    ratios = [T.tent_norms(int(n), m=20001)[0] / T.tent_norms(int(n), m=20001)[1] for n in ns]
    ax.loglog(ns, ratios, "o-", color=RUST)
    ax.loglog(ns, ns, color=FAINT, ls="--", label="$n$")
    ax.set(xlabel="$n$", ylabel="$\\|f_n\\|_\\infty / \\|f_n\\|_1$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


# ── топології на скінченних множинах ─────────────────────────────────────────

_PTS = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, 0.85]])


def _blob(ax, subset, pad, color, alpha=0.12):
    pts = _PTS[sorted(subset)]
    t = np.linspace(0, 2 * np.pi, 40)
    cloud = np.concatenate([p + pad * np.c_[np.cos(t), np.sin(t)] for p in pts])
    hull = cloud[ConvexHull(cloud).vertices]
    ax.add_patch(Polygon(hull, closed=True, fc=color, ec=color, alpha=alpha, lw=0))
    ax.add_patch(Polygon(hull, closed=True, fc="none", ec=color, lw=1.2))


def _draw_topology(ax, t, title):
    nontrivial = sorted((u for u in t if 0 < len(u) < 3), key=len, reverse=True)
    for u in nontrivial:
        pad = 0.14 + 0.11 * (len(u) - 1)
        _blob(ax, u, pad, BLUE if len(u) == 1 else RUST)
    for i, p in enumerate(_PTS):
        ax.plot(*p, "o", color=INK, ms=5)
        ax.text(p[0], p[1] - 0.2 if i < 2 else p[1] + 0.12, "abc"[i], ha="center", fontsize=9)
    _bare(ax, ((-0.45, 1.45), (-0.45, 1.2)))
    ax.set_title(title, fontsize=9)


@figure(
    f"{NODE}-finite-topologies",
    node=NODE,
    caption="Усі топології на трьох точках з точністю до гомеоморфізму (перейменування точок): 9 класів, разом 29 топологій. Синім — відкриті одноточкові множини, рудим — двоточкові; ∅ і вся множина відкриті завжди й не намальовані. Під кожною — скільки топологій у класі, чи виконано T₀ (точки розрізняються відкритими множинами) і T₂ (аксіома Гаусдорфа d) Шварца). Гаусдорфова лише дискретна — на скінченній множині T₂ змушує всі точки бути відкритими.",
)
def finite_topologies(rng: np.random.Generator) -> plt.Figure:
    reps = T.homeomorphism_classes(3)
    alls = T.all_topologies(3)
    fig, axs = plt.subplots(1, 9, figsize=(15, 2.6))
    for ax, t in zip(axs, reps, strict=True):
        cnt = sum(T.homeomorphic(t, u, 3) for u in alls)
        flags = ("$T_0$" if T.is_t0(t, 3) else "не $T_0$") + (
            ", $T_2$" if T.is_hausdorff(t, 3) else ""
        )
        _draw_topology(ax, t, f"{len(t)} відкр. · ×{cnt}\n{flags}")
    return fig


# ── аксіоми відокремлюваності ────────────────────────────────────────────────


@figure(
    f"{NODE}-separation",
    node=NODE,
    caption="Аксіома Гаусдорфа (d) на с. 44) і що буває без неї. (а) Метричний простір: дві різні точки мають неперетинні кулі радіуса d(a, b)/2. (б) Простір Серпінського {a, b} з відкритими ∅, {a}, {a, b}: єдиний окіл b — увесь простір, тож стала послідовність a, a, a, … збігається і до a, і до b. (в) Пряма з подвоєним нулем: кожен окіл 0₁ перетинається з кожним околом 0₂, і послідовність 1/n має дві границі. Шварц надалі вважає всі топологічні простори гаусдорфовими.",
)
def separation(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.8))
    ax = axs[0]
    a, b = np.array([0.0, 0.0]), np.array([2.0, 0.6])
    r = np.linalg.norm(b - a) / 2
    for p, col, lab in ((a, BLUE, "$a$"), (b, RUST, "$b$")):
        ax.add_patch(Circle(p, r * 0.97, fc=col, alpha=0.12, ec=col))
        ax.plot(*p, "o", color=col)
        ax.text(p[0] + 0.07, p[1] + 0.07, lab)
    ax.plot(*np.c_[a, b], color=FAINT, ls=":")
    ax.text(0.9, 0.05, "$d/2$", color=FAINT, ha="center", fontsize=10)
    _bare(ax, ((-1.3, 3.3), (-1.4, 2.0)))
    ax.set_title("(а) метричний: гаусдорфів")
    ax = axs[1]
    pa, pb = np.array([0.0, 0.0]), np.array([1.6, 0.0])
    ax.add_patch(Circle(pa, 0.45, fc=BLUE, alpha=0.15, ec=BLUE))
    ax.add_patch(Ellipse((0.8, 0), 3.3, 1.6, fc=RUST, alpha=0.07, ec=RUST))
    ax.plot(*pa, "o", color=INK)
    ax.plot(*pb, "o", color=INK)
    ax.text(-0.05, -0.25, "$a$", ha="right")
    ax.text(1.65, -0.25, "$b$")
    ax.text(0, 0.55, "$\\{a\\}$", color=BLUE, ha="center")
    ax.text(2.3, 0.62, "$\\{a, b\\}$", color=RUST)
    for k, x in enumerate(np.linspace(-0.25, 0.25, 4)):
        ax.plot(x, -0.6, ".", color=INK, ms=4 + k)
    ax.text(
        0.4, -0.95, "$a, a, a, \\ldots$ збігається і до $a$, і до $b$", ha="center", fontsize=10
    )
    _bare(ax, ((-1.2, 2.8), (-1.4, 1.2)))
    ax.set_title("(б) Серпінський: не $T_2$")
    ax = axs[2]
    x = np.linspace(-1.5, 1.5, 300)
    ax.plot(x[x < -0.02], 0 * x[x < -0.02], color=INK, lw=1.5)
    ax.plot(x[x > 0.02], 0 * x[x > 0.02], color=INK, lw=1.5)
    ax.plot(0, 0.25, "o", color=BLUE)
    ax.plot(0, -0.25, "o", color=RUST)
    ax.text(0.08, 0.32, "$0_1$", color=BLUE)
    ax.text(0.08, -0.45, "$0_2$", color=RUST)
    ax.plot([-0.6, 0.6], [0.08, 0.08], color=BLUE, lw=4, alpha=0.5)
    ax.plot([-0.4, 0.4], [-0.08, -0.08], color=RUST, lw=4, alpha=0.5)
    n = np.arange(1, 9)
    ax.plot(1 / n, 0 * n, "|", color=GREEN, ms=12)
    ax.text(0.9, 0.2, "$1/n$", color=GREEN)
    _bare(ax, ((-1.6, 1.6), (-0.9, 0.9)))
    ax.set_title("(в) пряма з двома нулями")
    return fig


# ── розширена пряма ──────────────────────────────────────────────────────────


@figure(
    f"{NODE}-extended-line",
    node=NODE,
    caption="Топологія розширеної прямої ℝ̄ (с. 60). arctan (з arctan(±∞) = ±π/2) — бієкція ℝ̄ на відрізок [−π/2, π/2], і δ(x, y) = |arctan x − arctan y| — метрика, що задає саме топологію Шварца. Ліворуч — околи +∞: інтервали ]A, +∞] переходять у ]arctan A, π/2]. Праворуч — ℝ̄ стиснута в відрізок: цілі числа n згущуються до π/2, тож n → +∞ — звичайна збіжність у ℝ̄.",
)
def extended_line(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.3))
    ax = axs[0]
    x = np.linspace(-12, 12, 600)
    ax.plot(x, np.arctan(x), color=INK, lw=1.6)
    for s in (1, -1):
        ax.axhline(s * np.pi / 2, color=FAINT, ls="--", lw=0.8)
    a = 3.0
    ax.axvspan(a, 12, color=RUST, alpha=0.12)
    ax.axhspan(np.arctan(a), np.pi / 2, color=RUST, alpha=0.12)
    ax.text(a + 0.2, -1.2, "$]A, +\\infty]$", color=RUST)
    ax.text(-11.5, np.pi / 2 + 0.08, "$\\arctan(+\\infty) = \\pi/2$", fontsize=10)
    ax.text(-11.5, -np.pi / 2 - 0.25, "$\\arctan(-\\infty) = -\\pi/2$", fontsize=10)
    ax.set(xlabel="$x \\in \\mathbb{R}$", ylabel="$\\arctan x$", ylim=(-2, 2))
    _spines(ax)
    ax = axs[1]
    ax.plot([-np.pi / 2, np.pi / 2], [0, 0], color=INK, lw=1.5)
    for s, lab in ((-1, "$-\\infty$"), (1, "$+\\infty$")):
        ax.plot(s * np.pi / 2, 0, "o", color=RUST, ms=7)
        ax.text(s * np.pi / 2, -0.2, lab, ha="center", color=RUST)
    for k in range(-3, 4):
        ax.plot(np.arctan(k), 0, "|", color=INK, ms=10)
        if abs(k) < 3:
            ax.text(np.arctan(k), -0.17, str(k), ha="center", fontsize=9)
    n = np.arange(4, 60)
    ax.plot(np.arctan(n), 0 * n + 0.04, ".", color=BLUE, ms=3)
    ax.text(0.75, 0.38, "$n = 4, 5, \\ldots$", color=BLUE, fontsize=10)
    _arrow(ax, (1.1, 0.33), (1.45, 0.07), color=BLUE)
    _bare(ax, ((-1.9, 1.9), (-0.6, 0.6)))
    ax.set_title("$\\overline{\\mathbb{R}} \\cong [-\\pi/2, \\pi/2]$")
    return fig


# ── застосування ────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-adversarial",
    node=NODE,
    caption="Еквівалентні норми — та сама топологія, але константи залежать від вимірності. У ℝⁿ: B_∞(ε) ⊂ B₂(√n·ε), і ця межа досягається на кутах куба. Ліворуч — ℓ∞-куля атаки (‖δ‖_∞ ≤ ε) між вписаною і описаною ℓ²-кулями. Праворуч — √n для розмірів зображень: на CIFAR-10 (n = 3072) атака з ε = 8/255 у ℓ∞ може мати ℓ²-норму до 1,74, а на ImageNet (n = 150 528) — до 12,2. Тому сертифікат стійкості в одній нормі мало що каже про іншу.",
)
def adversarial(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.3))
    ax = axs[0]
    x, y = _lp_ball(np.inf)
    ax.fill(x, y, color=RUST, alpha=0.12)
    ax.plot(x, y, color=RUST, lw=2, label="$\\|\\delta\\|_\\infty \\leq \\varepsilon$")
    ax.plot(
        *_lp_ball(2, 1), color=GREEN, lw=1.5, ls="--", label="$\\|\\delta\\|_2 \\leq \\varepsilon$"
    )
    ax.plot(
        *_lp_ball(2, np.sqrt(2)),
        color=BLUE,
        lw=1.5,
        ls="--",
        label="$\\|\\delta\\|_2 \\leq \\sqrt{n}\\,\\varepsilon$",
    )
    ax.plot(1, 1, "o", color=INK)
    ax.text(1.05, 1.08, "кут куба", fontsize=10)
    ax.legend(frameon=False, fontsize=9, loc="lower left", bbox_to_anchor=(0.62, -0.05))
    _bare(ax, ((-1.6, 2.4), (-1.6, 1.6)))
    ax.set_title("$n = 2$")
    ax = axs[1]
    n = np.geomspace(1, 3e5, 200)
    eps = 8 / 255
    ax.loglog(n, np.sqrt(n) * eps, color=BLUE, lw=2)
    for nn, lab in ((784, "MNIST"), (3072, "CIFAR-10"), (150528, "ImageNet")):
        ax.plot(nn, np.sqrt(nn) * eps, "o", color=RUST)
        ax.text(nn * 1.3, np.sqrt(nn) * eps * 0.75, f"{lab}\n{np.sqrt(nn) * eps:.2f}", fontsize=9)
    ax.axhline(eps, color=FAINT, ls=":")
    ax.text(1.5, eps * 1.15, "$\\varepsilon = 8/255$", fontsize=9)
    ax.set(
        xlabel="вимірність $n$",
        ylabel="макс. $\\|\\delta\\|_2$ при $\\|\\delta\\|_\\infty \\leq \\varepsilon$",
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-metric-vs-topological",
    node=NODE,
    caption="Які властивості метричні, а які топологічні (с. 58). На прикладі ℕ₁ з двома еквівалентними метриками — |p − q| і |1/p − 1/q|: обидві дискретні (кожна точка ізольована), тож відкриті, замкнені множини, неперервність і збіжність однакові. Але в другій метриці простір обмежений (діаметр < 1), а послідовність 1, 2, 3, … фундаментальна й не збігається — повнота й обмеженість не є топологічними властивостями.",
)
def metric_vs_topological(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 1, figsize=(11, 3.8), gridspec_kw={"height_ratios": [1, 1]})
    p = np.arange(1, 13)
    ax = axs[0]
    ax.plot(p, 0 * p, "o", color=BLUE)
    ax.plot(p, 0 * p, "o", color=BLUE, ms=26, alpha=0.1)
    ax.text(12.6, -0.05, "$\\ldots$", fontsize=14)
    ax.set_title("$d(p, q) = |p - q|$: необмежена, повна", fontsize=11)
    _bare(ax, ((0.3, 13.5), (-0.6, 0.6)))
    ax.set_aspect("auto")
    ax = axs[1]
    q = np.arange(1, 60)
    ax.plot(1 / q, 0 * q, "o", color=RUST, ms=4)
    for k in q[:6]:
        ax.text(1 / k, 0.18, str(k), ha="center", fontsize=9)
    ax.plot(0, 0, "o", mfc="white", mec=RUST)
    ax.text(0, -0.35, "$0 \\notin$ простору", ha="center", fontsize=9, color=RUST)
    ax.set_title(
        "$\\delta(p, q) = |1/p - 1/q|$: обмежена, $1, 2, 3, \\ldots$ фундаментальна без границі",
        fontsize=11,
    )
    _bare(ax, ((-0.08, 1.08), (-0.6, 0.5)))
    ax.set_aspect("auto")
    fig.tight_layout()
    return fig


# ── задачі ──────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-problem-ellipse",
    node=NODE,
    caption="Задача 2: норма ‖x‖_A = √(xᵀAx) для A = [[2, 1], [1, 2]]. Її одинична куля — еліпс з півосями 1/√3 (уздовж (1, 1)) і 1 (уздовж (1, −1)); він лежить між колами радіусів 1/√3 і 1. Звідси ‖x‖₂ ≤ ‖x‖_A ≤ √3‖x‖₂, і константи точні (досягаються на власних векторах).",
)
def problem_ellipse(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(5.5, 5.5))
    a = np.array([[2.0, 1.0], [1.0, 2.0]])
    t = np.linspace(0, 2 * np.pi, 400)
    u = np.c_[np.cos(t), np.sin(t)]
    r = 1 / np.sqrt(np.einsum("ij,jk,ik->i", u, a, u))
    ax.fill(r * u[:, 0], r * u[:, 1], color=BLUE, alpha=0.12)
    ax.plot(r * u[:, 0], r * u[:, 1], color=BLUE, lw=2, label="$\\|x\\|_A = 1$")
    ax.plot(*_lp_ball(2, 1 / np.sqrt(3)), color=GREEN, ls="--", label="$r = 1/\\sqrt{3}$")
    ax.plot(*_lp_ball(2, 1), color=RUST, ls="--", label="$r = 1$")
    v = np.array([1, 1]) / np.sqrt(2)
    _arrow(ax, (0, 0), tuple(v / np.sqrt(3)), color=GREEN)
    _arrow(ax, (0, 0), (v[0], -v[1]), color=RUST)
    ax.legend(frameon=False, loc="upper left", fontsize=9)
    ax.axhline(0, color=FAINT, lw=0.5)
    ax.axvline(0, color=FAINT, lw=0.5)
    _bare(ax, ((-1.2, 1.2), (-1.2, 1.2)))
    return fig


@figure(
    f"{NODE}-problem-finite",
    node=NODE,
    caption="Задача 1: скільки топологій на n точках і скільки з них T₀, T₂. Кількість росте дуже швидко (1, 4, 29, 355, 6942, …), T₀-топологій — це частковим порядкам, а гаусдорфова завжди одна — дискретна. Праворуч — топологія на {a, b, c} як передпорядок спеціалізації: стрілка x → y означає x ∈ замиканню {y}. Тут {a} відкрита, тож її замикання — усе E.",
)
def problem_finite(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    ns = np.arange(1, 5)
    tops = [T.all_topologies(int(n)) for n in ns]
    tot = [len(t) for t in tops]
    t0 = [sum(T.is_t0(x, int(n)) for x in t) for n, t in zip(ns, tops, strict=True)]
    t2 = [sum(T.is_hausdorff(x, int(n)) for x in t) for n, t in zip(ns, tops, strict=True)]
    w = 0.27
    for k, (vals, col, lab) in enumerate(
        ((tot, BLUE, "усі"), (t0, GREEN, "$T_0$"), (t2, RUST, "$T_2$"))
    ):
        ax.bar(ns + (k - 1) * w, vals, w, color=col, label=lab)
        for n, v in zip(ns, vals, strict=True):
            ax.text(n + (k - 1) * w, v * 1.1, str(v), ha="center", fontsize=8)
    ax.set_yscale("log")
    ax.set(xlabel="кількість точок $n$", xticks=ns, ylim=(0.7, 1200))
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    t = T._close([frozenset(), frozenset({0}), frozenset({0, 1}), frozenset({0, 1, 2})])
    _draw_topology(ax, t, "відкриті: $\\{a\\} \\subset \\{a, b\\} \\subset E$")
    rel = T.specialization(t, 3)
    for x, y in rel:
        if x != y and not any((x, z) in rel and (z, y) in rel for z in range(3) if z not in (x, y)):
            _arrow(
                ax, tuple(_PTS[y] + [0.0, 0.05]), tuple(_PTS[x] + [0.0, 0.05]), color=GREEN, rad=0.3
            )
    ax.text(
        0.85,
        1.0,
        "$c \\to b \\to a$\n$b \\in \\overline{\\{a\\}}$, $c \\in \\overline{\\{b\\}}$",
        color=GREEN,
        fontsize=9,
    )
    return fig


@figure(
    f"{NODE}-problem-tents",
    node=NODE,
    caption="Задача 3: B_∞(0, 1/2) = {f : sup|f| < 1/2} відкрита в sup-нормі, але не в L¹. Будь-яка L¹-куля B₁(0, r) містить шапочку висоти 1 і ширини 2/n з 1/n < r — вона поза B_∞(0, 1/2). Сірим — смуга |f| < 1/2.",
)
def problem_tents(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 3.8))
    x = np.linspace(0, 1, 2000)
    ax.axhspan(-0.5, 0.5, color=FAINT, alpha=0.2)
    r = 0.05
    n = 25
    f = T.tent(x, n, centre=0.3)
    ax.plot(
        x,
        f,
        color=RUST,
        lw=1.8,
        label=f"шапочка: $\\|f\\|_1 = 1/{n} < r = {r}$, $\\|f\\|_\\infty = 1$",
    )
    g = 0.3 * np.sin(6 * np.pi * x) * np.exp(-3 * x)
    ax.plot(x, g, color=BLUE, lw=1.4, label="функція з $B_\\infty(0, 1/2)$")
    ax.set(xlabel="$x$", ylim=(-0.6, 1.15))
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    _spines(ax)
    return fig
