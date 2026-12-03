from collections.abc import Iterator


def f(z: float, c: float = 0.0) -> float:
    return z**2 + c


def julia_set(z: float, c: float, iterations: int) -> Iterator[float]:
    for _ in range(iterations):
        z = f(z, c)
        yield z


if __name__ == "__main__":
    print(list(julia_set(0.1, 0.2, 5)))
