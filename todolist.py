import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("400x500")

# Task list
tasks = []

# Functions
def add_task():
    task = task_entry.get()
    if task != "":
        tasks.append(task)
        update_listbox()
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def remove_task():
    try:
        selected_index = task_listbox.curselection()[0]
        task = tasks.pop(selected_index)
        update_listbox()
        messagebox.showinfo("Removed", f"Removed: {task}")
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to remove.")

def update_listbox():
    task_listbox.delete(0, tk.END)  # clear listbox
    for task in tasks:
        task_listbox.insert(tk.END, task)

# Widgets
title_label = tk.Label(root, text="My To-Do List", font=("Arial", 16))
title_label.pack(pady=10)

task_entry = tk.Entry(root, width=30, font=("Arial", 12))
task_entry.pack(pady=10)

add_button = tk.Button(root, text="Add Task", command=add_task, width=15)
add_button.pack(pady=5)

remove_button = tk.Button(root, text="Remove Task", command=remove_task, width=15)
remove_button.pack(pady=5)

task_listbox = tk.Listbox(root, width=40, height=15, font=("Arial", 12))
task_listbox.pack(pady=10)

# Run app
root.mainloop()
