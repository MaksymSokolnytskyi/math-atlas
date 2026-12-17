"""Гл. 4 §5 Вінберга — суміжні класи: класи в ℂ і ℂ* (приклади 1–3), ліві й праві класи в S₃,
Лагранж на годиннику ℤ₁₂, Ферма — Ейлер як періодичність степенів, орбіта й стабілізатор
вершини куба (обертова анімація), порядки груп правильних многогранників, нормальна й
ненормальна підгрупи в D₄, задачі: ізомери хлорбензолу, RSA, синдромне декодування."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.patches import Circle, Polygon

from mathkit.core import groups as G
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.04.05"
GREY = "#bbbbbb"
MORE = [*PALETTE, "#6b8e9e", "#c08552", "#8a9a5b", "#9e6b8e", "#5b6b9a", "#b5a642", "#7a7a7a"]


def _clean(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _perm_name(p):
    cyc = [c for c in G.perm_cycles(p) if len(c) > 1]
    return "e" if not cyc else "".join("(" + "".join(str(i + 1) for i in c) + ")" for c in cyc)


@figure(
    f"{NODE}-complex-cosets",
    node=NODE,
    caption="Приклади 1–3: суміжні класи на комплексній площині. Зліва — класи z + ℝ адитивної групи ℂ за ℝ: горизонтальні прямі; клас визначається Im z. Посередині — класи zℝ₊* мультиплікативної групи ℂ* за додатними числами: промені з 0; клас визначається arg z. Справа — класи zT за колом T = {|z| = 1}: кола з центром 0; клас визначається |z|. Чорна точка z і її клас; сам H — товста лінія. Інваріант класу — це гомоморфізм у фактогрупу: ℂ/ℝ ≅ ℝ (Im), ℂ*/T ≅ ℝ₊* (|z|) — приклади 13–14.",
)
def complex_cosets(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.4))
    z = 1.1 + 0.8j
    t = np.linspace(-2, 2, 2)
    ax = axes[0]
    for k, y in enumerate(np.linspace(-1.6, 1.6, 9)):
        ax.plot(t, [y, y], color=MORE[k % len(MORE)], lw=1.2, alpha=0.8)
    ax.plot(t, [0, 0], color=INK, lw=3, label=r"$H=\mathbb{R}$")
    ax.plot(t, [z.imag] * 2, color=RUST, lw=3, label=r"$z+\mathbb{R}$")
    ax.set_title(r"$\mathbb{C}/\mathbb{R}$: прямі $\mathrm{Im}\,z=a$", fontsize=11)
    ax2 = axes[1]
    for k, phi in enumerate(np.linspace(0, 2 * np.pi, 16, endpoint=False)):
        ax2.plot(
            [0, 2 * np.cos(phi)], [0, 2 * np.sin(phi)], color=MORE[k % len(MORE)], lw=1.2, alpha=0.8
        )
    ax2.plot([0, 2], [0, 0], color=INK, lw=3, label=r"$H=\mathbb{R}_+^*$")
    ph = np.angle(z)
    ax2.plot([0, 2 * np.cos(ph)], [0, 2 * np.sin(ph)], color=RUST, lw=3, label=r"$z\mathbb{R}_+^*$")
    ax2.scatter([0], [0], facecolor="white", edgecolor=INK, s=40, zorder=5)
    ax2.set_title(r"$\mathbb{C}^*/\mathbb{R}_+^*$: промені $\arg z=\theta$", fontsize=11)
    ax3 = axes[2]
    for k, r in enumerate(np.linspace(0.2, 1.9, 10)):
        ax3.add_patch(Circle((0, 0), r, fill=False, color=MORE[k % len(MORE)], lw=1.2, alpha=0.8))
    ax3.add_patch(Circle((0, 0), 1, fill=False, color=INK, lw=3, label=r"$H=\mathbb{T}$"))
    ax3.add_patch(Circle((0, 0), abs(z), fill=False, color=RUST, lw=3, label=r"$z\mathbb{T}$"))
    ax3.scatter([0], [0], facecolor="white", edgecolor=INK, s=40, zorder=5)
    ax3.set_title(r"$\mathbb{C}^*/\mathbb{T}$: кола $|z|=r$", fontsize=11)
    for ax in axes:
        ax.scatter([z.real], [z.imag], color=INK, s=40, zorder=6)
        ax.annotate("z", (z.real, z.imag), xytext=(6, 4), textcoords="offset points", fontsize=11)
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_aspect("equal")
        ax.legend(frameon=False, fontsize=9, loc="lower left")
        _clean(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-s3-left-right",
    node=NODE,
    caption="Приклад 5 для n = 3: ліві й праві суміжні класи S₃ за H = стабілізатором 3, H = {e, (12)}. Елементи S₃ — в однакових позиціях на обох панелях; колір — номер класу. Ліві класи σH об'єднують підстановки з однаковим σ(3), праві Hσ — з однаковим σ⁻¹(3). Розбиття різні: збігається лише клас самого H (сірий). Інверсія σ ↦ σ⁻¹ переводить ліві класи в праві, тому їх однаково багато — індекс |S₃ : H| = 3.",
)
def s3_left_right(rng: np.random.Generator) -> plt.Figure:
    s3 = G.symmetric_group(3)
    h = [p for p in s3 if p[2] == 2]
    pos = {
        p: (np.cos(2 * np.pi * k / 6 + np.pi / 2), np.sin(2 * np.pi * k / 6 + np.pi / 2))
        for k, p in enumerate(s3)
    }
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.2))
    for ax, side, title in zip(
        axes,
        ("left", "right"),
        (
            r"ліві класи $\sigma H$: однакове $\sigma(3)$",
            r"праві класи $H\sigma$: однакове $\sigma^{-1}(3)$",
        ),
        strict=True,
    ):
        cl = G.cosets(s3, h, G.mul, side)
        cols = {}
        k = 0
        for c in cl:
            col = GREY if c == frozenset(h) else [BLUE, RUST, GREEN][k]
            if c != frozenset(h):
                k += 1
            for p in c:
                cols[p] = col
            a, b = sorted(c)
            ax.plot(
                [pos[a][0], pos[b][0]],
                [pos[a][1], pos[b][1]],
                color=col,
                lw=6,
                alpha=0.45,
                solid_capstyle="round",
            )
        for p in s3:
            x, y = pos[p]
            ax.add_patch(Circle((x, y), 0.2, color=cols[p], zorder=3))
            ax.text(
                x,
                y,
                _perm_name(p),
                ha="center",
                va="center",
                fontsize=11,
                color="white",
                zorder=4,
                weight="bold",
            )
            key = p[2] + 1 if side == "left" else G.inv(p)[2] + 1
            ax.text(
                x * 1.38,
                y * 1.38,
                rf"${key}$",
                ha="center",
                va="center",
                fontsize=10,
                color=cols[p],
            )
        ax.set_xlim(-1.6, 1.6)
        ax.set_ylim(-1.6, 1.6)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title, fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-lagrange-clock",
    node=NODE,
    caption="Теорема Лагранжа на «годиннику» ℤ₁₂. Для кожної підгрупи H = ⟨d⟩ (d | 12) класи a + H — кольори; кожен клас — правильний многокутник з |H| вершин, зсунутий поворотом. Класи не перетинаються, однакові за розміром і покривають усе, тож 12 = |G : H|·|H|: 12 = 6·2 = 4·3 = 3·4 = 2·6. Підгруп порядку 5 чи 7 немає — 5 і 7 не ділять 12.",
)
def lagrange_clock(rng: np.random.Generator) -> plt.Figure:
    n = 12
    ang = np.pi / 2 - 2 * np.pi * np.arange(n) / n
    pts = np.c_[np.cos(ang), np.sin(ang)]
    fig, axes = plt.subplots(1, 4, figsize=(15, 4.2))
    for ax, d in zip(axes, (6, 4, 3, 2), strict=True):
        h = sorted(G.zmod_subgroups(n)[d]) if d in G.zmod_subgroups(n) else None
        if h is None:
            h = sorted({(k * d) % n for k in range(n)})
        cl = G.cosets(range(n), h, lambda a, b: (a + b) % n)
        for k, c in enumerate(cl):
            idx = sorted(c)
            col = MORE[k % len(MORE)]
            if len(idx) > 2:
                ax.add_patch(Polygon(pts[idx], closed=True, fill=True, alpha=0.18, color=col, lw=0))
                ax.add_patch(Polygon(pts[idx], closed=True, fill=False, color=col, lw=1.8))
            else:
                ax.plot(*pts[idx].T, color=col, lw=2.2)
            for i in idx:
                ax.add_patch(Circle(pts[i], 0.11, color=col, zorder=3))
                ax.text(
                    *pts[i],
                    str(i),
                    ha="center",
                    va="center",
                    color="white",
                    fontsize=8,
                    weight="bold",
                    zorder=4,
                )
        ax.add_patch(Circle((0, 0), 1, fill=False, color=GREY, lw=0.8))
        ax.set_title(rf"$H=\langle{d}\rangle$: $12={len(cl)}\cdot{len(h)}$", fontsize=12)
        ax.set_xlim(-1.25, 1.25)
        ax.set_ylim(-1.25, 1.25)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-euler-table",
    node=NODE,
    caption="Теорема Ейлера (приклад 6) як періодичність. Рядок a — степені aᵏ mod 15 для k = 0…24; колір — значення. У рядках з (a, 15) = 1 одиниця (жовтий) повертається з періодом ord a, і цей період ділить φ(15) = 8 (наслідок 2 у групі ℤ₁₅*): стовпці k = 8, 16, 24 — суцільні одиниці. Рядки з (a, 15) > 1 (3, 5, 6, 9, 10, 12) одиниці не досягають ніколи: a не лежить у групі ℤ₁₅*.",
)
def euler_table(rng: np.random.Generator) -> plt.Figure:
    n, kmax = 15, 25
    rows = list(range(1, n))
    vals = np.array([[pow(a, k, n) for k in range(kmax)] for a in rows])
    fig, ax = plt.subplots(figsize=(12, 5.6))
    cmap = plt.get_cmap("viridis", n)
    ax.imshow(vals, cmap=cmap, aspect="auto", vmin=0, vmax=n - 1)
    ones = np.argwhere(vals == 1)
    ax.scatter(ones[:, 1], ones[:, 0], marker="s", s=90, facecolor=GOLD, edgecolor=INK, lw=0.6)
    for k in (8, 16, 24):
        ax.axvline(k, color=RUST, lw=1.2, ls="--")
    ax.set_yticks(range(len(rows)))
    labels = [f"{a}" + ("" if np.gcd(a, n) == 1 else "  ×") for a in rows]
    ax.set_yticklabels(labels, fontsize=9)
    ax.set_xticks(range(0, kmax, 2))
    ax.set_xlabel("k")
    ax.set_ylabel(r"$a$  (× — не взаємно просте з 15)")
    ax.set_title(
        r"$a^k\ \mathrm{mod}\ 15$: $a^{\varphi(15)}=a^8\equiv1$ для $(a,15)=1$", fontsize=12
    )
    return fig


def _cube_edges():
    v = list(itertools.product((-1, 1), repeat=3))
    return [
        (a, b)
        for a, b in itertools.combinations(v, 2)
        if sum(x != y for x, y in zip(a, b, strict=True)) == 1
    ]


@figure(
    f"{NODE}-cube-orbit",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Приклад 10: група симетрій куба (48 елементів) транзитивна на 8 вершинах, тож |G| = 8·|G_v|. Стабілізатор вершини v (руда) — 6 симетрій: 3 повороти навколо великої діагоналі (рудий пунктир) і 3 відбиття в площинах через цю діагональ. G_v переставляє 3 ребра з v (сині) — це орбіта ребра e в дії G_v, і |G_v| = 3·|G_{v,e}|, де G_{v,e} = {id, відбиття в заштрихованій площині}. Разом 48 = 8·3·2.",
)
def cube_orbit(rng: np.random.Generator):
    fig = plt.figure(figsize=(6.2, 6.2))
    ax = fig.add_subplot(projection="3d")
    for a, b in _cube_edges():
        ax.plot(*zip(a, b, strict=True), color=GREY, lw=1.4)
    v = (1, 1, 1)
    for a, b in _cube_edges():
        if v in (a, b):
            ax.plot(*zip(a, b, strict=True), color=BLUE, lw=3.5)
    ax.plot([-1.4, 1.4], [-1.4, 1.4], [-1.4, 1.4], color=RUST, ls="--", lw=1.5)
    # площина відбиття через v, −v і ребро e = (1,1,1)–(1,1,−1): x = y
    plane = np.array([[1, 1, 1], [1, 1, -1], [-1, -1, -1], [-1, -1, 1]])
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    ax.add_collection3d(Poly3DCollection([plane], alpha=0.18, color=GREEN))
    others = [p for p in itertools.product((-1, 1), repeat=3) if p != v]
    ax.scatter(*np.array(others).T, color=INK, s=30, depthshade=False)
    ax.scatter(*v, color=RUST, s=110, depthshade=False)
    ax.text(1.15, 1.15, 1.25, "v", color=RUST, fontsize=14)
    ax.text(1.1, 1.1, -0.1, "e", color=BLUE, fontsize=13)
    ax.set_box_aspect((1, 1, 1))
    ax.set_axis_off()
    ax.set_title("48 = 8 · 3 · 2", fontsize=13)
    ax.view_init(elev=22, azim=30)
    return spin(fig, frames=48)


@figure(
    f"{NODE}-polyhedra",
    node=NODE,
    caption="Порядки груп симетрій правильних многогранників (рис. 6 Вінберга) трьома способами за формулою (15): |G| = (кількість вершин)·|G_v| = (кількість ребер)·|G_e| = (кількість граней)·|G_f|. Стабілізатор вершини має 2q елементів, ребра — 4, грані — 2p (p — кількість сторін грані, q — граней при вершині). Три стовпчики кожного многогранника рівні — це і є задача 2. Двоїсті пари (куб — октаедр, додекаедр — ікосаедр) мають ту саму групу.",
)
def polyhedra(rng: np.random.Generator) -> plt.Figure:
    data = {  # V, E, F, p, q
        "тетраедр": (4, 6, 4, 3, 3),
        "куб": (8, 12, 6, 4, 3),
        "октаедр": (6, 12, 8, 3, 4),
        "додекаедр": (20, 30, 12, 5, 3),
        "ікосаедр": (12, 30, 20, 3, 5),
    }
    fig, ax = plt.subplots(figsize=(11, 4.6))
    xs = np.arange(len(data))
    for j, (lab, col) in enumerate(
        zip(("вершини: V·2q", "ребра: E·4", "грані: F·2p"), (RUST, BLUE, GREEN), strict=True)
    ):
        hs = []
        for v, e, f, p, q in data.values():
            hs.append((v * 2 * q, e * 4, f * 2 * p)[j])
        ax.bar(xs + (j - 1) * 0.26, hs, width=0.25, color=col, label=lab)
        for x, h in zip(xs, hs, strict=True):
            ax.text(x + (j - 1) * 0.26, h + 2, str(h), ha="center", fontsize=9)
    ax.set_xticks(xs)
    ax.set_xticklabels(list(data))
    ax.set_ylabel(r"$|\mathrm{Sym}|$")
    ax.legend(frameon=False, fontsize=10)
    ax.set_title("Орбіта × стабілізатор: 24, 48, 48, 120, 120", fontsize=12)
    _clean(ax)
    return fig


@figure(
    f"{NODE}-normal-table",
    node=NODE,
    caption="Теорема 3 на таблиці множення D₄ (симетрії квадрата, 8 елементів), рядки й стовпці впорядковано за лівими класами. Колір клітинки — клас добутку. Зліва H = {e, r²} — центр, нормальна підгрупа: кожен блок «клас × клас» одноколірний, тож множення класів коректне й дає фактогрупу порядку 4 (≅ ℤ₂ × ℤ₂). Справа H = {e, s} — відбиття, не нормальна: блоки строкаті, і добуток класів залежить від вибору представників.",
)
def normal_table(rng: np.random.Generator) -> plt.Figure:
    d4 = sorted(G.dihedral(4))
    e = G.identity(4)
    r = (1, 2, 3, 0)
    r2 = G.mul(r, r)
    s = (0, 3, 2, 1)
    nm = {}
    for j in range(4):
        rj = G.power(r, j, G.mul, e, G.inv)
        pref = ["", "r", "r^2", "r^3"][j]
        nm[rj] = pref or "e"
        nm[G.mul(rj, s)] = pref + "s"
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.6))
    for ax, h, title in zip(
        axes,
        ([e, r2], [e, s]),
        (r"$H=\{e,r^2\}\trianglelefteq D_4$", r"$H=\{e,s\}$ — не нормальна"),
        strict=True,
    ):
        cl = G.cosets(d4, h, G.mul)
        order = [x for c in cl for x in sorted(c)]
        where = {x: i for i, c in enumerate(cl) for x in c}
        m = np.array([[where[G.mul(x, y)] for y in order] for x in order])
        ax.imshow(m, cmap=ListedColormap(MORE[: len(cl)]), vmin=-0.5, vmax=len(cl) - 0.5)
        for k in range(1, len(cl)):
            ax.axhline(2 * k - 0.5, color="white", lw=3)
            ax.axvline(2 * k - 0.5, color="white", lw=3)
        names = [nm[x] for x in order]
        ax.set_xticks(range(8))
        ax.set_yticks(range(8))
        ax.set_xticklabels([f"${t}$" for t in names])
        ax.set_yticklabels([f"${t}$" for t in names])
        ax.set_title(title, fontsize=12)
    fig.tight_layout()
    return fig


def _hexagon(ax, colouring, cx, cy, r=0.38):
    ang = np.pi / 2 - 2 * np.pi * np.arange(6) / 6
    pts = np.c_[cx + r * np.cos(ang), cy + r * np.sin(ang)]
    ax.add_patch(Polygon(pts, closed=True, fill=False, color=INK, lw=1.3))
    for (x, y), c in zip(pts, colouring, strict=True):
        ax.add_patch(Circle((x, y), 0.085, color=GREEN if c else GREY, zorder=3))
        if c:
            ax.text(x, y, "Cl", ha="center", va="center", fontsize=6, color="white", zorder=4)


@figure(
    f"{NODE}-task-isomers",
    node=NODE,
    caption="Задача 1: усі ізомери хлорбензолів C₆H₆₋ₖClₖ — це орбіти групи D₆ (12 симетрій шестикутника) на 2⁶ = 64 розфарбуваннях вершин (Cl — зелений, H — сірий). Лема Бернсайда дає 13 орбіт: k = 0…6 відповідно 1, 1, 3, 3, 3, 1, 1. Для k = 2 це орто-, мета- і пара-дихлорбензол. Розмір орбіти = 12 / |стабілізатора|: пара-ізомер має стабілізатор порядку 4, тож у його орбіті 3 розфарбування.",
)
def task_isomers(rng: np.random.Generator) -> plt.Figure:
    d6 = sorted(G.dihedral(6))
    reps = G.orbit_representatives(d6, G.colourings(6, 2))
    by_k: dict[int, list] = {}
    for c in reps:
        by_k.setdefault(sum(c), []).append(c)
    fig, ax = plt.subplots(figsize=(11, 4.8))
    for k in range(7):
        for j, c in enumerate(sorted(by_k[k], reverse=True)):
            _hexagon(ax, c, k * 1.0, -j * 1.0)
            orb = len(G.orbit(c, d6, G.act_on_colouring))
            ax.text(k * 1.0, -j * 1.0 - 0.52, f"|orb|={orb}", ha="center", fontsize=7, color=INK)
        ax.text(k * 1.0, 0.62, f"k={k}", ha="center", fontsize=11)
    ax.set_xlim(-0.6, 6.6)
    ax.set_ylim(-2.7, 0.85)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("13 орбіт D₆ на розфарбуваннях: 1 + 1 + 3 + 3 + 3 + 1 + 1", fontsize=12)
    return fig


@figure(
    f"{NODE}-task-rsa",
    node=NODE,
    caption="Задача 2: RSA з n = 55 = 5·11, φ(n) = 40, e = 3, d = 27. Зліва — шифрування m ↦ m³ mod 55: перестановка множини {0, …, 54}, точки розкидані «хаотично». Справа — розшифрування c ↦ c²⁷ mod 55 повертає m: точки лягають на діагональ. Причина — теорема Ейлера: m^{ed} = m^{1+2·40} = m·(m^{40})² ≡ m. Для m, не взаємно простих з 55 (рудуваті), працює китайська теорема про остачі.",
)
def task_rsa(rng: np.random.Generator) -> plt.Figure:
    n, e, d = G.rsa_keys(5, 11, 3)
    m = np.arange(n)
    c = np.array([pow(int(x), e, n) for x in m])
    back = np.array([pow(int(x), d, n) for x in c])
    coprime = np.gcd(m, n) == 1
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    for ax, ys, title in zip(
        axes, (c, back), (r"$c=m^3\ \mathrm{mod}\ 55$", r"$c^{27}\ \mathrm{mod}\ 55$"), strict=True
    ):
        ax.scatter(m[coprime], ys[coprime], color=BLUE, s=22, label=r"$(m,55)=1$")
        ax.scatter(m[~coprime], ys[~coprime], color=RUST, s=26, label=r"$(m,55)>1$")
        ax.set_xlabel("m")
        ax.set_title(title, fontsize=12)
        ax.set_aspect("equal")
        _clean(ax)
    axes[0].annotate(
        r"$8\mapsto17$",
        (8, 17),
        xytext=(20, 45),
        arrowprops={"arrowstyle": "->", "color": INK},
        fontsize=10,
    )
    axes[1].legend(frameon=False, fontsize=9, loc="upper left")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-hamming",
    node=NODE,
    caption="Задача 3: код Геммінга C ⊂ 𝔽₂⁷ — підгрупа порядку 16, індекс 128/16 = 8. Кожен рядок — суміжний клас v + C: лідер класу (вектор найменшої ваги, ліворуч) і 6 інших елементів. Синдром Hv (праворуч) однаковий на всьому класі, бо H(v + c) = Hv для c ∈ C, і різний для різних класів. Тому синдром називає клас, а отже — й лідера-помилку: синдром — двійковий номер позиції. Декодування: віднімаємо лідера.",
)
def task_hamming(rng: np.random.Generator) -> plt.Figure:
    code = G.hamming_code()
    space = list(itertools.product((0, 1), repeat=7))

    def add(u, v):
        return tuple((a + b) % 2 for a, b in zip(u, v, strict=True))

    cl = sorted(G.cosets(space, code, add), key=lambda c: G.syndrome(min(c, key=sum))[::-1])
    fig, ax = plt.subplots(figsize=(12, 5.2))
    cols = 7
    for i, c in enumerate(cl):
        leader = min(c, key=lambda v: (sum(v), v[::-1]))
        rest = sorted(c - {leader}, key=lambda v: (sum(v), v))[: cols - 1]
        for j, v in enumerate([leader, *rest]):
            for b, bit in enumerate(v):
                col = (RUST if j == 0 and bit else INK) if bit else "#e6e6e6"
                ax.add_patch(plt.Rectangle((j * 8 + b, -i), 0.9, 0.8, color=col))
        s = G.syndrome(leader)
        ax.text(
            cols * 8 + 1,
            -i + 0.4,
            f"Hv = {s[2]}{s[1]}{s[0]} (двійк.) = {s[0] + 2 * s[1] + 4 * s[2]}",
            va="center",
            fontsize=10,
        )
    ax.text(3.5, 1.2, "лідер", ha="center", color=RUST, fontsize=10)
    ax.set_xlim(-0.5, cols * 8 + 12)
    ax.set_ylim(-7.5, 1.8)
    ax.axis("off")
    ax.set_title(r"8 суміжних класів $\mathbb{F}_2^7/C$ (рядки) і синдроми", fontsize=12)
    return fig
