"""Гл. IV §2 Шварца, частина 2 — розбиття одиниці: шапочки леми 1 (F і G, рис. 15), гладка шапочка
в ℝ² (обертова), розбиття одиниці на прямій і на площині, вичерпання кульовими шарами (лема 3),
функція Урисона й нормальність, склеювання продовжень (наслідок 4), розкладні наближення
(наслідок 8), продовження Тітце (теорема 12)."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle

from mathkit.core import partition_unity as P
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.02"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-bumps",
    node=NODE,
    caption="Лема 1: дві «шапочки». Зліва: неперервна F(t) = η − t на [0, η] (IV, 2; 22) — досить для неперервних функцій; F(d(a, x)) має носій у кулі B(a, η). Посередині: гладка G(s) = e^{−1/(η² − s)} (IV, 2; 23, рис. 15) — нуль при s ≥ η², але всі її похідні неперервні. Справа: G, G′, G″, G‴ (нормовані): усі прямують до 0 при s → η², бо G⁽ᵏ⁾ = Pₖ(1/(η² − s))e^{−1/(η² − s)} (24), а експонента перемагає будь-який многочлен. Ряд Тейлора G в точці η² нульовий, але G ≠ 0 зліва.",
)
def bumps(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(14, 3.8))
    eta = 1.0
    t = np.linspace(-0.2, 1.6, 600)
    ax = axes[0]
    ax.plot(t, P.tent_F(np.abs(t), eta), color=BLUE, lw=2.2)
    ax.set_title(r"$F(t)$, (22): неперервна, злам у $\eta$", fontsize=11)
    ax = axes[1]
    s = np.linspace(-1.5, 1.6, 800)
    ax.plot(s, P.smooth_G(s, eta), color=RUST, lw=2.2)
    ax.axvline(eta**2, color=GREY, ls="--", lw=1)
    ax.text(eta**2 + 0.03, 0.3, r"$s=\eta^2$", fontsize=10)
    ax.set_title(r"$G(s)=e^{-1/(\eta^2-s)}$, (23): клас $C^\infty$", fontsize=11)
    ax = axes[2]
    s = np.linspace(0.0, 1.05, 1000)
    for k, col in zip(range(4), (RUST, BLUE, GREEN, PURPLE), strict=True):
        d = P.smooth_G_derivative(s, eta, k)
        ax.plot(s, d / np.max(np.abs(d)), color=col, lw=1.8, label=f"$G^{{({k})}}$ (норм.)")
    ax.axvline(eta**2, color=GREY, ls="--", lw=1)
    ax.legend(frameon=False, fontsize=9, loc="lower left")
    ax.set_title(r"(24): усі $G^{(k)}\to0$ при $s\to\eta^2$", fontsize=11)
    for ax in axes:
        ax.axhline(0, color=GREY, lw=0.8)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-bump3d",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Лема 1 у ℝ²: γ₁(x) = G(|x − a|²) — гладка шапочка з компактним носієм у крузі радіуса η. Взяти G(r) замість G(r²) не можна: r = |x − a| не диференційовна в a (конус). А r² — многочлен, тому композиція G(r²) нескінченно диференційовна. Поверхня обертається: видно, що вона пласко торкається площини по колу r = η, без зламу.",
)
def bump3d(rng: np.random.Generator):
    g = np.linspace(-1.3, 1.3, 90)
    xx, yy = np.meshgrid(g, g)
    z = P.bump_rn(np.stack([xx, yy], -1), (0.0, 0.0), 1.0) / np.exp(-1.0)
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(projection="3d")
    ax.plot_surface(
        xx, yy, z, cmap="viridis", lw=0, antialiased=True, rstride=2, cstride=2, alpha=0.95
    )
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(th), np.sin(th), 0 * th, color=RUST, lw=2)
    ax.set_box_aspect((1, 1, 0.6))
    ax.set_axis_off()
    ax.set_title(r"$\gamma_1(x)=G(|x-a|^2)$: носій — круг $|x-a|\leq\eta$", fontsize=12)
    return spin(fig, frames=48, elev=28)


@figure(
    f"{NODE}-partition-1d",
    node=NODE,
    caption="Теорема 11 на прямій: покриття [−3, 3] шістьма відкритими інтервалами Ωᵢ (смуги внизу) і підпорядковане йому розбиття одиниці αᵢ = βᵢ/Σβⱼ. βᵢ — гладкі шапочки леми 1 на Ωᵢ. Кожна αᵢ гладка, 0 ≤ αᵢ ≤ 1, носій у Ωᵢ, а сума (пунктир) тотожно дорівнює 1. Біля кожної точки ненульові лише дві-три αᵢ — система локально скінченна.",
)
def partition_1d(rng: np.random.Generator) -> plt.Figure:
    cover = P.uniform_cover(-3, 3, 6, 0.45)
    x = np.linspace(-3, 3, 1500)
    al = P.Partition(cover).alphas(x)
    fig, ax = plt.subplots(figsize=(10, 4.2))
    cols = [BLUE, RUST, GREEN, PURPLE, GOLD, "#4f9aa8"]
    for k, (row, (a, b)) in enumerate(zip(al, cover, strict=True)):
        ax.plot(x, row, color=cols[k], lw=2, label=rf"$\alpha_{k + 1}$")
        ax.fill_between(x, row, color=cols[k], alpha=0.12, lw=0)
        y = -0.12 - 0.05 * (k % 2)
        ax.plot([max(a, -3), min(b, 3)], [y, y], color=cols[k], lw=5, solid_capstyle="butt")
    ax.plot(x, al.sum(axis=0), color=INK, ls="--", lw=1.2, label=r"$\sum\alpha_i\equiv1$")
    ax.set_ylim(-0.25, 1.15)
    ax.set_xlim(-3, 3)
    ax.legend(frameon=False, ncol=7, loc="upper center", fontsize=9, bbox_to_anchor=(0.5, 1.12))
    ax.text(-3, -0.21, r"покриття $\Omega_i$", fontsize=9, color=INK)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-partition-2d",
    node=NODE,
    caption="Розбиття одиниці на площині для покриття квадрата дев'ятьма кругами Ωᵢ (контури). Зліва — одна з функцій αᵢ (для центрального круга): вона гладка, носій у своєму крузі, а там, де круг перекривається з сусідами, «ділиться» з ними. Справа — кожна точка зафарбована сумішшю кольорів αᵢ з вагами αᵢ(x). Це ваги, з якими склеюються локальні дані (наслідок 4).",
)
def partition_2d(rng: np.random.Generator) -> plt.Figure:
    g = np.linspace(-1.6, 1.6, 300)
    xx, yy = np.meshgrid(g, g)
    pts = np.stack([xx, yy], -1)
    centres = [(i, j) for i in (-1.0, 0.0, 1.0) for j in (-1.0, 0.0, 1.0)]
    r = 0.95
    betas = np.array(
        [P.smooth_G(np.sum((pts - np.array(c)) ** 2, -1) / r**2, 1.0) for c in centres]
    )
    tot = betas.sum(0)
    mask = tot > 0
    al = np.where(mask, betas / np.where(mask, tot, 1), 0)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.6))
    ax = axes[0]
    im = ax.imshow(al[4], extent=(-1.6, 1.6, -1.6, 1.6), origin="lower", cmap="viridis")
    fig.colorbar(im, ax=ax, shrink=0.8, label=r"$\alpha_5$")
    ax = axes[1]
    palette = np.array(
        [
            [0.2, 0.4, 0.6],
            [0.65, 0.33, 0.2],
            [0.35, 0.5, 0.3],
            [0.5, 0.35, 0.55],
            [0.8, 0.65, 0.2],
            [0.3, 0.6, 0.65],
            [0.6, 0.2, 0.3],
            [0.2, 0.25, 0.5],
            [0.7, 0.5, 0.4],
        ]
    )
    rgb = np.einsum("kxy,kc->xyc", al, palette)
    rgb[~mask] = 1.0
    ax.imshow(rgb, extent=(-1.6, 1.6, -1.6, 1.6), origin="lower")
    for ax in axes:
        for c in centres:
            ax.add_patch(
                Circle(c, r, fill=False, color="white" if ax is axes[0] else INK, lw=0.8, alpha=0.8)
            )
        ax.set_xticks([])
        ax.set_yticks([])
    axes[0].set_title(r"одна функція $\alpha_i$: носій у $\Omega_i$", fontsize=11)
    axes[1].set_title(r"суміш: колір $=\sum\alpha_i(x)\,c_i$", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-exhaustion",
    node=NODE,
    caption="Лема 3 для ℝ² (виноска с. 458): компакти Kₙ = {n ≤ ‖x‖ ≤ n + 1} (кільця) покривають площину, а відкриті Uₙ = {n − 1 < ‖x‖ < n + 2} ⊃ Kₙ мають компактні замикання. Виділено K₂ (суцільне) і U₂ (заштриховане). Будь-який компакт — тут круг радіуса 2,5 (пунктир) — перетинає лише скінченно Ūₙ: n ≤ 3. Саме це робить нескінченну суму βᵢ = Σₙβᵢ,ₙ локально скінченною в доведенні теореми 11.",
)
def exhaustion(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    th = np.linspace(0, 2 * np.pi, 400)
    for n in range(6):
        (k0, k1), _ = P.exhaustion_shells(n)
        ax.plot(k1 * np.cos(th), k1 * np.sin(th), color=GREY, lw=0.8)
    (k0, k1), (u0, u1) = P.exhaustion_shells(2)
    rr = np.linspace(k0, k1, 30)
    for r_ in rr:
        ax.plot(r_ * np.cos(th), r_ * np.sin(th), color=BLUE, lw=1.2, alpha=0.5)
    for r_ in (u0, u1):
        ax.plot(r_ * np.cos(th), r_ * np.sin(th), color=RUST, lw=1.6, ls="-")
    ang = np.linspace(0, 2 * np.pi, 60)
    for a in ang:
        ax.plot(
            [u0 * np.cos(a), u1 * np.cos(a)],
            [u0 * np.sin(a), u1 * np.sin(a)],
            color=RUST,
            lw=0.6,
            alpha=0.5,
        )
    ax.plot(2.5 * np.cos(th) + 0.0, 2.5 * np.sin(th), color=INK, ls="--", lw=1.6)
    ax.text(0, -0.25, "0", ha="center")
    ax.text(2.6, 2.6, r"$K_2$ (синє), $U_2$ (руде)", fontsize=11)
    ax.set_xlim(-6.3, 6.3)
    ax.set_ylim(-6.3, 6.3)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-urysohn",
    node=NODE,
    caption="Наслідки 2 і 6. Зліва: для неперетинних замкнених A (синє) і B (руде) гладка α дорівнює 1 в околі A і 0 в околі B — розбиття одиниці для покриття {∁B, ∁A}. Далеко від обох множин α може бути будь-якою з [0, 1] — тут ½. Справа: три неперетинні замкнені множини F₁, F₂, F₃ і G = Σ i·αᵢ (наслідок 3 з eᵢ = i). Множини {i − ½ < G < i + ½} (смуги) — неперетинні відкриті околи Fᵢ. Локально компактний простір, зліченний на нескінченності, нормальний.",
)
def urysohn(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(13, 3.9))
    x = np.linspace(-4, 5, 2000)
    ax = axes[0]
    a, b = (-2.0, -0.5), (1.0, 2.5)
    al = P.urysohn_1d([a], [b], 0.9)
    ax.plot(x, al(x), color=INK, lw=2)
    ax.plot(a, [0, 0], color=BLUE, lw=8, solid_capstyle="butt")
    ax.plot(b, [0, 0], color=RUST, lw=8, solid_capstyle="butt")
    ax.text(np.mean(a), -0.15, "A", color=BLUE, ha="center", fontsize=12)
    ax.text(np.mean(b), -0.15, "B", color=RUST, ha="center", fontsize=12)
    ax.set_ylim(-0.25, 1.15)
    ax.set_title(r"$\alpha=1$ біля $A$, $\alpha=0$ біля $B$", fontsize=11)
    _spines(ax)
    ax = axes[1]
    sets = [(-3.0, -2.0), (0.0, 0.5), (2.0, 4.0)]
    alphas = [P.urysohn_1d([s], [t for t in sets if t != s], 0.8) for s in sets]
    tot = sum(al_(x) for al_ in alphas)
    g = sum((i + 1) * al_(x) for i, al_ in enumerate(alphas)) / tot
    ax.plot(x, g, color=INK, lw=2)
    for i, ((lo, hi), col) in enumerate(zip(sets, (BLUE, GREEN, PURPLE), strict=True), start=1):
        ax.plot([lo, hi], [i, i], color=col, lw=8, solid_capstyle="butt")
        ax.axhspan(i - 0.5, i + 0.5, color=col, alpha=0.08)
        band = (g > i - 0.5) & (g < i + 0.5)
        ax.fill_between(x, 0.35, 0.45, where=band, color=col, alpha=0.8, lw=0)
    ax.set_title(r"$G=\sum i\,\alpha_i$; околи $\{i-\frac{1}{2}<G<i+\frac{1}{2}\}$", fontsize=11)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-gluing",
    node=NODE,
    caption="Наслідок 4: склеювання локальних продовжень. F = {0} ∪ [1, 2] (чорне), g = 5 у 0 і g(t) = t² на [1, 2]. Біля 0 є локальне продовження G₀ ≡ 5 на V₀ = ]−0,4; 0,4[, біля [1, 2] — G₁(t) = t² на ]0,6; 2,4[ (пунктири). Розбиття одиниці для покриття {V₀, V₁, ∁F} (знизу) дає G = α_{V₀}G₀ + α_{V₁}G₁ (суцільна): на F воно збігається з g, а неперервне всюди. Третя функція α₀ (сіра) з носієм у ∁F ключова: без неї G обривалося б стрибком на межі V_a.",
)
def gluing(rng: np.random.Generator) -> plt.Figure:
    local = [((-0.45, 0.45), lambda t: 5 + 0 * t), ((0.55, 2.45), lambda t: t * t)]
    x = np.linspace(-1, 3, 2000)
    G = P.glue_extension(local, [(0.0, 0.0), (1.0, 2.0)], x)
    fig, axes = plt.subplots(
        2, 1, figsize=(9, 5.6), gridspec_kw={"height_ratios": [3, 1.2]}, sharex=True
    )
    ax = axes[0]
    ax.plot(x, 5 + 0 * x, color=BLUE, ls=":", lw=1.2, label=r"$G_0\equiv5$")
    ax.plot(x, x * x, color=RUST, ls=":", lw=1.2, label=r"$G_1(t)=t^2$")
    ax.plot(x, G, color=INK, lw=2.2, label=r"$G=\sum_a\alpha_aG_a$")
    ax.scatter([0], [5], color=INK, s=40, zorder=5)
    xs = np.linspace(1, 2, 50)
    ax.plot(xs, xs * xs, color=INK, lw=5, alpha=0.4)
    ax.set_ylim(-0.5, 7)
    ax.legend(frameon=False, loc="upper left", fontsize=9)
    _spines(ax)
    ax = axes[1]
    be = P.Partition(tuple(iv for iv, _ in local)).betas(x)
    d = np.minimum(np.abs(x), np.where(x < 1, 1 - x, np.where(x > 2, x - 2, 0.0)))
    b0 = np.where(d > 0, np.exp(-1 / np.maximum(d, 1e-300)), 0.0)
    tot = be.sum(0) + b0
    ax.plot(x, be[0] / tot, color=BLUE, lw=1.6, label=r"$\alpha_a$ біля 0")
    ax.plot(x, be[1] / tot, color=RUST, lw=1.6, label=r"$\alpha_a$ біля $[1,2]$")
    ax.plot(x, b0 / tot, color=GREY, lw=1.6, label=r"$\alpha_0$ для $\complement F$")
    ax.legend(frameon=False, loc="center right", fontsize=8, ncol=3, bbox_to_anchor=(1.0, 1.1))
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-decomposable",
    node=NODE,
    caption="Наслідок 8: неперервна f з носієм у компакті K = [−1, 1] і значеннями в ℝ² (крива, синя) наближається розкладною f_ε = Σ f(aᵢ)αᵢ (руда). Точки aᵢ — сітка в K, αᵢ — розбиття одиниці для околів Vᵢ точок aᵢ і для ∁K. Похибка ≤ ε, де ε — коливання f на Vᵢ. Зліва N = 7, справа N = 25. Значення f_ε — опуклі комбінації сусідніх f(aᵢ), тож крива f_ε «зрізає кути» ламаної через f(aᵢ).",
)
def decomposable(rng: np.random.Generator) -> plt.Figure:
    def f(t):
        t = np.asarray(t, dtype=float)
        inside = (np.abs(t) < 1).astype(float)
        return (
            np.stack(
                [
                    np.sin(2.5 * np.pi * t) * (1 - t * t),
                    np.cos(1.5 * np.pi * t) * (1 - t * t) * 1.2,
                ],
                -1,
            )
            * inside[..., None]
        )

    x = np.linspace(-1.2, 1.2, 2400)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.4))
    for ax, n in zip(axes, (7, 25), strict=True):
        centres = np.linspace(-1, 1, n)
        r = 1.6 * 2 / (n - 1)
        fe = P.decomposable_approx(f, (-1.0, 1.0), centres, r, x)
        fx = f(x)
        ax.plot(fx[:, 0], fx[:, 1], color=BLUE, lw=2, label="f")
        ax.plot(
            fe[:, 0], fe[:, 1], color=RUST, lw=1.8, label=r"$f_\varepsilon=\sum f(a_i)\alpha_i$"
        )
        pts = f(centres)
        ax.scatter(pts[:, 0], pts[:, 1], color=RUST, s=16, zorder=4)
        err = np.max(np.linalg.norm(fe - fx, axis=1))
        ax.set_title(f"N = {n}: sup|f − f_ε| = {err:.3f}", fontsize=11)
        ax.set_aspect("equal")
        ax.legend(frameon=False, fontsize=9, loc="upper right")
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-tietze",
    node=NODE,
    caption="Теорема 12 (Тітце): неперервну функцію на замкненому Y метричного простору можна продовжити на весь простір з тим самим sup (і, для дійсних, з тими самими sup та inf). Тут Y — 12 точок площини (кружечки, колір — значення g), а G — продовження через розбиття одиниці на ∁Y (зважене середнє значень g). Кольорова шкала зліва та справа однакова: G не виходить за [min g, max g].",
)
def tietze(rng: np.random.Generator) -> plt.Figure:
    ys = rng.uniform(-1, 1, size=(12, 2))
    gs = rng.normal(size=12)
    g = np.linspace(-1.5, 1.5, 220)
    xx, yy = np.meshgrid(g, g)
    pts = np.column_stack([xx.ravel(), yy.ravel()])
    G = P.dugundji_extend_metric(ys, gs, pts, p=4).reshape(xx.shape)
    fig, ax = plt.subplots(figsize=(7, 6))
    im = ax.imshow(
        G,
        extent=(-1.5, 1.5, -1.5, 1.5),
        origin="lower",
        cmap="coolwarm",
        vmin=gs.min(),
        vmax=gs.max(),
    )
    ax.scatter(
        ys[:, 0],
        ys[:, 1],
        c=gs,
        cmap="coolwarm",
        vmin=gs.min(),
        vmax=gs.max(),
        s=110,
        edgecolors=INK,
        zorder=4,
    )
    fig.colorbar(im, ax=ax, shrink=0.8, label="g на Y і G на площині")
    ax.set_title(
        f"inf G = {G.min():.2f} ≥ min g = {gs.min():.2f};  sup G = {G.max():.2f} ≤ max g = {gs.max():.2f}",
        fontsize=10,
    )
    ax.set_xticks([])
    ax.set_yticks([])
    return fig


@figure(
    f"{NODE}-hann-cola",
    node=NODE,
    caption="Задача 4: вікна Ганна w(t − kn/2), w(t) = sin²(πt/n), утворюють розбиття одиниці (умова COLA): sin² + cos² = 1. Тому аналіз STFT з таким вікном і синтез overlap-add відновлюють сигнал точно. Справа — крок 0,4n: сума (чорна) коливається, і відновлення спотворює амплітуду.",
)
def hann_cola(rng: np.random.Generator) -> plt.Figure:
    n = 64
    t = np.linspace(0, 6 * n, 3000)
    fig, axes = plt.subplots(1, 2, figsize=(13, 3.6), sharey=True)
    for ax, hop, title in zip(
        axes,
        (n / 2, 0.4 * n),
        (r"крок $n/2$: $\sum_k w=1$", r"крок $0{,}4n$: не COLA"),
        strict=True,
    ):
        ks = range(0, int(6 * n / hop) + 1)
        for k in ks:
            s = t - k * hop
            w = np.where((s >= 0) & (s <= n), np.sin(np.pi * s / n) ** 2, 0.0)
            ax.plot(t, w, color=PALETTE[k % 5], lw=1.2, alpha=0.8)
        ax.plot(t, P.hann_shift_sum(t, n, hop, ks), color=INK, lw=2)
        ax.axvspan(0, n / 2, color=GREY, alpha=0.2)
        ax.axvspan(5 * n + n / 2, 6 * n, color=GREY, alpha=0.2)
        ax.set_title(title, fontsize=11)
        ax.set_xlabel("t")
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-blend",
    node=NODE,
    caption="Задача 5: f = sin на [0, 2π] наближена на кожному з шести інтервалів своїм многочленом Тейлора 3-го степеня (пунктири, поза своїм інтервалом швидко псуються). Склеювання Σαᵢfᵢ (руде) розбиттям одиниці має похибку не більшу за найгіршу локальну (знизу, логарифмічна шкала): αᵢ ≥ 0, Σαᵢ = 1, тож |Σαᵢ(fᵢ − f)| ≤ Σαᵢεᵢ ≤ max εᵢ.",
)
def task_blend(rng: np.random.Generator) -> plt.Figure:
    cover = P.uniform_cover(0, 2 * np.pi, 6, 0.4)
    local = []
    for a, b in cover:
        c = (a + b) / 2

        def g(x, c=c):
            d = x - c
            return np.sin(c) + np.cos(c) * d - np.sin(c) * d**2 / 2 - np.cos(c) * d**3 / 6

        local.append(((a, b), g))
    x = np.linspace(0, 2 * np.pi, 2000)
    bl = P.pu_blend(local, x)
    fig, axes = plt.subplots(
        2, 1, figsize=(10, 6), sharex=True, gridspec_kw={"height_ratios": [2, 1.2]}
    )
    ax = axes[0]
    for k, ((a, b), g) in enumerate(local):
        xs = np.linspace(a - 0.6, b + 0.6, 300)
        ax.plot(xs, g(xs), color=PALETTE[k % 5], ls=":", lw=1.2)
    ax.plot(x, np.sin(x), color=BLUE, lw=3, alpha=0.4, label=r"$f=\sin$")
    ax.plot(x, bl, color=RUST, lw=1.6, label=r"$\sum\alpha_if_i$")
    ax.set_ylim(-1.6, 1.6)
    ax.legend(frameon=False, loc="upper right")
    _spines(ax)
    ax = axes[1]
    ax.semilogy(x, np.abs(bl - np.sin(x)) + 1e-16, color=RUST, lw=1.6, label="похибка склеєного")
    worst = max(
        np.max(
            np.abs(
                g(np.linspace(max(a, 0), min(b, 2 * np.pi), 400))
                - np.sin(np.linspace(max(a, 0), min(b, 2 * np.pi), 400))
            )
        )
        for (a, b), g in local
    )
    ax.axhline(worst, color=INK, ls="--", lw=1, label=r"$\max_i\varepsilon_i$")
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    _spines(ax)
    fig.tight_layout()
    return fig
