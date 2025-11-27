from typing import Union, Optional

Number = Union[int, float]

def add(a: Number, b: Number) -> Number:
    """Return the sum of two numbers."""
    return a + b

def subtract(a: Number, b: Number) -> Number:
    """Return the difference of two numbers."""
    return a - b

def multiply(a: Number, b: Number) -> Number:
    """Return the product of two numbers."""
    return a * b

def divide(a: Number, b: Number) -> float:
    """
    Return the quotient of two numbers.
    Raises ZeroDivisionError if divisor is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed")
    return a / b
