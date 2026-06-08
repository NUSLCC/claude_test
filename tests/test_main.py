import pytest
from app.main import add, subtract, greet, multiply, is_even


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(5, 3) == 2


def test_greet():
    assert greet("World") == "Hello, World!"


def test_greet_empty_name():
    with pytest.raises(ValueError):
        greet("")


def test_multiply():
    assert multiply(4, 5) == 20
    assert multiply(0, 99) == 0


def test_is_even():
    assert is_even(4) is True
    assert is_even(7) is False
