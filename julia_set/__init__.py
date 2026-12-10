from collections.abc import Iterator
from itertools import islice


def f(z: complex, c: complex = 0j) -> complex:
    return z**2 + c


def julia_orbit(z: complex, c: complex) -> Iterator[complex]:
    while True:
        z = f(z, c)
        yield z


def julia_orbit_prefix(z: complex, c: complex, iterations: int) -> list[complex]:
    return list(islice(julia_orbit(z, c), iterations))


def escape_iteration(
    z: complex, c: complex, max_iterations: int, escape_radius: float
) -> int | None:
    values = islice(julia_orbit(z, c), max(0, max_iterations))
    for iteration, current_z in enumerate(values, start=1):
        if abs(current_z) > escape_radius:
            return iteration
    return None
