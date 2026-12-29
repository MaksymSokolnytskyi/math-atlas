"""Шабат, ч. 1, §12 — відповідність меж і принцип симетрії: півплощина → прямокутник, еліптичний синус, модулярна функція;
опір пластинки, кут доріжки, світ у квадраті, шестірні."""

from __future__ import annotations

import colorsys

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.path import Path
from scipy.special import ellipk

from mathkit.core import boundary_maps as B
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.04.12"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
SEA = "#dbe6ec"
CIRCLE = np.exp(1j * np.linspace(0, 2 * np.pi, 721))


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _line(ax, z, **style):
    z = np.asarray(z)
    ax.plot(z.real, z.imag, **style)


@figure(
    f"{NODE}-edge",
    node=NODE,
    caption="Чому умови потрібні. Ліворуч — взаємно однозначне й неперервне перетворення круга: кожен радіус намотується на межу безліч разів і нікуди на ній не приходить. Праворуч — область, що коливається біля відрізка. Перерізи (кольорові) коротшають, але відтинають шматки, які стягуються не до точки, а до всього відрізка.",
)
def edge(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.9), layout="constrained")
    r = 1 - np.geomspace(1, 0.03, 6000)
    for k, c in enumerate((BLUE, RUST, GREEN)):
        _line(a, B.twist(r, 2 * np.pi * k / 3), color=c, lw=1.1)
    _line(a, CIRCLE, color=INK, lw=2)
    _bare(a, (-1.03, 1.03), (-1.03, 1.03))
    u = 1 / np.linspace(1 / 0.62, 260, 60000)
    b.plot(u, np.sin(1 / u), color=INK, lw=1.0)
    b.plot([0, 0], [-1, 1], color=RUST, lw=4, solid_capstyle="butt")
    b.plot([0, 0, 0.62, 0.62], [-1, -1.6, -1.6, np.sin(1 / 0.62)], color=INK, lw=1.6)
    for n, c in zip(range(1, 5), (BLUE, GREEN, PURPLE, GOLD), strict=True):
        x = 1 / (1.5 * np.pi + 2 * np.pi * (n - 1))
        b.plot([0, x], [-1.0, -1.0], color=c, lw=0)
        t = np.linspace(-np.pi / 2, 0, 60)
        b.plot(x * np.cos(t), -1 + 0.45 * x / 0.212 * np.sin(t), color=c, lw=2.4)
    b.set(xlim=(-0.03, 0.65), ylim=(-1.7, 1.1))
    b.set_axis_off()
    return fig


def _bend(z, k: float, s: float) -> np.ndarray:
    """∫ᶻ ((1−t²)(1−k²t²))^{−s} dt від точки i — кути π(1−s)."""
    z = np.asarray(z, dtype=complex)
    u, w = np.polynomial.legendre.leggauss(80)
    u, w = (u + 1) / 2, w / 2
    t, dt = 1 - (1 - u) ** 5, 5 * (1 - u) ** 4 * w
    p = 1j + (z[..., None] - 1j) * t
    # кожен множник — у своїй вітці, голоморфній у верхній півплощині
    log = np.log(1j * (1 - p) * 1) - 0.5j * np.pi + np.log(-1j * (1 + p)) + 0.5j * np.pi
    log = log + np.log(1j * (1 - k * p)) - 0.5j * np.pi + np.log(-1j * (1 + k * p)) + 0.5j * np.pi
    return (z - 1j) * (np.exp(-s * log) * dt).sum(-1)


