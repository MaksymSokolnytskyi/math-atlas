"""Гл. III §4 — теорема про складену функцію: перенесення дотичних векторів, похідна оберненої
(і чому потрібна диференційовність оберненої), рівняння струни (анімація і характеристики),
полярний репер ∂/∂r, ∂/∂φ, радіальний лапласіан, вартість forward/reverse автодиференціювання."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import derivatives as D
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

NODE = "an.03.04"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _arrow(ax, p, v, color, lw=2.0):
    ax.annotate(
        "",
        (p[0] + v[0], p[1] + v[1]),
        p,
        arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw},
    )


def _f(p):
    x, y = p
    return np.array([x + 0.35 * np.sin(2 * y), y + 0.25 * x**2])


def _g(q):
    u, v = q
    return np.array([u * np.cos(0.6 * v), u * np.sin(0.6 * v) + 0.3 * v])


@figure(
    f"{NODE}-chain-pushforward",
    node=NODE,
    caption="Теорема 11 як перенесення дотичних векторів. Крива γ через a з дотичним X (ліворуч). f переводить її в криву f∘γ через b = f(a) з дотичним f'(a)X (у центрі). g — далі, з дотичним g'(b)f'(a)X (праворуч). Сітка показує, як кожне відображення деформує площину. Якщо замість кривої взяти будь-яку іншу криву з тим самим X, образ дотичного вектора не зміниться — саме це й гарантує повна похідна.",
)
def chain_pushforward(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.6))
    a = np.array([0.4, 0.3])
    x_vec = np.array([0.5, 0.25])
    t = np.linspace(-1, 1, 200)
    curve = np.c_[a[0] + x_vec[0] * t, a[1] + x_vec[1] * t + 0.4 * t**2]
    grid = np.linspace(-0.5, 1.3, 9)
    maps = [lambda p: p, _f, lambda p: _g(_f(p))]
    titles = [
        "$E$: крива $\\gamma$, вектор $X$",
        "$F$: $f\\circ\\gamma$, $f'(a)X$",
        "$G$: $g\\circ f\\circ\\gamma$, $g'(b)f'(a)X$",
    ]
    jf = D.jacobian(_f, a)
    jg = D.jacobian(_g, _f(a))
    vecs = [x_vec, jf @ x_vec, D.chain_jacobian(jg, jf) @ x_vec]
    for ax, mp, title, vec in zip(axs, maps, titles, vecs, strict=True):
        for c in grid:
            line = np.array([mp(np.array([c, s])) for s in np.linspace(-0.5, 1.3, 60)])
            ax.plot(*line.T, color="#dddddd", lw=0.6)
            line = np.array([mp(np.array([s, c])) for s in np.linspace(-0.5, 1.3, 60)])
            ax.plot(*line.T, color="#dddddd", lw=0.6)
        img = np.array([mp(p) for p in curve])
        ax.plot(*img.T, color=INK, lw=1.6)
        p0 = mp(a)
        _arrow(ax, p0, vec, RUST)
        ax.plot(*p0, "o", color=RUST)
        ax.set(aspect="equal", title=title)
        ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-inverse-derivative",
    node=NODE,
    caption="Наслідок 4: якщо бієкція f диференційовна разом з оберненою, то (f⁻¹)'(b) = (f'(a))⁻¹. Графік f⁻¹ — дзеркальне відображення графіка f відносно y = x, і дотичні відображаються разом з ним: нахил стає оберненим (ліворуч, eˣ і ln). Праворуч — чому умова на f⁻¹ потрібна: x³ — диференційовна бієкція, але f'(0) = 0 не оборотне, і обернена ∛x у нулі має вертикальну дотичну — похідної немає.",
)
def inverse_derivative(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.8))
    ax = axs[0]
    x = np.linspace(-2.5, 1.6, 300)
    ax.plot(x, np.exp(x), color=BLUE, label="$e^x$")
    y = np.linspace(0.05, 5, 300)
    ax.plot(y, np.log(y), color=GREEN, label="$\\ln x$")
    ax.plot([-2.5, 5], [-2.5, 5], color="#bbbbbb", ls="--", lw=0.8)
    a = 0.8
    b = np.exp(a)
    s = np.linspace(-1, 1, 2)
    ax.plot(a + s, b + b * s, color=BLUE, lw=0.9, ls=":")
    ax.plot(b + s * b, a + s, color=GREEN, lw=0.9, ls=":")
    ax.plot([a, b], [b, a], "o", color=RUST)
    ax.text(a - 1.5, b + 0.4, f"нахил $e^{{a}}={b:.2f}$", color=BLUE)
    ax.text(b + 0.1, a - 0.7, f"нахил $1/e^{{a}}={1 / b:.2f}$", color=GREEN)
    ax.set(aspect="equal", xlim=(-2.5, 5), ylim=(-2.5, 5), title="$(f^{-1})'(b)=1/f'(a)$")
    ax.legend(frameon=False, loc="lower right")
    _spines(ax)
    ax = axs[1]
    x = np.linspace(-1.3, 1.3, 400)
    ax.plot(x, x**3, color=BLUE, label="$x^3$, $f'(0)=0$")
    ax.plot(x, np.cbrt(x), color=GREEN, label="$\\sqrt[3]{x}$: вертикальна дотична")
    ax.axvline(0, color=GREEN, lw=0.8, ls=":")
    ax.axhline(0, color=BLUE, lw=0.8, ls=":")
    ax.plot([-1.3, 1.3], [-1.3, 1.3], color="#bbbbbb", ls="--", lw=0.8)
    ax.set(aspect="equal", xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), title="обернена не диференційовна")
    ax.legend(frameon=False, loc="upper left", fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig


def _pulse(s):
    return np.exp(-8 * (s + 1.5) ** 2)


def _pulse2(s):
    return -0.6 * np.exp(-5 * (s - 1.8) ** 2)


@figure(
    f"{NODE}-wave-anim",
    node=NODE,
    kind="webp",
    fps=8,
    caption="Розв'язок д'Аламбера (III, 4; 48): U(x, t) = f(x + vt) + g(x − vt). Профіль f біжить ліворуч, g — праворуч, обидва зі швидкістю v = √(T/ρ) (III, 4; 38), не змінюючи форми. Там, де вони зустрічаються, відхилення просто додаються (рівняння лінійне). Пунктир — окремі хвилі, суцільна — їхня сума.",
)
def wave_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(8, 3.6))
    x = np.linspace(-4, 4, 600)
    v = 1.0
    u = D.dalembert(_pulse, _pulse2, v)
    times = np.linspace(-1.5, 3.5, 40)

    def update(i):
        t = times[min(i, len(times) - 1)]
        ax.clear()
        ax.plot(x, _pulse(x + v * t), color=BLUE, ls="--", lw=1)
        ax.plot(x, _pulse2(x - v * t), color=GREEN, ls="--", lw=1)
        ax.plot(x, u(x, t), color=INK, lw=2)
        ax.set(xlim=(-4, 4), ylim=(-1, 1.6), xlabel="$x$", title=f"$t={t:+.2f}$")
        _spines(ax)

    return FuncAnimation(fig, update, frames=len(times) + 4, blit=False)


@figure(
    f"{NODE}-characteristics",
    node=NODE,
    caption="Та сама струна в площині (x, t). Заміна ξ = x + vt, η = x − vt (III, 4; 39) робить характеристики координатними лініями: уздовж прямих x + vt = const сталий доданок f(ξ), уздовж x − vt = const — g(η). Тому в нових змінних рівняння стає ∂²U/∂ξ∂η = 0 (III, 4; 47): мішана похідна обнуляється, коли кожен доданок залежить лише від однієї змінної.",
)
def characteristics(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 4.8))
    v = 1.0
    xx, tt = np.meshgrid(np.linspace(-4, 4, 400), np.linspace(-1.5, 3.5, 300))
    u = D.dalembert(_pulse, _pulse2, v)(xx, tt)
    im = ax.pcolormesh(xx, tt, u, cmap="RdBu_r", vmin=-1, vmax=1, shading="auto", rasterized=True)
    for c in np.arange(-6, 8, 1.0):
        ax.plot([c - v * (-1.5), c - v * 3.5], [-1.5, 3.5], color=BLUE, lw=0.5, alpha=0.6)
        ax.plot([c + v * (-1.5), c + v * 3.5], [-1.5, 3.5], color=GREEN, lw=0.5, alpha=0.6)
    fig.colorbar(im, ax=ax, label="$U(x,t)$")
    ax.set(
        xlim=(-4, 4),
        ylim=(-1.5, 3.5),
        xlabel="$x$",
        ylabel="$t$",
        title="характеристики $\\xi$ = const (синій), $\\eta$ = const (зелений)",
    )
    return fig


@figure(
    f"{NODE}-polar-frame",
    node=NODE,
    caption="Що означають формули (III, 4; 51). Похідна вздовж ∂/∂r — це похідна вздовж вектора (cos φ, sin φ) (одиничний радіальний). ∂/∂φ — вздовж (−r sin φ, r cos φ): дотичний до кола і довжини r. Тому ∂/∂φ росте з віддаленням від центру, а в нулі вироджується. Якобіан r (III, 4; 53) — площа паралелограма на цих двох векторах, і там, де r = 0, формули (III, 4; 56) втрачають сенс.",
)
def polar_frame(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    for r in [0.6, 1.2, 1.8]:
        th = np.linspace(0, 2 * np.pi, 200)
        ax.plot(r * np.cos(th), r * np.sin(th), color="#dddddd", lw=0.7)
        for phi in np.linspace(0, 2 * np.pi, 8, endpoint=False):
            p = np.array([r * np.cos(phi), r * np.sin(phi)])
            # (∂x/∂r, ∂x/∂φ) і (∂y/∂r, ∂y/∂φ) — рядки матриці Якобі (III, 4; 53)
            dx_r, dx_phi = D.polar_partials(1.0, 0.0, r, phi)
            dy_r, dy_phi = D.polar_partials(0.0, 1.0, r, phi)
            er, ephi = np.array([dx_r, dy_r]), np.array([dx_phi, dy_phi])
            _arrow(ax, p, 0.3 * er, BLUE, lw=1.4)
            _arrow(ax, p, 0.3 * ephi, RUST, lw=1.4)
    ax.plot([0], [0], "o", color=INK)
    ax.text(1.35, -0.25, "$\\partial/\\partial r$", color=BLUE)
    ax.text(0.15, 2.15, "$\\partial/\\partial\\varphi$", color=RUST)
    ax.set(aspect="equal", xlim=(-2.4, 2.4), ylim=(-2.4, 2.4))
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-radial-laplacian",
    node=NODE,
    caption="Радіальний лапласіан (III, 4; 71): Δg = g'' + (n − 1)/r · g'. Ліворуч — Δ(e^{−r²}) = (4r² − 2n)e^{−r²} у різних розмірностях: доданок (n − 1)/r · g' росте з n, і у великій розмірності «пагорб» Гаусса має великий від'ємний лапласіан — дифузія швидко його розмиває. Праворуч — радіальні гармонічні функції, для яких g'' + (n − 1)/r · g' = 0: ln r при n = 2, r^{2−n} при n ≥ 3 (фундаментальні розв'язки, потенціал Ньютона/Кулона при n = 3).",
)
def radial_laplacian(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    r = np.linspace(0.01, 3, 300)
    for n, c in [(1, BLUE), (2, GREEN), (3, RUST), (10, PURPLE)]:
        gp, gpp = -2 * r * np.exp(-(r**2)), (4 * r**2 - 2) * np.exp(-(r**2))
        axs[0].plot(r, D.radial_laplacian(gp, gpp, r, n), color=c, label=f"$n={n}$")
    axs[0].axhline(0, color="#bbbbbb", lw=0.8)
    axs[0].set(xlabel="$r$", title="$\\Delta e^{-r^2}$ у $\\mathbb{R}^n$")
    axs[0].legend(frameon=False)
    r = np.linspace(0.15, 3, 300)
    axs[1].plot(r, np.log(r), color=GREEN, label="$\\ln r$ ($n=2$)")
    for n, c in [(3, RUST), (5, PURPLE)]:
        axs[1].plot(r, r ** (2 - n), color=c, label=f"$r^{{{2 - n}}}$ ($n={n}$)")
    axs[1].set(xlabel="$r$", ylim=(-2, 5), title="гармонічні: $g''+\\frac{n-1}{r}g'=0$")
    axs[1].legend(frameon=False)
    for ax in axs:
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-autodiff-cost",
    node=NODE,
    caption="Теорема 11 для ланцюга шарів: J = J_L ⋯ J_2 J_1, і результат не залежить від порядку множення, а вартість — залежить. Forward-mode множить справа наліво і протягує n тангенсних векторів (стовпців). Reverse-mode (backprop) множить зліва направо і протягує m котангенсних (рядків). Для функції втрат ℝⁿ → ℝ (m = 1) reverse дешевший у n разів — тому нейромережі навчають backprop'ом. Для ℝ → ℝᵐ (траєкторія ODE за одним параметром) — навпаки.",
)
def autodiff_cost(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ns = np.logspace(0, 5, 30).astype(int)
    fw = [D.chain_cost([n, 256, 256, 1], "forward") for n in ns]
    rv = [D.chain_cost([n, 256, 256, 1], "reverse") for n in ns]
    axs[0].loglog(ns, fw, color=BLUE, label="forward (JVP)")
    axs[0].loglog(ns, rv, color=RUST, label="reverse (VJP, backprop)")
    axs[0].set(
        xlabel="вхідна розмірність $n$",
        ylabel="множень",
        title="втрата $\\mathbb{R}^n\\to\\mathbb{R}$",
    )
    ms = ns
    fw = [D.chain_cost([1, 256, 256, m], "forward") for m in ms]
    rv = [D.chain_cost([1, 256, 256, m], "reverse") for m in ms]
    axs[1].loglog(ms, fw, color=BLUE, label="forward (JVP)")
    axs[1].loglog(ms, rv, color=RUST, label="reverse (VJP)")
    axs[1].set(xlabel="вихідна розмірність $m$", title="траєкторія $\\mathbb{R}\\to\\mathbb{R}^m$")
    for ax in axs:
        ax.legend(frameon=False)
        _spines(ax)
    fig.tight_layout()
    return fig
