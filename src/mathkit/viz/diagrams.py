"""Діаграми відображень скінченних множин: дві «множини-овали» з точками і стрілки x ↦ f(x).

Використання:
    map_diagram(ax, f, highlight_domain={...: PALETTE[1]}, highlight_codomain={...: PALETTE[2]})
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch

from mathkit.core.finite_maps import Map
from mathkit.viz.style import FAINT, INK

X_LEFT, X_RIGHT = 0.0, 2.2


def _column(items: Sequence[Any], x: float) -> dict[Any, tuple[float, float]]:
    n = len(items)
    return {it: (x, (n - 1) / 2 - i) for i, it in enumerate(items)}


def _oval(ax: plt.Axes, pos: Mapping[Any, tuple[float, float]], x: float, label: str) -> None:
    height = max(len(pos), 1) + 0.6
    ax.add_patch(Ellipse((x, 0), 1.1, height, fill=False, ec=FAINT, lw=1))
    ax.text(x, height / 2 + 0.25, label, ha="center", va="bottom")


def map_diagram(
    ax: plt.Axes,
    f: Map,
    *,
    domain_order: Sequence[Any] | None = None,
    codomain_order: Sequence[Any] | None = None,
    highlight_domain: Mapping[Any, str] | None = None,
    highlight_codomain: Mapping[Any, str] | None = None,
    labels: tuple[str, str] = ("$E$", "$F$"),
    title: str = "",
) -> None:
    """Малює f: E → F. highlight_* — {елемент: колір} для точок, що входять у виділені частини."""
    left = _column(domain_order or sorted(f.domain, key=repr), X_LEFT)
    right = _column(codomain_order or sorted(f.codomain, key=repr), X_RIGHT)
    _oval(ax, left, X_LEFT, labels[0])
    _oval(ax, right, X_RIGHT, labels[1])
    hl_d, hl_c = highlight_domain or {}, highlight_codomain or {}

    for pos, hl, side in ((left, hl_d, -1), (right, hl_c, 1)):
        for item, (x, y) in pos.items():
            color = hl.get(item, INK)
            ax.plot([x], [y], "o", ms=7 if item in hl else 5, color=color, zorder=3)
            ax.text(x + 0.22 * side, y, f"${item}$", ha="left" if side > 0 else "right",
                    va="center", color=color)  # fmt: skip

    for x, y in f.graph:
        ax.add_patch(
            FancyArrowPatch(
                left[x],
                right[y],
                arrowstyle="-|>",
                mutation_scale=9,
                shrinkA=6,
                shrinkB=6,
                color=FAINT,
                lw=1,
            )
        )
    span = max(len(left), len(right), 1) / 2 + 0.9
    ax.set(xlim=(-1.0, X_RIGHT + 1.0), ylim=(-span, span + 0.4), aspect="equal")
    ax.axis("off")
    if title:
        ax.set_title(title, fontsize=11)
