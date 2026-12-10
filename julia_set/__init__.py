from collections.abc import Iterator
from itertools import islice


def f(z: complex, c: complex = 0j) -> complex:
    return z**2 + c


def julia_orbit(z: complex, c: complex) -> Iterator[complex]:
    """Yield the initial value and all subsequent Julia iterates indefinitely."""
    while True:
        yield z
        z = f(z, c)


def julia_orbit_prefix(z: complex, c: complex, iterations: int) -> list[complex]:
    """Return the requested number of orbit values, starting with the initial value."""
    if iterations < 0:
        raise ValueError("iterations must be non-negative")
    return list(islice(julia_orbit(z, c), iterations))


def escape_iteration(
    z: complex, c: complex, max_iterations: int, escape_radius: float
) -> int | None:
    # Skip z₀; count recurrence applications from z₁ through zₙ.
    values = islice(julia_orbit(z, c), 1, max(0, max_iterations) + 1)
    for iteration, current_z in enumerate(values, start=1):
        if abs(current_z) > escape_radius:
            return iteration
    return None
