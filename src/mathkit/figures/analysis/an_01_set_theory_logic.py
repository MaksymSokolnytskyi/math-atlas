"""Гл. I §6 — логіка: контрапозиція, таблиці істинності, заперечення кванторів, порядок кванторів,
рівномірна неперервність, застосування й задачі."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

from mathkit.core import logic as lg
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.01.06"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _arrow(ax, a, b, color=FAINT, rad=0.0, lw=1.0, scale=10):
    ax.add_patch(
        FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=scale, shrinkA=3, shrinkB=3,
                        color=color, lw=lw, connectionstyle=f"arc3,rad={rad}")
    )  # fmt: skip


def _box(ax, x, y, text, color=INK, fc="white", fs=10.5, pad=0.3):
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=color,
            bbox={"boxstyle": f"round,pad={pad}", "fc": fc, "ec": color, "lw": 0.9})  # fmt: skip


# ── контрапозиція (теорема 11) ────────────────────────────────────────────────


@figure(
    f"{NODE}-contrapositive",
    node=NODE,
    caption="Теорема 11 на мові множин: «A ⇒ B» означає, що множина ситуацій, де виконано A, лежить у множині, де виконано B. Тоді доповнення обертають включення: поза B — тим паче поза A (¬B ⇒ ¬A, та сама картинка). Обернене B ⇒ A не випливає: точка з B ∖ A — контрприклад.",
)
def contrapositive(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.9))
    titles = ["$A \\Rightarrow B$:  $\\{A\\} \\subset \\{B\\}$",
              "$\\neg B \\Rightarrow \\neg A$:  $\\complement\\{B\\} \\subset \\complement\\{A\\}$",
              "$B \\not\\Rightarrow A$: контрприклад"]  # fmt: skip
    for k, ax in enumerate(axs):
        ax.set(xlim=(0, 10), ylim=(0, 7), aspect="equal")
        ax.axis("off")
        outer = Rectangle((0.3, 0.3), 9.4, 6.4, fc=RUST if k == 1 else "none", alpha=0.18 if k == 1 else 1,
                          ec=INK, lw=1)  # fmt: skip
        ax.add_patch(outer)
        ax.add_patch(Circle((5, 3.5), 2.8, fc="white" if k == 1 else BLUE, alpha=1 if k == 1 else 0.12,
                            ec=BLUE, lw=1.4))  # fmt: skip
        ax.add_patch(Circle((4.4, 3.3), 1.3, fc=GOLD, alpha=0.35, ec=GOLD, lw=1.4))
        ax.text(4.4, 3.3, "$A$", ha="center", va="center", fontsize=14)
        ax.text(6.6, 5.4, "$B$", ha="center", va="center", fontsize=14, color=BLUE)
        ax.set_title(titles[k], fontsize=11)
        if k == 1:
            ax.text(1.2, 6.1, "$\\neg B$", fontsize=13, color=RUST)
            ax.text(5, 0.75, "поза B $\\Rightarrow$ поза A", ha="center", fontsize=10, color=RUST)
        if k == 2:
            ax.plot([6.6], [2.3], "o", color=RUST, ms=8)
            ax.text(6.85, 2.0, "$B$ і $\\neg A$", fontsize=10.5, color=RUST)
            ax.text(
                5,
                0.75,
                "напр.: $x = 0$ для $A{:}\\ x > 0$, $B{:}\\ x \\geq 0$",
                ha="center",
                fontsize=9.5,
            )
        if k == 0:
            ax.text(5, 0.75, "кожна точка A лежить у B", ha="center", fontsize=10)
    return fig


# ── таблиці істинності й словник «логіка ↔ множини» ──────────────────────────────


@figure(
    f"{NODE}-truth-tables",
    node=NODE,
    caption="Зв'язки як таблиці і як множини. Угорі — значення при A, B ∈ {0, 1} (синє — істина). Унизу — множина точок, де формула істинна, якщо {A}, {B} — два круги: ∧ — перетин, ∨ — об'єднання (не виключне: середина зафарбована), ⇒ — ∁{A} ∪ {B} (істинна всюди поза A — «з хибного випливає що завгодно»), ⇔ — доповнення симетричної різниці. Це словник між §1 і §6.",
)
def truth_tables(rng: np.random.Generator) -> plt.Figure:
    ops = [("$A \\wedge B$", lambda a, b: a & b), ("$A \\vee B$", lambda a, b: a | b),
           ("$A \\Rightarrow B$", lambda a, b: (~a) | b), ("$A \\Leftrightarrow B$", lambda a, b: ~(a ^ b))]  # fmt: skip
    fig, axs = plt.subplots(2, 4, figsize=(11, 5.6), gridspec_kw={"height_ratios": [1, 1.25]})
    xx, yy = np.meshgrid(np.linspace(-2.2, 2.2, 400), np.linspace(-1.6, 1.6, 300))
    a_mask = (xx + 0.6) ** 2 + yy**2 < 1.0
    b_mask = (xx - 0.6) ** 2 + yy**2 < 1.0
    for k, (name, op) in enumerate(ops):
        ax = axs[0, k]
        ax.axis("off")
        ax.set(xlim=(-1.3, 2.2), ylim=(-0.4, 2.6), aspect="equal")
        ax.set_title(name, fontsize=13)
        for i, a in enumerate((0, 1)):
            for j, b in enumerate((0, 1)):
                v = op(np.array(bool(a)), np.array(bool(b)))
                ax.add_patch(Rectangle((j, 1 - i), 1, 1, fc=BLUE if v else "white", alpha=0.35 if v else 1,
                                       ec=INK, lw=0.8))  # fmt: skip
                ax.text(j + 0.5, 1.5 - i, str(int(v)), ha="center", va="center", fontsize=12)
        ax.text(-0.25, 1.5, "A=0", ha="right", va="center", fontsize=9, color=FAINT)
        ax.text(-0.25, 0.5, "A=1", ha="right", va="center", fontsize=9, color=FAINT)
        ax.text(0.5, 2.25, "B=0", ha="center", fontsize=9, color=FAINT)
        ax.text(1.5, 2.25, "B=1", ha="center", fontsize=9, color=FAINT)
        ax = axs[1, k]
        ax.axis("off")
        ax.set(aspect="equal", xlim=(-2.3, 2.3), ylim=(-1.7, 1.7))
        m = op(a_mask, b_mask)
        ax.imshow(np.where(m, 1.0, np.nan), extent=(-2.2, 2.2, -1.6, 1.6), cmap="Blues", vmin=0, vmax=2.6,
                  origin="lower", interpolation="nearest")  # fmt: skip
        ax.add_patch(Rectangle((-2.2, -1.6), 4.4, 3.2, fc="none", ec=INK, lw=0.8))
        for cx, lab in ((-0.6, "A"), (0.6, "B")):
            ax.add_patch(Circle((cx, 0), 1.0, fc="none", ec=INK, lw=0.9))
            ax.text(
                cx + (-0.55 if lab == "A" else 0.55),
                0.0,
                lab,
                ha="center",
                va="center",
                fontsize=11,
            )
    return fig


# ── теорема 12: анімація заперечення ─────────────────────────────────────────

_NEG_STEPS = [
    ("$\\neg\\,(\\forall a \\in \\mathbb{R})(\\forall \\varepsilon > 0)(\\exists \\eta > 0)"
     "(\\forall x,\\ |x-a| \\leq \\eta):\\ |f(x)-f(a)| \\leq \\varepsilon$", "вихідне: f не неперервна"),
    ("$(\\exists a \\in \\mathbb{R})\\,\\neg\\,(\\forall \\varepsilon > 0)(\\exists \\eta > 0)"
     "(\\forall x,\\ |x-a| \\leq \\eta):\\ \\ldots$", "$\\neg\\forall = \\exists\\neg$"),
    ("$(\\exists a \\in \\mathbb{R})(\\exists \\varepsilon > 0)\\,\\neg\\,(\\exists \\eta > 0)"
     "(\\forall x,\\ |x-a| \\leq \\eta):\\ \\ldots$", "$\\neg\\forall = \\exists\\neg$;  «$\\varepsilon > 0$» лишається"),
    ("$(\\exists a \\in \\mathbb{R})(\\exists \\varepsilon > 0)(\\forall \\eta > 0)\\,\\neg\\,"
     "(\\forall x,\\ |x-a| \\leq \\eta):\\ \\ldots$", "$\\neg\\exists = \\forall\\neg$"),
    ("$(\\exists a \\in \\mathbb{R})(\\exists \\varepsilon > 0)(\\forall \\eta > 0)"
     "(\\exists x,\\ |x-a| \\leq \\eta)\\,\\neg\\,(|f(x)-f(a)| \\leq \\varepsilon)$",
     "$\\neg\\forall = \\exists\\neg$;  «$|x-a| \\leq \\eta$» лишається"),
    ("$(\\exists a \\in \\mathbb{R})(\\exists \\varepsilon > 0)(\\forall \\eta > 0)"
     "(\\exists x,\\ |x-a| \\leq \\eta):\\ |f(x)-f(a)| > \\varepsilon$", "(I, 6; 2): заперечення P"),
]  # fmt: skip


@figure(
    f"{NODE}-negation-anim",
    node=NODE,
    kind="webp",
    fps=1,
    caption="Теорема 12 як алгоритм: знак ¬ проходить формулу зліва направо, кожен квантор, який він переступає, змінюється на двоїстий (∀ ↔ ∃), а наприкінці ¬ «з'їдає» властивість P. Обмеження в дужках (ε > 0, |x − a| ≤ η) не заперечуються. Так з (I, 6; 1) виходить (I, 6; 2).",
)
def negation_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    n = len(_NEG_STEPS)

    def frame(k: int):
        ax.clear()
        ax.axis("off")
        ax.set(xlim=(0, 1), ylim=(-n + 0.3, 1.2))
        ax.text(0.0, 0.9, "Теорема 12: ¬ проходить праворуч, $\\forall \\leftrightarrow \\exists$, наприкінці $P \\to \\neg P$",
                fontsize=11, color=INK)  # fmt: skip
        for i in range(min(k + 1, n)):
            formula, note = _NEG_STEPS[i]
            last = i == min(k, n - 1)
            color = (RUST if i < n - 1 else BLUE) if last else FAINT
            ax.text(0.0, -i, formula, fontsize=11.5, color=color, va="center")
            ax.text(
                0.0,
                -i - 0.42,
                "   " + note,
                fontsize=9,
                color=color if last else FAINT,
                va="center",
            )
        return ()

    frames = list(range(n)) + [n - 1] * 3
    return FuncAnimation(fig, frame, frames=frames, blit=False)


# ── ε–η: неперервність і рівномірна неперервність ──────────────────────────────


def _eps_box(ax, f, a, eps, eta, color):
    ax.add_patch(
        Rectangle((a - eta, f(a) - eps), 2 * eta, 2 * eps, fc=color, alpha=0.15, ec=color, lw=1)
    )
    ax.plot([a], [f(a)], "o", color=color, ms=4)


@figure(
    f"{NODE}-epsilon-eta",
    node=NODE,
    caption="Кожен прямокутник — це «ε по вертикалі, η по горизонталі»: графік не виходить через верх чи низ. Ліворуч f(x) = x² (неперервна, (I, 6; 1)): при тому самому ε = 1 найбільше η(a, ε) = ε/(√(a²+ε) + |a|) тоншає з ростом a, тож η залежить від a. Праворуч √x (рівномірно неперервна, (I, 6; 3)): одне η = ε² = 0.25 годиться для всіх a одразу.",
)
def epsilon_eta(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    eps = 1.0
    ax = axs[0]
    x = np.linspace(0, 4.2, 400)
    ax.plot(x, x**2, color=INK, lw=1.4)
    for a, c, dy in zip(
        (0.3, 1.5, 3.0, 4.0), (GREEN, BLUE, PURPLE, RUST), (4.5, 2.8, 2.8, 2.8), strict=True
    ):
        d = lg.delta_square(a, eps)
        _eps_box(ax, lambda t: t * t, a, eps, d, c)
        ax.annotate(f"$\\eta = {d:.3f}$", (a, a * a + eps), xytext=(max(a - 0.9, 0.1), a * a + dy), fontsize=9, color=c,
                    arrowprops={"arrowstyle": "-", "color": c, "lw": 0.6})  # fmt: skip
    ax.set(
        xlim=(0, 4.4),
        ylim=(-0.5, 19),
        title="$x^2$: $\\forall a\\,\\forall\\varepsilon\\,\\exists\\eta$ — η залежить від a",
    )
    ax = axs[1]
    x = np.linspace(0, 6, 600)
    ax.plot(x, np.sqrt(x), color=INK, lw=1.4)
    eps2 = 0.5
    eta = eps2**2
    for a, c in zip((0.0, 0.5, 2.0, 4.0, 5.5), (RUST, GREEN, BLUE, PURPLE, GOLD), strict=True):
        _eps_box(ax, math.sqrt, a, eps2, eta, c)
    ax.set(xlim=(-0.3, 6.1), ylim=(-0.6, 3.0),
           title="$\\sqrt{x}$: $\\forall\\varepsilon\\,\\exists\\eta\\,\\forall a$ — одне $\\eta = \\varepsilon^2$")  # fmt: skip
    ax.text(3.0, 0.2, "ε = 0.5, η = 0.25 для всіх a", fontsize=10, ha="center")
    return fig


# ── порядок кванторів: матриця відношення ──────────────────────────────────────


@figure(
    f"{NODE}-quantifier-matrix",
    node=NODE,
    caption="Відношення R ⊂ X × Y як матриця (синє — xRy). ∀x ∃y R: у кожному рядку є синя клітинка; вибір по одній у кожному рядку — функція φ: X → Y, «η як функція попередніх букв» (обведено). ∃y ∀x R: є повністю синій стовпець — одне y на всіх. Праворуч ∃∀ виконано, тож ∀∃ теж; ліворуч ∀∃ є, а ∃∀ немає.",
)
def quantifier_matrix(rng: np.random.Generator) -> plt.Figure:
    n = 6
    left = np.zeros((n, n), dtype=bool)
    for i in range(n):
        left[i, (i + 1) % n] = True
        left[i, rng.integers(0, n)] = True
    left[:, 2] = left[:, 2] & (np.arange(n) != 4)
    right = rng.random((n, n)) < 0.3
    right[:, 3] = True
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.8))
    for ax, m, title in ((axs[0], left, "$\\forall x\\,\\exists y\\,R$ істинне, $\\exists y\\,\\forall x\\,R$ — ні"),
                         (axs[1], right, "$\\exists y\\,\\forall x\\,R$ (а отже, і $\\forall x\\,\\exists y\\,R$)")):  # fmt: skip
        ax.set(xlim=(-0.6, n + 0.1), ylim=(-0.1, n + 0.7), aspect="equal")
        ax.axis("off")
        ax.set_title(title, fontsize=11)
        phi = lg.skolem(m.tolist())
        for i in range(n):
            ax.text(-0.3, n - i - 0.5, f"$x_{i + 1}$", ha="right", va="center", fontsize=10)
            for j in range(n):
                ax.add_patch(Rectangle((j, n - i - 1), 1, 1, fc=BLUE if m[i, j] else "white",
                                       alpha=0.45 if m[i, j] else 1, ec="#cccccc", lw=0.6))  # fmt: skip
            if ax is axs[0] and phi is not None:
                ax.add_patch(Rectangle((phi[i], n - i - 1), 1, 1, fc="none", ec=RUST, lw=2.2))
        for j in range(n):
            ax.text(j + 0.5, n + 0.25, f"$y_{j + 1}$", ha="center", fontsize=10)
        if ax is axs[1]:
            ax.add_patch(Rectangle((3, 0), 1, n, fc="none", ec=RUST, lw=2.2))
    axs[0].text(
        n / 2,
        -0.45,
        "руді рамки: $\\varphi(x)$, сколемівська функція",
        ha="center",
        fontsize=9.5,
        color=RUST,
    )
    axs[1].text(
        n / 2, -0.45, "руда рамка: одне $y$ для всіх $x$", ha="center", fontsize=9.5, color=RUST
    )
    return fig


# ── сколемівська функція η(a, ε) ──────────────────────────────────────────────


@figure(
    f"{NODE}-skolem",
    node=NODE,
    caption="Зауваження Шварца на с. 38 у вигляді поверхні: η, що стоїть після ∀a ∀ε, — це функція η(a, ε). Тут найбільше допустиме η*(a, ε) для x² (ліворуч, лог-шкала кольору): лінії рівня розходяться, і при фіксованому ε inf по a дорівнює 0 — рівномірної неперервності немає. Праворуч перерізи при ε = 0.5 для x², √x, 1/x: рівномірна неперервність ⇔ inf_a η*(a, ε) > 0 для кожного ε (горизонтальна риска для √x — ε² = 0.25).",
)
def skolem(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    ax = axs[0]
    a = np.linspace(-4, 4, 300)
    e = np.geomspace(0.01, 3, 240)
    A, Ee = np.meshgrid(a, e)
    D = Ee / (np.sqrt(A**2 + Ee) + np.abs(A))
    im = ax.pcolormesh(A, Ee, np.log10(D), cmap="Blues", shading="auto", rasterized=True)
    cs = ax.contour(A, Ee, D, levels=[0.003, 0.01, 0.03, 0.1, 0.3, 1], colors=INK, linewidths=0.6)
    ax.clabel(cs, fontsize=7, fmt="%g")
    ax.set(
        yscale="log",
        xlabel="$a$",
        ylabel="$\\varepsilon$",
        title="$\\eta^*(a,\\varepsilon)$ для $x^2$",
    )
    fig.subplots_adjust(wspace=0.5)
    cb = fig.colorbar(im, ax=ax, fraction=0.046)
    cb.set_label("$\\log_{10} \\eta^*$")
    ax = axs[1]
    eps = 0.5
    aa = np.linspace(0.001, 6, 600)
    ax.plot(aa, [lg.delta_square(t, eps) for t in aa], color=BLUE, label="$x^2$:  inf = 0")
    ax.plot(
        aa,
        [lg.delta_reciprocal(t, eps) for t in aa],
        color=RUST,
        label="$1/x$:  inf = 0 (при $a\\to 0$)",
    )
    ax.plot(
        aa,
        [lg.delta_sqrt(t, eps) for t in aa],
        color=GREEN,
        label="$\\sqrt{x}$:  inf = $\\varepsilon^2$",
    )
    ax.axhline(eps**2, color=GREEN, lw=0.8, ls="--")
    ax.set(yscale="log", ylim=(1e-3, 30), xlabel="$a$", title="переріз $\\varepsilon = 0.5$")
    ax.legend(fontsize=9, loc="lower right")
    return fig


# ── (I, 6; 4): ланцюг кроку η ──────────────────────────────────────────────────


@figure(
    f"{NODE}-constant-chain",
    node=NODE,
    caption="Чому (I, 6; 4) дає сталу. Угорі: з (I, 6; 4) f(x) = f(a) при |x − a| ≤ η (бо |f(x) − f(a)| ≤ ε для всіх ε > 0). Будь-які a і x на прямій з'єднуються ланцюгом кроків довжини ≤ η, і f не змінюється на кожному кроці. Унизу: на ℤ (усі проміжки довші за η = 1/2) ланцюга немає, і (I, 6; 4) задовольняє будь-яка функція — висновок тримається на тому, що ℝ «без дірок».",
)
def constant_chain(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 1, figsize=(10.5, 4.8), gridspec_kw={"height_ratios": [1.1, 1]})
    ax = axs[0]
    a, x, eta = -2.0, 5.0, 1.0
    n = math.ceil((x - a) / eta)
    pts = [a + k * (x - a) / n for k in range(n + 1)]
    ax.axhline(0, color=INK, lw=0.8)
    for p, q in itertools.pairwise(pts):
        _arrow(ax, (p, 0), (q, 0), color=BLUE, rad=-0.6, lw=1.1)
    ax.plot(pts, [0] * len(pts), "o", color=BLUE, ms=5)
    ax.text(a, -0.45, "$a$", ha="center", fontsize=12)
    ax.text(x, -0.45, "$x$", ha="center", fontsize=12)
    ax.text((a + x) / 2, 0.95, "$f(a) = f(x_1) = \\cdots = f(x_{n-1}) = f(x)$,   кроки $\\leq \\eta$",
            ha="center", fontsize=11, color=BLUE)  # fmt: skip
    ax.set(xlim=(-3, 6), ylim=(-0.7, 1.3))
    ax.axis("off")
    ax = axs[1]
    zs = np.arange(-3, 7)
    vals = rng.integers(-2, 3, len(zs))
    ax.stem(zs, vals, linefmt=RUST, markerfmt="o", basefmt=" ")
    ax.axhline(0, color=INK, lw=0.6)
    ax.set(
        xlim=(-3.5, 6.5),
        ylim=(-2.8, 2.8),
        title="на $\\mathbb{Z}$ з $\\eta = 1/2$ (I, 6; 4) виконано для будь-якої f",
    )
    ax.spines[["left", "bottom"]].set_color("#cccccc")
    return fig


# ── N.B. с. 39: з суперечності випливає все ────────────────────────────────────


@figure(
    f"{NODE}-explosion",
    node=NODE,
    caption="Розрахунок Шварца з N.B. на с. 39 як дерево виведення: з P виводимо «P або Q» (будь-яке Q!), а «P або Q» разом з ¬P дає Q (диз'юнктивний силогізм). Тож одна-єдина пара P, ¬P робить теорію марною: доводиться все. Звідси вага питання про несуперечність ZFC.",
)
def explosion(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.axis("off")
    ax.set(xlim=(0, 10), ylim=(0, 5))
    _box(ax, 2.0, 4.3, "$P$ (доведено)", BLUE)
    _box(ax, 7.0, 4.3, "$\\neg P$ (доведено)", RUST)
    _box(ax, 2.0, 2.6, "$P \\vee Q$", BLUE)
    _box(ax, 5.0, 0.8, "$Q$  — будь-яке твердження", INK, fc="#f5efe0")
    _arrow(ax, (2.0, 4.0), (2.0, 2.9), INK, lw=1.1)
    ax.text(2.15, 3.45, "$P \\Rightarrow (P \\vee Q)$", fontsize=10)
    _arrow(ax, (2.3, 2.3), (4.6, 1.1), INK, lw=1.1)
    _arrow(ax, (6.9, 4.0), (5.4, 1.1), INK, lw=1.1)
    ax.text(6.4, 2.25, "$((P \\vee Q) \\wedge \\neg P) \\Rightarrow Q$", fontsize=10)
    return fig


# ── застосування ─────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-adversarial",
    node=NODE,
    caption="Стійкість класифікатора — формула з кванторами: ∀δ, ‖δ‖∞ ≤ ε: f(x + δ) = f(x). Її заперечення за теоремою 12 — ∃δ, ‖δ‖∞ ≤ ε: f(x + δ) ≠ f(x), тобто існування змагального прикладу (adversarial example). Атака шукає свідка заперечення; верифікатор доводить, що свідка немає. Синя точка стійка (квадрат не перетинає межу), руда — ні: зірочка — свідок.",
)
def adversarial(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 5.2))
    xx, yy = np.meshgrid(np.linspace(-3, 3, 400), np.linspace(-2.2, 2.2, 300))
    g = yy - 0.8 * np.sin(1.6 * xx) - 0.15 * xx
    ax.contourf(xx, yy, g > 0, levels=[-0.5, 0.5, 1.5], colors=["#f3e3d6", "#dde7f1"])
    ax.contour(xx, yy, g, levels=[0], colors=INK, linewidths=1.2)
    pts = rng.normal(size=(60, 2)) * [1.4, 0.9]
    gp = pts[:, 1] - 0.8 * np.sin(1.6 * pts[:, 0]) - 0.15 * pts[:, 0]
    keep = np.abs(gp) > 0.25
    ax.scatter(
        pts[keep, 0], pts[keep, 1], s=10, c=[BLUE if v > 0 else RUST for v in gp[keep]], alpha=0.6
    )
    eps = 0.35
    safe = np.array([-1.9, 1.5])
    risky = np.array([0.4, 0.95])
    for p, c in ((safe, BLUE), (risky, RUST)):
        ax.add_patch(Rectangle(p - eps, 2 * eps, 2 * eps, fc="none", ec=c, lw=1.6))
        ax.plot(*p, "o", color=c, ms=7)
    adv = risky + np.array([0.3, -0.33])
    ax.plot(*adv, "*", color=RUST, ms=14)
    ax.annotate("$x+\\delta$: $f(x+\\delta) \\neq f(x)$", adv, xytext=(1.2, -1.2), fontsize=10, color=RUST,
                arrowprops={"arrowstyle": "->", "color": RUST})  # fmt: skip
    ax.annotate("стійка: $\\forall \\delta$, $\\|\\delta\\|_\\infty \\leq \\varepsilon$", safe + np.array([0, eps]),
                xytext=(-2.85, 0.75), fontsize=10, color=BLUE)  # fmt: skip
    ax.set(xlim=(-3, 3), ylim=(-2.2, 2.2), aspect="equal", xticks=[], yticks=[])
    return fig


@figure(
    f"{NODE}-modification",
    node=NODE,
    caption="Порядок кванторів у теорії ймовірностей. U рівномірна на [0, 1], Xₜ ≡ 0, Yₜ = 1, якщо t = U, і 0 інакше. Для кожного t: P(Xₜ = Yₜ) = 1 (∀t — подія ймовірності 1). Але для кожного ω шляхи t ↦ Xₜ(ω) і Yₜ(ω) різні (шпилька в t = U(ω)): подія «∀t Xₜ = Yₜ» має ймовірність 0. Y — модифікація X, але не нерозрізненний з ним процес.",
)
def modification(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(11, 2.8), sharey=True)
    us = rng.uniform(0.3, 0.75, 4)
    for ax, u, c in zip(axs, us, (BLUE, RUST, GREEN, PURPLE), strict=True):
        ax.plot([0, 1], [0, 0], color=c, lw=1.6)
        ax.plot([u], [0], "o", color="white", mec=c, ms=6, zorder=3)
        ax.plot([u], [1], "o", color=c, ms=6)
        ax.set(xlim=(0, 1), ylim=(-0.25, 1.3), xticks=[0, u, 1], xticklabels=["0", "$U(\\omega)$", "1"],
               title="шлях $t \\mapsto Y_t(\\omega)$")  # fmt: skip
        ax.spines[["left", "bottom"]].set_color("#cccccc")
    axs[0].set_yticks([0, 1])
    return fig


@figure(
    f"{NODE}-minimax",
    node=NODE,
    caption="Кількісна версія «∃∀ ⇒ ∀∃»: max_i min_j a_ij ≤ min_j max_i a_ij. Ліворуч «орлянка» (matching pennies): гравець-рядок гарантує собі лише −1, а гравець-стовпець — віддати не більше 1; нерівність строга, як ∀∃ без ∃∀. Праворуч є сідлова точка (обведено) — тоді рівність. Те саме в змагальному навчанні: min_θ max_δ ≥ max_δ min_θ.",
)
def minimax(rng: np.random.Generator) -> plt.Figure:
    mats = [np.array([[1, -1], [-1, 1]]), np.array([[3, 1, 4], [2, 2, 5], [0, 1, 6]])]
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
    for ax, m in zip(axs, mats, strict=True):
        r, c = m.shape
        ax.set(xlim=(-0.2, c + 1.3), ylim=(-1.3, r + 0.2), aspect="equal")
        ax.axis("off")
        rowmin = m.min(axis=1)
        colmax = m.max(axis=0)
        for i in range(r):
            for j in range(c):
                saddle = m[i, j] == rowmin[i] == colmax[j]
                ax.add_patch(Rectangle((j, r - i - 1), 1, 1, fc="white", ec=RUST if saddle else "#bbbbbb",
                                       lw=2.4 if saddle else 0.8))  # fmt: skip
                ax.text(j + 0.5, r - i - 0.5, str(m[i, j]), ha="center", va="center", fontsize=13)
            ax.text(
                c + 0.6, r - i - 0.5, f"min = {rowmin[i]}", va="center", fontsize=9.5, color=BLUE
            )
        for j in range(c):
            ax.text(j + 0.5, -0.35, f"max = {colmax[j]}", ha="center", fontsize=9.5, color=RUST)
        lo, hi = rowmin.max(), colmax.min()
        ax.text(c / 2, -1.05, f"$\\max_i \\min_j = {lo}$  {'<' if lo < hi else '='}  $\\min_j \\max_i = {hi}$",
                ha="center", fontsize=11)  # fmt: skip
    return fig


@figure(
    f"{NODE}-kleene",
    node=NODE,
    caption="SQL живе в трьохзначній логіці Кліні: значення NULL дає UNKNOWN (сіре). Виключене третє ламається: для x = NULL умова «x = 1 OR x <> 1» — UNKNOWN, і WHERE відкидає рядок. Тому «A або не A» в запиті не охоплює всіх рядків, а NOT IN з NULL у підзапиті повертає порожнечу.",
)
def kleene(rng: np.random.Generator) -> plt.Figure:
    vals = ["T", "U", "F"]
    code = {"T": 2, "U": 1, "F": 0}
    inv = {2: "T", 1: "U", 0: "F"}
    ops = [("AND", lambda a, b: min(a, b)), ("OR", lambda a, b: max(a, b))]
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.8), gridspec_kw={"width_ratios": [1, 1, 0.55]})
    colors = {"T": BLUE, "U": "#bbbbbb", "F": "white"}
    for ax, (name, op) in zip(axs[:2], ops, strict=True):
        ax.set(xlim=(-0.9, 3.1), ylim=(-0.2, 3.9), aspect="equal")
        ax.axis("off")
        ax.set_title(f"A {name} B", fontsize=11)
        for i, a in enumerate(vals):
            ax.text(-0.3, 2.5 - i, a, ha="center", va="center", fontsize=10, color=FAINT)
            for j, b in enumerate(vals):
                v = inv[op(code[a], code[b])]
                ax.add_patch(
                    Rectangle(
                        (j, 2 - i),
                        1,
                        1,
                        fc=colors[v],
                        alpha=0.45 if v != "F" else 1,
                        ec=INK,
                        lw=0.7,
                    )
                )
                ax.text(j + 0.5, 2.5 - i, v, ha="center", va="center", fontsize=12)
        for j, b in enumerate(vals):
            ax.text(j + 0.5, 3.3, b, ha="center", fontsize=10, color=FAINT)
    ax = axs[2]
    ax.set(xlim=(-0.2, 2.2), ylim=(-0.2, 3.9), aspect="equal")
    ax.axis("off")
    ax.set_title("NOT A", fontsize=11)
    for i, a in enumerate(vals):
        v = inv[2 - code[a]]
        ax.text(0.5, 2.5 - i, a, ha="center", va="center", fontsize=10, color=FAINT)
        ax.add_patch(
            Rectangle((1, 2 - i), 1, 1, fc=colors[v], alpha=0.45 if v != "F" else 1, ec=INK, lw=0.7)
        )
        ax.text(1.5, 2.5 - i, v, ha="center", va="center", fontsize=12)
    fig.text(0.5, 0.02, "x = NULL:  (x = 1) OR NOT (x = 1)  =  U OR U  =  U   $\\to$   рядок не потрапляє у WHERE",
             ha="center", fontsize=10.5, color=RUST)  # fmt: skip
    return fig


# ── задачі ───────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-problem-deltas",
    node=NODE,
    caption="Задача 1: точне η*(a, ε) при ε = 1/2 (суцільні лінії) і чисельна перевірка бісекцією (точки). x² і 1/x: inf по a дорівнює 0 — не рівномірно неперервні на ℝ і на ]0, 1]. √x: мінімум ε² = 1/4 при a = 0, далі η* лише росте — рівномірно неперервна, хоч і не ліпшицева (η* ~ ε², а не Cε).",
)
def problem_deltas(rng: np.random.Generator) -> plt.Figure:
    eps = 0.5
    fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.6))
    cases = [
        ("$f(x)=x^2$", lambda t: t * t, lg.delta_square, np.linspace(0, 6, 300), (-1e9, 1e9), BLUE),
        (
            "$f(x)=1/x$",
            lambda t: 1 / t,
            lg.delta_reciprocal,
            np.linspace(0.02, 3, 300),
            (1e-12, 1e9),
            RUST,
        ),
        ("$f(x)=\\sqrt{x}$", math.sqrt, lg.delta_sqrt, np.linspace(0, 6, 300), (0, 1e9), GREEN),
    ]
    for ax, (name, f, d, aa, (lo, hi), c) in zip(axs, cases, strict=True):
        ax.plot(aa, [d(t, eps) for t in aa], color=c, lw=1.6)
        samp = aa[::30]
        ax.plot(samp, [lg.best_delta_numeric(f, t, eps, lo, hi, grid=801, iters=30) for t in samp], "o",
                color=INK, ms=3.5)  # fmt: skip
        ax.set(title=name, xlabel="$a$", yscale="log", ylim=(1e-3, 30))
        ax.spines[["left", "bottom"]].set_color("#bbbbbb")
    axs[0].set_ylabel("$\\eta^*(a,\\ 1/2)$")
    axs[2].axhline(eps**2, color=GREEN, ls="--", lw=0.8)
    axs[2].text(3, eps**2 * 0.6, "$\\varepsilon^2 = 1/4$", color=GREEN, fontsize=10)
    axs[2].annotate("стрибок при $\\sqrt{a} = \\varepsilon$", (eps**2, 0.5), xytext=(0.8, 0.03), fontsize=9,
                    color=GREEN, arrowprops={"arrowstyle": "->", "color": GREEN, "lw": 0.7})  # fmt: skip
    return fig


@figure(
    f"{NODE}-problem-thomae",
    node=NODE,
    caption="Задача 2: функція Тома t(p/q) = 1/q, t(ірраціонального) = 0. Над рискою ε = 1/10 — лише скінченно багато точок (q ≤ 9, їх 29 на [0, 1]). Ірраціональне a = √2/2 відділене від них проміжком: найближча — 5/7, тож η*(a, 1/10) = |a − 5/7| ≈ 0.0072. У раціональній точці так не вийде: поруч є ірраціональні зі значенням 0.",
)
def problem_thomae(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2), gridspec_kw={"width_ratios": [1.5, 1]})
    pts = sorted({Fraction(p, q) for q in range(1, 41) for p in range(q + 1)})
    eps = 0.1
    a = math.sqrt(2) / 2
    for ax, (lo, hi) in zip(axs, ((0, 1), (0.66, 0.75)), strict=True):
        xs = [float(p) for p in pts if lo <= p <= hi]
        ys = [float(lg.thomae(p)) for p in pts if lo <= p <= hi]
        cs = [RUST if y > eps else BLUE for y in ys]
        ax.scatter(xs, ys, s=[14 if y > eps else 4 for y in ys], c=cs, zorder=3)
        ax.axhline(eps, color=INK, lw=0.8, ls="--")
        ax.axvline(a, color=GREEN, lw=1)
        eta = lg.thomae_eta(a, eps)
        ax.axvspan(a - eta, a + eta, color=GREEN, alpha=0.2)
        ax.set(xlim=(lo, hi))
        ax.spines[["left", "bottom"]].set_color("#bbbbbb")
    axs[0].set(ylim=(0, 1.05), title="$t(x)$ на $[0,1]$ ($q \\leq 40$)")
    axs[0].text(0.02, eps + 0.02, "$\\varepsilon = 1/10$", fontsize=10)
    axs[1].set(ylim=(0, 0.2), title="біля $a = \\sqrt{2}/2$: $\\eta^* = |a - 5/7|$")
    axs[1].annotate("5/7", (5 / 7, 1 / 7), xytext=(0.725, 0.17), fontsize=10, color=RUST,
                    arrowprops={"arrowstyle": "->", "color": RUST})  # fmt: skip
    return fig


@figure(
    f"{NODE}-problem-powers",
    node=NODE,
    caption="Задача 3: fₙ(x) = xⁿ на [0, 1[ збігається до 0 поточково, але не рівномірно. Ліворуч: точки xₙ = 2^(−1/n), де fₙ(xₙ) = 1/2 > ε = 1/4 — свідки заперечення ∀ε ∃N ∀x ∀n ≥ N. Праворуч: найменше N(x, ε) для ε = 1/4 росте як ln 4 / (1 − x) при x → 1 — ∃N стоїть після ∀x і від x залежить.",
)
def problem_powers(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.0))
    ax = axs[0]
    x = np.linspace(0, 1, 500)
    for n, c in zip((1, 2, 4, 8, 16, 32, 64), np.linspace(0.25, 0.95, 7), strict=True):
        ax.plot(x, x**n, color=plt.cm.Blues(c), lw=1.2)
        xn = lg.power_witness(n)
        ax.plot([xn], [0.5], "o", color=RUST, ms=4.5)
    ax.axhspan(0, 0.25, color=GREEN, alpha=0.12)
    ax.axhline(0.5, color=RUST, lw=0.6, ls=":")
    ax.text(0.03, 0.12, "смуга $\\varepsilon = 1/4$", color=GREEN, fontsize=10)
    ax.text(0.03, 0.54, "$f_n(x_n) = 1/2$", color=RUST, fontsize=10)
    ax.set(xlim=(0, 1), ylim=(0, 1.02), title="$x^n$, $n = 1, 2, 4, \\ldots, 64$")
    ax = axs[1]
    xs = np.linspace(0.01, 0.995, 400)
    ax.plot(xs, [lg.power_n_for(t, 0.25) for t in xs], color=BLUE, lw=1.4, drawstyle="steps-post",
            label="$N(x, 1/4)$")  # fmt: skip
    ax.plot(xs, np.log(4) / (1 - xs), color=FAINT, ls="--", lw=1, label="$\\ln 4/(1-x)$")
    ax.set(yscale="log", xlim=(0, 1), title="скільки членів чекати: $N(x,\\varepsilon)$")
    ax.legend(fontsize=9)
    for a in axs:
        a.spines[["left", "bottom"]].set_color("#bbbbbb")
    return fig


@figure(
    f"{NODE}-problem-chains",
    node=NODE,
    caption="Задача 4: (I, 6; 4) на множині E ⊂ ℝ змушує f бути сталою для кожної f ⇔ замикання E — проміжок. Угорі E = ℚ ∩ [0, 1] (показано знаменники ≤ 12): при будь-якому η точки зв'язані ланцюгом кроків ≤ η, тож f стала. Унизу в E дірка ]0.4, 0.6[: при η < 0.2 ланцюги розпадаються на два (синій і рудий), і f = 0 зліва, 1 справа задовольняє (I, 6; 4), не будучи сталою.",
)
def problem_chains(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 1, figsize=(10.5, 3.6))
    q = sorted({Fraction(p, d) for d in range(1, 13) for p in range(d + 1)})
    eta = 0.15
    sets = [[float(t) for t in q], [float(t) for t in q if not 0.4 < t < 0.6]]
    for ax, pts, title in zip(axs, sets, ("$E = \\mathbb{Q} \\cap [0,1]$:  один ланцюг", "$E$ з діркою $]0.4, 0.6[$, $\\eta = 0.15$:  два ланцюги"), strict=True):  # fmt: skip
        comps = lg.chain_components(pts, eta)
        for k, comp in enumerate(comps):
            c = (BLUE, RUST, GREEN)[k % 3]
            ax.plot(comp, [0] * len(comp), "o", color=c, ms=3.5)
            ax.plot([comp[0], comp[-1]], [0, 0], color=c, lw=2.5, alpha=0.35)
        ax.set(xlim=(-0.03, 1.03), ylim=(-0.5, 0.5), yticks=[], title=title)
        ax.spines[["left"]].set_visible(False)
        ax.spines[["bottom"]].set_color("#bbbbbb")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-problem-relations",
    node=NODE,
    caption="Задача 5: імовірність того, що випадкове відношення R ⊂ [n] × [n] (кожна пара — з імовірністю 1/2) задовольняє ∀x ∃y R, ∃y ∀x R і «∀∃, але не ∃∀». (1 − 2⁻ⁿ)ⁿ → 1, а ∃∀ ≈ n·2⁻ⁿ → 0: для великих скінченних множин переставити квантори майже ніколи не можна.",
)
def problem_relations(rng: np.random.Generator) -> plt.Figure:
    ns = np.arange(1, 13)
    tot = [2.0 ** (n * n) for n in ns]
    fe = [lg.count_forall_exists(int(n), int(n)) / t for n, t in zip(ns, tot, strict=True)]
    ef = [lg.count_exists_forall(int(n), int(n)) / t for n, t in zip(ns, tot, strict=True)]
    gap = [float(lg.gap_probability(int(n))) for n in ns]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(ns, fe, "o-", color=BLUE, label="$P(\\forall x\\,\\exists y\\,R)$")
    ax.plot(ns, ef, "s-", color=RUST, label="$P(\\exists y\\,\\forall x\\,R)$")
    ax.plot(ns, gap, "^-", color=GREEN, label="$P(\\forall\\exists \\wedge \\neg\\exists\\forall)$")
    ax.plot(ns, ns * 0.5**ns, ":", color=FAINT, label="$n\\,2^{-n}$")
    ax.set(xlabel="$n$", ylim=(0, 1.03), xticks=ns)
    ax.legend(fontsize=9.5)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")
    return fig
