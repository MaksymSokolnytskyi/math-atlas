"""Гл. III §8 — теорема про неявну функцію: стиснення з доведення теореми 25 (анімація),
крива як локальний графік, особливі точки й гілки, множина оборотних матриць, обернені
й відкриті відображення, неявне диференціювання в DEQ, складки в продовженні за параметром."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Rectangle

from mathkit.core import implicit as I
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

NODE = "an.03.08"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _f(x, y):
    return x**2 + y**2 + 0.3 * x * y**2 - 1.0


@figure(
    f"{NODE}-contraction-anim",
    node=NODE,
    kind="webp",
    fps=3,
    caption="Доведення теореми 25 для кривої x² + y² + 0.3xy² = 1 біля (a, b) = (0.6, 0.74). Праворуч: Φ_λ(Y) = Y − Q⁻¹f(λ, b + Y) з замороженою Q = ∂f/∂y(a, b). На кулі B₂ = [−β, β] вона має нахил ≤ 1/2 і переводить B₂ у себе (III, 8; 10–13). Тому за принципом стискаючих відображень є єдина нерухома точка — розв'язок (павутинна діаграма). Ліворуч: λ = x пробігає A₂, нерухома точка неперервно рухається, і виходить графік неявної функції y = g(x) (червоний).",
)
def contraction_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.6))
    a = 0.6
    b = float(
        I.newton_solve(
            lambda x, y: np.array([_f(x, y[0])]),
            lambda x, y: np.array([[2 * y[0] + 0.6 * x * y[0]]]),
            a,
            [0.8],
        )[0]
    )
    q = 2 * b + 0.6 * a * b
    beta = 0.2
    lams = np.linspace(0.45, 0.75, 13)
    xx, yy = np.meshgrid(np.linspace(-1.3, 1.3, 300), np.linspace(-1.3, 1.3, 300))
    path_x, path_y = [], []

    def update(i):
        lam = lams[min(i, len(lams) - 1)]
        for ax in axs:
            ax.clear()
        ax = axs[0]
        ax.contour(xx, yy, _f(xx, yy), levels=[0], colors=INK, linewidths=1.5)
        ax.add_patch(
            Rectangle((lams[0], b - beta), lams[-1] - lams[0], 2 * beta, fill=False, ec=GOLD, lw=2)
        )
        y_sol, _ = I.contraction_solve(
            lambda x, y: np.array([_f(x, y[0])]), np.array([[q]]), lam, [b]
        )
        if i < len(lams):
            path_x.append(lam)
            path_y.append(y_sol[0])
        ax.plot(path_x, path_y, color=RUST, lw=3)
        ax.plot(lam, y_sol[0], "o", color=RUST)
        ax.axvline(lam, color=BLUE, lw=0.8, ls=":")
        ax.set(
            aspect="equal", xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), title="$A_2\\times B_2$ і $y=g(x)$"
        )
        _spines(ax)
        ax = axs[1]
        ys = np.linspace(-beta, beta, 200)
        phi = ys - _f(lam, b + ys) / q
        ax.plot(ys, phi, color=BLUE, lw=2, label="$\\Phi_\\lambda(Y)$")
        ax.plot(ys, ys, color=INK, lw=1, ls="--", label="$Y$")
        ax.add_patch(Rectangle((-beta, -beta), 2 * beta, 2 * beta, fill=False, ec=GOLD, lw=1.5))
        yk = 0.0
        for _ in range(6):
            yn = yk - _f(lam, b + yk) / q
            ax.plot([yk, yk], [yk, yn], color=RUST, lw=0.8)
            ax.plot([yk, yn], [yn, yn], color=RUST, lw=0.8)
            yk = yn
        ax.set(
            xlim=(-beta * 1.1, beta * 1.1),
            ylim=(-beta * 1.1, beta * 1.1),
            aspect="equal",
            title=f"$\\lambda={lam:.3f}$",
        )
        ax.legend(frameon=False, loc="lower right", fontsize=9)
        _spines(ax)

    return FuncAnimation(fig, update, frames=len(lams) + 3, blit=False)


@figure(
    f"{NODE}-local-graph",
    node=NODE,
    caption="Теорема 28 геометрично. Крива f(x, y) = 0 (тут x⁴ + y⁴ − 2x² + 0.5y = 0.3) — не графік. Але біля кожної точки, де ∂f/∂y ≠ 0, вона є графіком y = g(x) у прямокутнику A × B (золоті). Червоні точки — ∂f/∂y = 0, тобто вертикальні дотичні: там жоден прямокутник не допоможе. Біля них крива — графік x = h(y), бо ∂f/∂x ≠ 0 (с. 307).",
)
def local_graph(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 5.6))

    def f(x, y):
        return x**4 + y**4 - 2 * x**2 + 0.5 * y - 0.3

    xx, yy = np.meshgrid(np.linspace(-1.8, 1.8, 600), np.linspace(-1.6, 1.4, 600))
    ax.contour(xx, yy, f(xx, yy), levels=[0], colors=INK, linewidths=2)
    fy = 4 * yy**3 + 0.5
    cs = ax.contour(xx, yy, fy, levels=[0], alpha=0)
    pts = []
    for seg in cs.allsegs[0]:
        vals = f(seg[:, 0], seg[:, 1])
        idx = np.nonzero(np.sign(vals[:-1]) != np.sign(vals[1:]))[0]
        pts.extend(seg[idx])
    for p in pts:
        ax.plot(*p, "o", color=RUST, ms=8)
    for x0 in (-1.2, 0.3, 1.25):
        ys = np.linspace(-1.6, 1.4, 4000)
        vals = f(x0, ys)
        roots = ys[np.nonzero(np.sign(vals[:-1]) != np.sign(vals[1:]))[0]]
        for y0 in roots[:2]:
            ax.add_patch(Rectangle((x0 - 0.12, y0 - 0.18), 0.24, 0.36, fill=False, ec=GOLD, lw=2))
    ax.set(aspect="equal", xlabel="$x$", ylabel="$y$", title="локально — графік $y=g(x)$")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-singular-points",
    node=NODE,
    caption="Особливі точки ∂f/∂x = ∂f/∂y = 0 (с. 307–308). Ліворуч: x² + y² = 0 — ізольована точка, тричлен r + 2sm + tm² = 2 + 2m² без коренів (сусідні лінії рівня — кола). У центрі: лемніската (x² + y²)² = x² − y² — подвійна точка. Тричлен −2 + 2m² має корені ±1, і заміна m = y/x розділяє криву на дві C¹-гілки з дотичними y = ±x (червоні). Праворуч: вістря y² = x³ — подвійний корінь m = 0, умова (III, 8; 38₄) порушена, гілок немає.",
)
def singular_points(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(12, 4.2))
    xx, yy = np.meshgrid(np.linspace(-1.2, 1.2, 500), np.linspace(-1.2, 1.2, 500))
    axs[0].contour(xx, yy, xx**2 + yy**2, levels=[0.05, 0.2, 0.5, 1.0], colors="#bbbbbb")
    axs[0].plot(0, 0, "o", color=INK, ms=7)
    axs[0].set_title("$x^2+y^2=0$: ізольована")
    axs[1].contour(
        xx, yy, (xx**2 + yy**2) ** 2 - (xx**2 - yy**2), levels=[0], colors=INK, linewidths=2
    )
    for m in I.branch_slopes(-2.0, 0.0, 2.0):
        s = np.linspace(-0.5, 0.5, 10)
        axs[1].plot(s, m * s, color=RUST, ls="--")
    axs[1].set_title("$z$ і $-z$ у проколотій площині")
    axs[2].contour(xx, yy, yy**2 - xx**3, levels=[0], colors=INK, linewidths=2)
    axs[2].plot(0, 0, "o", color=RUST)
    axs[2].set_title("$y^2=x^3$: вістря")
    for ax in axs:
        ax.set(aspect="equal", xlim=(-1.2, 1.2), ylim=(-1.2, 1.2))
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-invertible-slice",
    node=NODE,
    caption="Теорема 27: множина 𝒰 оборотних операторів відкрита. Зріз простору 2×2-матриць площиною u₀ + sA + tB (A = diag(1, −1), B = [[0, 1], [1, 0]]), колір — det. Чорна крива det = 0 — межа 𝒰. Навколо u₀ лежить куля радіуса ‖u₀⁻¹‖⁻¹ (у нормі оператора; золотим — її переріз цією площиною): у ній ряд Неймана (III, 8; 26) збігається, і всі матриці оборотні. Тут круг дотикається межі: оцінка радіуса точна. Біля межі куля маленька, бо ‖u₀⁻¹‖ велика.",
)
def invertible_slice(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.8, 5.6))
    u0 = np.array([[1.0, 0.4], [0.2, 0.8]])
    s, t = np.meshgrid(np.linspace(-2, 2, 400), np.linspace(-2, 2, 400))
    det = (u0[0, 0] + s) * (u0[1, 1] - s) - (u0[0, 1] + t) * (u0[1, 0] + t)
    im = ax.pcolormesh(s, t, det, cmap="RdBu", shading="auto", rasterized=True, vmin=-2, vmax=2)
    ax.contour(s, t, det, levels=[0], colors=INK, linewidths=2)
    fig.colorbar(im, ax=ax, label="$\\det$")
    # sA + tB = [[s, t], [t, −s]] має власні числа ±√(s² + t²): переріз кулі — круг
    r = 1 / np.linalg.norm(np.linalg.inv(u0), 2)
    ax.add_patch(Circle((0, 0), r * 0.999, fill=False, ec=GOLD, lw=2.5))
    ax.plot(0, 0, "o", color=INK)
    ax.text(0.05, 0.05, "$u_0$", color=INK)
    ax.set(
        aspect="equal",
        xlabel="$s$",
        ylabel="$t$",
        title="$u_0+sA+tB$: $\\det\\neq0$ — відкрита множина",
    )
    return fig


@figure(
    f"{NODE}-inverse-maps",
    node=NODE,
    caption="Теорема 29 і контрприклади зі с. 313. Ліворуч: полярне відображення (ρ, φ) ↦ (ρ cos φ, ρ sin φ). Якобіан ρ ≠ 0, тож воно — локальний C¹-дифеоморфізм: прямокутна сітка переходить у криволінійну без складок. У центрі й праворуч: z ↦ z² на ℂ ∖ {0}. f'(z) = 2z оборотна всюди (локальний гомеоморфізм, відкрите відображення), але верхня (синя) і нижня (червона) половини кільця обидві лягають на все кільце-образ, і протилежні точки z, −z мають один образ (фіолетова). Без ін'єктивності глобальної оберненої немає (умова D).",
)
def inverse_maps(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.8))
    ax = axs[0]
    for rho in np.linspace(0.5, 2, 7):
        phi = np.linspace(0, 1.5, 100)
        ax.plot(rho * np.cos(phi), rho * np.sin(phi), color=BLUE, lw=0.8)
    for phi in np.linspace(0, 1.5, 9):
        rho = np.linspace(0.5, 2, 50)
        ax.plot(rho * np.cos(phi), rho * np.sin(phi), color=RUST, lw=0.8)
    ax.set(
        aspect="equal", title="$(\\rho,\\varphi)\\mapsto(\\rho\\cos\\varphi,\\rho\\sin\\varphi)$"
    )
    _spines(ax)
    for ax, sq in ((axs[1], False), (axs[2], True)):
        for half, col in ((0.0, BLUE), (np.pi, RUST)):
            phi = np.linspace(half, half + np.pi, 80)
            z = np.r_[0.5 * np.exp(1j * phi), 1.2 * np.exp(1j * phi[::-1])]
            w = z**2 if sq else z
            ax.fill(w.real, w.imag, color=col, alpha=0.3, lw=0, hatch="//" if half else None)
        z1 = 0.9 * np.exp(0.6j)
        pts = [(z1**2, PURPLE)] if sq else [(z1, BLUE), (-z1, RUST)]
        for p, col in pts:
            ax.plot(p.real, p.imag, "o", color=col, ms=9)
        ax.set(aspect="equal", xlim=(-1.6, 1.6), ylim=(-1.6, 1.6))
        _spines(ax)
    axs[1].set_title("$z$ і $-z$ у проколотій площині")
    axs[2].set_title("$z^2$: обидві половини — на все кільце")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-deq-gradient",
    node=NODE,
    caption="Застосування в ML: глибокі рівноважні моделі (DEQ). Вихід шару — нерухома точка z* = tanh(Wz* + x), тобто розв'язок f(x, z) = z − tanh(Wz + x) = 0. За теоремою 26 dz*/dx = −(∂f/∂z)⁻¹ ∂f/∂x, без проходу назад крізь ітерації. На графіку — відстань від якобіана J_k, отриманого розгортанням k ітерацій (backprop through the solver), до неявного. Розгортання збігається геометрично (зі швидкістю стиснення) і вимагає зберігати всі k кроків. Неявна формула дає ту саму границю однією лінійною системою, з пам'яттю O(1) за глибиною.",
)
def deq_gradient(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    n = 6
    w = rng.normal(size=(n, n))
    w = 0.7 * w / np.linalg.norm(w, 2)
    x = rng.normal(size=n)
    z = np.zeros(n)
    for _ in range(300):
        z = np.tanh(w @ z + x)
    d = 1 - np.tanh(w @ z + x) ** 2
    dfdz = np.eye(n) - d[:, None] * w
    dfdx = -np.diag(d)
    exact = I.implicit_derivative(dfdx, dfdz)
    errs = []
    ks = np.arange(1, 31)
    for k in ks:
        zk = np.zeros(n)
        jac = np.zeros((n, n))
        for _ in range(k):
            dk = 1 - np.tanh(w @ zk + x) ** 2
            jac = dk[:, None] * (w @ jac + np.eye(n))
            zk = np.tanh(w @ zk + x)
        errs.append(np.linalg.norm(jac - exact))
    ax.semilogy(ks, errs, "o-", color=BLUE, ms=3, label="розгортання $k$ ітерацій")
    ax.set(xlabel="$k$", ylabel="$\\|J_k-dz^*/dx\\|$", title="DEQ: $z^*=\\tanh(Wz^*+x)$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-fold-continuation",
    node=NODE,
    caption="Продовження за параметром і складки. Рівновага системи — розв'язок f(x, λ) = x³ − x − λ = 0. Поки ∂f/∂x = 3x² − 1 ≠ 0, теорема 28 дає гладку гілку x = g(λ). У точках складки x = ±1/√3 (червоні) ∂f/∂x = 0, і x як функцію λ продовжити не можна. Насправді там вертикальна дотична, а λ = h(x) — гладка функція. Тому в методах продовження (pseudo-arclength) параметризують криву довжиною дуги. Звідси гістерезис (стрілки): коли λ виходить за складку, стійка гілка закінчується, і розв'язок стрибає на іншу.",
)
def fold_continuation(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.6))
    x = np.linspace(-1.6, 1.6, 600)
    lam = x**3 - x
    stable = np.abs(x) > 1 / np.sqrt(3)
    ax.plot(
        np.where(stable, lam, np.nan),
        np.where(stable, x, np.nan),
        color=BLUE,
        lw=2.5,
        label="стійкі гілки",
    )
    ax.plot(
        np.where(~stable, lam, np.nan),
        np.where(~stable, x, np.nan),
        color=BLUE,
        lw=1.5,
        ls="--",
        label="нестійка",
    )
    for s in (-1, 1):
        xf = s / np.sqrt(3)
        ax.plot(xf**3 - xf, xf, "o", color=RUST, ms=8)
    lf = 2 / (3 * np.sqrt(3))
    ax.annotate(
        "",
        (lf, 1.12),
        (lf, -1 / np.sqrt(3)),
        arrowprops={"arrowstyle": "-|>", "color": GOLD, "lw": 2},
    )
    ax.annotate(
        "",
        (-lf, -1.12),
        (-lf, 1 / np.sqrt(3)),
        arrowprops={"arrowstyle": "-|>", "color": GOLD, "lw": 2},
    )
    ax.set(
        xlabel="$\\lambda$",
        ylabel="$x$",
        xlim=(-1.2, 1.2),
        title="$x^3-x=\\lambda$: складки при $\\partial f/\\partial x=0$",
    )
    ax.legend(frameon=False, loc="lower right")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-folium",
    node=NODE,
    caption="Задача 1: декартів лист x³ + y³ = 3xy. У (3/2, 3/2) маємо ∂f/∂y = 9/4 ≠ 0, тож за теоремою 28 біля цієї точки крива — графік y = g(x), g' = −1 (дотична, синя) і g'' = −32/3 (парабола другого порядку, червона, за аналогом (III, 8; 48)). Початок координат — подвійна точка: f_x = f_y = 0, гілки з дотичними y = 0 і x = 0 (пунктир).",
)
def folium(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.4, 5.6))
    xx, yy = np.meshgrid(np.linspace(-2.5, 2.5, 600), np.linspace(-2.5, 2.5, 600))
    ax.contour(xx, yy, xx**3 + yy**3 - 3 * xx * yy, levels=[0], colors=INK, linewidths=2)
    x0 = 1.5
    s = np.linspace(-0.9, 0.9, 50)
    ax.plot(x0 + s, x0 - s, color=BLUE, lw=1.5, label="дотична $y'=-1$")
    s2 = s / 2.2
    ax.plot(x0 + s2, x0 - s2 - 16 / 3 * s2**2, color=RUST, lw=1.5, label="$y''=-32/3$")
    ax.plot(x0, x0, "o", color=RUST)
    ax.axhline(0, color=GOLD, ls="--", lw=1)
    ax.axvline(0, color=GOLD, ls="--", lw=1)
    ax.plot(0, 0, "o", color=GOLD)
    ax.set(aspect="equal", xlim=(-2.5, 2.5), ylim=(-2.5, 2.5), xlabel="$x$", ylabel="$y$")
    ax.legend(frameon=False, loc="lower left")
    _spines(ax)
    return fig
