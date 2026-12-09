# Julia set

## Plotting example

Run the plotting example from the project root:

```shell
uv run python -m plots.simple_julia_set
```

The script plots `abs(z)` over 50 iterations for starting values `z=0j` and
`z=-0.82+0j`, using `c=-0.62772-0.42193j`. It saves the graph to
`plots/julia_set.png`.

Example output:

```text
Saved plot to plots/julia_set.png
```

![Julia set iteration plot](plots/julia_set.png)

The graph shows the magnitude `|z|` over iteration number. It does not show the
real and imaginary parts of `z` directly.

- The blue orbit starting at `z=0j` stays below the cutoff for the 50 iterations
  shown; this does not prove that it remains bounded forever.
- The purple orbit starting at `z=-0.82+0j` crosses the cutoff at about iteration
  10. The plot includes that first value beyond the cutoff, then stops the orbit.
- The dotted horizontal line marks the escape cutoff `|z|=2`.

Both orbits use `c=-0.62772-0.42193j`, illustrating how different starting
values evolve under the same Julia iteration.