"""Benchmark the time needed to consume the Julia set generator.

Run with ``uv run python -m benchmarks.simple_julia_set``. The benchmark
consumes each generated value without retaining it and takes approximately
105 seconds with the recorded timings below.

Historical results (three samples except for one sample at 1 billion):

| Iterations | Elapsed (s) | ns / iteration | Ratio vs previous |
|---:|---:|---:|---:|
| 1,000,000 | 0.077703 | 77.70 | — |
| 10,000,000 | 0.778002 | 77.80 | 10.01× |
| 100,000,000 | 7.825096 | 78.25 | 10.06× |
| 1,000,000,000 | 78.566000 | 78.57 | 10.04× |

These are previously recorded measurements; machine details were not retained.
Fresh timings will vary by hardware and system load.
"""

import statistics
import timeit
from collections import deque

from main import julia_set


def consume(iterations: int) -> None:
    deque(julia_set(0.1, 0.2, iterations), maxlen=0)


sizes = (1_000_000, 10_000_000, 100_000_000, 1_000_000_000)


def main() -> None:
    timings: list[float] = []

    for size in sizes:
        repeat = 3 if size < 1_000_000_000 else 1  # Keep the benchmark practical.
        samples = timeit.repeat(
            lambda size=size: consume(size),
            repeat=repeat,
            number=1,
        )
        timings.append(statistics.median(samples))

    print("iterations | median (s) | ns/iteration | ratio vs prior decade")
    print("-----------|------------|--------------|---------------------")

    for index, (size, elapsed) in enumerate(zip(sizes, timings)):
        ratio = "—" if index == 0 else f"{elapsed / timings[index - 1]:.2f}×"
        print(
            f"{size:>10,} | {elapsed:>10.6f} | "
            f"{elapsed / size * 1e9:>12.2f} | {ratio:>19}"
        )


if __name__ == "__main__":
    main()
