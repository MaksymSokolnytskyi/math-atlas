"""Гл. III §7 — формула Тейлора, максимум і мінімум: анімація многочленів Тейлора з
коридором Лагранжа, порядок залишку, розклад без другої похідної, шість випадків для двох змінних,
пара −(x² + y⁴) / −x² + y⁴, області знаку біля сідла, наближення Лапласа."""

from __future__ import annotations

from math import factorial

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import taylor as T
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

NODE = "an.03.07"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _phi(t):
    """Модельне звуження на пряму: Φ(t) = sin(2t)·e^{t/2} = Im e^{(1/2 + 2i)t}."""
    return np.sin(2 * t) * np.exp(0.5 * t)


def _phi_derivs(n):
    """Φ^{(k)}(0) для Φ = Im e^{(1/2 + 2i)t}: Im (1/2 + 2i)^k."""
    z = 0.5 + 2j
    return [float((z**k).imag) for k in range(n)]


@figure(
    f"{NODE}-taylor-anim",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Теорема 20 на прямій t ↦ Φ(t) = f(x + th): многочлени Тейлора порядку m (червоні) і коридор ±M|t|^{m+1}/(m+1)! (золото), у якому за (III, 7; 2) мусить лежати Φ. Тут M = sup |Φ^{(m+1)}| на [−2, 2]. З ростом m коридор звужується біля нуля і розширюється далеко від нього: Тейлор — локальне наближення, і його точність контролює саме (m+1)-ша похідна.",
)
def taylor_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(8, 4.4))
    t = np.linspace(-2, 2, 500)
    ds = _phi_derivs(12)
    z = 0.5 + 2j

    def update(m):
        ax.clear()
        poly = sum(ds[k] * t**k / factorial(k) for k in range(m + 1))
        big_m = abs(z) ** (m + 1) * np.exp(0.5 * 2)  # |Φ^{(m+1)}| ≤ |z|^{m+1} e^{t/2}
        band = big_m * np.abs(t) ** (m + 1) / factorial(m + 1)
        ax.fill_between(
            t, poly - band, poly + band, color=GOLD, alpha=0.25, label="коридор (III, 7; 2)"
        )
        ax.plot(t, _phi(t), color=INK, lw=2, label="$\\Phi(t)$")
        ax.plot(t, poly, color=RUST, lw=1.5, label=f"Тейлор, $m={m}$")
        ax.set(ylim=(-4, 4), xlim=(-2, 2), xlabel="$t$")
        ax.legend(frameon=False, loc="upper left", fontsize=9)
        _spines(ax)

    return FuncAnimation(fig, update, frames=[*range(10), 9, 9], blit=False)


