"""Гл. 2 §2 Вінберга — базис і розмірність: компланарність (приклад 3), основна лема (три вектори
на площині), матриця переходу (дві координатні сітки), δ-функції (приклад 7), базис Бернштейна,
підрахунки над 𝔽_q і площина Фано."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from mathkit.core import bases as B
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.02.02"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _arrow(ax, p, v, col, lw=2.0, label=None, **kw):
    ax.annotate(
        "",
        xy=p + v,
        xytext=p,
        arrowprops=dict(arrowstyle="-|>", color=col, lw=lw, shrinkA=0, shrinkB=0, **kw),
    )
    if label:
        ax.text(*(p + v * 1.06), label, color=col, fontsize=12)


@figure(
    f"{NODE}-coplanar",
    node=NODE,
    caption="Приклад 3. Три геометричні вектори лінійно залежні тоді й лише тоді, коли вони компланарні. Ліворуч c лежить у площині a і b, і c = a + ½b — нетривіальна комбінація a + ½b − c = 0. Праворуч c виходить із площини: жодна комбінація, крім тривіальної, не дає нуля, і трійка — базис ℝ³ (паралелепіпед ненульового об'єму).",
)
def coplanar(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(10.5, 4.6))
    a, b = np.array([1.0, 0.2, 0.0]), np.array([0.3, 1.0, 0.0])
    for k, (c, title) in enumerate(
        (
            (a + 0.5 * b, "залежні: c = a + ½b"),
            (np.array([0.4, 0.5, 1.0]), "незалежні: базис $R^3$"),
        )
    ):
        ax = fig.add_subplot(1, 2, k + 1, projection="3d")
        u, v = np.meshgrid(np.linspace(-0.3, 1.6, 2), np.linspace(-0.3, 1.6, 2))
        pl = u[..., None] * a + v[..., None] * b
        ax.plot_surface(
            pl[..., 0], pl[..., 1], pl[..., 2], color="#cccccc", alpha=0.3, linewidth=0, shade=False
        )
        for vec, col, lab in ((a, BLUE, "a"), (b, GREEN, "b"), (c, RUST, "c")):
            ax.quiver(0, 0, 0, *vec, color=col, lw=2.2, arrow_length_ratio=0.1)
            ax.text(*(vec * 1.1), lab, color=col, fontsize=13)
        if k == 1:
            corners = np.array(
                [i * a + j * b + m * c for i in (0, 1) for j in (0, 1) for m in (0, 1)]
            )
            for i in range(8):
                for j in range(i + 1, 8):
                    if bin(i ^ j).count("1") == 1:
                        ax.plot(*np.c_[corners[i], corners[j]], color="#999999", lw=0.6)
        ax.set(xlim=(0, 1.6), ylim=(0, 1.6), zlim=(0, 1.2), xticks=[], yticks=[], zticks=[])
        ax.view_init(20, -60)
        ax.set_title(title)
    return fig


@figure(
    f"{NODE}-main-lemma",
    node=NODE,
    caption="Основна лема про лінійну залежність (пропозиція 1). Вектори b₁, b₂, b₃ виражаються через два вектори a₁, a₂ (тут — базис площини), а 3 > 2, тож вони залежні. Коефіцієнти залежності λ — ненульовий розв'язок однорідної системи 2 рівнянь з 3 невідомими (теорема 2 §1). Стрілки λ₁b₁, λ₂b₂, λ₃b₃, поставлені одна за одною, замикаються в трикутник: їхня сума — нуль.",
)
def main_lemma(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.8, 5.2))
    bs = [np.array([2.0, 1.0]), np.array([1.0, 2.0]), np.array([-1.0, 1.0])]
    lam = np.array([float(x) for x in B.dependence([tuple(int(t) for t in v) for v in bs])])
    lam = lam / lam[0]
    o = np.zeros(2)
    for v, col, lab in zip(bs, (BLUE, GREEN, PURPLE), ("$b_1$", "$b_2$", "$b_3$"), strict=True):
        _arrow(ax, o, v, col, lw=1.4, label=lab)
    p = np.array([2.5, -2.5])
    ax.text(-2.2, -3.6, "λ₁b₁ + λ₂b₂ + λ₃b₃ = 0", fontsize=11)
    for v, c, col in zip(bs, lam, (BLUE, GREEN, PURPLE), strict=True):
        _arrow(ax, p, c * v, col, lw=2.2)
        p = p + c * v
    ax.text(-2.2, -3.0, "λ = (" + ", ".join(f"{c:g}" for c in lam) + ")", fontsize=11)
    ax.axhline(0, color="#eeeeee", lw=0.8)
    ax.axvline(0, color="#eeeeee", lw=0.8)
    ax.set(
        aspect="equal",
        xlim=(-2.5, 5.5),
        ylim=(-4.2, 2.5),
        title="m = 3 векторів у просторі розмірності n = 2",
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-change-of-basis",
    node=NODE,
    caption="Матриця переходу і формула (9) X = CX′. Сірі лінії — координатна сітка базису e = (e₁, e₂), сині — базису e′ = (e′₁, e′₂) = (e₁, e₂)C. Стовпці C — координати нових базисних векторів у старому базисі. Точка x має координати X = (2.5, 2) у старому базисі й X′ = C⁻¹X у новому. Координати перетворюються «оберненим» способом до базисних векторів (контраваріантність).",
)
def change_of_basis(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.6, 5.6))
    c = np.array([[1.0, 0.5], [0.5, 1.5]])
    e1, e2 = c[:, 0], c[:, 1]
    for t in np.arange(-3, 4):
        ax.plot([t, t], [-3, 4], color="#dddddd", lw=0.8)
        ax.plot([-3, 4], [t, t], color="#dddddd", lw=0.8)
        s = np.linspace(-6, 6, 2)
        ax.plot(*(t * e1[:, None] + s * e2[:, None]), color=BLUE, lw=0.6, alpha=0.5)
        ax.plot(*(t * e2[:, None] + s * e1[:, None]), color=BLUE, lw=0.6, alpha=0.5)
    o = np.zeros(2)
    _arrow(ax, o, np.array([1.0, 0]), INK, label="$e_1$")
    _arrow(ax, o, np.array([0, 1.0]), INK, label="$e_2$")
    _arrow(ax, o, e1, BLUE, lw=2.4, label="$e'_1$")
    _arrow(ax, o, e2, BLUE, lw=2.4, label="$e'_2$")
    x = np.array([2.5, 2.0])
    xp = np.linalg.solve(c, x)
    ax.scatter(*x, color=RUST, s=50, zorder=5)
    ax.plot([0, xp[0] * e1[0], x[0]], [0, xp[0] * e1[1], x[1]], color=RUST, lw=1, ls="--")
    ax.text(
        x[0] + 0.1,
        x[1] - 0.35,
        f"X = (2.5, 2)\nX′ = ({xp[0]:.2f}, {xp[1]:.2f})",
        color=RUST,
        fontsize=10,
    )
    ax.set(aspect="equal", xlim=(-1, 3.5), ylim=(-1, 3), title="C = [[1, 0.5], [0.5, 1.5]]")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-delta-basis",
    node=NODE,
    caption="Приклад 7. Простір F(X, K) функцій на скінченній множині X з n елементів має базис з δ-функцій δ_a (одиниця в точці a, нуль деінде), і dim F(X, K) = n. Будь-яка функція — єдина комбінація φ = Σ φ(a)δ_a: її координати — це просто її значення. Саме так зберігаються «функції» в комп'ютері: вектор значень на сітці. Для нескінченної X є скільки завгодно незалежних δ-функцій, тож простір нескінченновимірний.",
)
def delta_basis(rng: np.random.Generator) -> plt.Figure:
    xs = np.arange(6)
    phi = np.array([1.5, -0.5, 2.0, 0.8, -1.2, 0.4])
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw={"width_ratios": [1.4, 1]})
    ax = axs[0]
    for k, (a, val) in enumerate(zip(xs, phi, strict=True)):
        ax.vlines(a, 0, val, color=PALETTE[k % 5], lw=3)
        ax.scatter(a, val, color=PALETTE[k % 5], s=40, zorder=5)
        ax.text(a, val + (0.15 if val > 0 else -0.35), f"{val:g}·δ_{a}", ha="center", fontsize=9)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.set(xticks=xs, xlabel="$a \\in X$", title="φ = Σ φ(a) δ_a")
    _spines(ax)
    ax = axs[1]
    im = np.eye(6)
    ax.imshow(im, cmap="Greys", vmin=0, vmax=1.6)
    ax.set(xticks=xs, yticks=xs, xlabel="x", ylabel="δ_a", title="δ_a(x): одинична матриця")
    return fig


@figure(
    f"{NODE}-bernstein",
    node=NODE,
    caption="Інший базис того самого простору многочленів степеня ≤ 3 — базис Бернштейна B_{k,3}(t) = C(3,k)tᵏ(1 − t)³⁻ᵏ. Матриця переходу від мономів C = monomial_to_bernstein(3) нижня трикутна, тож оборотна. Ліворуч — базисні функції, їхня сума тотожно дорівнює 1. Праворуч — та сама крива Безьє: координати в базисі Бернштейна (контрольні точки) мають геометричний сенс, а в мономах — ні. Тому графіка зберігає криві саме так.",
)
def bernstein(rng: np.random.Generator) -> plt.Figure:
    t = np.linspace(0, 1, 300)
    c = B.monomial_to_bernstein(3)
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    total = np.zeros_like(t)
    for k in range(4):
        vals = sum(float(c[j][k]) * t**j for j in range(4))
        total += vals
        ax.plot(t, vals, color=PALETTE[k], lw=2, label=f"$B_{{{k},3}}$")
    ax.plot(t, total, color=INK, lw=1, ls="--", label="сума = 1")
    ax.legend(frameon=False, ncol=3, fontsize=9)
    ax.set(xlabel="t", title="базис Бернштейна")
    _spines(ax)
    ax = axs[1]
    pts = np.array([[0, 0], [0.4, 1.2], [1.4, 1.3], [1.8, 0.2]])
    curve = sum(np.outer(sum(float(c[j][k]) * t**j for j in range(4)), pts[k]) for k in range(4))
    ax.plot(*pts.T, color="#bbbbbb", lw=1, marker="o", ms=6)
    ax.plot(*curve.T, color=BLUE, lw=2.4)
    for k, pt in enumerate(pts):
        ax.text(pt[0] + 0.04, pt[1] + 0.04, f"$P_{k}$", fontsize=11)
    ax.set(aspect="equal", title="крива Безьє: координати = контрольні точки")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-finite-fields",
    node=NODE,
    caption="Задачі 1, 3, 4 Вінберга. Над полем з q елементів n-вимірний простір має qⁿ векторів, а впорядкованих базисів |GL_n(𝔽_q)| = (qⁿ − 1)(qⁿ − q)⋯(qⁿ − qⁿ⁻¹): кожен наступний вектор — будь-який поза оболонкою попередніх. Ліворуч — імовірність того, що випадкова n × n матриця оборотна. Вона швидко прямує до Π(1 − q⁻ⁱ), над 𝔽₂ це ≈ 0.289. Праворуч — кількість k-вимірних підпросторів 𝔽₂ⁿ (гауссові біноміальні коефіцієнти), симетрична по k ↔ n − k.",
)
def finite_fields(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    ns = np.arange(1, 13)
    for q, col in ((2, BLUE), (3, GREEN), (5, RUST)):
        ax.plot(
            ns,
            [B.invertible_probability(n, q) for n in ns],
            color=col,
            lw=2,
            marker="o",
            ms=4,
            label=f"q = {q}",
        )
        ax.axhline(B.invertible_probability(200, q), color=col, lw=0.6, ls=":")
    sims = [
        np.mean(
            [
                abs(round(np.linalg.det(rng.integers(0, 2, size=(n, n)).astype(float)))) % 2
                for _ in range(400)
            ]
        )
        for n in ns
    ]
    ax.scatter(ns, sims, color=BLUE, marker="x", s=30, label="симуляція, q = 2")
    ax.set(xlabel="n", ylabel="P(оборотна)", ylim=(0, 1), title="$|GL_n(F_q)|\\,/\\,q^{n^2}$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[1]
    for n, col in ((4, GREEN), (6, BLUE), (8, PURPLE)):
        ks = np.arange(n + 1)
        ax.semilogy(
            ks,
            [B.gaussian_binomial(n, int(k), 2) for k in ks],
            color=col,
            lw=2,
            marker="o",
            ms=4,
            label=f"n = {n}",
        )
    ax.set(xlabel="k", ylabel="кількість підпросторів", title="k-вимірні підпростори в $F_2^n$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-fano",
    node=NODE,
    caption="Простір 𝔽₂³: 8 векторів, 7 ненульових. Кожен одновимірний підпростір {0, v} — «точка», кожен двовимірний (4 вектори) — «пряма». Їх по 7, і разом вони утворюють площину Фано: кожні дві прямі перетинаються рівно в одній точці (два двовимірні підпростори 3-вимірного простору перетинаються по одновимірному — теорема 4 і формула розмірності з §02.03). Коло — пряма {011, 101, 110}.",
)
def fano(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6, 5.6))
    r3 = np.sqrt(3)
    pos = {
        (1, 0, 0): (-1, 0),
        (0, 1, 0): (1, 0),
        (0, 0, 1): (0, r3),
        (1, 1, 0): (0, 0),
        (0, 1, 1): (0.5, r3 / 2),
        (1, 0, 1): (-0.5, r3 / 2),
        (1, 1, 1): (0, r3 / 3),
    }
    lines = B.subspaces_brute(3, 2, 2)
    cols = [BLUE, GREEN, RUST, PURPLE, GOLD, "#888888", INK]
    for line, col in zip(sorted(lines, key=sorted), cols, strict=True):
        pts = [v for v in line if any(v)]
        xy = np.array([pos[v] for v in pts])
        if {(0, 1, 1), (1, 0, 1), (1, 1, 0)} == set(pts):
            t = np.linspace(0, 2 * np.pi, 200)
            ax.plot(r3 / 3 * np.cos(t), r3 / 3 + r3 / 3 * np.sin(t) - 0.0, color=col, lw=2)
        else:
            order = np.argsort(xy[:, 0] + 1e-3 * xy[:, 1])
            ax.plot(*xy[order].T, color=col, lw=2)
    for v, (x, y) in pos.items():
        ax.scatter(x, y, s=260, color="white", edgecolor=INK, zorder=5)
        ax.text(x, y, "".join(map(str, v)), ha="center", va="center", fontsize=8, zorder=6)
    ax.set(
        aspect="equal",
        xlim=(-1.3, 1.3),
        ylim=(-0.3, 2.0),
        title="площина Фано = підпростори $F_2^3$",
    )
    ax.axis("off")
    return fig