@figure(
    f"{NODE}-rectangle",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Півплощина згинається в прямокутник. Під інтегралом стоїть $[(1-z^2)(1-k^2z^2)]^{-s}$: межа ламається в чотирьох точках на кут $s\\pi$. При $s=\\frac12$ кути прямі, і промені, що йшли в нескінченність, зустрічаються.",
)
def rectangle(rng):
    k = 0.45
    x = np.sinh(np.linspace(-6.2, 6.2, 500))
    y = np.sinh(np.linspace(0, 6.2, 260))
    flat = [x + 1j * q for q in (0.25, 0.6, 1.2, 2.2, 4.5, 12)]
    tall = [p + 1j * y for p in (-6, -3, -1.6, -0.6, 0, 0.6, 1.6, 3, 6)]
    axis = np.sort(
        np.r_[
            x,
            1 + np.r_[-1, 1] * 1e-7,
            -1 + np.r_[-1, 1] * 1e-7,
            1 / k + np.r_[-1, 1] * 1e-7,
            -1 / k + np.r_[-1, 1] * 1e-7,
        ]
    )
    marks = np.array([-1 / k, -1, 1, 1 / k]) + 1e-9j
    fig, ax = plt.subplots(figsize=(5.4, 3.9), layout="constrained")

    def draw(j):
        ax.clear()
        s = 0.25 * (1 - np.cos(np.pi * min(j / 48, 1)))
        shift = _bend(np.array([0j]), k, s)[0]
        for c in flat:
            _line(ax, _bend(c, k, s) - shift, color=BLUE, lw=1.0)
        for c in tall:
            _line(ax, _bend(c, k, s) - shift, color=GREEN, lw=1.0)
        _line(ax, _bend(axis, k, s) - shift, color=INK, lw=2.4)
        _line(ax, _bend(marks, k, s) - shift, color=RUST, lw=0, marker="o", ms=8, mec=INK, zorder=5)
        _bare(ax, (-3.0, 3.0), (-0.4, 3.8))
        return []

    return FuncAnimation(fig, draw, frames=66)


@figure(
    f"{NODE}-cross",
    node=NODE,
    caption="Поле зарядженого хрестоподібного стрижня. Верхню половину розправляє $\\sqrt{z^2+1}$, нижню добудовує дзеркало. Лінії рівня потенціалу (сині) далеко від хреста стають колами, силові лінії (зелені) збираються на кінцях: там поле нескінченне, а у внутрішніх кутах його немає.",
)
def cross(rng):
    fig, ax = plt.subplots(figsize=(4.9, 4.9), layout="constrained")
    root = np.sqrt(2)
    r = np.geomspace(1, 6, 400)

    def back(w):
        zeta = root / 2 * (w + 1 / w)
        z = np.sqrt(zeta**2 - 1 + 0j)
        return np.where((z * np.conj(w)).real < 0, -z, z)

    for q in (1.05, 1.15, 1.3, 1.5, 1.75, 2.05, 2.4, 2.8):
        _line(ax, back(q * CIRCLE), color=BLUE, lw=1.1)
    for t in (np.arange(32) + 0.5) * np.pi / 16:
        _line(ax, back(r * np.exp(1j * t)), color=GREEN, lw=1.0)
    ax.plot([-1, 1], [0, 0], color=INK, lw=4)
    ax.plot([0, 0], [-1, 1], color=INK, lw=4)
    _bare(ax, (-2, 2), (-2, 2))
    return fig


