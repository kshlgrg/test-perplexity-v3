import pytest
from src.core.validator import validate_numeric_input, validate_operation_choice

def test_validate_numeric_input():
    assert validate_numeric_input("5") == 5.0
    assert validate_numeric_input("-3.14") == -3.14
    assert validate_numeric_input("0") == 0.0
    assert validate_numeric_input("abc") is None
    assert validate_numeric_input("") is None

def test_validate_operation_choice():
    assert validate_operation_choice("1") is True
    assert validate_operation_choice("2") is True
    assert validate_operation_choice("3") is True
    assert validate_operation_choice("4") is True
    assert validate_operation_choice("5") is False
    assert validate_operation_choice("0") is False
    assert validate_operation_choice("a") is False
    assert validate_operation_choice("") is False
