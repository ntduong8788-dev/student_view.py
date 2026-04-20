import tkinter as tk  

def open_student_view():

    window = tk.Toplevel()
    window.title("Student Management")
    window.geometry("400x400")

    tk.Label(window, text="Student Management", font=("Arial", 14)).pack(pady=10)

    tk.Label(window, text="Name").pack()
    name_entry = tk.Entry(window)
    name_entry.pack()

    tk.Label(window, text="Age").pack()
    age_entry = tk.Entry(window)
    age_entry.pack()

    tk.Button(window, text="Add Student").pack(pady=10)

    listbox = tk.Listbox(window)
    listbox.pack(fill=tk.BOTH, expand=True)


if __name__ == "__main__":
    root = tk.Tk()          
    root.withdraw()         
    open_student_view()    
    root.mainloop()         