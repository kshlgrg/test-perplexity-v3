import pytest
import tkinter as tk
from src.gui.calculator_gui import CalculatorApp

@pytest.fixture
def app():
    root = tk.Tk()
    app = CalculatorApp(root)
    yield app
    root.destroy()

def test_app_initialization(app):
    assert app.root.title() == "Simple Calculator"
    assert app.display_var.get() == "0"

def test_add_to_display(app):
    app.add_to_display("5")
    assert app.display_var.get() == "5"
    app.add_to_display("3")
    assert app.display_var.get() == "53"

def test_clear_display(app):
    app.add_to_display("123")
    app.clear_display()
    assert app.display_var.get() == "0"

def test_backspace(app):
    app.add_to_display("123")
    app.backspace()
    assert app.display_var.get() == "12"
    app.backspace()
    assert app.display_var.get() == "1"
    app.backspace()
    assert app.display_var.get() == "0"

def test_set_operation(app):
    app.add_to_display("10")
    app.set_operation("+")
    assert app.previous_value == 10.0
    assert app.operation == "+"
    assert app.display_var.get() == "0"

def test_calculate_add(app):
    app.add_to_display("10")
    app.set_operation("+")
    app.add_to_display("5")
    app.calculate()
    assert app.display_var.get() == "15"

def test_calculate_subtract(app):
    app.add_to_display("20")
    app.set_operation("-")
    app.add_to_display("8")
    app.calculate()
    assert app.display_var.get() == "12"

def test_calculate_multiply(app):
    app.add_to_display("7")
    app.set_operation("*")
    app.add_to_display("6")
    app.calculate()
    assert app.display_var.get() == "42"

def test_calculate_divide(app):
    app.add_to_display("50")
    app.set_operation("/")
    app.add_to_display("10")
    app.calculate()
    assert app.display_var.get() == "5"

def test_calculate_divide_by_zero(app):
    app.add_to_display("10")
    app.set_operation("/")
    app.add_to_display("0")
    app.calculate()
    assert "Error: Division by zero" in app.display_var.get()
