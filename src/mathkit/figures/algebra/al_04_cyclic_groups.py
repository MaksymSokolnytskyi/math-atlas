"""Гл. 4 §3 Вінберга — циклічні групи: зіркові многокутники ⟨εᵏ⟩ у C₁₂, цикли підстановки σ
(рис. 3) і їх анімація, степені комплексного числа, рухи скінченного порядку, матриця порядку 6,
решітка підгруп ℤ₁₂, функція Ландау, рисунки до задач (кристалографічне обмеження, тасування,
підгрупа Діффі — Геллмана)."""

from __future__ import annotations

import cmath
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import groups as G
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.04.03"
GREY = "#bbbbbb"
CYC = [BLUE, RUST, GREEN, PURPLE, GOLD]

FLAG = np.array(
    [
        [0, 0],
        [0, 1.0],
        [0.6, 1.0],
        [0.6, 0.82],
        [0.18, 0.82],
        [0.18, 0.6],
        [0.45, 0.6],
        [0.45, 0.42],
        [0.18, 0.42],
        [0.18, 0],
        [0, 0],
    ]
)

# Рис. 3 Вінберга: σ = (2637)(158), 4 нерухома. Координати точок 1..8 — як на рисунку.
FIG3_POS = {
    2: (1.0, 1.0),
    6: (0.0, 1.0),
    3: (0.0, 0.0),
    7: (1.0, 0.0),
    5: (2.6, 1.0),
    8: (2.0, 0.0),
    1: (3.2, 0.0),
    4: (3.6, 0.55),
}
SIGMA = G.two_row((1, 2, 3, 4, 5, 6, 7, 8), (5, 6, 7, 4, 8, 3, 2, 1))


def _plain(ax, lim=1.3):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")


def _unit_circle(ax, color=GREY, lw=0.8):
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color=color, lw=lw)


@figure(
    f"{NODE}-star-polygons",
    node=NODE,
    caption="Пропозиція 2 на колі: корені 12-го степеня з одиниці C₁₂ і циклічна підгрупа ⟨εₖ⟩ (εₖ = ε₁ᵏ). Обхід 1 → εₖ → εₖ² → … замикається через ord εₖ = 12/(12, k) кроків. Для k = 1, 5 (взаємно прості з 12) обхід проходить усі 12 коренів — це первісні корені (приклад 9); для k = 2, 3, 4, 6 — лише підгрупу C₆, C₄, C₃, C₂ (теорема 2: по одній на кожен дільник).",
)
def star_polygons(rng: np.random.Generator) -> plt.Figure:
    n = 12
    fig, axes = plt.subplots(2, 3, figsize=(12, 8))
    roots = np.array(
        [[math.cos(2 * math.pi * j / n), math.sin(2 * math.pi * j / n)] for j in range(n)]
    )
    for ax, k, col in zip(axes.flat, (1, 5, 2, 3, 4, 6), [*CYC, BLUE], strict=True):
        _unit_circle(ax)
        ax.scatter(*roots.T, color=GREY, s=25, zorder=3)
        o = n // math.gcd(n, k)
        path = np.array([roots[(j * k) % n] for j in range(o + 1)])
        ax.plot(*path.T, color=col, lw=2)
        ax.scatter(*path[:-1].T, color=col, s=45, zorder=4)
        for j in range(n):
            ax.text(*(1.16 * roots[j]), str(j), ha="center", va="center", fontsize=8, color=INK)
        ax.set_title(rf"$\langle\varepsilon_{{{k}}}\rangle$: ord = 12/(12, {k}) = {o}", fontsize=12)
        _plain(ax, 1.3)
    fig.tight_layout()
    return fig


def _draw_sigma(ax, k=0):
    """Рис. 3: стрілки σ; на кадрі k — фішки, переставлені σᵏ."""
    for i, (x, y) in FIG3_POS.items():
        ax.scatter(x, y, color=INK, s=18, zorder=3)
        dx, dy = (0.12, 0.1) if i != 4 else (0.1, 0.1)
        ax.text(x + dx - 0.05, y + dy, str(i), fontsize=12)
    for i in range(1, 9):
        j = SIGMA[i - 1] + 1
        if i == j:
            continue
        (x0, y0), (x1, y1) = FIG3_POS[i], FIG3_POS[j]
        ax.annotate(
            "",
            xy=(x1, y1),
            xytext=(x0, y0),
            arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.4, shrinkA=6, shrinkB=6),
        )


@figure(
    f"{NODE}-sigma",
    node=NODE,
    caption="Рис. 3 Вінберга: σ = (2637)(158) — два незалежні цикли довжини 4 і 3, точка 4 нерухома. Підстановка розкладається в добуток незалежних циклів однозначно (з точністю до порядку множників), і ord σ = НСК(4, 3) = 12.",
)
def sigma(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 3.2))
    _draw_sigma(ax)
    ax.set_xlim(-0.4, 4.0)
    ax.set_ylim(-0.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(r"$\sigma = (2\,6\,3\,7)(1\,5\,8)$,  ord $\sigma$ = НСК(4, 3) = 12", fontsize=12)
    return fig


@figure(
    f"{NODE}-sigma-anim",
    node=NODE,
    kind="webp",
    fps=4,
    caption="Степені σ = (2637)(158): кольорові фішки стоять на точках 1–8 і на кожному кроці переходять за стрілками. Фішки трикутника повертаються додому кожні 3 кроки, квадрата — кожні 4; усі разом — лише на кроці НСК(3, 4) = 12. Це і є доведення формули ord σ = НСК(p₁, …, pₛ): σᵐ = id ⇔ кожен цикл у степені m — тотожність ⇔ кожна довжина ділить m.",
)
def sigma_anim(rng: np.random.Generator):
    fig, ax = plt.subplots(figsize=(7, 3.6))
    colors = {1: RUST, 5: GOLD, 8: GREEN, 2: BLUE, 6: PURPLE, 3: "#4f9aa8", 7: "#8c8c8c", 4: INK}

    def draw(k):
        ax.clear()
        _draw_sigma(ax)
        p = G.power(SIGMA, k, G.mul, G.identity(8), G.inv)
        for i in range(1, 9):
            x, y = FIG3_POS[p[i - 1] + 1]
            ax.scatter(x, y, color=colors[i], s=170, alpha=0.85, zorder=5)
        home3 = all(p[i - 1] == i - 1 for i in (1, 5, 8))
        home4 = all(p[i - 1] == i - 1 for i in (2, 6, 3, 7))
        status = (
            "усі вдома"
            if home3 and home4
            else ("трикутник вдома" if home3 else ("квадрат вдома" if home4 else ""))
        )
        ax.set_title(rf"$\sigma^{{{k}}}$   {status}", fontsize=13)
        ax.set_xlim(-0.4, 4.0)
        ax.set_ylim(-0.4, 1.4)
        ax.set_aspect("equal")
        ax.axis("off")

    return FuncAnimation(fig, draw, frames=13, blit=False)


@figure(
    f"{NODE}-circle-orbits",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Приклад 3 і задача 2: степені c ∈ ℂ*. Зліва c = e^{2πi·3/7} — аргумент сумірний з π, порядок 7: степені обходять 7 точок і повертаються в 1. Справа c = (4 + 3i)/5: |c| = 1, але arg c = arctg(3/4) несумірний з π (задача 2), тож c має нескінченний порядок — степені ніколи не повторюються і щільно заповнюють коло (підгрупа ⟨c⟩ нескінченна циклічна, теорема 1).",
)
def circle_orbits(rng: np.random.Generator):
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.6))
    cs = [cmath.exp(2j * math.pi * 3 / 7), complex(4, 3) / 5]
    titles = [r"$c = e^{2\pi i\cdot 3/7}$: ord c = 7", r"$c = (4+3i)/5$: ord c = $\infty$"]
    frames = 80

    def draw(k):
        for ax, c, ttl in zip(axes, cs, titles, strict=True):
            ax.clear()
            _unit_circle(ax)
            pw = np.array([c**j for j in range(k + 1)])
            ax.plot(pw.real, pw.imag, color=GREY, lw=0.5, alpha=0.6)
            ax.scatter(pw.real, pw.imag, color=BLUE, s=14, zorder=3)
            ax.scatter([pw[-1].real], [pw[-1].imag], color=RUST, s=60, zorder=4)
            ax.scatter([1], [0], color=INK, s=30, zorder=5)
            ax.set_title(ttl + f"\nстепені до {k}", fontsize=11)
            _plain(ax, 1.25)
        fig.tight_layout()

    return FuncAnimation(fig, draw, frames=frames, blit=False)


@figure(
    f"{NODE}-motion-order",
    node=NODE,
    caption="Приклад 4: рух скінченного порядку має нерухому точку — центр ваги орбіти p, φp, …, φⁿ⁻¹p (рух афінний і зберігає барицентри, §04.02). Зліва поворот порядку 5 навколо o; справа відбиття (порядок 2): центр ваги пари p, φp лежить на осі. Перенесення ≠ id нерухомих точок не має і скінченного порядку теж.",
)
def motion_order(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    o = np.array([0.3, 0.2])
    ax = axes[0]
    r = G.o2(2 * math.pi / 5)
    p = np.array([1.6, 0.9])
    pts = [p]
    for _ in range(4):
        pts.append(r @ (pts[-1] - o) + o)
    pts = np.array(pts)
    ax.fill(*pts.T, color=BLUE, alpha=0.12)
    for j, q in enumerate(pts):
        ax.scatter(*q, color=BLUE, s=40, zorder=4)
        ax.text(q[0] + 0.08, q[1] + 0.08, rf"$\varphi^{{{j}}}p$" if j else "p", fontsize=11)
        f = FLAG * 0.35 @ (np.linalg.matrix_power(r, j)).T + q
        ax.fill(*f.T, color=BLUE, alpha=0.6, lw=0)
    ax.scatter(*o, color=RUST, s=60, zorder=5)
    ax.text(o[0] + 0.08, o[1] - 0.25, "o = центр ваги", color=RUST, fontsize=11)
    ax.set_title("поворот на 2π/5: ord φ = 5", fontsize=12)
    ax.set_xlim(-2.0, 2.6)
    ax.set_ylim(-2.0, 2.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax = axes[1]
    s = G.o2(2 * 0.6, -1)  # відбиття відносно прямої під кутом 0.6
    axis = np.array([math.cos(0.6), math.sin(0.6)])
    ax.plot(*np.array([-2.2 * axis, 2.2 * axis]).T, color=GREY, ls="--")
    p = np.array([-0.4, 1.4])
    q = s @ p
    for pt, nm in ((p, "p"), (q, r"$\varphi p$")):
        ax.scatter(*pt, color=GREEN, s=40, zorder=4)
        ax.text(pt[0] + 0.08, pt[1] + 0.08, nm, fontsize=11)
    ax.plot(*np.array([p, q]).T, color=GREEN, lw=1)
    m = (p + q) / 2
    ax.scatter(*m, color=RUST, s=60, zorder=5)
    ax.text(m[0] + 0.1, m[1] - 0.25, "центр ваги на осі", color=RUST, fontsize=11)
    ax.set_title("відбиття: ord φ = 2", fontsize=12)
    ax.set_xlim(-2.0, 2.6)
    ax.set_ylim(-2.0, 2.4)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-matrix-order6",
    node=NODE,
    caption="Приклад 5: A = [[0, −1], [1, 1]] має порядок 6. Прапорець F і його образи AF, A²F, …, A⁵F; A⁶F = F. A зберігає квадратичну форму x² + xy + y², тому орбіта кожної точки лежить на еліпсі x² + xy + y² = const — у «косих» координатах це поворот на π/3. Власні числа A — первісні корені 6-го степеня з одиниці (характеристичний многочлен x² − x + 1).",
)
def matrix_order6(rng: np.random.Generator) -> plt.Figure:
    a = np.array([[0.0, -1.0], [1.0, 1.0]])
    fig, ax = plt.subplots(figsize=(6.6, 6.4))
    t = np.linspace(0, 2 * np.pi, 300)
    for c in (0.5, 1.0, 2.0, 3.0):
        # x² + xy + y² = c: параметризація через власні осі форми
        lam1, lam2 = 1.5, 0.5
        u = np.sqrt(c / lam1) * np.cos(t)
        v = np.sqrt(c / lam2) * np.sin(t)
        x = (u - v) / math.sqrt(2)
        y = (u + v) / math.sqrt(2)
        ax.plot(x, y, color=GREY, lw=0.8)
    m = np.eye(2)
    for k in range(6):
        f = (FLAG * 0.5 + np.array([0.5, 0.15])) @ m.T
        ax.fill(*f.T, color=CYC[k % 5] if k < 5 else "#4f9aa8", alpha=0.8, lw=0)
        c = f.mean(axis=0)
        ax.text(
            c[0], c[1], f"$A^{k}F$" if k else "F", fontsize=11, ha="center", va="center", color=INK
        )
        m = a @ m
    ax.scatter(0, 0, color=INK, s=20)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-2.2, 2.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(r"$A^6 = E$: орбіти на еліпсах $x^2 + xy + y^2 = c$", fontsize=12)
    return fig


@figure(
    f"{NODE}-subgroup-lattice",
    node=NODE,
    caption="Теорема 2: підгрупи циклічної групи ℤ₁₂ — рівно по одній на кожен дільник q | 12, і всі циклічні: ⟨12/q⟩. Решітка підгруп (лінія — вкладення) повторює решітку дільників 12. Справа для контрасту — група Клейна ℤ₂ × ℤ₂ порядку 4: вона не циклічна, і підгруп порядку 2 в ній три.",
)
def subgroup_lattice(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.4), gridspec_kw={"width_ratios": [1.6, 1]})
    ax = axes[0]
    n = 12
    divs = [d for d in range(1, n + 1) if n % d == 0]
    pos = {1: (0, 0), 2: (-1, 1), 3: (1, 1), 4: (-2, 2), 6: (0, 2), 12: (-1, 3)}
    for a in divs:
        for b in divs:
            if (
                b > a
                and b % a == 0
                and all(not (c % a == 0 and b % c == 0) for c in divs if a < c < b)
            ):
                ax.plot(*zip(pos[a], pos[b], strict=True), color=GREY, lw=1.5, zorder=1)
    for q in divs:
        x, y = pos[q]
        elems = sorted(G.zmod_generated(n, n // q))
        ax.scatter(x, y, s=2600, color="#dbe5f1", zorder=2)
        ax.text(x, y + 0.12, rf"$\langle {n // q} \rangle$, порядок {q}", ha="center", fontsize=10)
        txt = "{" + ", ".join(map(str, elems)) + "}"
        ax.text(x, y - 0.18, txt, ha="center", fontsize=7.5, color=INK)
    ax.set_xlim(-3, 2)
    ax.set_ylim(-0.6, 3.6)
    ax.axis("off")
    ax.set_title(r"підгрупи $\mathbb{Z}_{12}$ = дільники 12", fontsize=12)
    ax = axes[1]
    pos2 = {"e": (0, 0), "a": (-1, 1), "b": (0, 1), "c": (1, 1), "V": (0, 2)}
    for low in ("a", "b", "c"):
        ax.plot(*zip(pos2["e"], pos2[low], strict=True), color=GREY, lw=1.5)
        ax.plot(*zip(pos2[low], pos2["V"], strict=True), color=GREY, lw=1.5)
    labels = {
        "e": r"$\{0\}$",
        "a": r"$\langle(1,0)\rangle$",
        "b": r"$\langle(0,1)\rangle$",
        "c": r"$\langle(1,1)\rangle$",
        "V": r"$\mathbb{Z}_2\times\mathbb{Z}_2$",
    }
    for key, (x, y) in pos2.items():
        ax.scatter(x, y, s=2200, color="#f2dfd5", zorder=2)
        ax.text(x, y, labels[key], ha="center", va="center", fontsize=10)
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-0.6, 2.6)
    ax.axis("off")
    ax.set_title("група Клейна: три підгрупи порядку 2", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-landau",
    node=NODE,
    caption="Задача 1 Вінберга: найбільший порядок елемента Sₙ — функція Ландау g(n) = max НСК(p₁, …, pₛ) по розбиттях n (точки). Оцінка Вінберга e^{n/e} ≈ 1.44ⁿ (пунктир) правильна, але дуже груба: насправді ln g(n) ~ √(n ln n) (Ландау, 1903; суцільна крива). Для n = 40 g = 27 720, а e^{n/e} ≈ 2.5·10⁶.",
)
def landau(rng: np.random.Generator) -> plt.Figure:
    ns = np.arange(1, 61)
    g = [G.landau(int(n)) for n in ns]
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    ax.semilogy(ns, g, "o", color=BLUE, ms=4, label="g(n) — максимальний порядок у $S_n$")
    ax.semilogy(ns, np.exp(ns / math.e), "--", color=RUST, label=r"$e^{n/e}$ (задача 1)")
    ax.semilogy(
        ns,
        np.exp(np.sqrt(ns * np.log(ns))),
        color=GREEN,
        label=r"$e^{\sqrt{n\ln n}}$ (асимптотика Ландау)",
    )
    ax.set_xlabel("n")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-crystallographic",
    node=NODE,
    caption="До задачі 1 нотатки (кристалографічне обмеження): поворот, що переводить ґратку в себе, має в базисі ґратки цілу матрицю, тож його слід 2cos(2π/n) — ціле число. Це можливо лише для n = 1, 2, 3, 4, 6. Зліва квадратна ґратка (порядок 4), посередині гексагональна (порядок 6, як матриця A з прикладу 5), справа — спроба повернути квадратну ґратку на 2π/5: образи (руді) не потрапляють у вузли.",
)
def crystallographic(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6))
    rng_ = range(-4, 5)
    sq = np.array([(i, j) for i in rng_ for j in rng_], dtype=float)
    hexb = np.array([[1.0, 0.0], [0.5, math.sqrt(3) / 2]])
    hx = np.array([i * hexb[0] + j * hexb[1] for i in rng_ for j in rng_])
    for ax, pts, ang, ttl in (
        (axes[0], sq, math.pi / 2, "квадратна: поворот на π/2"),
        (axes[1], hx, math.pi / 3, "гексагональна: поворот на π/3"),
        (axes[2], sq, 2 * math.pi / 5, "квадратна і 2π/5: не симетрія"),
    ):
        r = G.o2(ang)
        ax.scatter(*pts.T, color=BLUE, s=22, zorder=3)
        img = pts @ r.T
        ax.scatter(*img.T, facecolors="none", edgecolors=RUST, s=70, lw=1.2, zorder=4)
        ax.set_xlim(-2.6, 2.6)
        ax.set_ylim(-2.6, 2.6)
        ax.set_aspect("equal")
        ax.axis("off")
        tr = 2 * math.cos(ang)
        ax.set_title(f"{ttl}\nслід 2cos = {tr:.3f}", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-faro",
    node=NODE,
    caption="До задачі 2 нотатки: ідеальне out-тасування колоди з 52 карт як підстановка позицій. Позиція i ↦ 2i mod 51 (верхня й нижня карти на місці). Кожен рядок — незалежний цикл (стрілка — куди переходить карта з цієї позиції за одне тасування; пунктир замикає цикл). Шість циклів довжини 8 і один довжини 2: ord = НСК(8, 2) = 8 — після восьми тасувань колода в початковому порядку. Це порядок 2 у групі (ℤ/51)*.",
)
def faro(rng: np.random.Generator) -> plt.Figure:
    p = G.faro(52)
    cycles = sorted(G.perm_cycles(p), key=lambda c: (-len(c), c))
    fig, ax = plt.subplots(figsize=(10, 5.2))
    cols = [*CYC, "#4f9aa8", "#8c8c8c"]
    for row, cyc in enumerate(cycles):
        y = -row
        col = cols[row % len(cols)]
        for k, a in enumerate(cyc):
            ax.scatter(k, y, s=380, color=col, alpha=0.25, zorder=2)
            ax.text(k, y, str(a), ha="center", va="center", fontsize=10, zorder=3)
            if k + 1 < len(cyc):
                ax.annotate(
                    "",
                    xy=(k + 0.72, y),
                    xytext=(k + 0.28, y),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.2),
                )
        ax.annotate(
            "",
            xy=(-0.05, y - 0.2),
            xytext=(len(cyc) - 0.95, y - 0.2),
            arrowprops=dict(
                arrowstyle="-|>", color=col, lw=0.9, ls="--", connectionstyle="arc3,rad=-0.12"
            ),
        )
        ax.text(len(cyc) - 0.3, y, f"довжина {len(cyc)}", va="center", fontsize=10, color=col)
    ax.set_xlim(-0.8, 9.6)
    ax.set_ylim(-len(cycles) + 0.3, 0.8)
    ax.axis("off")
    ax.set_title(
        r"out-тасування 52 карт: позиція $i \mapsto 2i$ mod 51; позиції 0 і 51 нерухомі; ord = НСК(8, 2) = 8",
        fontsize=11,
    )
    return fig


