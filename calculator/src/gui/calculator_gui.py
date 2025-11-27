import tkinter as tk
from tkinter import messagebox
from src.core.operations import add, subtract, multiply, divide
from src.core.validator import validate_numeric_input

class CalculatorApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("350x450")
        self.root.resizable(False, False)
        
        # Configure style
        self.root.configure(bg="#f0f0f0")
        
        # Display frame
        self.display_frame = tk.Frame(self.root, bg="#333333", bd=5, relief=tk.RAISED)
        self.display_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Display
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        self.display = tk.Entry(
            self.display_frame, 
            textvariable=self.display_var,
            font=("Arial", 24),
            justify=tk.RIGHT,
            bd=0,
            bg="#333333",
            fg="white"
        )
        self.display.pack(fill=tk.BOTH, ipady=15)
        
        # Button frame
        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Configure grid layout
        self.button_frame.columnconfigure(0, weight=1)
        self.button_frame.columnconfigure(1, weight=1)
        self.button_frame.columnconfigure(2, weight=1)
        self.button_frame.columnconfigure(3, weight=1)
        
        # Calculator state
        self.current_value = "0"
        self.operation = None
        self.previous_value = None
        
        self._create_buttons()
        
    def _create_buttons(self):
        """Create and arrange calculator buttons."""
        # Button configuration
        button_config = {
            "font": ("Arial", 18),
            "bd": 0,
            "relief": tk.FLAT,
            "width": 3,
            "height": 1
        }
        
        # Button definitions: (text, row, col, bg_color, command)
        buttons = [
            ('7', 1, 0, '#e0e0e0', lambda: self.add_to_display('7')),
            ('8', 1, 1, '#e0e0e0', lambda: self.add_to_display('8')),
            ('9', 1, 2, '#e0e0e0', lambda: self.add_to_display('9')),
            ('/', 1, 3, '#ff9800', lambda: self.set_operation('/')),
            
            ('4', 2, 0, '#e0e0e0', lambda: self.add_to_display('4')),
            ('5', 2, 1, '#e0e0e0', lambda: self.add_to_display('5')),
            ('6', 2, 2, '#e0e0e0', lambda: self.add_to_display('6')),
            ('*', 2, 3, '#ff9800', lambda: self.set_operation('*')),
            
            ('1', 3, 0, '#e0e0e0', lambda: self.add_to_display('1')),
            ('2', 3, 1, '#e0e0e0', lambda: self.add_to_display('2')),
            ('3', 3, 2, '#e0e0e0', lambda: self.add_to_display('3')),
            ('-', 3, 3, '#ff9800', lambda: self.set_operation('-')),
            
            ('0', 4, 0, '#e0e0e0', lambda: self.add_to_display('0')),
            ('.', 4, 1, '#e0e0e0', lambda: self.add_to_display('.')),
            ('=', 4, 2, '#4caf50', self.calculate),
            ('+', 4, 3, '#ff9800', lambda: self.set_operation('+')),
            
            ('C', 5, 0, '#f44336', self.clear_display),
            ('←', 5, 1, '#9e9e9e', self.backspace),
        ]
        
        # Create buttons
        for (text, row, col, bg_color, command) in buttons:
            btn = tk.Button(
                self.button_frame,
                text=text,
                bg=bg_color,
                fg="white" if bg_color != '#e0e0e0' else "black",
                activebackground="#cccccc",
                command=command,
                **button_config
            )
            btn.grid(row=row, column=col, padx=2, pady=2, sticky="nsew")
            self.button_frame.rowconfigure(row, weight=1)
        
        # Configure equal button to span two columns
        self.button_frame.grid_columnconfigure(2, weight=2)
    
    def add_to_display(self, value: str) -> None:
        """Add digit or decimal point to display."""
        if self.display_var.get() == "0" or self.display_var.get() == "Error":
            self.display_var.set(value)
        else:
            self.display_var.set(self.display_var.get() + value)
        
        self.current_value = self.display_var.get()
    
    def clear_display(self) -> None:
        """Reset calculator state."""
        self.display_var.set("0")
        self.current_value = "0"
        self.operation = None
        self.previous_value = None
    
    def backspace(self) -> None:
        """Remove last character from display."""
        current = self.display_var.get()
        if len(current) > 1:
            self.display_var.set(current[:-1])
        else:
            self.display_var.set("0")
        self.current_value = self.display_var.get()
    
    def set_operation(self, op: str) -> None:
        """Set the operation and store current value."""
        try:
            self.previous_value = float(self.display_var.get())
        except ValueError:
            self.display_var.set("Error")
            return
        
        self.operation = op
        self.display_var.set("0")
        self.current_value = "0"
    
    def calculate(self) -> None:
        """Perform calculation based on stored operation."""
        if self.operation is None or self.previous_value is None:
            return
        
        try:
            current = float(self.display_var.get())
            prev = self.previous_value
            
            if self.operation == '+':
                result = add(prev, current)
            elif self.operation == '-':
                result = subtract(prev, current)
            elif self.operation == '*':
                result = multiply(prev, current)
            elif self.operation == '/':
                result = divide(prev, current)
            
            # Format result to avoid excessive decimal places
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            
            self.display_var.set(str(result))
            self.current_value = str(result)
            self.operation = None
            self.previous_value = None
            
        except ZeroDivisionError:
            self.display_var.set("Error: Division by zero")
            self.operation = None
        except Exception as e:
            self.display_var.set(f"Error: {str(e)}")
            self.operation = None

def run_gui_calculator():
    """Launch the GUI calculator application."""
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
