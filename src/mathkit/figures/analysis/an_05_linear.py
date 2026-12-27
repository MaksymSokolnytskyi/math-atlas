"""Т. 2, гл. V §3 Шварца (с. 37–58) — лінійні рівняння: резольвента як рухоме лінійне відображення,
порядок множників, вронскіан, варіація сталих як сума відгуків на поштовхи, рівняння у варіаціях;
застосування — параметричний резонанс (Матьє), коливання Рабі; задача — рівняння Мейснера."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Polygon

from mathkit.core import linear_ode as R
from mathkit.core import ode as D
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.05.03"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["left", "bottom"]].set_color(GREY)
    ax.tick_params(colors=INK, length=3)


@figure(
    f"{NODE}-resolvent",
    node=NODE,
    kind="webp",
    fps=16,
    caption="Резольвента R(x, 0) рівняння y' = A(x)y, A(x) = (−0,1, 1; −1 − 0,8 cos 2x, −0,1). Усі початкові значення рухаються одним лінійним відображенням: коло стає еліпсом, квадрат — паралелограмом, точки на одній прямій лишаються на одній прямій. Праворуч — площа паралелограма, det R(x, 0): вона рівно exp ∫tr A = e^{−0,2x}, хоч би як змінювалися самі коефіцієнти.",
)
def resolvent(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.2, 4.5), width_ratios=(1.1, 1), layout="constrained"
    )

    def m(x):
        return np.array([[-0.1, 1.0], [-1 - 0.8 * math.cos(2 * x), -0.1]])

    frames, end = 110, 7.0
    ts, r = R.resolvent_path(m, 0, end, frames * 6)
    det = np.linalg.det(r)
    t = np.linspace(0, 2 * math.pi, 120)
    circle = np.array([np.cos(t), np.sin(t)])
    square = np.array([[0, 1, 1, 0], [0, 0, 1, 1]], float)
    a.plot(*circle, color=GREY, lw=1, ls="--")
    (ell,) = a.plot([], [], color=BLUE, lw=2.2)
    sq = Polygon(square.T, closed=True, fc=GOLD, ec=GOLD, alpha=0.45)
    a.add_patch(sq)
    cols = (RUST, GREEN)
    tr = [a.plot([], [], color=c, lw=1, alpha=0.6)[0] for c in cols]
    vec = [a.plot([], [], "-o", color=c, lw=2.4, ms=6, markevery=[1])[0] for c in cols]
    a.set(xlim=(-2.3, 2.3), ylim=(-2.3, 2.3), aspect="equal")
    _spines(a)
    b.plot(
        ts, np.exp(-0.2 * ts), color=GREY, lw=5, alpha=0.6, label="$\\exp\\int\\,\\mathrm{tr}\\,A$"
    )
    (ld,) = b.plot([], [], color=RUST, lw=2, label="$\\det R(x,0)$")
    b.set(xlim=(0, end), ylim=(0, 1.1), xlabel="x")
    b.legend()
    _spines(b)

    def update(k):
        i = 6 * k
        ell.set_data(*(r[i] @ circle))
        sq.set_xy((r[i] @ square).T)
        for j in range(2):
            vec[j].set_data([0, r[i, 0, j]], [0, r[i, 1, j]])
            tr[j].set_data(r[: i + 1, 0, j], r[: i + 1, 1, j])
        ld.set_data(ts[: i + 1], det[: i + 1])
        return []

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-order",
    node=NODE,
    caption="Чому R(x, x₀) — не exp ∫A. Коефіцієнт перемикається: на одному відрізку A₁ (поворот), на іншому A₂ (розтяг). Інтеграл ∫A в обох порядках однаковий, а резольвенти e^{A₂}e^{A₁} і e^{A₁}e^{A₂} — різні: пунктир — образ проміжний, суцільна лінія — кінцевий. Праворуч для порівняння exp(A₁ + A₂). Площі всюди рівні.",
)
def order(rng):
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.7), layout="constrained")
    th = 1.0
    a1, a2 = np.array([[0, -th], [th, 0]]), np.diag([0.75, -0.75])
    e1 = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    e2 = np.diag(np.exp([0.75, -0.75]))
    e12 = R.resolvent(lambda x: a1 + a2, 1, 0)
    s = np.array([[-1, 1, 1, 0.2, 0.2, -1], [-1, -1, -0.3, -0.3, 1, 1]]) * 0.8
    data = [
        ("$e^{A_2}e^{A_1}$: спершу поворот", e1, e2 @ e1),
        ("$e^{A_1}e^{A_2}$: спершу розтяг", e2, e1 @ e2),
        ("$e^{A_1+A_2}$", None, e12),
    ]
    for ax, (name, mid, end), col in zip(axs, data, (BLUE, RUST, GREEN), strict=True):
        ax.add_patch(Polygon(s.T, fc=GREY, ec="none", alpha=0.35))
        if mid is not None:
            ax.add_patch(Polygon((mid @ s).T, fc="none", ec=INK, lw=1, ls="--"))
        ax.add_patch(Polygon((end @ s).T, fc=col, ec=col, alpha=0.45, lw=1.5))
        ax.set(xlim=(-2.4, 2.4), ylim=(-1.9, 1.9), aspect="equal", title=name, xticks=[], yticks=[])
        for sp in ax.spines.values():
            sp.set_visible(False)
    return fig


@figure(
    f"{NODE}-wronskian",
    node=NODE,
    caption="Ліворуч: два розв'язки рівняння Ейрі y'' = −xy; їхній вронскіан сталий (tr A = 0), тож вони ніде не бувають пропорційні, а нулі чергуються. Праворуч: x² і x|x| — вронскіан тотожно нульовий, але на всій прямій функції незалежні. Суперечності немає: разом вони не можуть бути розв'язками жодного рівняння другого порядку з неперервними коефіцієнтами.",
)
def wronskian(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.9), width_ratios=(1.5, 1), layout="constrained")
    ts, r = R.resolvent_path(R.companion([lambda x: -x, lambda x: 0.0]), 0, 11, 1400)
    a.axhline(0, color=GREY, lw=0.8)
    a.plot(ts, r[:, 0, 0], color=BLUE, label="$\\eta_0$")
    a.plot(ts, r[:, 0, 1], color=RUST, label="$\\eta_1$")
    a.plot(ts, np.linalg.det(r), color=GREEN, lw=1.4, ls="--", label="вронскіан")
    for j, c in ((0, BLUE), (1, RUST)):
        y = r[1:, 0, j]
        z = ts[1:-1][y[1:] * y[:-1] < 0]
        a.plot(z, 0 * z, "o", color=c, ms=5)
    a.set(xlabel="x", ylim=(-1.15, 1.5))
    a.legend(ncols=3, loc="upper right")
    _spines(a)
    x = np.linspace(-1, 1, 201)
    b.axhline(0, color=GREY, lw=0.8)
    b.plot(x, x * x, color=BLUE, lw=4, alpha=0.4, label="$x^2$")
    b.plot(x, x * abs(x), color=RUST, label="$x|x|$")
    b.set(xlabel="x")
    b.legend()
    _spines(b)
    return fig


@figure(
    f"{NODE}-duhamel",
    node=NODE,
    kind="webp",
    fps=9,
    caption="Варіація сталих як принцип Дюамеля. Вільний член B(x) (угорі) розрізано на вузькі поштовхи; кожен у момент ξ миттєво змінює швидкість, і далі система рухається сама: сірі криві — відгуки η₁(x, ξ)B(ξ)Δξ рівняння y'' = −y − 0,3y' + B. Їхня сума (синя) наближає точний розв'язок (рудий пунктир), коли поштовхів стає більше.",
)
def duhamel(rng):
    fig, (a, b) = plt.subplots(
        2, 1, figsize=(8.6, 5.2), height_ratios=(1, 2.2), sharex=True, layout="constrained"
    )
    end = 14.0
    c = 0.3
    w = math.sqrt(1 - c * c / 4)

    def force(x):
        return np.exp(-((x - 3.2) ** 2) / 1.6) + 0.75 * np.sin(1.6 * x) * (x > 5) * (x < 10.5)

    def eta(s):
        s = np.asarray(s, float)
        return np.where(s > 0, np.exp(-c * s / 2) * np.sin(w * s) / w, 0.0)

    x = np.linspace(0, end, 700)
    exact = D.rk4(lambda t, z: np.array([z[1], -z[0] - c * z[1] + force(t)]), 0, [0, 0], end, 1398)[
        1
    ][::2, 0]
    a.plot(x, force(x), color=INK, lw=1.2)
    b.plot(x, exact, color=RUST, lw=2, ls="--", zorder=5)
    counts = [4, 4, 4, 7, 7, 7, 12, 12, 12, 20, 20, 20, 35, 35, 35, 60, 60, 60, 60, 60, 60, 60]
    live: list = []
    (total,) = b.plot([], [], color=BLUE, lw=2.4, zorder=4)

    def update(k):
        while live:
            live.pop().remove()
        n = counts[k]
        h = end / n
        mid = (np.arange(n) + 0.5) * h
        live.append(a.bar(mid, force(mid), width=0.92 * h, color=GOLD, alpha=0.55))
        parts = np.array([eta(x - s) * force(s) * h for s in mid])
        for q in parts:
            live.append(b.plot(x, q, color=GREY, lw=0.8)[0])
        total.set_data(x, parts.sum(axis=0))
        live.append(
            a.text(
                0.99,
                0.95,
                f"поштовхів: {n}",
                transform=a.transAxes,
                ha="right",
                va="top",
                color=INK,
            )
        )
        return []

    a.set(ylim=(-0.95, 1.2), ylabel="B")
    b.set(xlim=(0, end), ylim=(-1.6, 1.8), xlabel="x", ylabel="y")
    for ax in (a, b):
        ax.axhline(0, color=GREY, lw=0.8)
        _spines(ax)
    return FuncAnimation(fig, update, frames=len(counts), blit=False)


@figure(
    f"{NODE}-variations",
    node=NODE,
    caption="Рівняння у варіаціях для маятника з тертям θ'' = −sin θ − λθ' + 0,6 cos x. Ліворуч: розв'язки для λ від 0,2 до 0,6 (сині) і лінійне наближення f + g·Δλ при Δλ = ±0,1 (рудий пунктир); g = ∂f/∂λ знайдено з одного лінійного рівняння вздовж кривої λ₀ = 0,4. Праворуч: похибка лінійного наближення при x = 12 спадає як Δλ² — ознака правильної похідної.",
)
def variations(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(10.4, 4.1), width_ratios=(1.7, 1), layout="constrained"
    )
    lam, end = 0.4, 12.0

    def field(mu):
        return lambda x, y: np.array([y[1], -math.sin(y[0]) - mu * y[1] + 0.6 * math.cos(x)])

    def solve(mu):
        return D.rk4(field(mu), 0, [1.2, 0], end, 600)

    for mu in np.linspace(0.2, 0.6, 9):
        ts, y = solve(mu)
        a.plot(ts, y[:, 0], color=BLUE, lw=1, alpha=0.45)
    ts, f, g = R.sensitivity(
        field(lam),
        lambda x, y: [[0, 1], [-math.cos(y[0]), -lam]],
        lambda x, y: [0, -y[1]],
        0,
        [1.2, 0],
        [0, 0],
        end,
        600,
    )
    a.plot(ts, f[:, 0], color=INK, lw=2, label="$f_{\\lambda_0}$")
    for k, s in enumerate((-0.1, 0.1)):
        a.plot(
            ts,
            f[:, 0] + s * g[:, 0],
            color=RUST,
            lw=1.6,
            ls="--",
            label="$f+g\\,\\Delta\\lambda$" if k == 0 else None,
        )
    a.set(xlabel="x", ylabel="$\\theta$", ylim=(-1.75, 1.9))
    a.legend(ncols=2)
    _spines(a)
    ds = np.logspace(-2.6, -0.5, 9)
    err = [abs(solve(lam + s)[1][-1, 0] - f[-1, 0] - s * g[-1, 0]) for s in ds]
    b.loglog(ds, err, "o", color=RUST)
    b.loglog(ds, err[0] * (ds / ds[0]) ** 2, color=GREY, lw=1.4, label="нахил 2")
    b.set(xlabel="$\\Delta\\lambda$", title="похибка")
    b.legend()
    _spines(b)
    return fig


@figure(
    f"{NODE}-mathieu",
    node=NODE,
    caption="Карта стійкості рівняння Матьє y'' = −(δ + ε cos x)y. Світлі зони: |tr R(2π, 0)| < 2, усі розв'язки обмежені; темні язики: параметричний резонанс, розв'язки ростуть експоненційно. Язики виростають з точок δ = n²/4: гойдалку розгойдують, змінюючи параметр удвічі частіше за власну частоту. Зліва від δ = 0 є вузька світла смуга: перевернутий маятник стійкий, якщо швидко трясти підвіс (маятник Капиці).",
)
def mathieu(rng):
    fig, ax = plt.subplots(figsize=(9.0, 4.8), layout="constrained")
    d, e = np.meshgrid(np.linspace(-0.6, 2.6, 520), np.linspace(0, 2.0, 300))
    t = np.abs(R.mathieu_trace(d, e, 120))
    growth = np.where(t > 2, np.arccosh(np.maximum(t, 2) / 2) / (2 * math.pi), np.nan)
    im = ax.contourf(d, e, growth, levels=np.linspace(0, 1.1, 12), cmap="YlOrBr", extend="max")
    ax.contour(d, e, t, levels=[2], colors=[INK], linewidths=1.2)
    for n in range(4):
        ax.plot(n * n / 4, 0, "o", color=BLUE, ms=6, clip_on=False, zorder=5)
    ax.annotate(
        "маятник Капиці",
        (-0.06, 0.45),
        (-0.52, 0.12),
        color=INK,
        bbox={"fc": "#fbfaf5", "ec": "none", "pad": 2},
        arrowprops={"arrowstyle": "->", "color": INK},
    )
    ax.text(0.62, 0.3, "стійко", color=GREEN, fontsize=12)
    ax.set(xlabel="$\\delta$", ylabel="$\\varepsilon$")
    fig.colorbar(im, ax=ax, label="швидкість росту", ticks=[0, 0.5, 1])
    return fig


@figure(
    f"{NODE}-rabi",
    node=NODE,
    kind="webp",
    fps=16,
    caption="Коливання Рабі. Стан дворівневої квантової системи — точка на сфері Блоха: північний полюс — рівень 1, південний — рівень 2. Рівняння iψ' = Hψ лінійне, його резольвента унітарна, тож точка лишається на сфері й обертається навколо осі (Ω, 0, Δ). При точному резонансі Δ = 0 (синя) система повністю переходить на рівень 2; при розстройці Δ = Ω (руда) — щонайбільше наполовину. Праворуч — імовірність рівня 2.",
)
def rabi(rng):
    fig = plt.figure(figsize=(9.4, 4.6))
    ax = fig.add_axes((0.0, 0.0, 0.5, 1.0), projection="3d", computed_zorder=False)
    b = fig.add_axes((0.58, 0.16, 0.39, 0.7))
    u, v = np.meshgrid(np.linspace(0, 2 * math.pi, 40), np.linspace(0, math.pi, 22))
    ax.plot_surface(
        np.cos(u) * np.sin(v),
        np.sin(u) * np.sin(v),
        np.cos(v),
        color=GREY,
        alpha=0.13,
        lw=0,
        shade=False,
    )
    c = np.linspace(0, 2 * math.pi, 100)
    ax.plot(np.cos(c), np.sin(c), 0 * c, color=GREY, lw=0.8)
    ax.plot([0, 0], [0, 0], [-1, 1], color=GREY, lw=0.8)
    ax.text(0, 0, 1.17, "1", ha="center", color=INK, fontsize=13)
    ax.text(0, 0, -1.32, "2", ha="center", color=INK, fontsize=13)
    end = 4 * math.pi
    ts = np.linspace(0, end, 481)

    def path(det):
        ax_ = np.array([1.0, 0.0, det])
        w = np.linalg.norm(ax_)
        n = ax_ / w
        p = np.array([0, 0, 1.0])
        s = (w * ts)[:, None]
        return p * np.cos(s) + np.cross(n, p) * np.sin(s) + n * (n @ p) * (1 - np.cos(s))

    items = []
    for det, col, name in ((0.0, BLUE, "$\\Delta=0$"), (1.0, RUST, "$\\Delta=\\Omega$")):
        q = path(det)
        ax.plot(*q.T, color=col, lw=1, alpha=0.4)
        n = np.array([1.0, 0, det]) / math.hypot(1, det)
        ax.plot(*zip(-1.15 * n, 1.15 * n, strict=True), color=col, lw=1, ls="--", alpha=0.7)
        (pt,) = ax.plot([], [], [], "o", color=col, ms=9, zorder=6)
        prob = R.rabi_probability(ts, 1.0, det)
        b.plot(ts, prob, color=col, lw=1.8, label=name)
        (mk,) = b.plot([], [], "o", color=col, ms=7)
        items.append((q, pt, prob, mk))
    b.set(xlim=(0, end), ylim=(0, 1.25), xlabel="$\\Omega t$", ylabel="$P_2$", yticks=[0, 0.5, 1])
    b.legend(ncols=2, loc="upper right")
    _spines(b)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=1.35)
    ax.view_init(elev=16, azim=-60)

    def update(k, t):
        i = 5 * k
        for q, pt, prob, mk in items:
            pt.set_data_3d(*q[i : i + 1].T)
            mk.set_data(ts[i : i + 1], prob[i : i + 1])

    return spin(fig, frames=96, sweep=50, rock=True, update=update)


@figure(
    f"{NODE}-task-meissner",
    node=NODE,
    caption="До задачі 3 (рівняння Мейснера). Ліворуч: половина сліду монодромії cos s · ch s; розв'язки обмежені, доки крива в смузі [−1, 1] (зелена), перша межа s ≈ 1,875. Праворуч: коливання під час перемикання «стійко — нестійко» зі знаком ±k²: при s = 1,8 розв'язок обмежений, хоч половину часу система нестійка; при s = 1,885 — росте.",
)
def task_meissner(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(10.2, 4.0), width_ratios=(1, 1.5), layout="constrained"
    )
    s = np.linspace(0, 5, 900)
    y = np.cos(s) * np.cosh(s)
    a.axhspan(-1, 1, color=GREEN, alpha=0.15)
    a.plot(s, y, color=BLUE)
    a.plot(np.where(abs(y) < 1, s, np.nan), y, color=GREEN, lw=4)
    a.axhline(0, color=GREY, lw=0.8)
    a.set(ylim=(-4, 4), xlabel="$s=k\\tau$", ylabel="$\\frac{1}{2}\\,\\mathrm{tr}\\,R$")
    _spines(a)
    for val, col in ((1.8, GREEN), (1.885, RUST)):
        z, xs, ys = np.array([1.0, 0.0]), [], []
        t = np.linspace(0, val, 40)
        for k in range(26):
            if k % 2 == 0:
                seg = z[0] * np.cos(t) + z[1] * np.sin(t)
                z = np.array([[math.cos(val), math.sin(val)], [-math.sin(val), math.cos(val)]]) @ z
            else:
                seg = z[0] * np.cosh(t) + z[1] * np.sinh(t)
                z = (
                    np.array([[math.cosh(val), math.sinh(val)], [math.sinh(val), math.cosh(val)]])
                    @ z
                )
            xs.append(k + t / val)
            ys.append(seg)
        b.plot(np.concatenate(xs), np.concatenate(ys), color=col, lw=1.6, label=f"$s={val:g}$")
    for k in range(1, 26, 2):
        b.axvspan(k, k + 1, color=GREY, alpha=0.2, lw=0)
    b.set(xlim=(0, 26), ylim=(-45, 45), xlabel="номер відрізка (сірий — нестійкий)")
    b.legend(loc="upper left")
    _spines(b)
    return fig
