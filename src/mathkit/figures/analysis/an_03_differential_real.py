"""Гл. III §2 — дійсні функції дійсної змінної: розриви першого роду й коливання, теорема 3
(анімація: скінченно багато великих коливань), «драбина» Шварца, Ролль і Лагранж з контрприкладами,
Тейлор (анімація), функція Дарбу, опуклі функції (хорди, однобічні похідні, злами на щільній
множині), Єнсен і ELBO, ReLU-мережі як кусково гладкі функції."""

from __future__ import annotations

import math
from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import real_functions as R
from mathkit.core.logic import thomae, thomae_bad_points
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.03.02"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _dot(ax, x, y, filled, color=INK):
    ax.plot([x], [y], "o", ms=6, mfc=color if filled else "white", mec=color, zorder=5)


@figure(
    f"{NODE}-first-kind",
    node=NODE,
    caption="Типи розривів. Стрибок: f(a−0) ≠ f(a+0); коливання — найбільша з трьох відстаней між f(a−0), f(a), f(a+0). Усувний розрив: f(a−0) = f(a+0) ≠ f(a) — стрибок нульовий, коливання — ні. Однобічно неперервна: f(a) = f(a−0) — неперервна зліва. sin(1/x) у нулі не має жодної однобічної границі — це не розрив першого роду, і теорема 3 до таких функцій не застосовна.",
)
def first_kind(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15, 3.4))
    x1, x2 = np.linspace(-1, 0, 50), np.linspace(0, 1, 50)
    ax = axs[0]
    ax.plot(x1, 0.3 + 0.2 * x1, color=BLUE)
    ax.plot(x2, 1.0 + 0.2 * x2, color=BLUE)
    _dot(ax, 0, 0.3, False)
    _dot(ax, 0, 1.0, False)
    _dot(ax, 0, 0.6, True, RUST)
    ax.annotate("", (0.12, 1.0), (0.12, 0.3), arrowprops={"arrowstyle": "<->", "color": GREEN})
    ax.text(0.17, 0.62, "стрибок", color=GREEN)
    ax.set_title("стрибок: $f(a-0)\\neq f(a+0)$", fontsize=10)
    ax = axs[1]
    ax.plot(np.r_[x1, x2], 0.5 + 0.3 * np.r_[x1, x2] ** 2, color=BLUE)
    _dot(ax, 0, 0.5, False)
    _dot(ax, 0, 1.0, True, RUST)
    ax.set_title("усувний: стрибок 0, коливання 0.5", fontsize=10)
    ax = axs[2]
    ax.plot(x1, 0.3 + 0.2 * x1, color=BLUE)
    ax.plot(x2, 1.0 + 0.2 * x2, color=BLUE)
    _dot(ax, 0, 0.3, True, RUST)
    _dot(ax, 0, 1.0, False)
    ax.set_title("неперервна зліва: $f(a)=f(a-0)$", fontsize=10)
    ax = axs[3]
    x = np.linspace(-0.5, 0.5, 20001)
    x = x[x != 0]
    ax.plot(x, np.sin(1 / x), color=BLUE, lw=0.4)
    ax.set_title("$\\sin(1/x)$: границь немає", fontsize=10)
    for ax in axs:
        _spines(ax)
        ax.set_yticks([])
        ax.set_xticks([0], ["$a$"])
    return fig


