import tkinter as tk
from tkinter import messagebox

def add_task():
    task = entry.get()
    if task != "":
        listbox.insert(tk.END, "✨ " + task)
        entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Oops 🥺", "Please enter a task!")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        save_tasks()
    except:
        messagebox.showwarning("Oops 🥺", "Select a task to delete!")

def clear_all():
    listbox.delete(0, tk.END)
    save_tasks()

def save_tasks():
    tasks = listbox.get(0, tk.END)
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for task in file:
                listbox.insert(tk.END, task.strip())
    except:
        pass

root = tk.Tk()
root.title("🌸 My Cute To-Do List 🌸")
root.geometry("320x450")
root.configure(bg="#ffe6f0")

title = tk.Label(root, text="🧸 My Tasks 🧸", font=("Arial", 16, "bold"), bg="#ffe6f0", fg="#ff4d88")
title.pack(pady=10)

entry = tk.Entry(root, width=25, font=("Arial", 12), bd=2)
entry.pack(pady=5)

add_btn = tk.Button(root, text="➕ Add Task", bg="#ff99cc", fg="white", command=add_task, width=15)
add_btn.pack(pady=5)

delete_btn = tk.Button(root, text="🗑 Delete Task", bg="#ff4d4d", fg="white", command=delete_task, width=15)
delete_btn.pack(pady=5)

clear_btn = tk.Button(root, text="🧹 Clear All", bg="#b366ff", fg="white", command=clear_all, width=15)
clear_btn.pack(pady=5)

listbox = tk.Listbox(root, width=30, height=12, font=("Arial", 11), bg="#fff0f5")
listbox.pack(pady=10)

load_tasks()

root.mainloop()