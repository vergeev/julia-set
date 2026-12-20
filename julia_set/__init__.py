from collections.abc import Callable, Iterator
from functools import cache
from itertools import islice

Orbit = Callable[[complex, complex], Iterator[complex]]


def f(z: complex, c: complex = 0j) -> complex:
    return z**2 + c


_cached_f = cache(f)


def make_julia_orbit(*, cached: bool = False, line_profiled: bool = False) -> Orbit:
    step = _cached_f if cached else f

    def orbit(z: complex, c: complex) -> Iterator[complex]:
        """Yield the initial value and all subsequent Julia iterates indefinitely."""
        while True:
            yield z
            z = step(z, c)

    if line_profiled:
        from line_profiler import profile as line_profile

        step = line_profile(step)
        orbit = line_profile(orbit)

    return orbit


julia_orbit = make_julia_orbit()


def julia_orbit_prefix(z: complex, c: complex, iterations: int) -> list[complex]:
    """Return the initial value and the requested number of Julia iterates."""
    if iterations < 0:
        raise ValueError("iterations must be non-negative")
    return list(islice(julia_orbit(z, c), iterations + 1))


def escape_iteration(
    z: complex, c: complex, max_iterations: int, escape_radius: float
) -> int | None:
    """Return the first escape iteration, or None if it stays within the limit.

    Example:
        >>> escaped_at = escape_iteration(2 + 0j, 0j, 10, 2.0)
        >>> escaped_within_limit = escaped_at is not None
        >>> escaped_within_limit
        True
    """
    # Skip z₀; count recurrence applications from z₁ through zₙ.
    values = islice(julia_orbit(z, c), 1, max(0, max_iterations) + 1)
    for iteration, current_z in enumerate(values, start=1):
        if abs(current_z) > escape_radius:
            return iteration
    return None
