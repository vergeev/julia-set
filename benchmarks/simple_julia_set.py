"""Benchmark the time needed to consume the Julia orbit generator.

Run with ``uv run python -m benchmarks.simple_julia_set``. The benchmark
consumes each generated value without retaining it and takes approximately
133 seconds with the timings below.

Fresh results (median of three samples except for one sample at 1 billion):

| Iterations | Elapsed (s) | ns / iteration | Ratio vs previous |
|---:|---:|---:|---:|
| 1,000,000 | 0.099874 | 99.87 | — |
| 10,000,000 | 1.000087 | 100.01 | 10.01× |
| 100,000,000 | 9.986300 | 99.86 | 9.99× |
| 1,000,000,000 | 99.849326 | 99.85 | 10.00× |

These results illustrate the approximately linear growth in runtime as the
iteration count increases; they are not representative performance figures,
even for the same hardware. The 1-billion result is a single timing, not a
multi-sample median. Machine details were not retained, and timings vary by
hardware and system load.
"""

import statistics
import timeit
from collections import deque
from itertools import islice

from julia_set import julia_orbit


def consume(iterations: int) -> None:
    deque(islice(julia_orbit(0.1, 0.2), iterations + 1), maxlen=0)


sizes = (1_000_000, 10_000_000, 100_000_000, 1_000_000_000)


def main() -> None:
    timings: list[float] = []

    for size in sizes:
        # A single 1-billion-iteration run takes about 100 seconds.
        repeat = 3 if size < 1_000_000_000 else 1
        samples = timeit.repeat(
            lambda size=size: consume(size),
            repeat=repeat,
            number=1,
        )
        timings.append(statistics.median(samples))

    print("iterations | median/sample (s) | ns/iteration | ratio vs prior decade")
    print("-----------|------------|--------------|---------------------")

    for index, (size, elapsed) in enumerate(zip(sizes, timings)):
        ratio = "—" if index == 0 else f"{elapsed / timings[index - 1]:.2f}×"
        print(
            f"{size:>10,} | {elapsed:>10.6f} | "
            f"{elapsed / size * 1e9:>12.2f} | {ratio:>19}"
        )


if __name__ == "__main__":
    main()
