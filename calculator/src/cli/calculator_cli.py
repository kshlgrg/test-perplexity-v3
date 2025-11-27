from typing import Tuple, Optional
from src.core.operations import add, subtract, multiply, divide
from src.core.validator import validate_numeric_input, validate_operation_choice

def get_user_input() -> Tuple[Optional[float], Optional[float], Optional[str]]:
    """Collect and validate user inputs for calculation."""
    print("\nSelect operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    
    choice = input("Enter choice (1-4): ")
    if not validate_operation_choice(choice):
        print("Error: Invalid operation choice. Please enter 1, 2, 3, or 4.")
        return None, None, None
    
    num1_str = input("Enter first number: ")
    num1 = validate_numeric_input(num1_str)
    if num1 is None:
        print("Error: First input must be a valid number.")
        return None, None, None
    
    num2_str = input("Enter second number: ")
    num2 = validate_numeric_input(num2_str)
    if num2 is None:
        print("Error: Second input must be a valid number.")
        return None, None, None
    
    return num1, num2, choice

def perform_calculation(num1: float, num2: float, operation: str) -> Optional[float]:
    """Execute the selected operation and return result."""
    try:
        if operation == '1':
            return add(num1, num2)
        elif operation == '2':
            return subtract(num1, num2)
        elif operation == '3':
            return multiply(num1, num2)
        elif operation == '4':
            return divide(num1, num2)
    except ZeroDivisionError as e:
        print(f"Calculation error: {str(e)}")
        return None

def display_result(num1: float, num2: float, operation: str, result: float) -> None:
    """Format and print the calculation result."""
    symbols = {'1': '+', '2': '-', '3': '*', '4': '/'}
    print(f"\nResult: {num1} {symbols[operation]} {num2} = {result}")

def run_cli_calculator() -> None:
    """Main CLI calculator loop with proper error handling."""
    print("=== Simple Calculator (CLI) ===")
    
    while True:
        num1, num2, operation = get_user_input()
        
        if None in (num1, num2, operation):
            continue
        
        result = perform_calculation(num1, num2, operation)
        if result is not None:
            display_result(num1, num2, operation, result)
        
        if input("\nPerform another calculation? (y/n): ").lower() != 'y':
            print("Exiting calculator. Goodbye!")
            break
