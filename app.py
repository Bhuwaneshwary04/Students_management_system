import tkinter as tk
from tkinter import messagebox, ttk
import database


def login_window():
    login = tk.Tk()
    login.title("Login")

    tk.Label(login, text="Username:").grid(row=0, column=0, padx=10, pady=10)
    tk.Label(login, text="Password:").grid(row=1, column=0, padx=10, pady=10)

    username_entry = tk.Entry(login)
    password_entry = tk.Entry(login, show="*")

    username_entry.grid(row=0, column=1)
    password_entry.grid(row=1, column=1)

    def check():
        username = username_entry.get()
        password = password_entry.get()

        user = database.check_login(username, password)
        if user:
            messagebox.showinfo("Success", "Login Successful!")
            login.destroy()
            create_main_app()
        else:
            messagebox.showerror("Error", "Invalid Credentials")

    tk.Button(login, text="Login", command=check).grid(row=2, column=1, pady=10)

    login.mainloop()


def create_main_app():
    global root, name_entry, course_entry, contact_entry, city_entry, tree

    root = tk.Tk()
    root.title("Student Record Management")

    tk.Label(root, text="Name:").grid(row=0, column=0)
    tk.Label(root, text="Course:").grid(row=1, column=0)
    tk.Label(root, text="Contact:").grid(row=2, column=0)
    tk.Label(root, text="City:").grid(row=3, column=0)

    name_entry = tk.Entry(root)
    course_entry = tk.Entry(root)
    contact_entry = tk.Entry(root)
    city_entry = tk.Entry(root)

    name_entry.grid(row=0, column=1)
    course_entry.grid(row=1, column=1)
    contact_entry.grid(row=2, column=1)
    city_entry.grid(row=3, column=1)

    tk.Button(root, text="Add Student", command=add_student).grid(row=4, column=0, pady=5)
    tk.Button(root, text="Update Student", command=update_student).grid(row=4, column=1, pady=5)
    tk.Button(root, text="Delete Student", command=delete_student).grid(row=5, column=0, pady=5)
    tk.Button(root, text="Search", command=search_student).grid(row=5, column=1, pady=5)
    tk.Button(root, text="Export to Excel", command=export_excel).grid(row=6, column=1, pady=5)

    tree = ttk.Treeview(root, columns=("ID", "Name", "Course", "Contact", "City"), show="headings")
    tree.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

    for heading in ("ID", "Name", "Course", "Contact", "City"):
        tree.heading(heading, text=heading)

    load_students()

    root.mainloop()


def load_students():
    for row in tree.get_children():
        tree.delete(row)

    students = database.get_students()
    for s in students:
        tree.insert("", tk.END, values=s)


def add_student():
    name = name_entry.get()
    course = course_entry.get()
    contact = contact_entry.get()
    city = city_entry.get()

    if name == "" or course == "":
        messagebox.showerror("Error", "Name and course are required")
        return

    database.add_student(name, course, contact, city)
    load_students()
    messagebox.showinfo("Success", "Student added!")


def update_student():
    selected = tree.focus()
    if selected == "":
        messagebox.showerror("Error", "No student selected")
        return

    values = tree.item(selected, "values")
    student_id = values[0]

    database.update_student(student_id, name_entry.get(), course_entry.get(), contact_entry.get(), city_entry.get())
    load_students()
    messagebox.showinfo("Success", "Student updated!")


def delete_student():
    selected = tree.focus()
    if selected == "":
        messagebox.showerror("Error", "No student selected")
        return

    student_id = tree.item(selected, "values")[0]
    database.delete_student(student_id)
    load_students()
    messagebox.showinfo("Deleted", "Student removed")


def search_student():
    keyword = name_entry.get()

    for row in tree.get_children():
        tree.delete(row)

    students = database.search_student(keyword)
    for s in students:
        tree.insert("", tk.END, values=s)


def export_excel():
    if database.export_to_excel():
        messagebox.showinfo("Success", "Exported to students.xlsx")


# Start login first
login_window()
