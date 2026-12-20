# Julia set

## Plotting example

Run the plotting example from the project root:

```shell
uv run python -m plots.julia_orbit_comparison
```

The script plots `abs(z)` over 50 iterations for starting values `z=0j` and
`z=-0.82+0j`, using `c=-0.62772-0.42193j`. It saves the graph to
`plots/julia_orbit_comparison.png`.

![Julia set iteration plot](plots/julia_orbit_comparison.png)

The graph shows the magnitude `|z|` over iteration number. It does not show the
real and imaginary parts of `z` directly.

- The blue orbit starting at `z=0j` stays below the cutoff for the 50 iterations
  shown; this does not prove that it remains bounded forever.
- The purple orbit starting at `z=-0.82+0j` crosses the cutoff at about iteration
  10. The plot includes that first value beyond the cutoff, then stops the orbit.
- The dotted horizontal line marks the escape cutoff `|z|=2`.

Both orbits use `c=-0.62772-0.42193j`, illustrating how different starting
values evolve under the same Julia iteration.

## Fractal image example

Run it from the project root:

```shell
uv run python -m plots.julia_set_fractal
```

It saves the image to `plots/julia_set_fractal.png`:

![Julia set escape-time fractal](plots/julia_set_fractal.png)

Each pixel represents a starting value `z` in the complex plane. The renderer
repeatedly applies the Julia iteration `z = z² + c`, using the fixed parameter
`c=-0.62772-0.42193j`, and checks whether `|z|` exceeds the escape radius `2`.
The pixel's shade represents how quickly its orbit escapes; values that do not
escape within the iteration limit are shown as white. This finite-iteration
image approximates the filled Julia set: it does not prove that a point remains
bounded forever.

## Profiling the orbit benchmark

The benchmark's line and memory profilers are disabled by default. Enable either
with `--line-profile` or `--memory-profile`; for example, enable both with:

```shell
uv run python -m benchmarks.julia_orbit --consumer materializing --line-profile --memory-profile
```

Run the benchmark with Scalene from the project root, then view the profile in
the terminal:

```shell
scalene run benchmarks/julia_orbit.py --consumer materializing --cached
scalene view --cli
```

Memray is available as a development dependency. From the project root, run
separate captures for the streaming and materializing consumers. The built-in
profilers are off by default, avoiding their instrumentation overhead in these
captures:

```shell
uv run memray run -o streaming.bin -m benchmarks.julia_orbit --consumer streaming
uv run memray run -o materializing.bin -m benchmarks.julia_orbit --consumer materializing
```

Each command captures the default benchmark sizes through one million
iterations. Get a terminal summary or generate an HTML flame graph with:

```shell
uv run memray summary streaming.bin
uv run memray flamegraph -o streaming.html streaming.bin
uv run memray summary materializing.bin
uv run memray flamegraph -o materializing.html materializing.bin
```

PySpy can sample the benchmark without adding instrumentation to the
application. View live samples in the terminal with:

```shell
sudo uv run py-spy top -- python -m benchmarks.julia_orbit --large --consumer streaming
```

The large benchmark includes up to one billion iterations and takes about two
minutes based on historical timings.

The `--large` option adds runs through one billion iterations; the
materializing consumer at that size may require tens of GiB of memory.
