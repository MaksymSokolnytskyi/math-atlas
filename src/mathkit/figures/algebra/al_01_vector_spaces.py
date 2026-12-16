"""Гл. 1 §6 Вінберга — векторні простори: базис і координати (рис. 5), зміна базису, підпростори
й не-підпростори, функції як вектори, 𝔽₂³; застосування — обумовленість базисів і стиснення в DCT."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy.fft import dct, idct

from mathkit.core import linear as L
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.01.06"


def _arrow(ax, v, start=(0, 0), color=INK, lw=1.8, label=None, off=(0.08, 0.08), **kw):
    ax.annotate("", xy=(start[0] + v[0], start[1] + v[1]), xytext=start,
                arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw, **kw})  # fmt: skip
    if label:
        ax.text(start[0] + v[0] + off[0], start[1] + v[1] + off[1], label, color=color)


def _lattice(ax, e1, e2, n=6, color=FAINT):
    e1, e2 = np.asarray(e1, float), np.asarray(e2, float)
    for k in range(-n, n + 1):
        p0, p1 = k * e1 - n * e2, k * e1 + n * e2
        ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=0.6)
        p0, p1 = k * e2 - n * e1, k * e2 + n * e1
        ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=0.6)


@figure(
    f"{NODE}-basis",
    node=NODE,
    caption="Базис і координати (рис. 5 Вінберга). Ліворуч: a = λ₁e₁ + λ₂e₂ — розклад за правилом паралелограма; два неколінеарні вектори площини — базис. Праворуч: той самий вектор a = (5, 1) у двох базисах. У стандартному (сірі лінії) координати (5, 1). У базисі e₁′ = (1, 1), e₂′ = (1, −1) (кольорова сітка) — (3, 2). Вектор не змінився, змінилася лише «сітка», якою ми його міряємо.",
)
def basis(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.8))
    ax = axs[0]
    e1, e2 = np.array([1.6, 0.0]), np.array([-0.5, 1.0])
    l1, l2 = 1.6, 1.4
    a = l1 * e1 + l2 * e2
    _arrow(ax, e1, color=BLUE, label="$e_1$", off=(-0.1, -0.3))
    _arrow(ax, e2, color=BLUE, label="$e_2$", off=(-0.35, 0))
    _arrow(ax, l1 * e1, color=BLUE, lw=0.8, ls="--")
    _arrow(ax, l2 * e2, color=BLUE, lw=0.8, ls="--")
    ax.plot([l1 * e1[0], a[0]], [l1 * e1[1], a[1]], ":", color=FAINT)
    ax.plot([l2 * e2[0], a[0]], [l2 * e2[1], a[1]], ":", color=FAINT)
    _arrow(ax, a, color=RUST, label="$a = \\lambda_1 e_1 + \\lambda_2 e_2$")
    ax.text(l1 * e1[0] - 0.2, -0.3, "$\\lambda_1 e_1$", color=BLUE)
    ax.text(l2 * e2[0] - 0.6, l2 * e2[1], "$\\lambda_2 e_2$", color=BLUE)
    ax.set(aspect="equal", xlim=(-1.4, 3.6), ylim=(-0.6, 2.2))
    ax.axis("off")
    ax = axs[1]
    _lattice(ax, (1, 0), (0, 1), n=7)
    f1, f2 = np.array([1.0, 1.0]), np.array([1.0, -1.0])
    _lattice(ax, f1, f2, n=5, color="#c9b6dd")
    a = np.array([5.0, 1.0])
    c = L.coordinates(np.c_[f1, f2], a)
    _arrow(ax, f1, color=PURPLE, label="$e_1'$")
    _arrow(ax, f2, color=PURPLE, label="$e_2'$", off=(0.1, -0.3))
    _arrow(ax, c[0] * f1, color=PURPLE, lw=0.9, ls="--")
    _arrow(ax, c[1] * f2, start=tuple(c[0] * f1), color=PURPLE, lw=0.9, ls="--")
    _arrow(
        ax, a, color=RUST, label=f"$a = (5, 1) = {c[0]:.0f}e_1' + {c[1]:.0f}e_2'$", off=(-2.5, 0.3)
    )
    ax.set(aspect="equal", xlim=(-1, 6.5), ylim=(-2.5, 4))
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-change-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Зміна базису. Вектор a (рудий) стоїть на місці, а базис (e₁, e₂) неперервно деформується; сітка — цілочислові комбінації базисних векторів. Координати λ₁, λ₂ — однозначні, поки e₁, e₂ неколінеарні, і змінюються разом із базисом. Коли базис наближається до виродженого (вектори майже колінеарні), координати «розлітаються» — це погана обумовленість.",
)
def change_anim(rng: np.random.Generator) -> FuncAnimation:
    a = np.array([2.0, 1.5])
    fig, ax = plt.subplots(figsize=(6, 5.4))
    frames = np.r_[np.linspace(0, 1, 30), np.linspace(1, 0, 30)]

    def basis_at(s):
        th = 1.4 - 1.1 * s  # від «доброго» базису до майже колінеарного
        return np.array([1.0, 0.15 * s]), np.array([np.cos(th), np.sin(th)]) * (1 - 0.3 * s)

    def update(s):
        ax.clear()
        e1, e2 = basis_at(s)
        _lattice(ax, e1, e2, n=12, color="#d9d4ea")
        _arrow(ax, e1, color=BLUE, label="$e_1$", off=(0.05, -0.3))
        _arrow(ax, e2, color=BLUE, label="$e_2$")
        lam = L.coordinates(np.c_[e1, e2], a)
        _arrow(ax, lam[0] * e1, color=BLUE, lw=0.8, ls="--")
        _arrow(ax, lam[1] * e2, start=tuple(lam[0] * e1), color=BLUE, lw=0.8, ls="--")
        _arrow(ax, a, color=RUST, label="$a$")
        ax.text(
            -1.8, 2.7, f"$\\lambda_1 = {lam[0]:+.2f}$\n$\\lambda_2 = {lam[1]:+.2f}$", fontsize=11
        )
        ax.set(aspect="equal", xlim=(-2, 3.5), ylim=(-1.2, 3.2))
        ax.axis("off")

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-subspaces",
    node=NODE,
    caption="Що є підпростором площини, а що ні. 1) Пряма через нуль — підпростір: сума й кратні її векторів лишаються на ній. 2) Паралельна пряма, що не проходить через нуль, — ні: a + b виходить за неї (і 0 = 0·a їй не належить). 3) Об'єднання двох осей — ні: замкнене щодо множення на числа, але e₁ + e₂ йому не належить. 4) Перший квадрант — ні: замкнений щодо додавання, але (−1)a з нього виходить. Обидві умови означення 2 потрібні.",
)
def subspaces(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(14, 3.8))
    t = np.linspace(-3, 3, 2)
    titles = ["пряма через 0 — так", "зсунута пряма — ні", "дві осі — ні", "квадрант — ні"]
    for ax, title in zip(axs, titles, strict=True):
        ax.axhline(0, color=FAINT, lw=0.6)
        ax.axvline(0, color=FAINT, lw=0.6)
        ax.set(aspect="equal", xlim=(-2.6, 2.6), ylim=(-2.6, 2.6), xticks=[], yticks=[])
        ax.set_title(title, fontsize=10)
    ax = axs[0]
    ax.plot(t, t / 2, color=BLUE, lw=2.5)
    a, b = np.array([1.0, 0.5]), np.array([-1.6, -0.8])
    _arrow(ax, a, color=GREEN, label="$a$")
    _arrow(ax, b, color=GREEN, label="$b$", off=(-0.2, -0.35))
    _arrow(ax, a + b, color=RUST, label="$a+b$", off=(-0.6, 0.2))
    ax = axs[1]
    ax.plot(t, t / 2 + 1, color=BLUE, lw=2.5)
    a, b = np.array([0.0, 1.0]), np.array([1.0, 1.5])
    _arrow(ax, a, color=GREEN, label="$a$", off=(-0.35, 0.05))
    _arrow(ax, b, color=GREEN, label="$b$")
    _arrow(ax, a + b, color=RUST, label="$a+b$")
    ax = axs[2]
    ax.plot(t, 0 * t, color=BLUE, lw=2.5)
    ax.plot(0 * t, t, color=BLUE, lw=2.5)
    _arrow(ax, (1.2, 0), color=GREEN, label="$e_1$", off=(0, -0.4))
    _arrow(ax, (0, 1.2), color=GREEN, label="$e_2$", off=(-0.45, 0))
    _arrow(ax, (1.2, 1.2), color=RUST, label="$e_1+e_2$")
    ax = axs[3]
    ax.fill_between([0, 2.6], 0, 2.6, color=BLUE, alpha=0.3, lw=0)
    a = np.array([1.2, 0.8])
    _arrow(ax, a, color=GREEN, label="$a$")
    _arrow(ax, -a, color=RUST, label="$(-1)a$", off=(-0.3, -0.45))
    return fig


@figure(
    f"{NODE}-functions",
    node=NODE,
    caption="Приклад 2: функції — вектори. Ліворуч: f(x) = sin 2πx, g(x) = x, сума f + g і 2f у F([0, 1], ℝ). Операції виконуються «поточково», як над стовпчиками нескінченної довжини. Праворуч: якщо X = {x₁, …, x₆} скінченна, функція — це просто рядок її значень, і F(X, ℝ) = ℝ⁶ (приклад 1). Числова схема, що зберігає функцію значеннями на сітці, працює саме з цим вкладенням.",
)
def functions(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4))
    x = np.linspace(0, 1, 300)
    ax = axs[0]
    f, g = np.sin(2 * np.pi * x), x
    for y, c, lab in [(f, BLUE, "$f$"), (g, GREEN, "$g$"), (f + g, RUST, "$f+g$"),
                      (2 * f, PURPLE, "$2f$")]:  # fmt: skip
        ax.plot(x, y, color=c, label=lab)
    ax.legend(frameon=False, ncol=4, loc="lower left")
    ax.axhline(0, color=FAINT, lw=0.6)
    ax.spines[["top", "right"]].set_visible(False)
    ax = axs[1]
    xs = np.linspace(0, 1, 6)
    w = 0.035
    ax.bar(xs - w, np.sin(2 * np.pi * xs), width=w, color=BLUE, label="$f$")
    ax.bar(xs, xs, width=w, color=GREEN, label="$g$")
    ax.bar(xs + w, np.sin(2 * np.pi * xs) + xs, width=w, color=RUST, label="$f+g$")
    ax.axhline(0, color=FAINT, lw=0.6)
    ax.set(xticks=xs, xticklabels=[f"$x_{k + 1}$" for k in range(6)])
    ax.legend(frameon=False, ncol=3, loc="lower left")
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-f2-cube",
    node=NODE,
    caption="Векторний простір над скінченним полем: 𝔽₂³ — вісім вершин куба, додавання покоординатне за модулем 2. Підпростір {x : x₁ + x₂ + x₃ = 0} (руді вершини) — чотири вектори парної ваги, «код перевірки парності». Пряма {0, (1,1,1)} (синя) — найпростіший код повторення. Усього підпросторів 16: нульовий, 7 прямих, 7 площин і весь простір.",
)
def f2_cube(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(5.6, 5.2))
    ax = fig.add_subplot(projection="3d")
    vs = np.array(list(itertools.product(range(2), repeat=3)))
    for a, b in itertools.combinations(vs, 2):
        if np.abs(a - b).sum() == 1:
            ax.plot(*zip(a, b, strict=True), color=FAINT, lw=1)
    even = vs[vs.sum(1) % 2 == 0]
    ax.scatter(*vs.T, color="white", edgecolor=INK, s=60, depthshade=False)
    ax.scatter(*even.T, color=RUST, s=80, depthshade=False)
    ax.plot([0, 1], [0, 1], [0, 1], color=BLUE, lw=2)
    for v in vs:
        ax.text(*(v + 0.06), "".join(map(str, v)), fontsize=9)
    ax.set_axis_off()
    ax.view_init(elev=20, azim=-55)
    return fig


@figure(
    f"{NODE}-conditioning",
    node=NODE,
    caption="Scientific ML / чисельні методи: вибір базису важить. Многочлени степеня ≤ d — один векторний простір, але координати в ньому можна брати за різними базисами. Ліворуч: мономи 1, x, …, x⁸ на [−1, 1] майже колінеарні (злипаються біля ±1), а многочлени Чебишова T₀, …, T₈ — «рівномірні». Праворуч: число обумовленості матриці значень базису (Вандермонда) — у мономах росте експоненційно, у Чебишова лишається O(1). Тому спектральні методи, chebfun і поліноміальні шари PINN використовують ортогональні базиси.",
)
def conditioning(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.9))
    x = np.linspace(-1, 1, 400)
    for ax, kind, title in [(axs[0], "monomial", "$1, x, \\dots, x^8$"),
                            (axs[1], "chebyshev", "$T_0, \\dots, T_8$")]:  # fmt: skip
        v = L.vandermonde(x, 8, kind)
        for k in range(9):
            ax.plot(x, v[:, k], color=plt.cm.viridis(k / 9), lw=1.2)
        ax.set(title=title, ylim=(-1.1, 1.1))
        ax.spines[["top", "right"]].set_visible(False)
    ax = axs[2]
    ds = np.arange(1, 25)
    for kind, c, lab in [("monomial", RUST, "мономи"), ("legendre", GREEN, "Лежандр"),
                         ("chebyshev", BLUE, "Чебишов")]:  # fmt: skip
        ax.semilogy(ds, [L.basis_condition(int(d), kind) for d in ds], "o-", ms=3, color=c,
                    label=lab)  # fmt: skip
    ax.set(xlabel="степінь $d$", ylabel="$\\mathrm{cond}(V)$")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-dct",
    node=NODE,
    caption="Сигнали: той самий вектор у різних базисах. Сигнал з 128 відліків — вектор ℝ¹²⁸. У стандартному базисі (значення в точках) усі 128 координат «важливі». У базисі косинусів (DCT) майже вся енергія — у перших кількох координатах. Праворуч: залишивши лише 12 найбільших DCT-координат (з 128), відновлюємо сигнал з відносною похибкою близько 5 %, і це переважно відкинутий шум. На цьому тримаються JPEG, MP3 і стиснення ваг нейромереж у частотних базисах.",
)
def dct_fig(rng: np.random.Generator) -> plt.Figure:
    t = np.linspace(0, 1, 128)
    sig = np.exp(-3 * t) * np.cos(6 * np.pi * t) + 0.5 * t**2 + 0.02 * rng.normal(size=t.size)
    c = dct(sig, norm="ortho")
    keep = np.argsort(np.abs(c))[::-1][:12]
    c12 = np.zeros_like(c)
    c12[keep] = c[keep]
    rec = idct(c12, norm="ortho")
    err = np.linalg.norm(rec - sig) / np.linalg.norm(sig)
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.6))
    axs[0].stem(np.arange(128), sig, markerfmt=" ", basefmt=" ", linefmt=BLUE)
    axs[0].set(title="координати в стандартному базисі", xlabel="$k$")
    axs[1].stem(np.arange(128), c, markerfmt=" ", basefmt=" ", linefmt=RUST)
    axs[1].set(title="координати в базисі DCT", xlabel="$k$")
    axs[2].plot(t, sig, color=FAINT, lw=2.5, label="сигнал")
    axs[2].plot(t, rec, color=RUST, lw=1.2, label=f"12 з 128 DCT, похибка {100 * err:.1f}%")
    axs[2].legend(frameon=False, fontsize=9)
    for ax in axs:
        ax.spines[["top", "right"]].set_visible(False)
    return fig
