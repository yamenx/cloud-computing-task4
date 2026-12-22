"""Unit tests for src/calculator.py (pytest)."""

import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from calculator import CalculatorError, add, divide, multiply, subtract


def test_add():
    assert add(2, 3) == 5


def test_add_with_negative_number():
    assert add(2, -5) == -3


def test_subtract():
    assert subtract(10, 4) == 6


def test_subtract_gives_negative_result():
    assert subtract(4, 10) == -6


def test_multiply():
    assert multiply(6, 7) == 42


def test_multiply_by_zero():
    assert multiply(123, 0) == 0


def test_divide():
    assert divide(9, 3) == 3


def test_divide_returns_float():
    assert divide(7, 2) == 3.5


def test_divide_by_zero_raises():
    with pytest.raises(CalculatorError):
        divide(5, 0)