@figure(
    f"{NODE}-theorem3-anim",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Доведення теореми 3 на функції Тома (f(p/q) = 1/q, f(ірраціональних) = 0). Ключовий крок: коливання ω(x) → 0, коли x → c, тож на відрізку точок з ω ≥ 1/k скінченно багато (інакше їх границя c суперечила б ω → 0). Анімація: поріг 1/k падає, і над ним — щоразу скінченна множина (червоні). Усі розриви — об'єднання цих скінченних множин за k = 1, 2, 3, … — зліченні.",
)
def theorem3_anim(rng: np.random.Generator) -> FuncAnimation:
    pts = thomae_bad_points(1 / 41)
    xs = np.array([float(p) for p in pts])
    ys = np.array([float(thomae(p)) for p in pts])
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ks = [1, 2, 3, 4, 6, 8, 12, 20, 40]

    def update(i):
        ax.clear()
        k = ks[min(i, len(ks) - 1)]
        big = ys >= 1 / k - 1e-12
        ax.vlines(xs, 0, ys, color="#dddddd", lw=0.5)
        ax.scatter(xs[~big], ys[~big], s=5, color="#aaaaaa")
        ax.scatter(xs[big], ys[big], s=16, color=RUST, zorder=4)
        ax.axhline(1 / k, color=BLUE, ls="--")
        ax.text(0.01, 1 / k + 0.02, f"$\\omega \\geq 1/{k}$, точок: {int(big.sum())}", color=BLUE)
        ax.set(xlim=(0, 1), ylim=(0, 1.08), xlabel="$x$", ylabel="коливання $\\omega(x)=f(x)$")
        _spines(ax)

    return FuncAnimation(fig, update, frames=len(ks) + 2, blit=False)


@figure(
    f"{NODE}-staircase",
    node=NODE,
    caption="Строго зростаюча функція f(x) = Σ_{r < x} h(r) (III, 2; 6) з h(rₖ) = 2⁻ᵏ по раціональних rₖ ∈ ]0, 1[. Вона неперервна зліва всюди, неперервна в ірраціональних точках, а в кожній раціональній має стрибок h(r). Розриви утворюють зліченну щільну множину, тож межа «не більш ніж зліченна» в теоремі 3 досягається. Праворуч — збільшений фрагмент: стрибки є в кожному інтервалі, але вони дедалі менші.",
)
def staircase(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4))
    jumps = R.staircase_jumps(300)
    for ax, (lo, hi), n in [(axs[0], (0, 1), 1500), (axs[1], (0.55, 0.7), 1500)]:
        x = np.linspace(lo, hi, n)
        y = [R.staircase(Fraction(v).limit_denominator(10**9), 300) for v in x]
        ax.step(x, y, where="post", color=BLUE, lw=1)
        for r, h in jumps:
            if lo < r < hi and h > 2e-4:
                v = R.staircase(r, 300)
                _dot(ax, float(r), v, True, BLUE)
                _dot(ax, float(r), v + h, False, BLUE)
        ax.set(xlim=(lo, hi))
        _spines(ax)
    axs[0].set_title("$f(x)=\\sum_{r<x} h(r)$")
    axs[1].set_title("збільшено $[0.55, 0.7]$")
    return fig


