"""Гл. IV §11 Шварца (с. 777–810) — функції, задані рядами й інтегралами: рівномірна збіжність без
збіжності похідних (IV, 11; 2)–(5), гладкість ряду Фур'є (15)–(16), пилка (17)–(18), логарифмічна
похідна добутку (теорема 112), роль мажоранти (теорема 115), формула Лейбніца (32)–(37), невласні
інтеграли (44)–(50), інтеграл Діріхле (теорема 118), подільність (теорема 119 з наслідками)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import function_series as S
from mathkit.core import parametric_integrals as P
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.11"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-derivatives-blow-up",
    node=NODE,
    caption="(IV, 11; 2)–(3), дійсна частина −i·f_n. Ліворуч: f_n(x) = sin(n²x)/n прямують до 0 рівномірно, бо |f_n| ≤ 1/n. Праворуч: їхні похідні n·cos(n²x) мають розмах n і ні до чого не прямують. Малі коливання можуть бути як завгодно крутими, тому близькість функцій нічого не каже про близькість похідних.",
)
def derivatives_blow_up(rng):
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), layout="constrained")
    x = np.linspace(0, math.pi, 3000)
    for n, c in ((1, BLUE), (3, GREEN), (7, RUST)):
        axes[0].plot(x, np.sin(n * n * x) / n, color=c, lw=1.3, label=f"$n={n}$")
        axes[1].plot(x, n * np.cos(n * n * x), color=c, lw=1.0, alpha=0.9)
    axes[0].set_title(r"$f_n=\sin(n^2x)/n\ \to\ 0$")
    axes[1].set_title(r"$f_n'=n\cos(n^2x)$")
    axes[0].legend(frameon=False, fontsize=9, loc="upper right")
    for ax in axes:
        _spines(ax)
    return fig


@figure(
    f"{NODE}-weierstrass-zoom",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Функція Вейєрштрасса S(x) = Σ sin(3ⁿx)/2ⁿ (IV, 11; 4). Ліворуч вікно навколо точки x₀ = 0,7 стискається втричі за кожен крок (вертикаль — удвічі), але графік не випрямляється: зі збільшенням проступають нові зубці. Праворуч — найбільше |S(x₀+h) − S(x₀)|/|h| для h цього масштабу в логарифмічній шкалі; воно росте як (3/2)^m. У диференційовної функції воно прямувало б до |S'(x₀)|.",
)
def weierstrass_zoom(rng):
    fig, (al, ar) = plt.subplots(
        1, 2, figsize=(9.6, 3.9), width_ratios=(1.5, 1), layout="constrained"
    )
    x0, levels, per = 0.7, 6, 12
    s0 = float(S.weierstrass_sine(x0))
    u = np.linspace(-1, 1, 1400)
    ms = np.arange(0, levels + 1)
    big = []
    for m in ms:
        h = 3.0**-m * np.concatenate([np.linspace(-1, -1 / 3, 400), np.linspace(1 / 3, 1, 400)])
        big.append(np.max(np.abs((S.weierstrass_sine(x0 + h) - s0) / h)))
    ar.semilogy(ms, big, "o", color=RUST, ms=6)
    ar.semilogy(ms, big[2] * 1.5 ** (ms - 2.0), "--", color=GREY, lw=1.2)
    ar.text(3.2, big[2] * 1.05, r"slope $\log\frac{3}{2}$", color=INK, fontsize=10)
    ar.set(xlabel=r"$m$,  $|h|\sim3^{-m}$", title="max difference quotient")
    mark = ar.axvline(0, color=BLUE, lw=1.4, alpha=0.6)
    (line,) = al.plot([], [], color=BLUE, lw=1.0)
    al.plot([0], [0], "o", color=RUST, ms=5)
    al.set(xlim=(-1, 1), ylim=(-2.6, 2.6), xticks=[], yticks=[])
    title = al.set_title("")
    _spines(al)
    _spines(ar)

    def update(k):
        z = min(k, levels * per) / per
        line.set_data(u, (S.weierstrass_sine(x0 + u * 3.0**-z) - s0) * 2.0**z)
        mark.set_xdata([z, z])
        title.set_text(rf"window $|x-x_0|\leq 3^{{-{z:.1f}}}$")
        return line, mark, title

    return FuncAnimation(fig, update, frames=levels * per + 12)


@figure(
    f"{NODE}-fourier-smoothness",
    node=NODE,
    caption="Коефіцієнти 1/n³ дають клас C¹ — і не більше (IV, 11; 15)–(16). Зліва направо: S = Σ sin(nx)/n³ та її почленні похідні; сірим — точні функції, кольорами — часткові суми з 2, 5 і 20 доданків. S і S' збігаються рівномірно. Для S'' оцінка дає лише 1/n, рівномірної збіжності немає, і гранична функція (x − π)/2 має стрибки в точках 2πk.",
)
def fourier_smoothness(rng):
    fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.5), layout="constrained")
    x = np.linspace(-1.5, 2 * math.pi + 1.5, 1201)
    y = np.mod(x, 2 * math.pi)
    exact = [
        S.sine_cubes(y),
        math.pi**2 / 6 - math.pi * y / 2 + y**2 / 4,
        np.where(np.abs(np.diff(y, append=y[-1])) > 1, np.nan, (y - math.pi) / 2),
    ]
    names = [
        r"$S=\sum \sin nx/n^3$",
        r"$S'=\sum\cos nx/n^2$",
        r"$S''=-\sum\sin nx/n$",
    ]
    for k, ax in enumerate(axes):
        ax.plot(x, exact[k], color=GREY, lw=4.5, solid_capstyle="round")
        for m, c in ((2, GOLD), (5, GREEN), (20, BLUE)):
            ax.plot(x, S.fourier_derivative(x, k, 3, m), color=c, lw=1.2, label=f"{m} terms")
        ax.set_title(names[k])
        ax.set_xticks([0, math.pi, 2 * math.pi], ["0", r"$\pi$", r"$2\pi$"])
        _spines(ax)
    axes[0].legend(frameon=False, fontsize=8)
    return fig


@figure(
    f"{NODE}-sawtooth",
    node=NODE,
    kind="webp",
    fps=8,
    caption="Ряд Σ sin(2πnx)/(πn) (IV, 11; 17). Угорі часткова сума прямує до 1/2 − x (сіра) на ]0, 1[: рівномірно на [δ, 1 − δ] (зелена смуга), але не біля кінців, де лишається викид Гіббса. Унизу — почленна похідна 2Σcos 2πnx: вона розбігається в кожній точці, хоча сума S нескінченно диференційовна на ]0, 1[ і S' = −1 (пунктир). Розбіжність ряду похідних не доводить, що похідної немає.",
)
def sawtooth(rng):
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 5.4), sharex=True, layout="constrained")
    x = np.linspace(0, 1, 1201)
    a.axvspan(0.1, 0.9, color=GREEN, alpha=0.10, lw=0)
    a.plot(x[1:-1], 0.5 - x[1:-1], color=GREY, lw=4)
    (l1,) = a.plot([], [], color=BLUE, lw=1.3)
    (l2,) = b.plot([], [], color=RUST, lw=1.0)
    b.axhline(-1, color=INK, ls="--", lw=1)
    a.set(ylim=(-0.72, 0.72))
    b.set(ylim=(-16, 16), xlim=(0, 1), xlabel="$x$")
    b.set_title(r"$2\sum_{n\leq m}\cos 2\pi nx$", fontsize=11)
    title = a.set_title("")
    ms = list(range(1, 13)) + list(range(14, 41, 2)) + [40] * 6
    _spines(a)
    _spines(b)

    def update(k):
        m = ms[k]
        l1.set_data(x, S.sawtooth_partial(x, m))
        l2.set_data(x, S.sawtooth_derivative_partial(x, m))
        title.set_text(rf"$\sum_{{n\leq m}}\sin(2\pi nx)/(\pi n)$,  $m={m}$")
        return l1, l2, title

    return FuncAnimation(fig, update, frames=len(ms))


@figure(
    f"{NODE}-log-derivative",
    node=NODE,
    caption="Наслідок теореми 112. Ліворуч — часткові добутки πxΠ(1 − x²/n²), що прямують до sin πx; праворуч — суми логарифмічних похідних множників 1/x + Σ2x/(x² − n²), що прямують до π ctg πx (сіре). Множники перетворюються на доданки, нулі добутку — на полюси суми. Збіжність локально рівномірна там, де жоден множник не дорівнює 0.",
)
def log_derivative(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 3.9), layout="constrained")
    x = np.linspace(-2.45, 2.45, 1600)
    a.plot(x, np.sin(np.pi * x), color=GREY, lw=4.5)
    cot = np.pi / np.tan(np.pi * x)
    b.plot(x, np.where(np.abs(cot) > 14, np.nan, cot), color=GREY, lw=4.5)
    for m, c in ((2, GOLD), (5, GREEN), (40, BLUE)):
        n = np.arange(1, m + 1)
        a.plot(x, np.pi * x * np.prod(1 - (x[:, None] / n) ** 2, axis=1), color=c, lw=1.3)
        v = S.cotangent_partial(x, m)
        b.plot(x, np.where(np.abs(v) > 14, np.nan, v), color=c, lw=1.3, label=f"$m={m}$")
    a.set(ylim=(-2.6, 2.6), title=r"$\pi x\prod_{n\leq m}(1-x^2/n^2)\ \to\ \sin\pi x$")
    b.set(
        ylim=(-12, 12), title=r"$\frac{1}{x}+\sum_{n\leq m}\frac{2x}{x^2-n^2}\ \to\ \pi\cot\pi x$"
    )
    b.legend(frameon=False, fontsize=9, loc="lower left")
    for ax in (a, b):
        ax.axhline(0, color=GREY, lw=0.7)
        _spines(ax)
    return fig


@figure(
    f"{NODE}-majorant",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Чому в теоремі 115 потрібна мажоранта. Для h(x, t) = x³e^{−x²t} зображено t ↦ ∂h/∂x(x, t) при x → 0. Площа під кривою весь час дорівнює 1 (це f'(x), бо f(x) = x), але маса тікає на нескінченність, і при x = 0 лишається нульова функція з інтегралом 0 ≠ f'(0) = 1. Пунктир — найменша можлива мажоранта sup_x|∂h/∂x| = C/t; вона не інтегровна, тож теорема не застосовна.",
)
def majorant(rng):
    fig, ax = plt.subplots(figsize=(8, 3.9), layout="constrained")
    t = np.linspace(0.01, 60, 1800)
    s = np.linspace(0, 12, 4000)
    cst = np.max(np.abs((3 * s - 2 * s * s) * np.exp(-s)))
    ax.plot(t, cst / t, "--", color=RUST, lw=1.3)
    ax.text(7.5, 0.125, r"$\sup_x|\partial h/\partial x|=C/t$", color=RUST)
    (line,) = ax.plot([], [], color=BLUE, lw=1.8)
    fill = [None]
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set(xlim=(0, 60), ylim=(-0.06, 0.32), xlabel="$t$")
    title = ax.set_title("")
    _spines(ax)
    xs = np.concatenate([np.geomspace(0.9, 0.06, 60), np.full(8, 0.06)])

    def update(k):
        y = P.escaping_mass(xs[k], t)[1]
        line.set_data(t, y)
        if fill[0] is not None:
            fill[0].remove()
        fill[0] = ax.fill_between(t, 0, y, color=BLUE, alpha=0.18, lw=0)
        title.set_text(
            rf"$x={xs[k]:.2f}$:   $\int_0^\infty\frac{{\partial h}}{{\partial x}}(x,t)\,dt=1$"
        )
        return line, title

    return FuncAnimation(fig, update, frames=len(xs))


@figure(
    f"{NODE}-leibniz",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Три внески в похідну інтеграла F(x) = ∫_{α(x)}^{β(x)} h(x, t)dt (той самий прийом, що в (IV, 11; 32)–(36)): крива h(x, ·) піднімається (синє, ∫∂h/∂x), права межа рухається (зелене, h(x, β)β'), ліва межа рухається (руде, −h(x, α)α'). Зображено зміну за крок Δx = 0,12. Унизу — F і її похідна, складена з трьох внесків.",
)
def leibniz(rng):
    fig, (a, b) = plt.subplots(
        2, 1, figsize=(7.6, 5.6), height_ratios=(1.7, 1), layout="constrained"
    )

    def h(x, t):
        return 1.0 + 0.45 * np.sin(2 * t + 1.5 * x) + 0.25 * x

    def hx(x, t):
        return 0.675 * np.cos(2 * t + 1.5 * x) + 0.25

    lo = (lambda x: 0.6 + 0.35 * math.sin(1.4 * x), lambda x: 0.49 * math.cos(1.4 * x))
    hi = (lambda x: 3.2 + 0.7 * math.sin(x), lambda x: 0.7 * math.cos(x))
    xs = np.linspace(0, 3, 60)
    big = np.array([P.integral(h, x, lo[0](x), hi[0](x)) for x in xs])
    der = np.array([P.leibniz(h, hx, lo, hi, x) for x in xs])
    b.plot(xs, big, color=INK, lw=1.6, label="$F$")
    b.plot(xs, der, color=PURPLE, lw=1.6, label="$F'$")
    b.legend(frameon=False, loc="lower left", ncol=2)
    b.set(xlabel="$x$", xlim=(0, 3), ylim=(-1.6, 5.8))
    dot = b.scatter([0, 0], [0, 0], color=[INK, PURPLE], s=28, zorder=5)
    t = np.linspace(0, 4.3, 900)
    dx = 0.12

    def update(k):
        x = xs[k]
        a.clear()
        p, q, p2, q2 = lo[0](x), hi[0](x), lo[0](x + dx), hi[0](x + dx)
        y, y2 = h(x, t), h(x + dx, t)
        mid = (t >= p) & (t <= q)
        a.fill_between(t, 0, y, where=mid, color=GREY, alpha=0.3, lw=0)
        a.fill_between(t, y, y2, where=mid, color=BLUE, alpha=0.55, lw=0)
        for u, v, c in ((q, q2, GREEN), (p, p2, RUST)):
            s = np.linspace(min(u, v), max(u, v), 20)
            a.fill_between(s, 0, h(x, s), color=c, alpha=0.6, lw=0)
        a.plot(t, y, color=INK, lw=1.4)
        a.plot(t, y2, color=BLUE, lw=1.0)
        a.set(xlim=(0, 4.3), ylim=(0, 2.6), yticks=[], xticks=[p, q])
        a.set_xticklabels([r"$\alpha(x)$", r"$\beta(x)$"])
        a.set_title(rf"$h(x,\cdot)$,  $x={x:.2f}$")
        _spines(a)
        dot.set_offsets([[x, big[k]], [x, der[k]]])
        return ()

    _spines(b)
    return FuncAnimation(fig, update, frames=len(xs))


@figure(
    f"{NODE}-cauchy",
    node=NODE,
    caption="Приклад 1 (IV, 11; 44)–(50). Ліворуч f_c(x) = ∫_{−c}^{c} e^{itx}/(1+t²)dt прямують до πe^{−|x|} рівномірно на всій прямій. Праворуч їхні похідні збігаються лише локально рівномірно поза нулем (теорема 117): усі g_c неперервні й дорівнюють 0 при x = 0, а границя має там стрибок з π на −π. Тому f диференційовна всюди, крім нуля.",
)
def cauchy(rng):
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.8), layout="constrained")
    x = np.linspace(-3, 3, 601)
    e = np.pi * np.exp(-np.abs(x))
    axes[0].plot(x, e, color=GREY, lw=4.5)
    for part in (x < 0, x > 0):
        axes[1].plot(x[part], (-np.sign(x) * e)[part], color=GREY, lw=4.5)
    for c, col in ((2, GOLD), (6, GREEN), (30, BLUE)):
        axes[0].plot(x, P.cauchy_transform(x, c), color=col, lw=1.2)
        axes[1].plot(x, P.cauchy_transform(x, c, 1), color=col, lw=1.2, label=f"$c={c}$")
    axes[0].set_title(r"$f_c\ \to\ \pi e^{-|x|}$")
    axes[1].set_title(r"$f_c'\ \to\ -\pi\,\mathrm{sgn}(x)\,e^{-|x|}$")
    axes[1].legend(frameon=False, fontsize=9)
    for ax in axes:
        _spines(ax)
    return fig


@figure(
    f"{NODE}-dirichlet",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Теорема 118. Ліворуч — підінтегральна функція e^{−xt} sin t/t; множник e^{−xt} гасить коливання. Праворуч — J(x) = π/2 − arctg x. Коли x зменшується до 0, загасання зникає, збіжність стає лише умовною, але оцінка залишку 2/c від x не залежить. Тому J неперервна в нулі, і J(0) = ∫₀^∞ sin t/t dt = π/2.",
)
def dirichlet(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.8), width_ratios=(1.5, 1), layout="constrained")
    t = np.linspace(1e-6, 30, 1500)
    sinc = np.sin(t) / t
    xs = np.concatenate([np.geomspace(2.5, 0.01, 60), np.zeros(10)])
    s = np.linspace(0, 3, 300)
    b.plot(s, np.pi / 2 - np.arctan(s), color=INK, lw=1.6)
    b.axhline(np.pi / 2, color=GREY, ls="--", lw=1)
    b.set_yticks([0, np.pi / 4, np.pi / 2], ["0", r"$\pi/4$", r"$\pi/2$"])
    b.set(xlabel="$x$", title=r"$J(x)=\frac{\pi}{2}-\arctan x$", ylim=(0, 1.75), xlim=(-0.08, 3))
    dot = b.scatter([0], [0], color=RUST, s=40, zorder=5)
    _spines(b)

    def update(k):
        y = np.exp(-xs[k] * t) * sinc
        a.clear()
        a.plot(t, sinc, color=GREY, lw=1.0)
        a.plot(t, y, color=BLUE, lw=1.5)
        a.fill_between(t, 0, y, where=y > 0, color=BLUE, alpha=0.25, lw=0)
        a.fill_between(t, 0, y, where=y < 0, color=RUST, alpha=0.35, lw=0)
        a.set(xlim=(0, 30), ylim=(-0.27, 1.05), xlabel="$t$")
        a.set_title(rf"$e^{{-xt}}\,\sin t/t$,  $x={xs[k]:.2f}$")
        _spines(a)
        dot.set_offsets([[xs[k], P.damped_dirichlet_exact(xs[k])]])
        return ()

    return FuncAnimation(fig, update, frames=len(xs))


@figure(
    f"{NODE}-division",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Наслідок 1 теореми 119 для кола f = x² + y² − 1 = 0. Ліворуч U = cos f − 1: на колі (руде) вона дорівнює нулю разом із першими похідними, тобто має нулі порядку 2. Праворуч частка V = U/f². Формально на колі це 0/0, але V продовжується до гладкої функції зі значенням −1/2 на всьому колі.",
)
def division(rng):
    fig = plt.figure(figsize=(9.6, 4.4))
    r = np.linspace(0, 1.75, 45)
    th = np.linspace(0, 2 * np.pi, 73)
    rr, tt = np.meshgrid(r, th)
    x, y = rr * np.cos(tt), rr * np.sin(tt)
    f = rr**2 - 1
    c, s = np.cos(th), np.sin(th)
    data = [
        (np.cos(f) - 1, 0.0, r"$U=\cos f-1$", BLUE),
        (P.circle_quotient(x, y), -0.5, r"$V=U/f^2$", GREEN),
    ]
    for i, (z, level, name, col) in enumerate(data):
        ax = fig.add_subplot(1, 2, i + 1, projection="3d")
        ax.plot_surface(x, y, z, color=col, alpha=0.45, lw=0.25, edgecolor="white", rcount=36)
        ax.plot(c, s, level * np.ones_like(th), color=RUST, lw=2.6, zorder=10)
        ax.set_title(name, y=0.95)
        ax.set_axis_off()
        ax.set_box_aspect((1, 1, 0.6), zoom=1.15)
        ax.view_init(elev=28)
    fig.subplots_adjust(0, 0, 1, 1, 0, 0)
    return spin(fig, frames=60, sweep=90, rock=True)


@figure(
    f"{NODE}-hard-constraint",
    node=NODE,
    caption="Жорстка крайова умова в PINN як наслідок 1 теореми 119 при k = 1. Ліворуч — «мережа» V, довільна гладка функція. Посередині — нормальне рівняння межі f = 1 − x² − y²/0,49. Праворуч — добуток u = fV: він дорівнює нулю на еліпсі за будь-яких ваг. Теорема дає й обернене: кожна гладка u з u = 0 на межі має саме такий вигляд, тож параметризація нічого не втрачає.",
)
def hard_constraint(rng):
    fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.2), layout="constrained")
    x, y = np.meshgrid(np.linspace(-1.2, 1.2, 241), np.linspace(-0.9, 0.9, 181))
    w = rng.normal(size=(12, 3))
    a = rng.normal(size=12) / 3
    v = np.tensordot(
        a,
        np.tanh(2 * w[:, 0, None, None] * x + 2 * w[:, 1, None, None] * y + w[:, 2, None, None]),
        1,
    )
    f = 1 - x**2 - y**2 / 0.49
    for ax, z, name in zip(
        axes, (v, f, f * v), ("network $V$", r"$f=1-x^2-y^2/0.49$", r"$u=f\,V$"), strict=True
    ):
        z = np.where(f > -0.02, z, np.nan)
        m = np.nanmax(np.abs(z))
        ax.contourf(x, y, z, levels=np.linspace(-m, m, 25), cmap="RdBu_r")
        ax.contour(x, y, f, levels=[0], colors=[INK], linewidths=1.6)
        ax.set(aspect="equal", title=name)
        ax.axis("off")
    return fig
