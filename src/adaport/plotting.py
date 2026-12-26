"""One visual style for every figure. The colors are safe for color-blind readers."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
GRAY, INK, MUTED, GRID = "#b8b8b8", "#191919", "#666666", "#e6e6e6"
HALO = {"facecolor": "white", "edgecolor": "none", "pad": 1.5}  # keeps text readable over grid


def use_style() -> None:
    plt.rcParams.update(
        {
            "figure.dpi": 110,
            "savefig.dpi": 160,
            "savefig.bbox": "tight",
            "figure.facecolor": "white",
            "font.size": 10,
            "axes.titlesize": 12,
            "axes.titleweight": "bold",
            "axes.titlelocation": "left",
            "axes.titlepad": 12,
            "axes.edgecolor": GRID,
            "axes.labelcolor": MUTED,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "axes.axisbelow": True,
            "grid.color": GRID,
            "grid.linewidth": 0.8,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "text.color": INK,
            "legend.frameon": False,
            "lines.linewidth": 2,
        }
    )


def save(fig, name: str, folder: str | Path = "figures") -> None:
    """Save next to the notebook so the project README can show the same figure."""
    Path(folder).mkdir(exist_ok=True)
    fig.savefig(Path(folder) / f"{name}.png")


def label_bars(ax, fmt: str = "{:.0%}", horizontal: bool = True, pad: float = 0.015) -> None:
    """Write each bar's value just past its end."""
    lim = ax.get_xlim()[1] if horizontal else ax.get_ylim()[1]
    for p in ax.patches:
        if horizontal:
            v = p.get_width()
            ax.text(
                v + pad * lim, p.get_y() + p.get_height() / 2, fmt.format(v), va="center", bbox=HALO
            )
        else:
            v = p.get_height()
            ax.text(
                p.get_x() + p.get_width() / 2, v + pad * lim, fmt.format(v), ha="center", bbox=HALO
            )
