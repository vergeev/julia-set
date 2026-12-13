#!/bin/sh
set -eu

project_root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$project_root"

if ! command -v footprint >/dev/null 2>&1; then
    printf '%s\n' "The macOS 'footprint' command is required." >&2
    exit 1
fi

printf '%s\n' \
    'Warning: the large materializing benchmark may require tens of GiB of memory.' >&2

python_executable=$(uv run python -c 'import sys; print(sys.executable)')
"$python_executable" -m benchmarks.julia_orbit --large &
python_pid=$!
printf 'Monitoring Python PID %s\n' "$python_pid"

footprint -p "$python_pid" --swapped --sample 1 &
footprint_pid=$!

cleanup() {
    kill "$footprint_pid" 2>/dev/null || true
    wait "$footprint_pid" 2>/dev/null || true
}

trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

wait "$python_pid"