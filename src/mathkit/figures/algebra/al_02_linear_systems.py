"""Гл. 2 §1 Вінберга — системи лінійних рівнянь: прямий хід Гаусса крок за кроком (анімація
прикладу 1), три випадки геометрично (площини в ℝ³), множина розв'язків = частинний + підпростір,
елементарні матриці як перетворення площини, вибір ведучого у float, «Lights Out» над 𝔽₂,
ступінчаста структура великої матриці."""

from __future__ import annotations

from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Polygon, Rectangle

from mathkit.core import gauss as G
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.02.01"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _fmt(x) -> str:
    return (
        str(x)
        if not hasattr(x, "denominator") or x.denominator == 1
        else f"{x.numerator}/{x.denominator}"
    )


def _draw_matrix(ax, m, pivots=(), changed=None, other=None, aug=True):
    rows, cols = len(m), len(m[0])
    for i in range(rows):
        lead = G.leading_index(m[i])
        for j in range(cols):
            fc = "white"
            if lead is not None and j == lead and (i, j) in pivots:
                fc = "#a1d99b"
            elif (m[i][j] == 0 and lead is None) or (lead is not None and j < lead):
                fc = "#f2f2f2"
            if changed is not None and i == changed:
                fc = "#fdd0a2" if fc == "white" else fc
            if other is not None and i == other:
                fc = "#c6dbef" if fc == "white" else fc
            ax.add_patch(Rectangle((j, -i), 1, -1, fc=fc, ec="#999999", lw=0.6))
            ax.text(
                j + 0.5, -i - 0.5, _fmt(m[i][j]), ha="center", va="center", fontsize=13, color=INK
            )
    if aug:
        ax.plot([cols - 1, cols - 1], [0, -rows], color=INK, lw=1.4)
    ax.set(xlim=(-0.2, cols + 0.2), ylim=(-rows - 0.2, 0.2), aspect="equal")
    ax.axis("off")


def _op_text(op) -> str:
    if op is None:
        return "початкова розширена матриця"
    if op[0] == "add":
        _, i, j, c = op
        return f"до рядка {i + 1} додаємо рядок {j + 1} × ({_fmt(c)})   [тип 1, E + cE_{{{i + 1}{j + 1}}}]"
    if op[0] == "swap":
        return (
            f"переставляємо рядки {op[1] + 1} і {op[2] + 1}   [тип 2, P_{{{op[1] + 1}{op[2] + 1}}}]"
        )
    return f"рядок {op[1] + 1} множимо на {_fmt(op[2])}   [тип 3]"


EX1 = [[1, 2, 1, 0, 2], [1, 3, 2, -1, 4], [2, 1, -1, 3, -2], [2, 0, -2, 3, 1]]


@figure(
    f"{NODE}-gauss-steps",
    node=NODE,
    kind="webp",
    fps=1,
    caption="Приклади 1 і 3 Вінберга крок за кроком. Прямий хід: під ведучим елементом (зелений) обнуляємо стовпець перетвореннями типу 1 — змінюється лише рядок, до якого додаємо (помаранчевий), рядок-джерело блакитний. Ведучі стоять у стовпцях 1, 2, 4, а не 1, 2, 3 (зауваження 2). Зворотний хід доводить матрицю до зведеного вигляду, з якого загальний розв'язок x₁ = x₃ + 8, x₂ = −x₃ − 3, x₄ = −5 зчитується напряму.",
)
def gauss_steps(rng: np.random.Generator) -> FuncAnimation:
    full = G.rref(EX1)
    m = G.as_field(EX1)
    frames = [(m, None)]
    for op in full.ops:
        m = G.apply_op(m, op)
        frames.append((m, op))
    frames += [frames[-1]] * 2
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    n_forward = len(G.row_echelon(EX1).ops)

    def update(k):
        ax.clear()
        mat, op = frames[k]
        e = G.row_echelon(mat)
        piv = {(i, j) for i, j in enumerate(e.pivots)} if G.is_echelon(mat) else set()
        changed = op[1] if op is not None else None
        other = op[2] if op is not None and op[0] in ("add", "swap") else None
        _draw_matrix(ax, mat, pivots=piv, changed=changed, other=other)
        phase = "прямий хід" if 0 < k <= n_forward else ("зворотний хід" if k > n_forward else "")
        ax.set_title(f"{phase}\n{_op_text(op)}", fontsize=10)

    return FuncAnimation(fig, update, frames=len(frames), blit=False)


