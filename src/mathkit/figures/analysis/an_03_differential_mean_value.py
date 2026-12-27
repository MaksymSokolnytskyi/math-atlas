"""Гл. III §5 — формула скінченних приростів: чому немає рівності для векторних функцій (коло,
гвинт), доведення леми «неперервною індукцією» (анімація), опуклість у наслідку 2 (розріз),
теорема 14, рівномірна диференційовність, шлях у доведенні теореми 15, лема про спуск."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import derivatives as D
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

NODE = "an.03.05"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _arrow(ax, p, v, color, lw=1.6):
    ax.annotate(
        "",
        (p[0] + v[0], p[1] + v[1]),
        p,
        arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw},
    )


@figure(
    f"{NODE}-complex-mvt",
    node=NODE,
    caption="Чому для векторних функцій немає рівності Лагранжа. Ліворуч: x ↦ e^{2πix} на [0, 1] повертається в ту саму точку, тож хорда нульова. Але швидкість 2πi·e^{2πix} (стрілки) ніде не нульова — вона лише обертається, і жоден один вектор f'(c) не дорівнює хорді. Праворуч: що лишається — нерівність (III, 5; 1). Переміщення ‖f(1) − f(0)‖ (червоне) не більше за M·1, де M = sup ‖f'‖. Для кривої це «пряма не довша за шлях».",
)
def complex_mvt(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.8))
    ax = axs[0]
    t = np.linspace(0, 1, 300)
    ax.plot(np.cos(2 * np.pi * t), np.sin(2 * np.pi * t), color=INK, lw=1.5)
    for s in np.linspace(0, 1, 9, endpoint=False):
        p = np.array([np.cos(2 * np.pi * s), np.sin(2 * np.pi * s)])
        v = 0.12 * np.array([-np.sin(2 * np.pi * s), np.cos(2 * np.pi * s)]) * 2 * np.pi / 2
        _arrow(ax, p, v, BLUE)
    ax.plot([1], [0], "o", color=RUST)
    ax.text(1.08, -0.15, "$f(0)=f(1)$", color=RUST)
    ax.set(
        aspect="equal",
        xlim=(-1.6, 1.8),
        ylim=(-1.5, 1.5),
        title="$e^{2\\pi ix}$: хорда 0, $f'\\neq0$",
    )
    ax.axis("off")
    ax = axs[1]
    t = np.linspace(0, 1, 400)
    x, y = t + 0.25 * np.sin(6 * np.pi * t), 0.6 * np.sin(2 * np.pi * t) + 0.3 * t
    ax.plot(x, y, color=INK, lw=1.5, label="крива $f$")
    ax.plot([x[0], x[-1]], [y[0], y[-1]], color=RUST, lw=2, label="$\\|f(1)-f(0)\\|$")
    length = float(np.sum(np.hypot(np.diff(x), np.diff(y))))
    chord = float(np.hypot(x[-1] - x[0], y[-1] - y[0]))
    ax.set(
        aspect="equal", title=f"(III, 5; 1): хорда ${chord:.2f}\\leq$ шлях ${length:.2f}\\leq M$"
    )
    ax.legend(frameon=False, fontsize=9, loc="lower left")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-lemma-anim",
    node=NODE,
    kind="webp",
    fps=3,
    caption="Доведення леми (III, 5; 3) «неперервною індукцією». Синя крива — ‖f(x) − f(0)‖, червона — допустима межа g(x) − g(0) + εx + ε. Множина A_ε, де синя не вища за червону, замкнена, містить окіл нуля, а її максимум β не може бути < 1: з означення похідної синя на [β, β + δ] росте повільніше за червону. Тому A_ε «проштовхується» до β = 1 (золота смуга). ε довільне, отже, ‖f(1) − f(0)‖ ≤ g(1) − g(0).",
)
def lemma_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(8, 4.2))
    x = np.linspace(0, 1, 500)
    curve = np.c_[np.cos(3 * x) - 1, np.sin(5 * x) * 0.6]
    inc = np.linalg.norm(curve - curve[0], axis=1)
    speed = np.linalg.norm(np.gradient(curve, x, axis=0), axis=1)
    g = np.concatenate([[0], np.cumsum(0.5 * (speed[1:] + speed[:-1]) * np.diff(x))]) * 1.0
    eps = 0.08
    betas = np.linspace(0.05, 1.0, 16)

    def update(i):
        b = betas[min(i, len(betas) - 1)]
        ax.clear()
        bound = g - g[0] + eps * x + eps
        ax.fill_between(x, 0, bound.max() * 1.05, where=x <= b, color=GOLD, alpha=0.18)
        ax.plot(x, inc, color=BLUE, lw=2, label="$\\|f(x)-f(0)\\|$")
        ax.plot(x, bound, color=RUST, lw=1.5, label="$g(x)-g(0)+\\varepsilon x+\\varepsilon$")
        ax.plot(x, g - g[0], color=RUST, lw=0.8, ls=":", label="$g(x)-g(0)$")
        ax.axvline(b, color=GOLD, lw=1.5)
        ax.text(b + 0.01, 0.05, f"$\\beta={b:.2f}$", color=INK)
        ax.set(
            xlim=(0, 1),
            ylim=(0, bound.max() * 1.05),
            xlabel="$x$",
            title="$[0,\\beta]\\subset A_\\varepsilon$",
        )
        ax.legend(frameon=False, loc="upper left", fontsize=9)
        _spines(ax)

    return FuncAnimation(fig, update, frames=len(betas) + 3, blit=False)


@figure(
    f"{NODE}-slit-plane",
    node=NODE,
    caption="Виноска до наслідку 2: «умова опуклості вельми суттєва». На площині з розрізом уздовж від'ємної півосі кут φ = arg(x, y) диференційовний, і поза одиничним кругом ‖φ'‖ = 1/r ≤ 1. Проте точки по різні боки розрізу (червоні) близькі, а значення φ відрізняються майже на 2π. Відрізок між ними перетинає розріз, тобто не лежить в області, і теорему 13 застосувати не можна. Будь-який шлях в області (пунктир) довгий.",
)
def slit_plane(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 5.6))
    xx, yy = np.meshgrid(np.linspace(-3, 3, 400), np.linspace(-3, 3, 400))
    phi = D.slit_angle(xx, yy)
    phi = np.where(np.hypot(xx, yy) < 1, np.nan, phi)
    im = ax.pcolormesh(xx, yy, phi, cmap="twilight", shading="auto", rasterized=True)
    ax.plot([-3, 0], [0, 0], color=INK, lw=3)
    p, q = (-2.0, 0.12), (-2.0, -0.12)
    ax.plot(*zip(p, q, strict=True), "o", color=RUST, ms=7)
    th = np.linspace(np.pi - 0.06, -np.pi + 0.06, 200)
    ax.plot(2 * np.cos(th), 2 * np.sin(th), color=RUST, ls="--", lw=1.2)
    ax.text(-2.9, 0.35, f"$\\varphi\\approx{D.slit_angle(*p):.2f}$", color=INK)
    ax.text(-2.9, -0.6, f"$\\varphi\\approx{D.slit_angle(*q):.2f}$", color=INK)
    fig.colorbar(im, ax=ax, label="$\\varphi$")
    ax.set(
        aspect="equal",
        xlim=(-3, 3),
        ylim=(-3, 3),
        title="$\\|\\varphi'\\|\\leq1$, але $\\varphi$ не ліпшицева",
    )
    return fig


@figure(
    f"{NODE}-theorem14",
    node=NODE,
    caption="Теорема 14: якщо f неперервна в c, диференційовна поза c і f'(x) → L, то f'(c) = L. Ліворуч — f = x|x|: f'(x) = 2|x| → 0, отже f'(0) = 0 (злам похідної не заважає). Праворуч — умова достатня, але не необхідна: x²·sin(1/x) має f'(0) = 0, хоча f'(x) = 2x sin(1/x) − cos(1/x) коливається між −1 і 1 без границі.",
)
def theorem14(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4))
    x = np.linspace(-1, 1, 801)
    axs[0].plot(x, x * np.abs(x), color=BLUE, label="$f=x|x|$")
    axs[0].plot(x, 2 * np.abs(x), color=RUST, label="$f'=2|x|$")
    axs[0].plot([0], [0], "o", color=RUST)
    axs[0].set(title="$f'(x)\\to0$ $\\Rightarrow$ $f'(0)=0$")
    x = np.linspace(-0.3, 0.3, 6001)
    x = x[x != 0]
    axs[1].plot(x, 2 * x * np.sin(1 / x) - np.cos(1 / x), color=RUST, lw=0.5, label="$f'(x)$")
    axs[1].plot(x, 10 * x**2 * np.sin(1 / x), color=BLUE, label="$10\\,x^2\\sin(1/x)$")
    axs[1].plot([0], [0], "o", color=INK)
    axs[1].set(title="$f'(0)=0$, але $\\lim f'$ немає")
    for ax in axs:
        ax.legend(frameon=False, fontsize=9)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-uniform-diff",
    node=NODE,
    caption="Наслідок 3: якщо f' рівномірно неперервна, то залишок (f(x+h) − f(x) − f'(x)h)/|h| прямує до нуля рівномірно за x. Для sin (f' = cos рівномірно неперервна) sup по x ∈ [−50, 50] спадає як h/2. Для x³ (f' = 3x² не рівномірно неперервна на ℝ) sup росте з розміром області: на [−R, R] він ≈ 3Rh, і на всій прямій його немає.",
)
def uniform_diff(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    hs = np.logspace(-4, 0, 25)
    for big_r, c in [(5, GREEN), (50, BLUE)]:
        xs = np.linspace(-big_r, big_r, 4001)
        ax.loglog(
            hs,
            [D.uniform_remainder(np.sin, np.cos, xs, h) for h in hs],
            color=c,
            label=f"$\\sin$, $R={big_r}$",
        )
        ax.loglog(
            hs,
            [D.uniform_remainder(lambda x: x**3, lambda x: 3 * x**2, xs, h) for h in hs],
            color=c,
            ls="--",
            label=f"$x^3$, $R={big_r}$",
        )
    ax.set(
        xlabel="$h$", ylabel="$\\sup_{|x|\\leq R}$ залишку", title="рівномірна диференційовність"
    )
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


def _g15(x, y):
    return np.sin(x) * y + 0.5 * x**2 - 0.3 * y**2


@figure(
    f"{NODE}-theorem15-path",
    node=NODE,
    caption="Доведення теореми 15: приріст з (a₁, a₂) до (a₁ + h₁, a₂ + h₂) розкладено по ламаній (III, 5; 11). Спершу по x₁ — тут працює лише означення частинної похідної ∂f/∂x₁ у точці a. Потім по x₂ — тут формула скінченних приростів (наслідок 1) з L = ∂f/∂x₂(a) і похибкою ω ≤ sup ‖∂f/∂x₂(a₁ + h₁, ·) − ∂f/∂x₂(a)‖ на вертикальному відрізку. Неперервність ∂f/∂x₂ потрібна саме для того, щоб ця похибка була малою.",
)
def theorem15_path(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.6, 5.4))
    xx, yy = np.meshgrid(np.linspace(-0.2, 1.6, 300), np.linspace(-0.2, 1.4, 300))
    ax.contour(xx, yy, _g15(xx, yy), levels=16, colors="#cccccc", linewidths=0.7)
    a = np.array([0.3, 0.25])
    h = np.array([0.9, 0.8])
    ax.plot(
        [a[0], a[0] + h[0]],
        [a[1], a[1]],
        color=BLUE,
        lw=3,
        label="крок 1: $\\partial f/\\partial x_1(a)$, (III,5;14)",
    )
    ax.plot(
        [a[0] + h[0]] * 2,
        [a[1], a[1] + h[1]],
        color=RUST,
        lw=3,
        label="крок 2: наслідок 1, (III,5;12–13)",
    )
    ax.plot([a[0], a[0] + h[0]], [a[1], a[1] + h[1]], color=INK, ls=":", lw=1)
    ax.plot(*a, "o", color=INK)
    ax.plot(*(a + h), "o", color=INK)
    ax.text(a[0] - 0.12, a[1] - 0.12, "$(a_1,a_2)$")
    ax.text(a[0] + h[0] - 0.25, a[1] + h[1] + 0.05, "$(a_1+h_1,a_2+h_2)$")
    ax.set(aspect="equal", xlabel="$x_1$", ylabel="$x_2$")
    ax.legend(frameon=False, loc="lower right", fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-descent-lemma",
    node=NODE,
    caption="Застосування в оптимізації. Якщо ‖∇f(x) − ∇f(y)‖ ≤ L‖x − y‖ (за наслідком 2 це так, коли ‖f''‖ ≤ L), то формула скінченних приростів для ∇f дає лему про спуск: f(y) ≤ f(x) + f'(x)(y − x) + (L/2)‖y − x‖². Графік f лежить під параболою, що дотикається в x (червоне). Мінімум параболи — крок градієнтного спуску x − ∇f(x)/L, і він гарантовано зменшує f.",
)
def descent_lemma(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.4))

    def f(x):
        return np.log(1 + np.exp(2 * x)) - 0.6 * x + 0.3 * np.sin(3 * x)

    def df(x):
        return 2 / (1 + np.exp(-2 * x)) - 0.6 + 0.9 * np.cos(3 * x)

    big_l = 1.0 + 2.7  # sup |f''| ≤ 1 (softplus(2x)'' ≤ 1) + 2.7 (0.3·9)
    x = np.linspace(-2, 2, 400)
    ax.plot(x, f(x), color=INK, lw=2, label="$f$")
    for x0, c in [(-1.2, RUST), (1.6, BLUE)]:
        ub = f(x0) + df(x0) * (x - x0) + big_l / 2 * (x - x0) ** 2
        ax.plot(x, ub, color=c, lw=1, ls="--")
        x1 = x0 - df(x0) / big_l
        ax.plot([x0], [f(x0)], "o", color=c)
        ax.annotate("", (x1, f(x1)), (x0, f(x0)), arrowprops={"arrowstyle": "-|>", "color": c})
    ax.set(ylim=(-1.2, 3.5), xlabel="$x$", title="$f(y)\\leq f(x)+f'(x)(y-x)+\\frac{L}{2}|y-x|^2$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig
