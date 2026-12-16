"""Гл. 3 §8 Вінберга — симетричні многочлени: знак Вандермонда (камери Вейля), лема 2 і діаграми
Юнга, кроки алгоритму теореми 1, кубічна резольвента (приклад 8), тотожності Ньютона."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

from mathkit.core import mvpoly as M
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.08"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _sigma_label(ls, c=1) -> str:
    parts = []
    for i, li in enumerate(ls):
        if li == 1:
            parts.append(rf"\sigma_{i + 1}")
        elif li > 1:
            parts.append(rf"\sigma_{i + 1}^{li}")
    body = "".join(parts) or "1"
    coef = "" if c == 1 else ("-" if c == -1 else f"{c}")
    return f"${coef}{body}$"


def _young(ax, k, x0, y0, s=0.32):
    """Діаграма Юнга: рядок i має k_i клітинок; стовпці висоти j ↔ множники σ_j."""
    ls = M.lemma2_exponents(k)
    col_h = [sum(1 for ki in k if ki > c) for c in range(k[0])]
    for i, ki in enumerate(k):
        for c in range(ki):
            ax.add_patch(
                Rectangle(
                    (x0 + c * s, y0 - (i + 1) * s),
                    s,
                    s,
                    fc=PALETTE[(col_h[c] - 1) % 5],
                    ec="white",
                    lw=1.5,
                    alpha=0.8,
                )
            )
    return ls


@figure(
    f"{NODE}-vandermonde",
    node=NODE,
    caption="Приклад 3 для n = 3 у площині x₁ + x₂ + x₃ = 0. Прямі xᵢ = xⱼ ділять її на 6 камер — по одній на кожну впорядкованість x_{π(1)} < x_{π(2)} < x_{π(3)}. Ліворуч знак V = (x₂ − x₁)(x₃ − x₁)(x₃ − x₂): перехід через стінку — транспозиція двох змінних — міняє знак. Тож V антисиметричний і не симетричний. Праворуч V² ≥ 0 — симетричний; він зануляється рівно на стінках, тобто там, де є кратний корінь (дискримінант, §03.09).",
)
def vandermonde(rng: np.random.Generator) -> plt.Figure:
    e1 = np.array([1, -1, 0]) / np.sqrt(2)
    e2 = np.array([1, 1, -2]) / np.sqrt(6)
    u, v = np.meshgrid(np.linspace(-2, 2, 400), np.linspace(-2, 2, 400))
    X = u[..., None] * e1 + v[..., None] * e2
    x1, x2, x3 = X[..., 0], X[..., 1], X[..., 2]
    V = (x2 - x1) * (x3 - x1) * (x3 - x2)
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    for ax, Z, title, cmap in (
        (
            axes[0],
            np.sign(V),
            "sign V",
            plt.matplotlib.colors.ListedColormap([RUST, "white", BLUE]),
        ),
        (axes[1], np.abs(V) ** (2 / 3), "$V^2$ (шкала $|V|^{2/3}$)", "Blues"),
    ):
        ax.pcolormesh(u, v, Z, cmap=cmap, shading="auto", alpha=0.6, rasterized=True)
        for i, j in itertools.combinations(range(3), 2):
            d = np.zeros(3)
            d[i], d[j] = 1, 1
            d[3 - i - j] = -2  # напрямок стінки xᵢ = xⱼ у площині σ₁ = 0
            a, b = d @ e1, d @ e2
            t = np.linspace(-3, 3, 2)
            ax.plot(a * t, b * t, color=INK, lw=1)
            rr = 1.75 / np.hypot(a, b)
            box = {"fc": "white", "ec": "none", "alpha": 0.8}
            ax.text(a * rr, b * rr, f"$x_{i + 1}=x_{j + 1}$", fontsize=9, ha="center", bbox=box)
        ax.set(xlim=(-2, 2), ylim=(-2, 2), aspect="equal", title=title, xticks=[], yticks=[])
    for ang in range(6):
        th = ang * np.pi / 3
        p = 1.1 * np.array([np.cos(th), np.sin(th)])
        pt = p[0] * e1 + p[1] * e2
        order = "<".join(f"x{i + 1}" for i in np.argsort(pt))
        axes[0].text(
            *p,
            order.replace("x", "$x_").replace("<", "$<") + "$",
            ha="center",
            va="center",
            fontsize=9,
            bbox={"fc": "white", "ec": "none", "alpha": 0.8},
        )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-young",
    node=NODE,
    caption="Лема 2 і приклад 7 мовою діаграм Юнга. Набір показників k₁ ≥ k₂ ≥ … ≥ kₙ — це діаграма, де в i-му рядку kᵢ клітинок. Стовпець висоти j — це множник σⱼ, бо старший член σⱼ дорівнює x₁x₂…xⱼ. Тому lⱼ = kⱼ − kⱼ₊₁ — кількість стовпців висоти j, як у (17). Три діаграми — кандидати прикладу 7 у лексикографічному спаданні; колір стовпця кодує σⱼ.",
)
def young(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 3.6))
    cands = M.candidate_exponents((3, 1, 1, 1), 6)
    for i, k in enumerate(cands):
        x0 = i * 3.4
        ls = _young(ax, k, x0, 0)
        ax.text(x0, 0.35, f"k = {k}", fontsize=10)
        ax.text(x0, -1.75, _sigma_label(ls), fontsize=14)
    for j in range(4):
        ax.add_patch(Rectangle((10.6, -0.3 - j * 0.35), 0.25, 0.25, fc=PALETTE[j % 5], alpha=0.8))
        ax.text(10.95, -0.2 - j * 0.35, rf"$\sigma_{j + 1}$", fontsize=10, va="center")
    ax.set(xlim=(-0.3, 11.8), ylim=(-2.0, 0.7), aspect="equal")
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-algorithm",
    node=NODE,
    caption="Алгоритм доведення теореми 1 на дискримінанті V² кубічного (n = 3). На кожному кроці беремо старший член залишку (діаграма Юнга) і віднімаємо σ-одночлен з тим самим старшим членом, коефіцієнт — під діаграмою. Старші члени строго спадають лексикографічно і мають показники ≤ k₁ = 4. Тому процес обривається, тут за 5 кроків: V² = σ₁²σ₂² − 4σ₁³σ₃ − 4σ₂³ + 18σ₁σ₂σ₃ − 27σ₃².",
)
def algorithm(rng: np.random.Generator) -> plt.Figure:
    V = M.vandermonde(3)
    trace: list = []
    M.to_elementary(M.mv_mul(V, V), 3, trace)
    fig, ax = plt.subplots(figsize=(11, 3.4))
    for i, (k, ls, c) in enumerate(trace):
        x0 = i * 2.3
        _young(ax, k, x0, 0, s=0.36)
        ax.text(x0, 0.3, f"$u_{i + 1}$: {k}", fontsize=9)
        ax.text(x0, -1.55, _sigma_label(ls, c), fontsize=13)
        if i:
            ax.annotate(
                "",
                xy=(x0 - 0.25, -0.5),
                xytext=(x0 - 0.75, -0.5),
                arrowprops={"arrowstyle": "->", "color": "#999999"},
            )
    ax.set(xlim=(-0.2, 11.3), ylim=(-1.9, 0.6), aspect="equal")
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-resolvent",
    node=NODE,
    caption="Приклад 8: кубічна резольвента рівняння x⁴ − 3x² + x − 1 = 0. Ліворуч — його корені c₁…c₄ у ℂ і три розбиття чотирьох коренів на пари: {12|34}, {13|24}, {14|23}. Кожному розбиттю відповідає d = cᵢcⱼ + cₖcₗ; перестановки коренів лише переставляють розбиття. Праворуч — числа d₁, d₂, d₃ (точки) збігаються з коренями резольвенти y³ − py² − 4ry + (4pr − q²) (хрестики), знайденими лише з коефіцієнтів.",
)
def resolvent(rng: np.random.Generator) -> plt.Figure:
    p, q, r = -3.0, 1.0, -1.0
    c = np.roots([1, 0, p, q, r])
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))
    ax = axes[0]
    pairs = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    for (a, b), col in zip(pairs, (BLUE, GREEN, RUST), strict=True):
        for i, j in (a, b):
            ax.plot([c[i].real, c[j].real], [c[i].imag, c[j].imag], color=col, lw=2.5, alpha=0.7)
    for i, z in enumerate(c):
        ax.plot(z.real, z.imag, "o", color=INK, ms=8)
        ax.text(z.real + 0.06, z.imag + 0.08, f"$c_{i + 1}$", fontsize=12)
    ax.set(
        aspect="equal",
        title="корені й три розбиття на пари",
        xlabel="Re",
        ylabel="Im",
        ylim=(-1.1, 1.1),
    )
    _spines(ax)
    ax = axes[1]
    d = [c[a[0]] * c[a[1]] + c[b[0]] * c[b[1]] for a, b in pairs]
    res = np.roots(M.cubic_resolvent(p, q, r)[::-1])
    for di, col, lab in zip(d, (BLUE, GREEN, RUST), ("$d_1$", "$d_2$", "$d_3$"), strict=True):
        ax.plot(di.real, di.imag, "o", color=col, ms=12, alpha=0.7)
        ax.text(di.real + 0.15, di.imag + 0.15, lab, fontsize=12, color=col)
    ax.plot(res.real, res.imag, "x", color=INK, ms=10, mew=2, label="корені резольвенти")
    lim = max(1.0, 1.4 * max(abs(z.imag) for z in d))
    ax.set(ylim=(-lim, lim), title="$y^3-py^2-4ry+(4pr-q^2)$", xlabel="Re", ylabel="Im")
    ax.legend(frameon=False, loc="lower left")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-newton",
    node=NODE,
    caption="Задача 3: тотожності Ньютона. Сліди tr Aᵏ — це степеневі суми sₖ власних чисел. За тотожностями з них виходять σₖ, тобто коефіцієнти характеристичного многочлена (метод Левер'є). Ліворуч для випадкової 8×8 матриці: власні числа (кола) і корені многочлена, відновленого зі слідів (хрестики), збігаються. Праворуч — ціна обхідного шляху в арифметиці з рухомою комою. Беремо симетричну n×n матрицю з власними числами, рівномірно розкладеними по [−1, 1]. Коефіцієнти зі слідів виходять точно (похибка ~10⁻¹⁵), а корені з коефіцієнтів — з похибкою, що росте експоненційно з n. Це ефект Вілкінсона з §03.04: власні числа рахують QR-алгоритмом, а не через характеристичний многочлен.",
)
def newton(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4))
    ax = axes[0]
    A = rng.normal(size=(8, 8))
    s = [np.trace(np.linalg.matrix_power(A, k)) for k in range(1, 9)]
    e = M.newton_elementary(s, 8)
    char = [1] + [(-1) ** k * e[k - 1] for k in range(1, 9)]
    ev = np.linalg.eigvals(A)
    ax.plot(ev.real, ev.imag, "o", mfc="none", mec=BLUE, ms=12, mew=2, label="власні числа A")
    rt = np.roots(char)
    ax.plot(rt.real, rt.imag, "x", color=RUST, ms=9, mew=2, label="корені з tr $A^k$")
    ax.set(aspect="equal", xlabel="Re", ylabel="Im")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axes[1]
    ns = range(4, 29, 2)
    errs = []
    for n in ns:
        e_n = []
        for _ in range(5):
            Q, _ = np.linalg.qr(rng.normal(size=(n, n)))
            lam = np.linspace(-1, 1, n) + 0.05
            B = Q @ np.diag(lam) @ Q.T
            s = [np.trace(np.linalg.matrix_power(B, k)) for k in range(1, n + 1)]
            ee = M.newton_elementary(s, n)
            c1 = np.array([1] + [(-1) ** k * ee[k - 1] for k in range(1, n + 1)])
            e_n.append(np.max(np.abs(np.sort(np.roots(c1).real) - np.sort(lam))))
        errs.append(np.median(e_n))
    ax.semilogy(list(ns), errs, "o-", color=RUST)
    ax.set(xlabel="n", ylabel="похибка власних чисел через корені")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-pairings",
    node=NODE,
    caption="Задача 1 і приклад 4. Чотири змінні — вершини квадрата; три розбиття на пари {12|34}, {13|24}, {14|23} — це множники L₁, L₂, L₃ (і h₁, h₂, h₃). Кожен рядок показує, куди транспозиція переводить розбиття, і знак, який з'являється у L (пара з x₁ має знак «+»). Транспозиції переставляють розбиття і міняють знак рівно двом L або жодному, тож добуток L₁L₂L₃ не змінюється. Так виникає гомоморфізм S₄ → S₃.",
)
def pairings(rng: np.random.Generator) -> plt.Figure:
    pos = {0: (0, 1), 1: (1, 1), 2: (1, 0), 3: (0, 0)}
    parts = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    cols = (BLUE, GREEN, RUST)

    def draw(ax, x0, y0, part, col, sign=None):
        for a, b in part:
            (xa, ya), (xb, yb) = pos[a], pos[b]
            ax.plot([x0 + xa * 0.8, x0 + xb * 0.8], [y0 + ya * 0.8, y0 + yb * 0.8], color=col, lw=3)
        for i, (x, y) in pos.items():
            ax.plot(x0 + x * 0.8, y0 + y * 0.8, "o", color=INK, ms=5)
            ax.text(
                x0 + x * 0.8 + (0.08 if x else -0.18), y0 + y * 0.8 + 0.05, str(i + 1), fontsize=8
            )
        if sign is not None:
            ax.text(x0 + 0.4, y0 - 0.35, sign, ha="center", fontsize=12)

    def L(part):  # коефіцієнти L для розбиття: «+» у парі з 1
        a = next(p for p in part if 0 in p)
        return np.array([1 if i in a else -1 for i in range(4)])

    fig, ax = plt.subplots(figsize=(9, 6.4))
    for j, (part, col) in enumerate(zip(parts, cols, strict=True)):
        draw(ax, 2 + j * 2, 4.2, part, col)
        ax.text(2.4 + j * 2, 5.3, f"$L_{j + 1}$", ha="center", fontsize=13)
    for r, (a, b) in enumerate(((0, 1), (1, 2), (2, 3))):
        y = 2.8 - r * 1.5
        ax.text(0.2, y + 0.4, f"({a + 1} {b + 1})", fontsize=13)
        perm = list(range(4))
        perm[a], perm[b] = b, a
        for j, part in enumerate(parts):
            img = tuple(tuple(sorted(perm[i] for i in p)) for p in part)
            k = next(
                t for t, q in enumerate(parts) if set(map(frozenset, q)) == set(map(frozenset, img))
            )
            v = L(part)[np.argsort(perm)]  # L після підстановки x_i ↦ x_{perm(i)}
            sgn = "+" if np.array_equal(v, L(parts[k])) else "−"
            draw(ax, 2 + j * 2, y, parts[k], cols[k], f"{sgn}$L_{k + 1}$")
    ax.set(xlim=(0, 7.2), ylim=(-0.4, 5.6))
    ax.set_aspect("equal")
    ax.axis("off")
    return fig
