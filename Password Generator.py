import tkinter as tk
from tkinter import messagebox
import random
import string

# Function to generate password
def generate_password():
    length = length_var.get()

    if length < 4:
        messagebox.showwarning("Warning", "Password length must be at least 4 characters!")
        return

    characters = ""
    if uppercase_var.get():
        characters += string.ascii_uppercase
    if lowercase_var.get():
        characters += string.ascii_lowercase
    if digits_var.get():
        characters += string.digits
    if symbols_var.get():
        characters += string.punctuation

    if characters == "":
        messagebox.showwarning("Warning", "Please select at least one character type!")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# Function to copy password
def copy_password():
    password = password_entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "No password to copy!")

# GUI Setup
root = tk.Tk()
root.title("🔐 Advanced Password Generator")
root.geometry("420x500")
root.config(bg="#1E272E")

# Title
tk.Label(root, text="Advanced Password Generator", font=("Helvetica", 18, "bold"), bg="#1E272E", fg="#00CEC9").pack(pady=15)

# Frame
frame = tk.Frame(root, bg="#1E272E")
frame.pack(pady=10)

# Password Display
password_entry = tk.Entry(frame, width=30, font=("Arial", 16), bd=4, relief="solid", justify="center")
password_entry.grid(row=0, column=0, padx=10, pady=10, columnspan=2)

# Options
length_var = tk.IntVar(value=12)
uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Label(frame, text="Password Length:", font=("Arial", 12), bg="#1E272E", fg="white").grid(row=1, column=0, pady=10)
length_spin = tk.Spinbox(frame, from_=4, to=50, textvariable=length_var, width=5, font=("Arial", 12))
length_spin.grid(row=1, column=1, pady=10)

# Checkboxes
tk.Checkbutton(frame, text="Include Uppercase (A-Z)", variable=uppercase_var, bg="#1E272E", fg="white", font=("Arial", 11), selectcolor="#485460").grid(sticky="w", row=2, column=0, columnspan=2)
tk.Checkbutton(frame, text="Include Lowercase (a-z)", variable=lowercase_var, bg="#1E272E", fg="white", font=("Arial", 11), selectcolor="#485460").grid(sticky="w", row=3, column=0, columnspan=2)
tk.Checkbutton(frame, text="Include Numbers (0-9)", variable=digits_var, bg="#1E272E", fg="white", font=("Arial", 11), selectcolor="#485460").grid(sticky="w", row=4, column=0, columnspan=2)
tk.Checkbutton(frame, text="Include Symbols (!@#$...)", variable=symbols_var, bg="#1E272E", fg="white", font=("Arial", 11), selectcolor="#485460").grid(sticky="w", row=5, column=0, columnspan=2)

# Buttons
tk.Button(root, text="Generate Password", command=generate_password, bg="#00CEC9", fg="white", font=("Arial", 13, "bold"), width=18, pady=8).pack(pady=15)
tk.Button(root, text="Copy to Clipboard", command=copy_password, bg="#0984E3", fg="white", font=("Arial", 13, "bold"), width=18, pady=8).pack()

# Footer
tk.Label(root, text="Created by Prerna 💻", font=("Arial", 10), bg="#1E272E", fg="#8395A7").pack(side="bottom", pady=10)

root.mainloop()
