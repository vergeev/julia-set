"""Benchmark consuming finite prefixes of the Julia orbit.

Run with ``uv run python -m benchmarks.julia_orbit --consumer streaming`` or
``uv run python -m benchmarks.julia_orbit --consumer materializing`` for sizes
through one million iterations. Line and memory profiling are disabled by
default; pass ``--line-profile`` or ``--memory-profile`` to enable either one.
Pass ``--cached`` to enable step caching, or ``--no-cached`` to disable it.
Pass ``--large`` to include ten million, 100 million, and one billion
iterations. Large materializing runs may require tens of GiB of memory. On
macOS, inspect resource usage with::

    /usr/bin/time -l -h uv run python -m benchmarks.julia_orbit --large

Historical results from an earlier streaming run (median of three samples,
except for one sample at one billion iterations):

| Iterations | Elapsed (s) | ns / iteration | Ratio vs previous |
|---:|---:|---:|---:|
| 1,000,000 | 0.099874 | 99.87 | — |
| 10,000,000 | 1.000087 | 100.01 | 10.01× |
| 100,000,000 | 9.986300 | 99.86 | 9.99× |
| 1,000,000,000 | 99.849326 | 99.85 | 10.00× |

The roughly 10× increase in runtime for each 10× increase in iterations
illustrates approximately linear growth. These historical timings describe
the streaming consumer and are illustrative, not representative performance
figures, even for the same hardware; timings vary with hardware and system
load. The one-billion result is a single sample, and machine details were not
retained.
"""

import argparse
import statistics
import timeit
from collections import deque
from collections.abc import Callable
from itertools import islice
from typing import cast

from julia_set import Orbit, make_julia_orbit

Consumer = Callable[[int, Orbit], None]


def consume_streaming(iterations: int, orbit: Orbit) -> None:
    deque(islice(orbit(0.1, 0.2), iterations + 1), maxlen=0)


def consume_materializing(iterations: int, orbit: Orbit) -> None:
    # Deliberately retain every value to measure the O(iterations) memory cost.
    _ = list(islice(orbit(0.1, 0.2), iterations + 1))


def configure_consumer(
    consumer: Consumer, *, line_profiled: bool, memory_profiled: bool
) -> Consumer:
    if line_profiled:
        from line_profiler import profile as line_profile

        consumer = line_profile(consumer)
    if memory_profiled:
        from memory_profiler import profile as memory_profile

        consumer = cast(Consumer, memory_profile(consumer))
    return consumer


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--large",
        action="store_true",
        help="also benchmark 10 million, 100 million, and 1 billion iterations",
    )
    parser.add_argument(
        "--cached",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="cache repeated Julia iteration inputs (default: disabled)",
    )
    parser.add_argument(
        "--line-profile",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="profile Julia iteration and consumer lines (default: disabled)",
    )
    parser.add_argument(
        "--memory-profile",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="profile consumer memory use (default: disabled)",
    )
    parser.add_argument(
        "--consumer",
        choices=("streaming", "materializing"),
        default="materializing",
        help="stream and discard values, or retain them in a list (default)",
    )
    args = parser.parse_args()

    orbit = make_julia_orbit(cached=args.cached, line_profiled=args.line_profile)
    consume = configure_consumer(
        consume_streaming if args.consumer == "streaming" else consume_materializing,
        line_profiled=args.line_profile,
        memory_profiled=args.memory_profile,
    )
    sizes = (1_000, 10_000, 100_000, 1_000_000)
    if args.large:
        sizes += (10_000_000, 100_000_000, 1_000_000_000)

    timings: list[float] = []

    for size in sizes:
        samples = timeit.repeat(
            lambda size=size: consume(size, orbit),
            # No need to repeat more than once for large sizes
            repeat=1 if size >= 100_000_000 else 3,
            number=1,
        )
        timings.append(statistics.median(samples))

    print(f"Consumer mode: {args.consumer}")
    print(f"Cache enabled: {args.cached}")
    print(f"Line profiling enabled: {args.line_profile}")
    print(f"Memory profiling enabled: {args.memory_profile}")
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
