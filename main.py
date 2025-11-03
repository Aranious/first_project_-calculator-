import tkinter as tk  # Import tkinter for GUI development

# =========================
# BUTTON LAYOUT CONFIGURATION
# =========================

# Define button layout as rows (each sublist = one row of buttons)
button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

# Define sets of button types for styling and behavior
right_symbols = ["÷", "×", "-", "+", "="]  # Operators (right column)
top_symbols = ["AC", "+/-", "%"]           # Functional keys (top row)

# Determine grid size
row_count = len(button_values)
column_count = len(button_values[0])

# =========================
# COLOR PALETTE
# =========================
Light_gray = "#D4D4D2"
Eerie_black = "#1C1C1C"
Dark_liver = "#505050"
Vivid_Gamboge = "#FF9500"
white = "white"

# =========================
# MAIN WINDOW SETUP
# =========================

window = tk.Tk()
window.title("Calculator")          # Window title
window.resizable(False, False)      # Prevent resizing

# Create main frame container
frame = tk.Frame(window)

# Display label for showing current number / result
label = tk.Label(
    frame, 
    text="0", 
    font=("Arial", 30), 
    background=Eerie_black, 
    foreground=Light_gray,
    anchor="e",             # Align text to the right
    width=column_count + 4, # Slightly wider for space
    padx=10,                # Horizontal padding
    pady=5                  # Vertical padding
)


label.grid(row=0, column=0, columnspan=column_count, sticky="we")  # Spans all columns
frame.pack()

# =========================
# CREATE CALCULATOR BUTTONS
# =========================

# Iterate through rows and columns to create buttons dynamically
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        
        # Create button and link to handler
        button = tk.Button(
            frame, 
            text=value, 
            font=("Arial", 30),
            width=column_count - 1, 
            height=1,
            command=lambda value=value: button_clicked(value)  # Pass value to click handler
        )
        button.grid(row=row + 1, column=column)

        # Apply color themes based on button type
        if value in top_symbols:
            button.config(foreground=Eerie_black, background=Light_gray)
        elif value in right_symbols:
            button.config(foreground=white, background=Vivid_Gamboge)
        else:
            button.config(foreground=white, background=Dark_liver)

# =========================
# CALCULATOR LOGIC VARIABLES
# =========================

A = 0          # First operand
operator = None
B = None        # Second operand

# =========================
# HELPER FUNCTIONS
# =========================

def clear_all():
    """Resets stored operands and operator."""
    global A, B, operator
    A = 0
    B = None
    operator = None

def remove_0_decimal(num):
    """Converts float to int if there's no fractional part."""
    if num % 1 == 0:
        num = int(num)
    return str(num)

# =========================
# MAIN EVENT HANDLER
# =========================

def button_clicked(value):
    """Handles all button press events."""
    global right_symbols, top_symbols, A, B, operator

    # ---------- Handle Operator Buttons ----------
    if value in right_symbols:
        if value == "=":  # Perform calculation
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                # Perform the chosen operation
                if operator == "+":
                    label["text"] = remove_0_decimal(numA + numB)
                elif operator == "-":
                    label["text"] = remove_0_decimal(numA - numB)
                elif operator == "×":
                    label["text"] = remove_0_decimal(numA * numB)
                elif operator == "÷":
                    label["text"] = remove_0_decimal(numA / numB)

                clear_all()  # Reset after calculation

        elif value in "÷-×+":  # Store operator and prepare for second operand
            if operator is None:
                A = label["text"]   # Save first number
                label["text"] = "0" # Clear display for second number
                B = "0"
            operator = value

    # ---------- Handle Functional Buttons ----------
    elif value in top_symbols:
        if value == "AC":
            label["text"] = "0"
            clear_all()
        elif value == "+/-":  # Toggle sign
            result = float(label["text"]) * -1
            label["text"] = remove_0_decimal(result)
        elif value == "%":    # Percentage conversion
            result = float(label["text"]) / 100
            label["text"] = remove_0_decimal(result)

    # ---------- Handle Number & Decimal Buttons ----------
    else:
        if value == ".":  # Prevent multiple decimals
            if "." not in label["text"]:
                label["text"] += "."

        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value   # Replace leading zero
            else:
                label["text"] += value  # Append number
        
        elif value == "√":
            result = float(label["text"]) ** 0.5
            label["text"] = remove_0_decimal(result)

        

# =========================
# CENTER WINDOW ON SCREEN
# =========================
window.update()  # Update geometry data before calculating size

window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

# Calculate centered position
window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

# =========================
# RUN APPLICATION
# =========================
window.mainloop()
