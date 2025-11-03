import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class StudentInformationSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Information System")
        self.root.geometry("850x500")
        self.root.config(bg="#f8f9fa")

        # ====== Database Connection ======
        self.conn = sqlite3.connect("students.db")
        self.cursor = self.conn.cursor()
        self.create_table()

        # ====== Variables ======
        self.roll_no = tk.StringVar()
        self.name = tk.StringVar()
        self.gender = tk.StringVar()
        self.dob = tk.StringVar()
        self.email = tk.StringVar()
        self.contact = tk.StringVar()
        self.search_text = tk.StringVar()

        # ====== GUI Layout ======
        title = tk.Label(self.root, text="🎓 Student Information System", font=("Arial", 20, "bold"), bg="#0d6efd", fg="white", pady=10)
        title.pack(fill=tk.X)

        # --- Frame for Form ---
        form_frame = tk.Frame(self.root, bg="#ffffff", bd=2, relief=tk.GROOVE)
        form_frame.place(x=20, y=70, width=400, height=380)

        tk.Label(form_frame, text="Roll No:", font=("Arial", 12), bg="#ffffff").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        tk.Entry(form_frame, textvariable=self.roll_no, font=("Arial", 12)).grid(row=0, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="Name:", font=("Arial", 12), bg="#ffffff").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        tk.Entry(form_frame, textvariable=self.name, font=("Arial", 12)).grid(row=1, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="Gender:", font=("Arial", 12), bg="#ffffff").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        ttk.Combobox(form_frame, textvariable=self.gender, values=("Male", "Female", "Other"), state="readonly", font=("Arial", 12)).grid(row=2, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="DOB (YYYY-MM-DD):", font=("Arial", 12), bg="#ffffff").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        tk.Entry(form_frame, textvariable=self.dob, font=("Arial", 12)).grid(row=3, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="Email:", font=("Arial", 12), bg="#ffffff").grid(row=4, column=0, padx=10, pady=5, sticky="w")
        tk.Entry(form_frame, textvariable=self.email, font=("Arial", 12)).grid(row=4, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="Contact:", font=("Arial", 12), bg="#ffffff").grid(row=5, column=0, padx=10, pady=5, sticky="w")
        tk.Entry(form_frame, textvariable=self.contact, font=("Arial", 12)).grid(row=5, column=1, padx=10, pady=5)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="#ffffff")
        btn_frame.grid(row=6, column=0, columnspan=2, pady=20)
        tk.Button(btn_frame, text="Add", width=8, bg="#198754", fg="white", font=("Arial", 12), command=self.add_student).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Update", width=8, bg="#0d6efd", fg="white", font=("Arial", 12), command=self.update_student).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Delete", width=8, bg="#dc3545", fg="white", font=("Arial", 12), command=self.delete_student).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Clear", width=8, bg="#6c757d", fg="white", font=("Arial", 12), command=self.clear_fields).grid(row=0, column=3, padx=5)

        # --- Frame for Table & Search ---
        table_frame = tk.Frame(self.root, bg="#ffffff", bd=2, relief=tk.GROOVE)
        table_frame.place(x=440, y=70, width=380, height=380)

        search_frame = tk.Frame(table_frame, bg="#ffffff")
        search_frame.pack(fill=tk.X, pady=5)

        tk.Entry(search_frame, textvariable=self.search_text, font=("Arial", 12), width=20).pack(side=tk.LEFT, padx=10)
        tk.Button(search_frame, text="Search", bg="#0d6efd", fg="white", font=("Arial", 12), command=self.search_student).pack(side=tk.LEFT)
        tk.Button(search_frame, text="Show All", bg="#198754", fg="white", font=("Arial", 12), command=self.fetch_students).pack(side=tk.LEFT, padx=5)

        # Table
        self.student_table = ttk.Treeview(table_frame, columns=("roll", "name", "gender", "dob", "email", "contact"), show="headings")
        for col in self.student_table["columns"]:
            self.student_table.heading(col, text=col.capitalize())
            self.student_table.column(col, width=100)

        self.student_table.pack(fill=tk.BOTH, expand=1)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_students()

    # ===== Database Setup =====
    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll_no TEXT PRIMARY KEY,
            name TEXT,
            gender TEXT,
            dob TEXT,
            email TEXT,
            contact TEXT
        )
        """)
        self.conn.commit()

    # ===== CRUD Operations =====
    def add_student(self):
        if self.roll_no.get() == "" or self.name.get() == "":
            messagebox.showerror("Error", "Roll number and name are required!")
            return

        try:
            self.cursor.execute("INSERT INTO students VALUES (?, ?, ?, ?, ?, ?)", (
                self.roll_no.get(),
                self.name.get(),
                self.gender.get(),
                self.dob.get(),
                self.email.get(),
                self.contact.get()
            ))
            self.conn.commit()
            messagebox.showinfo("Success", "Student added successfully!")
            self.fetch_students()
            self.clear_fields()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Roll number already exists!")

    def fetch_students(self):
        self.student_table.delete(*self.student_table.get_children())
        self.cursor.execute("SELECT * FROM students")
        for row in self.cursor.fetchall():
            self.student_table.insert("", tk.END, values=row)

    def clear_fields(self):
        self.roll_no.set("")
        self.name.set("")
        self.gender.set("")
        self.dob.set("")
        self.email.set("")
        self.contact.set("")

    def get_cursor(self, event):
        selected_row = self.student_table.focus()
        data = self.student_table.item(selected_row, "values")
        if data:
            self.roll_no.set(data[0])
            self.name.set(data[1])
            self.gender.set(data[2])
            self.dob.set(data[3])
            self.email.set(data[4])
            self.contact.set(data[5])

    def update_student(self):
        if self.roll_no.get() == "":
            messagebox.showerror("Error", "Please select a student to update.")
            return

        self.cursor.execute("""
            UPDATE students SET
            name=?, gender=?, dob=?, email=?, contact=?
            WHERE roll_no=?
        """, (
            self.name.get(),
            self.gender.get(),
            self.dob.get(),
            self.email.get(),
            self.contact.get(),
            self.roll_no.get()
        ))
        self.conn.commit()
        messagebox.showinfo("Updated", "Student record updated successfully!")
        self.fetch_students()
        self.clear_fields()

    def delete_student(self):
        if self.roll_no.get() == "":
            messagebox.showerror("Error", "Please select a student to delete.")
            return

        self.cursor.execute("DELETE FROM students WHERE roll_no=?", (self.roll_no.get(),))
        self.conn.commit()
        messagebox.showinfo("Deleted", "Student deleted successfully!")
        self.fetch_students()
        self.clear_fields()

    def search_student(self):
        query = self.search_text.get()
        if query == "":
            messagebox.showwarning("Warning", "Please enter roll number or name to search.")
            return

        self.student_table.delete(*self.student_table.get_children())
        self.cursor.execute("SELECT * FROM students WHERE roll_no LIKE ? OR name LIKE ?", (f"%{query}%", f"%{query}%"))
        for row in self.cursor.fetchall():
            self.student_table.insert("", tk.END, values=row)

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentInformationSystem(root)
    root.mainloop()
def init_db():
    conn = sqlite3.connect("students_data.db")
    cursor = conn.cursor()
    
    # Students table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll TEXT UNIQUE NOT NULL,
            course TEXT,
            gender TEXT,
            contact TEXT,
            email TEXT
        )
    """)
    
   