@figure(
    f"{NODE}-dh-subgroup",
    node=NODE,
    caption="До задачі 3 нотатки: (ℤ/23)* — циклічна група порядку 22 з породжувальним 5. Вершини 22-кутника — степені 5ᵏ (підписано лишок). Підгрупа порядку 11 = ⟨5²⟩ = квадрати (синій правильний 11-кутник з парних степенів) — за теоремою 2 вона єдина. Простий порядок: кожен її елемент ≠ 1 породжує всю підгрупу. Рудий відрізок — підгрупа порядку 2 {1, 22}, через яку «протікає» парність показника.",
)
def dh_subgroup(rng: np.random.Generator) -> plt.Figure:
    p, g = 23, 5
    ang = 2 * np.pi * np.arange(22) / 22
    xy = np.column_stack([np.cos(ang), np.sin(ang)])
    fig, ax = plt.subplots(figsize=(6.6, 6.6))
    _unit_circle(ax)
    ax.scatter(*xy.T, color=GREY, s=30, zorder=3)
    for k in range(22):
        ax.text(*(1.13 * xy[k]), str(pow(g, k, p)), ha="center", va="center", fontsize=9)
    sq = xy[::2]
    ax.plot(*np.vstack([sq, sq[:1]]).T, color=BLUE, lw=1.5)
    ax.scatter(*sq.T, color=BLUE, s=40, zorder=4)
    ax.plot(*np.array([xy[0], xy[11]]).T, color=RUST, lw=2.2)
    ax.scatter(*np.array([xy[0], xy[11]]).T, color=RUST, s=60, zorder=5)
    ax.set_title(r"$(\mathbb{Z}/23)^* = \langle 5\rangle$: підгрупи порядку 11 і 2", fontsize=12)
    _plain(ax, 1.25)
    return fig
