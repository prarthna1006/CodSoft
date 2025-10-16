import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("350x500")
root.config(bg="#2C3E50")

# Entry box (display)
expression = ""

def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

def clear():
    global expression
    expression = ""
    equation.set("")

def equalpress():
    try:
        global expression
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

# StringVar for text display
equation = tk.StringVar()

# Display field
entry = tk.Entry(root, textvariable=equation, font=('Arial', 24), bd=10, insertwidth=2, width=15,
                 borderwidth=4, bg="#ECF0F1", justify='right')
entry.grid(row=0, column=0, columnspan=4, pady=20, padx=10)

# Button style
btn_color = "#34495E"
text_color = "white"
btn_font = ("Arial", 18, "bold")

# Button layout (like phone calculator)
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

# Add buttons to window
for (text, row, col) in buttons:
    if text == "=":
        tk.Button(root, text=text, padx=20, pady=20, bg="#27AE60", fg="white",
                  font=btn_font, command=equalpress).grid(row=row, column=col, padx=5, pady=5)
    else:
        tk.Button(root, text=text, padx=20, pady=20, bg=btn_color, fg=text_color,
                  font=btn_font, command=lambda t=text: press(t)).grid(row=row, column=col, padx=5, pady=5)

# Clear button
tk.Button(root, text="C", padx=20, pady=20, bg="#E74C3C", fg="white", font=btn_font,
          command=clear).grid(row=5, column=0, columnspan=4, sticky="we", padx=10, pady=10)

# Run the app
root.mainloop()