@figure(
    f"{NODE}-sinus",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Еліптичний синус росте віддзеркаленнями. У першому прямокутнику — мережа півплощини; кожен наступний є дзеркальною копією сусіднього. Після двох віддзеркалень малюнок повертається, зсунутий: звідси два періоди. Зірочки — полюси.",
)
def sinus(rng):
    k = 0.6
    a, b = ellipk(k * k), ellipk(1 - k * k)
    t = np.linspace(1e-6, np.pi - 1e-6, 260)
    s = np.geomspace(1e-4, 1e4, 400)
    rings = [
        B.elliptic_integral(q * np.exp(1j * t), k) for q in (0.2, 0.5, 0.8, 1.15, 1.45, 2.2, 4, 10)
    ]
    rays = [B.elliptic_integral(s * np.exp(1j * q), k) for q in np.pi * np.arange(1, 8) / 8]
    cells = sorted(
        ((m, n) for m in range(-2, 3) for n in range(-1, 3)),
        key=lambda c: (abs(c[0]) + abs(c[1] - 0), c[1], c[0]),
    )
    fig, ax = plt.subplots(figsize=(7.4, 3.6), layout="constrained")

    def place(z, m, n):
        x = z.real if m % 2 == 0 else -z.real
        y = z.imag if n % 2 == 0 else b - z.imag
        return x + 2 * a * m + 1j * (y + b * n)

    def draw(j):
        ax.clear()
        for m, n in cells[: min(j // 2 + 1, len(cells))]:
            up = (m + n) % 2 == 0
            box = np.array([-a, a, a + 1j * b, -a + 1j * b, -a]) + 2 * a * m + 1j * b * n
            ax.fill(box.real, box.imag, color=PALE if up else "white", lw=0)
            for c in rings:
                _line(ax, place(c, m, n), color=BLUE, lw=0.8)
            for c in rays:
                _line(ax, place(c, m, n), color=GREEN, lw=0.8)
            _line(ax, box, color=INK, lw=1.6)
            top = place(np.array([1j * b]), m, n)
            _line(ax, top, color=RUST, lw=0, marker="*", ms=13, mec=INK, zorder=6)
        _bare(ax, (-5.05 * a, 5.05 * a), (-1.1 * b, 3.1 * b))
        return []

    return FuncAnimation(fig, draw, frames=2 * len(cells) + 10)


def _wheel(w):
    """Колір за значенням: відтінок — кут на сфері, темніше — нижня півплощина."""
    w = np.where(np.isfinite(w), w, 0)
    hue = (np.angle(w) / (2 * np.pi)) % 1
    size = 2 / np.pi * np.arctan(np.abs(w))
    light = 0.38 + 0.5 * size
    flat = np.stack([hue, light], -1).reshape(-1, 2)
    grid = np.array(
        [
            [colorsys.hls_to_rgb(h, q, 0.45) for h in np.linspace(0, 1, 65)]
            for q in np.linspace(0.38, 0.88, 33)
        ]
    )
    i = np.clip(((flat[:, 1] - 0.38) / 0.5 * 32).round().astype(int), 0, 32)
    j = (flat[:, 0] * 64).round().astype(int)
    return grid[i, j].reshape(*w.shape, 3)


@figure(
    f"{NODE}-modular",
    node=NODE,
    kind="webp",
    fps=5,
    caption="Модулярна функція. Центральний трикутник відображено на верхню півплощину, далі його віддзеркалюють у сторонах, покоління за поколінням. Колір — значення функції. До кола плитки підходять із *кожної* межової точки з усіма кольорами одразу, тому продовжити функцію далі не можна.",
)
def modular(rng):
    n = 620
    x, y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(1, -1, n))
    z = x + 1j * y
    disc = np.abs(z) < 0.999
    corners = np.exp(2j * np.pi * np.arange(3) / 3)
    sides = [(corners[i], corners[(i + 1) % 3]) for i in range(3)]
    centre = [2 * p * q / (p + q) for p, q in sides]
    size = [abs(c - p) for c, (p, _) in zip(centre, sides, strict=True)]
    count = np.zeros(z.shape, dtype=int)
    now = np.where(disc, z, 0)
    for _ in range(60):
        moved = np.zeros(z.shape, dtype=bool)
        for c, r in zip(centre, size, strict=True):
            out = (np.abs(now - c) < r) & ~moved
            now = np.where(out, c + r**2 / np.conj(np.where(out, now - c, 1)), now)
            moved |= out
        count += moved
        if not moved.any():
            break
    base = B.modular(B.cayley(np.where(disc, now, 0)))
    value = np.where(count % 2 == 0, base, np.conj(base))
    paint = _wheel(value) * np.where(value.imag > 0, 1.0, 0.72)[..., None]
    fig, ax = plt.subplots(figsize=(4.9, 4.9), layout="constrained")

    def draw(j):
        ax.clear()
        rank = min(j // 3, 9)
        image = np.dstack([np.clip(paint, 0, 1), (count <= rank) & disc])
        ax.imshow(image, extent=(-1, 1, -1, 1), interpolation="bilinear")
        _line(ax, CIRCLE, color=INK, lw=2)
        _bare(ax, (-1.02, 1.02), (-1.02, 1.02))
        return []

    return FuncAnimation(fig, draw, frames=38)


@figure(
    f"{NODE}-across",
    node=NODE,
    caption="Дзеркало, вигнуте еліпсом. Відображення $z\\mapsto\\overline{S(z)}$ лишає еліпс на місці й міняє боки: внутрішні лінії (сині) переходять у зовнішні (іржаві). Працює воно лише до відрізка між фокусами — там дзеркало закінчується.",
)
def across(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
    rho = 1.75  # еліпс — образ |ζ| = ρ при (ζ + 1/ζ)/2
    joukowski = lambda q: (q + 1 / q) / 2  # noqa: E731
    for q in (1.08, 1.22, 1.38, 1.55):
        _line(ax, joukowski(q * CIRCLE), color=BLUE, lw=1.2)
        _line(ax, joukowski(rho**2 / q * CIRCLE), color=RUST, lw=1.2)
    for t in np.arange(24) * np.pi / 12:
        _line(ax, joukowski(np.linspace(1, rho, 60) * np.exp(1j * t)), color=BLUE, lw=0.7)
        _line(ax, joukowski(np.linspace(rho, rho**2, 60) * np.exp(1j * t)), color=RUST, lw=0.7)
    _line(ax, joukowski(rho * CIRCLE), color=INK, lw=2.6)
    ax.plot([-1, 1], [0, 0], color=INK, lw=2, ls="--")
    ax.plot([-1, 1], [0, 0], "o", color=GOLD, ms=8, mec=INK)
    for q, t in ((1.22, 0.9), (1.38, 2.6), (1.55, 4.1)):
        p = joukowski(np.array([q, rho**2 / q]) * np.exp(1j * t))
        _line(ax, p, color=GREEN, lw=2, marker="o", ms=6, mec=INK)
    _bare(ax, (-1.8, 1.8), (-1.45, 1.45))
    return fig


def _plate(n: int):
    x, y = np.meshgrid(np.linspace(-1.35, 1.35, n), np.linspace(-1.35, 1.35, n))
    t = np.arctan2(y, x)
    edge = 0.95 + 0.2 * np.cos(3 * t + 0.6) + 0.12 * np.sin(5 * t)
    return x, y, np.hypot(x, y) < edge


@figure(
    f"{NODE}-probe",
    node=NODE,
    caption="Пластинка довільної форми з чотирма контактами на краю. Ліворуч: струм іде між кружечками, лінії — рівні потенціалу; напругу знімають із квадратиків. Праворуч: рівняння ван дер Пау. Два виміри дають точку на осі, крива — поверхневий опір, поділений на середнє двох вимірів.",
)
def probe(rng):
    n = 260
    x, y, mask = _plate(n)
    s = B.Sheet(mask)
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.9), layout="constrained")
    spots = []
    for t in (0.3, 1.7, 3.4, 4.9):
        r = np.linspace(0, 1.4, 3000)
        i = np.clip(((r * np.sin(t) + 1.35) / 2.7 * (n - 1)).round().astype(int), 0, n - 1)
        j = np.clip(((r * np.cos(t) + 1.35) / 2.7 * (n - 1)).round().astype(int), 0, n - 1)
        at = np.flatnonzero(mask[i, j]).max()
        spots.append((i[at], j[at]))
    ids = [np.array([s.index[p]]) for p in spots]
    u = np.full(mask.shape, np.nan)
    u[mask] = s.potential(ids[0], ids[1])
    middle, spread = np.nanmedian(u), 0.9
    a.contour(
        x,
        y,
        u,
        levels=middle + np.linspace(-spread, spread, 31),
        colors=[BLUE],
        linewidths=0.9,
        linestyles="solid",
    )
    a.contour(x, y, mask.astype(float), levels=[0.5], colors=[INK], linewidths=2.4)
    for q, (i, j) in enumerate(spots):
        a.plot(
            x[i, j],
            y[i, j],
            "o" if q < 2 else "s",
            color=RUST if q < 2 else GOLD,
            ms=10,
            mec=INK,
            zorder=6,
        )
    _bare(a, (-1.35, 1.35), (-1.35, 1.35))
    ratio = np.geomspace(1, 100, 120)
    b.semilogx(ratio, [B.sheet_resistance(1, q) / ((1 + q) / 2) for q in ratio], color=BLUE, lw=2.6)
    b.axhline(np.pi / np.log(2), color=GREY, lw=1, ls="--")
    b.set(
        xlim=(1, 100),
        ylim=(0, 5),
        xlabel="відношення двох вимірів",
        ylabel="поверхневий опір / середнє",
    )
    b.set_xticks([1, 10, 100], ["1", "10", "100"])
    return fig


@figure(
    f"{NODE}-corner",
    node=NODE,
    caption="Струм за рогом. Лінії струму (зелені) тиснуться до внутрішнього кута, у зовнішній майже не заходять. Тому кутовий квадратик має опір не цілого квадрата, а лише $0{,}559$ його.",
)
def corner(rng):
    w, arm = 48, 2
    n = w * (arm + 1)
    mask = np.zeros((n, n), dtype=bool)
    mask[:w] = True
    mask[:, :w] = True
    s = B.Sheet(mask)
    u = np.full(mask.shape, np.nan)
    u[mask] = s.potential(s.index[:w, -1], s.index[-1, :w])
    # функція течії: накопичений струм через переріз
    flow = np.full(mask.shape, np.nan)
    right = np.zeros(mask.shape)
    right[:, :-1] = u[:, :-1] - u[:, 1:]
    flow[:w] = np.nancumsum(np.nan_to_num(right[:w]), axis=0)
    down = np.zeros(mask.shape)
    down[:-1] = u[:-1] - u[1:]
    flow[w:, :w] = -np.nancumsum(np.nan_to_num(down[w:, :w]), axis=1)
    for part in (flow[:w], flow[w:, :w]):
        part /= np.nanmax(np.abs(part))
    fig, ax = plt.subplots(figsize=(4.5, 4.5), layout="constrained")
    x, y = np.meshgrid((np.arange(n) + 0.5) / w, (np.arange(n) + 0.5) / w)
    ax.contourf(x, y, np.where(mask, 1.0, np.nan), levels=[0, 2], colors=[PALE])
    ax.contour(
        x,
        y,
        u,
        levels=np.linspace(np.nanmin(u), np.nanmax(u), 21)[1:-1],
        colors=[BLUE],
        linewidths=1.0,
        linestyles="solid",
    )
    sign = np.abs(flow)
    sign[:w, -1], sign[-1, :w] = sign[:w, -2], sign[-2, :w]
    ax.contour(x, y, sign, levels=np.arange(1, 8) / 8, colors=[GREEN], linewidths=1.1)
    ax.plot([0, 3, 3, 1, 1, 0, 0], [0, 0, 1, 1, 3, 3, 0], color=INK, lw=2.4)
    ax.plot([1, 1, 0], [0, 1, 1], color=RUST, lw=1.6, ls="--")
    _bare(ax, (-0.05, 3.05), (-0.05, 3.05))
    return fig


# Обриси материків, накреслені від руки з кроком у кілька градусів (довгота, широта).
COASTS = (
    # Євразія з Аравією та Індією
    """-9 37 -9 43 -1 44 -4 48 2 51 8 54 8 57 11 56 14 54 21 55 24 59 29 60 22 61 25 65 21 65 17 61 16 56 12 56 10 59 5 59 5 62 14 68
    25 71 41 67 34 64 44 66 54 68 68 68 68 73 80 73 100 77 113 74 140 72 160 70 180 69 190 66 180 62 164 60 163 56 157 51 156 57 163 62
    143 59 135 54 141 52 140 48 131 43 127 39 129 35 126 35 125 39 121 40 118 39 122 37 119 35 122 31 119 26 114 22 108 21 106 18 109 12
    105 9 100 13 104 2 101 3 98 9 97 17 94 16 91 22 86 20 80 15 80 10 77 8 73 17 72 21 67 25 57 26 51 28 48 30 51 25 56 26 59 22 52 16
    44 13 39 21 35 28 35 33 36 36 27 37 27 40 30 41 41 41 37 45 33 45 29 45 28 41 23 40 23 37 19 41 13 46 12 44 18 40 16 38 12 42 9 44
    3 43 0 40 -2 37 -5 36""",
    # Африка
    """-6 36 10 37 11 33 20 31 32 31 35 28 37 21 43 12 51 12 47 4 40 -3 40 -11 35 -20 35 -24 32 -29 27 -34 19 -35 15 -27 12 -17 13 -8 9 -1
    9 4 4 6 -8 4 -13 9 -17 15 -16 22 -10 29""",
    # Північна Америка
    """-168 66 -156 71 -141 70 -128 70 -115 68 -95 68 -95 72 -82 69 -87 65 -94 61 -93 58 -82 55 -80 51 -78 57 -78 62 -70 61 -65 59 -56 53
    -60 50 -66 50 -61 46 -70 43 -74 40 -76 35 -81 31 -80 25 -83 29 -90 29 -97 27 -97 22 -94 18 -90 21 -87 21 -88 16 -83 15 -83 10 -78 9
    -80 7 -85 10 -94 16 -105 20 -110 26 -114 31 -110 23 -115 30 -121 35 -124 40 -124 48 -131 54 -140 60 -152 59 -162 55 -158 58 -166 61""",
    # Південна Америка
    """-78 8 -72 12 -62 10 -51 4 -50 0 -35 -6 -39 -14 -41 -22 -48 -26 -54 -34 -58 -35 -58 -39 -65 -42 -66 -48 -69 -53 -74 -52 -75 -46
    -73 -37 -70 -20 -76 -14 -81 -5 -80 1 -77 4""",
    # Австралія
    """114 -22 122 -18 130 -12 137 -12 136 -15 141 -17 142 -11 146 -19 153 -26 150 -37 146 -39 140 -38 137 -34 131 -31 124 -33 115 -34""",
    # Ґренландія
    """-45 60 -52 66 -55 71 -68 76 -60 82 -35 83 -20 81 -20 74 -24 70 -38 66""",
    # Великі острови: Британія, Ісландія, Японія, Мадагаскар, Суматра, Борнео, Нова Гвінея, Нова Зеландія, Баффін, Елсмір
    "-5 50 1 51 0 54 -2 57 -5 58 -5 55 -3 53",
    "-23 65 -15 66 -14 64 -20 63",
    "130 32 135 34 140 35 141 39 141 43 145 44 141 45 139 38 133 35",
    "49 -12 50 -16 47 -25 44 -23 44 -17",
    "95 5 104 -3 105 -6 101 -2",
    "109 1 117 7 118 1 115 -4 110 -3",
    "131 -1 141 -3 150 -10 143 -9 138 -8",
    "173 -35 178 -38 174 -42 169 -47 167 -45 173 -41",
    "-62 66 -75 73 -88 73 -78 65 -66 62",
    "-65 82 -90 82 -88 77 -78 77",
)


def _land(lat, lon):
    """Чи суша: многокутники в площині (довгота, широта); Антарктида — південніше від 68°."""
    land = lat < -68 - 4 * np.cos(np.radians(lon - 60))
    for text in COASTS:
        p = np.array(text.split(), dtype=float).reshape(-1, 2)
        path = Path(p)
        for shift in (-360, 0, 360):
            if p[:, 0].max() + shift > -180 and p[:, 0].min() + shift < 180:
                land |= path.contains_points(np.c_[(lon - shift).ravel(), lat.ravel()]).reshape(
                    lat.shape
                )
    return land


@figure(
    f"{NODE}-world",
    node=NODE,
    caption="Світ у квадраті, що замощує площину (ідея Пірса, 1879). Кожен квадрат — півкуля: посередині полюс, краї — екватор. Сусідній добудовує принцип симетрії. Кути скрізь справжні, крім чотирьох точок екватора у вершинах. Червоним обведено одну повну карту світу. Береги намальовано від руки.",
)
def world(rng):
    n = 900
    side = B.SIDE
    x, y = np.meshgrid(np.linspace(-1.5 * side, 2.5 * side, n), np.linspace(-side, side, n // 2))
    lat, lon = B.places(B.square_to_sphere(x + 1j * y))
    lon = (lon - 65 + 180) % 360 - 180
    land = _land(lat, lon)
    fig, ax = plt.subplots(figsize=(8.8, 4.5), layout="constrained")
    image = np.where(land[..., None], np.array([0.80, 0.72, 0.50]), np.array([0.86, 0.90, 0.925]))
    box = (x.min(), x.max(), y.min(), y.max())
    ax.imshow(image, extent=box, origin="lower", interpolation="bilinear")
    ax.contour(
        x,
        y,
        lat,
        levels=np.arange(-75, 76, 15),
        colors=[BLUE],
        linewidths=0.5,
        linestyles="solid",
        alpha=0.7,
    )
    for q in range(-180, 180, 30):
        gap = (lon - q + 180) % 360 - 180
        ax.contour(
            x,
            y,
            np.where(np.abs(gap) < 40, gap, np.nan),
            levels=[0],
            colors=[GREEN],
            linewidths=0.5,
            alpha=0.8,
        )
    h = side / 2
    ax.plot([-h, 3 * h, 3 * h, -h, -h], [-h, -h, h, h, -h], color=RUST, lw=2.4)
    _bare(ax, box[:2], box[2:])
    return fig


@figure(
    f"{NODE}-gears",
    node=NODE,
    caption="Сітка Фарея — та сама мозаїка трикутників, розгорнута на пряму: дроби $\\frac pq$ і $\\frac rs$ сполучено дугою, коли $|ps-qr|=1$. Вертикальна пряма спускається до $0{,}530588$ (дробова частина місяця) і перетинає трикутники. Іржаві вершини — найкращі наближення: $\\frac12$, $\\frac8{15}$, $\\frac9{17}$, $\\frac{26}{49}$.",
)
def gears(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.9), layout="constrained")
    x = 0.530588
    t = np.linspace(0, np.pi, 120)
    best = {(1, 2), (8, 15), (9, 17), (26, 49)}
    for ax, lo, hi, top, cap in ((a, 0, 1, 0.62, 13), (b, 0.519, 0.542, 0.0145, 140)):
        stack = [(0, 1, 1, 1)]
        while stack:
            p, q, r, s = stack.pop()
            if r / s < lo or p / q > hi:
                continue
            m, w = (p / q + r / s) / 2, (r / s - p / q) / 2
            hit = p / q < x < r / s
            ax.plot(
                m + w * np.cos(t),
                w * np.sin(t),
                color=RUST if hit else BLUE,
                lw=1.7 if hit else 0.7,
            )
            if q + s <= cap:
                stack += [(p, q, p + r, q + s), (p + r, q + s, r, s)]
        ax.axhline(0, color=INK, lw=1.8)
        ax.plot([x, x], [0, top], color=GREEN, lw=2.2)
        for p, q in best:
            if lo < p / q < hi:
                ax.plot([p / q], [0], "o", color=RUST, ms=8, mec=INK, zorder=6, clip_on=False)
        ax.set(xlim=(lo, hi), ylim=(-0.03 * top, top), yticks=[])
        ax.set_aspect("equal")
        for side in ("left", "bottom", "top", "right"):
            ax.spines[side].set_visible(False)
    a.set_xticks([0, 0.5, 1], ["0", "1/2", "1"])
    b.set_xticks([9 / 17, 8 / 15], ["9/17", "8/15"])
    return fig
