import tkinter as tk
from tkinter import messagebox
import pickle
import os

# Create main window
root = tk.Tk()
root.title("To-Do List Application")
root.geometry("400x500")
root.config(bg="#D6EAF8")

# Heading label
tk.Label(root, text="📝 To-Do List", font=("Helvetica", 20, "bold"), bg="#D6EAF8", fg="#1A5276").pack(pady=10)

# Frame for listbox and scrollbar
frame = tk.Frame(root)
frame.pack(pady=10)

# Scrollbar
scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Listbox
listbox = tk.Listbox(frame, width=40, height=15, font=("Arial", 12), yscrollcommand=scrollbar.set, selectmode=tk.SINGLE)
listbox.pack(side=tk.LEFT, fill=tk.BOTH)
scrollbar.config(command=listbox.yview)

# Entry field for tasks
task_entry = tk.Entry(root, width=35, font=("Arial", 12))
task_entry.pack(pady=10)

# Functions
def add_task():
    task = task_entry.get()
    if task != "":
        listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "Please select a task to delete!")

def mark_done():
    try:
        index = listbox.curselection()[0]
        task = listbox.get(index)
        if not task.startswith("✔ "):
            listbox.delete(index)
            listbox.insert(tk.END, "✔ " + task)
    except:
        messagebox.showwarning("Warning", "Please select a task to mark done!")

def save_tasks():
    tasks = listbox.get(0, listbox.size())
    with open("tasks.pkl", "wb") as f:
        pickle.dump(tasks, f)
    messagebox.showinfo("Saved", "Tasks saved successfully!")

def load_tasks():
    if os.path.exists("tasks.pkl"):
        with open("tasks.pkl", "rb") as f:
            tasks = pickle.load(f)
            for task in tasks:
                listbox.insert(tk.END, task)

# Buttons
tk.Button(root, text="Add Task", command=add_task, width=12, bg="#5DADE2", fg="white").pack(pady=5)
tk.Button(root, text="Mark as Done", command=mark_done, width=12, bg="#58D68D", fg="white").pack(pady=5)
tk.Button(root, text="Delete Task", command=delete_task, width=12, bg="#EC7063", fg="white").pack(pady=5)
tk.Button(root, text="Save Tasks", command=save_tasks, width=12, bg="#F4D03F", fg="black").pack(pady=5)

# Load saved tasks (if any)
load_tasks()

# Run the application
root.mainloop()
