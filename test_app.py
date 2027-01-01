import sys

import pytest

from app import add, divide, multiply, power, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(6, 3) == 2


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)


def test_power():
    assert power(2, 3) == 8


def test_matrix_311_failure_demo():
    if sys.version_info[:2] == (3, 11):
        assert False, "simulated failure on Python 3.11 for Q4.2"