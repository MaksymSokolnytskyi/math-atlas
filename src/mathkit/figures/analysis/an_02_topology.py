"""Гл. II Топологія."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import fixed_point as fp
from mathkit.figures import figure
from mathkit.viz.style import FAINT, PALETTE

# ── §12 Теорема про нерухому точку ─────────────────────────────────────────────
# Класичний приклад: f = cos на [0, 1]. Вона відображає [0, 1] у [cos 1, 1] ⊂ [0, 1],
# і |f'(x)| = |sin x| ≤ sin 1 < 1, тож за формулою скінченних приростів k = sin 1 ≈ 0.841.
F, K, X0, N = np.cos, float(np.sin(1.0)), 0.1, 14


def _cobweb_path(xs: list[float]) -> tuple[np.ndarray, np.ndarray]:
    """Ламана павутинки: (x0,x0) → (x0,x1) → (x1,x1) → (x1,x2) → …"""
    px, py = [xs[0]], [xs[0]]
    for a, b in itertools.pairwise(xs):
        px += [a, b]
        py += [b, b]
    return np.array(px), np.array(py)


def _cobweb_axes(ax: plt.Axes) -> None:
    t = np.linspace(0, 1, 400)
    ax.plot(t, F(t), color=PALETTE[0], label=r"$y=\cos x$")
    ax.plot(t, t, color=FAINT, lw=1, ls="--", label=r"$y=x$")
    ax.set(xlim=(0, 1), ylim=(0, 1.02), aspect="equal", xlabel="$x$")
    ax.legend(loc="lower right")  # лівий нижній кут зайнятий стартом x0 = 0.1


@figure(
    "an.02.12-cobweb",
    node="an.02.12",
    caption="Ітерації Пікара для cos на [0,1] і як справжня похибка лягає під оцінки a priori та a posteriori.",
)
def cobweb(rng: np.random.Generator) -> plt.Figure:
    xs = fp.orbit(F, X0, N)
    x_star = fp.solve(F, X0, k=K, tol=1e-15).x
    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4.4), width_ratios=[1, 1.25])

    _cobweb_axes(left)
    px, py = _cobweb_path(xs)
    left.plot(px, py, color=PALETTE[1], lw=1.1)
    left.plot([x_star], [x_star], "o", color=PALETTE[1], ms=5)
    left.annotate(r"$x^*$", (x_star, x_star), xytext=(8, -14), textcoords="offset points")
    left.set_title("Павутинка: $x_{n+1}=\\cos x_n$")

    n = np.arange(1, N + 1)
    err = np.abs(np.array(xs[1:]) - x_star)
    d01 = abs(xs[1] - xs[0])
    steps = np.abs(np.diff(xs))
    right.semilogy(
        n,
        fp.a_priori_bound(K, d01, n),
        color=PALETTE[3],
        label=r"a priori: $\frac{k^n}{1-k}\,d(x_0,x_1)$",
    )
    right.semilogy(
        n,
        [fp.a_posteriori_bound(K, s) for s in steps],
        color=PALETTE[2],
        label=r"a posteriori: $\frac{k}{1-k}\,d(x_{n-1},x_n)$",
    )
    right.semilogy(n, err, "o-", color=PALETTE[1], ms=3.5, label=r"справжня похибка $|x_n-x^*|$")
    right.set(xlabel="$n$", title=f"Похибка і дві оцінки ($k=\\sin 1\\approx{K:.3f}$)")
    right.legend(loc="lower left", fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    "an.02.12-cobweb-anim", node="an.02.12", kind="webp", fps=2, caption="Павутинка крок за кроком."
)
def cobweb_anim(rng: np.random.Generator) -> FuncAnimation:
    xs = fp.orbit(F, X0, 10)
    px, py = _cobweb_path(xs)
    fig, ax = plt.subplots(figsize=(4.6, 4.6))
    _cobweb_axes(ax)
    (path,) = ax.plot([], [], color=PALETTE[1], lw=1.2)
    (head,) = ax.plot([], [], "o", color=PALETTE[1], ms=5)
    title = ax.set_title(" ", loc="left", fontsize=11)
    fig.tight_layout()  # після заголовка — інакше він виїде за край кадру

    def frame(i: int):
        m = 2 * i + 1  # кожен крок ітерації = вертикальний + горизонтальний відрізок
        path.set_data(px[:m], py[:m])
        head.set_data([px[m - 1]], [py[m - 1]])
        # Підпис — у заголовку, над полем графіка: усередині його перекривала б сама павутинка.
        title.set_text(f"$n={i}$,   $x_n={xs[i]:.4f}$")
        return path, head

    return FuncAnimation(fig, frame, frames=len(xs), blit=False)
