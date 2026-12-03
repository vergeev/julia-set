import pytest

from main import julia_set


@pytest.mark.parametrize(
    ("z", "c", "iterations", "expected"),
    [
        (
            0.1,
            0.2,
            5,
            [
                0.21000000000000002,
                0.2441,
                0.25958481,
                0.2673842735827361,
                0.2714943497593675,
            ],
        ),
        (0.25, 0.125, 1, [0.1875]),
        (0.25, 0.125, 2, [0.1875, 0.16015625]),
    ],
)
def test_julia_set(z: float, c: float, iterations: int, expected: list[float]):
    result = list(julia_set(z, c, iterations))

    assert result == expected
