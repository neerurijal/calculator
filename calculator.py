import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("My Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Store the current mathematical expression
        self.expression = ""
        
        # Create the display string variable
        self.display_text = tk.StringVar()
        self.display_text.set("0")
        
        self.create_ui()

    def create_ui(self):
        # 1. Digital Display Screen Area
        display_frame = tk.Frame(self.root, bd=0, highlightbackground="#ccc", highlightthickness=1)
        display_frame.pack(expand=True, fill="both")
        
        display_label = tk.Label(
            display_frame, 
            textvariable=self.display_text, 
            anchor="e", 
            font=("Arial", 28, "bold"), 
            bg="#f4f4f4", 
            fg="#333",
            padx=15
        )
        display_label.pack(expand=True, fill="both")

        # 2. Button Grid Layout Configuration
        buttons_frame = tk.Frame(self.root)
        buttons_frame.pack(expand=True, fill="both")
        
        # Define button labels and grid layout position (row, column)
        button_layout = [
            ('C', 0, 0), ('⌫', 0, 1), ('/', 0, 2), ('*', 0, 3),
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('-', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('+', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('=', 3, 3),
            ('0', 4, 0), ('.', 4, 1)
        ]

        # Configure grid row/column behavior to fill up space evenly
        for i in range(5):
            buttons_frame.rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.columnconfigure(i, weight=1)

        # Generate buttons programmatically
        for (text, row, col) in button_layout:
            # Special colspan for the equals button or layout alignment
            colspan = 1
            rowspan = 1
            if text == '=':
                rowspan = 2  # Make equals button span down vertically
            
            action = lambda x=text: self.on_button_click(x)
            
            btn = tk.Button(
                buttons_frame, 
                text=text, 
                font=("Arial", 16), 
                bd=1, 
                relief="groove",
                command=action
            )
            btn.grid(row=row, column=col, rowspan=rowspan, columnspan=colspan, sticky="nsew")

    def on_button_click(self, char):
        if char == 'C':
            # Clear everything
            self.expression = ""
            self.display_text.set("0")
            
        elif char == '⌫':
            # Backspace: remove last character
            self.expression = self.expression[:-1]
            self.display_text.set(self.expression if self.expression else "0")
            
        elif char == '=':
            # Evaluate the string expression securely
            try:
                # Basic protection checking for division by zero before evaluating
                if "/0" in self.expression:
                    self.display_text.set("Error: Div by 0")
                    self.expression = ""
                    return
                
                # Calculate evaluation result
                result = str(eval(self.expression))
                
                # Clean up float decimals if they are whole numbers (e.g., 5.0 -> 5)
                if result.endswith('.0'):
                    result = result[:-2]
                    
                self.display_text.set(result)
                self.expression = result  # Allow continuing operations on the result
            except Exception:
                self.display_text.set("Error")
                self.expression = ""
                
        else:
            # Prevent multiple leading zeroes
            if self.expression == "0" and char in "0123456789":
                self.expression = char
            else:
                self.expression += str(char)
                
            self.display_text.set(self.expression)

# --- Main Application Loop Entry Point ---
if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()