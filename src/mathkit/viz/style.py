"""Стиль рисунків під тему vault (Olivier's Theme, світла, Georgia): чорнило на папері, приглушені кольори.

Рисунки зберігаються з прозорим тлом і без дат у метаданих — повторна збірка дає побайтово той самий файл.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")  # без вікон: рисунки лише рендеряться у файли

import matplotlib.pyplot as plt

INK = "#2b2b2b"
FAINT = "#9a9a9a"
# Тло для форматів без прозорості (анімований WebP, MP4). SVG лишаються прозорими й лягають на фон теми.
PAPER = "#faf8f3"
# Приглушена «чорнильна» палітра: синє, сепія, оливкове, сливове, охра.
PALETTE = ("#2f5d8a", "#a0522d", "#5a7a3a", "#7a4a8a", "#b08a2e")

_RC = {
    "font.family": "serif",
    "font.serif": ["Georgia", "DejaVu Serif"],
    "mathtext.fontset": "cm",
    "font.size": 11,
    "axes.facecolor": "none",  # поле графіка бере тло фігури: папір в анімаціях, тему в SVG
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "axes.titlesize": 12,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.prop_cycle": mpl.cycler(color=PALETTE),
    "xtick.color": INK,
    "ytick.color": INK,
    "text.color": INK,
    "lines.linewidth": 1.6,
    "legend.frameon": False,
    "figure.dpi": 100,
    "savefig.transparent": True,
    "svg.hashsalt": "mathkit",  # детерміновані id всередині SVG
}


def use() -> None:
    mpl.rcParams.update(_RC)


def save(fig: plt.Figure, path: Path) -> None:
    """SVG/PNG з однаковими налаштуваннями для всіх рисунків."""
    path.parent.mkdir(parents=True, exist_ok=True)
    meta = {"Date": None} if path.suffix == ".svg" else {}
    # dpi діє лише на растеризовані шари всередині SVG (заливки контурів): чіткість без мегабайтів
    fig.savefig(path, bbox_inches="tight", metadata=meta, dpi=200)
    plt.close(fig)
