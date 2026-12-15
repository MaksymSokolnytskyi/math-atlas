"""Гл. II §6 — топологічний добуток: відкриті прямокутники, три метрики добутку, теорема 17,
роздільна неперервність, топологічні групи; застосування (тор, інтерполяція ваг) і задачі."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LogNorm
from matplotlib.patches import Polygon, Rectangle

from mathkit.core import products as P
from mathkit.figures import figure
from mathkit.figures.analysis.an_02_topology_open_closed import _bare
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.06"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _blob(scale=1.0):
    t = np.linspace(0, 2 * np.pi, 300)
    return (
        scale * np.c_[1.6 * np.cos(t) + 0.3 * np.cos(2 * t), 1.1 * np.sin(t) + 0.25 * np.sin(3 * t)]
    )


@figure(
    f"{NODE}-rectangles",
    node=NODE,
    caption="Топологія добутку. Ліворуч: U ⊂ E₁ × E₂ відкрита, якщо разом з кожною точкою (a, b) містить «відкритий прямокутник» A₁ × A₂ з відкритими A₁ ∋ a, A₂ ∋ b (проєкції — на осях). Сама U прямокутником бути не зобов'язана. Праворуч — одиничні кулі трьох метрик добутку ℝ × ℝ з (II, 6; 1): max(d₁, d₂) — квадрат, тобто добуток куль; √(d₁² + d₂²) — круг; d₁ + d₂ — ромб. Вони вкладені одна в одну з константами, тож задають ту саму топологію добутку.",
)
def rectangles(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    ax = axs[0]
    blob = _blob()
    ax.add_patch(Polygon(blob, closed=True, fc=BLUE, alpha=0.1, ec=BLUE))
    a, b = 0.8, 0.3
    w, h = 0.5, 0.35
    ax.add_patch(Rectangle((a - w, b - h), 2 * w, 2 * h, fc=RUST, alpha=0.18, ec=RUST))
    ax.plot(a, b, "o", color=INK)
    ax.text(a + 0.05, b + 0.05, "$(a, b)$")
    y0, x0 = -1.65, -2.2
    ax.plot([-2.1, 2.3], [y0, y0], color=FAINT, lw=0.8)
    ax.plot([x0, x0], [-1.6, 1.6], color=FAINT, lw=0.8)
    ax.plot([a - w, a + w], [y0, y0], color=RUST, lw=4, solid_capstyle="butt")
    ax.plot([x0, x0], [b - h, b + h], color=RUST, lw=4, solid_capstyle="butt")
    ax.text(a, y0 - 0.22, "$A_1 \\ni a$", color=RUST, ha="center")
    ax.text(x0 - 0.1, b, "$A_2 \\ni b$", color=RUST, ha="right", va="center")
    for xx in (a - w, a + w):
        ax.plot([xx, xx], [y0, b - h], color=RUST, lw=0.5, ls=":")
    for yy in (b - h, b + h):
        ax.plot([x0, a - w], [yy, yy], color=RUST, lw=0.5, ls=":")
    ax.text(-1.2, 0.8, "$U$", color=BLUE, fontsize=14)
    _bare(ax, ((-3.0, 2.4), (-2.0, 1.6)))
    ax = axs[1]
    t = np.linspace(0, 2 * np.pi, 400)
    c, s = np.cos(t), np.sin(t)
    for nrm, col, lab in (
        (np.maximum(abs(c), abs(s)), RUST, "$\\max(d_1, d_2) < 1$"),
        (np.ones_like(t), GREEN, "$\\sqrt{d_1^2 + d_2^2} < 1$"),
        (abs(c) + abs(s), BLUE, "$d_1 + d_2 < 1$"),
    ):
        ax.plot(c / nrm, s / nrm, color=col, lw=2, label=lab)
    ax.axhline(0, color=FAINT, lw=0.5)
    ax.axvline(0, color=FAINT, lw=0.5)
    ax.legend(frameon=False, fontsize=9, loc="upper left", bbox_to_anchor=(0.85, 1.0))
    _bare(ax, ((-1.3, 1.3), (-1.3, 1.3)))
    return fig


@figure(
    f"{NODE}-convergence-anim",
    node=NODE,
    kind="webp",
    fps=8,
    caption="Теорема 17: (x_n, y_n) → (a, b) у добутку ⇔ x_n → a і y_n → b. Прямокутник A × B навколо (a, b) зменшується; з деякого номера в ньому всі члени — бо з n₁ всі x_n ∈ A, а з n₂ всі y_n ∈ B, і досить n ≥ max(n₁, n₂). Тіні на осях — проєкції.",
)
def convergence_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(6, 5))
    n = np.arange(1, 80)
    x = 1 + np.cos(2.2 * n) * 1.5 / n**0.7
    y = 1 + np.sin(1.3 * n) * 1.2 / n**0.6
    sizes = np.geomspace(1.0, 0.08, 24)
    rect = Rectangle((0, 0), 1, 1, fc=RUST, alpha=0.15, ec=RUST)
    ax.add_patch(rect)
    pin = ax.plot([], [], "o", color=BLUE, ms=3)[0]
    pout = ax.plot([], [], "o", color=RUST, ms=3)[0]
    xs = ax.plot([], [], "|", color=BLUE, ms=8)[0]
    ys = ax.plot([], [], "_", color=BLUE, ms=8)[0]
    ax.plot(1, 1, "+", color=INK, ms=10)
    txt = ax.text(-0.85, 2.6, "")
    ax.set(xlim=(-1, 3), ylim=(-0.9, 2.9), aspect="equal", xlabel="$x$", ylabel="$y$")
    _spines(ax)

    def update(i):
        r = sizes[i]
        rect.set_bounds(1 - r, 1 - r, 2 * r, 2 * r)
        ok = (np.abs(x - 1) < r) & (np.abs(y - 1) < r)
        pin.set_data(x[ok], y[ok])
        pout.set_data(x[~ok], y[~ok])
        xs.set_data(x, np.full_like(x, -0.8))
        ys.set_data(np.full_like(y, -0.9), y)
        bad = np.flatnonzero(~ok)
        n0 = int(bad[-1]) + 2 if len(bad) else 1
        txt.set_text(f"$r = {r:.2f}$: усі з $n \\geq {n0}$")
        return rect, pin, pout, xs, ys, txt

    return FuncAnimation(fig, update, frames=len(sizes), blit=False)


@figure(
    f"{NODE}-separate-continuity",
    node=NODE,
    caption="(II, 6; 3): f(x, y) = xy/(x² + y²), f(0, 0) = 0. Ліворуч — лінії рівня: f стала на кожній прямій y = mx (значення m/(1 + m²)), тож у нулі вона розривна. Але на осях f ≡ 0, і при фіксованому x = a функція y ↦ f(a, y) неперервна. Праворуч — такі зрізи для a = 0, 0,05, 0,2, 1: кожен неперервний, але чим ближче a до нуля, тим крутіше вони піднімаються до значення 1/2 при y = a. Роздільна неперервність не дає неперервності.",
)
def separate_continuity(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.6))
    ax = axs[0]
    t = np.linspace(-1, 1, 401)
    xx, yy = np.meshgrid(t, t)
    cs = ax.contourf(
        xx, yy, P.schwartz_fn(xx, yy), levels=np.linspace(-0.5, 0.5, 21), cmap="RdBu_r"
    )
    cs.set_rasterized(True)
    fig.colorbar(cs, ax=ax, shrink=0.8)
    ax.axhline(0, color=INK, lw=1.5)
    ax.axvline(0, color=INK, lw=1.5)
    ax.text(0.55, 0.05, "$f = 0$", fontsize=10)
    ax.set(aspect="equal", xlabel="$x$", ylabel="$y$")
    ax = axs[1]
    y = np.linspace(-1, 1, 2001)
    for a, col in zip((0.0, 0.05, 0.2, 1.0), PALETTE, strict=False):
        ax.plot(y, P.schwartz_fn(a, y), color=col, label=f"$a = {a}$")
    ax.set(xlabel="$y$", ylabel="$f(a, y)$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-problem-unbounded",
    node=NODE,
    caption="Задача 2: f(x, y) = xy/(x⁴ + y²), f(0, 0) = 0 роздільно неперервна, але не обмежена в жодному околі нуля: на параболі y = x² вона дорівнює 1/(2x). Ліворуч — |f| у логарифмічній шкалі: «хребет» уздовж параболи стає дедалі вищим при наближенні до нуля. Праворуч — значення на осях (0), на прямій y = x (→ 0) і на параболі (→ ∞).",
)
def problem_unbounded(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.6))
    ax = axs[0]
    t = np.linspace(-0.5, 0.5, 501)
    xx, yy = np.meshgrid(t, t)
    z = np.abs(P.unbounded_fn(xx, yy)) + 1e-3
    im = ax.pcolormesh(
        xx, yy, z, norm=LogNorm(1e-2, 1e2), cmap="magma_r", shading="auto", rasterized=True
    )
    fig.colorbar(im, ax=ax, shrink=0.8, label="$|f|$")
    ax.plot(t, t**2, color=BLUE, lw=1, ls="--")
    ax.set(aspect="equal", xlabel="$x$", ylabel="$y$")
    ax = axs[1]
    s = np.geomspace(0.5, 1e-3, 200)
    ax.loglog(s, P.unbounded_fn(s, s**2), color=RUST, lw=2, label="$y = x^2$: $1/(2x)$")
    ax.loglog(s, P.unbounded_fn(s, s), color=BLUE, label="$y = x$: $\\to 0$")
    ax.invert_xaxis()
    ax.set(xlabel="$x \\to 0$", ylabel="$f$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-torus",
    node=NODE,
    caption="Тор T² = S¹ × S¹ — добуток двох кіл. Дані про кути (тут — двогранні кути φ, ψ білкового ланцюга, синтетичний «графік Рамачандрана») живуть саме на ньому. Ліворуч — квадрат [−π, π]² зі склеєними протилежними сторонами: точки P і Q біля протилежних країв близькі на торі (руда стрілка через край), хоча евклідова відстань у квадраті велика. Праворуч — ті самі точки на торі в ℝ³: кластер, розрізаний краєм квадрата, на торі суцільний.",
)
def torus(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(12, 4.8))
    ax = fig.add_subplot(1, 2, 1)
    clusters = [((-1.2, 2.6), 0.35, 250), ((-2.0, -0.6), 0.3, 200), ((1.2, 0.4), 0.3, 80)]
    pts = np.concatenate([c + s * rng.standard_normal((m, 2)) for c, s, m in clusters])
    pts = (pts + np.pi) % (2 * np.pi) - np.pi
    ax.plot(*pts.T, ".", color=BLUE, ms=2.5, alpha=0.6)
    p, q = np.array([-1.2, 3.0]), np.array([-1.0, -3.0])
    ax.plot(*np.c_[p, q], color=FAINT, ls=":", lw=1.2)
    ax.annotate(
        "", xy=(-1.05, np.pi), xytext=p, arrowprops={"arrowstyle": "-", "color": RUST, "lw": 2}
    )
    ax.annotate(
        "", xy=q, xytext=(-1.05, -np.pi), arrowprops={"arrowstyle": "->", "color": RUST, "lw": 2}
    )
    for pt, lab in ((p, "$P$"), (q, "$Q$")):
        ax.plot(*pt, "o", color=RUST)
        ax.text(pt[0] - 0.4, pt[1] - 0.1, lab, color=RUST)
    d_t = float(P.torus_dist(p, q))
    d_e = float(np.linalg.norm(p - q))
    ax.text(0.3, -2.7, f"на торі: {d_t:.2f}\nу квадраті: {d_e:.2f}", fontsize=10)
    ax.set(
        xlim=(-np.pi, np.pi),
        ylim=(-np.pi, np.pi),
        aspect="equal",
        xlabel="$\\varphi$",
        ylabel="$\\psi$",
    )
    for side in ("left", "right", "top", "bottom"):
        ax.spines[side].set_color(GREEN)
        ax.spines[side].set_linewidth(1.5)
    ax = fig.add_subplot(1, 2, 2, projection="3d")
    big_r, r = 2.0, 0.8
    u, v = np.meshgrid(np.linspace(-np.pi, np.pi, 60), np.linspace(-np.pi, np.pi, 30))
    ax.plot_surface((big_r + r * np.cos(v)) * np.cos(u), (big_r + r * np.cos(v)) * np.sin(u), r * np.sin(v),
                    color="#dde5ee", alpha=0.35, linewidth=0, rasterized=True)  # fmt: skip
    phi, psi = pts[:, 0], pts[:, 1]
    ax.scatter((big_r + r * np.cos(psi)) * np.cos(phi), (big_r + r * np.cos(psi)) * np.sin(phi), r * np.sin(psi),
               s=2, color=BLUE, depthshade=False)  # fmt: skip
    ax.set_box_aspect((1, 1, 0.4))
    ax.set_axis_off()
    ax.view_init(45, -60)
    return fig


@figure(
    f"{NODE}-inverse-continuity",
    node=NODE,
    caption="GL_n — топологічна група: множення і обернення неперервні. Для A з σ_min = 1 збурення E дає ‖(A + E)⁻¹ − A⁻¹‖ ≤ ‖A⁻¹‖²‖E‖/(1 − ‖A⁻¹‖‖E‖) (пунктир). Поки ‖E‖ мала, похибка лінійна по ‖E‖ — неперервність; коли ‖E‖ підходить до σ_min = 1/‖A⁻¹‖, оцінка вибухає: A + E може стати виродженою, і на межі GL_n обернення розривне.",
)
def inverse_continuity(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 4.3))
    q1, _ = np.linalg.qr(rng.standard_normal((4, 4)))
    q2, _ = np.linalg.qr(rng.standard_normal((4, 4)))
    a = q1 @ np.diag([4.0, 3.0, 2.0, 1.0]) @ q2.T
    direction = rng.standard_normal((4, 4))
    direction /= np.linalg.norm(direction, 2)
    scales = np.geomspace(1e-4, 0.95, 60)
    errs, bounds = zip(*(P.inverse_perturbation(a, s * direction) for s in scales), strict=True)
    worst = [P.inverse_perturbation(a, -s * np.outer(q1[:, 3], q2[:, 3]))[0] for s in scales]
    ax.loglog(scales, errs, "o", color=BLUE, ms=3, label="випадковий напрям $E$")
    ax.loglog(
        scales, worst, "s", color=RUST, ms=3, label="найгірший напрям $-s\\,u_{\\min} v_{\\min}^T$"
    )
    ax.loglog(scales, bounds, color=INK, ls="--", label="оцінка")
    ax.axvline(1, color=FAINT, ls=":")
    ax.text(0.55, 2e-4, "$\\sigma_{\\min} = 1$", color=FAINT)
    ax.set(xlabel="$\\|E\\|_2$", ylabel="$\\|(A+E)^{-1} - A^{-1}\\|_2$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-problem-rn",
    node=NODE,
    caption="Задача 3: у ℝ^ℕ з топологією добутку збіжність — покоординатна (теорема 17 для зліченного добутку). Одиничні вектори e_n збігаються до 0: кожна координата з часом стає 0. Метрика ρ(x, y) = Σ 2^{−k} min(|x_k − y_k|, 1) задає цю топологію, і ρ(e_n, 0) = 2^{−n}. Але в sup-нормі ‖e_n‖_∞ = 1 — у ℓ^∞ послідовність не збігається: на нескінченних добутках «природна» норма дає іншу, сильнішу топологію.",
)
def problem_rn(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2))
    ax = axs[0]
    for j, n in enumerate((1, 3, 6, 10)):
        e = P.unit_vector(n, 12)
        ax.bar(np.arange(1, 13) + 0.2 * (j - 1.5), e, 0.18, color=PALETTE[j], label=f"$e_{{{n}}}$")
    ax.set(xlabel="координата $k$", xticks=range(1, 13))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[1]
    n = np.arange(1, 31)
    rho = [P.sequence_metric(P.unit_vector(k, 60), np.zeros(60)) for k in n]
    ax.semilogy(n, rho, "o-", color=BLUE, ms=4, label="$\\rho(e_n, 0) = 2^{-n}$")
    ax.semilogy(
        n, np.ones_like(n, dtype=float), "s-", color=RUST, ms=3, label="$\\|e_n\\|_\\infty = 1$"
    )
    ax.set(xlabel="$n$", ylim=(1e-10, 5))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-problem-diagonal",
    node=NODE,
    caption="Задача 5: діагональ Δ = {(x, x)} замкнена в E × E ⇔ E гаусдорфів. Ліворуч — ℝ: точка (a, b) з a ≠ b має відкритий прямокутник U × V (U ∋ a, V ∋ b неперетинні), що не зачіпає діагоналі. Праворуч — добуток простору Серпінського {a, b} на себе: найменший окіл кожної з чотирьох точок містить (a, a) ∈ Δ, тож замикання Δ — увесь добуток.",
)
def problem_diagonal(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    ax = axs[0]
    ax.plot([-1, 3], [-1, 3], color=BLUE, lw=2)
    ax.text(2.4, 2.6, "$\\Delta$", color=BLUE, fontsize=13)
    a, b = 2.0, 0.4
    ax.add_patch(Rectangle((a - 0.5, b - 0.5), 1.0, 1.0, fc=RUST, alpha=0.18, ec=RUST))
    ax.plot(a, b, "o", color=RUST)
    ax.text(a + 0.06, b + 0.08, "$(a, b)$", color=RUST)
    ax.text(a, b - 0.75, "$U \\times V$", color=RUST, ha="center")
    ax.set(xlim=(-1, 3), ylim=(-1, 3), aspect="equal", xlabel="$x$", ylabel="$y$")
    _spines(ax)
    ax = axs[1]
    pos = {0: (0, 0), 1: (0, 1), 2: (1, 0), 3: (1, 1)}
    names = {0: "(a,a)", 1: "(a,b)", 2: "(b,a)", 3: "(b,b)"}
    from mathkit.core import topologies as T

    s = T._close([frozenset(), frozenset({0}), frozenset({0, 1})])
    prod = P.product_topology(s, 2, s, 2)
    for k, col in ((1, GREEN), (2, PURPLE)):
        u = T.minimal_open(prod, k)
        xs = [pos[i][0] for i in u]
        ys = [pos[i][1] for i in u]
        pad = 0.18 + 0.05 * k
        ax.add_patch(Rectangle((min(xs) - pad, min(ys) - pad), max(xs) - min(xs) + 2 * pad,
                               max(ys) - min(ys) + 2 * pad, fc="none", ec=col, lw=1.3, ls="--"))  # fmt: skip
    for i, (x, y) in pos.items():
        on_diag = i in P.diagonal(2)
        ax.plot(x, y, "o", color=BLUE if on_diag else INK, ms=10)
        ax.text(x + 0.08, y + 0.12, f"${names[i]}$", fontsize=10)
    ax.text(-0.35, 1.55, "найменші околи $(a,b)$ і $(b,a)$ містять $(a,a)$", fontsize=9)
    _bare(ax, ((-0.6, 1.7), (-0.6, 1.8)))
    return fig


@figure(
    f"{NODE}-weight-interpolation",
    node=NODE,
    caption="Простір ваг мережі — топологічний векторний простір, тож (λ, w, w′) ↦ (1 − λ)w + λw′ неперервне, і лінійна інтерполяція між двома розв'язками — неперервний шлях, уздовж якого втрата змінюється неперервно. Іграшкова втрата L(w) = (w₁w₂ − 1)² + 0,05‖w‖² має два мінімуми біля ±(1, 1). Прямий шлях між ними проходить через бар'єр у нулі. Тут бар'єр неминучий: на будь-якому неперервному шляху добуток w₁w₂ змінює знак, тож перетинає 0, а там L ≥ 1 (теорема про проміжне значення, §02.09). Так досліджують «зв'язність мод» нейромереж: у справжніх мережах мінімуми часто з'єднані кривими без бар'єру.",
)
def weight_interpolation(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.6))

    def loss(w1, w2):
        return (w1 * w2 - 1) ** 2 + 0.05 * (w1**2 + w2**2)

    ax = axs[0]
    t = np.linspace(-2, 2, 301)
    xx, yy = np.meshgrid(t, t)
    cs = ax.contourf(
        xx, yy, loss(xx, yy), levels=np.linspace(0, 3, 25), cmap="Blues_r", extend="max"
    )
    cs.set_rasterized(True)
    lam = np.linspace(0, 1, 200)
    w0, w1 = np.array([1.0, 1.0]) * 0.97, np.array([-1.0, -1.0]) * 0.97
    line = (1 - lam)[:, None] * w0 + lam[:, None] * w1
    ax.plot(*line.T, color=RUST, lw=2, label="лінійна інтерполяція")
    ax.plot(*w0, "o", color=INK)
    ax.plot(*w1, "o", color=INK)
    ax.set(aspect="equal", xlabel="$w_1$", ylabel="$w_2$")
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    ax = axs[1]
    ax.plot(lam, loss(*line.T), color=RUST, lw=2, label="уздовж прямої")
    ax.set(xlabel="$\\lambda$", ylabel="$L((1-\\lambda) w + \\lambda w')$")
    ax.legend(frameon=False, fontsize=9)
    ax.axhline(1, color=FAINT, ls=":")
    ax.text(0.02, 1.05, "$L \\geq 1$ на осях", color=FAINT, fontsize=9)
    _spines(ax)
    return fig
