from main import julia_set


def test_julia_set_example():
    z = 1
    c = 2
    iterations = 5

    result = list(julia_set(z, c, iterations))

    assert result == [3, 11, 123, 15131, 228947163]