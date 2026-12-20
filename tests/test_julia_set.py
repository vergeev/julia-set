import sys
from collections.abc import Callable
from itertools import islice
from types import ModuleType
from typing import TypeVar

import pytest

import julia_set
from julia_set import (
    escape_iteration,
    julia_orbit,
    julia_orbit_prefix,
    make_julia_orbit,
)

ProfileFunction = TypeVar("ProfileFunction", bound=Callable[..., object])


@pytest.mark.parametrize(
    ("z", "c", "iterations", "expected"),
    [
        (
            0.1,
            0.2,
            5,
            [
                0.1,
                0.21000000000000002,
                0.2441,
                0.25958481,
                0.2673842735827361,
                0.2714943497593675,
            ],
        ),
        (0.25, 0.125, 1, [0.25, 0.1875]),
        (0.25, 0.125, 2, [0.25, 0.1875, 0.16015625]),
        (0.25, 0.125, 0, [0.25]),
    ],
)
def test_julia_orbit_prefix(z: float, c: float, iterations: int, expected: list[float]):
    result = julia_orbit_prefix(z, c, iterations)

    assert result == expected


def test_julia_orbit_prefix_rejects_negative_iterations():
    with pytest.raises(ValueError):
        julia_orbit_prefix(0.25, 0.125, -1)


def test_julia_orbit_yields_successive_values():
    result = list(islice(julia_orbit(0.25, 0.125), 3))

    assert result == [0.25, 0.1875, 0.16015625]


@pytest.mark.parametrize("cached", [False, True])
def test_make_julia_orbit_configures_caching(cached: bool):
    cached_f = julia_set._cached_f
    cached_f.cache_clear()

    orbit = make_julia_orbit(cached=cached)
    expected = [0.25, 0.1875, 0.16015625]

    result = list(islice(orbit(0.25, 0.125), 3))
    list(islice(orbit(0.25, 0.125), 3))
    cache_hits = cached_f.cache_info().hits
    cached_f.cache_clear()

    assert result == expected
    assert cache_hits == (2 if cached else 0)


@pytest.mark.parametrize("line_profiled", [False, True])
def test_make_julia_orbit_configures_line_profiling(
    monkeypatch: pytest.MonkeyPatch, line_profiled: bool
):
    profiled_functions: list[Callable[..., object]] = []

    def record_profile(function: ProfileFunction) -> ProfileFunction:
        profiled_functions.append(function)
        return function

    line_profiler = ModuleType("line_profiler")
    line_profiler.__dict__["profile"] = record_profile
    monkeypatch.setitem(sys.modules, "line_profiler", line_profiler)

    orbit = make_julia_orbit(line_profiled=line_profiled)
    result = list(islice(orbit(0.25, 0.125), 3))

    assert result == [0.25, 0.1875, 0.16015625]
    assert len(profiled_functions) == (2 if line_profiled else 0)


def test_julia_orbit_complex_example():
    z = 0j
    c = -0.62772 - 0.42193j
    expected_z = [
        0j,
        -0.62772 - 0.42193j,
        -0.4117125265 + 0.1077777992j,
        -0.469828849523 - 0.510676940018j,
        -0.667771789222 + 0.057931518414j,
        -0.185156898345 - 0.499300067407j,
        -0.842737480308 - 0.237032296351j,
        0.026302151203 - 0.0224179996428j,
        -0.62753076355 - 0.423109283233j,
        -0.412946606356 + 0.109098183144j,
    ]
    # Magnitudes are easier to check by reading
    expected_magnitudes = [
        0.0,
        0.76,
        0.43,
        0.69,
        0.67,
        0.53,
        0.88,
        0.03,
        0.76,
        0.43,
    ]

    result = julia_orbit_prefix(z, c, 9)

    assert result == pytest.approx(expected_z, abs=1e-9, rel=0)
    assert [abs(value) for value in result] == pytest.approx(
        expected_magnitudes, abs=0.005, rel=0
    )


@pytest.mark.parametrize(
    ("z", "c", "max_iterations", "escape_radius", "expected"),
    [
        (0j, 0j, 3, 2.0, None),
        (2 + 0j, 0j, 3, 2.0, 1),
        (0j, 1 + 0j, 3, 2.0, 3),
        (0j, 1 + 0j, 2, 2.0, None),
        (0j, 0j, 0, 2.0, None),
        (0j, 0j, -1, 2.0, None),
    ],
)
def test_escape_iteration(
    z: complex,
    c: complex,
    max_iterations: int,
    escape_radius: float,
    expected: int | None,
):
    result = escape_iteration(z, c, max_iterations, escape_radius)

    assert result == expected
