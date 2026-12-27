"""§11.6 Вінберга (с. 523–536) — уявні одиниці, розщеплення над ℚ, октави, дві антени,
три сорти рівнів енергії, зерна металу, зоряний датчик."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

from mathkit.core import division_algebras as D
from mathkit.core.linear import axis_angle_quat, quat_rotate, slerp
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.11.06"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi


def _globe(ax):
    t, s = np.meshgrid(np.linspace(0, np.pi, 19), np.linspace(0, TAU, 37))
    ax.plot_surface(
        np.sin(t) * np.cos(s),
        np.sin(t) * np.sin(s),
        np.cos(t),
        color=BLUE,
        alpha=0.13,
        shade=False,
        linewidth=0.3,
        edgecolor="#9fb3c4",
        rasterized=True,
        rcount=37,
        ccount=19,
    )
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=1.3)
    ax.set_axis_off()


@figure(
    f"{NODE}-units",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Розв'язки рівняння $x^2=-1$. У комплексних числах їх два: $i$ та $-i$ (сірі). У кватерніонах — уся сфера. Стрілка — це $cic^{-1}$, коли $c$ змінюється: спряження переводить $i$ в будь-який інший розв'язок, а разом із ним і всю копію $\\mathbb{C}$.",
)
def units(rng):
    fig = plt.figure(figsize=(4.4, 4.2))
    ax = fig.add_axes((-0.1, -0.1, 1.2, 1.2), projection="3d", computed_zorder=False)
    _globe(ax)
    ax.plot([-1, 1], [0, 0], [0, 0], "o-", color="#8a8a8a", lw=1.6, ms=7)
    times = np.linspace(0, TAU, 121)
    path = []
    for t in times:
        c = np.array([np.cos(t), 1.1 * np.sin(2 * t), np.sin(t), 0.6 * np.sin(t)])
        path.append(D.rotation(c) @ [1, 0, 0])
    path = np.array(path)
    (trace,) = ax.plot([], [], [], color=GOLD, lw=2.2)
    (arrow,) = ax.plot([], [], [], "-", color=RUST, lw=2.6)
    (tip,) = ax.plot([], [], [], "o", color=RUST, ms=11, mec=INK)

    def draw(k):
        trace.set_data_3d(*path[: k + 1].T)
        arrow.set_data_3d(*np.array([-path[k], path[k]]).T)
        tip.set_data_3d(*path[k][:, None])
        ax.view_init(22, -55 + 25 * np.sin(TAU * k / 120))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-splitting",
    node=NODE,
    caption="Алгебри $D(\\alpha,\\beta)$ над раціональними числами, $\\alpha$ і $\\beta$ від $-40$ до $40$. Синя клітинка — тіло, світла — матриці $2\\times2$. Над дійсними числами синім був би рівно один квадрант: лівий нижній.",
)
def splitting(rng):
    span = [n for n in range(-40, 41) if n]
    table = np.array([[bool(D.ramified(a, b)) for a in span] for b in span])
    fig, ax = plt.subplots(figsize=(4.6, 4.6), layout="constrained")
    ax.imshow(
        table, origin="lower", cmap=ListedColormap(["#eeead9", BLUE]), interpolation="nearest"
    )
    ax.axhline(39.5, color=RUST, lw=1.4)
    ax.axvline(39.5, color=RUST, lw=1.4)
    ticks = [0, 20, 59, 79]
    ax.set_xticks(ticks, [span[t] for t in ticks], fontsize=8)
    ax.set_yticks(ticks, [span[t] for t in ticks], fontsize=8)
    ax.set(xlabel=r"$\alpha$", ylabel=r"$\beta$")
    return fig


@figure(
    f"{NODE}-octonions",
    node=NODE,
    caption="Таблиця множення октав. Сім точок — уявні одиниці, сім ліній (одна з них — коло) — трійки. Іти за стрілкою: $e_ae_b=e_c$; проти стрілки — мінус. Кожна лінія сама по собі — кватерніони.",
)
def octonions(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.3), layout="constrained")
    a = np.exp(1j * (np.pi / 2 + TAU * np.arange(3) / 3)) * 2
    spots = {1: a[0], 2: a[1], 4: a[2], 7: 0j}
    spots |= {3: (a[0] + a[1]) / 2, 5: (a[0] + a[2]) / 2, 6: (a[1] + a[2]) / 2}
    tones = (BLUE, RUST, GREEN, PURPLE, GOLD, "#5b8a8a", "#a0527f")
    for line, tone in zip(D.LINES, tones, strict=True):
        ends = [spots[n] for n in line]
        if set(line) == {3, 5, 6}:
            ring = np.exp(1j * np.linspace(0, TAU, 200))
            ax.plot(ring.real, ring.imag, color=tone, lw=2.6)
        else:
            far = max(((p, q) for p in ends for q in ends), key=lambda pq: abs(pq[0] - pq[1]))
            ax.plot([far[0].real, far[1].real], [far[0].imag, far[1].imag], color=tone, lw=2.6)
        for k in range(3):
            p, q = ends[k], ends[(k + 1) % 3]
            if set(line) == {3, 5, 6}:
                turn = np.angle(q / p)
                m, d = p * np.exp(0.5j * turn), 1j * np.sign(turn) * p * np.exp(0.5j * turn)
            elif abs(p - q) > 2.95:
                continue
            else:
                m, d = (p + q) / 2, (q - p) / abs(q - p)
            tip, tail = m + 0.13 * d, m - 0.13 * d
            ax.annotate(
                "",
                (tip.real, tip.imag),
                (tail.real, tail.imag),
                arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 2, "mutation_scale": 17},
            )
    for n, p in spots.items():
        ax.plot(p.real, p.imag, "o", color=PAPER, mec=INK, ms=25, mew=1.6, zorder=5)
        ax.text(p.real, p.imag, f"$e_{n}$", ha="center", va="center", fontsize=12, zorder=6)
    ax.set(aspect="equal", xlim=(-2.1, 2.1), ylim=(-1.35, 2.35))
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-antennas",
    node=NODE,
    caption="Частка помилкових бітів залежно від відношення сигналу до шуму; потужність однакова. Лінії — формули, точки — моделювання. З однією антеною вдесятеро сильніший сигнал дає вдесятеро менше помилок. З двома антенами й кватерніонним кодом — у сто разів менше.",
)
def antennas(rng):
    fig, ax = plt.subplots(figsize=(6.2, 3.7), layout="constrained")
    snr = np.geomspace(1, 1e4, 60)
    theory = np.array([D.error_theory(g) for g in snr])
    marks = np.array([1, 3, 10, 30, 100])
    found = np.array([D.error_rates(g, 1_000_000, rng) for g in marks])
    for k, (tone, name) in enumerate(((RUST, "одна антена"), (BLUE, "дві антени, кватерніон"))):
        ax.loglog(snr, theory[:, k], color=tone, lw=2.4, label=name)
        ax.loglog(marks, found[:, k], "o", color=tone, mec=INK, ms=7)
    ax.set(xlabel="сигнал / шум", ylabel="частка помилок", ylim=(1e-8, 1))
    ax.legend(frameon=False, loc="lower left")
    return fig


@figure(
    f"{NODE}-levels",
    node=NODE,
    caption="Угорі — рівні енергії випадкових систем, коли плавно міняти параметр. Унизу — розподіл відстаней між сусідніми рівнями. Ліворуч матриці над $\\mathbb{R}$, посередині над $\\mathbb{C}$, праворуч над $\\mathbb{H}$: що більша алгебра, то далі рівні тримаються один від одного.",
)
def levels(rng):
    fig, axes = plt.subplots(2, 3, figsize=(8.6, 4.8), layout="constrained", height_ratios=(1.5, 1))
    t = np.linspace(0, np.pi, 400)
    s = np.linspace(0, 3.2, 200)
    for (top, low), dim, tone in zip(axes.T, (1, 2, 4), (RUST, GREEN, BLUE), strict=True):
        a, b = D.hermitian(9, dim, 2, rng)
        rows = np.linalg.eigvalsh(np.cos(t)[:, None, None] * a + np.sin(t)[:, None, None] * b)
        rows = rows[:, ::2] if dim == 4 else rows
        top.plot(t, rows, color=tone, lw=1.5)
        gap = np.diff(D.random_levels(2, dim, 60_000, rng))[:, 0]
        low.hist(
            gap / gap.mean(), bins=np.linspace(0, 3.2, 45), density=True, color=tone, alpha=0.4
        )
        low.plot(s, D.spacing_density(s, dim), color=INK, lw=1.8)
        top.set(xticks=[], yticks=[], xlim=(0, np.pi))
        low.set(yticks=[], xlim=(0, 3.2), ylim=(0, 1.35), xticks=[0, 1, 2, 3])
    axes[1, 1].set_xlabel("відстань між сусідами")
    return fig


@figure(
    f"{NODE}-grains",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дві однакові ґратки атомів, верхню повертають. За випадкового кута спільних вузлів майже немає. За кутів, що відповідають коротким кватерніонам, вони раптом утворюють свою ґратку (золоті кола): кожен п'ятий, тринадцятий чи сімнадцятий вузол.",
)
def grains(rng):
    fig = plt.figure(figsize=(4.8, 4.8))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(-9.3, 9.3), ylim=(-9.3, 9.3), aspect="equal")
    ax.set_axis_off()
    x, y = np.meshgrid(np.arange(-14, 15), np.arange(-14, 15))
    grid = (x + 1j * y).ravel()
    ax.plot(grid.real, grid.imag, "o", color=BLUE, ms=6, alpha=0.75, mew=0)
    (upper,) = ax.plot([], [], "o", color=RUST, ms=6, alpha=0.75, mew=0)
    (rings,) = ax.plot([], [], "o", mfc="none", mec=GOLD, ms=15, mew=2.6)
    note = ax.text(
        0, -8.9, "", ha="center", fontsize=12, bbox={"fc": PAPER, "ec": "none", "pad": 3}
    )
    stops = [(1, 0), (5, 1), (4, 1), (3, 1), (2, 1), (5, 3), (1, 1)]
    angles = [2 * np.arctan2(n, m) for m, n in stops]
    schedule = []
    for a, b in itertools.pairwise(angles):
        schedule += [
            b - (b - a) * (1 - u) ** 2 * (1 + 2 * u) for u in np.linspace(0, 1, 13)[1:]
        ] + [b] * 11
    schedule = np.array(schedule)

    def draw(k):
        turned = grid * np.exp(1j * schedule[k])
        upper.set_data(turned.real, turned.imag)
        near = np.abs(turned - np.round(turned.real) - 1j * np.round(turned.imag)) < 0.02
        full = near.mean() > 0.99
        hits = turned[near]
        shown = hits if len(hits) > 5 and not full else hits[np.abs(hits) < 0.5]
        rings.set_data(shown.real, shown.imag)
        note.set_text(f"{np.degrees(schedule[k]):.1f}°")
        return []

    return FuncAnimation(fig, draw, frames=len(schedule))


@figure(
    f"{NODE}-stars",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Сині кільця — напрямки на зірки з каталогу, іржаві точки — ті самі зірки, як їх бачить камера повернутого супутника. Найкращий поворот знаходять одразу, як власний вектор матриці $4\\times4$; анімація показує шлях до нього.",
)
def stars(rng):
    count = 14
    a = rng.normal(size=(count, 3))
    a /= np.linalg.norm(a, axis=1)[:, None]
    true = axis_angle_quat([1, 2, -1.5], 2.2)
    seen = quat_rotate(true, a) + rng.normal(0, 0.02, (count, 3))
    found = D.best_rotation(seen, a)
    back = found * np.array([1, -1, -1, -1])
    back = back if back[0] >= 0 else -back
    fig = plt.figure(figsize=(4.4, 4.2))
    ax = fig.add_axes((-0.1, -0.1, 1.2, 1.2), projection="3d", computed_zorder=False)
    _globe(ax)
    ax.plot(*a.T, "o", mfc="none", mec=BLUE, ms=15, mew=2.2)
    (dots,) = ax.plot([], [], [], "o", color=RUST, ms=7)
    tails = [ax.plot([], [], [], color=RUST, lw=1, alpha=0.45)[0] for _ in range(count)]
    start = np.array([1.0, 0, 0, 0])

    def draw(k):
        u = np.clip((k - 10) / 70, 0, 1)
        u = u * u * (3 - 2 * u)
        now = quat_rotate(slerp(start, back, u), seen)
        dots.set_data_3d(*now.T)
        steps = [
            quat_rotate(slerp(start, back, w), seen) for w in np.linspace(max(u - 0.25, 0), u, 9)
        ]
        for tail, p in zip(tails, np.swapaxes(steps, 0, 1), strict=True):
            tail.set_data_3d(*p.T)
        ax.view_init(20, -60 + 360 * k / 120)
        return []

    return FuncAnimation(fig, draw, frames=120)