def _plane(ax, n, d, col, lim=3, alpha=0.25):
    n = np.asarray(n, float)
    k = int(np.argmax(np.abs(n)))
    u, v = np.meshgrid(np.linspace(-lim, lim, 2), np.linspace(-lim, lim, 2))
    idx = [i for i in range(3) if i != k]
    pts = np.zeros((3, *u.shape))
    pts[idx[0]], pts[idx[1]] = u, v
    pts[k] = (d - n[idx[0]] * u - n[idx[1]] * v) / n[k]
    ax.plot_surface(*pts, color=col, alpha=alpha, linewidth=0, shade=False)


@figure(
    f"{NODE}-three-cases",
    node=NODE,
    caption="Три принципово різні випадки ступінчастої системи (с. 52–53) для трьох рівнянь з трьома невідомими — трьох площин у ℝ³. Ліворуч r̃ = r = n = 3: одна спільна точка, розв'язок єдиний. У центрі r̃ = r = 2 < n: площини проходять через спільну пряму, одна невідома вільна. Праворуч r̃ = r + 1: попарні прямі перетину паралельні, спільної точки немає, і після виключення виходить рівняння 0 = b ≠ 0.",
)
def three_cases(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(12, 4.2))
    systems = [
        (
            "$\\tilde r = r = 3$: єдиний розв'язок",
            [[1, 0, 0], [0, 1, 0], [1, 1, 1]],
            [0.5, -0.5, 1],
        ),
        (
            "$\\tilde r = r = 2 < 3$: пряма розв'язків",
            [[1, 0, -1], [0, 1, -1], [1, 1, -2]],
            [0, 0, 0],
        ),
        ("$\\tilde r = r + 1$: несумісна", [[1, 0, -1], [0, 1, -1], [1, 1, -2]], [0, 0, 1.5]),
    ]
    for k, (title, a, b) in enumerate(systems):
        ax = fig.add_subplot(1, 3, k + 1, projection="3d")
        for row, bi, col in zip(a, b, (BLUE, RUST, GREEN), strict=True):
            _plane(ax, row, bi, col, lim=2)
        s = G.solve(a, [Fraction(x).limit_denominator() for x in b])
        if s.case == "unique":
            ax.scatter(*[float(x) for x in s.particular], color=INK, s=40, depthshade=False)
        elif s.case == "general":
            v = np.array([float(x) for x in s.kernel[0]])
            p0 = np.array([float(x) for x in s.particular])
            t = np.linspace(-1.5, 1.5, 2)
            line = p0[:, None] + v[:, None] * t
            ax.plot(*line, color=INK, lw=2.5)
        ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-2, 2), xticks=[], yticks=[], zticks=[])
        ax.set_title(f"{title}\n({s.case}: r = {s.r}, $\\tilde r$ = {s.r_ext})", fontsize=10)
        ax.view_init(22, -60 + 15 * k)
    return fig


@figure(
    f"{NODE}-affine-solutions",
    node=NODE,
    caption="Теорема 3. Розв'язки однорідного рівняння x₁ + 2x₂ − x₃ = 0 утворюють площину через початок координат — підпростір (сірий). Розв'язки рівняння x₁ + 2x₂ − x₃ = 3 — паралельна площина: будь-який один розв'язок u (червоний) плюс увесь підпростір. Різниця двох розв'язків неоднорідного рівняння (зелена стрілка) лежить у підпросторі, а їхня сума — уже ні: друга площина не підпростір.",
)
def affine_solutions(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(7, 5.4))
    ax = fig.add_subplot(projection="3d")
    n = [1, 2, -1]
    _plane(ax, n, 0, "#999999", lim=2.5, alpha=0.25)
    _plane(ax, n, 3, BLUE, lim=2.5, alpha=0.25)
    u = np.array([1.0, 1.0, 0.0])
    w = np.array([-1.0, 2.0, 0.0])  # ще один розв'язок: −1 + 4 − 0 = 3
    for v, col, lab in ((u, RUST, "u"), (w, PURPLE, "u′")):
        ax.quiver(0, 0, 0, *v, color=col, lw=2, arrow_length_ratio=0.08)
        ax.text(*(v * 1.08), lab, color=col, fontsize=12)
    ax.quiver(*u, *(w - u), color=GREEN, lw=2, arrow_length_ratio=0.1)
    ax.quiver(0, 0, 0, *(w - u), color=GREEN, lw=1.2, ls="--", arrow_length_ratio=0.1)
    ax.text(*((w - u) * 1.1), "u′ − u $\\in L_0$", color=GREEN, fontsize=10)
    ax.set(xlim=(-2.5, 2.5), ylim=(-2.5, 2.5), zlim=(-3, 4), xlabel="x₁", ylabel="x₂", zlabel="x₃")
    ax.view_init(18, -35)
    ax.set_title("L = u + L₀: зсунутий підпростір")
    return fig


