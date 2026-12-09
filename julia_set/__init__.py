from collections.abc import Iterator


def f(z: complex, c: complex = 0j) -> complex:
    return z**2 + c


def julia_set(z: complex, c: complex) -> Iterator[complex]:
    while True:
        z = f(z, c)
        yield z
