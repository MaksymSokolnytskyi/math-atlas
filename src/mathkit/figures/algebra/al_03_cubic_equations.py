"""Гл. 3 §9 Вінберга — кубічні рівняння: знак дискримінанта, площина (p, q) і касп, формула Кардано
в ℂ (приклад 2), тригонометричний розв'язок, D квартики = D резольвенти."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import polynomials as P
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.09"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-cases",
    node=NODE,
    caption="Знак дискримінанта для степенів 2 і 3. Угорі — графік, унизу — корені в ℂ. D > 0: усі корені дійсні й різні. D = 0: кратний корінь (графік дотикається осі). D < 0: є пара спряжених уявних коренів; для неї (c − c̄)² — квадрат чисто уявного числа, тобто від'ємний. Для степеня 3 кожен рядок з D = a₀⁴Π(cᵢ − cⱼ)² показує те саме.",
)
def cases(rng: np.random.Generator) -> plt.Figure:
    examples = [
        ("$x^2-1$", [-1, 0, 1]),
        ("$x^2$", [0, 0, 1]),
        ("$x^2+1$", [1, 0, 1]),
        ("$x^3-x$", [0, -1, 0, 1]),
        ("$x^3-x^2$", [0, 0, -1, 1]),
        ("$x^3+x$", [0, 1, 0, 1]),
    ]
    fig, axes = plt.subplots(2, 6, figsize=(13, 4.6), gridspec_kw={"height_ratios": [1.2, 1]})
    x = np.linspace(-1.8, 1.8, 300)
    for j, (lab, f) in enumerate(examples):
        D = P.discriminant(f)
        col = BLUE if D > 0 else (GOLD if D == 0 else RUST)
        ax = axes[0, j]
        ax.plot(x, [float(P.evaluate(f, t)) for t in x], color=col, lw=2)
        ax.axhline(0, color="#bbbbbb", lw=0.8)
        ax.set(ylim=(-2, 3), title=f"{lab}\nD = {D}", xticks=[], yticks=[])
        _spines(ax)
        ax = axes[1, j]
        r = np.roots([float(c) for c in reversed(f)])
        ax.axhline(0, color="#dddddd", lw=0.8)
        ax.axvline(0, color="#dddddd", lw=0.8)
        ax.plot(r.real, r.imag, "o", color=col, ms=8, alpha=0.8)
        ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), aspect="equal", xticks=[], yticks=[])
        for s in ax.spines.values():
            s.set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-pq-plane",
    node=NODE,
    caption="Неповний кубічний многочлен x³ + px + q — точка площини (p, q). Крива D = −4p³ − 27q² = 0 (касп, напівкубічна парабола) відділяє область трьох дійсних коренів (D > 0, синя) від області одного (D < 0). На самій кривій є кратний корінь, у вістрі (0, 0) — потрійний. Червона точка — приклад 1: (−4,33; 3,468) майже на кривій (D = 0,0013), тож два корені майже злилися: 1,2 і 1,2028. Врізки — графіки в трьох характерних точках.",
)
def pq_plane(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 5.6))
    p, q = np.meshgrid(np.linspace(-6, 2, 400), np.linspace(-5, 5, 400))
    D = -4 * p**3 - 27 * q**2
    ax.contourf(p, q, D > 0, levels=[0.5, 1.5], colors=[BLUE], alpha=0.2)
    t = np.linspace(0, 6, 300)
    ax.plot(-t, 2 * (t / 3) ** 1.5, color=INK, lw=1.5)
    ax.plot(-t, -2 * (t / 3) ** 1.5, color=INK, lw=1.5)
    ax.plot(-4.33, 3.468, "o", color=RUST, ms=8)
    ax.annotate("приклад 1", xy=(-4.33, 3.468), xytext=(-5.8, 4.4), arrowprops={"arrowstyle": "->"})
    ax.text(-4.5, 0, "D > 0: 3 корені", color=BLUE, fontsize=12)
    ax.text(0.2, 2.5, "D < 0: 1 корінь", color=RUST, fontsize=12)
    ax.set(xlabel="p", ylabel="q", xlim=(-6, 2), ylim=(-5, 5))
    _spines(ax)
    for (pp, qq), pos in zip(
        ((-3, 0.5), (-3, 2), (1, 1)), ((0.08, 0.06), (0.37, 0.70), (0.78, 0.08)), strict=True
    ):
        ins = ax.inset_axes([pos[0], pos[1], 0.18, 0.2])
        xs = np.linspace(-2.6, 2.6, 200)
        ins.plot(xs, xs**3 + pp * xs + qq, color=INK, lw=1.2)
        ins.axhline(0, color="#bbbbbb", lw=0.7)
        ins.set(ylim=(-6, 6), xticks=[], yticks=[])
        ins.set_title(f"p={pp}, q={qq}", fontsize=8)
        ax.plot(pp, qq, "s", color=INK, ms=4)
    return fig


@figure(
    f"{NODE}-cusp-surface",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Поверхня x³ + px + q = 0 у просторі (p, q, x): над кожною точкою (p, q) стільки її аркушів, скільки дійсних коренів. Поверхня складається в «зморшку» (катастрофа збірки, *cusp catastrophe*). Її контур при проєкції на площину (p, q) — крива D = 0 (червона). Камера обертається: зі статичного ракурсу не видно, що над областю D > 0 лежать рівно три аркуші.",
)
def cusp_surface(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(5.4, 5.0))
    ax = fig.add_subplot(projection="3d")
    x, p = np.meshgrid(np.linspace(-2.2, 2.2, 50), np.linspace(-4, 1.5, 50))
    q = -(x**3) - p * x
    mask = np.abs(q) > 5
    q = np.where(mask, np.nan, q)
    ax.plot_surface(p, q, x, color=BLUE, alpha=0.45, lw=0)
    t = np.linspace(0, 4, 100)
    xs = np.sqrt(t / 3)
    for s in (1, -1):
        ax.plot(-t, s * 2 * (t / 3) ** 1.5, -s * xs, color=RUST, lw=2.5)  # складка
        ax.plot(-t, s * 2 * (t / 3) ** 1.5, np.full_like(t, -2.2), color=RUST, lw=1.2, ls="--")
    ax.set(xlabel="p", ylabel="q", zlabel="x", zlim=(-2.2, 2.2))
    ax.view_init(elev=22, azim=-55)
    return spin(fig, frames=48)


@figure(
    f"{NODE}-cardano",
    node=NODE,
    caption="Формула Кардано в ℂ для x³ − 3x + 1 (D = 81 > 0, *casus irreducibilis*, зауваження 4). Під квадратним коренем −3/4 < 0, тож u³ = −1/2 + i√3/2 і v³ = ū³ — спряжені точки на одиничному колі (хрестики). Кожна має три кубічні корені: u (заповнені) і v (порожні). Умова d₁d₂ = −3p, тобто uv = 1, в'яже кожне u зі спряженим v (однаковий колір). Сума спряжених — подвоєна дійсна частина: корені 2cos 40° ≈ 1,532, 2cos 160° ≈ −1,879 і 2cos 280° ≈ 0,347 (ромби). У прикладі 2 Вінберга картина та сама, але u³ майже дійсне, і дві пари майже злипаються.",
)
def cardano(rng: np.random.Generator) -> plt.Figure:
    p, q = -3.0, 1.0
    disc = complex(p**3 / 27 + q**2 / 4)
    u3 = -q / 2 + np.sqrt(disc)
    v3 = np.conj(u3)
    w = np.exp(2j * np.pi / 3)
    u = u3 ** (1 / 3) * w ** np.arange(3)
    v = -p / (3 * u)
    fig, ax = plt.subplots(figsize=(7, 6))
    t = np.linspace(0, 2 * np.pi, 200)
    rr = abs(u3) ** (1 / 3)
    ax.plot(rr * np.cos(t), rr * np.sin(t), color="#dddddd")
    ax.plot([u3.real, v3.real], [u3.imag, v3.imag], "x", color=INK, ms=10, mew=2)
    ax.text(u3.real - 0.1, u3.imag + 0.12, "$u^3$", fontsize=11)
    ax.text(v3.real - 0.1, v3.imag - 0.22, "$v^3$", fontsize=11)
    for k, col in zip(range(3), (BLUE, GREEN, RUST), strict=True):
        ax.plot(u[k].real, u[k].imag, "o", color=col, ms=9)
        ax.plot(v[k].real, v[k].imag, "o", mfc="white", mec=col, mew=2, ms=9)
        ax.plot([u[k].real, v[k].real], [u[k].imag, v[k].imag], color=col, lw=1, ls=":")
        c = (u[k] + v[k]).real
        ax.plot(c, 0, "D", color=col, ms=9)
        ax.annotate(
            f"{c:.4f}", xy=(c, 0), xytext=(c, -0.35 - 0.2 * k), color=col, ha="center", fontsize=10
        )
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.axvline(0, color="#bbbbbb", lw=0.8)
    ax.set(aspect="equal", xlim=(-2.2, 1.9), ylim=(-1.4, 1.4), xlabel="Re", ylabel="Im")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-trig",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Задача 2: тригонометрична формула. При p < 0 і D ≥ 0 корені x³ + px + q — проєкції на дійсну вісь вершин правильного трикутника, вписаного в коло радіуса 2√(−p/3). Тут p = −3, а q пробігає [−2, 2]: трикутник повертається на θ/3, де cos θ = −q/2. На межах q = ±2 (D = 0) дві вершини проєктуються в одну точку — кратний корінь. Праворуч — графік x³ − 3x + q з тими самими коренями.",
)
def trig(rng: np.random.Generator) -> FuncAnimation:
    p = -3.0
    R = 2 * np.sqrt(-p / 3)
    qs = 1.999 * np.sin(np.linspace(0, 2 * np.pi, 72))
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
    ax, bx = axes
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(R * np.cos(t), R * np.sin(t), color="#dddddd")
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    (tri,) = ax.plot([], [], color=BLUE, lw=2)
    dots = [ax.plot([], [], "o", color=c, ms=8)[0] for c in (BLUE, GREEN, RUST)]
    drops = [ax.plot([], [], ls=":", color=c)[0] for c in (BLUE, GREEN, RUST)]
    marks = [ax.plot([], [], "D", color=c, ms=7)[0] for c in (BLUE, GREEN, RUST)]
    ax.set(xlim=(-2.4, 2.4), ylim=(-2.4, 2.4), aspect="equal", xticks=[-2, -1, 0, 1, 2], yticks=[])
    _spines(ax)
    xs = np.linspace(-2.4, 2.4, 300)
    (graph,) = bx.plot([], [], color=INK, lw=1.8)
    bx.axhline(0, color="#bbbbbb", lw=0.8)
    rmarks = [bx.plot([], [], "D", color=c, ms=7)[0] for c in (BLUE, GREEN, RUST)]
    title = bx.set_title("")
    bx.set(xlim=(-2.4, 2.4), ylim=(-5, 5))
    _spines(bx)
    fig.tight_layout()
    fig.subplots_adjust(top=0.88)

    def update(i):
        q = qs[i]
        theta = np.arccos(np.clip(3 * q / (2 * p) * np.sqrt(-3 / p), -1, 1))
        ang = theta / 3 - 2 * np.pi * np.arange(3) / 3
        vx, vy = R * np.cos(ang), R * np.sin(ang)
        tri.set_data([*vx, vx[0]], [*vy, vy[0]])
        for k in range(3):
            dots[k].set_data([vx[k]], [vy[k]])
            drops[k].set_data([vx[k], vx[k]], [vy[k], 0])
            marks[k].set_data([vx[k]], [0])
            rmarks[k].set_data([vx[k]], [0])
        graph.set_data(xs, xs**3 + p * xs + q)
        title.set_text(f"$x^3-3x{q:+.2f}$, D = {-4 * p**3 - 27 * q**2:.2f}")
        return [tri, graph, title, *dots, *drops, *marks, *rmarks]

    return FuncAnimation(fig, update, frames=len(qs), blit=False)


@figure(
    f"{NODE}-k4",
    node=NODE,
    caption="Задача 3: чому D квартики дорівнює D її кубічної резольвенти. Шість різниць cᵢ − cⱼ — шість ребер повного графа K₄ на чотирьох коренях. Їх можна розбити на три досконалі паросполучення (кольори). Кожне паросполучення — добуток двох різниць, і це рівно різниця двох dₖ: d₁ − d₂ = (c₁ − c₄)(c₂ − c₃) тощо. Отже Π(dₐ − d_b)² = Π(cᵢ − cⱼ)².",
)
def k4(rng: np.random.Generator) -> plt.Figure:
    pos = {1: (0, 1), 2: (1, 1), 3: (1, 0), 4: (0, 0)}
    groups = [
        (((1, 4), (2, 3)), "$d_1-d_2=(c_1-c_4)(c_2-c_3)$", BLUE),
        (((1, 3), (2, 4)), "$d_1-d_3=(c_1-c_3)(c_2-c_4)$", GREEN),
        (((1, 2), (3, 4)), "$d_2-d_3=(c_1-c_2)(c_3-c_4)$", RUST),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(13, 3.6), gridspec_kw={"width_ratios": [1.2, 1, 1, 1]})
    for ax in axes:
        ax.set(xlim=(-0.3, 1.3), ylim=(-0.5, 1.3), aspect="equal")
        ax.axis("off")
    for edges, _, col in groups:
        for a, b in edges:
            (xa, ya), (xb, yb) = pos[a], pos[b]
            axes[0].plot([xa, xb], [ya, yb], color=col, lw=3, alpha=0.8)
    axes[0].set_title("$K_4$: усі 6 різниць")
    for ax, (edges, lab, col) in zip(axes[1:], groups, strict=True):
        for a, b in edges:
            (xa, ya), (xb, yb) = pos[a], pos[b]
            ax.plot([xa, xb], [ya, yb], color=col, lw=3)
        ax.text(0.5, -0.35, lab, ha="center", fontsize=11)
    for ax in axes:
        for k, (x, y) in pos.items():
            ax.plot(x, y, "o", color=INK, ms=8)
            ax.text(x + (0.08 if x else -0.2), y + 0.06, f"$c_{k}$", fontsize=11)
    return fig


@figure(
    f"{NODE}-sign-d",
    node=NODE,
    caption="Задача 1 на 2000 випадкових многочленах степенів 2–7 з цілими коефіцієнтами. По горизонталі — кількість t пар уявних спряжених коренів, по вертикалі — знак D. Усі точки лежать на sgn D = (−1)ᵗ (пунктир); розкид усередині смуги штучний, для видимості.",
)
def sign_d(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 3.6))
    pts = []
    for _ in range(2000):
        n = int(rng.integers(2, 8))
        f = [int(c) for c in rng.integers(-5, 6, size=n + 1)]
        if f[-1] == 0:
            f[-1] = 1
        D = P.discriminant(f)
        if D == 0:
            continue
        pts.append((P.real_root_pairs(f), np.sign(float(D)), n))
    pts = np.array(pts, float)
    jit = rng.uniform(-0.15, 0.15, size=(len(pts), 2))
    sc = ax.scatter(
        pts[:, 0] + jit[:, 0],
        pts[:, 1] + jit[:, 1] * 0.5,
        c=pts[:, 2],
        cmap="viridis",
        s=6,
        alpha=0.6,
    )
    ts = np.arange(0, 4)
    ax.plot(ts, (-1.0) ** ts, "--", color=RUST, lw=1)
    ax.set(xlabel="t (пари уявних коренів)", ylabel="sgn D", yticks=[-1, 1], xticks=ts)
    fig.colorbar(sc, ax=ax, label="степінь")
    _spines(ax)
    fig.tight_layout()
    return fig
