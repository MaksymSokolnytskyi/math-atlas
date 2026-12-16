"""Гл. III §11 — варіаційне числення: брахістохрона (перегони-анімація, сім'я циклоїд), шапочка
леми Хаара, J(f₀ + εη), геодезичні циліндра й поверхні обертання (Клеро), обхід перешкоди,
ізопериметрія, трансверсальність, фазовий портрет Гамільтона, задача Діріхле, поверхня Шерка,
катеноїд, метод Рітца."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import variations as V
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

NODE = "an.03.11"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


XB, ZB = 2.0, 1.0


def _race_curves():
    c, ub = V.brachistochrone_through(XB, ZB)
    return [
        ("циклоїда", BLUE, lambda s: V.cycloid(c, s * ub)),
        ("пряма", RUST, lambda s: (XB * s, ZB * s)),
        ("парабола", GREEN, lambda s: (XB * s, ZB * (2 * s - s * s))),
        (
            "чверть еліпса",
            PURPLE,
            lambda s: (XB * (1 - np.cos(np.pi * s / 2)), ZB * np.sin(np.pi * s / 2)),
        ),
    ]


def _arrival_positions(curve, times, n=4000):
    """Положення намистинки в моменти times: інтегруємо dt = ds/√(2gz) по параметру."""
    s = np.linspace(0, 1, n)
    x, z = curve(s)
    ds = np.hypot(np.diff(x), np.diff(z))
    zm = np.maximum((z[:-1] + z[1:]) / 2, 1e-12)
    t = np.r_[0, np.cumsum(ds / np.sqrt(2 * V.G * zm))]
    xi = np.interp(times, t, x, right=np.nan)
    zi = np.interp(times, t, z, right=np.nan)
    return xi, zi, t[-1]


@figure(
    f"{NODE}-brachistochrone-race",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Брахістохрона (с. 369, 384–385). Чотири намистинки одночасно стартують з A = (0, 0) без початкової швидкості й ковзають без тертя до B = (2, 1) (вісь z — вниз). Першою приходить намистинка на циклоїді: вона спершу падає майже вертикально і набирає швидкість, яку потім «витрачає» на горизонтальний шлях. Пряма — найкоротша, але найповільніша з чотирьох. Чверть еліпса з вертикальним стартом програє циклоїді лише ~0.1%: біля мінімуму J змінюється в другому порядку, тож добре наближення майже оптимальне. А крива з горизонтальним стартом дала б нескінченний час, бо ∫ds/√z розбіжний при z ~ s².",
)
def brachistochrone_race(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    curves = _race_curves()
    t_max = max(_arrival_positions(c, [0])[2] for _, _, c in curves)
    times = np.r_[np.linspace(0, t_max * 1.02, 48), np.full(10, t_max * 1.02)]
    data = [(_arrival_positions(c, times), lab, col, c) for lab, col, c in curves]

    def update(i):
        ax.clear()
        for (xi, zi, t_end), lab, col, c in data:
            x, z = c(np.linspace(0, 1, 300))
            ax.plot(x, z, color=col, lw=1.6, label=f"{lab}: {t_end:.3f} с")
            if np.isfinite(xi[i]):
                ax.scatter(xi[i], zi[i], color=col, s=50, zorder=5)
            else:
                ax.scatter(XB, ZB, color=col, s=50, zorder=5)
        ax.scatter([0, XB], [0, ZB], color=INK, s=20, zorder=6)
        ax.text(-0.08, -0.05, "A", fontsize=12)
        ax.text(XB + 0.04, ZB + 0.02, "B", fontsize=12)
        ax.set(xlim=(-0.15, 2.3), ylim=(1.35, -0.12), aspect="equal", title=f"t = {times[i]:.3f} с")
        ax.legend(loc="upper right", frameon=False, fontsize=9)
        _spines(ax)

    return FuncAnimation(fig, update, frames=len(times), blit=False)


@figure(
    f"{NODE}-cycloid-family",
    node=NODE,
    caption="Рис. 10 Шварца (с. 385): усі брахістохрони з початком A = 0 — циклоїди Γ_c, гомотетичні Γ₁ з центром A. Щоб пройти через B, проводимо промінь AB до перетину з першою аркою Γ₁ у точці C; гомотетія з коефіцієнтом |AB|/|AC| переводить Γ₁ у шукану криву. Для пологого B (червоний) точка C лежить на висхідній частині арки: розв'язок опускається нижче B і піднімається до нього, тож x не є функцією z (зауваження 2°, с. 386).",
)
def cycloid_family(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    u = np.linspace(0, 2 * np.pi, 400)
    x1, z1 = V.cycloid(1.0, u)
    ax.plot(x1, z1, color="#999999", lw=1.2, ls="--")
    ax.text(np.pi - 0.3, 2.15, "$\\Gamma_1$", color="#777777")
    for (xb, zb), col in (((1.2, 1.3), BLUE), ((2.0, 1.0), GREEN), ((4.0, 0.6), RUST)):
        c, ub = V.brachistochrone_through(xb, zb)
        x, z = V.cycloid(c, np.linspace(0, ub, 300))
        ax.plot(x, z, color=col, lw=2)
        ax.scatter(xb, zb, color=col, s=40, zorder=5)
        xc, zc = V.cycloid(1.0, ub)
        ax.plot([0, xc], [0, zc], color=col, lw=0.8, ls=":")
        ax.scatter(xc, zc, color=col, s=18, marker="s")
    ax.scatter(0, 0, color=INK, s=25)
    ax.text(-0.15, -0.1, "A", fontsize=12)
    ax.set(aspect="equal", xlim=(-0.3, 6.6), ylim=(2.3, -0.3), xlabel="x", ylabel="z (вниз)")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-haar-bump",
    node=NODE,
    caption="Лема Хаара (с. 379–380), рис. 9 Шварца. Якщо неперервна Φ ≠ 0 у точці x₀, то на малому інтервалі ]x₀ − α, x₀ + α[ вона додатна (після заміни e на −e). Шапочка φ(x) = (α² − (x − x₀)²)² (III, 11; 19) — класу C¹ і зникає поза інтервалом. Тоді ∫⟨Φ, eφ⟩ > 0, і це суперечить (III, 11; 18). Праворуч — варіації f₀ + εφ екстремалі: кінці закріплені, змінюється лише шматок кривої.",
)
def haar_bump(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.8))
    x = np.linspace(0, 1, 600)
    ax = axs[0]
    phi = np.sin(5 * x) * np.exp(-x) + 0.15
    ax.plot(x, phi, color=INK, lw=1.6, label="Φ(x)")
    x0, al = 0.3, 0.12
    b = V.bump(x, x0, al)
    ax.fill_between(x, 0, b / b.max() * 0.8, color=BLUE, alpha=0.3, label="φ (шапочка)")
    ax.axvspan(x0 - al, x0 + al, color=GOLD, alpha=0.12)
    ax.axhline(0, color="#cccccc", lw=0.8)
    ax.legend(frameon=False)
    ax.set(title="Φ > 0 біля x₀, отже ∫Φφ > 0", xlabel="x")
    _spines(ax)
    ax = axs[1]
    f0 = np.sinh(x) / np.sinh(1)
    ax.plot(x, f0, color=INK, lw=2, label="$f_0$")
    for eps, col in ((0.8, BLUE), (-0.8, RUST), (2.0, GREEN)):
        ax.plot(
            x,
            f0 + eps * V.bump(x, 0.55, 0.3) / V.bump(0.55, 0.55, 0.3) * 0.15,
            color=col,
            lw=1.2,
            label=f"ε = {eps:+.1f}",
        )
    ax.scatter([0, 1], [0, 1], color=INK, s=25, zorder=5)
    ax.legend(frameon=False, fontsize=9)
    ax.set(title="$f_0+\\varepsilon\\eta$, $\\eta(a)=\\eta(b)=0$", xlabel="x")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-variation-curve",
    node=NODE,
    caption="Теорема 40 і зауваження 4°. Функція ε ↦ J(f + εη) для L = y'² + y², f(0) = 0, f(1) = 1. На екстремалі f₀ = sh x/sh 1 (синя) похідна в ε = 0 нульова, тобто δJ = 0, і тут це мінімум, бо L опуклий по y'. На не-екстремалі f = x (червона) похідна ненульова: варіацію можна вибрати так, щоб J зменшився. Для L = y² − y'² екстремаль y = sin x/sin 1 — уже не мінімум (фіолетова): умова першого порядку не розрізняє max, min і сідло.",
)
def variation_curve(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    eps = np.linspace(-0.3, 0.3, 61)

    def jcurve(lag, f, df, eta, deta, a=0.0, b=1.0):
        return np.array(
            [
                V.functional(
                    lag,
                    lambda x, e=e: f(x) + e * eta(x),
                    lambda x, e=e: df(x) + e * deta(x),
                    a,
                    b,
                    1201,
                )
                for e in eps
            ]
        )

    def eta(x):
        return np.sin(np.pi * x)

    def deta(x):
        return np.pi * np.cos(np.pi * x)

    def l1(x, y, yp):
        return yp**2 + y**2

    j_ext = jcurve(
        l1, lambda x: np.sinh(x) / np.sinh(1), lambda x: np.cosh(x) / np.sinh(1), eta, deta
    )
    j_lin = jcurve(l1, lambda x: x, np.ones_like, eta, deta)

    def l2(x, y, yp):
        return y**2 - yp**2

    def eta2(x):
        return np.sin(2 * np.pi * x)

    def deta2(x):
        return 2 * np.pi * np.cos(2 * np.pi * x)

    j_sad = jcurve(
        l2, lambda x: np.sin(x) / np.sin(1), lambda x: np.cos(x) / np.sin(1), eta2, deta2
    )
    mid = len(eps) // 2
    ax.plot(eps, j_ext - j_ext[mid], color=BLUE, lw=2, label="екстремаль, L = y'² + y²: мінімум")
    ax.plot(eps, j_lin - j_lin[mid], color=RUST, lw=2, label="f = x — не екстремаль: нахил ≠ 0")
    ax.plot(
        eps,
        j_sad - j_sad[mid],
        color=PURPLE,
        lw=2,
        label="екстремаль, L = y² − y'²: максимум уздовж η",
    )
    slope = (j_lin[mid + 1] - j_lin[mid - 1]) / (eps[mid + 1] - eps[mid - 1])
    ax.plot(eps, slope * eps, color=RUST, lw=0.8, ls="--")
    ax.axhline(0, color="#cccccc", lw=0.8)
    ax.axvline(0, color="#cccccc", lw=0.8)
    ax.set(
        xlabel="ε",
        ylabel="$J(f+\\varepsilon\\eta)-J(f)$",
        title="перша варіація — похідна по ε в нулі",
    )
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-cylinder-geodesics",
    node=NODE,
    caption="Геодезичні циліндра (III, 11; 39–40). Розгортка H(u, v) = (a cos(u/a), a sin(u/a), v) зберігає довжини, тож геодезичні — образи прямих, тобто гвинтові лінії. Точка A має прообрази A_n = A₀ + 2πan·i, тому з A в B веде нескінченно багато геодезичних — образів відрізків A₀B_n. Найкоротша — одна (синя), решта дають лише відносний мінімум довжини. Кожна з них намотується на циліндр n разів, і n — топологічний інваріант.",
)
def cylinder_geodesics(rng: np.random.Generator) -> plt.Figure:
    a = 1.0
    fig = plt.figure(figsize=(11, 4.8))
    ax = fig.add_subplot(1, 2, 1)
    b0 = np.array([1.0, 1.6])
    cols = [BLUE, GREEN, RUST, PURPLE]
    for k in range(-1, 3):
        ax.axvline(2 * np.pi * a * k, color="#dddddd", lw=0.8)
    for n, col in zip((0, 1, -1, 2), cols, strict=True):
        bn = b0 + np.array([2 * np.pi * a * n, 0])
        ax.plot(
            [0, bn[0]], [0, bn[1]], color=col, lw=1.6, label=f"$A_0B_{{{n}}}$: {np.hypot(*bn):.2f}"
        )
        ax.scatter(*bn, color=col, s=25)
    ax.scatter(0, 0, color=INK, s=30)
    ax.text(0.1, -0.25, "$A_0$")
    ax.set(
        xlim=(-7.5, 14.5),
        ylim=(-0.5, 2.2),
        xlabel="u",
        ylabel="v",
        title="розгортка: відрізки $A_0B_n$",
    )
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    _spines(ax)
    ax = fig.add_subplot(1, 2, 2, projection="3d")
    th, zz = np.meshgrid(np.linspace(0, 2 * np.pi, 60), np.linspace(-0.1, 1.8, 10))
    ax.plot_wireframe(a * np.cos(th), a * np.sin(th), zz, color="#dddddd", lw=0.4)
    for n, col in zip((0, 1, -1, 2), cols, strict=True):
        s = np.linspace(0, 1, 400)
        u = s * (b0[0] + 2 * np.pi * a * n)
        v = s * b0[1]
        ax.plot(a * np.cos(u / a), a * np.sin(u / a), v, color=col, lw=1.6)
    ax.scatter([a], [0], [0], color=INK, s=30)
    ax.scatter([a * np.cos(b0[0])], [a * np.sin(b0[0])], [b0[1]], color=INK, s=30)
    ax.set_box_aspect((1, 1, 1))
    ax.set_axis_off()
    ax.set_title("ті самі геодезичні на циліндрі")
    return fig


@figure(
    f"{NODE}-clairaut",
    node=NODE,
    caption="Геодезичні поверхні обертання і теорема Клеро (III, 11; 43–45). На параболоїді z = r² геодезичні, запущені з тієї самої точки під різними кутами, мають сталий момент r cos Φ = k. Тому кожна не опускається нижче паралелі r = |k| (горловина): там Φ = 0, і геодезична повертає вгору. Механічно це збереження моменту імпульсу відносно осі: прискорення частинки, що рухається геодезичною з одиничною швидкістю, нормальне до поверхні й перетинає вісь Oz.",
)
def clairaut(rng: np.random.Generator) -> plt.Figure:
    metric = V.revolution_metric(lambda r: 2 * r)
    fig = plt.figure(figsize=(11, 4.8))
    ax3 = fig.add_subplot(1, 2, 1, projection="3d")
    ax = fig.add_subplot(1, 2, 2)
    rr, th = np.meshgrid(np.linspace(0, 1.6, 25), np.linspace(0, 2 * np.pi, 50))
    ax3.plot_wireframe(rr * np.cos(th), rr * np.sin(th), rr**2, color="#dddddd", lw=0.4)
    for ang, col in zip((0.25, 0.6, 1.0, 1.35), (BLUE, GREEN, RUST, PURPLE), strict=True):
        v0 = np.array([np.cos(ang) / np.sqrt(1 + 4), np.sin(ang) / 1.0]) * np.array([-1, 1])
        t, traj = V.geodesic(metric, [1.5, 0.0], v0, 6.0, n=600)
        keep = traj[:, 0] < 1.6
        r, ph = traj[keep, 0], traj[keep, 1]
        ax3.plot(r * np.cos(ph), r * np.sin(ph), r**2, color=col, lw=1.4)
        k = V.clairaut_invariant(metric, traj[keep])
        ax.plot(t[keep], k, color=col, lw=1.8, label=f"k = {k[0]:.3f}")
        ax.plot(t[keep], r, color=col, lw=0.8, ls="--")
        ax.axhline(abs(k[0]), color=col, lw=0.5, ls=":")
    ax3.set_box_aspect((1, 1, 0.8))
    ax3.set_axis_off()
    ax3.set_title("геодезичні на параболоїді $z=r^2$")
    ax.set(xlabel="довжина дуги s", title="суцільні — $r\\cos\\Phi$ (стале), пунктир — r(s)")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-obstacle",
    node=NODE,
    caption="Приклад с. 390–391: у V = {x² + y² > 1} між A = (2, 0) і B = (−2, 0) геодезичної немає. Рівняння Ейлера тут дає прямі, а пряма AB проходить крізь «дірку». У замиканні V̄ найкоротший шлях існує, і їх два, симетричні: дотичний відрізок AC, дуга кола CD, дотичний відрізок DB. Дуга CD рівнянню Ейлера не задовольняє: V̄ — не многовид, і теорема 40 не застосовна. Сірі — довші криві з V.",
)
def obstacle(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 4.6))
    t = np.linspace(0, 2 * np.pi, 300)
    ax.fill(np.cos(t), np.sin(t), color="#eeeeee")
    ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.2)
    th = np.arccos(1 / 2)  # дотична з A = (2, 0): точка C під кутом arccos(1/2)
    for sgn, col in ((1, BLUE), (-1, GREEN)):
        c = np.array([np.cos(th), sgn * np.sin(th)])
        d = np.array([-np.cos(th), sgn * np.sin(th)])
        arc = np.linspace(th, np.pi - th, 100)
        ax.plot([2, c[0]], [0, c[1]], color=col, lw=2)
        ax.plot(np.cos(arc), sgn * np.sin(arc), color=col, lw=2)
        ax.plot([d[0], -2], [d[1], 0], color=col, lw=2)
    for h in (1.3, 1.7):
        s = np.linspace(-2, 2, 200)
        ax.plot(s, h * (1 - (s / 2) ** 2) ** 0.6, color="#bbbbbb", lw=0.9)
    ax.plot([-2, 2], [0, 0], color=RUST, lw=1, ls="--")
    length = 2 * np.sqrt(3) + (np.pi - 2 * th)
    ax.text(-0.9, -1.5, f"min довжина = 2√3 + π/3 ≈ {length:.3f}", fontsize=9)
    ax.scatter([2, -2], [0, 0], color=INK, s=30, zorder=5)
    ax.text(2.05, 0.08, "A")
    ax.text(-2.2, 0.08, "B")
    ax.set(
        aspect="equal",
        xlim=(-2.4, 2.4),
        ylim=(-1.7, 2.0),
        title="мінімум досягається на краю $\\bar V$",
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-isoperimetric",
    node=NODE,
    caption="Ізопериметрична задача (теорема 41, с. 393–394). Ліворуч — дискретна теорема 41: випадковий восьмикутник із периметром 6 після максимізації площі при сталому периметрі стає правильним. Праворуч — відношення 4πS/l² для правильних n-кутників росте до 1, але не досягає його. Випадкові многокутники лежать нижче, що ілюструє нерівність S ≤ l²/4π (III, 11; 51), рівність у якій — лише для кола.",
)
def isoperimetric(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.2))
    ax = axs[0]
    t = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    p0 = np.c_[1.6 * np.cos(t), 0.7 * np.sin(t)] + rng.normal(scale=0.08, size=(8, 2))
    p0 *= 6 / V.polygon_perimeter(p0)
    p = V.maximize_polygon_area(p0, 6.0)
    p -= p.mean(0)
    for poly, col, lab in ((p0 - p0.mean(0), RUST, "старт"), (p, BLUE, "max S")):
        q = np.vstack([poly, poly[:1]])
        ax.plot(
            q[:, 0],
            q[:, 1],
            color=col,
            lw=1.8,
            marker="o",
            ms=3,
            label=f"{lab}: 4πS/l² = {V.isoperimetric_ratio(poly):.4f}",
        )
    r = 6 / (2 * np.pi)
    ax.plot(
        r * np.cos(np.linspace(0, 2 * np.pi, 200)),
        r * np.sin(np.linspace(0, 2 * np.pi, 200)),
        color="#bbbbbb",
        lw=0.8,
        ls="--",
    )
    ax.legend(frameon=False, fontsize=9, loc="lower center")
    ax.set(
        aspect="equal",
        title="периметр 6: оптимум — правильний 8-кутник",
        xlim=(-1.6, 1.6),
        ylim=(-1.6, 1.3),
    )
    _spines(ax)
    ax = axs[1]
    ns = np.arange(3, 41)
    ax.plot(
        ns,
        [np.pi / (n * np.tan(np.pi / n)) for n in ns],
        color=BLUE,
        lw=2,
        label="правильні n-кутники",
    )
    for n in (4, 8, 16, 32):
        vals = [
            V.isoperimetric_ratio(
                rng.normal(size=(n, 2)) * 0.2
                + np.c_[
                    np.cos(np.linspace(0, 2 * np.pi, n, endpoint=False)),
                    np.sin(np.linspace(0, 2 * np.pi, n, endpoint=False)),
                ]
            )
            for _ in range(40)
        ]
        ax.scatter(np.full(40, n) + rng.uniform(-0.4, 0.4, 40), vals, color=RUST, s=8, alpha=0.6)
    ax.axhline(1, color=INK, lw=0.8, ls="--")
    ax.text(25, 1.005, "коло: 4πS = l²", fontsize=9)
    ax.set(xlabel="n", ylabel="4πS/l²", ylim=(0.55, 1.03), title="S ≤ l²/4π")
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-transversality",
    node=NODE,
    caption="Змінні кінці й трансверсальність (наслідок 2 теореми 43, с. 404–406). Варіація довжини геодезичної (III, 11; 87): δl = (t(B)|δB) − (t(A)|δA) — та сама формула, що й для відрізка прямої. Найкоротша крива між підмноговидами 𝒜 і ℬ — геодезична, нормальна до 𝒜 в A і до ℬ у B. Тут 𝒜 — еліпс, ℬ — синусоїда. Найкоротший відрізок (синій) перпендикулярний до обох кривих, а сірі хорди довші.",
)
def transversality(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.4, 4.6))
    t = np.linspace(0, 2 * np.pi, 600)
    ell = np.c_[1.2 * np.cos(t) - 1.5, 0.7 * np.sin(t)]
    s = np.linspace(0.6, 3.6, 600)
    sin_c = np.c_[s, 1.6 + 0.4 * np.sin(2.2 * s)]
    d = np.linalg.norm(ell[:, None, :] - sin_c[None, :, :], axis=-1)
    i, j = np.unravel_index(np.argmin(d), d.shape)
    ax.plot(ell[:, 0], ell[:, 1], color=INK, lw=2)
    ax.plot(sin_c[:, 0], sin_c[:, 1], color=INK, lw=2)
    for ii, jj in ((80, 120), (150, 300), (40, 450), (20, 60)):
        ax.plot(*np.c_[ell[ii], sin_c[jj]], color="#c8c8c8", lw=0.8)
    ax.plot(*np.c_[ell[i], sin_c[j]], color=BLUE, lw=2.2)
    seg = (sin_c[j] - ell[i]) / np.linalg.norm(sin_c[j] - ell[i])
    for p, tang, sgn in (
        (ell[i], ell[(i + 1) % 600] - ell[i - 1], 1),
        (sin_c[j], sin_c[j + 1] - sin_c[j - 1], -1),
    ):
        tang = tang / np.linalg.norm(tang)
        ax.plot(*np.c_[p - 0.4 * tang, p + 0.4 * tang], color=GOLD, lw=1)
        q = p + sgn * 0.12 * seg  # позначка прямого кута
        ax.plot(*np.c_[q, q + 0.12 * tang, p + 0.12 * tang], color=GOLD, lw=0.8)
    ax.text(-2.4, 0.9, "$\\mathcal{A}$", fontsize=14)
    ax.text(3.2, 2.2, "$\\mathcal{B}$", fontsize=14)
    ax.set(
        aspect="equal",
        xlim=(-2.9, 3.8),
        ylim=(-0.9, 2.3),
        title="найкоротший шлях між кривими нормальний до обох",
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-hamilton-phase",
    node=NODE,
    caption="Теорема 45 і застосування до механіки (с. 406–410). Маятник: L = q'²/2 + cos q, p = ∂L/∂q' = q', H = p²/2 − cos q = T + U (III, 11; 102). Траєкторії рівнянь Гамільтона q' = ∂H/∂p, p' = −∂H/∂q (III, 11; 93) лежать на лініях рівня H, бо H — перший інтеграл. Праворуч — енергія вздовж чисельного розв'язку. Симплектичний leapfrog тримає H з обмеженою похибкою, а явний Ейлер систематично «накачує» енергію.",
)
def hamilton_phase(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.3))
    ax = axs[0]
    qq, pp = np.meshgrid(np.linspace(-np.pi * 1.5, np.pi * 1.5, 400), np.linspace(-2.6, 2.6, 300))
    h = pp**2 / 2 - np.cos(qq)
    ax.contour(qq, pp, h, levels=np.linspace(-0.95, 2.5, 18), colors="#c8c8c8", linewidths=0.7)
    ax.contour(qq, pp, h, levels=[1.0], colors=[RUST], linewidths=1.5)
    q, p = V.leapfrog(np.sin, lambda p: p, 2.0, 0.0, 0.05, 400)
    ax.plot(q, p, color=BLUE, lw=1.6)
    ax.text(-4.4, 2.2, "сепаратриса H = 1", color=RUST, fontsize=9)
    ax.set(xlabel="q", ylabel="p", title="лінії рівня H = p²/2 − cos q")
    _spines(ax)
    ax = axs[1]
    dt, n = 0.05, 2000
    q, p = V.leapfrog(np.sin, lambda p: p, 2.0, 0.0, dt, n)
    qe, pe = np.empty(n + 1), np.empty(n + 1)
    qe[0], pe[0] = 2.0, 0.0
    for k in range(n):
        qe[k + 1] = qe[k] + dt * pe[k]
        pe[k + 1] = pe[k] - dt * np.sin(qe[k])
    ts = np.arange(n + 1) * dt
    ax.plot(ts, p**2 / 2 - np.cos(q), color=BLUE, lw=1.4, label="leapfrog (симплектичний)")
    ax.plot(ts, pe**2 / 2 - np.cos(qe), color=RUST, lw=1.4, label="явний Ейлер")
    ax.set(xlabel="t", ylabel="H", title="закон збереження енергії", ylim=(0.3, 3.0))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-dirichlet",
    node=NODE,
    caption="Задача Діріхле (III, 11; 111–113): серед функцій із заданими значеннями на межі мінімум інтеграла Діріхле ∫|∇f|² дає гармонічна функція, Δf = 0. Ліворуч — дискретний розв'язок на квадраті з межовими даними sin(3πx) на верхній стороні й нулем на інших. Праворуч — енергія Діріхле збурень f + εg (g = 0 на межі): мінімум у ε = 0. Ріман вважав існування мінімуму очевидним, але одинична куля нескінченновимірного простору некомпактна (виноска с. 415).",
)
def dirichlet(rng: np.random.Generator) -> plt.Figure:
    n = 61
    xs = np.linspace(0, 1, n)
    bnd = np.zeros((n, n))
    bnd[:, -1] = np.sin(3 * np.pi * xs)
    u = V.dirichlet_solve(bnd, iters=4000, tol=1e-9)
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.2))
    ax = axs[0]
    im = ax.imshow(u.T, origin="lower", extent=(0, 1, 0, 1), cmap="RdBu_r", vmin=-1, vmax=1)
    ax.contour(xs, xs, u.T, levels=np.linspace(-0.9, 0.9, 13), colors="k", linewidths=0.4)
    fig.colorbar(im, ax=ax, shrink=0.8)
    ax.set(title="гармонічна f, f = sin 3πx зверху", xlabel="x", ylabel="y")
    ax = axs[1]
    h = xs[1] - xs[0]
    xx, yy = np.meshgrid(xs, xs, indexing="ij")
    g = np.sin(np.pi * xx) * np.sin(2 * np.pi * yy)
    eps = np.linspace(-0.4, 0.4, 41)
    ax.plot(eps, [V.dirichlet_energy(u + e * g, h) for e in eps], color=BLUE, lw=2)
    ax.axvline(0, color="#cccccc", lw=0.8)
    ax.set(
        xlabel="ε",
        ylabel="$\\int|\\nabla(f+\\varepsilon g)|^2$",
        title="мінімум енергії — у гармонічної f",
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-minimal-surfaces",
    node=NODE,
    caption="Мінімальні поверхні (III, 11; 108–110) — поверхні нульової середньої кривини. Ліворуч — поверхня Шерка z = ln cos y − ln cos x: її рівняння виконується тотожно (тест і Lean `scherk_minimal`). Праворуч — катеноїд, мильна плівка між двома кільцями. Існування мінімуму навіть для такої простої межі не гарантоване (задача 1): при великій відстані між кільцями катеноїда немає, і плівка рветься на два диски.",
)
def minimal_surfaces(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(11, 4.8))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    x, y = np.meshgrid(np.linspace(-1.45, 1.45, 60), np.linspace(-1.45, 1.45, 60))
    z = np.clip(V.scherk(x, y), -4, 4)
    ax.plot_surface(x, y, z, cmap="viridis", linewidth=0, alpha=0.9, rasterized=True)
    ax.set_title("поверхня Шерка")
    ax.set_axis_off()
    ax = fig.add_subplot(1, 2, 2, projection="3d")
    c = max(V.catenoid_params(1.0, 0.5))
    xx, th = np.meshgrid(np.linspace(-0.5, 0.5, 30), np.linspace(0, 2 * np.pi, 60))
    rr = c * np.cosh(xx / c)
    ax.plot_surface(
        xx, rr * np.cos(th), rr * np.sin(th), color=BLUE, alpha=0.7, linewidth=0, rasterized=True
    )
    for x0 in (-0.5, 0.5):
        t = np.linspace(0, 2 * np.pi, 100)
        ax.plot(np.full(100, x0), np.cos(t), np.sin(t), color=RUST, lw=2)
    ax.set_box_aspect((1, 2, 2))
    ax.set_title(f"катеноїд між кільцями, c = {c:.3f}")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-catenoid",
    node=NODE,
    caption="Задача 1. Мильна плівка між кільцями радіуса R = 1 на x = ±h. Ліворуч — при h = 0.5 рівняння Ейлера (ланцюгова лінія y = c·ch(x/c)) має два розв'язки: пологий катеноїд (мінімум площі) і глибокий (сідло). Праворуч — площі як функції h. Обидві гілки зливаються при h ≈ 0.6627 і зникають. Пунктир — розв'язок Гольдшмідта (два диски, 2πR²): він не гладкий, а при h > 0.528 має меншу площу, ніж пологий катеноїд.",
)
def catenoid(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    x = np.linspace(-0.5, 0.5, 200)
    for c, col, lab in zip(
        sorted(V.catenoid_params(1.0, 0.5)),
        (RUST, BLUE),
        ("глибокий (сідло)", "пологий (min)"),
        strict=True,
    ):
        ax.plot(x, c * np.cosh(x / c), color=col, lw=2, label=f"{lab}, c = {c:.3f}")
        ax.plot(x, -c * np.cosh(x / c), color=col, lw=2)
    ax.plot([-0.5, -0.5], [-1, 1], color=INK, lw=3)
    ax.plot([0.5, 0.5], [-1, 1], color=INK, lw=3)
    ax.legend(frameon=False, fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.06))
    ax.set(
        aspect="equal", xlim=(-0.8, 0.8), ylim=(-1.15, 1.15), title="переріз: дві ланцюгові лінії"
    )
    _spines(ax)
    ax = axs[1]
    hs = np.linspace(0.05, V.CATENOID_CRITICAL - 1e-4, 200)
    hi, lo = [], []
    for h in hs:
        cs = sorted(V.catenoid_params(1.0, h))
        lo.append(V.catenoid_area(cs[-1], h))
        hi.append(V.catenoid_area(cs[0], h) if len(cs) > 1 else np.nan)
    ax.plot(hs, lo, color=BLUE, lw=2, label="пологий катеноїд")
    ax.plot(hs, hi, color=RUST, lw=2, label="глибокий катеноїд")
    ax.axhline(2 * np.pi, color=INK, lw=1, ls="--", label="два диски, 2πR²")
    ax.axvline(V.CATENOID_CRITICAL, color=GOLD, lw=1)
    ax.text(V.CATENOID_CRITICAL - 0.11, 4.5, "h* ≈ 0.663", color=GOLD, fontsize=9)
    ax.set(
        xlabel="h (піввідстань)", ylabel="площа", ylim=(0, 9), title="площі гілок і межа існування"
    )
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-ritz",
    node=NODE,
    caption="Задача 3 і прямий метод Рітца. Замість рівняння Ейлера мінімізуємо дискретний функціонал на сітці з n відрізків, L = y'² + y², y(0) = 0, y(1) = 1. Ліворуч — дискретні мінімізатори при n = 4, 8 і точна екстремаль sh x/sh 1. Праворуч — похибка спадає як h², тобто вчетверо при подвоєнні n. Той самий прямий метод — основа методу скінченних елементів і Deep Ritz (нейромережа як пробна функція).",
)
def ritz(rng: np.random.Generator) -> plt.Figure:
    def lag(x, y, yp):
        return yp**2 + y**2

    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.2))
    ax = axs[0]
    xf = np.linspace(0, 1, 200)
    ax.plot(xf, np.sinh(xf) / np.sinh(1), color=INK, lw=2, label="sh x / sh 1")
    for n, col in ((4, RUST), (8, BLUE)):
        x, y = V.ritz_minimize(lag, 0, 1, 0, 1, n)
        ax.plot(x, y, color=col, lw=1.2, marker="o", ms=4, label=f"n = {n}")
    ax.legend(frameon=False)
    ax.set(xlabel="x", title="дискретні мінімізатори")
    _spines(ax)
    ax = axs[1]
    ns = np.array([4, 8, 16, 32, 64])
    errs = []
    for n in ns:
        x, y = V.ritz_minimize(lag, 0, 1, 0, 1, int(n))
        errs.append(np.max(np.abs(y - np.sinh(x) / np.sinh(1))))
    ax.loglog(ns, errs, color=BLUE, lw=2, marker="o")
    ax.loglog(ns, errs[0] * (ns[0] / ns) ** 2, color="#bbbbbb", ls="--", label="$\\propto h^2$")
    ax.legend(frameon=False)
    ax.set(xlabel="n", ylabel="max похибка", title="збіжність O(h²)")
    _spines(ax)
    fig.tight_layout()
    return fig