@figure(
    f"{NODE}-elementary",
    node=NODE,
    caption="Елементарні матриці 2 × 2 як перетворення площини (множення зліва діє на рядки, тобто на координати). E + cE₁₂ — зсув уздовж осі x₁. P₁₂ — відбиття відносно діагоналі, що міняє координати місцями. Q₁(c) — розтяг уздовж x₁. Кожне оборотне, і обернене — елементарне того самого типу. Метод Гаусса розкладає оборотну матрицю в добуток таких «простих» рухів.",
)
def elementary(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.9))
    square = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
    letter = np.array(
        [[0.2, 0.2], [0.2, 0.8], [0.6, 0.8], [0.2, 0.8], [0.2, 0.5], [0.5, 0.5]]
    )  # «F»
    mats = [
        ("$E + 1.5E_{12}$: зсув", np.array([[1, 1.5], [0, 1]])),
        ("$P_{12}$: перестановка", np.array([[0, 1], [1, 0]])),
        ("$Q_1(2)$: розтяг", np.array([[2, 0], [0, 1]])),
    ]
    for ax, (title, u) in zip(axs, mats, strict=True):
        ax.add_patch(Polygon(square, closed=True, fc="#eeeeee", ec="#999999"))
        ax.plot(*letter.T, color="#999999", lw=2)
        ax.add_patch(Polygon(square @ u.T, closed=True, fc=BLUE, alpha=0.25, ec=BLUE))
        ax.plot(*(letter @ u.T).T, color=BLUE, lw=2.4)
        ax.axhline(0, color="#dddddd", lw=0.8)
        ax.axvline(0, color="#dddddd", lw=0.8)
        ax.set(xlim=(-0.3, 2.8), ylim=(-0.3, 1.5), aspect="equal", title=title)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-pivoting",
    node=NODE,
    caption="Над ℝ у плаваючій комі доведення теореми 1 («перший ненульовий елемент») стає небезпечним. Ліворуч: система [[ε, 1], [1, 1]] x = (1, 2), відносна похибка x₁ залежно від ε. Без вибору ведучого множник 1/ε роздуває похибку округлення, і при ε < 10⁻¹⁶ x₁ втрачається повністю. Частковий вибір (найбільший за модулем у стовпці) і метод обертань Гівенса, згаданий у Вінберга, стабільні. Праворуч: множники росту на випадкових матрицях.",
)
def pivoting(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    eps = np.logspace(-20, -1, 60)
    errs = {"без вибору": [], "частковий вибір": [], "обертання (Гівенс)": []}
    for e in eps:
        a = np.array([[e, 1.0], [1.0, 1.0]])
        b = np.array([1.0, 2.0])
        x1 = 1 / (1 - e)
        for key, x in (
            ("без вибору", G.gauss_float(a, b, pivoting=False)),
            ("частковий вибір", G.gauss_float(a, b, pivoting=True)),
            ("обертання (Гівенс)", G.givens_solve(a, b)),
        ):
            errs[key].append(max(abs(x[0] - x1) / x1, 1e-17))
    for (key, v), col in zip(errs.items(), (RUST, BLUE, GREEN), strict=True):
        ax.loglog(eps, v, color=col, lw=2, label=key)
    ax.set(xlabel="ε", ylabel="відносна похибка $x_1$", title="2 × 2 з малим ведучим")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    ns = [5, 10, 20, 40, 80]
    for piv, col, lab in ((False, RUST, "без вибору"), (True, BLUE, "частковий вибір")):
        med = [
            np.median([G.growth_factor(rng.normal(size=(n, n)), piv) for _ in range(30)])
            for n in ns
        ]
        ax.loglog(ns, med, color=col, lw=2, marker="o", label=lab)
    ax.set(xlabel="n", ylabel="медіана множника росту", title="ріст елементів під час виключення")
    ax.set_xticks(ns, [str(n) for n in ns])
    ax.minorticks_off()
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-lights-out",
    node=NODE,
    caption="Задача 2. «Lights Out» на полі 5 × 5: натискання клітинки перемикає її й чотирьох сусідів. Стан — вектор з 𝔽₂²⁵, натискання — стовпці матриці A, тож гра — система Ax = b над 𝔽₂. Тут r = 23 < 25: ядро двовимірне (чотири «тихі» комбінації нічого не змінюють), а розв'язна лише 1/4 усіх початкових станів. Ліворуч — один із розв'язків для «усе увімкнено» (15 натискань), праворуч — ненульові вектори ядра.",
)
def lights_out(rng: np.random.Generator) -> plt.Figure:
    a = G.lights_out_matrix(5, 5)
    s = G.solve(a, [1] * 25, 2)
    best = min(
        (s.general(t) for t in ((0, 0), (0, 1), (1, 0), (1, 1))),
        key=lambda x: sum(int(v) % 2 for v in x),
    )
    best = [int(v) % 2 for v in best]
    k1, k2 = ([int(v) % 2 for v in k] for k in s.kernel)
    k3 = [(x + y) % 2 for x, y in zip(k1, k2, strict=True)]
    fig, axs = plt.subplots(1, 4, figsize=(12, 3.4))
    for ax, vec, title, col in (
        (axs[0], best, f"натиснути ({sum(best)})", BLUE),
        (axs[1], k1, "ядро: $v_1$", PURPLE),
        (axs[2], k2, "ядро: $v_2$", PURPLE),
        (axs[3], k3, "ядро: $v_1+v_2$", PURPLE),
    ):
        for idx, val in enumerate(vec):
            r, c = divmod(idx, 5)
            ax.add_patch(
                Rectangle((c, -r), 0.92, -0.92, fc=col if val else "#f0f0f0", ec="#bbbbbb")
            )
        ax.set(xlim=(-0.1, 5), ylim=(-5, 0.1), aspect="equal", title=title)
        ax.axis("off")
    return fig


