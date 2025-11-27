# Simple Calculator

A robust, user-friendly calculator application with both CLI and GUI implementations.

## Features

- Basic arithmetic operations: addition, subtraction, multiplication, and division.
- Command-line (CLI) and Graphical User Interface (GUI) modes.
- Comprehensive error handling and input validation.
- High test coverage.

## File Structure

```
calculator/
├── src/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── operations.py
│   │   └── validator.py
│   ├── cli/
│   │   ├── __init__.py
│   │   └── calculator_cli.py
│   └── gui/
│       ├── __init__.py
│       └── calculator_gui.py
├── tests/
│   ├── __init__.py
│   ├── test_operations.py
│   ├── test_validator.py
│   ├── test_cli.py
│   └── test_gui.py
├── requirements.txt
├── pyproject.toml
├── README.md
└── main.py
```

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd calculator
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### CLI Version

To run the calculator in command-line mode, execute the following command:

```bash
python main.py
```

### GUI Version

To launch the graphical user interface, use the `--gui` flag:

```bash
python main.py --gui
```

## Running Tests

To run the test suite and see the coverage report, run the following command:

```bash
pytest --cov=src --cov-report=term-missing
```
