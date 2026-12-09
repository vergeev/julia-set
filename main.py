from collections.abc import Iterator
from itertools import islice


def f(z: complex, c: complex = 0j) -> complex:
    return z**2 + c


def julia_set(z: complex, c: complex) -> Iterator[complex]:
    while True:
        z = f(z, c)
        yield z


if __name__ == "__main__":
    print(list(islice(julia_set(0.1, 0.2), 5)))