@figure(
    f"{NODE}-staircase",
    node=NODE,
    caption="Ступінчаста лінія великої матриці. Випадкова матриця 12 × 16 над 𝔽₅ рангу 7 (добуток 12 × 7 на 7 × 16) з кількома нульовими стовпцями після прямого ходу. Ведучі елементи (зелені) стоять у кутах сходинок, ліворуч і нижче лінії — нулі, нульові рядки в кінці. Номери j₁ < … < j_r здебільшого йдуть підряд, але нульовий стовпець або лінійна залежність стовпців дає «довгу сходинку», як у прикладі 1.",
)
def staircase(rng: np.random.Generator) -> plt.Figure:
    p = 5
    b = rng.integers(0, p, size=(12, 7))
    c = rng.integers(0, p, size=(7, 16))
    c[:, [3, 9]] = 0
    c[:, 12] = (c[:, 2] + 2 * c[:, 5]) % p
    a = (b @ c) % p
    e = G.row_echelon(a.tolist(), p)
    r = np.array(e.matrix, int)
    fig, ax = plt.subplots(figsize=(8.5, 6.2))
    ax.imshow(np.where(r != 0, 1.0, 0.0), cmap="Blues", vmin=0, vmax=2.5)
    for i in range(r.shape[0]):
        for j in range(r.shape[1]):
            ax.text(
                j,
                i,
                str(r[i, j]),
                ha="center",
                va="center",
                fontsize=8,
                color=INK if r[i, j] else "#bbbbbb",
            )
    for i, j in enumerate(e.pivots):
        ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, fc=GREEN, alpha=0.6, ec=INK))
    xs, ys = [], []
    for i, j in enumerate(e.pivots):
        xs += [j - 0.5, j - 0.5]
        ys += [i - 0.5, i + 0.5]
    xs.append(r.shape[1] - 0.5)
    ys.append(ys[-1])
    ax.plot(xs, ys, color=RUST, lw=2)
    ax.set(
        title=f"ступінчастий вигляд над GF(5): r = {e.rank}, ведучі стовпці {[j + 1 for j in e.pivots]}",
        xticks=[],
        yticks=[],
    )
    return fig
