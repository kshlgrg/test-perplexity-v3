import pytest
from unittest.mock import patch
from src.cli.calculator_cli import run_cli_calculator

@patch('builtins.input', side_effect=['1', '10', '20', 'n'])
def test_run_cli_calculator_add(mock_input, capsys):
    run_cli_calculator()
    captured = capsys.readouterr()
    assert "Result: 10.0 + 20.0 = 30.0" in captured.out

@patch('builtins.input', side_effect=['2', '30', '5', 'n'])
def test_run_cli_calculator_subtract(mock_input, capsys):
    run_cli_calculator()
    captured = capsys.readouterr()
    assert "Result: 30.0 - 5.0 = 25.0" in captured.out

@patch('builtins.input', side_effect=['3', '4', '6', 'n'])
def test_run_cli_calculator_multiply(mock_input, capsys):
    run_cli_calculator()
    captured = capsys.readouterr()
    assert "Result: 4.0 * 6.0 = 24.0" in captured.out

@patch('builtins.input', side_effect=['4', '100', '10', 'n'])
def test_run_cli_calculator_divide(mock_input, capsys):
    run_cli_calculator()
    captured = capsys.readouterr()
    assert "Result: 100.0 / 10.0 = 10.0" in captured.out

@patch('builtins.input', side_effect=['5', '1', '10', '20', 'n'])
def test_run_cli_calculator_invalid_choice(mock_input, capsys):
    run_cli_calculator()
    captured = capsys.readouterr()
    assert "Error: Invalid operation choice." in captured.out
