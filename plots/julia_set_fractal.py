"""Render a Julia set escape-time image using Python lists.

Run with ``uv run python -m plots.julia_set_fractal``. The image is saved to
``plots/julia_set_fractal.png``. The renderer does not import NumPy.

Example output::

    Saved plot to plots/julia_set_fractal.png
"""

from pathlib import Path

import matplotlib.pyplot as plt

from julia_set import escape_iteration


def main() -> None:
    c = -0.62772 - 0.42193j
    width = 500
    height = 500
    max_iterations = 200
    escape_radius = 2.0
    x_min = -1.5
    x_max = 1.5
    y_min = -1.5
    y_max = 1.5
    x_step = (x_max - x_min) / (width - 1)
    y_step = (y_max - y_min) / (height - 1)
    pixels: list[list[int]] = []

    for row in range(height):
        imaginary = y_min + row * y_step
        pixel_row: list[int] = []
        for column in range(width):
            real = x_min + column * x_step
            escaped_at = escape_iteration(
                complex(real, imaginary), c, max_iterations, escape_radius
            )
            escaped_within_limit = escaped_at is not None
            if escaped_within_limit:
                intensity = int(escaped_at * 255 / max_iterations)
            else:
                intensity = 255
            pixel_row.append(intensity)
        pixels.append(pixel_row)

    fig, ax = plt.subplots(figsize=(8, 8), facecolor="black")
    ax.imshow(
        pixels,
        cmap="gray",
        origin="lower",
        extent=(x_min, x_max, y_min, y_max),
        interpolation="nearest",
        vmin=0,
        vmax=255,
    )
    ax.set_axis_off()
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)

    output_path = Path(__file__).with_name("julia_set_fractal.png")
    fig.savefig(output_path, dpi=150, facecolor="black")
    plt.close(fig)
    print("Saved plot to plots/julia_set_fractal.png")


if __name__ == "__main__":
    main()
