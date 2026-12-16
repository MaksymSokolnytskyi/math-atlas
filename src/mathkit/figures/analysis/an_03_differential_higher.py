"""Гл. III §6 — похідні вищих порядків: доведення теореми 16 (анімація A/t²), контрприклад Пеано,
геометрія гессіана, решітка мультиіндексів у формулі Лейбніца, норми Cᵐ, друга похідна
композиції, метод Ньютона проти градієнтного спуску."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import derivatives as D
from mathkit.core import multiindex as M
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

NODE = "an.03.06"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _f(x, y):
    return np.sin(x * y) + x**3 * y + np.exp(y - x**2)


@figure(
    f"{NODE}-schwarz-anim",
    node=NODE,
    kind="webp",
    fps=3,
    caption="Доведення теореми 16. Друга різниця A = f(a + t(X + Y)) − f(a + tX) − f(a + tY) + f(a) бере значення f у вершинах паралелограма зі знаками + − − +. Цей вираз симетричний за X і Y: переставлення лише міняє місцями дві «мінусові» вершини. Шварц показує через формулу скінченних приростів, що A/t² → f''(a)(Y, X). Отже, ліміт теж симетричний. Праворуч: A/t² (точки) прямує до f''(a)(X, Y) (пунктир), коли паралелограм стискається.",
)
def schwarz_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.4))
    a, x, y = np.array([0.3, -0.2]), np.array([1.0, 0.5]), np.array([-0.4, 1.2])
    xx, yy = np.meshgrid(np.linspace(-0.8, 1.8, 200), np.linspace(-0.9, 1.7, 200))
    zz = _f(xx, yy)
    target = x @ D.hessian(lambda p: _f(*p), a) @ y
    ts = np.geomspace(1.0, 0.02, 14)

    def fp(p):
        return _f(*p)

    quot = [D.second_difference(fp, a, x, y, t) for t in ts]

    def update(i):
        k = min(i, len(ts) - 1)
        t = ts[k]
        for ax in axs:
            ax.clear()
        ax = axs[0]
        ax.contour(xx, yy, zz, levels=18, colors="#cccccc", linewidths=0.7)
        pts = [a, a + t * x, a + t * (x + y), a + t * y]
        poly = np.array([*pts, pts[0]])
        ax.fill(poly[:, 0], poly[:, 1], color=GOLD, alpha=0.25)
        ax.plot(poly[:, 0], poly[:, 1], color=INK, lw=1)
        for p, s, c in zip(pts, ["+", "−", "+", "−"], [BLUE, RUST, BLUE, RUST], strict=True):
            ax.plot(*p, "o", color=c, ms=7)
            ax.text(p[0] + 0.04, p[1] + 0.04, s, color=c, fontsize=14)
        ax.set(aspect="equal", xlim=(-0.8, 1.8), ylim=(-0.9, 1.7), title=f"$t={t:.3f}$")
        ax = axs[1]
        ax.semilogx(ts[: k + 1], quot[: k + 1], "o-", color=BLUE, label="$A/t^2$")
        ax.axhline(target, color=RUST, ls="--", label="$f''(a)(X,Y)$")
        ax.set(
            xlim=(ts[-1] * 0.8, 1.2),
            ylim=(min(min(quot), target) - 0.3, max(max(quot), target) + 0.3),
            xlabel="$t$",
        )
        ax.invert_xaxis()
        ax.legend(frameon=False)
        _spines(ax)

    return FuncAnimation(fig, update, frames=len(ts) + 3, blit=False)


@figure(
    f"{NODE}-peano",
    node=NODE,
    caption="Контрприклад Пеано: f = xy(x² − y²)/(x² + y²). Ліворуч — графік: гладкий на вигляд, f ∈ C¹. Праворуч — мішана похідна ∂ₓ(∂ᵧf) = (x⁶ + 9x⁴y² − 9x²y⁴ − y⁶)/(x² + y²)³. Вона однорідна нульового степеня, тобто залежить лише від напрямку: на осі x дорівнює +1, на осі y — −1. Тому в нулі вона розривна, і обидві повторні похідні в нулі існують, але різні: ∂ᵧ(∂ₓf)(0) = −1 ≠ 1 = ∂ₓ(∂ᵧf)(0). Другої похідної f''(0) немає, тож теорема 16 не порушена.",
)
def peano(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(11, 4.6))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    xx, yy = np.meshgrid(np.linspace(-1, 1, 80), np.linspace(-1, 1, 80))
    ax.plot_surface(xx, yy, D.peano_example(xx, yy), cmap="RdBu_r", rasterized=True, linewidth=0)
    ax.set(xlabel="$x$", ylabel="$y$", title="$f=xy(x^2-y^2)/(x^2+y^2)$")
    ax.view_init(28, -55)
    ax2 = fig.add_subplot(1, 2, 2)
    xx, yy = np.meshgrid(np.linspace(-1, 1, 301), np.linspace(-1, 1, 301))
    r2 = xx**2 + yy**2
    with np.errstate(invalid="ignore", divide="ignore"):
        mixed = (xx**6 + 9 * xx**4 * yy**2 - 9 * xx**2 * yy**4 - yy**6) / r2**3
    im = ax2.pcolormesh(
        xx, yy, mixed, cmap="RdBu_r", vmin=-2, vmax=2, shading="auto", rasterized=True
    )
    fig.colorbar(im, ax=ax2, label="$\\partial_x\\partial_y f$")
    ax2.annotate("$+1$", (0.85, 0.03), color=INK)
    ax2.annotate("$-1$", (0.03, 0.85), color=INK)
    ax2.set(aspect="equal", title="мішана похідна: лише від напрямку")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-hessian-geometry",
    node=NODE,
    caption="Що «бачить» симетрична друга похідна. Для дійсної f друга похідна f''(a) — квадратична форма X ↦ f''(a)(X, X). Симетрія (теорема 16) гарантує, що її матриця (гессіан) діагоналізується в ортонормованому базисі власних векторів (стрілки). Чорні лінії — лінії рівня f, кольорові — квадратичного наближення f(a) + f'(a)X + ½f''(a)(X, X). Ліворуч гессіан додатно визначений (еліпси), праворуч — знаконевизначений (сідло, гіперболи).",
)
def hessian_geometry(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.8))

    def g(x, y):
        return np.cos(x) + 0.6 * np.cos(y) + 0.2 * np.sin(x) * np.sin(y)

    for ax, a in zip(axs, [np.array([np.pi, np.pi]), np.array([np.pi, 0.0])], strict=True):
        xx, yy = np.meshgrid(
            np.linspace(a[0] - 1.6, a[0] + 1.6, 220), np.linspace(a[1] - 1.6, a[1] + 1.6, 220)
        )
        ax.contour(xx, yy, g(xx, yy), levels=14, colors=INK, linewidths=0.8)
        grad = np.array(
            [
                (g(a[0] + 1e-5, a[1]) - g(a[0] - 1e-5, a[1])) / 2e-5,
                (g(a[0], a[1] + 1e-5) - g(a[0], a[1] - 1e-5)) / 2e-5,
            ]
        )
        hess = D.hessian(lambda p: g(*p), a)
        dx, dy = xx - a[0], yy - a[1]
        quad = (
            g(*a)
            + grad[0] * dx
            + grad[1] * dy
            + 0.5 * (hess[0, 0] * dx**2 + 2 * hess[0, 1] * dx * dy + hess[1, 1] * dy**2)
        )
        ax.contour(xx, yy, quad, levels=14, cmap="coolwarm", linewidths=1.1, linestyles="--")
        w, v = np.linalg.eigh(hess)
        for k in range(2):
            ax.annotate(
                "",
                a + 0.9 * v[:, k],
                a,
                arrowprops={"arrowstyle": "-|>", "color": RUST if w[k] < 0 else BLUE, "lw": 2},
            )
            ax.text(
                *(a + 1.0 * v[:, k]), f"$\\lambda={w[k]:.2f}$", color=RUST if w[k] < 0 else BLUE
            )
        ax.plot(*a, "o", color=INK)
        ax.set(
            aspect="equal",
            title="мінімум" if np.all(w > 0) else ("максимум" if np.all(w < 0) else "сідло"),
        )
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-leibniz-lattice",
    node=NODE,
    caption="Формула Лейбніца (III, 6; 36₂) у мультиіндексах: D^p(uv) = Σ_{q≤p} (p over q)·D^q u·D^{p−q} v. Ліворуч — решітка q ≤ p для p = (3, 2): кожна точка — один доданок, підпис — коефіцієнт (p over q) = C(3, q₁)·C(2, q₂). Сума коефіцієнтів 2^{|p|} = 32. Праворуч — одновимірний випадок (III, 6; 36₃): трикутник Паскаля. Крок індукції C(m−1, k−1) + C(m−1, k) = C(m, k) — це правило «сума двох верхніх» (стрілки).",
)
def leibniz_lattice(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    ax = axs[0]
    p = (3, 2)
    for q in M.below(p):
        c = M.mbinom(p, q)
        ax.scatter(*q, s=180 * c, color=BLUE, alpha=0.35)
        ax.text(q[0], q[1], str(c), ha="center", va="center", fontsize=12)
    ax.set(
        xlim=(-0.6, 3.6),
        ylim=(-0.6, 2.6),
        xticks=range(4),
        yticks=range(3),
        xlabel="$q_1$",
        ylabel="$q_2$",
    )
    ax.set_title("$p=(3,2)$: $\\binom{p}{q}$, сума $=2^5=32$")
    ax.set_aspect("equal")
    _spines(ax)
    ax = axs[1]
    from math import comb

    rows = 7
    for m in range(rows):
        for k in range(m + 1):
            ax.text(k - m / 2, -m, str(comb(m, k)), ha="center", va="center", fontsize=11)
    m, k = 5, 2
    for dk in (k - 1, k):
        ax.annotate(
            "",
            (k - m / 2, -m + 0.25),
            (dk - (m - 1) / 2, -(m - 1) - 0.25),
            arrowprops={"arrowstyle": "-|>", "color": RUST},
        )
    ax.set(
        xlim=(-4, 4),
        ylim=(-rows + 0.4, 0.6),
        title="$(u v)^{(m)}=\\sum_k\\binom{m}{k}u^{(k)}v^{(m-k)}$",
    )
    ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-cm-norm",
    node=NODE,
    caption="Норма простору (F^Ω)_{cb;m}: |||f|||_m = sup_{x, k≤m} ‖f^{(k)}(x)‖ (III, 6; 27₂). Послідовність fₙ = sin(nx)/n рівномірно прямує до нуля: |||fₙ|||₀ = 1/n. Але похідні cos(nx) не прямують нікуди, і |||fₙ|||₁ = 1. Збіжність у C⁰ не дає збіжності в C¹, тому простори Cᵐ потребують власних норм. Звідси вимога рівномірної збіжності похідних у теоремах про почленне диференціювання.",
)
def cm_norm(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4))
    x = np.linspace(0, 2 * np.pi, 2000)
    for n, c in [(2, GREEN), (8, BLUE), (32, RUST)]:
        axs[0].plot(x, np.sin(n * x) / n, color=c, lw=1.2, label=f"$n={n}$")
    axs[0].set(title="$f_n=\\sin(nx)/n$", xlabel="$x$")
    axs[0].legend(frameon=False)
    ns = np.arange(1, 41)
    axs[1].plot(ns, 1 / ns, "o-", color=BLUE, ms=3, label="$|||f_n|||_0=1/n$")
    axs[1].plot(ns, np.ones_like(ns, dtype=float), "s-", color=RUST, ms=3, label="$|||f_n|||_1=1$")
    axs[1].set(xlabel="$n$", ylim=(0, 1.15), title="у $C^0$ — до нуля, у $C^1$ — ні")
    axs[1].legend(frameon=False)
    for ax in axs:
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-comp-second",
    node=NODE,
    caption="Друга похідна композиції (III, 6; 39): h = g∘f, h'' = g''(f)·f'² + g'(f)·f''. Для h = sin(eˣ) перший доданок −sin(eˣ)e²ˣ (кривина зовнішньої функції, підсилена квадратом швидкості) домінує праворуч. Другий cos(eˣ)eˣ — це кривина внутрішньої функції, перенесена лінійною частиною g'. На відміну від першої похідної, тут уже два доданки. Для порядку m їх кількість росте як числа Белла (формула Фаа ді Бруно).",
)
def comp_second(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 4.3))
    x = np.linspace(-2, 1.6, 600)
    t1 = -np.sin(np.exp(x)) * np.exp(2 * x)
    t2 = np.cos(np.exp(x)) * np.exp(x)
    ax.plot(x, np.sin(np.exp(x)), color=INK, lw=2, label="$h=\\sin e^x$")
    ax.plot(x, t1, color=RUST, ls="--", label="$g''(f)f'^2$")
    ax.plot(x, t2, color=BLUE, ls="--", label="$g'(f)f''$")
    ax.plot(x, t1 + t2, color=PURPLE, lw=1.5, label="$h''$")
    ax.set(xlabel="$x$", ylim=(-15, 8))
    ax.legend(frameon=False, loc="lower left")
    _spines(ax)
    return fig


def _rosen(x, y):
    return (1 - x) ** 2 + 10 * (y - x**2) ** 2


def _rosen_grad(p):
    x, y = p
    return np.array([-2 * (1 - x) - 40 * x * (y - x**2), 20 * (y - x**2)])


def _rosen_hess(p):
    x, y = p
    return np.array([[2 - 40 * y + 120 * x**2, -40 * x], [-40 * x, 20.0]])


@figure(
    f"{NODE}-newton-vs-gd",
    node=NODE,
    caption="Навіщо друга похідна на практиці. На «банановій» функції (1 − x)² + 10(y − x²)² градієнтний спуск (синій) повзе по дну яру зигзагами: він бачить лише f'. Метод Ньютона x ← x − f''(x)⁻¹ f'(x) (червоний) враховує кривину і доходить до мінімуму (1, 1) за кілька кроків. Матриця f''(x) симетрична за теоремою 16. Саме тому в оптимізаторах другого порядку (L-BFGS, натуральний градієнт, K-FAC) наближують симетричну додатно визначену матрицю.",
)
def newton_vs_gd(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 5))
    xx, yy = np.meshgrid(np.linspace(-1.6, 1.6, 300), np.linspace(-1.7, 2.0, 300))
    ax.contour(xx, yy, np.log1p(_rosen(xx, yy)), levels=22, colors="#bbbbbb", linewidths=0.7)
    p = np.array([-0.5, 1.5])
    gd = [p.copy()]
    for _ in range(400):
        p = p - 0.012 * _rosen_grad(p)
        gd.append(p.copy())
    gd = np.array(gd)
    p = np.array([-0.5, 1.5])
    nt = [p.copy()]
    for _ in range(8):
        p = p - np.linalg.solve(_rosen_hess(p), _rosen_grad(p))
        nt.append(p.copy())
        if np.linalg.norm(p - 1) < 1e-10:
            break
    nt = np.array(nt)
    ax.plot(gd[:, 0], gd[:, 1], ".-", color=BLUE, ms=2, lw=0.8, label=f"GD, {len(gd) - 1} кроків")
    ax.plot(nt[:, 0], nt[:, 1], "o-", color=RUST, ms=5, label=f"Ньютон, {len(nt) - 1} кроків")
    ax.plot(1, 1, "*", color=GOLD, ms=16, mec=INK)
    ax.set(xlabel="$x$", ylabel="$y$", xlim=(-1.6, 1.6), ylim=(-1.7, 2.0))
    ax.legend(frameon=False, loc="lower right")
    _spines(ax)
    return fig
