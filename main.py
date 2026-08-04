import tkinter as tk
from tkinter import ttk, messagebox
from database import Database

class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1100x600")
        self.root.config(bg="#f0f2f5")

        self.db = Database()

        # Variables
        self.roll_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.gender_var = tk.StringVar()
        self.contact_var = tk.StringVar()
        self.course_var = tk.StringVar()
        self.search_by_var = tk.StringVar(value="Name")
        self.search_query_var = tk.StringVar()

        self._build_ui()
        self.fetch_data()

    def _build_ui(self):
        # Title Header
        title = tk.Label(
            self.root, text="Student Management System",
            font=("Helvetica", 20, "bold"), bg="#1e293b", fg="white", pady=10
        )
        title.pack(fill=tk.X)

        # Left Form Frame
        form_frame = tk.LabelFrame(
            self.root, text="Manage Student Data",
            font=("Helvetica", 12, "bold"), bg="white", bd=2, relief=tk.GROOVE, padx=15, pady=15
        )
        form_frame.place(x=20, y=70, width=380, height=500)

        fields = [
            ("Roll No.", self.roll_var),
            ("Name", self.name_var),
            ("Email", self.email_var),
            ("Contact", self.contact_var),
            ("Course", self.course_var),
        ]

        for i, (label_text, var) in enumerate(fields):
            lbl = tk.Label(form_frame, text=label_text, font=("Helvetica", 10), bg="white")
            lbl.grid(row=i, column=0, sticky="w", pady=8)
            entry = tk.Entry(form_frame, textvariable=var, font=("Helvetica", 10), bd=1, relief=tk.SOLID)
            entry.grid(row=i, column=1, sticky="ew", pady=8, padx=5)

        # Gender Dropdown
        lbl_gender = tk.Label(form_frame, text="Gender", font=("Helvetica", 10), bg="white")
        lbl_gender.grid(row=5, column=0, sticky="w", pady=8)
        gender_combo = ttk.Combobox(form_frame, textvariable=self.gender_var, state="readonly", values=("Male", "Female", "Other"))
        gender_combo.grid(row=5, column=1, sticky="ew", pady=8, padx=5)

        form_frame.columnconfigure(1, weight=1)

        # Buttons Frame
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.grid(row=6, column=0, columnspan=2, pady=20)

        btn_style = {"font": ("Helvetica", 9, "bold"), "width": 8, "bd": 0, "cursor": "hand2"}
        
        tk.Button(btn_frame, text="Add", command=self.add_student, bg="#22c55e", fg="white", **btn_style).grid(row=0, column=0, padx=4)
        tk.Button(btn_frame, text="Update", command=self.update_student, bg="#3b82f6", fg="white", **btn_style).grid(row=0, column=1, padx=4)
        tk.Button(btn_frame, text="Delete", command=self.delete_student, bg="#ef4444", fg="white", **btn_style).grid(row=0, column=2, padx=4)
        tk.Button(btn_frame, text="Clear", command=self.clear_fields, bg="#6b7280", fg="white", **btn_style).grid(row=0, column=3, padx=4)

        # Right Table Frame
        details_frame = tk.Frame(self.root, bg="white", bd=2, relief=tk.GROOVE)
        details_frame.place(x=420, y=70, width=650, height=500)

        # Search Bar
        search_frame = tk.Frame(details_frame, bg="white")
        search_frame.pack(fill=tk.X, padx=10, pady=10)

        tk.Label(search_frame, text="Search By:", font=("Helvetica", 10, "bold"), bg="white").pack(side=tk.LEFT, padx=5)
        search_combo = ttk.Combobox(search_frame, textvariable=self.search_by_var, values=("Name", "Roll No"), state="readonly", width=10)
        search_combo.pack(side=tk.LEFT, padx=5)

        tk.Entry(search_frame, textvariable=self.search_query_var, font=("Helvetica", 10), bd=1, relief=tk.SOLID).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        tk.Button(search_frame, text="Search", command=self.search_student, bg="#1e293b", fg="white", font=("Helvetica", 9, "bold"), bd=0, padx=10).pack(side=tk.LEFT, padx=2)
        tk.Button(search_frame, text="Reset", command=self.fetch_data, bg="#6b7280", fg="white", font=("Helvetica", 9, "bold"), bd=0, padx=10).pack(side=tk.LEFT, padx=2)

        # Table Display
        table_frame = tk.Frame(details_frame)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        scroll_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)

        self.student_table = ttk.Treeview(
            table_frame,
            columns=("roll", "name", "email", "gender", "contact", "course"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("roll", text="Roll No.")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("contact", text="Contact")
        self.student_table.heading("course", text="Course")

        self.student_table["show"] = "headings"
        self.student_table.column("roll", width=70)
        self.student_table.column("name", width=120)
        self.student_table.column("email", width=140)
        self.student_table.column("gender", width=70)
        self.student_table.column("contact", width=90)
        self.student_table.column("course", width=90)

        self.student_table.pack(fill=tk.BOTH, expand=True)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

    # Logic Methods
    def add_student(self):
        if self.roll_var.get() == "" or self.name_var.get() == "":
            messagebox.showerror("Error", "Roll No. and Name are required fields!")
            return
        
        try:
            int(self.roll_var.get())
        except ValueError:
            messagebox.showerror("Error", "Roll No. must be a valid integer!")
            return

        try:
            self.db.add_student(
                int(self.roll_var.get()),
                self.name_var.get(),
                self.email_var.get(),
                self.gender_var.get(),
                self.contact_var.get(),
                self.course_var.get()
            )
            self.fetch_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Student record added successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Could not add record (Roll No may exist): {e}")

    def fetch_data(self):
        rows = self.db.fetch_all()
        self._display_rows(rows)

    def _display_rows(self, rows):
        self.student_table.delete(*self.student_table.get_children())
        for row in rows:
            self.student_table.insert("", tk.END, values=row)

    def get_cursor(self, event):
        cursor_row = self.student_table.focus()
        content = self.student_table.item(cursor_row)
        row = content["values"]

        if row:
            self.roll_var.set(row[0])
            self.name_var.set(row[1])
            self.email_var.set(row[2])
            self.gender_var.set(row[3])
            self.contact_var.set(row[4])
            self.course_var.set(row[5])

    def update_student(self):
        if self.roll_var.get() == "":
            messagebox.showerror("Error", "Select or enter a valid Roll No to update!")
            return

        self.db.update_student(
            int(self.roll_var.get()),
            self.name_var.get(),
            self.email_var.get(),
            self.gender_var.get(),
            self.contact_var.get(),
            self.course_var.get()
        )
        self.fetch_data()
        self.clear_fields()
        messagebox.showinfo("Success", "Record updated successfully!")

    def delete_student(self):
        if self.roll_var.get() == "":
            messagebox.showerror("Error", "Select a student row to delete!")
            return

        confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this record?")
        if confirm:
            self.db.delete_student(int(self.roll_var.get()))
            self.fetch_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Record deleted successfully!")

    def clear_fields(self):
        self.roll_var.set("")
        self.name_var.set("")
        self.email_var.set("")
        self.gender_var.set("")
        self.contact_var.set("")
        self.course_var.set("")
        self.search_query_var.set("")

    def search_student(self):
        query = self.search_query_var.get().strip()
        if not query:
            messagebox.showwarning("Warning", "Enter a search keyword.")
            return

        rows = self.db.search_student(self.search_by_var.get(), query)
        if len(rows) != 0:
            self._display_rows(rows)
        else:
            self.student_table.delete(*self.student_table.get_children())
            messagebox.showinfo("Info", "No matching records found.")

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementSystem(root)
    root.mainloop()
