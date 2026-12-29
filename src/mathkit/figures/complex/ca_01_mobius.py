"""Шабат, ч. 1, §3, пп. 8–10 — дробово-лінійні відображення: поворот сфери, чотири типи руху, симетричні точки,
паркет у крузі Лобачевського; діаграма Сміта, зсунута жила кабелю, стійкість цифрового фільтра."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle

from mathkit.core import mobius as M
from mathkit.core.riemann_sphere import from_sphere, to_sphere
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.01.03"
GREY = "#bbbbbb"
PALE = "#e6e1d3"
LIGHT = "#fbfaf5"


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _ease(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def _clip(z, reach: float) -> np.ndarray:
    """Далекі точки замінюємо пропуском, щоб лінія не перетинала рисунок навскіс."""
    z = np.asarray(z, dtype=complex)
    with np.errstate(invalid="ignore"):
        return np.where(np.abs(z) < reach, z, np.nan)


@figure(
    f"{NODE}-turn",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Відображення $w=\\frac1z$ — це поворот сфери Рімана на $180°$ навколо осі через образи точок $1$ і $-1$. Ліворуч сфера повертається, праворуч видно, що діється на площині. У кожну мить кола й прямі лишаються колами або прямими, а кути — кутами.",
)
def turn(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.0, 4.3), layout="constrained", width_ratios=(1, 1.15)
    )
    t = np.exp(1j * np.linspace(0, 2 * np.pi, 361))
    line = np.tan(np.linspace(-1.5707, 1.5707, 361))
    shapes = [
        (0.5 * t, BLUE),
        (t, INK),
        (2 * t, BLUE),
        (line + 0j, GREEN),
        (1j * line, GREEN),
        (1.4 + 0.9j + 0.7 * t, RUST),
        (0.8 + 1j * line, GOLD),
    ]
    points = [to_sphere(z) - [0, 0, 0.5] for z, _ in shapes]
    e, f = math.sin(0.35), math.cos(0.35)
    c, s = math.cos(-0.9), math.sin(-0.9)
    cam = np.array([[-s, c, 0], [-e * c, -e * s, f], [f * c, f * s, e]])
    a.add_patch(Circle((0, 0), 0.5, facecolor=PALE, edgecolor=INK, lw=1.2, zorder=1))
    axis = cam @ [0.5, 0, 0]
    a.plot(
        [-1.35 * axis[0], 1.35 * axis[0]],
        [-1.35 * axis[1], 1.35 * axis[1]],
        color=PURPLE,
        lw=1.6,
        ls="--",
        zorder=0,
    )
    front, back, flat = [], [], []
    for _, tone in shapes:
        back.append(a.plot([], [], color=tone, lw=0.9, alpha=0.35, zorder=2)[0])
        front.append(a.plot([], [], color=tone, lw=1.9, zorder=4)[0])
        flat.append(b.plot([], [], color=tone, lw=1.9)[0])
    b.plot([1, -1], [0, 0], "o", color=PURPLE, ms=6, zorder=6)
    _bare(a, (-0.66, 0.66), (-0.62, 0.62))
    _bare(b, (-3.1, 3.1), (-2.7, 2.7))

    def draw(k):
        turned = np.pi * (_ease((k - 8) / 50) + _ease((k - 74) / 50))
        co, si = math.cos(turned), math.sin(turned)
        spin = np.array([[1, 0, 0], [0, co, -si], [0, si, co]])
        for p, u, v, w in zip(points, front, back, flat, strict=True):
            q = p @ spin.T
            x, y, depth = cam @ q.T
            u.set_data(np.where(depth > 0, x, np.nan), y)
            v.set_data(np.where(depth > 0, np.nan, x), y)
            z = _clip(from_sphere(q + np.array([0, 0, 0.5 - 1e-9])), 30)
            w.set_data(z.real, z.imag)
        return []

    return FuncAnimation(fig, draw, frames=132)


@figure(
    f"{NODE}-types",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чотири типи дробово-лінійних відображень. Перші три мають дві нерухомі точки (чорні) і в зручній координаті є множенням на $\\lambda$: поворот ($|\\lambda|=1$), розтяг ($\\lambda>0$), обидва разом. В останнього нерухома точка одна, це переодягнений зсув $z+1$.",
)
def types(rng):
    fig, axes = plt.subplots(1, 4, figsize=(10.4, 2.95), layout="constrained")
    g = np.linspace(-2, 2, 240)
    z = g + 1j * g[:, None]
    zeta = (z + 1) / (z - 1)
    u, v = np.log(np.abs(zeta)), np.angle(zeta)
    inv = 1 / z
    tones = np.array([plt.matplotlib.colors.to_rgb(x) for x in (LIGHT, BLUE)])
    tones[1] = 0.55 * tones[1] + 0.45
    names = ("еліптичне", "гіперболічне", "локсодромічне", "параболічне")
    images = []
    for ax, name in zip(axes, names, strict=True):
        images.append(ax.imshow(np.zeros((240, 240, 3)), extent=(-2, 2, -2, 2), origin="lower"))
        ends = [0] if name == names[3] else [-1, 1]
        ax.plot(ends, [0] * len(ends), "o", color=INK, ms=5)
        ax.set_title(name, fontsize=12)
        ax.set_axis_off()
    cell = np.pi / 6

    def draw(k):
        t = k / 48 * 2 * cell
        grids = (
            (u, v - t),
            (u - t, v),
            (u - t, v - t),
            (1.6 * inv.real - t, 1.6 * inv.imag),
        )
        for im, (p, q) in zip(images, grids, strict=True):
            im.set_data(tones[((np.floor(p / cell) + np.floor(q / cell)) % 2).astype(int)])
        return []

    return FuncAnimation(fig, draw, frames=48)


@figure(
    f"{NODE}-symmetric",
    node=NODE,
    caption="Точки $z$ і $z^*$, симетричні відносно кола $\\Gamma$ (чорне). Кожне коло через обидві точки (сині) перетинає $\\Gamma$ під прямим кутом. Іржаві кола — ті, відносно яких $z$ і $z^*$ теж симетричні. Праворуч той самий рисунок після відображення $\\zeta=\\frac{z-a}{z-a^*}$: промені й концентричні кола.",
)
def symmetric(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.0, 4.0), layout="constrained")
    p = 0.55
    q = 1 / p
    ts = np.linspace(-math.pi, math.pi, 1201)[1:-1]
    m = np.array([[1, -p], [1, -q]])
    back = np.linalg.inv(m)
    for angle in np.arange(0, np.pi, np.pi / 8):
        ray = np.r_[-np.geomspace(1e4, 1e-4, 500), np.geomspace(1e-4, 1e4, 500)] * np.exp(
            1j * angle
        )
        z = _clip(M.apply(back, ray), 40)
        a.plot(z.real, z.imag, color=BLUE, lw=1.1)
        b.plot(*_line(angle), color=BLUE, lw=1.1)
    for r in np.exp(np.arange(-5, 6) * 0.42) * p:
        z = _clip(M.apply(back, r * np.exp(1j * ts)), 40)
        a.plot(z.real, z.imag, color=RUST, lw=1.0)
        b.add_patch(Circle((0, 0), r, fill=False, color=RUST, lw=1.0))
    a.add_patch(Circle((0, 0), 1, fill=False, color=INK, lw=2.4, zorder=5))
    b.add_patch(Circle((0, 0), p, fill=False, color=INK, lw=2.4, zorder=5))
    a.plot([p, q], [0, 0], "o", color=INK, ms=6, zorder=6)
    a.text(
        p - 0.05,
        0.16,
        "$z$",
        fontsize=15,
        bbox={"fc": LIGHT, "ec": "none", "pad": 1},
        ha="center",
        zorder=7,
    )
    a.text(
        q + 0.05,
        0.16,
        "$z^*$",
        fontsize=15,
        bbox={"fc": LIGHT, "ec": "none", "pad": 1},
        ha="center",
        zorder=7,
    )
    a.text(-1.02, 0.72, "$\\Gamma$", fontsize=16)
    b.plot(0, 0, "o", color=INK, ms=6, zorder=6)
    _bare(a, (-1.5, 3.1), (-1.9, 1.9))
    _bare(b, (-1.7, 1.7), (-1.6, 1.6))
    return fig


def _line(angle: float):
    r = np.array([-3.0, 3.0])
    return r * math.cos(angle), r * math.sin(angle)


@figure(
    f"{NODE}-disk",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Паркет із правильних восьмикутників, по три у вершині. На звичайній площині такого немає: там у вершині сходяться три шестикутники. Круг рухає група автоморфізмів $\\frac{z-a}{1-\\bar az}$. Для мешканця круга всі плитки однакові, а край нескінченно далеко; «зменшення» — лише наше враження.",
)
def disk(rng):
    n = 420
    g = np.linspace(-1.01, 1.01, n)
    z = g + 1j * g[:, None]
    fig, ax = plt.subplots(figsize=(4.9, 4.9), layout="constrained")
    centre, radius = M.tiling_mirror(8, 3)
    way = 2 * float(M.hyperbolic_distance(0, centre - radius))
    inside = np.abs(z) < 1
    rgb = [np.array(plt.matplotlib.colors.to_rgb(c)) for c in (LIGHT, BLUE)]
    rgb[1] = 0.62 * rgb[1] + 0.38
    image = ax.imshow(np.ones((n, n, 3)), extent=(-1.01, 1.01, -1.01, 1.01), origin="lower")
    ax.add_patch(Circle((0, 0), 1, fill=False, color=INK, lw=1.4))
    _bare(ax, (-1.02, 1.02), (-1.02, 1.02))
    rust = np.array(plt.matplotlib.colors.to_rgb(RUST))
    frames = 60

    def draw(k):
        tau = math.tanh(way * k / frames / 2)
        w = np.where(inside, (z - tau) / (1 - tau * z), 0)
        odd, fold = M.tiling_parity(w, 8, 3)
        paint = np.where(odd[..., None], rgb[1], rgb[0])
        edge = np.abs(
            np.abs(fold - centre) - radius
        )  # межа восьмикутника — у згорнутому трикутнику
        size = (1 - np.abs(fold) ** 2) / np.maximum(1 - np.abs(z) ** 2, 1e-4)
        thick = edge / size < 0.0045
        paint = np.where(thick[..., None], rust, paint)
        image.set_data(
            np.where(inside[..., None], paint, np.array(plt.matplotlib.colors.to_rgb("#faf8f3")))
        )
        return []

    return FuncAnimation(fig, draw, frames=frames)


def _smith_net(ax):
    t = np.tan(np.linspace(-1.5705, 1.5705, 700))
    for r in (0, 0.2, 0.5, 1, 2, 5):
        w = M.reflection(r + 1j * t)
        ax.plot(w.real, w.imag, color=INK if r == 0 else GREY, lw=1.6 if r == 0 else 0.8)
    far = np.r_[np.linspace(0, 5, 200), np.geomspace(5.1, 1e4, 200)]
    for x in (0.2, 0.5, 1, 2, 5):
        for sign in (1, -1):
            w = M.reflection(far + 1j * sign * x)
            ax.plot(w.real, w.imag, color=GREY, lw=0.8)
    ax.plot([-1, 1], [0, 0], color=GREY, lw=0.8)


@figure(
    f"{NODE}-smith",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Діаграма Сміта: права півплощина опорів, згорнута в круг. Відстань від центра — частка відбитої хвилі. Антена (іржава точка) відбиває $38\\%$ потужності. Послідовна котушка веде по колу сталого опору (синє), паралельний конденсатор — по колу сталої провідності (зелене), просто в центр. Праворуч потужність, що доходить до антени.",
)
def smith(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.0, 4.3), layout="constrained", width_ratios=(1.2, 1)
    )
    _smith_net(a)
    load = 0.5 - 1j
    s = np.linspace(0, 1, 60)
    coil = load + 1.5j * s
    cap = 1 / (1 / coil[-1] + 1j * s)
    path = np.r_[coil, cap]
    w = M.reflection(path)
    t = np.exp(1j * np.linspace(0, 2 * np.pi, 200))
    a.plot((0.5 + 0.5 * t).real - 1, (0.5 * t).imag, color=GREEN, lw=1, ls=":")
    first = a.plot([], [], color=BLUE, lw=3)[0]
    second = a.plot([], [], color=GREEN, lw=3)[0]
    a.plot(w[0].real, w[0].imag, "o", color=RUST, ms=9, mec=INK, mew=0.7, zorder=6)
    dot = a.plot([], [], "o", color=GOLD, ms=9, mec=INK, mew=0.7, zorder=7)[0]
    a.plot(0, 0, "+", color=INK, ms=12, mew=1.8)
    _bare(a, (-1.05, 1.05), (-1.05, 1.05))
    f = np.linspace(60, 140, 300)
    omega = 2 * np.pi * f * 1e6
    ell, c = M.l_match(25 - 50j, 50, 1e8)
    cx = 1 / (2 * np.pi * 1e8 * 50)  # антена: 25 Ом і ємність з опором −50 Ом на 100 МГц
    z = 25 + 1 / (1j * omega * cx)
    bare = 1 - np.abs(M.reflection(z / 50)) ** 2
    fixed = 1 - np.abs(M.reflection(1 / (1 / (z + 1j * omega * ell) + 1j * omega * c) / 50)) ** 2
    b.plot(f, bare, color=RUST, lw=2, label="без узгодження")
    late = b.plot([], [], color=GREEN, lw=2.4, label="з котушкою й конденсатором")[0]
    b.set(xlabel="частота, МГц", ylabel="частка потужності", ylim=(0, 1.22), xlim=(60, 140))
    b.set_yticks([0, 0.25, 0.5, 0.75, 1])
    b.legend(loc="upper left", fontsize=10)

    def draw(k):
        n = min(max(k - 8, 0), 119)
        first.set_data(w[: min(n, 59) + 1].real, w[: min(n, 59) + 1].imag)
        second.set_data(w[60 : max(n, 59) + 1].real, w[60 : max(n, 59) + 1].imag)
        dot.set_data([w[n].real], [w[n].imag])
        m = int(300 * _ease((k - 124) / 20))
        late.set_data(f[:m], fixed[:m])
        return []

    return FuncAnimation(fig, draw, frames=160)


@figure(
    f"{NODE}-cable",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Жила кабелю зсунута від осі. Дробово-лінійне відображення, яке відправляє спільну пару симетричних точок (чорні) у $0$ і $\\infty$, робить кола концентричними, а там поле відоме з підручника. Сині лінії — сталий потенціал, іржаві — силові. Де проміжок вузький, лінії згущуються: там ізоляцію проб'є найперше.",
)
def cable(rng):
    outer, inner, shift = 1.0, 0.2, 0.5
    p, _ = M.common_mirror_points(outer, inner, shift)
    fig, ax = plt.subplots(figsize=(5.0, 4.8), layout="constrained")
    m = M.disk_map(p)  # тут p·q = 1
    back = np.linalg.inv(m)
    big = abs(complex(M.apply(m, outer)))
    small = abs(complex(M.apply(m, shift + inner)))
    t = np.exp(1j * np.linspace(0, 2 * np.pi, 361))
    rings = [M.apply(back, r * t) for r in np.geomspace(small, big, 8)]
    rays = [
        M.apply(back, np.geomspace(small, big, 80) * np.exp(1j * x))
        for x in np.arange(24) * np.pi / 12
    ]
    lines = [ax.plot([], [], color=BLUE, lw=1.0)[0] for _ in rings]
    beams = [ax.plot([], [], color=RUST, lw=1.0)[0] for _ in rays]
    shell = ax.plot([], [], color=INK, lw=3)[0]
    core = ax.fill([0], [0], color=GOLD, ec=INK, lw=1.4, zorder=4)[0]
    spot = ax.plot([], [], "o", color=INK, ms=5, zorder=6)[0]
    _bare(ax, (-1.12, 1.12), (-1.08, 1.08))

    def draw(k):
        s = _ease((k - 10) / 45) - _ease((k - 75) / 40)
        now = M.disk_map(p * s)
        for curve, z in zip([*lines, *beams], [*rings, *rays], strict=True):
            w = M.apply(now, z)
            curve.set_data(w.real, w.imag)
        w = M.apply(now, rings[-1])
        shell.set_data(w.real, w.imag)
        w = M.apply(now, rings[0])
        core.set_xy(np.stack([w.real, w.imag], -1))
        w = complex(M.apply(now, p))
        spot.set_data([w.real], [w.imag])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-filter",
    node=NODE,
    caption="Як аналоговий фільтр стає цифровим. Ліворуч: білінійне перетворення згортає ліву півплощину в круг, тож стійкий фільтр лишається стійким. Наївна заміна $z=1+sT$ переводить межу стійкості в штрихову пряму поза кругом: стійке стає нестійким. Праворуч: частотна вісь стискається тангенсом, тому зріз з'їжджає з $2500$ на $1977$ Гц (іржава); підправлений фільтр (синя) влучає.",
)
def filters(rng):
    fig, (a, b, c) = plt.subplots(
        1, 3, figsize=(10.6, 3.5), layout="constrained", width_ratios=(1, 1, 1.35)
    )
    y = np.linspace(-3, 3, 200)
    depth = np.r_[-np.geomspace(60, 0.001, 200), 0]
    a.fill_betweenx([-3, 3], -3, 0, color=PALE, lw=0)
    b.add_patch(Circle((0, 0), 1, facecolor=PALE, edgecolor=INK, lw=1.8))
    b.add_patch(Circle((0, 0), 1, fill=False, edgecolor=INK, lw=1.8))
    a.plot([0, 0], [-3, 3], color=INK, lw=1.8)
    for x in (-0.5, -1, -2):
        a.plot([x, x], [-3, 3], color=BLUE, lw=1.2)
        w = M.bilinear(x + 1j * np.tan(np.linspace(-1.5705, 1.5705, 500)), 1.0)
        b.plot(w.real, w.imag, color=BLUE, lw=1.2)
    for v in (-2, -1, 0, 1, 2):
        a.plot([-3, 0], [v, v], color=RUST, lw=1.0)
        w = M.bilinear(depth + 1j * v, 1.0)
        b.plot(w.real, w.imag, color=RUST, lw=1.0)
    b.plot(1 + 0 * y, y / 2.5, color=INK, lw=1.4, ls="--")
    a.set_title("$s$: стійкі полюси", fontsize=11)
    b.set_title("$z=\\frac{1+sT/2}{1-sT/2}$", fontsize=12)
    _bare(a, (-3, 1.2), (-3, 3))
    _bare(b, (-1.25, 1.35), (-1.3, 1.3))
    f = np.linspace(0, 4000, 500)
    c.plot(f, 1 / np.sqrt(1 + (f / 2500) ** 2), color=GREY, lw=4, label="аналоговий")
    c.plot(f, M.gain(*M.low_pass(2500, 8000, False), f, 8000), color=RUST, label="без поправки")
    c.plot(f, M.gain(*M.low_pass(2500, 8000), f, 8000), color=BLUE, label="з поправкою")
    c.axhline(math.sqrt(0.5), color=INK, lw=0.8, ls=":")
    c.axvline(2500, color=INK, lw=0.8, ls=":")
    c.set(xlabel="частота, Гц", ylabel="підсилення", ylim=(0, 1.05), xlim=(0, 4000))
    c.legend(loc="lower left", fontsize=10)
    return fig
