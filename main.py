from collections.abc import Iterator


def f(z: complex, c: complex = 0j) -> complex:
    return z**2 + c


def julia_set(z: complex, c: complex, iterations: int) -> Iterator[complex]:
    for _ in range(iterations):
        z = f(z, c)
        yield z


if __name__ == "__main__":
    print(list(julia_set(0.1, 0.2, 5)))
