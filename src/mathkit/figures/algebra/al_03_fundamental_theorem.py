"""Гл. 3 §3 Вінберга — основна теорема алгебри: поверхня |f(z)| (обертова 3D), лема Д'Аламбера
з явним кроком t < 1/A, мінімізуюча послідовність, обертання образу кола (топологічне доведення),
контрприклади на інгредієнти доведення, задачі: межа Коші, Дюран — Кернер."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import polynomials as P
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.03"
F = [3, -3, 0, 1]  # z³ − 3z + 3: у z0 = 1 похідна нульова — найцікавіший випадок леми 6


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _val(f, z):
    return np.polynomial.polynomial.polyval(z, np.asarray(f, complex))


@figure(
    f"{NODE}-modulus-surface",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Поверхня |f(z)| над комплексною площиною для f = z³ − 3z + 3. Вона росте на нескінченності (лема 5), тож мінімум досягається (лема 4 + неперервність). У будь-якій точці з |f| > 0 є напрям спуску (лема 6, Д'Аламбер), тож на поверхні немає «ям» вище нуля: усі мінімуми лежать на нулі — це корені (червоні). Камера обертається, щоб було видно всі три «лійки», включно з тими, що ховаються за схилом.",
)
def modulus_surface(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(5.4, 4.8))
    ax = fig.add_subplot(projection="3d")
    x, y = np.meshgrid(np.linspace(-2.5, 1.8, 70), np.linspace(-1.6, 1.6, 60))
    w = np.minimum(np.abs(_val(F, x + 1j * y)), 10)
    ax.plot_surface(x, y, w, cmap="viridis", alpha=0.85, lw=0)
    ax.contour(x, y, w, levels=12, zdir="z", offset=0, cmap="viridis", linewidths=0.6)
    for r in np.roots(F[::-1]):
        ax.plot([r.real] * 2, [r.imag] * 2, [0, 1.5], color=RUST, lw=2)
        ax.scatter(r.real, r.imag, 0, color=RUST, s=40, depthshade=False)
    ax.set(xlabel="Re z", ylabel="Im z", zlabel="|f(z)|", zlim=(0, 10))
    ax.view_init(30, -60)
    return spin(fig, frames=40)


@figure(
    f"{NODE}-dalembert-step",
    node=NODE,
    caption="Лема 6 у формі Вінберга для f = z³ − 3z + 3 у z0 = 1. Тут f(z)/f(z0) = 1 + 3(z − 1)² + (z − 1)³, тож p = 2. Ліворуч: напрями z1 з c_p z1ᵖ = −1 — це ±i/√3, спуск іде вздовж уявної осі (на дійсній осі z0 = 1 — мінімум |f|). Праворуч: |f(z0 + t z1)/f(z0)| (синя) не вища за 1 − tᵖ + A tᵖ⁺¹ (руда), а та нижча за 1 при t < 1/A.",
)
def dalembert_step(rng: np.random.Generator) -> plt.Figure:
    s = P.dalembert_step(F, 1)
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.6))
    ax = axes[0]
    x, y = np.meshgrid(np.linspace(0.2, 1.8, 300), np.linspace(-0.8, 0.8, 300))
    cs = ax.contour(
        x, y, np.abs(_val(F, x + 1j * y)), levels=np.linspace(0.4, 2.2, 13), cmap="viridis"
    )
    ax.clabel(cs, fontsize=7, fmt="%.1f")
    for sign in (1, -1):
        z1 = sign * s["z1"]
        ax.annotate(
            "",
            xy=(1 + z1.real, z1.imag),
            xytext=(1, 0),
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2},
        )
    ax.plot(1, 0, "o", color=INK)
    ax.text(1.03, -0.07, "$z_0$")
    ax.text(1.12, 0.3, r"$z_1$: $c_p z_1^p=-1$", color=RUST)
    ax.axhline(0, color="#cccccc", lw=0.8)
    ax.set(aspect="equal", xlabel="Re z", ylabel="Im z", title="рівні |f|, напрями спуску")
    _spines(ax)
    ax = axes[1]
    t = np.linspace(0, 1, 300)
    z = 1 + t * s["z1"]
    ax.plot(
        t, np.abs(_val(F, z)) / abs(_val(F, 1)), color=BLUE, lw=2, label=r"$|f(z_0+tz_1)/f(z_0)|$"
    )
    p, a = s["p"], s["A"]
    ax.plot(t, 1 - t**p + a * t ** (p + 1), color=RUST, ls="--", label=r"$1-t^p+At^{p+1}$")
    ax.axhline(1, color="#bbbbbb", lw=0.8)
    ax.text(0.55, 1.3, f"A = {a:.2f}, 1/A = {1 / a:.1f} > 1:\nбудь-яке t < 1 годиться", fontsize=9)
    ax.plot(s["t"], s["ratio"], "o", color=INK)
    ax.text(s["t"] + 0.02, s["ratio"] - 0.06, f"t = {s['t']:.2f}")
    ax.set(xlabel="t", ylim=(0, 1.6), xlim=(0, 1.05))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-minimizing-sequence",
    node=NODE,
    caption="Доведення теореми 1. Беремо послідовність z_k з |f(z_k)| → M = inf|f|. Вона не може тікати на нескінченність: поза кругом |z| ≤ R значення |f| більші за |f(0)| ≥ M (лема 5; бліда зона за білою лінією |f| = |f(0)|). Отже з неї можна вибрати збіжну до z0 підпослідовність (лема 4, Больцано — Вейєрштрасс), і |f(z0)| = M. Якби M > 0, лема Д'Аламбера дала б точку з меншим |f|. Тут z_k — кроки спуску з z = −2 + 1.5i.",
)
def minimizing_sequence(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.4, 5.4))
    x, y = np.meshgrid(np.linspace(-3.2, 3.2, 400), np.linspace(-3.2, 3.2, 400))
    w = np.abs(_val(F, x + 1j * y))
    cf = ax.contourf(x, y, np.log10(w + 1e-3), levels=30, cmap="viridis")
    cf.set_rasterized(True)
    ax.contour(x, y, w, levels=[abs(F[0])], colors="white", linewidths=2)
    ax.contourf(x, y, w, levels=[abs(F[0]), w.max() + 1], colors=["white"], alpha=0.55)
    path = [complex(-2 + 1.5j)]
    for _ in range(30):
        if abs(_val(F, path[-1])) < 1e-10:
            break
        path.append(P.dalembert_step(F, path[-1])["z"])
    pa = np.array(path)
    ax.plot(pa.real, pa.imag, "o-", color=RUST, ms=4, lw=2, label="$z_k$")
    for r in np.roots(F[::-1]):
        ax.plot(r.real, r.imag, "x", color="white", ms=9, mew=2)
    ax.text(-3, 2.8, r"$|f(z)|>|f(0)|$", fontsize=10)
    ax.set(aspect="equal", xlabel="Re z", ylabel="Im z")
    ax.legend(loc="lower right", frameon=False)
    return fig


@figure(
    f"{NODE}-winding",
    node=NODE,
    kind="webp",
    fps=10,
    caption="Інше (топологічне) доведення, задача 3. Коло |z| = r переходить у замкнену криву f(re^{iθ}). При малому r вона обводить f(0) ≠ 0 і не обходить нуль. При великому r вона поводиться як rⁿe^{inθ} і обходить нуль n разів. Число обертів змінюється лише тоді, коли крива проходить через 0, тобто коли на колі є корінь. Ліворуч — коло й корені f = z³ − 3z + 3, праворуч — образ кола й поточне число обертів.",
)
def winding(rng: np.random.Generator) -> FuncAnimation:
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.8))
    roots = np.roots(F[::-1])
    th = np.linspace(0, 2 * np.pi, 600)
    radii = np.r_[np.linspace(0.05, 2.4, 50), np.full(8, 2.4)]
    ax0, ax1 = axes
    for r in roots:
        ax0.plot(r.real, r.imag, "x", color=RUST, ms=9, mew=2)
    (circ,) = ax0.plot([], [], color=BLUE, lw=2)
    ax0.set(xlim=(-2.6, 2.6), ylim=(-2.6, 2.6), aspect="equal", title="коло |z| = r")
    _spines(ax0)
    (img,) = ax1.plot([], [], color=BLUE, lw=1.5)
    ax1.plot(0, 0, "o", color=RUST, ms=7)
    txt = ax1.text(0.02, 0.95, "", transform=ax1.transAxes, fontsize=12, va="top")
    ax1.set(xlim=(-20, 20), ylim=(-20, 20), aspect="equal", title=r"образ $f(re^{i\theta})$")
    _spines(ax1)

    def update(i):
        r = radii[i]
        z = r * np.exp(1j * th)
        circ.set_data(z.real, z.imag)
        w = _val(F, z)
        lim = max(4.0, 1.1 * np.abs(w).max())
        ax1.set(xlim=(-lim, lim), ylim=(-lim, lim))
        img.set_data(w.real, w.imag)
        txt.set_text(f"r = {r:.2f}, обертів: {P.winding_number(F, r)}")
        return circ, img, txt

    return FuncAnimation(fig, update, frames=len(radii), blit=False)


@figure(
    f"{NODE}-counterexamples",
    node=NODE,
    caption="Кожен інгредієнт доведення потрібен. (а) Над ℝ мінімум |x² + 1| = 1 досягається, але лема Д'Аламбера не працює: напрям спуску ±i лежить поза ℝ. (б) Над ℚ inf |x² − 2| = 0 не досягається: немає Больцано — Вейєрштрасса (лема 4), раціональні наближення до √2 нікуди не збігаються в ℚ. (в) |eᶻ| > 0 і для eᶻ теж немає локальних мінімумів, але inf = 0 «тікає на нескінченність» уздовж Re z → −∞. Лема 5 для eᶻ хибна.",
)
def counterexamples(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.8))
    ax = axes[0]
    x = np.linspace(-2, 2, 300)
    ax.plot(x, x**2 + 1, color=BLUE, lw=2)
    ax.plot(0, 1, "o", color=RUST)
    ax.set(ylim=(0, 5), title="(а) $\\mathbb{R}$: $|x^2+1|\\geq 1$")
    _spines(ax)
    ax = axes[1]
    qs = np.arange(1, 60)
    best = [min(abs((p / q) ** 2 - 2) for p in range(q, 2 * q)) for q in qs]
    ax.semilogy(qs, best, ".", color=BLUE)
    ax.set(xlabel="знаменник q", title="(б) $\\mathbb{Q}$: $\\min_{p}|(p/q)^2-2| \\to 0$")
    _spines(ax)
    ax = axes[2]
    x = np.linspace(-8, 2, 300)
    ax.semilogy(x, np.exp(x), color=BLUE, lw=2, label="$|e^{x}|$, x $\\in$ $\\mathbb{R}$")
    ax.set(xlabel="Re z", title="(в) $|e^z|=e^{\\mathrm{Re}\\,z}$, inf = 0 не досягається")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-cauchy-bound",
    node=NODE,
    caption="Задача 1: усі корені f лежать у крузі |z| < 1 + max|a_i/a_n| (межа Коші). Для 200 випадкових многочленів 6-го степеня — корені (точки) і відношення |корінь| / межа (гістограма праворуч). Межа завжди виконується, але для типового многочлена груба. Саме вона дає радіус R у лемі 5.",
)
def cauchy_bound(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4))
    ratios = []
    ax = axes[0]
    for k in range(200):
        f = rng.normal(size=7) + 1j * rng.normal(size=7)
        rt = np.roots(f[::-1])
        b = P.cauchy_bound(list(f))
        ratios.extend(np.abs(rt) / b)
        if k < 3:
            t = np.linspace(0, 2 * np.pi, 200)
            ax.plot(b * np.cos(t), b * np.sin(t), color=PALETTE[k], lw=1)
            ax.plot(rt.real, rt.imag, "o", color=PALETTE[k], ms=4)
    ax.set(aspect="equal", title="корені й кола |z| = межа (3 приклади)")
    _spines(ax)
    ax = axes[1]
    ax.hist(ratios, bins=40, color=BLUE, alpha=0.8)
    ax.axvline(1, color=RUST, ls="--")
    ax.set(xlabel="|корінь| / межа Коші", xlim=(0, 1.05))
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-durand-kerner",
    node=NODE,
    caption="Як корені шукають на практиці: метод Вейєрштрасса — Дюрана — Кернера рухає всі n наближень одночасно, кожне — ньютонівським кроком для f/Π(z − z_j). Для f = z³ − 3z + 3 траєкторії стартують із точок (0.4 + 0.9i)ᵏ і за десяток ітерацій сходяться до трьох коренів. Метод не доводить основну теорему, а спирається на неї: n коренів існують, тож у ℂⁿ є нерухома точка.",
)
def durand_kerner(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6, 5))
    _, hist = P.durand_kerner(F)
    h = np.array(hist)
    for i in range(h.shape[1]):
        ax.plot(h[:, i].real, h[:, i].imag, "o-", color=PALETTE[i], ms=3, lw=1.2)
        ax.plot(h[0, i].real, h[0, i].imag, "s", color=PALETTE[i], ms=7)
    for r in np.roots(F[::-1]):
        ax.plot(r.real, r.imag, "x", color=INK, ms=10, mew=2)
    ax.set(
        aspect="equal",
        ylim=(-2.2, 2.2),
        xlabel="Re z",
        ylabel="Im z",
        title=f"{len(hist) - 1} ітерацій",
    )
    _spines(ax)
    return fig
