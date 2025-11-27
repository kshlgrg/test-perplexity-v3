from typing import Tuple, Optional

def validate_numeric_input(input_str: str) -> Optional[float]:
    """Convert string to float if valid, otherwise return None."""
    try:
        return float(input_str)
    except ValueError:
        return None

def validate_operation_choice(choice: str) -> bool:
    """Check if operation choice is valid (1-4)."""
    return choice in {'1', '2', '3', '4'}
