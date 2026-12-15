"""Гл. 1 §4 Вінберга — поле комплексних чисел: площина й операції, множення як поворот і розтяг,
корені n-го степеня, спряження, корені з одиниці й ДПФ; застосування (RoPE, метод Ньютона) і задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

from mathkit.core import complex_numbers as C
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.01.04"


def _plane(ax, lim=2.5):
    ax.axhline(0, color=FAINT, lw=0.8)
    ax.axvline(0, color=FAINT, lw=0.8)
    ax.set(aspect="equal", xlim=(-lim, lim), ylim=(-lim, lim))
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _vec(ax, z, start=0j, color=INK, label=None, **kw):
    ax.annotate("", xy=(z.real, z.imag), xytext=(start.real, start.imag),
                arrowprops={"arrowstyle": "-|>", "color": color, "lw": 1.6, **kw})  # fmt: skip
    if label:
        ax.text(z.real + 0.08, z.imag + 0.08, label, color=color)


@figure(
    f"{NODE}-plane",
    node=NODE,
    caption="Рис. 1–3 Вінберга. Ліворуч: число c = a + bi — точка або вектор із координатами (a, b); додаванню відповідає правило паралелограма. У центрі: різниця c₂ − c₁ — вектор від c₁ до c₂, тож |c₂ − c₁| — відстань між точками. Праворуч: тригонометрична форма c = r(cos φ + i sin φ), де r = |c| = √(a² + b²) — модуль, φ = arg c — аргумент, визначений з точністю до 2πk.",
)
def plane(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.4))
    z1, z2 = complex(1.6, 0.5), complex(0.4, 1.3)
    ax = axs[0]
    _plane(ax)
    _vec(ax, z1, color=BLUE, label="$c_1$")
    _vec(ax, z2, color=GREEN, label="$c_2$")
    _vec(ax, z1 + z2, color=RUST, label="$c_1 + c_2$")
    ax.plot([z1.real, (z1 + z2).real], [z1.imag, (z1 + z2).imag], ":", color=FAINT)
    ax.plot([z2.real, (z1 + z2).real], [z2.imag, (z1 + z2).imag], ":", color=FAINT)
    ax.set(title="додавання")
    ax = axs[1]
    _plane(ax, 2.8)
    a, b = complex(1.5, -0.6), complex(-1.0, 1.5)
    ax.plot([a.real, b.real], [a.imag, b.imag], "o", color=INK)
    ax.text(a.real + 0.1, a.imag - 0.25, "$c_1$")
    ax.text(b.real - 0.35, b.imag + 0.1, "$c_2$")
    _vec(ax, b, start=a, color=RUST)
    _vec(ax, b - a, color=RUST, label="$c_2 - c_1$", ls="--")
    ax.set(title="різниця")
    ax = axs[2]
    _plane(ax)
    c = complex(1.5, 1.2)
    _vec(ax, c, color=BLUE, label="$c = a + bi$")
    ax.plot([c.real, c.real], [0, c.imag], ":", color=FAINT)
    ax.plot([0, c.real], [c.imag, c.imag], ":", color=FAINT)
    t = np.linspace(0, math.atan2(c.imag, c.real), 50)
    ax.plot(0.5 * np.cos(t), 0.5 * np.sin(t), color=RUST)
    ax.text(0.55, 0.15, "$\\varphi$", color=RUST)
    ax.text(0.55, 0.85, "$r$", color=BLUE)
    ax.set(title="модуль і аргумент")
    return fig


@figure(
    f"{NODE}-multiply-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Множення на w = r(cos θ + i sin θ) — це поворот площини на кут θ і розтяг у r разів: модулі перемножуються, аргументи додаються. Анімація множить «прапорець» і одиничне коло на w^t при t від 0 до 1 для w = 1.3(cos 70° + i sin 70°). Звідси формула Муавра: піднесення до степеня n — поворот на nθ.",
)
def multiply_anim(rng: np.random.Generator) -> FuncAnimation:
    flag = np.array([0, 0.0, 1, 1 + 0.5j, 1.2j, 1.2j + 0.5, 1j], complex)
    flag = np.concatenate([flag, flag[:1]])
    circle = np.exp(1j * np.linspace(0, 2 * np.pi, 200))
    r, theta = 1.3, math.radians(70)
    fig, ax = plt.subplots(figsize=(5.4, 5.4))
    _plane(ax, 2.2)
    ax.plot(flag.real, flag.imag, color=FAINT, lw=1.5)
    ax.plot(circle.real, circle.imag, color=FAINT, lw=0.8)
    (fl,) = ax.plot([], [], color=BLUE, lw=2)
    (ci,) = ax.plot([], [], color=BLUE, lw=0.8, ls="--")
    (one,) = ax.plot([], [], "o", color=RUST)
    txt = ax.text(-2.1, 1.9, "")
    frames = np.linspace(0, 1, 30)

    def update(t):
        w = (r**t) * np.exp(1j * theta * t)
        g, cc = flag * w, circle * w
        fl.set_data(g.real, g.imag)
        ci.set_data(cc.real, cc.imag)
        one.set_data([w.real], [w.imag])
        txt.set_text(f"$\\cdot\\, {r**t:.2f}\\,e^{{i\\,{math.degrees(theta * t):.0f}^\\circ}}$")
        return fl, ci, one, txt

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-roots",
    node=NODE,
    caption="Корені n-го степеня (рис. 4 Вінберга): рівняння zⁿ = c при c ≠ 0 має рівно n розв'язків. Вони лежать на колі радіуса ⁿ√|c| у вершинах правильного n-кутника, кути — (φ + 2πk)/n. Ліворуч: корені з одиниці при n = 8. Праворуч — задача 2: чотири корені рівняння z⁴ = −8 + 8√3 i (|c| = 16, arg c = 2π/3) — квадрат із вершинами ±(√3 + i), ±(−1 + √3 i).",
)
def roots(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 5))
    t = np.linspace(0, 2 * np.pi, 300)
    ax = axs[0]
    _plane(ax, 1.4)
    z = C.roots_of_unity(8)
    ax.plot(np.cos(t), np.sin(t), color=FAINT, lw=0.8)
    zz = np.append(z, z[0])
    ax.plot(zz.real, zz.imag, color=BLUE, lw=1.2)
    ax.plot(z.real, z.imag, "o", color=RUST)
    for k, w in enumerate(z):
        ax.text(1.15 * w.real - 0.06, 1.15 * w.imag - 0.05, f"$\\varepsilon^{k}$", fontsize=9)
    ax.set(title="$z^8 = 1$")
    ax = axs[1]
    _plane(ax, 2.6)
    c = complex(-8, 8 * math.sqrt(3))
    rt = C.nth_roots(c, 4)
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=FAINT, lw=0.8)
    rr = np.append(rt, rt[0])
    ax.plot(rr.real, rr.imag, color=GREEN, lw=1.2)
    ax.plot(rt.real, rt.imag, "o", color=RUST)
    for w in rt:
        ax.text(1.12 * w.real - 0.25, 1.12 * w.imag, f"${w.real:+.2f}{w.imag:+.2f}i$", fontsize=8)
    ang = np.linspace(0, 2 * np.pi / 3, 40)
    ax.plot(0.6 * np.cos(ang), 0.6 * np.sin(ang), color=PURPLE, lw=1)
    ax.text(-0.1, 0.7, "$2\\pi/3$", color=PURPLE, fontsize=9)
    ax.plot(0.4 * np.cos(ang / 4), 0.4 * np.sin(ang / 4), color=RUST, lw=1.5)
    ax.set(title="$z^4 = -8 + 8\\sqrt{3}\\,i$")
    return fig


@figure(
    f"{NODE}-conjugation",
    node=NODE,
    caption="Спряження c ↦ c̄ = a − bi — відбиття відносно дійсної осі і водночас автоморфізм поля: c₁ + c₂ і c₁c₂ переходять у c̄₁ + c̄₂ і c̄₁c̄₂. Дійсні числа — точно нерухомі точки. Алгебраїчно i та −i нерозрізненні: обидва — корені x² + 1. На відміну від ℝ (зауваження 1), ізоморфізм між двома моделями ℂ не єдиний — є два «перекладачі», a + bi ↦ a + bi′ і a + bi ↦ a − bi′.",
)
def conjugation(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6, 5))
    _plane(ax, 2.6)
    z1, z2 = complex(1.2, 0.6), complex(-0.5, 1.1)
    for z, c, name in [(z1, BLUE, "c_1"), (z2, GREEN, "c_2"), (z1 * z2, RUST, "c_1c_2")]:
        ax.plot([z.real], [z.imag], "o", color=c)
        ax.plot([z.conjugate().real], [z.conjugate().imag], "o", color=c, mfc="white")
        ax.plot([z.real, z.real], [z.imag, -z.imag], ":", color=c, lw=0.8)
        ax.text(z.real + 0.08, z.imag + 0.08, f"${name}$", color=c)
        ax.text(z.real + 0.08, -z.imag - 0.25, f"$\\overline{{{name}}}$", color=c)
    ax.plot([0, 0], [1, -1], "s", color=PURPLE)
    ax.text(0.1, 1.05, "$i$", color=PURPLE)
    ax.text(0.1, -1.2, "$-i$", color=PURPLE)
    ax.axhline(0, color=INK, lw=1.5)
    ax.text(1.9, 0.1, "$\\mathbb{R}$")
    return fig


@figure(
    f"{NODE}-dft",
    node=NODE,
    caption="Сигнали: корені з одиниці ε^k = e^{2πik/n} — основа дискретного перетворення Фур'є. Ліворуч: дійсна частина матриці ДПФ F_{jk} = ε^{−jk} для n = 16; рядок j — «синусоїда» частоти j. Праворуч: |F F*| = n·I — рядки ортогональні, бо Σ_k ε^{km} = 0 при n ∤ m (сума вершин правильного многокутника). Саме на цьому тримаються ДПФ і швидке перетворення Фур'є.",
)
def dft(rng: np.random.Generator) -> plt.Figure:
    n = 16
    f = C.dft_matrix(n)
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    im = axs[0].imshow(f.real, cmap="RdBu", vmin=-1, vmax=1)
    axs[0].set(title="$\\mathrm{Re}\\,F_{jk}$", xlabel="$k$", ylabel="$j$")
    fig.colorbar(im, ax=axs[0], shrink=0.8)
    im = axs[1].imshow(np.abs(f @ f.conj().T), cmap="Greys")
    axs[1].set(title="$|FF^*| = n I$", xlabel="$k$", ylabel="$j$")
    fig.colorbar(im, ax=axs[1], shrink=0.8)
    return fig


@figure(
    f"{NODE}-rope",
    node=NODE,
    caption="Трансформери: rotary position embedding (RoPE) розбиває вектори запиту q і ключа k на пари координат — комплексні числа — і множить пару номер j на e^{i·m·θ_j}, де m — позиція токена. Модуль не змінюється, а Re(q e^{imθ} · conj(k e^{inθ})) = Re(q k̄ e^{i(m−n)θ}) залежить лише від різниці позицій m − n. Ліворуч: поворот однієї пари для позицій 0..7. Праворуч: увага q·k як функція позицій (m, n) стала вздовж діагоналей.",
)
def rope(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.8))
    ax = axs[0]
    _plane(ax, 1.4)
    z = complex(1.0, 0.3)
    th = 0.5
    for m in range(8):
        w = z * np.exp(1j * m * th)
        _vec(ax, w, color=plt.cm.viridis(m / 8))
        ax.text(1.08 * w.real, 1.08 * w.imag, f"{m}", fontsize=9)
    ax.set(title="$z\\,e^{im\\theta}$, $\\theta = 0.5$")
    ax = axs[1]
    q, k = rng.normal(size=16), rng.normal(size=16)
    pos = np.arange(24)
    s = np.array([[C.rope(q, m) @ C.rope(k, n) for n in pos] for m in pos])
    im = ax.imshow(s, cmap="RdBu", origin="lower")
    ax.set(xlabel="позиція ключа $n$", ylabel="позиція запиту $m$")
    fig.colorbar(im, ax=ax, shrink=0.8)
    return fig


@figure(
    f"{NODE}-newton",
    node=NODE,
    caption="Чисельні методи: метод Ньютона z ↦ z − (z³ − 1)/(3z²) для рівняння z³ = 1 у ℂ. Колір — до якого з трьох коренів (вершин правильного трикутника) збігається ітерація з даної точки. Межі басейнів фрактальні: у будь-якому околі межової точки є точки всіх трьох кольорів. На дійсній прямій такого не видно — у ℝ рівняння має лише один корінь.",
)
def newton(rng: np.random.Generator) -> plt.Figure:
    g = np.linspace(-1.6, 1.6, 700)
    b = C.newton_basins(g, g)
    fig, ax = plt.subplots(figsize=(6, 6))
    cmap = ListedColormap(["#222222", "#9ecae1", "#f4a582", "#a1d99b"])
    ax.imshow(b + 1, extent=(g[0], g[-1], g[0], g[-1]), origin="lower", cmap=cmap, vmin=0, vmax=3)
    r = C.roots_of_unity(3)
    ax.plot(r.real, r.imag, "o", color=INK)
    ax.set(xlabel="Re $z$", ylabel="Im $z$")
    return fig


@figure(
    f"{NODE}-two-squares",
    node=NODE,
    caption="Задача 4: гаусові цілі a + bi. Норма мультиплікативна: |zw|² = |z|²|w|², тобто (a² + b²)(c² + d²) = (ac − bd)² + (ad + bc)². 65 = 5 · 13 = |1 + 2i|²|2 + 3i|². Добутки (1 + 2i)(2 + 3i) = −4 + 7i і (1 + 2i)(3 + 2i) = −1 + 8i дають два представлення: 65 = 4² + 7² = 1² + 8². На колі радіуса √65 лежить 16 точок решітки.",
)
def two_squares(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6, 6))
    r = math.sqrt(65)
    g = np.arange(-9, 10)
    xx, yy = np.meshgrid(g, g)
    ax.plot(xx, yy, ".", color=FAINT, ms=3)
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(r * np.cos(t), r * np.sin(t), color=BLUE, lw=1)
    on = np.abs(xx**2 + yy**2 - 65) == 0
    ax.plot(xx[on], yy[on], "o", color=RUST)
    for z, lab in [(complex(-4, 7), "$(1+2i)(2+3i)$"), (complex(-1, 8), "$(1+2i)(3+2i)$")]:
        _vec(ax, z, color=GREEN)
        ax.text(z.real + 0.3, z.imag + 0.2, lab, fontsize=9, color=GREEN)
    ax.set(aspect="equal", xlim=(-9.5, 9.5), ylim=(-9.5, 9.5))
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-cos5",
    node=NODE,
    caption="Задача 5: з формули Муавра (cos φ + i sin φ)⁵ і бінома cos 5φ = 16cos⁵φ − 20cos³φ + 5cos φ = T₅(cos φ) (многочлен Чебишова). Рівняння cos 5φ = −1 при φ = π/5 дає корінь x = cos 36° многочлена 16x⁵ − 20x³ + 5x + 1 = (x + 1)(4x² − 2x − 1)². Звідси cos 36° = (1 + √5)/4 = φ/2 (половина золотого перерізу) — діагональ і сторона правильного п'ятикутника.",
)
def cos5(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    ax = axs[0]
    x = np.linspace(-1, 1, 400)
    t5 = C.cos_multiple_coeffs(5)
    ax.plot(x, np.polyval(t5, x), color=BLUE, label="$T_5(x)$")
    ax.axhline(-1, color=FAINT, ls=":")
    c36 = (1 + math.sqrt(5)) / 4
    ax.plot([c36, -1], [-1, -1], "o", color=RUST)
    ax.text(c36 - 0.05, -1.35, "$\\cos 36^\\circ$", color=RUST)
    ax.set(xlabel="$x = \\cos\\varphi$", ylim=(-1.5, 1.5))
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    ax = axs[1]
    _plane(ax, 1.3)
    p = C.roots_of_unity(5)
    pp = np.append(p, p[0])
    ax.plot(pp.real, pp.imag, color=GREEN)
    ax.plot([p[1].real, p[4].real], [p[1].imag, p[4].imag], color=RUST, ls="--")
    ax.plot(p.real, p.imag, "o", color=INK)
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(t), np.sin(t), color=FAINT, lw=0.8)
    ax.set(title="$z^5 = 1$")
    return fig
