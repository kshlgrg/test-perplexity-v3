import argparse
from src.cli.calculator_cli import run_cli_calculator
from src.gui.calculator_gui import run_gui_calculator

def main():
    parser = argparse.ArgumentParser(description='Simple Calculator Application')
    parser.add_argument('--gui', action='store_true', help='Launch GUI version instead of CLI')
    args = parser.parse_args()
    
    if args.gui:
        run_gui_calculator()
    else:
        run_cli_calculator()

if __name__ == "__main__":
    main()
