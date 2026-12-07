import pytest

from lab import add, divide, factorial, is_even, main


@pytest.mark.parametrize("a, b, expected", [(2, 3, 5), (-1, 1, 0), (0, 0, 0)])
def test_add(a, b, expected):
    assert add(a, b) == expected


def test_divide():
    assert divide(10, 4) == 2.5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)


@pytest.mark.parametrize("n, expected", [(0, 1), (1, 1), (5, 120), (10, 3628800)])
def test_factorial(n, expected):
    assert factorial(n) == expected


def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-1)


@pytest.mark.parametrize("n, expected", [(0, True), (7, False), (10, True), (-3, False)])
def test_is_even(n, expected):
    assert is_even(n) is expected


def test_main(capsys):
    main()
    out = capsys.readouterr().out
    assert "factorial(5) = 120" in out