@figure(
    f"{NODE}-rolle-mvt",
    node=NODE,
    caption="Теореми 4–5. (1) Ролль: між нулями є горизонтальна дотична. (2) Лагранж: дотична, паралельна хорді, f′(c) = (f(b) − f(a))/(b − a). Таких c може бути кілька. (3) Похідна може бути нескінченною: √x на [0, 1] має f′(0) = +∞, а теорема працює, c = 1/4. (4) Контрприклад Шварца (рис. 5): 1 − |x| на [−1, 1] має однобічні похідні всюди, але f′ ≠ 0 ніде — у вершині похідної немає, лише праві (−1) і ліві (+1).",
)
def rolle_mvt(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15, 3.6))
    x = np.linspace(0, np.pi, 200)
    ax = axs[0]
    f = lambda t: np.sin(t) * (1 + 0.3 * np.cos(3 * t))  # noqa: E731
    df = lambda t: np.cos(t) * (1 + 0.3 * np.cos(3 * t)) - 0.9 * np.sin(t) * np.sin(3 * t)  # noqa: E731
    ax.plot(x, f(x), color=BLUE)
    for c in R.roots_on_grid(df, 0, np.pi):
        ax.plot([c - 0.35, c + 0.35], [f(c)] * 2, color=RUST)
        ax.plot(c, f(c), "o", color=RUST, ms=4)
    ax.axhline(0, color=FAINT, lw=0.6)
    ax.set_title("Ролль: $f(a)=f(b)=0$", fontsize=10)
    ax = axs[1]
    a, b = 0.2, 3.6
    xx = np.linspace(a, b, 300)
    g = lambda t: np.sin(t) + 0.25 * t  # noqa: E731
    dg = lambda t: np.cos(t) + 0.25  # noqa: E731
    ax.plot(xx, g(xx), color=BLUE)
    ax.plot([a, b], [g(a), g(b)], color=INK, lw=1, ls="--")
    slope = (g(b) - g(a)) / (b - a)
    for c in R.mean_value_points(g, dg, a, b):
        ax.plot([c - 0.6, c + 0.6], [g(c) - 0.6 * slope, g(c) + 0.6 * slope], color=RUST)
        ax.plot(c, g(c), "o", color=RUST, ms=4)
    ax.set_title("Лагранж: дотична паралельна хорді", fontsize=10)
    ax = axs[2]
    xs = np.linspace(0, 1, 300)
    ax.plot(xs, np.sqrt(xs), color=BLUE)
    ax.plot([0, 1], [0, 1], color=INK, lw=1, ls="--")
    ax.plot([0.25 - 0.3, 0.25 + 0.3], [0.5 - 0.3, 0.5 + 0.3], color=RUST)
    ax.plot(0.25, 0.5, "o", color=RUST, ms=4)
    ax.plot([0, 0], [0, 0.35], color=GREEN, lw=2)
    ax.text(0.03, 0.3, "$f'(0)=+\\infty$", color=GREEN, fontsize=9)
    ax.set_title("$\\sqrt{x}$: $c = 1/4$", fontsize=10)
    ax = axs[3]
    xs = np.linspace(-1, 1, 201)
    ax.plot(xs, 1 - np.abs(xs), color=BLUE)
    ax.plot([-0.3, 0.0], [0.7, 1.0], color=GREEN, lw=2)
    ax.plot([0.0, 0.3], [1.0, 0.7], color=PURPLE, lw=2)
    ax.text(-0.75, 0.95, "$f'_{-}(0)=+1$", color=GREEN, fontsize=9)
    ax.text(0.2, 0.95, "$f'_{+}(0)=-1$", color=PURPLE, fontsize=9)
    ax.set_title("$1-|x|$: Ролль не діє", fontsize=10)
    for ax in axs:
        _spines(ax)
    return fig


@figure(
    f"{NODE}-taylor-anim",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Теорема 6: многочлен Тейлора Tₘ функції sin у точці 0 і остача в формі Лагранжа hᵐ⁺¹/(m+1)!·f⁽ᵐ⁺¹⁾(θh). Для sin усі похідні обмежені одиницею, тож |остача| ≤ |h|ᵐ⁺¹/(m+1)! (смуга довкола Tₘ). Вона стискається факторіально швидко — ряд Тейлора sin збігається на всій прямій. Червоним — точка x + θh з формули (III, 2; 4) для h = 3.",
)
def taylor_anim(rng: np.random.Generator) -> FuncAnimation:
    x = np.linspace(-6.5, 6.5, 500)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    derivs_at0 = [0.0, 1.0, 0.0, -1.0]
    h0 = 3.0

    def tm(m, t):
        return sum(derivs_at0[k % 4] * t**k / math.factorial(k) for k in range(m + 1))

    def update(i):
        m = [1, 3, 5, 7, 9, 11, 13][min(i, 6)]
        ax.clear()
        bound = np.abs(x) ** (m + 1) / math.factorial(m + 1)
        t = tm(m, x)
        ax.fill_between(x, t - bound, t + bound, color=GOLD, alpha=0.2)
        ax.plot(x, np.sin(x), color=INK, lw=2, label="$\\sin x$")
        ax.plot(x, t, color=BLUE, label=f"$T_{{{m}}}$")
        d_next = [np.sin, np.cos, lambda s: -np.sin(s), lambda s: -np.cos(s)][(m + 1) % 4]
        ths = R.taylor_theta(np.sin, [derivs_at0[k % 4] for k in range(m + 1)], d_next, 0.0, h0)
        for th in ths[:1]:
            ax.axvline(th * h0, color=RUST, ls=":")
            ax.text(th * h0 + 0.1, -1.8, f"$\\theta={th:.2f}$", color=RUST)
        ax.set(ylim=(-2, 2), xlim=(-6.5, 6.5))
        ax.legend(frameon=False, loc="upper left")
        _spines(ax)

    return FuncAnimation(fig, update, frames=9, blit=False)


