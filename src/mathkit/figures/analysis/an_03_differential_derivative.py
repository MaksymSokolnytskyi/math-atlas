"""Гл. III §3 — похідна відображення афінних просторів: контрприклад (III, 3; 9) до похідної вздовж
вектора, означення повної похідної як границі масштабованих приростів (анімація), матриця Якобі
й якобіан, дотична площина, контингенція, похідна білінійного відображення, норма |||·|||₁,
ℂ- і ℝ-похідні, лінеаризація невизначеності (дельта-метод)."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import SymLogNorm
from matplotlib.patches import Ellipse, Polygon, Rectangle

from mathkit.core import derivatives as D
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

NODE = "an.03.03"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _arrow(ax, p, v, color, lw=1.8):
    ax.annotate(
        "",
        (p[0] + v[0], p[1] + v[1]),
        p,
        arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw},
    )


@figure(
    f"{NODE}-directional-trap",
    node=NODE,
    caption="Контрприклад Шварца (III, 3; 9): f = x⁵/((y−x²)² + x⁸). Ліворуч: на параболі y = x² функція дорівнює 1/x³ і вибухає біля нуля, тож f розривна в нулі. У центрі: проте на кожній прямій t ↦ f(tX, tY) функція гладка в t = 0 (на прямих, що не лежать на осі x, — як t³, на осі x — як t). Праворуч: похідна вздовж одиничного вектора під кутом α — це cos α лише при α = 0, π, і 0 в усіх інших напрямах. Це не лінійна функція вектора: якби повна похідна L існувала, вийшло б L·X = cos α (пунктир).",
)
def directional_trap(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.4))
    ax = axs[0]
    xx, yy = np.meshgrid(np.linspace(-0.5, 0.5, 500), np.linspace(-0.15, 0.4, 500))
    zz = D.schwartz_example(xx, yy)
    im = ax.pcolormesh(
        xx,
        yy,
        zz,
        cmap="RdBu_r",
        norm=SymLogNorm(1, vmin=-1e3, vmax=1e3),
        shading="auto",
        rasterized=True,
    )
    xs = np.linspace(-0.5, 0.5, 200)
    ax.plot(xs, xs**2, color=INK, lw=1, ls="--")
    ax.text(0.03, 0.33, "пунктир $y=x^2$: $f=1/x^3$", fontsize=9)
    for ang in [0.0, 0.5, 1.2, 2.3]:
        ax.plot([0, 0.5 * np.cos(ang)], [0, 0.5 * np.sin(ang)], color=GREEN, lw=0.8)
    fig.colorbar(im, ax=ax, shrink=0.8)
    ax.set(xlim=(-0.5, 0.5), ylim=(-0.15, 0.4), title="значення $f$ (лог. шкала)")
    ax = axs[1]
    t = np.linspace(-0.3, 0.3, 601)
    for (vx, vy), c in [((1, 0), BLUE), ((1, 1), GREEN), ((1, 0.2), PURPLE), ((-1, 0.5), RUST)]:
        ax.plot(t, D.schwartz_example(t * vx, t * vy), color=c, label=f"$X,Y={vx},{vy}$")
    ax.set(ylim=(-0.35, 0.35), xlabel="$t$", ylabel="$f(tX,tY)$", title="на кожній прямій — гладко")
    ax.legend(fontsize=8, frameon=False)
    _spines(ax)
    ax = axs[2]
    al = np.linspace(-np.pi, np.pi, 721)
    vals = np.array([D.schwartz_directional_at_origin(np.cos(a), np.sin(a)) for a in al])
    vals[np.abs(np.sin(al)) > 1e-9] = 0
    ax.plot(al, np.cos(al), color="#bbbbbb", ls="--", label="лінійна $L\\cdot X=\\cos\\alpha$")
    ax.plot(al, vals, color=BLUE, label="$D_Xf(0)$")
    ax.plot([0, np.pi, -np.pi], [1, -1, -1], "o", color=RUST)
    ax.set(xlabel="кут $\\alpha$ вектора $X$", title="$X\\mapsto D_Xf(0)$ не лінійне")
    ax.legend(fontsize=8, frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


def _smooth(x, y):
    return np.sin(1.3 * x + 0.4) + 0.8 * y**2 + 0.6 * x * y + 0.5 * y


@figure(
    f"{NODE}-zoom-anim",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Повна похідна як границя масштабованих приростів: (f(a + r·u) − f(a))/r на квадраті |u| ≤ 1 при r → 0. Ліворуч — гладка f: лінії рівня випрямляються в рівновіддалені паралельні прямі, тобто приріст стає лінійною функцією L·u (III, 3; 13). Праворуч — контрприклад (III, 3; 9) у нулі: картина не стає лінійною, а лінії рівня збираються біля параболи y = x², де масштабований приріст необмежений.",
)
def zoom_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(1, 2, figsize=(9, 4.4))
    u = np.linspace(-1, 1, 300)
    uu, vv = np.meshgrid(u, u)
    rs = [1.0, 0.5, 0.25, 0.12, 0.06, 0.03, 0.015]
    a = (0.3, -0.2)
    levels = np.linspace(-2, 2, 17)

    def update(i):
        r = rs[min(i, len(rs) - 1)]
        for ax in axs:
            ax.clear()
        g = (_smooth(a[0] + r * uu, a[1] + r * vv) - _smooth(*a)) / r
        axs[0].contourf(uu, vv, np.clip(g, -2, 2), levels=levels, cmap="RdBu_r")
        axs[0].contour(uu, vv, g, levels=levels, colors=INK, linewidths=0.4)
        s = D.schwartz_example(r * uu, r * vv) / r
        axs[1].contourf(uu, vv, np.clip(s, -2, 2), levels=levels, cmap="RdBu_r")
        axs[1].contour(uu, vv, np.clip(s, -2, 2), levels=levels, colors=INK, linewidths=0.4)
        axs[0].set_title(f"гладка $f$, $r={r}$", fontsize=10)
        axs[1].set_title(f"контрприклад (III,3;9), $r={r}$", fontsize=10)
        for ax in axs:
            ax.set(aspect="equal", xticks=[], yticks=[])

    return FuncAnimation(fig, update, frames=len(rs) + 2, blit=False)


def _polar(p):
    r, t = p
    return np.array([r * np.cos(t), r * np.sin(t)])


@figure(
    f"{NODE}-jacobian-grid",
    node=NODE,
    caption="Матриця Якобі як дія на малі вектори. Полярне відображення (r, θ) ↦ (r cos θ, r sin θ) переводить прямокутну сітку в криволінійну. Малий квадрат зі стороною ε у точці a переходить майже в паралелограм, натягнутий на f'(a)·εe₁ = ε ∂f/∂r і f'(a)·εe₂ = ε ∂f/∂θ (стрілки). Отже, стовпці матриці Якобі — частинні похідні, а якобіан r — коефіцієнт зміни площі (с. 217).",
)
def jacobian_grid(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw={"width_ratios": [1, 1.25]})
    rr = np.linspace(0.5, 2.5, 9)
    tt = np.linspace(0, np.pi / 2, 9)
    a = np.array([1.75, 0.59])
    eps = np.array([0.25, 0.196])
    for ax, mp in [(axs[0], lambda p: p), (axs[1], _polar)]:
        for r in rr:
            pts = np.array([mp(np.array([r, t])) for t in np.linspace(0, np.pi / 2, 60)])
            ax.plot(*pts.T, color="#cccccc", lw=0.7)
        for t in tt:
            pts = np.array([mp(np.array([r, t])) for r in np.linspace(0.5, 2.5, 60)])
            ax.plot(*pts.T, color="#cccccc", lw=0.7)
        sq = [a, a + np.array([eps[0], 0]), a + eps, a + np.array([0, eps[1]])]
        edge = []
        for p, q in zip(sq, sq[1:] + sq[:1], strict=True):
            edge += [mp(p + s * (q - p)) for s in np.linspace(0, 1, 20)]
        ax.add_patch(Polygon(np.array(edge), color=GOLD, alpha=0.5))
    axs[0].set(aspect="equal", xlabel="$r$", ylabel="$\\theta$", title="$(r,\\theta)$")
    jac = D.jacobian(_polar, a)
    p0 = _polar(a)
    _arrow(axs[1], p0, jac[:, 0] * eps[0], BLUE)
    _arrow(axs[1], p0, jac[:, 1] * eps[1], RUST)
    par = np.array([p0, p0 + jac[:, 0] * eps[0], p0 + jac @ eps, p0 + jac[:, 1] * eps[1]])
    axs[1].add_patch(Polygon(par, fill=False, ec=INK, ls="--", lw=1))
    axs[1].text(
        *(p0 + jac[:, 0] * eps[0] + [0.05, -0.08]),
        "$\\varepsilon\\,\\partial f/\\partial r$",
        color=BLUE,
    )
    axs[1].text(
        *(p0 + jac[:, 1] * eps[1] + [-0.55, 0.05]),
        "$\\varepsilon\\,\\partial f/\\partial\\theta$",
        color=RUST,
    )
    axs[1].set(aspect="equal", title=f"образ; якобіан $=r={np.linalg.det(jac):.2f}$")
    for ax in axs:
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-tangent-plane",
    node=NODE,
    caption="Геометрія повної похідної: графік z = f(x, y) — диференційовний многовид у E × F, а дотичний лінійний многовид у A = (a, b, f(a, b)) — площина z − c = p(x − a) + q(y − b) (III, 3; 19₆). Її рівняння — це диференціал dz = p dx + q dy, у якому dx, dy, dz замінено на x − a, y − b, z − c. Перерізи площиною x = a і y = b дають дотичні до кривих-перерізів з нахилами q і p (частинні похідні).",
)
def tangent_plane(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(projection="3d")

    def f(x, y):
        return 0.25 * (x**2 - y**2) + 0.3 * np.sin(x)

    a, b = 1.0, 0.8
    c, p, q = D.tangent_plane(f, a, b)
    xx, yy = np.meshgrid(np.linspace(-2, 2.5, 50), np.linspace(-2, 2.5, 50))
    ax.plot_surface(xx, yy, f(xx, yy), cmap="viridis", alpha=0.4, linewidth=0, rasterized=True)
    px, py = np.meshgrid(np.linspace(a - 1.2, a + 1.2, 10), np.linspace(b - 1.2, b + 1.2, 10))
    ax.plot_wireframe(px, py, c + p * (px - a) + q * (py - b), color=RUST, lw=0.8)
    s = np.linspace(-1.2, 1.2, 50)
    ax.plot(a + s, np.full_like(s, b), f(a + s, b), color=BLUE, lw=2)
    ax.plot(np.full_like(s, a), b + s, f(a, b + s), color=GREEN, lw=2)
    ax.plot(a + s, np.full_like(s, b), c + p * s, color=BLUE, lw=1, ls="--")
    ax.plot(np.full_like(s, a), b + s, c + q * s, color=GREEN, lw=1, ls="--")
    ax.scatter([a], [b], [c], color=INK, s=30)
    ax.set(xlabel="$x$", ylabel="$y$", zlabel="$z$")
    ax.set_title(f"$z-c={p:.2f}(x-a){q:+.2f}(y-b)$", fontsize=11)
    ax.view_init(elev=24, azim=-58)
    return fig


@figure(
    f"{NODE}-contingent",
    node=NODE,
    caption="Векторна контингенція — множина граничних положень векторів λₙ·AMₙ (λₙ ≥ 0, Mₙ → A) (с. 219). Ліворуч — графік диференційовної функції: контингенція — пряма Y = f'(a)X, підпростір (теорема 8A). У центрі — |x| у нулі: два промені, конус, але не підпростір: похідної немає. Праворуч — напівкубічна парабола y² = x³: один промінь. Тонкі лінії — хорди AMₙ, нормовані до довжини 1.",
)
def contingent(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.2))
    t = np.linspace(-1, 1, 400)
    cases = [
        (np.c_[t, np.sin(1.2 * t) + 0.3 * t**2], "гладкий графік: пряма"),
        (np.c_[t, np.abs(t)], "$|x|$: два промені"),
        (np.c_[t**2, t**3], "$y^2=x^3$: один промінь"),
    ]
    for ax, (pts, title) in zip(axs, cases, strict=True):
        ax.plot(*pts.T, color=INK, lw=1.5)
        for s in [-0.8, -0.5, -0.3, -0.15, 0.15, 0.3, 0.5, 0.8]:
            m = pts[np.argmin(np.abs(t - s))]
            d = m / np.linalg.norm(m)
            ax.plot([0, d[0]], [0, d[1]], color=BLUE, lw=0.6, alpha=0.5)
        dirs = D.contingent_directions(pts, np.zeros(2))
        for ang in dirs:
            _arrow(ax, (0, 0), (1.1 * np.cos(ang), 1.1 * np.sin(ang)), RUST, lw=2.2)
        ax.plot([0], [0], "o", color=RUST)
        ax.set(aspect="equal", xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), title=title)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-bilinear-product",
    node=NODE,
    caption="Теорема 9₂ для B(x, y) = xy: приріст площі (x + dx)(y + dy) − xy = y·dx + x·dy + dx·dy. Перші два доданки (синій і зелений) — це диференціал dB = B(dx, y) + B(x, dy) (III, 3; 36). Кутовий прямокутник dx·dy = B(dx, dy) — член вищого порядку, обмежений ‖B‖‖dx‖‖dy‖ (III, 3; 39). Праворуч — відносна частка цього члену, що прямує до нуля лінійно з масштабом приросту.",
)
def bilinear_product(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1, 1.1]})
    ax = axs[0]
    x, y, dx, dy = 3.0, 2.0, 0.8, 0.6
    ax.add_patch(Rectangle((0, 0), x, y, color="#e8e2d0"))
    ax.add_patch(Rectangle((x, 0), dx, y, color=BLUE, alpha=0.6))
    ax.add_patch(Rectangle((0, y), x, dy, color=GREEN, alpha=0.6))
    ax.add_patch(Rectangle((x, y), dx, dy, color=RUST, alpha=0.8))
    ax.text(x / 2, y / 2, "$xy$", ha="center", fontsize=13)
    ax.text(x + dx / 2, y / 2, "$y\\,dx$", ha="center", rotation=90, fontsize=11)
    ax.text(x / 2, y + dy / 2, "$x\\,dy$", ha="center", va="center", fontsize=11)
    ax.text(
        x + dx / 2, y + dy / 2, "$dx\\,dy$", ha="center", va="center", fontsize=8, color="white"
    )
    ax.set(aspect="equal", xlim=(-0.2, 4.2), ylim=(-0.2, 3.0), xticks=[], yticks=[])
    ax.axis("off")
    ax = axs[1]
    rng_ = np.random.default_rng(7)
    b = rng_.normal(size=(3, 3, 3))
    a1, a2 = rng_.normal(size=3), rng_.normal(size=3)
    d1, d2 = rng_.normal(size=3), rng_.normal(size=3)
    scales = np.logspace(-4, 0, 30)
    rel = []
    for s in scales:
        err = D.bilinear_increment_error(b, a1, a2, s * d1, s * d2)
        lin = D.bilinear_derivative(b, a1, a2) @ np.r_[s * d1, s * d2]
        rel.append(np.linalg.norm(err) / np.linalg.norm(lin))
    ax.loglog(scales, rel, "o-", color=RUST, ms=3, label="$\\|B(dx_1,dx_2)\\|\\,/\\,\\|dB\\|$")
    ax.loglog(scales, scales * rel[-1], color="#bbbbbb", ls="--", label="$\\propto$ масштаб")
    ax.set(
        xlabel="масштаб приросту $s$",
        title="випадковий білінійний $B:\\mathbb{R}^3\\times\\mathbb{R}^3\\to\\mathbb{R}^3$",
    )
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-c1-norm",
    node=NODE,
    caption="Простір (F^Ω)_{b;1} з нормою |||f|||₁ = max(sup‖f‖, sup‖f'‖) (III, 3; 41). Функції fₙ = sin(n²x)/n рівномірно прямують до нуля: sup|fₙ| = 1/n. Але їхні похідні n·cos(n²x) — ні: |||fₙ|||₁ = n → ∞. Збіжність у (F^Ω)_{b;1} сильніша за рівномірну, і саме вона потрібна, щоб границя похідних була похідною границі.",
)
def c1_norm(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    x = np.linspace(0, np.pi, 3000)
    for n, c in [(2, BLUE), (4, GREEN), (7, RUST)]:
        axs[0].plot(x, np.sin(n**2 * x) / n, color=c, lw=1, label=f"$n={n}$")
        axs[1].plot(x, n * np.cos(n**2 * x), color=c, lw=0.8, alpha=0.8)
    axs[0].set(title="$f_n=\\sin(n^2x)/n\\to0$ рівномірно", xlabel="$x$")
    axs[1].set(title="$f_n'=n\\cos(n^2x)$: $|||f_n|||_1=n\\to\\infty$", xlabel="$x$")
    axs[0].legend(frameon=False, fontsize=9)
    for ax in axs:
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-complex-circles",
    node=NODE,
    caption="Зауваження 1°: ℂ-похідна — окремий випадок ℝ-похідної. Мале коло радіуса ε довкола точки похідна переводить в образ одиничного кола під f'(a), помножений на ε. Для z ↦ z² (ℂ-диференційовна) f'(a) — множення на 2a, тобто поворот з розтягом: кола переходять у кола (конформність). Для z ↦ z̄ (лише ℝ-диференційовна) f'(a) = diag(1, −1) — дзеркало: коло лишається колом, але орієнтація змінюється (стрілка). Для (x, y) ↦ (x + y²/2, 2y) — еліпси: ℝ-похідна не ℂ-лінійна.",
)
def complex_circles(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.4))
    th = np.linspace(0, 2 * np.pi, 100)
    circ = 0.18 * np.c_[np.cos(th), np.sin(th)]
    centers = [complex(x, y) for x in [0.5, 1.0, 1.5] for y in [-0.8, 0.0, 0.8]]
    maps = [
        (lambda w: w * w, "$z\\mapsto z^2$: кола $\\to$ кола"),
        (np.conj, "$z\\mapsto\\bar z$: орієнтація змінюється"),
        (
            lambda w: complex(w.real + w.imag**2 / 2, 2 * w.imag),
            "$(x,y)\\mapsto(x+y^2/2,\\,2y)$: еліпси",
        ),
    ]
    for ax, (g, title) in zip(axs, maps, strict=True):
        for z in centers:
            m = D.real_jacobian_of_complex(g, z)
            w = g(z)
            img = circ @ m.T + [w.real, w.imag]
            ax.plot(*img.T, color=BLUE if D.is_complex_linear(m) else RUST, lw=1.2)
            k = 10
            _arrow(ax, img[k], img[k + 3] - img[k], INK, lw=1)
        ax.set(aspect="equal", title=title)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-delta-method",
    node=NODE,
    caption="Лінеаризація невизначеності (дельта-метод, розширений фільтр Калмана). Гауссова хмара в полярних координатах (r, θ) після відображення в декартові стає «бананом» (сірі точки — Монте-Карло). Лінійне наближення f(a) + f'(a)(x − a) переносить гаусіан у гаусіан з коваріацією J Σ Jᵀ (синій еліпс 2σ). Ліворуч — мала невизначеність: лінеаризація точна. Праворуч — велика: член φ(h)‖h‖ уже не малий, і еліпс промахується, бо реальне середнє (червоний хрестик) зсувається всередину.",
)
def delta_method(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
    mean = np.array([2.0, np.pi / 3])
    for ax, s_th in zip(axs, [0.06, 0.45], strict=True):
        cov = np.diag([0.12**2, s_th**2])
        samples = rng.multivariate_normal(mean, cov, size=4000)
        img = np.array([_polar(p) for p in samples])
        ax.scatter(*img.T, s=2, color="#999999", alpha=0.35, rasterized=True)
        jac = D.jacobian(_polar, mean)
        c = jac @ cov @ jac.T
        vals, vecs = np.linalg.eigh(c)
        ang = np.degrees(np.arctan2(vecs[1, 1], vecs[0, 1]))
        mu = _polar(mean)
        ax.add_patch(
            Ellipse(
                mu, 4 * np.sqrt(vals[1]), 4 * np.sqrt(vals[0]), angle=ang, fill=False, ec=BLUE, lw=2
            )
        )
        ax.plot(*mu, "o", color=BLUE)
        ax.plot(*img.mean(axis=0), "x", color=RUST, ms=10, mew=2.5)
        ax.set(aspect="equal", title=f"$\\sigma_\\theta={s_th}$")
        _spines(ax)
    fig.tight_layout()
    return fig
