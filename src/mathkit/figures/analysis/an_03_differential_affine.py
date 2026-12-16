"""Гл. III §1 — афінні простори: точки й вектори (Шаль, вибір початку), барицентри й опуклість
(увага трансформера як барицентр), афінні многовиди, щільна гіперплощина, Коші — Шварц через
дискримінант, Грам — Шмідт, Ріс і натуральний градієнт, псевдоевклідова площина й закон інерції."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import affine as A
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.03.01"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _arrow(ax, a, b, color, lw=1.8, **kw):
    ax.annotate("", b, a, arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw, **kw})


@figure(
    f"{NODE}-points-vectors",
    node=NODE,
    caption="Точки й вектори. Ліворуч: співвідношення Шаля ab⃗ + bc⃗ + ca⃗ = 0 — обхід трикутника повертає в початок. Праворуч: ті самі три точки в двох системах координат з різними початками O і O′. Координати точок різні — це вектори від різних початків. Різниці b − a від початку не залежать. У афінному просторі «нуль» не виділений, тому сума точок a + b безглузда, а різниця b − a і барицентр — означені.",
)
def points_vectors(rng: np.random.Generator) -> plt.Figure:
    a, b, c = np.array([0.5, 0.6]), np.array([3.2, 1.2]), np.array([1.6, 2.9])
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    ax = axs[0]
    for p, q, col, lab in [
        (a, b, BLUE, "$\\vec{ab}$"),
        (b, c, GREEN, "$\\vec{bc}$"),
        (c, a, RUST, "$\\vec{ca}$"),
    ]:
        _arrow(ax, p, q, col, lw=2.2)
        m = (p + q) / 2
        ax.text(
            *(m + 0.15 * np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)),
            lab,
            color=col,
        )
    for p, lab in [(a, "$a$"), (b, "$b$"), (c, "$c$")]:
        ax.plot(*p, "o", color=INK)
        ax.text(p[0] + 0.08, p[1] - 0.25, lab)
    ax.set_title("$\\vec{ab}+\\vec{bc}+\\vec{ca}=\\vec 0$")
    ax.set(aspect="equal", xlim=(0, 3.8), ylim=(0, 3.4))
    ax.axis("off")
    ax = axs[1]
    o1, o2 = np.array([0.0, 0.0]), np.array([2.6, -0.4])
    for o, col, lab in [(o1, PURPLE, "O"), (o2, GOLD, "O'")]:
        ax.plot(*o, "s", color=col, ms=7)
        ax.text(o[0] - 0.1, o[1] - 0.35, f"${lab}$", color=col)
        for p in (a, b):
            _arrow(ax, o, p, col, lw=1, ls="--", alpha=0.7)
    _arrow(ax, a, b, BLUE, lw=2.4)
    ax.text(1.7, 1.05, "$b-a$", color=BLUE)
    for p, lab in [(a, "a"), (b, "b")]:
        ax.plot(*p, "o", color=INK)
        ax.text(p[0] - 0.05, p[1] + 0.18, f"${lab}$")
        ax.text(p[0] + 0.1, p[1] - 0.35, f"O: ({p[0]:.1f}, {p[1]:.1f})", color=PURPLE, fontsize=8)
        ax.text(
            p[0] + 0.1,
            p[1] - 0.6,
            f"O′: ({p[0] - o2[0]:.1f}, {p[1] - o2[1]:.1f})",
            color=GOLD,
            fontsize=8,
        )
    ax.set_title("координати залежать від початку, $b-a$ — ні")
    ax.set(aspect="equal", xlim=(-0.5, 4.3), ylim=(-1.2, 2.2))
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-barycenters",
    node=NODE,
    caption="Барицентри й опуклість. Ліворуч: барицентр трьох точок з масами 1, 2, 3 — можна будувати послідовно: спершу барицентр двох (на відрізку), потім з третьою. Посередині: 3000 барицентрів з випадковими масами ≥ 0 заповнюють опуклу оболонку (опукла множина = замкнена щодо таких барицентрів). Маси довільного знаку з ненульовою сумою дають усю афінну оболонку — точки поза трикутником (сірі). Праворуч — ML: вихід голови уваги Σ softmax(qᵀkᵢ)·vᵢ — барицентр значень vᵢ з додатними масами. Тому він завжди лежить в опуклій оболонці значень. Що різкіший softmax (вища температура → нижча), то ближче до вершини.",
)
def barycenters(rng: np.random.Generator) -> plt.Figure:
    pts = np.array([[0.0, 0.0], [3.0, 0.4], [1.2, 2.6]])
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.4))
    ax = axs[0]
    w = np.array([1.0, 2.0, 3.0])
    g12 = A.barycenter(pts[:2], w[:2])
    g = A.barycenter(pts, w)
    ax.fill(*pts.T, color=FAINT, alpha=0.3)
    ax.plot(*np.c_[pts[0], pts[1]], color=BLUE, lw=1)
    ax.plot(*np.c_[g12, pts[2]], color=GREEN, lw=1, ls="--")
    for p, m in zip(pts, w, strict=True):
        ax.plot(*p, "o", color=INK, ms=4 + 3 * m)
        ax.text(p[0] + 0.1, p[1] + 0.1, f"$m={m:.0f}$")
    ax.plot(*g12, "D", color=BLUE)
    ax.text(g12[0], g12[1] - 0.3, "$G_{12}$, маса 3", color=BLUE, fontsize=9)
    ax.plot(*g, "*", color=RUST, ms=14)
    ax.text(g[0] + 0.12, g[1], "$G$", color=RUST)
    ax.set(aspect="equal", title="послідовна побудова")
    ax.axis("off")
    ax = axs[1]
    cloud = np.array([A.barycenter(pts, ww) for ww in rng.dirichlet(np.ones(3), 3000)])
    wild = []
    while len(wild) < 600:
        ww = rng.normal(size=3)
        if abs(ww.sum()) > 0.4:
            wild.append(A.barycenter(pts, ww))
    wild = np.array(wild)
    wild = wild[np.abs(wild).max(1) < 5]
    ax.scatter(*wild.T, s=2, color="#bbbbbb")
    ax.scatter(*cloud.T, s=2, color=BLUE)
    ax.plot(*np.r_[pts, pts[:1]].T, color=INK, lw=1)
    ax.set(aspect="equal", xlim=(-2.5, 5), ylim=(-2.5, 4.5), title="маси $\\geq 0$ / довільні")
    ax.axis("off")
    ax = axs[2]
    vals = np.array([[0.0, 0.0], [3.0, 0.3], [2.2, 2.4], [0.3, 2.0]])
    keys = rng.normal(size=(4, 3))
    q = rng.normal(size=3)
    ax.fill(*vals[[0, 1, 2, 3]].T, color=FAINT, alpha=0.3)
    for p in vals:
        ax.plot(*p, "o", color=INK)
    for temp, col in [(4.0, GREEN), (1.0, BLUE), (0.25, PURPLE), (0.05, RUST)]:
        s = keys @ q / temp
        wts = np.exp(s - s.max())
        out = A.barycenter(vals, wts)
        ax.plot(*out, "*", color=col, ms=12, label=f"температура {temp:g}")
    ax.legend(frameon=False, fontsize=8, loc="lower center", ncol=2)
    ax.set(aspect="equal", ylim=(-1.4, 2.7), title="увага: $\\sum_i \\mathrm{softmax}_i\\, v_i$")
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-subspaces",
    node=NODE,
    caption="Афінні многовиди в ℝ³. Дві площини (розмірності p = q = 2) перетинаються по прямій (i = 1), а породжують увесь простір (s = 3): p + q = i + s, 2 + 2 = 1 + 3. Пунктирна площина паралельна синій: той самий напрямок F⃗, інший зсув a + F⃗. «Аксіома Евкліда» тут — теорема: через кожну точку a проходить рівно один многовид, паралельний даному.",
)
def subspaces(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(projection="3d")
    s = np.linspace(-1, 1, 2)
    u, v = np.meshgrid(s, s)
    ax.plot_surface(u, v, 0 * u, color=BLUE, alpha=0.25)
    ax.plot_surface(u, v, 0 * u + 0.9, color=BLUE, alpha=0.08)
    ax.plot_wireframe(u, v, 0 * u + 0.9, color=BLUE, lw=0.6, linestyle="--")
    ax.plot_surface(u, 0 * u, v, color=GREEN, alpha=0.25)
    ax.plot([-1, 1], [0, 0], [0, 0], color=RUST, lw=3)
    ax.text(1.05, 0, 0, "$i = 1$", color=RUST)
    ax.scatter([0.3], [0.5], [0.9], color=INK)
    ax.text(0.35, 0.5, 1.0, "$a$")
    ax.set_box_aspect((1, 1, 0.9))
    ax.set_axis_off()
    ax.view_init(elev=20, azim=-55)
    return fig


@figure(
    f"{NODE}-dense-hyperplane",
    node=NODE,
    caption="Теорема 2, 3°: гіперплощина, задана розривною формою, щільна. Простір — многочлени з нормою max на [0, 1], форма f(P) = P(3) — розривна. Гіперплощина H = {P : P(3) = 0}. Для будь-якого P (чорний, P(3) ≠ 0) многочлени Pₖ = P − P(3)·(x/3)ᵏ лежать у H. На [0, 1] вони зливаються з P (ліворуч, відхилення ≤ |P(3)|·3⁻ᵏ), хоча на [0, 3] (праворуч) їх «хвіст» тягнеться до нуля в точці 3. Норма бачить лише [0, 1] — тому H щільна.",
)
def dense_hyperplane(rng: np.random.Generator) -> plt.Figure:
    p = np.array([0.5, -1.0, 1.0])  # 0.5x² − x + 1, P(3) = 2.5
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 3.9))
    t1 = np.linspace(0, 1, 300)
    t3 = np.linspace(0, 3.05, 400)
    cols = [GOLD, GREEN, BLUE, PURPLE]
    for ax, t in [(axs[0], t1), (axs[1], t3)]:
        ax.plot(t, np.polyval(p, t), color=INK, lw=2.2, label="$P$, $P(3)=2.5$")
        for k, c in zip((1, 2, 4, 8), cols, strict=True):
            ax.plot(
                t, np.polyval(A.project_to_kernel(p, k), t), color=c, lw=1.3, label=f"$P_{{{k}}}$"
            )
        _spines(ax)
    axs[0].set_title("на $[0,1]$: $P_k \\to P$ у нормі")
    axs[0].legend(frameon=False, fontsize=9)
    axs[1].axvspan(0, 1, color=FAINT, alpha=0.3)
    axs[1].plot([3], [0], "o", color=RUST)
    axs[1].annotate(
        "$P_k(3)=0$", (3, 0), (2.2, -1.8), arrowprops={"arrowstyle": "->", "color": RUST}
    )
    axs[1].set_title("на $[0,3]$: усі $P_k$ проходять через $(3, 0)$")
    return fig


@figure(
    f"{NODE}-cauchy-schwarz",
    node=NODE,
    caption="Доведення Коші — Шварца (III, 1; 12): тричлен λ ↦ B(X + λY, X + λY) = B(X,X) + 2λB(X,Y) + λ²B(Y,Y) невід'ємний, тож його дискримінант ≤ 0, а це і є B(X,Y)² ≤ B(X,X)B(Y,Y). Для непропорційних X, Y (кути 90°, 60°, 30°) парабола строго вища за нуль — нерівність строга. Для пропорційних (0°) вона торкається нуля в λ = −X/Y: X + λY = 0, рівність.",
)
def cauchy_schwarz(rng: np.random.Generator) -> plt.Figure:
    lam = np.linspace(-2.5, 1.0, 300)
    x = np.array([1.0, 0.0])
    fig, ax = plt.subplots(figsize=(7.5, 4))
    for ang, c in zip((90, 60, 30, 0), (GREEN, BLUE, PURPLE, RUST), strict=True):
        th = np.deg2rad(ang)
        y = 0.8 * np.array([np.cos(th), np.sin(th)])
        vals = [np.sum((x + l_ * y) ** 2) for l_ in lam]
        ax.plot(lam, vals, color=c, label=f"кут {ang}°")
    ax.axhline(0, color=INK, lw=0.8)
    ax.set(xlabel="$\\lambda$", ylabel="$B(X+\\lambda Y, X+\\lambda Y)$", ylim=(-0.2, 3))
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-gram-schmidt-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Теорема 2₅ (індукція = алгоритм Грама — Шмідта). Крок 1: e₁ = f₁/‖f₁‖. Крок 2: від f₂ віднімаємо проєкцію на e₁ — залишок лежить у гіперплощині H₁ ⊥ e₁; нормуємо. Крок 3: від f₃ віднімаємо проєкції на e₁, e₂. На кожному кроці задача зводиться до простору на 1 вимір менше — так і побудована індукція Шварца. У чисельній лінійній алгебрі це QR-розклад.",
)
def gram_schmidt_anim(rng: np.random.Generator) -> FuncAnimation:
    f = np.array([[1.0, 0.2, 0.1], [0.8, 1.0, 0.1], [0.5, 0.6, 1.0]])
    e = A.gram_schmidt(f)
    fig = plt.figure(figsize=(6, 5.6))
    ax = fig.add_subplot(projection="3d")
    n_per = 20
    frames = np.arange(3 * n_per + 15)

    def draw_vec(v, c, lw=2.2, ls="-"):
        ax.plot([0, v[0]], [0, v[1]], [0, v[2]], color=c, lw=lw, ls=ls)
        ax.scatter(*v, color=c, s=12)

    def update(k):
        ax.clear()
        ax.set(xlim=(-0.2, 1.2), ylim=(-0.2, 1.2), zlim=(-0.2, 1.2))
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev=22, azim=30 + 0.6 * k)
        ax.set_axis_off()
        for v in f:
            draw_vec(v, "#bbbbbb", lw=1)
        step, s = divmod(min(k, 3 * n_per - 1), n_per)
        s = (s + 1) / n_per
        for i in range(step):
            draw_vec(e[i], [BLUE, GREEN, RUST][i])
        v = f[step]
        resid = v - sum((v @ e[i]) * e[i] for i in range(step))
        cur = (1 - s) * v + s * resid / np.linalg.norm(resid)
        draw_vec(cur, [BLUE, GREEN, RUST][step], ls="--" if s < 1 else "-")
        if step == 2 or k >= 3 * n_per:
            u, w = np.meshgrid(np.linspace(-0.2, 1, 2), np.linspace(-0.2, 1, 2))
            ax.plot_surface(u * e[0][0] + w * e[1][0], u * e[0][1] + w * e[1][1],
                            u * e[0][2] + w * e[1][2], color=FAINT, alpha=0.15)  # fmt: skip
        ax.text2D(0.02, 0.94, f"крок {step + 1}: $e_{step + 1}$", transform=ax.transAxes)

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-riesz-gradient",
    node=NODE,
    caption="Теорема Ріса і градієнт. Диференціал функції — лінійна форма α (ковектор); «градієнт» — вектор Y, що її представляє: α(X) = (X|Y). Але Y залежить від скалярного добутку! Ліворуч: лінії рівня α (сірі) і представники Y для евклідового добутку (синій, ⊥ лініям рівня) та для добутку з матрицею G (червоний: «одиничне коло» — еліпс, Y = G⁻¹α). Праворуч — ML: градієнтний спуск на витягнутій квадратичній функції. Евклідовий градієнт зигзагує, а градієнт за метрикою G = гессіан (ньютонівський/натуральний градієнт) веде прямо в мінімум.",
)
def riesz_gradient(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.8))
    ax = axs[0]
    alpha = np.array([1.0, 0.6])
    g = np.array([[1.0, 0.0], [0.0, 4.0]])
    xx, yy = np.meshgrid(np.linspace(-2, 2, 200), np.linspace(-2, 2, 200))
    ax.contour(xx, yy, alpha[0] * xx + alpha[1] * yy, levels=9, colors="#bbbbbb", linewidths=0.8)
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color=BLUE, lw=0.8, ls=":")
    ell = np.c_[np.cos(t), np.sin(t)] @ np.linalg.inv(np.linalg.cholesky(g)).T
    ax.plot(*ell.T, color=RUST, lw=0.8, ls=":")
    y_e = A.riesz_vector(alpha, np.eye(2)).real
    y_g = A.riesz_vector(alpha, g).real
    _arrow(ax, (0, 0), y_e, BLUE, lw=2.2)
    _arrow(ax, (0, 0), y_g, RUST, lw=2.2)
    ax.text(*(y_e + 0.08), "$Y$ для $G=E$", color=BLUE)
    ax.text(y_g[0] + 0.05, y_g[1] - 0.25, "$Y=G^{-1}\\alpha$", color=RUST)
    ax.set(aspect="equal", xlim=(-2, 2), ylim=(-2, 2), title="одна форма — різні градієнти")
    ax.axis("off")
    ax = axs[1]
    h = np.diag([1.0, 15.0])
    f = lambda x: 0.5 * x @ h @ x  # noqa: E731
    xx, yy = np.meshgrid(np.linspace(-3.2, 3.2, 200), np.linspace(-1.2, 1.2, 200))
    ax.contour(xx, yy, 0.5 * (xx**2 + 15 * yy**2), levels=12, colors="#cccccc", linewidths=0.7)
    x0 = np.array([-3.0, 0.8])
    for metric, lr, c, lab in [(np.eye(2), 0.12, BLUE, "евклідовий градієнт"),
                               (h, 0.5, RUST, "градієнт за метрикою $G=H$")]:  # fmt: skip
        x = x0.copy()
        path = [x.copy()]
        for _ in range(25):
            x = x - lr * A.riesz_vector(h @ x, metric).real
            path.append(x.copy())
        path = np.array(path)
        ax.plot(*path.T, "o-", color=c, ms=3, lw=1.2, label=lab)
    ax.plot(0, 0, "*", color=INK, ms=10)
    ax.set(aspect="equal", title=f"$f(x)=\\frac{{1}}{{2}} x^\\top Hx$, $f(x_0)={f(x0):.1f}$")
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-light-cone",
    node=NODE,
    caption="Псевдоевклідова площина (x, t) з формою x² − t² (c = 1). Ізотропний конус — прямі t = ±x: ненульові вектори з (X|X) = 0. Гіперболи x² − t² = ±1 — «одиничні кола». Ортонормовані базиси (e₁, e₀) з (e₁|e₁) = 1, (e₀|e₀) = −1 — це перетворення Лоренца (бусти) зі швидкостями v = 0, 0.4, 0.7. Вектори e₀ лежать на гіперболі t² − x² = 1, e₁ — на x² − t² = 1. У кожному базисі один квадрат +1 і один −1: закон інерції.",
)
def light_cone(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    s = np.linspace(-1.6, 1.6, 200)
    ax.plot(np.cosh(s), np.sinh(s), color=FAINT)
    ax.plot(-np.cosh(s), np.sinh(s), color=FAINT)
    ax.plot(np.sinh(s), np.cosh(s), color=FAINT)
    ax.plot(np.sinh(s), -np.cosh(s), color=FAINT)
    ax.plot([-2.5, 2.5], [-2.5, 2.5], color=GOLD, lw=1.5)
    ax.plot([-2.5, 2.5], [2.5, -2.5], color=GOLD, lw=1.5)
    ax.text(-2.4, 2.15, "ізотропний конус $t=\\pm x$", color=GOLD)
    for v, c in [(0.0, INK), (0.4, BLUE), (0.7, RUST)]:
        b = np.linalg.inv(A.boost(v))
        e1, e0 = b[:, 0], b[:, 1]
        _arrow(ax, (0, 0), e1, c, lw=2)
        _arrow(ax, (0, 0), e0, c, lw=2)
        ax.text(e1[0] + 0.05, e1[1] - 0.12, f"$e_1$ (v={v:g})", color=c, fontsize=8)
        ax.text(e0[0] + 0.05, e0[1] + 0.05, "$e_0$", color=c, fontsize=9)
    ax.axhline(0, color="#dddddd", lw=0.6)
    ax.axvline(0, color="#dddddd", lw=0.6)
    ax.set(aspect="equal", xlim=(-2.5, 2.5), ylim=(-2.5, 2.5), xlabel="$x$", ylabel="$t$")
    _spines(ax)
    return fig