@figure(
    f"{NODE}-darboux",
    node=NODE,
    caption="Похідна не обов'язково неперервна: f(x) = x² sin(1/x), f(0) = 0. Ліворуч: f притиснута між ±x², тож f′(0) = 0. Праворуч: f′(x) = 2x sin(1/x) − cos(1/x) коливається між ≈ −1 і 1 біля нуля і границі не має. Проте (теорема Дарбу) f′ набуває всіх проміжних значень: на кожному відрізку [1/(2nπ), 1/((2n−1)π)] вона проходить від −1 до +1. Тому похідна не може мати стрибків: розриви похідної — лише «осциляційні», як тут.",
)
def darboux(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 3.9))
    x = np.linspace(-0.25, 0.25, 40001)
    ax = axs[0]
    ax.plot(x, R.darboux(x), color=BLUE, lw=0.8)
    ax.plot(x, x**2, color=FAINT, ls="--")
    ax.plot(x, -(x**2), color=FAINT, ls="--")
    ax.set_title("$x^2\\sin(1/x)$ між $\\pm x^2$")
    ax = axs[1]
    ax.plot(x, R.darboux_prime(x), color=RUST, lw=0.4)
    ax.plot([0], [0], "o", color=INK)
    ax.text(0.01, 0.15, "$f'(0)=0$")
    ax.set(ylim=(-1.4, 1.4), title="$f'$: розривна в 0, але з властивістю Дарбу")
    for ax in axs:
        _spines(ax)
    return fig


@figure(
    f"{NODE}-convex",
    node=NODE,
    caption="Опуклі функції (теорема 7₂). (1) Хорда лежить над графіком (III, 2; 6), надграфік опуклий. (2) Кутові коефіцієнти хорд з точки x зростають (III, 2; 10). Тому існують однобічні похідні: права — границя справа (зелена), ліва — зліва, f′л ≤ f′п. (3) g(x) = Σ 2⁻ᵏ|x − rₖ| опукла, але має злам у кожній раціональній точці — недиференційовна на щільній множині. (4) Її права похідна — зростаюча «драбина»: опуклість ⟺ зростання f′п, а точки зламу — розриви монотонної функції, тож їх не більш ніж зліченно.",
)
def convex(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15.5, 3.6))
    x = np.linspace(-1.2, 1.6, 300)
    f = lambda t: np.exp(t) - t  # noqa: E731
    ax = axs[0]
    ax.fill_between(x, f(x), 4, color=BLUE, alpha=0.1)
    ax.plot(x, f(x), color=BLUE)
    a, b = -0.9, 1.3
    ax.plot([a, b], [f(a), f(b)], color=RUST)
    ax.set(ylim=(0.5, 3.5), title="хорда над графіком")
    ax = axs[1]
    x0 = -0.3
    ax.plot(x, f(x), color=BLUE)
    for h, c in [(1.6, GOLD), (1.0, PURPLE), (0.5, RUST)]:
        ax.plot([x0, x0 + h], [f(x0), f(x0 + h)], color=c, lw=1)
    sl = np.exp(x0) - 1
    ax.plot([x0 - 0.6, x0 + 0.9], [f(x0) - 0.6 * sl, f(x0) + 0.9 * sl], color=GREEN, lw=2)
    ax.set(ylim=(0.5, 3.5), title="нахили хорд $\\downarrow$ до $f'_{+}$")
    g, _, right, _, _ = R.kinked_convex(60)
    xs = np.linspace(0, 1, 3001)
    ax = axs[2]
    ax.plot(xs, g(xs), color=BLUE)
    ax.set_title("$\\sum 2^{-k}|x-r_k|$: злами всюди")
    ax = axs[3]
    ax.step(xs, right(xs), where="post", color=RUST, lw=1)
    ax.set_title("$g'_{+}$ — зростаюча, розриви в $r_k$")
    for ax in axs:
        _spines(ax)
    return fig


