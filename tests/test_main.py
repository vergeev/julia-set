from main import julia_set


def test_julia_set_example():
    z = 0.1
    c = 0.2
    iterations = 5

    result = list(julia_set(z, c, iterations))

    assert result == [
        0.21000000000000002,
        0.2441,
        0.25958481,
        0.2673842735827361,
        0.2714943497593675,
    ]
