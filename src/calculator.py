"""A small calculator module used as the project for the CI/CD pipeline task.

Each public function is a single arithmetic operation. The module has no
dependencies outside the Python standard library.
"""


class CalculatorError(ValueError):
    """Raised when an operation cannot be performed."""


def add(a, b):
    """Return a + b."""
    return a + b


def subtract(a, b):
    """Return a - b."""
    return a - b


def multiply(a, b):
    """Return a * b."""
    return a * b


def divide(a, b):
    """Return a / b, or raise CalculatorError when b is zero."""
    if b == 0:
        raise CalculatorError("cannot divide by zero")
    return a / b