@figure(
    f"{NODE}-jensen-elbo",
    node=NODE,
    caption="Ймовірність і ML: нерівність Єнсена (III, 2; 7) для угнутої функції log: E[log X] ≤ log E[X]. Точки xᵢ з масами pᵢ на графіку log, їх барицентр (червоний) лежить під кривою. Різниця log E[X] − E[log X] — «щілина Єнсена». Саме так виводиться нижня межа ELBO у варіаційному виведенні й VAE: log p(x) = log E_q[p(x,z)/q(z)] ≥ E_q[log p(x,z)/q(z)]. Щілина дорівнює KL(q ‖ p(z|x)).",
)
def jensen_elbo(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    x = np.linspace(0.15, 6, 300)
    ax.plot(x, np.log(x), color=BLUE)
    xs = np.array([0.4, 1.5, 3.0, 5.2])
    ps = np.array([0.3, 0.2, 0.3, 0.2])
    ax.scatter(xs, np.log(xs), s=80 * ps / ps.max(), color=INK, zorder=4)
    m, ml = (ps * xs).sum(), (ps * np.log(xs)).sum()
    ax.fill(xs[[0, 1, 2, 3]], np.log(xs[[0, 1, 2, 3]]), color=FAINT, alpha=0.3)
    ax.plot(m, ml, "o", color=RUST, ms=8)
    ax.plot(m, np.log(m), "o", color=GREEN, ms=8)
    ax.annotate("", (m, np.log(m)), (m, ml), arrowprops={"arrowstyle": "<->", "color": INK})
    ax.text(m + 0.1, (ml + np.log(m)) / 2, "щілина Єнсена\n(= KL у VAE)", fontsize=9)
    ax.text(m + 0.1, ml - 0.25, "$E[\\log X]$", color=RUST)
    ax.text(m - 1.2, np.log(m) + 0.1, "$\\log E[X]$", color=GREEN)
    ax.set(xlabel="$x$")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-relu-net",
    node=NODE,
    caption="DL: мережа з ReLU — кусково-лінійна, тобто кусково C^∞ функція (у сенсі Шварца, с. 199–200). Ліворуч — випадкова мережа ℝ → ℝ з 1 прихованим шаром на 12 нейронів: злами там, де вмикається чи вимикається нейрон. Праворуч — її похідна: кусково стала зі стрибками в зламах. У самих зламах існують лише однобічні похідні. Автодиференціювання повертає одну з них за угодою: у PyTorch ReLU′(0) = 0.",
)
def relu_net(rng: np.random.Generator) -> plt.Figure:
    w1, b1 = rng.normal(size=12), rng.normal(size=12)
    w2 = rng.normal(size=12) / 3
    x = np.linspace(-3, 3, 4001)
    pre = np.outer(x, w1) + b1
    y = np.maximum(pre, 0) @ w2
    dy = (pre > 0).astype(float) @ (w1 * w2)
    kinks = -b1 / w1
    kinks = kinks[(kinks > -3) & (kinks < 3)]
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 3.8))
    axs[0].plot(x, y, color=BLUE)
    for k in kinks:
        axs[0].axvline(k, color=FAINT, lw=0.6)
    axs[0].set_title("$f(x)=\\sum_j w^{(2)}_j\\,\\mathrm{ReLU}(w^{(1)}_jx+b_j)$")
    axs[1].plot(x, dy, color=RUST, lw=1.2)
    axs[1].set_title("$f'$: кусково стала, стрибки в зламах")
    for ax in axs:
        _spines(ax)
    return fig
