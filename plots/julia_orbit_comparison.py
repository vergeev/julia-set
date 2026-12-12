"""Plot the evolution of two Julia set orbits.

Run with ``uv run python -m plots.julia_orbit_comparison``. The graph is saved to
``plots/julia_orbit_comparison.png``.

Example output::

    Saved plot to plots/julia_orbit_comparison.png
"""

from itertools import islice
from pathlib import Path

import matplotlib.pyplot as plt

from julia_set import escape_iteration, julia_orbit


def main() -> None:
    c = -0.62772 - 0.42193j
    cutoff = 2.0
    iterations = 50
    examples: list[tuple[complex, str, str, str, str]] = [
        (0j, "z=0j", "o", "tab:blue", "-"),
        (-0.82 + 0j, "z=(-0.82+0j)", "d", "tab:purple", ":"),
    ]

    fig, ax = plt.subplots()

    for initial_z, label, marker, color, linestyle in examples:
        values = [initial_z]
        # Deliberately recompute the orbit for now; escape_iteration does not return
        # the intermediate values needed to plot it.
        escaped_at = escape_iteration(initial_z, c, iterations, cutoff)
        escaped_within_limit = escaped_at is not None
        iterations_to_plot = escaped_at if escaped_within_limit else iterations

        for z in islice(julia_orbit(initial_z, c), 1, iterations_to_plot + 1):
            values.append(z)

        ax.plot(
            range(len(values)),
            [abs(z) for z in values],
            marker=marker,
            color=color,
            linestyle=linestyle,
            label=label,
        )

    ax.axhline(cutoff, color="black", linestyle=":", linewidth=2)
    ax.text(25, cutoff - 0.1, "cutoff", ha="center", va="top")
    ax.set_xlim(0, iterations)
    ax.set_ylim(0, 2.1)
    ax.set_xlabel("Iteration")
    ax.set_ylabel("abs(z)")
    ax.set_title("Two examples of the evolution of abs(z)\nwith c=-0.62772-0.42193j")
    ax.grid(True, linestyle=":", alpha=0.7)
    ax.legend()
    fig.tight_layout()

    output_path = Path(__file__).with_name("julia_orbit_comparison.png")
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    print("Saved plot to plots/julia_orbit_comparison.png")


if __name__ == "__main__":
    main()
