import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Student Management")
root.geometry("400x300")

tk.Label(root, text="Student Management System", font=("Arial", 14)).pack(pady=10)

def show():
    messagebox.showinfo("Info", "Hello!")

tk.Button(root, text="Click me", command=show).pack(pady=20)

root.mainloop()
