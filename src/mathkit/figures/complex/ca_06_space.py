"""Шабат, ч. 2, §1 — простір ℂⁿ: множення на i, прямі в тривимірній сфері, межа бікруга, діаграми Рейнхарта й Гартогса;
набори поворотів, піки сигналу, відновлення фаз, невідомий канал."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import hsv_to_rgb

from mathkit.core import complex_space as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.06.01"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
TURN = np.linspace(0, 2 * np.pi, 181)


def _space(fig, spot, size, zoom=1.3, z=None):
    ax = fig.add_subplot(spot, projection="3d", computed_zorder=False)
    z = z or (-size, size)
    ax.set(xlim=(-size, size), ylim=(-size, size), zlim=z)
    ax.set_box_aspect((2 * size, 2 * size, z[1] - z[0]), zoom=zoom)
    ax.set_axis_off()
    return ax


def _tint(p):
    """Колір точки сфери: відтінок за довготою, світлота за широтою."""
    h = (np.arctan2(p[1], p[0]) / (2 * np.pi)) % 1
    return hsv_to_rgb([h, 0.75, 0.55 + 0.2 * (p[2] + 1)])


@figure(
    f"{NODE}-planes",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Множимо всі точки $\\mathbb C^2$ на $e^{it}$ і дивимося на тінь чотиривимірного простору в тривимірному. Синя площина — комплексна пряма: вона крутиться сама в собі. Іржава — звичайна двовимірна площина: множення на $i$ виводить її з себе.",
)
def planes(rng):
    q, _ = np.linalg.qr(np.random.default_rng(4).normal(size=(4, 4)))
    shadow = q[:3]
    s, t = np.meshgrid(np.linspace(-1, 1, 9), np.linspace(-1, 1, 9))
    w = np.array([0.8, 0.5 - 0.33j])
    w = w / np.linalg.norm(w)
    line = (s + 1j * t)[..., None] * w
    a, b = np.array([0.9, 0.436]), np.array([-0.436, 0.9])
    flat = (s[..., None] * a + t[..., None] * b).astype(complex)
    fig = plt.figure(figsize=(8.0, 3.7))
    fig.subplots_adjust(0, 0, 1, 1, 0, 0)
    axes = [_space(fig, 121 + i, 1.05, 1.12) for i in range(2)]

    def draw(k):
        for ax, patch, color in zip(axes, (line, flat), (BLUE, RUST), strict=True):
            for art in (*ax.collections, *ax.lines):
                art.remove()
            for turn, alpha in ((0, 0.12), (2 * np.pi * k / 90, 0.8)):
                z = patch * np.exp(1j * turn)
                p = np.tensordot(
                    shadow,
                    np.stack([z[..., 0].real, z[..., 1].real, z[..., 0].imag, z[..., 1].imag]),
                    1,
                )
                ax.plot_surface(
                    *p, color=color, alpha=alpha, linewidth=0.5, edgecolor="#22222288", shade=False
                )
                ax.plot(*p[:, 4, 4:], color=INK, lw=2.5 if turn else 1, alpha=1 if turn else 0.4)
            ax.view_init(elev=24, azim=35)
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-fibres",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Комплексні прямі через нуль перетинають тривимірну сферу $|z_1|^2+|z_2|^2=1$ по колах. Ліворуч ці кола в стереографічній проєкції: кожні два зчеплені, і разом вони заповнюють увесь простір. Праворуч — сфера прямих $\\mathbb P^1$: одна точка на одне коло, кольори збігаються.",
)
def fibres(rng):
    fig = plt.figure(figsize=(8.0, 4.0))
    fig.subplots_adjust(0, 0, 1, 1, 0, 0)
    ax = _space(fig, 121, 2.7, 1.5)
    ball = _space(fig, 122, 1.0, 1.05)
    a, b = np.meshgrid(np.linspace(0, 2 * np.pi, 49), np.linspace(0, np.pi, 25))
    globe = (np.cos(a) * np.sin(b), np.sin(a) * np.sin(b), np.cos(b))
    ball.plot_surface(*(0.97 * g for g in globe), color=PALE, alpha=0.35, linewidth=0, shade=False)
    for height, count in ((0.9, 5), (0.55, 9), (0.05, 14)):
        for j in range(count):
            f = 2 * np.pi * j / count
            r = np.sqrt(1 - height**2)
            p = np.array([r * np.cos(f), r * np.sin(f), height])
            u = C.lift(p)
            c = C.stereo(u[0] * np.exp(1j * TURN), u[1] * np.exp(1j * TURN))
            ax.plot(*c, color=_tint(p), lw=1.9, alpha=0.95)
            ball.plot(*p[:, None], "o", color=_tint(p), ms=7, mec=INK, mew=0.6)

    def draw(k):
        ax.view_init(elev=28 + 12 * np.sin(2 * np.pi * k / 120), azim=3 * k)
        ball.view_init(elev=22, azim=3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-bidisc",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Межа бікруга, розправлена на тривимірну сферу й спроєктована в простір. Тор — остов $|z_1|=|z_2|=1$. Синій круг $\\{z_1=e^{i\\theta}\\}\\times\\{|z_2|\\le1\\}$ замітає повноторіє $\\Gamma^1$ всередині тора, іржавий $\\{|z_1|\\le1\\}\\times\\{z_2=e^{i\\theta}\\}$ — усе, що зовні.",
)
def bidisc(rng):
    fig = plt.figure(figsize=(5.4, 4.6))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = _space(fig, 111, 2.6, 1.55, (-1.6, 1.6))
    r, a = np.meshgrid(np.linspace(0, 1, 12), np.linspace(0, 2 * np.pi, 61))
    disc = r * np.exp(1j * a)
    s, t = np.meshgrid(np.linspace(0, 2 * np.pi, 61), np.linspace(0, 2 * np.pi, 37))

    def onto(z1, z2):
        size = np.sqrt(np.abs(z1) ** 2 + np.abs(z2) ** 2)
        return C.stereo(z1 / size, z2 / size)

    torus = onto(np.exp(1j * s), np.exp(1j * t))

    def draw(k):
        for art in (*ax.collections, *ax.lines):
            art.remove()
        f = np.exp(2j * np.pi * k / 90)
        out = onto(disc, np.full(disc.shape, np.conj(f)))
        far = np.abs(out).max(0) > 2.8
        ax.plot_surface(
            *np.where(far, np.nan, out),
            color=RUST,
            alpha=0.75,
            linewidth=0.3,
            edgecolor="#22222255",
            shade=False,
        )
        ax.plot_wireframe(*torus, color=GREY, lw=0.5, rcount=19, ccount=31)
        ax.plot_surface(
            *onto(np.full(disc.shape, f), disc),
            color=BLUE,
            alpha=0.95,
            linewidth=0.3,
            edgecolor="#22222277",
            shade=False,
        )
        ax.view_init(elev=38, azim=-55 + 20 * np.sin(2 * np.pi * k / 90))
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-reinhardt",
    node=NODE,
    caption="Області Рейнхарта в $\\mathbb C^2$ видно на площині модулів. Згори: куля, бікруг, область $|z_1z_2|<\\frac15$ і «кутник» Гартогса (не повна). Знизу ті самі області в логарифмах модулів, де вони стають основами трубчастих: перші три опуклі, четверта ні.",
)
def reinhardt(rng):
    fig, axes = plt.subplots(2, 4, figsize=(9.2, 4.7), layout="constrained")
    n = 700
    tests = (
        lambda x, y: x**2 + y**2 < 1,
        lambda x, y: (x < 1) & (y < 1),
        lambda x, y: x * y < 0.2,
        lambda x, y: ((x < 1) & (y < 0.35)) | ((x > 0.6) & (x < 1) & (y < 1)),
    )
    top = np.linspace(0, 1.3, n)
    low = np.linspace(-3, 0.6, n)
    for j, inside in enumerate(tests):
        for ax, axis, move in ((axes[0, j], top, lambda q: q), (axes[1, j], low, np.exp)):
            x, y = np.meshgrid(axis, axis)
            color = RUST if j == 3 else BLUE
            box = (axis[0], axis[-1], axis[0], axis[-1])
            m = inside(move(x), move(y)).astype(float)
            ax.contourf(x, y, m, levels=[0.5, 2], colors=[color], alpha=0.35)
            ax.contour(x, y, m, levels=[0.5], colors=[color], linewidths=2)
            ax.set(xlim=box[:2], ylim=box[2:], aspect="equal", xticks=[], yticks=[])
        axes[0, j].set(xlabel="$|z_1|$", ylabel="$|z_2|$" if j == 0 else "")
        axes[1, j].set(xlabel="$\\ln|z_1|$", ylabel="$\\ln|z_2|$" if j == 0 else "")
    axes[0, 1].plot([1], [1], "o", color=RUST, ms=8, mec=INK, zorder=5)
    return fig


@figure(
    f"{NODE}-hartogs",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Діаграми Гартогса: основа — площина $z_1$, висота — $|z_2|$. Кожна точка діаграми — ціле коло. Зліва направо: куля, бікруг (червоне ребро — остов) і неповна область: над серединою лише тонкий шар, а над краєм високе кільце.",
)
def hartogs(rng):
    fig = plt.figure(figsize=(9.0, 3.4))
    fig.subplots_adjust(0, 0, 1, 1, 0, 0)
    axes = [_space(fig, 131 + i, 1.0, 1.25, (0, 1.1)) for i in range(3)]
    r, a = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 2 * np.pi, 49))
    x, y = r * np.cos(a), r * np.sin(a)
    h, s = np.meshgrid([0, 1.0], np.linspace(0, 2 * np.pi, 49))
    look = {"linewidth": 0.3, "edgecolor": "#22222255", "shade": True}
    for ax in axes:
        ax.plot_surface(x, y, 0 * x, color=PALE, linewidth=0, shade=False)
    axes[0].plot_surface(x, y, np.sqrt(np.clip(1 - r**2, 0, 1)), color=BLUE, alpha=0.75, **look)
    axes[1].plot_surface(np.cos(s), np.sin(s), h, color=BLUE, alpha=0.45, **look)
    axes[1].plot_surface(x, y, 0 * x + 1, color=GOLD, alpha=0.75, **look)
    axes[1].plot(np.cos(TURN), np.sin(TURN), 0 * TURN + 1, color=RUST, lw=3.5)
    ax = axes[2]
    q = r * 0.62
    ax.plot_surface(q * np.cos(a), q * np.sin(a), 0 * r + 0.3, color=GREEN, alpha=0.9, **look)
    ax.plot_surface(
        0.62 * np.cos(s), 0.62 * np.sin(s), 0.3 + 0.7 * h, color=GREEN, alpha=0.5, **look
    )
    ax.plot_surface(np.cos(s), np.sin(s), h, color=GREEN, alpha=0.35, **look)
    q = 0.62 + 0.38 * r
    ax.plot_surface(q * np.cos(a), q * np.sin(a), 0 * r + 1, color=GREEN, alpha=0.6, **look)

    def draw(k):
        for ax in axes:
            ax.view_init(elev=30 + 14 * np.sin(2 * np.pi * k / 90), azim=4 * k)
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-slices",
    node=NODE,
    caption="Одна й та сама комплексна пряма $z=a+w\\zeta$ у площині параметра $\\zeta$. Ліворуч: перетин із кулею — завжди круг. Праворуч: перетин із бікругом — спільна частина двох кругів, тобто лінза. Вже це натякає, що куля й бікруг — різні області.",
)
def slices(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.5), layout="constrained")
    x, y = np.meshgrid(np.linspace(-1.9, 1.9, 700), np.linspace(-1.75, 1.75, 700))
    q = x + 1j * y
    circle = np.exp(1j * TURN)
    for a, w, color in (
        (np.array([0.1, 0.35]), np.array([1, 0.55j]), BLUE),
        (np.array([-0.45, 0.5]), np.array([1, 0.9]), RUST),
    ):
        c, r = C.line_in_ball(a, w)
        p = c + r * circle
        axes[0].fill(p.real, p.imag, color=color, alpha=0.3, lw=0)
        axes[0].plot(p.real, p.imag, color=color, lw=2.4)
        size = np.maximum(np.abs(a[0] + w[0] * q), np.abs(a[1] + w[1] * q))
        axes[1].contourf(x, y, size, levels=[0, 1], colors=[color], alpha=0.3)
        axes[1].contour(x, y, size, levels=[1], colors=[color], linewidths=2.4)
        for aa, ww in zip(a, w, strict=True):
            p = (-aa + circle) / ww
            axes[1].plot(p.real, p.imag, color=color, lw=0.8, ls="--", alpha=0.7)
    for ax in axes:
        ax.set(xlim=(-1.9, 1.9), ylim=(-1.75, 1.75), aspect="equal", xticks=[], yticks=[])
    return fig


@figure(
    f"{NODE}-turns",
    node=NODE,
    caption="Напрямки, у які дивиться частинка. Ліворуч сітка за кутами Ейлера: біля полюсів густо, на екваторі рідко. Посередині рівномірні напрямки. Праворуч: частка поворотів, від яких до найближчого в наборі далі за даний кут. Рівномірний набір із $36\\,864$ поворотів майже наздоганяє сітку з $57\\,600$, а в найгіршому випадку навіть кращий.",
)
def turns(rng):
    fig = plt.figure(figsize=(9.2, 3.2), layout="constrained")
    grid = fig.add_gridspec(1, 3, width_ratios=(1, 1, 1.5))
    t, f = np.meshgrid(np.radians(np.arange(7.5, 180, 7.5)), np.radians(np.arange(0, 360, 7.5)))
    naive = np.stack([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)], -1).reshape(-1, 3)
    tilt = np.radians(42)
    turn = np.array([[1, 0, 0], [0, np.cos(tilt), -np.sin(tilt)], [0, np.sin(tilt), np.cos(tilt)]])
    for j, (points, color) in enumerate(((naive, RUST), (C.sunflower(768), BLUE))):
        ax = fig.add_subplot(grid[j])
        p = points @ turn.T
        p = p[p[:, 1] < 0]
        ax.fill(np.cos(TURN), np.sin(TURN), color=PALE, lw=0)
        ax.plot(p[:, 0], p[:, 2], "o", color=color, ms=2.6, mew=0)
        ax.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), aspect="equal")
        ax.set_axis_off()
    ax = fig.add_subplot(grid[2])
    probes = C.random_rotations(4000, rng)
    for g, color in ((C.euler_grid(np.radians(7.5)), RUST), (C.fibre_grid(768, 48), BLUE)):
        a = np.sort(np.degrees(C.nearest_angle(g, probes)))
        ax.plot(a, 1 - np.arange(len(a)) / len(a), color=color, lw=2.4)
    ax.set(xlim=(0, 6.5), ylim=(0, 1), xlabel="кут до найближчого, градуси")
    return fig


@figure(
    f"{NODE}-peaks",
    node=NODE,
    caption="Ліворуч: миттєва потужність одного символу з $2048$ носійних (одиниця — середня). Праворуч: у якій частці символів пік перевищує рівень. Точки — моделювання, крива — формула $1-(1-e^{-g})^{2{,}8n}$.",
)
def peaks(rng):
    n = 2048
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.0, 3.1), layout="constrained", width_ratios=(1.4, 1)
    )
    z = np.exp(2j * np.pi * rng.integers(4, size=(1500, n)) / 4)
    top = np.concatenate([C.envelope(part).max(1) for part in np.split(z, 5)])
    e = C.envelope(z[int(np.argsort(top)[-20])])
    t = np.arange(len(e)) / len(e)
    a.fill_between(t, 0, e, color=BLUE, alpha=0.5, lw=0)
    a.plot(t, e, color=BLUE, lw=0.5)
    a.axhline(1, color=RUST, lw=2)
    a.set(xlim=(0, 1), ylim=(0, 1.08 * e.max()), xlabel="час, частка символу", ylabel="потужність")
    g = np.linspace(5, 16, 200)
    b.semilogy(10 * np.log10(g), 1 - (1 - np.exp(-g)) ** (2.8 * n), color=RUST, lw=2.4)
    s = np.sort(top)[:: len(top) // 30]
    b.semilogy(
        10 * np.log10(s),
        1 - np.searchsorted(np.sort(top), s) / len(top),
        "o",
        color=BLUE,
        ms=5,
        mec=INK,
        mew=0.5,
    )
    b.set(xlim=(8, 12), ylim=(1e-3, 1.2), xlabel="пік, дБ над середнім", ylabel="частка символів")
    return fig


def _ship(n: int = 96):
    """Кораблик і трохи ширша область, де він може бути."""
    x, y = np.meshgrid(np.arange(n), np.arange(n))
    hull = (y > 56) & (y < 66) & (x > 26 + (y - 56) * 0.9) & (x < 68 - (y - 56) * 0.7)
    sail = (x > 46) & (x < 46 + (y - 28) * 0.62) & (y > 28) & (y < 54)
    jib = (x < 43) & (x > 43 - (y - 34) * 0.7) & (y > 34) & (y < 54)
    mast = (x >= 43) & (x <= 45) & (y > 24) & (y < 57)
    picture = 0.95 * sail + 0.6 * jib + 0.35 * mast + 0.75 * hull
    picture = (
        picture
        * (1 - 0.25 * (np.abs(y - 45) < 2) * sail)
        * (1 - 0.6 * ((x - 40) ** 2 + (y - 61) ** 2 < 5))
    )
    grow = picture > 0
    for _ in range(5):
        grow = (
            grow
            | np.roll(grow, 1, 0)
            | np.roll(grow, -1, 0)
            | np.roll(grow, 1, 1)
            | np.roll(grow, -1, 1)
        )
    return picture, grow


@figure(
    f"{NODE}-phases",
    node=NODE,
    kind="webp",
    fps=10,
    caption="Відновлення картинки за самими лише модулями її перетворення Фур'є. Ліворуч — усе, що виміряно (логарифм модулів), посередині — поточне наближення, праворуч — наскільки воно ще вилазить за дозволену область. Починаємо з випадкового шуму.",
)
def phases(rng):
    picture, support = _ship()
    moduli = np.abs(np.fft.fft2(picture))
    _, history, frames = C.recover(moduli, support, 500, 0)
    picks = np.unique(np.round(np.geomspace(1, 500, 62)).astype(int)) - 1
    picks = np.r_[picks, [499] * 14]
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(8.8, 3.0), layout="constrained")
    a.imshow(np.log(1 + np.fft.fftshift(moduli)), cmap="YlGnBu_r")

    def draw(k):
        b.clear()
        c.clear()
        b.imshow(frames[picks[k]][18:74, 18:76], cmap="YlGnBu_r", vmin=0, vmax=1)
        b.set_title(f"крок {picks[k] + 1}")
        c.semilogy(np.arange(1, 501), history, color=GREY, lw=1.2)
        c.semilogy(np.arange(1, picks[k] + 2), history[: picks[k] + 1], color=RUST, lw=2.2)
        c.set(xlim=(0, 500), ylim=(history.min() * 0.6, history.max() * 1.6), xlabel="крок")
        a.set_axis_off()
        b.set_axis_off()
        return []

    return FuncAnimation(fig, draw, frames=len(picks))


@figure(
    f"{NODE}-lines",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чотири кодові слова як чотири точки сфери прямих. Квадрат на екваторі (звичайна різницева фазова модуляція) залишає полюси порожніми, правильний тетраедр розсуває точки далі. Праворуч — частка помилок: тетраедр виграє при кожній енергії.",
)
def lines(rng):
    fig = plt.figure(figsize=(9.0, 3.3))
    ax = _space(fig, 131, 1.0, 1.15)
    bx = _space(fig, 132, 1.0, 1.15)
    c = fig.add_axes((0.73, 0.2, 0.25, 0.7))
    ax.set_position((0, 0, 0.33, 1))
    bx.set_position((0.33, 0, 0.33, 1))
    a, b = np.meshgrid(np.linspace(0, 2 * np.pi, 49), np.linspace(0, np.pi, 25))
    globe = (np.cos(a) * np.sin(b), np.sin(a) * np.sin(b), np.cos(b))
    level = np.array([4, 6, 8, 10, 12, 14, 16])
    for spot, code, color in ((ax, C.SQUARE, RUST), (bx, C.TETRA, BLUE)):
        spot.plot_surface(
            *(0.98 * g for g in globe),
            color=PALE,
            alpha=0.35,
            linewidth=0.2,
            edgecolor="#99999944",
            shade=False,
        )
        p = C.hopf(code[:, 0], code[:, 1])
        for i in range(4):
            for j in range(i):
                spot.plot(*p[:, [i, j]], color=color, lw=1.2, alpha=0.7)
        spot.plot(*p, "o", color=color, ms=11, mec=INK)
        c.semilogy(
            10 * np.log10(level),
            [C.miss_rate(code, e, 60000, rng) for e in level],
            "o-",
            color=color,
            ms=5,
            mec=INK,
            mew=0.5,
            lw=2,
        )
    c.set(xlabel="енергія слова, дБ", title="частка помилок")

    def draw(k):
        for spot in (ax, bx):
            spot.view_init(elev=20, azim=4 * k)
        return []

    return FuncAnimation(fig, draw, frames=90)
