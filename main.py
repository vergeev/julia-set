from collections.abc import Iterator


def f(z: int, c: int = 0) -> int:
    return z**2 + c


def julia_set(z: int, c: int, iterations: int) -> Iterator[int]:
    for _ in range(iterations):
        z = f(z, c)
        yield z


if __name__ == "__main__":
    print(list(julia_set(1, 2, 5)))
