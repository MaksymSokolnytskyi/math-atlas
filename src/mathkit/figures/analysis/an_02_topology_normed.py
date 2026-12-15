"""Гл. II §13 — нормовані й банахові простори: норма оператора, розривна форма, білінійність,
продовження з щільної підмножини, каррування; застосування (BIBO, ліпшицевість мереж, формула
Гельфанда) і задачі (норми матриць, функціонал без максимуму, Вольтерра, чисельне диференціювання,
норма білінійної форми)."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import operators as op
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.13"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
A_ANIM = np.array([[1.2, 0.9], [0.2, 0.8]])
A_PROB = np.array([[1.0, 2.0], [3.0, 4.0]])


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-operator-norm-anim",
    node=NODE,
    kind="webp",
    fps=8,
    caption="Норма оператора (II, 13; 5) як найбільший коефіцієнт розтягу. Ліворуч одиничний вектор x обходить коло ‖x‖ = 1. У центрі його образ Ax пробігає еліпс. Праворуч коефіцієнт ‖Ax‖/‖x‖ як функція кута. Його максимум і є ‖A‖, тобто найбільше сингулярне число A; на ньому вектор x «найбільше розтягується».",
)
def operator_norm_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.2), gridspec_kw={"width_ratios": [1, 1.25, 1.5]})
    th = np.linspace(0, 2 * np.pi, 400)
    circle = np.stack([np.cos(th), np.sin(th)], 1)
    image = circle @ A_ANIM.T
    ratio = np.linalg.norm(image, axis=1)
    nrm = op.matrix_norm(A_ANIM, 2)
    axs[0].plot(*circle.T, color=BLUE, lw=1.5)
    axs[0].set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), aspect="equal", title="$\\|x\\|_2 = 1$")
    axs[1].plot(*image.T, color=RUST, lw=1.5)
    axs[1].add_patch(plt.Circle((0, 0), nrm, fc="none", ec=FAINT, ls=":"))
    axs[1].set(xlim=(-2.0, 2.0), ylim=(-1.6, 1.6), aspect="equal", title="образ $Ax$")
    axs[2].plot(th, ratio, color=INK, lw=1.5)
    axs[2].axhline(nrm, color=RUST, ls="--", lw=1)
    axs[2].text(0.1, nrm + 0.05, f"$\\|A\\| = {nrm:.3f}$", color=RUST)
    axs[2].set(xlabel="кут $\\theta$", ylabel="$\\|Ax\\|/\\|x\\|$", ylim=(0, nrm + 0.4))
    for ax in axs:
        _spines(ax)
    vx = axs[0].plot([], [], color=BLUE, lw=2.5)[0]
    vax = axs[1].plot([], [], color=RUST, lw=2.5)[0]
    dot = axs[2].plot([], [], "o", color=RUST, ms=7)[0]
    frames = np.linspace(0, 2 * np.pi, 49)[:-1]

    def update(t):
        x = np.array([math.cos(t), math.sin(t)])
        ax_ = A_ANIM @ x
        vx.set_data([0, x[0]], [0, x[1]])
        vax.set_data([0, ax_[0]], [0, ax_[1]])
        dot.set_data([t], [np.linalg.norm(ax_)])
        return vx, vax, dot

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-unit-ball-images",
    node=NODE,
    caption="Задача 1: образи одиничних куль ℓ¹, ℓ², ℓ^∞ під дією A = ((1, 2), (3, 4)). Норма оператора — радіус найменшої кулі тієї ж норми, що містить образ. Для ℓ¹ і ℓ^∞ образ — многокутник, і найдальша точка лежить в образі вершини кулі: звідси формули «максимальна сума модулів у стовпці / рядку». Для ℓ² образ — еліпс, і норма дорівнює його великій півосі σ_max.",
)
def unit_ball_images(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.8))
    for ax, (p, name) in zip(axs, [(1, "1"), (2, "2"), (np.inf, "\\infty")], strict=True):
        s = op.unit_sphere_2d(p, 2001)
        img = s @ A_PROB.T
        r = op.matrix_norm(A_PROB, p)
        big = op.unit_sphere_2d(p, 2001) * r
        ax.fill(*s.T, color=BLUE, alpha=0.25, lw=0)
        ax.plot(*s.T, color=BLUE, lw=1.2, label="$\\|x\\|_{" + name + "} \\leq 1$")
        ax.fill(*img.T, color=RUST, alpha=0.15, lw=0)
        ax.plot(*img.T, color=RUST, lw=1.5, label="образ $A(B)$")
        ax.plot(*big.T, color=INK, ls="--", lw=1,
                label=f"$\\|y\\|_{{{name}}} = \\|A\\| = {r:.3g}$")  # fmt: skip
        k = np.argmax(op.lp(img, p))
        ax.plot(*img[k], "o", color=RUST, ms=7)
        ax.plot([0, s[k, 0]], [0, s[k, 1]], color=BLUE, lw=2)
        ax.set(aspect="equal", xlim=(-8, 8), ylim=(-8, 8), title=f"$\\ell^{{{name}}}$")
        ax.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.08))
        _spines(ax)
    return fig


@figure(
    f"{NODE}-discontinuous",
    node=NODE,
    caption="Розривна лінійна форма u(P) = P(3) на просторі многочленів з нормою max на [0, 1], (II, 13; 1–2). Ліворуч: многочлени P_n(x) = (x/2)^n на [0, 1] прямують до нуля в нормі, ‖P_n‖ = 2^{−n}. Праворуч: їхні значення в точці 3 ростуть як (3/2)^n. Відношення |u(P_n)|/‖P_n‖ = 3^n необмежене, тож жодної сталої k в (II, 13; 3) немає.",
)
def discontinuous(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    x = np.linspace(0, 3.2, 400)
    ax = axs[0]
    for i, n in enumerate([1, 2, 4, 8]):
        c = PALETTE[i]
        ax.plot(x, np.polyval(op.schwartz_polys(n), x), color=c, label=f"$P_{{{n}}}$")
    ax.axvspan(0, 1, color=BLUE, alpha=0.06)
    ax.axvline(3, color=FAINT, ls=":")
    ax.text(0.05, 3.6, "тут рахується норма", fontsize=9, color=BLUE)
    ax.set(ylim=(-0.2, 4.2), xlabel="$x$", title="$P_n(x) = (x/2)^n$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    n = np.arange(1, 31)
    ax.semilogy(n, 2.0**-n, "o-", color=BLUE, ms=3, label="$\\|P_n\\| = 2^{-n}$")
    ax.semilogy(n, 1.5**n, "o-", color=RUST, ms=3, label="$u(P_n) = P_n(3) = (3/2)^n$")
    ax.semilogy(n, 3.0**n, ":", color=INK, label="$|u(P_n)|/\\|P_n\\| = 3^n$")
    ax.set(xlabel="$n$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-bilinear",
    node=NODE,
    caption="Теорема 52: неперервне білінійне відображення не є рівномірно неперервним (якщо воно не нуль). Ліворуч лінії рівня u(x, y) = xy: далеко від початку вони густішають, тож малий зсув змінює значення на сталу. Пари X_n = (n, n) і Y_n = (n + 1/n, n + 1/n) зближуються як 1/n. Праворуч: при цьому |u(X_n) − u(Y_n)| = 2 + 1/n² не прямує до нуля.",
)
def bilinear(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    ax = axs[0]
    g = np.linspace(-6, 6, 400)
    xx, yy = np.meshgrid(g, g)
    ax.contour(xx, yy, xx * yy, levels=np.arange(-36, 37, 2), colors=[FAINT], linewidths=0.6)
    for n, c in zip([1, 2, 4], [BLUE, GREEN, RUST], strict=True):
        s = n + 1 / n
        ax.plot([n, s], [n, s], "o-", color=c, ms=5, label=f"$n = {n}$")
    ax.set(aspect="equal", xlim=(-6, 6), ylim=(-6, 6), xlabel="$x$", ylabel="$y$",
           title="рівні $xy = 2k$")  # fmt: skip
    ax.legend(frameon=False, loc="lower right")
    _spines(ax)
    ax = axs[1]
    n = np.arange(1, 41)
    gaps = np.array([op.product_gap(int(k)) for k in n])
    ax.semilogy(n, gaps[:, 0], "o-", color=BLUE, ms=3, label="$\\|X_n - Y_n\\|_\\infty = 1/n$")
    ax.semilogy(n, gaps[:, 1], "o-", color=RUST, ms=3, label="$|u(X_n) - u(Y_n)|$")
    ax.axhline(2, color=RUST, ls=":", lw=1)
    ax.set(xlabel="$n$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-extension",
    node=NODE,
    caption="Теорема 49 на прикладі інтеграла. Лінійна форма «інтеграл» спершу означена на щільному підпросторі ступінчастих функцій і має норму 1 відносно sup-норми на [0, 1]. Вона єдиним чином продовжується на його замикання, яке містить усі неперервні функції. Ліворуч: ступінчасті s_n рівномірно наближають f(x) = e^x sin 3x. Праворуч: |∫s_n − ∫f| ≤ ‖s_n − f‖ → 0, як і обіцяє рівність норм.",
)
def extension(rng: np.random.Generator) -> plt.Figure:
    def f(x):
        return np.exp(x) * np.sin(3 * x)

    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    x = np.linspace(0, 1, 2001)
    exact = (np.exp(1) * (np.sin(3) - 3 * np.cos(3)) + 3) / 10
    ax = axs[0]
    ax.plot(x, f(x), color=INK, lw=2, label="$f$")
    for n, c in zip([4, 16], [BLUE, RUST], strict=True):
        k = np.minimum((x * n).astype(int), n - 1)
        mids = (np.arange(n) + 0.5) / n
        ax.plot(x, f(mids)[k], color=c, lw=1.2, label=f"$s_{{{n}}}$")
    ax.set(xlabel="$x$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    ns = np.unique(np.geomspace(2, 2000, 30).astype(int))
    errs, sups = [], []
    for n in ns:
        k = np.minimum((x * n).astype(int), n - 1)
        mids = (np.arange(n) + 0.5) / n
        errs.append(abs(f(mids).mean() - exact))
        sups.append(np.abs(f(mids)[k] - f(x)).max())
    ax.loglog(ns, sups, "o-", color=BLUE, ms=3, label="$\\|s_n - f\\|_\\infty$")
    ax.loglog(ns, errs, "o-", color=RUST, ms=3, label="$|\\int s_n - \\int f|$")
    ax.set(xlabel="$n$ (кількість сходинок)")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-currying",
    node=NODE,
    caption="Теорема 54₂ у скінченній розмірності: трилінійна форма на ℝ²×ℝ³×ℝ⁴ — це тензор 2×3×4. Каррування (II, 13; 43) — це розгортка тензора в матрицю: L₃(E₁, E₂, E₃; ℝ) ≅ L(E₁; L₂(E₂, E₃; ℝ)) дає матрицю 2×12, а інші групування — 3×8 і 4×6. Ті самі 24 числа просто по-різному розкладені. На цьому стоять розгортки тензорів у чисельних методах (HOSVD, Tucker) і reshape у глибокому навчанні.",
)
def currying(rng: np.random.Generator) -> plt.Figure:
    t = rng.standard_normal((2, 3, 4))
    fig, axs = plt.subplots(1, 4, figsize=(15, 3.6), gridspec_kw={"width_ratios": [1.1, 3, 2, 1.5]})
    ax = axs[0]
    gap = np.full((1, 4), np.nan)
    ax.imshow(np.vstack([t[0], gap, t[1]]), cmap="RdBu", vmin=-2.5, vmax=2.5)
    ax.set(title="зрізи $T[1], T[2]$ ($3\\times4$)")
    ax.axis("off")
    for ax, mode in zip(axs[1:], [0, 1, 2], strict=True):
        m = op.unfold(t, mode)
        ax.imshow(m, cmap="RdBu", vmin=-2.5, vmax=2.5)
        ax.set(title=f"розгортка по $E_{mode + 1}$: ${m.shape[0]}\\times{m.shape[1]}$")
        ax.set_xticks([])
        ax.set_yticks([])
    return fig


@figure(
    f"{NODE}-bibo",
    node=NODE,
    caption="Сигнали: норма згортки x ↦ h * x на ℓ^∞ дорівнює ‖h‖₁ (BIBO-стійкість лінійного фільтра). Ліворуч імпульсна характеристика h. Праворуч вихід (h * x)[n] для всіх 16 входів зі значеннями ±1 на потрібних чотирьох відліках. Максимум ‖h‖₁ = 1,1 дає лише «підлаштований» вхід x[n − k] = sign h[k] (і протилежний до нього), тобто sup у (II, 13; 5) досягається на конкретному сигналі.",
)
def bibo(rng: np.random.Generator) -> plt.Figure:
    h = np.array([0.5, -0.3, 0.2, -0.1])
    fig, axs = plt.subplots(1, 2, figsize=(12, 3.8), gridspec_kw={"width_ratios": [1, 2]})
    ax = axs[0]
    ax.stem(np.arange(len(h)), h, linefmt=BLUE, markerfmt="o", basefmt=" ")
    ax.set(xlabel="$k$", title="$h[k]$, $\\|h\\|_1 = 1.1$")
    _spines(ax)
    ax = axs[1]
    signs = np.array(list(itertools.product((-1.0, 1.0), repeat=len(h))))
    vals = np.abs(signs @ h)
    order = np.argsort(vals)
    best = op.conv_worst_input(h, len(h))[::-1]
    cols = [
        RUST if np.array_equal(s, best) or np.array_equal(s, -best) else BLUE for s in signs[order]
    ]
    ax.bar(range(len(vals)), vals[order], color=cols)
    ax.axhline(op.conv_inf_norm(h), color=INK, ls="--", lw=1)
    ax.text(0, 1.13, "$\\|h\\|_1 = 1.1$", fontsize=9)
    ax.set(xlabel="16 входів $x$ з $|x[n-k]| = 1$ (за зростанням виходу)",
           ylabel="$|(h * x)[n]|$", ylim=(0, 1.3), xticks=[])  # fmt: skip
    _spines(ax)
    return fig


@figure(
    f"{NODE}-lipschitz-nets",
    node=NODE,
    caption="ML: стала Ліпшиця нейромережі x ↦ W_L tanh(… tanh(W₁x)). Нерівність ‖v∘u‖ ≤ ‖v‖‖u‖ (II, 13; 7) дає оцінку ∏‖W_i‖₂. На цьому стоять спектральна нормалізація ваг (GAN) і сертифікати стійкості до атак. Оцінка завищена, і розрив росте з глибиною експоненційно: справжній максимум ‖J(x)‖₂ (оцінений знизу вибіркою) майже не змінюється. Мережі ширини 16 з випадковими вагами, медіана за 10 зразками.",
)
def lipschitz_nets(rng: np.random.Generator) -> plt.Figure:
    depths = [1, 2, 3, 4, 6, 8, 10]
    bounds, ests = [], []
    for d in depths:
        b, e = [], []
        for _ in range(10):
            ws = op.random_net([16] * (d + 1), rng)
            b.append(op.lipschitz_bound(ws))
            e.append(op.lipschitz_estimate(ws, rng, 60))
        bounds.append(np.median(b))
        ests.append(np.median(e))
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.semilogy(depths, bounds, "o-", color=RUST, label="$\\prod_i \\|W_i\\|_2$ (оцінка)")
    ax.semilogy(depths, ests, "o-", color=BLUE, label="$\\max_x \\|J(x)\\|_2$ (вибірка)")
    ax.set(xlabel="глибина $L$", ylabel="стала Ліпшиця")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-gelfand",
    node=NODE,
    caption="Банахова алгебра L(ℝ²): для A = ((0.9, 10), (0, 0.9)) норма ‖A‖ ≈ 10, хоча обидва власні числа дорівнюють 0.9. Ліворуч: ‖Aⁿ‖ спершу росте до ≈ 39 («перехідне зростання» ненормальних матриць), а потім спадає. Праворуч: ‖Aⁿ‖^{1/n} прямує до спектрального радіуса ρ(A) = 0.9 (формула Гельфанда), але повільно, як n^{1/n}. Тому в §02.12 стиском буває лише деяка ітерація A^p, а не сама A.",
)
def gelfand(rng: np.random.Generator) -> plt.Figure:
    a = np.array([[0.9, 10.0], [0.0, 0.9]])
    n = np.arange(1, 201)
    g = op.gelfand_sequence(a, len(n))
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    ax.semilogy(n, g**n, color=BLUE)
    ax.axhline(1, color=FAINT, ls=":")
    ax.set(xlabel="$n$", title="$\\|A^n\\|_2$")
    _spines(ax)
    ax = axs[1]
    ax.plot(n, g, color=RUST)
    ax.axhline(0.9, color=INK, ls="--", lw=1)
    ax.text(120, 0.75, "$\\rho(A) = 0.9$")
    ax.axhline(1, color=FAINT, ls=":")
    ax.set(xlabel="$n$", title="$\\|A^n\\|_2^{1/n}$", ylim=(0, 3))
    _spines(ax)
    return fig


@figure(
    f"{NODE}-step-functional",
    node=NODE,
    caption="Задача 2: функціонал φ(f) = ∫₀^{1/2} f − ∫_{1/2}^1 f на C[0, 1] має норму 1, але максимуму на одиничній кулі не досягає. «Ідеальна» функція sign(1/2 − t) розривна. Неперервні f_n з ‖f_n‖ = 1 дають φ(f_n) = 1 − 1/n → 1. Тому sup у (II, 13; 5) — саме sup, а не max.",
)
def step_functional(rng: np.random.Generator) -> plt.Figure:
    t = np.linspace(0, 1, 1001)
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.plot(t, np.sign(0.5 - t), color=FAINT, ls="--", lw=1.5, label="$\\mathrm{sign}(1/2 - t)$")
    for n, c in zip([2, 4, 10, 40], PALETTE, strict=False):
        v = op.step_functional(op.step_maximizer(n))
        ax.plot(t, op.step_maximizer(n)(t), color=c, label=f"$f_{{{n}}}$: $\\varphi = {v:.3f}$")
    ax.set(xlabel="$t$", ylim=(-1.2, 1.2))
    ax.legend(frameon=False, fontsize=9, loc="lower left")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-volterra",
    node=NODE,
    caption="Задача 3, оператор Вольтерри V f(t) = ∫₀ᵗ f. Ліворуч: Vⁿ1 = tⁿ/n!, і ‖Vⁿ‖ = 1/n!, хоча ‖V‖ = 1. Праворуч: образ V не замкнений. Функції f_n = clip(n(t − 1/2), −1, 1) неперервні, а V f_n рівномірно прямують до |t − 1/2| − 1/2. Ця границя не диференційовна в 1/2, тож вона не є образом жодної неперервної функції.",
)
def volterra(rng: np.random.Generator) -> plt.Figure:
    t = np.linspace(0, 1, 2001)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    v = np.ones_like(t)
    for n in range(1, 6):
        v = op.volterra(v, t)
        ax.plot(t, v, color=PALETTE[n - 1], label=f"$V^{{{n}}}1$, max $= 1/{math.factorial(n)}$")
    ax.set(xlabel="$t$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[1]
    for n, c in zip([2, 5, 30], [BLUE, GREEN, RUST], strict=True):
        fn = op.kink_preimages(n)(t)
        ax.plot(t, fn, color=c, lw=0.8, alpha=0.5)
        ax.plot(t, op.volterra(fn, t), color=c, lw=1.6, label=f"$Vf_{{{n}}}$")
    ax.plot(t, op.kink_limit(t), color=INK, ls="--", lw=1.5, label="$|t - 1/2| - 1/2$")
    ax.set(xlabel="$t$", ylim=(-1.1, 1.1))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-numerical-diff",
    node=NODE,
    caption="Задача 4: d/dx необмежений у sup-нормі, тому чисельне диференціювання нестійке. Ліворуч: шум δ sin(ωt) непомітний на графіку f, але додає до похідної δω. Праворуч: похибка правої різниці для sin в точці 1 з шумом δ = 10⁻⁸. Похибка відсічення Mh/2 спадає з h, підсилений шум 2δ/h росте, і оптимум h* = 2√(δ/M) ≈ 2·10⁻⁴ дає похибку ≈ 2√(Mδ).",
)
def numerical_diff(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    t = np.linspace(0, 2 * np.pi, 4000)
    d, w = 0.02, 60
    ax.plot(t, np.sin(t) + d * np.sin(w * t), color=BLUE, lw=1, label="$f + \\delta\\sin\\omega t$")
    ax.plot(t, np.cos(t) + d * w * np.cos(w * t), color=RUST, lw=0.6,
            label="її похідна ($\\delta\\omega = 1.2$)")  # fmt: skip
    ax.plot(t, np.cos(t), color=INK, ls="--", lw=1.2, label="$f' = \\cos$")
    ax.set(xlabel="$t$")
    ax.legend(frameon=False, fontsize=9, loc="lower left")
    _spines(ax)
    ax = axs[1]
    h = np.geomspace(1e-9, 1e-1, 300)
    delta, m2 = 1e-8, 1.0
    ax.loglog(h, op.fd_error(np.sin, np.cos, 1.0, h, delta), color=RUST, lw=1.6,
              label="найгірший шум")  # fmt: skip
    rand = op.fd_error(np.sin, np.cos, 1.0, h, delta, adversarial=False, rng=rng)
    ax.loglog(h, rand, color=BLUE, lw=0.6, alpha=0.6, label="випадковий шум")
    ax.loglog(h, m2 * h / 2, ":", color=INK, label="$Mh/2$")
    ax.loglog(h, 2 * delta / h, "--", color=INK, lw=0.8, label="$2\\delta/h$")
    hs, es = op.fd_optimal(m2, delta)
    ax.plot([hs], [es], "o", color=GOLD, ms=8, label=f"$h^* = {hs:.0e}$")
    ax.set(xlabel="крок $h$", ylabel="похибка", ylim=(1e-7, 10))
    ax.legend(frameon=False, fontsize=8)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-bilinear-norm",
    node=NODE,
    caption="Задача 5: норма білінійної форми u(x, y) = xᵀBy на ℓ^∞ × ℓ^∞ для B = ((1, 1, 1), (1, −1, 1), (1, 1, −1)). Максимум досягається у вершинах кубів, а для фіксованого x найкраще y = sign(Bᵀx), тож ‖u‖ = max ‖Bᵀx‖₁ по x ∈ {±1}³. Стовпчики — ці значення для 8 вершин; максимум 5. Сірим показано гістограму |xᵀBy| для випадкових точок кубів, а пунктиром — грубу оцінку 3‖B‖₂ = 6.",
)
def bilinear_norm(rng: np.random.Generator) -> plt.Figure:
    b = np.array([[1.0, 1.0, 1.0], [1.0, -1.0, 1.0], [1.0, 1.0, -1.0]])
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    ax = axs[0]
    xs = list(itertools.product((-1, 1), repeat=3))
    vals = [np.abs(np.asarray(x) @ b).sum() for x in xs]
    labels = ["".join("+" if v > 0 else "−" for v in x) for x in xs]
    ax.bar(labels, vals, color=[RUST if v == max(vals) else BLUE for v in vals])
    ax.axhline(6, color=INK, ls="--", lw=1)
    ax.text(0, 6.1, "$3\\|B\\|_2 = 6$", fontsize=9)
    ax.set(ylabel="$\\|B^{\\top}x\\|_1$", xlabel="вершина $x$", ylim=(0, 7))
    _spines(ax)
    ax = axs[1]
    x = rng.uniform(-1, 1, (40000, 3))
    y = rng.uniform(-1, 1, (40000, 3))
    ax.hist(np.abs(np.einsum("si,ij,sj->s", x, b, y)), bins=60, color=FAINT)
    ax.axvline(5, color=RUST, lw=2, label="$\\|u\\| = 5$")
    ax.set(xlabel="$|x^{\\top}By|$, випадкові $x, y$ з кубів", yticks=[])
    ax.legend(frameon=False)
    _spines(ax)
    return fig
