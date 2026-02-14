#======================#
#  Tkinter Calculator  #
#======================#
#     Chris Shaffer    #
# Data Scientist, MSDS #
#======================#

# Import Packages 

import tkinter as tk
import math


class ScientificCalculator:
    def __init__(self, root):
        self.root = root # self.root is the main Tkinter window object
        self.root.title("Chris's Quantitative Device") # Title method via self.root
        self.root.geometry("500x500")
        #self.root.resizable(False, False) # prevents both horizontal and vertical resizing

        self.equation = tk.StringVar() # stores mathematical equation as a string
        self.equation.set("0") # sets the equation at zero 

        self.create_widgets()

        self.root.bind("<Key>", self.key_input) # initiates keyboard controls

    def apply_theme(self, theme):
        if theme == "light":
            self.bg = "white"
            self.fg = "black"
            self.display_bg = "cyan"
        else: #dark theme
            self.bg = "#2b2b2b"
            self.fg = "white"
            self.display_bg = "#444444"

        # Apply to all widgets
        def update_widget(widget):
            try:
                widget.configure(bg=self.bg, fg=self.fg)
            except:
                pass
            for child in widget.winfo_children():
                update_widget(child)

        update_widget(self.root)
    def key_input(self, event): # key methods added
        char = event.char
        # Numbers and basic operators added
        if char in "0123456789.+-*/%^":
            self.button_click(char)
            
        # Enter key to evaluate
        elif event.keysym == "Return":
            self.evaluate_expression()

        # Backspace key to delete last character
        elif event.keysym == "BackSpace":
            current = self.equation.get()
            if len(current) > 1:
                self.equation.set(current[:-1])
            else:
                self.equation.set("0")

        # Escape clears display
        elif event.keysym == "Escape":
            self.clear_display()

    def create_widgets(self): # creates display widget frame
        # Top Bar Themes
        top_bar = tk.Frame(self.root, bg="#dddddd", height=40)
        top_bar.pack(fill=tk.X)

        light_btn = tk.Button(top_bar, text="Light", command=lambda: self.apply_theme("light"))
        dark_btn = tk.Button(top_bar, text="Dark", command=lambda: self.apply_theme("dark"))

        light_btn.pack(side=tk.LEFT, padx=5, pady=5)
        dark_btn.pack(side=tk.LEFT, padx=5, pady=5)

        # Display Frame
        display_frame = tk.Frame(self.root, bd=2, relief=tk.RAISED, bg="light grey")
        # bd represents the size of the border
        # bg represents the normal background color displayed 
        # relief is the type of border of the frame
        display_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        display_frame.configure(height=80)
        display_frame.pack_propagate(False)

        display = tk.Entry(display_frame, textvariable=self.equation, font=('arial', 28, 'bold'), justify='right', bd=5, bg="orange", cursor="crosshair") 
        display.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button Frame
        button_frame = tk.Frame(self.root, bg="grey")
        button_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)

        # Button Layout definition (rows of buttons)
        buttons = [
            # Scientific Operations
            ('sin', 'cos', 'tan', 'C'), # row 1
            ('sqrt', '^', 'log', '/'), # row 2
            # Numbers and basic operations
            ('1', '2', '3', '*'),
            ('4', '5', '6', '-'),
            ('7', '8', '9', '+'),
            ('0', '.', '=', '%'),
            ('pi', 'e', '(', ')')
        ]

        # Buttons created in grid loop frame
        for r, row in enumerate(buttons):
            for c, button_text in enumerate(row):
                if button_text == '=':
                    cmd = self.evaluate_expression
                    bg = "orange"
                elif button_text == 'C':
                    cmd = self.clear_display
                    bg = "blue"
                elif button_text in ('sin', 'cos', 'tan', 'sqrt', 'log', '^', '%'):
                    cmd = lambda t=button_text: self.scientific_operation(t)
                    bg = "light green"
                else:
                    cmd = lambda t=button_text: self.button_click(t)
                    bg = "white"

                btn = tk.Button(button_frame, text=button_text, font=('arial', 16, 'bold'), command=cmd, bg=bg)
                btn.grid(row=r, column=c, sticky="nsew", padx=3, pady=3)

        # Makes grid expand evenly
        for i in range(len(buttons)):
            button_frame.rowconfigure(i, weight=1)

        for j in range(len(buttons[0])):
            button_frame.columnconfigure(j, weight=1)
                    
    # defines button clicks including pi and exponentials
    def button_click(self, char):
        if char == "pi":
            char = str(math.pi)
        elif char == "e":
            char = str(math.e)
            
        current = self.equation.get()
        if current == "0" and char not in (".", "(", ")"):
              self.equation.set(char)
        else:
             self.equation.set(current + str(char))

    def clear_display(self):
        self.equation.set("0")

    def evaluate_expression(self):
        try:
            expression = self.equation.get()
             # Replace '^' with '**' for Python's power operator
            expression = expression.replace('^', '**')
            result = str(eval(expression))
            self.equation.set(result)
        except Exception as e:
            self.equation.set("Error")

    def scientific_operation(self, operation):
         try:
             current_value = float(self.equation.get())
             if operation == 'sin': # sine trigonometric function 
                 result = math.sin(math.radians(current_value)) # assumes degrees for input
             elif operation == 'cos': # cosine trigonometric function 
                 result = math.cos(math.radians(current_value))
             elif operation == 'tan': # tangent trigonometric function  
                 result = math.tan(math.radians(current_value))
             elif operation == 'sqrt': # square root function 
                 if current_value < 0:
                     raise ValueError("Cannot calculate square root of a negative value")
                 result = math.sqrt(current_value)
             elif operation == 'log': # log 10 function
                 if current_value <= 0:
                     raise ValueError("Cannot calculate logarithm of a non-positive number")
                 result = math.log10(current_value) # Base 10 log
             elif operation == '%': # floored division
                 result = current_value / 100
             elif operation == '^': # power function 
                        # This operation needs two operands, the evaluate handles it if entered as an expression
                        # This button click logic assumes we are taking the power of the "current" displayed value
                        # For simplicity, the evaluate_expression function is better for complex power expressions (e.g., 2^3)
                        # We can leave this handler as a simple percentage for instant calculation
                 pass
             else:
                 result = current_value
                         
             if operation != '^': #Only update if an instant calculation happened
                 self.equation.set(str(result))
         
         except ValueError as e:
             self.equation.set(str(e))
         except Exception:
             self.equation.set("Error")

                # Main part of the program
if __name__== '__main__':
    root = tk.Tk()
    calculator = ScientificCalculator(root)
    root.mainloop()
        


# ## Understanding the coding above
# 
# - padx / pady : adds horizontal and vertical external padding (space outside the widget border).
# 
# - fill : Specifies the widget should expand to fill extra space in the X or Y direction or both.
# 
# - expand : if set to True, the widget will expand to fill any unused space in the parent container.
# 
# - side : specifies which side of the parent the widget should be placed on.
# 
# - justify : determines how multiple lines of text are aligned horizontally within the widget.
