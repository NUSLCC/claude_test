import pytest
from app.main import add, subtract, greet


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
