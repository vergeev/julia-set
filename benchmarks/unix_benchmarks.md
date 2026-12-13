# macOS memory-monitoring benchmark summary

The benchmark's materializing consumer keeps every generated orbit value in a
list. With `--large`, it reaches one billion iterations and can require tens
of GiB. This note summarizes the `time -l`, per-process `footprint`, and
system-wide `vm_stat`/`vm.swapusage` observations. The figures come from
several runs, so they are useful for understanding the memory behavior, not as
one synchronized accounting breakdown.

## How the monitors were launched

From the project root, the benchmark and its per-process `footprint` sampler
were started with:

```shell
sh benchmarks/monitor_benchmark.sh
```

The script resolves the project interpreter using `uv`, starts the Python
benchmark directly with `--large`, then samples that Python process with
`footprint -p ... --swapped --sample 1`. In another terminal, the system-wide
compressor and swap monitor was started with:

```shell
sh benchmarks/monitor_swap.sh
```

It samples `vm_stat` and `sysctl vm.swapusage` about once per second. The
materializing workload is memory-intensive; the one-billion case should only
be run when the machine has enough available memory and swap.

## Results

### `/usr/bin/time -l`

| Run | Maximum RSS | Peak `phys_footprint` |
|---|---:|---:|
| Direct Python, 1 billion | `7.00 GiB` | `33.53 GiB` |

The direct-Python run took `2m9.80s` total (`115.11s` for the billion-case).

### Concurrent `footprint`, `vm_stat`, and swap observations

During one synchronized run, the process footprint and system-wide memory
counters changed as follows:

| Metric | Before / early | Peak | After large list released |
|---|---:|---:|---:|
| Process footprint | — | about `31 GB` | about `7,802 MB` |
| Pages stored in compressor (system-wide) | `1.40 GiB` | `19.69 GiB` | — |
| Pages occupied by compressor (system-wide) | `0.66 GiB` | `8.02 GiB` | — |
| Swap in use (system-wide) | `2.46 GiB` | `11.50 GiB` | `3.56 GiB` |

As footprint grew, compressor storage rose by about `18.3 GiB`, compressor
occupancy by `7.4 GiB`, and swap by `9.0 GiB`. The compressor counters later
plateaued or eased; swap and process footprint fell after the workload. Their
peaks were not all simultaneous. This is a clear temporal correlation with
increased memory pressure, not a breakdown of the process's footprint:
compressor and swap readings are system-wide, and the `footprint` `Swapped`
column combines compressed and storage-paged memory. A separate run peaked
near `37 GB` process footprint, with about `36 GB` in that combined column.

After the list was released, the process still showed about `7.8–8.1 GB` of
footprint, compared with a peak of `31–37 GB`. This shows that substantial
memory remained charged to the process after the list's lifetime; allocator
retention for reuse is one possible explanation. That explanation can be
tested by comparing live Python allocations (`tracemalloc`) and CPython
allocator statistics (`sys._debugmallocstats()`) before, during, and after a
smaller materializing run, alongside process-footprint samples. Instruments'
Allocations tool can further show whether system-allocator memory remains
live or has been freed. A fall in live allocations while process footprint
stays high would support allocator retention, though no single measure covers
every allocation source. The system-wide compressor and swap increases also
track the workload, but attributing an exact compressed-versus-swapped amount
to this process would require process-specific evidence beyond these
measurements.