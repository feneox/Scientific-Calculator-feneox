import customtkinter as ctk
from math import *
import re

def factorial(n):
    if n < 0:
        return "Error"
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, int(n) + 1):
        result *= i
    return result

class ScientificCalculator(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("Scientific Calculator")
        self.geometry("400x750")
        self.resizable(False, False)
        
        # Theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Variables
        self.current_expression = ""
        self.result_var = ctk.StringVar(value="0")
        self.expression_var = ctk.StringVar(value="")
        
        # Colors
        self.bg_color = "#0a0a0a"
        self.display_bg = "#1a1a1a"
        self.button_bg = "#2a2a2a"
        self.button_hover = "#3a3a3a"
        self.operator_color = "#ff6b35"
        self.operator_hover = "#ff8555"
        self.equals_color = "#4ecdc4"
        self.equals_hover = "#6eddd5"
        self.function_color = "#1a4d4d"
        self.function_hover = "#2a6d6d"
        
        self.configure(fg_color=self.bg_color)
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main container with padding
        main_frame = ctk.CTkFrame(self, fg_color=self.bg_color, corner_radius=0)
        main_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Display frame with shadow effect
        display_frame = ctk.CTkFrame(
            main_frame,
            fg_color=self.display_bg,
            corner_radius=20,
            border_width=0
        )
        display_frame.pack(fill="x", pady=(0, 20))
        
        # Expression label
        expression_label = ctk.CTkLabel(
            display_frame,
            textvariable=self.expression_var,
            font=("SF Pro Display", 16),
            text_color="#888888",
            anchor="e",
            height=30
        )
        expression_label.pack(fill="x", padx=20, pady=(15, 0))
        
        # Result label
        result_label = ctk.CTkLabel(
            display_frame,
            textvariable=self.result_var,
            font=("SF Pro Display", 48, "bold"),
            text_color="#ffffff",
            anchor="e",
            height=70
        )
        result_label.pack(fill="x", padx=20, pady=(5, 15))
        
        # Buttons frame
        buttons_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        buttons_frame.pack(fill="both", expand=True)
        
        # Button layout - Scientific calculator
        buttons = [
            ['C', '⌫', '(', ')'],
            ['sin', 'cos', 'tan', 'log'],
            ['7', '8', '9', '/'],
            ['4', '5', '6', '×'],
            ['1', '2', '3', '−'],
            ['π', '0', '.', '+'],
            ['√', '^', '%', '!']
        ]
        
        for i, row in enumerate(buttons):
            buttons_frame.grid_rowconfigure(i, weight=1, uniform="row")
            for j, btn_text in enumerate(row):
                buttons_frame.grid_columnconfigure(j, weight=1, uniform="col")
                self.create_button(buttons_frame, btn_text, i, j)
        
        # Add equals button spanning the full width at the bottom
        buttons_frame.grid_rowconfigure(7, weight=1, uniform="row")
        self.create_button(buttons_frame, '=', 7, 0)
    
    def create_button(self, parent, text, row, col):
        # Determine button color
        if text == '=':
            fg_color = self.equals_color
            hover_color = self.equals_hover
            text_color = "#ffffff"
            colspan = 4  # Make equals button span all columns
        elif text in ['C', '⌫']:
            fg_color = "#ff4444"
            hover_color = "#ff6666"
            text_color = "#ffffff"
            colspan = 1
        elif text in ['+', '−', '×', '/', '^', '%']:
            fg_color = self.operator_color
            hover_color = self.operator_hover
            text_color = "#ffffff"
            colspan = 1
        elif text in ['sin', 'cos', 'tan', '√', 'π', 'log', '!', '(', ')']:
            fg_color = self.function_color
            hover_color = self.function_hover
            text_color = "#4ecdc4"
            colspan = 1
        else:
            fg_color = self.button_bg
            hover_color = self.button_hover
            text_color = "#ffffff"
            colspan = 1
        
        btn = ctk.CTkButton(
            parent,
            text=text,
            font=("SF Pro Display", 22, "bold"),
            fg_color=fg_color,
            hover_color=hover_color,
            text_color=text_color,
            corner_radius=15,
            border_width=0,
            command=lambda t=text: self.on_button_click(t)
        )
        btn.grid(row=row, column=col, columnspan=colspan, padx=4, pady=4, sticky="nsew")
        
    def on_button_click(self, char):
        if char == 'C':
            self.current_expression = ""
            self.result_var.set("0")
            self.expression_var.set("")
        elif char == '⌫':
            self.current_expression = self.current_expression[:-1]
            self.expression_var.set(self.current_expression)
            if not self.current_expression:
                self.result_var.set("0")
        elif char == '=':
            self.calculate()
        else:
            # Handle special characters
            if char == '×':
                char = '*'
            elif char == '−':
                char = '-'
            elif char == '√':
                char = 'sqrt('
            elif char == 'π':
                char = 'pi'
            elif char == '!':
                char = '!'
            elif char == 'log':
                char = 'log10('
            elif char in ['sin', 'cos', 'tan']:
                char = char + '('
            
            self.current_expression += str(char)
            self.expression_var.set(self.current_expression)
    
    def calculate(self):
        try:
            # Replace display symbols with Python operators
            expression = self.current_expression
            expression = expression.replace('×', '*')
            expression = expression.replace('−', '-')
            expression = expression.replace('^', '**')
            expression = expression.replace('π', str(pi))
            
            # Handle factorial
            expression = re.sub(r'(\d+)!', r'factorial(\1)', expression)
            expression = re.sub(r'\(([^)]+)\)!', r'factorial(\1)', expression)
            
            # Convert trig functions to radians
            expression = re.sub(r'sin\(([^)]+)\)', r'sin(radians(\1))', expression)
            expression = re.sub(r'cos\(([^)]+)\)', r'cos(radians(\1))', expression)
            expression = re.sub(r'tan\(([^)]+)\)', r'tan(radians(\1))', expression)
            
            result = eval(expression)
            
            # Format result
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 8)
            
            self.result_var.set(str(result))
            self.current_expression = str(result)
            
        except Exception as e:
            self.result_var.set("Error")
            self.current_expression = ""

if __name__ == "__main__":
    app = ScientificCalculator()
    app.mainloop()