@figure(
    f"{NODE}-remainder-orders",
    node=NODE,
    caption="Теорема 21 у логарифмічному масштабі: для f = eˣ sin y залишок |f(x + h) − T_m(h)| уздовж фіксованого напрямку спадає як ‖h‖^{m+1}. Нахили 1, 2, 3, 4 для m = 0, 1, 2, 3 (пунктир — еталонні прямі). Залишок o(‖h‖^m) з (III, 7; 10) — це те, що лежить нижче за пряму нахилу m.",
)
def remainder_orders(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.6))
    x, d = np.array([0.2, 0.4]), np.array([0.8, -0.6])

    def f(p):
        return np.exp(p[0]) * np.sin(p[1])

    def tens(p):
        ex, s, c = np.exp(p[0]), np.sin(p[1]), np.cos(p[1])
        cyc = [s, c, -s, -c]
        t3 = np.zeros((2, 2, 2))
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    t3[i, j, k] = ex * cyc[[i, j, k].count(1) % 4]
        return [
            np.array(ex * s),
            ex * np.array([s, c]),
            ex * np.array([[s, c], [c, -s]]),
            t3,
        ]

    rs = np.logspace(-3, 0, 40)
    for m, c in zip(range(4), [GREEN, BLUE, PURPLE, RUST], strict=True):
        err = [abs(f(x + r * d) - T.taylor_poly(tens(x)[: m + 1], r * d)) for r in rs]
        ax.loglog(rs, err, color=c, lw=2, label=f"$m={m}$")
        ax.loglog(rs, err[-1] * (rs / rs[-1]) ** (m + 1), color=c, ls=":", lw=1)
    ax.set(xlabel="$\\|h\\|$", ylabel="$|f(x+h)-T_m(h)|$", title="залишок $\\sim\\|h\\|^{m+1}$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-wild-example",
    node=NODE,
    caption="Зауваження після теореми 21₂: розклад f(a + h) = L₀ + L₁h + o(h²) ще не гарантує другої похідної. f = x²·sin(1/x²) (синій) затиснута між ±x², тож f(h) = 0 + 0·h + o(h). Але f' = 2x sin(1/x²) − (2/x) cos(1/x²) (червоний, обрізаний) необмежено коливається біля нуля. f' розривна в 0, і f'' там немає. Тому теорема 21₂ вимагає, щоб f наперед була m разів диференційовна.",
)
def wild_example(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4))
    x = np.linspace(-0.6, 0.6, 20001)
    x = x[x != 0]
    axs[0].plot(x, T.wild_example(x, 1), color=BLUE, lw=0.6)
    axs[0].plot(x, x**2, color=INK, ls="--", lw=1)
    axs[0].plot(x, -(x**2), color=INK, ls="--", lw=1)
    axs[0].set(title="$f=x^2\\sin(1/x^2)$, $|f|\\leq x^2$")
    axs[1].plot(x, np.clip(T.wild_derivative(x, 1), -60, 60), color=RUST, lw=0.4)
    axs[1].set(title="$f'$ біля нуля (обрізано до $\\pm60$)", ylim=(-65, 65))
    for ax in axs:
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-extrema-cases",
    node=NODE,
    caption="Шість випадків Шварца для квадратичної частини ½(rX² + 2sXY + tY²) (III, 7; 42) у стаціонарній точці. 1–2: rt − s² > 0 — строгий максимум або мінімум (еліпси). 3: rt − s² < 0 — сідло: дві прямі D, D' (червоні) ділять площину на чотири кути, у яких знак різний. 4–5: rt − s² = 0 — форма вироджена, знак сталий, але на прямій D нуль. Висновок залежить від вищих похідних. 6: r = s = t = 0 — друга похідна нічого не каже.",
)
def extrema_cases(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 3, figsize=(11, 7.2))
    xx, yy = np.meshgrid(np.linspace(-1, 1, 201), np.linspace(-1, 1, 201))
    params = [
        (-2.0, 0.5, -1.0, "1: max"),
        (2.0, 0.5, 1.0, "2: min"),
        (1.0, 2.0, 1.0, "3: сідло"),
        (-1.0, 1.0, -1.0, "4: $\\leq0$, вироджена"),
        (1.0, 1.0, 1.0, "5: $\\geq0$, вироджена"),
        (0.0, 0.0, 0.0, "6: $r=s=t=0$"),
    ]
    for ax, (r, s, t, name) in zip(axs.flat, params, strict=True):
        q = 0.5 * (r * xx**2 + 2 * s * xx * yy + t * yy**2)
        if np.ptp(q) > 0:
            lim = np.abs(q).max()
            ax.contourf(
                xx, yy, q, levels=np.linspace(-lim, lim, 21), cmap="RdBu_r", rasterized=True
            )
            ax.contour(xx, yy, q, levels=[0], colors=RUST, linewidths=2)
            if abs(r * t - s * s) < 1e-12:
                v = np.array([-s, r]) / np.hypot(s, r)
                ax.plot([-v[0], v[0]], [-v[1], v[1]], color=RUST, lw=2)
        else:
            ax.set_facecolor("#f1efe8")
            ax.text(0, 0, "?", ha="center", va="center", fontsize=40, color=INK)
        ax.set(aspect="equal", xticks=[], yticks=[], xlim=(-1, 1), ylim=(-1, 1))
        ax.set_title(f"{name}\n$r={r:g},\\ s={s:g},\\ t={t:g}$", fontsize=10)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-quartic-pair",
    node=NODE,
    caption="Зауваження до теореми 24. Ліворуч f = −(x² + y⁴), праворуч f = −x² + y⁴. У нулі однакові перші дві похідні: ½f''(0)(X, Y)² = −X². Форма недодатна, але не від'ємно визначена: вздовж осі y вона нуль. Ліворуч у нулі строгий максимум, праворуч — ні (f(0, y) = y⁴ > 0). Отже, «f'' ≤ 0» — лише необхідна умова, а достатня — f''(a)X² ≤ −δ‖X‖² (III, 7; 39).",
)
def quartic_pair(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(11, 4.6))
    xx, yy = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-1, 1, 70))
    for i, (z, title) in enumerate(
        [(-(xx**2 + yy**4), "$-(x^2+y^4)$: максимум"), (-(xx**2) + yy**4, "$-x^2+y^4$: немає")]
    ):
        ax = fig.add_subplot(1, 2, i + 1, projection="3d")
        ax.plot_surface(xx, yy, z, cmap="RdBu_r", rasterized=True, linewidth=0, alpha=0.9)
        ys = np.linspace(-1, 1, 100)
        ax.plot(0 * ys, ys, -(ys**4) if i == 0 else ys**4, color=GOLD, lw=3)
        ax.set(xlabel="$x$", ylabel="$y$", title=title)
        ax.view_init(25, -50)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-saddle-regions",
    node=NODE,
    caption="Випадок 3 і зауваження 2° до теореми 24: f = x² − 2y² + x³ у сідлі (0, 0). Прямі D, D' (пунктир) — нулі квадратичної форми X² − 2Y². У будь-якому замкненому куті строго всередині (золотий сектор) знак f − f(a) визначається формою на досить малому радіусі ε. Але ε залежить від кута, тож біля самих D, D' справжня крива f = f(a) (чорна) відхиляється від прямих. Як саме — вирішують похідні вищих порядків (тут x³).",
)
def saddle_regions(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.6, 6))
    xx, yy = np.meshgrid(np.linspace(-1.2, 1.2, 401), np.linspace(-1.2, 1.2, 401))
    f = xx**2 - 2 * yy**2 + xx**3
    ax.contourf(xx, yy, np.sign(f), levels=[-1.5, 0, 1.5], colors=["#c9d6e3", "#ecd5c8"])
    ax.contour(xx, yy, f, levels=[0], colors=INK, linewidths=2)
    s = np.linspace(-1.2, 1.2, 10)
    ax.plot(s, s / np.sqrt(2), color=RUST, ls="--")
    ax.plot(s, -s / np.sqrt(2), color=RUST, ls="--")
    phi = np.linspace(-0.4, 0.4, 50)
    ax.fill(
        np.r_[0, 0.5 * np.cos(phi), 0],
        np.r_[0, 0.5 * np.sin(phi), 0],
        color=GOLD,
        alpha=0.6,
    )
    ax.text(0.55, 0.05, "$f>f(a)$", fontsize=11)
    ax.text(-0.15, 0.85, "$f<f(a)$", fontsize=11)
    ax.set(aspect="equal", xlabel="$x$", ylabel="$y$", title="$f=x^2-2y^2+x^3$")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-laplace-approx",
    node=NODE,
    caption="Застосування в імовірності: наближення Лапласа. Розкладемо log p(θ) за Тейлором до другого порядку в моді θ* (там f' = 0 за теоремою 23, а f'' < 0 за теоремою 24). Виходить гаусіана N(θ*, −1/(log p)''(θ*)). Чорне — апостеріорний розподіл Beta(8, 4), червоне — його наближення Лапласа. Точність контролює кубічний член Тейлора, тобто асиметрія.",
)
def laplace_approx(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    a, b = 8.0, 4.0
    th = np.linspace(0.001, 0.999, 800)
    logp = (a - 1) * np.log(th) + (b - 1) * np.log(1 - th)
    from math import lgamma

    logz = lgamma(a) + lgamma(b) - lgamma(a + b)
    dens = np.exp(logp - logz)
    mode = (a - 1) / (a + b - 2)
    curv = -(a - 1) / mode**2 - (b - 1) / (1 - mode) ** 2
    sigma = np.sqrt(-1 / curv)
    gauss = np.exp(-0.5 * ((th - mode) / sigma) ** 2) / (sigma * np.sqrt(2 * np.pi))
    ax.plot(th, dens, color=INK, lw=2, label="Beta(8, 4)")
    ax.plot(
        th, gauss, color=RUST, lw=1.5, ls="--", label=f"Лаплас: $N({mode:.2f},\\ {sigma:.3f}^2)$"
    )
    ax.axvline(mode, color=GOLD, lw=1)
    ax.set(
        xlabel="$\\theta$",
        title="$\\log p(\\theta)\\approx\\log p(\\theta^*)+\\frac{1}{2}(\\log p)''(\\theta^*)(\\theta-\\theta^*)^2$",
    )
    ax.legend(frameon=False)
    _spines(ax)
    return fig
