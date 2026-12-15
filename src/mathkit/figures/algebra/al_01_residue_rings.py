"""Гл. 1 §5 Вінберга — кільця лишків: класи як намотування ℤ на коло, множення як перестановка
(теорема 1), степені за модулем (приклад 7), трикутник Паскаля за простим модулем (біном у
характеристиці p), квадрати в ℤ₁₁ (приклад 8); застосування (КТЛ, RANDU, переповнення) і задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

from mathkit.core import modular as M
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.01.05"
CLASS5 = [BLUE, RUST, GREEN, PURPLE, GOLD]


def _circle(ax, n, r=1.0, labels=True, fs=9):
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(r * np.cos(t), r * np.sin(t), color=FAINT, lw=0.8)
    pts = r * np.exp(1j * (np.pi / 2 - 2 * np.pi * np.arange(n) / n))  # 0 нагорі, за годинником
    if labels:
        for k, z in enumerate(pts):
            ax.text(1.14 * z.real, 1.14 * z.imag, str(k), ha="center", va="center", fontsize=fs)
    ax.set(aspect="equal", xlim=(-1.35, 1.35), ylim=(-1.35, 1.35))
    ax.axis("off")
    return pts


@figure(
    f"{NODE}-wrap-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Відображення факторизації ℤ → ℤ₅ — «намотування» числової прямої на коло довжини 5. Числа, що опиняються в одній точці, — це клас лишків [r]₅ = {r + 5k}: вони дають однаковий залишок при діленні на 5. Колір — клас. Фактормножина ℤ₅ — п'ять точок кола.",
)
def wrap_anim(rng: np.random.Generator) -> FuncAnimation:
    n = 5
    ks = np.arange(-7, 13)
    fig, ax = plt.subplots(figsize=(7.5, 4.6))
    ax.set(xlim=(-8, 14), ylim=(-4.2, 2.2), aspect="equal")
    ax.axis("off")
    rad = 1.7
    center = np.array([3.0, -1.4])
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(center[0] + rad * np.cos(t), center[1] + rad * np.sin(t), color=FAINT, lw=0.8)
    ax.axhline(1.5, color=FAINT, lw=0.6)
    for k in ks:
        ax.text(k, 1.85, str(k), ha="center", fontsize=7, color=CLASS5[k % n])
    for r in range(n):
        a = np.pi / 2 - 2 * np.pi * r / n
        ax.text(center[0] + 1.4 * rad * np.cos(a), center[1] + 1.4 * rad * np.sin(a), f"$[{r}]_5$",
                ha="center", va="center", color=CLASS5[r])  # fmt: skip
    sc = ax.scatter(ks, np.full(len(ks), 1.5), c=[CLASS5[k % n] for k in ks], s=40, zorder=3)
    txt = ax.text(-7.5, -1.4, "")
    frames = np.r_[np.zeros(6), np.linspace(0, 1, 36), np.ones(14)]

    def update(s):
        # s = 0: точки на прямій; s = 1: на колі, кут — 2πk/n (k ↦ [k]₅)
        ang = np.pi / 2 - 2 * np.pi * ks / n
        circ = center[None, :] + rad * np.c_[np.cos(ang), np.sin(ang)]
        line = np.c_[ks, np.full(len(ks), 1.5)]
        e = 0.5 - 0.5 * np.cos(np.pi * s)
        sc.set_offsets((1 - e) * line + e * circ)
        txt.set_text("$k \\mapsto [k]_5$" if s > 0.99 else "")
        return (sc, txt)

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-spiral",
    node=NODE,
    caption="Класи лишків як промені. Ціле k поставлено під кутом 2πk/n на відстані, що зростає з k. Тоді класи [r]ₙ — це n променів. Ліворуч n = 5, праворуч n = 6. Сума й добуток «поводяться» за класами: результат залежить лише від променів, на яких лежать доданки (узгодженість, с. 30–31).",
)
def spiral(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 5))
    for ax, n in zip(axs, (5, 6), strict=True):
        ks = np.arange(0, 6 * n)
        ang = np.pi / 2 - 2 * np.pi * ks / n
        r = 1 + ks / n
        colors = plt.cm.tab10(ks % n)
        for c in range(n):
            a = np.pi / 2 - 2 * np.pi * c / n
            ax.plot([0, 7.5 * np.cos(a)], [0, 7.5 * np.sin(a)], color=plt.cm.tab10(c), lw=0.6)
            ax.text(8.1 * np.cos(a), 8.1 * np.sin(a), f"$[{c}]_{n}$", ha="center", va="center")
        ax.scatter(r * np.cos(ang), r * np.sin(ang), c=colors, s=18, zorder=3)
        for k in ks[: 2 * n]:
            ax.text(r[k] * np.cos(ang[k]) + 0.15, r[k] * np.sin(ang[k]), str(k), fontsize=7)
        ax.set(aspect="equal", xlim=(-9, 9), ylim=(-9, 9))
        ax.axis("off")
        ax.set_title(f"$\\mathbb{{Z}} \\to \\mathbb{{Z}}_{n}$")
    return fig


@figure(
    f"{NODE}-permutation",
    node=NODE,
    caption="Доведення теореми 1 у картинці: множення на [a] — відображення ℤₙ → ℤₙ, k ↦ ak (хорда з k у ak). Ліворуч n = 13 (просте), a = 5: множення — перестановка, кожна точка має рівно одну вхідну хорду, тож десь потрапимо в 1, і [5] оборотний ([5]⁻¹ = [8]). Праворуч n = 12, a = 4: образ — лише {0, 4, 8}, множення склеює точки, [4] не оборотний, а [4]·[3] = 0 — дільник нуля.",
)
def permutation(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 5))
    for ax, (n, a) in zip(axs, [(13, 5), (12, 4)], strict=True):
        pts = _circle(ax, n)
        row = M.multiples_row(a, n)
        image = set(row)
        for k in range(n):
            z0, z1 = pts[k], pts[row[k]]
            ax.annotate("", xy=(z1.real, z1.imag), xytext=(z0.real, z0.imag),
                        arrowprops={"arrowstyle": "-|>", "color": BLUE, "lw": 1, "alpha": 0.7,
                                    "shrinkA": 4, "shrinkB": 4})  # fmt: skip
        for k in range(n):
            ax.plot(pts[k].real, pts[k].imag, "o", ms=6,
                    color=RUST if k in image else "white", mec=INK)  # fmt: skip
        ax.set_title(f"$k \\mapsto {a}k$ у $\\mathbb{{Z}}_{{{n}}}$: образ — {len(image)} з {n}")
    return fig


@figure(
    f"{NODE}-powers",
    node=NODE,
    caption="Приклад 7. Ліворуч: 2ᵏ mod 125 для k = 0…200 — послідовність періодична з періодом 100 (порядок 2 у ℤ₁₂₅; 100 = φ(125)), тож 2¹⁰⁰ ≡ 1. Праворуч: швидке піднесення до степеня. 2¹⁰⁰ = 2⁶⁴·2³²·2⁴ (100 = 1100100₂), і достатньо шести послідовних піднесень у квадрат. Разом з множеннями — 8 операцій замість 99.",
)
def powers(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.3), gridspec_kw={"width_ratios": [1.6, 1]})
    ax = axs[0]
    k = np.arange(0, 201)
    v = [pow(2, int(i), 125) for i in k]
    ax.plot(k, v, ".", color=BLUE, ms=4)
    ax.axvline(100, color=RUST, ls="--", lw=1)
    ax.axvline(200, color=RUST, ls="--", lw=1)
    ax.plot([0, 100, 200], [1, 1, 1], "o", color=RUST)
    ax.set(xlabel="$k$", ylabel="$2^k \\,\\mathrm{mod}\\, 125$")
    ax.spines[["top", "right"]].set_visible(False)
    ax = axs[1]
    steps = M.pow_steps(2, 100, 125)
    bits = f"{100:b}"[::-1]
    for i, (e, val) in enumerate(steps):
        used = bits[i] == "1"
        ax.barh(i, val, color=RUST if used else FAINT)
        ax.text(val + 2, i, f"$2^{{{e}}} \\equiv {val}$", va="center", fontsize=9)
    ax.set_yticks(range(len(steps)), [f"$2^{{{e}}}$" for e, _ in steps])
    ax.invert_yaxis()
    ax.set(xlim=(0, 165), xlabel="лишок mod 125")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title(
        "$2^{100} = 2^{64}\\cdot 2^{32}\\cdot 2^{4} \\equiv 116\\cdot 46\\cdot 16 \\equiv 1$"
    )
    return fig


@figure(
    f"{NODE}-pascal",
    node=NODE,
    caption="Біном у характеристиці p. Трикутник Паскаля C(n, k) mod p: темна клітинка — C(n, k) ≢ 0. Рядки n = p, p², … (рамки) нульові всередині — звідси (a + b)ᵖ = aᵖ + bᵖ у полі характеристики p (і, повторюючи, (a + b)^{pᵏ} = a^{pᵏ} + b^{pᵏ}). Ліворуч p = 2 — трикутник Серпінського (теорема Люка: C(n, k) непарне ⟺ біти k ⊆ біти n). Праворуч p = 5.",
)
def pascal(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.4))
    for ax, (p, rows) in zip(axs, [(2, 64), (5, 50)], strict=True):
        t = M.pascal_mod(rows, p)
        img = np.full((rows, 2 * rows), np.nan)
        for n in range(rows):
            for k in range(n + 1):
                img[n, rows - n + 2 * k - 1 : rows - n + 2 * k + 1] = t[n, k] % p != 0
        ax.imshow(img, cmap=ListedColormap(["#f4f1ea", INK]), interpolation="nearest")
        for n in [p**j for j in range(1, 7) if p**j < rows and p**j >= 4]:
            ax.add_patch(plt.Rectangle((rows - n - 1.5, n - 0.5), 2 * n + 2, 1, fill=False,
                                       ec=RUST, lw=1.5))  # fmt: skip
            ax.text(rows - n - 3, n, f"$n={n}$", color=RUST, ha="right", va="center", fontsize=9)
        ax.set_title(f"$\\binom{{n}}{{k}} \\,\\mathrm{{mod}}\\, {p}$")
        ax.axis("off")
    return fig


@figure(
    f"{NODE}-quadratic",
    node=NODE,
    caption="Приклад 8 у ℤ₁₁. Ліворуч: квадрати x² для x = 0…10. Кожен ненульовий квадрат має рівно два корені ±x, тож квадратів (p − 1)/2 = 5. 5 = 4² = 7², звідси √[5] = [4]. Праворуч: значення x² + x − 1 у ℤ₁₁ — нулі в x = 3 і x = 7, як і дає формула (−1 ± 4)/2.",
)
def quadratic(rng: np.random.Generator) -> plt.Figure:
    p = 11
    x = np.arange(p)
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.8))
    ax = axs[0]
    sq = x * x % p
    ax.bar(x, sq, color=[RUST if s == 5 else BLUE for s in sq])
    ax.set(xticks=x, xlabel="$x$", ylabel="$x^2 \\,\\mathrm{mod}\\, 11$", ylim=(0, 11))
    ax.spines[["top", "right"]].set_visible(False)
    ax = axs[1]
    f = (x * x + x - 1) % p
    ax.bar(x, f, color=[RUST if v == 0 else GREEN for v in f])
    for r in (3, 7):
        ax.annotate("корінь", (r, 0.1), (r, 4), ha="center", color=RUST,
                    arrowprops={"arrowstyle": "->", "color": RUST})  # fmt: skip
    ax.set(xticks=x, xlabel="$x$", ylabel="$x^2 + x - 1 \\,\\mathrm{mod}\\, 11$", ylim=(0, 11))
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-crt",
    node=NODE,
    caption="Китайська теорема про лишки. Пройдімо k = 0, 1, 2, … і позначимо клітинку (k mod m, k mod n) на «торі» ℤₘ × ℤₙ. Ліворуч m = 3, n = 5 (взаємно прості): шлях обходить усі 15 клітинок рівно по разу, тож k ↦ (k mod 3, k mod 5) — бієкція і навіть ізоморфізм кілець ℤ₁₅ ≅ ℤ₃ × ℤ₅. Праворуч m = 4, n = 6: шлях замикається через lcm = 12 кроків і пропускає половину клітинок.",
)
def crt(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    for ax, (m, n) in zip(axs, [(3, 5), (4, 6)], strict=True):
        steps = math.lcm(m, n)
        grid = np.full((m, n), np.nan)
        for k in range(steps):
            grid[k % m, k % n] = k
        ax.imshow(grid, cmap="viridis", origin="lower")
        for (i, j), v in np.ndenumerate(grid):
            ax.text(j, i, "" if np.isnan(v) else int(v), ha="center", va="center",
                    color="white", fontsize=9)  # fmt: skip
        ax.set(
            xticks=range(n),
            yticks=range(m),
            xlabel=f"$k \\,\\mathrm{{mod}}\\, {n}$",
            ylabel=f"$k \\,\\mathrm{{mod}}\\, {m}$",
        )
        ax.set_title(f"$\\mathbb{{Z}}_{{{m * n}}} \\to \\mathbb{{Z}}_{m}\\times\\mathbb{{Z}}_{n}$: "
                     f"{steps} з {m * n} клітинок")  # fmt: skip
    return fig


@figure(
    f"{NODE}-randu",
    node=NODE,
    caption="Імовірність і симуляції: генератор RANDU (IBM, 1960-ті) — x_{k+1} = 65539·x_k mod 2³¹. Оскільки 65539² ≡ 6·65539 − 9 (mod 2³¹), кожна трійка задовольняє x_{k+2} − 6x_{k+1} + 9x_k ≡ 0. Тож точки (x_k, x_{k+1}, x_{k+2}) у кубі лежать на 15 паралельних площинах (ліворуч, вигляд уздовж площин). Праворуч — сучасний генератор PCG64 з numpy: структури не видно. Арифметика в ℤₘ визначає якість «випадковості».",
)
def randu(rng: np.random.Generator) -> plt.Figure:
    x = M.randu(1, 6000) / 2**31
    tri = np.c_[x[:-2], x[1:-1], x[2:]]
    good = rng.random((len(tri), 3))
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    # проєкція на площину, перпендикулярну до (9, −6, 1) — площини видно ребром
    nvec = np.array([9.0, -6.0, 1.0])
    nvec /= np.linalg.norm(nvec)
    u = np.cross(nvec, [0, 0, 1.0])
    u /= np.linalg.norm(u)
    for ax, pts, title in [(axs[0], tri, "RANDU"), (axs[1], good, "PCG64 (numpy)")]:
        ax.scatter(pts @ u, pts @ nvec, s=1, color=BLUE, alpha=0.5)
        ax.set(title=title, xlabel="уздовж площин", ylabel="$\\perp$ до $(9,-6,1)$")
        ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-wraparound",
    node=NODE,
    caption="Комп'ютерна арифметика — це ℤ_{2ⁿ}. Ціле зі знаком на 8 бітах зберігає не число, а його клас за модулем 256 з представником у [−128, 127]. Звідси «переповнення» 100 + 100 = −56 і 127 + 1 = −128. Додавання й множення при цьому коректні як операції в кільці ℤ₂₅₆ — саме тому працюють контрольні суми, хеш-функції й квантизовані нейромережі (int8-накопичувачі мусять бути ширшими, щоб клас збігся з числом).",
)
def wraparound(rng: np.random.Generator) -> plt.Figure:
    x = np.arange(-400, 401)
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.plot(x, M.wraparound(x), color=BLUE, lw=1.2)
    ax.plot(x, x, color=FAINT, ls=":")
    ax.plot([200], [-56], "o", color=RUST)
    ax.annotate("$100+100 = -56$", (200, -56), (230, -110), color=RUST,
                arrowprops={"arrowstyle": "->", "color": RUST})  # fmt: skip
    ax.set(xlabel="справжнє ціле", ylabel="int8", ylim=(-160, 160))
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-wilson",
    node=NODE,
    caption="Задача 3 (теорема Вільсона). У ℤ₁₃ кожен елемент 2…11 стоїть у парі зі своїм оберненим (хорда), і ці пари в добутку дають 1. Самі собі обернені лише 1 і 12 = −1, бо x² = 1 ⟺ (x − 1)(x + 1) = 0, а дільників нуля в полі немає. Тому 12! ≡ 1·(−1) = −1 (mod 13).",
)
def wilson(rng: np.random.Generator) -> plt.Figure:
    p = 13
    fig, ax = plt.subplots(figsize=(5.4, 5.4))
    pts = _circle(ax, p)
    for a in range(2, p - 1):
        b = M.inverse_mod(a, p)
        if a < b:
            ax.plot([pts[a].real, pts[b].real], [pts[a].imag, pts[b].imag], color=BLUE, lw=1.4)
    for k in range(1, p):
        c = RUST if k in (1, p - 1) else INK
        ax.plot(pts[k].real, pts[k].imag, "o", color=c, ms=7)
    ax.plot(pts[0].real, pts[0].imag, "o", color="white", mec=FAINT, ms=7)
    return fig
