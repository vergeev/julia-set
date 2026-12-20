import sys
from collections.abc import Callable

import pytest

import benchmarks.julia_orbit as julia_orbit_benchmark
from benchmarks.julia_orbit import Consumer


def test_main_disables_profiling_by_default(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    def single_sample(*args: object, **kwargs: object) -> list[float]:
        return [1.0]

    monkeypatch.setattr(sys, "argv", ["julia_orbit"])
    monkeypatch.setattr(julia_orbit_benchmark.timeit, "repeat", single_sample)

    julia_orbit_benchmark.main()
    output = capsys.readouterr().out

    assert "Line profiling enabled: False" in output
    assert "Memory profiling enabled: False" in output


@pytest.mark.parametrize(
    ("line_profiled", "memory_profiled", "expected_profiles"),
    [
        (False, False, []),
        (True, False, ["line"]),
        (False, True, ["memory"]),
        (True, True, ["line", "memory"]),
    ],
)
def test_configure_consumer_adds_selected_profilers(
    monkeypatch: pytest.MonkeyPatch,
    line_profiled: bool,
    memory_profiled: bool,
    expected_profiles: list[str],
):
    applied_profiles = []

    def tracking_profiler(name: str) -> Callable[[Consumer], Consumer]:
        def decorate(consumer: Consumer) -> Consumer:
            applied_profiles.append(name)
            return consumer

        return decorate

    monkeypatch.setattr(
        julia_orbit_benchmark, "line_profile", tracking_profiler("line")
    )
    monkeypatch.setattr(
        julia_orbit_benchmark, "memory_profile", tracking_profiler("memory")
    )

    consumer = julia_orbit_benchmark.configure_consumer(
        julia_orbit_benchmark.consume_streaming,
        line_profiled=line_profiled,
        memory_profiled=memory_profiled,
    )

    assert consumer is julia_orbit_benchmark.consume_streaming
    assert applied_profiles == expected_profiles
