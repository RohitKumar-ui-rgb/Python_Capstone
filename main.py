"""
Student Management System - Desktop GUI (Tkinter)

Provides a beginner-friendly graphical user interface built on top of the
functions in student_management.py. All student records are stored in
students.json and saved automatically on every add or delete.
"""

import tkinter as tk
from tkinter import ttk, messagebox

import student_management as sm


# Color palette (light grey/white background with blue buttons and highlights)
BG_MAIN = "#F3F6FA"
BG_CARD = "#FFFFFF"
PRIMARY_BLUE = "#2563EB"
DARK_BLUE = "#1D4ED8"
ACTIVE_NAV_BLUE = "#1E3A8A"
LIGHT_BLUE = "#EFF6FF"
BORDER_COLOR = "#CBD5E1"
TEXT_DARK = "#1E293B"
TEXT_MUTED = "#64748B"


def format_number(value):
    """Display whole numbers without '.0' and decimals rounded to 2 places."""
    if value == int(value):
        return str(int(value))
    return f"{value:.2f}"


class StudentManagementApp:
    """Main Tkinter application window for the Student Management System."""

    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("940x620")
        self.root.minsize(850, 560)
        self.root.configure(bg=BG_MAIN)

        # Load existing student records from students.json when the app starts
        self.students = sm.load_students()

        # Track navigation buttons to highlight the active screen
        self.nav_buttons = {}

        self.configure_styles()
        self.build_layout()
        self.show_dashboard()

    def configure_styles(self):
        """Configure ttk widget styles for a clean table appearance."""
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Student.Treeview",
            background=BG_CARD,
            foreground=TEXT_DARK,
            fieldbackground=BG_CARD,
            rowheight=30,
            font=("Segoe UI", 10),
            borderwidth=0
        )
        style.configure(
            "Student.Treeview.Heading",
            background=PRIMARY_BLUE,
            foreground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padding=(8, 6)
        )
        style.map(
            "Student.Treeview",
            background=[("selected", "#DBEAFE")],
            foreground=[("selected", TEXT_DARK)]
        )
        style.map(
            "Student.Treeview.Heading",
            background=[("active", DARK_BLUE)]
        )

    def build_layout(self):
        """Create the top title bar, left navigation dashboard, and right content area."""
        # Top Header Bar
        header_frame = tk.Frame(self.root, bg=PRIMARY_BLUE, height=68)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        title_label = tk.Label(
            header_frame,
            text="STUDENT MANAGEMENT SYSTEM",
            bg=PRIMARY_BLUE,
            fg="white",
            font=("Segoe UI", 18, "bold")
        )
        title_label.pack(side="left", padx=24, pady=16)

        # Main Container (Sidebar + Content)
        body_frame = tk.Frame(self.root, bg=BG_MAIN)
        body_frame.pack(fill="both", expand=True)

        # Left Navigation Menu
        sidebar = tk.Frame(
            body_frame,
            bg=BG_CARD,
            width=240,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1
        )
        sidebar.pack(side="left", fill="y", padx=(16, 8), pady=16)
        sidebar.pack_propagate(False)

        menu_heading = tk.Label(
            sidebar,
            text="Dashboard Menu",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 12, "bold")
        )
        menu_heading.pack(anchor="w", padx=18, pady=(18, 12))

        menu_items = [
            ("add", "1. Add Student", self.show_add_student),
            ("view", "2. View All Students", self.show_view_students),
            ("search", "3. Search Student", self.show_search_student),
            ("delete", "4. Delete Student", self.show_delete_student),
            ("summary", "5. Class Performance Summary", self.show_class_summary),
            ("exit", "6. Exit", self.exit_application),
        ]

        for key, label, command in menu_items:
            btn = tk.Button(
                sidebar,
                text=label,
                command=command,
                bg=PRIMARY_BLUE,
                fg="white",
                activebackground=DARK_BLUE,
                activeforeground="white",
                font=("Segoe UI", 10, "bold"),
                relief="flat",
                cursor="hand2",
                anchor="w",
                padx=14,
                pady=10
            )
            btn.pack(fill="x", padx=16, pady=6)
            self.nav_buttons[key] = btn

        # Right Content Area
        self.content_frame = tk.Frame(body_frame, bg=BG_MAIN)
        self.content_frame.pack(side="left", fill="both", expand=True, padx=(8, 16), pady=16)

    def set_active_nav(self, active_key):
        """Highlight the currently selected menu button."""
        for key, btn in self.nav_buttons.items():
            if key == active_key:
                btn.configure(bg=ACTIVE_NAV_BLUE)
            else:
                btn.configure(bg=PRIMARY_BLUE)

    def clear_content(self):
        """Remove all widgets from the right content frame before drawing a new screen."""
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def create_card(self, parent):
        """Create a white bordered card container."""
        card = tk.Frame(
            parent,
            bg=BG_CARD,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1,
            padx=24,
            pady=20
        )
        card.pack(fill="both", expand=True)
        return card

    def make_blue_button(self, parent, text, command, width=None):
        """Create a consistently styled blue action button."""
        kwargs = {
            "text": text,
            "command": command,
            "bg": PRIMARY_BLUE,
            "fg": "white",
            "activebackground": DARK_BLUE,
            "activeforeground": "white",
            "font": ("Segoe UI", 10, "bold"),
            "relief": "flat",
            "cursor": "hand2",
            "padx": 16,
            "pady": 8
        }
        if width is not None:
            kwargs["width"] = width
        return tk.Button(parent, **kwargs)

    # ------------------------------------------------------------------
    # Dashboard Home Screen
    # ------------------------------------------------------------------
    def show_dashboard(self):
        """Display a simple welcome dashboard with total student count."""
        self.set_active_nav(None)
        self.clear_content()

        card = self.create_card(self.content_frame)

        tk.Label(
            card,
            text="Welcome to Student Management System",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 16, "bold")
        ).pack(anchor="w", pady=(0, 6))

        tk.Label(
            card,
            text="Select an option from the Dashboard Menu on the left to manage student records.",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(0, 20))

        # Quick status banner
        info_box = tk.Frame(card, bg=LIGHT_BLUE, padx=16, pady=14)
        info_box.pack(fill="x", pady=(0, 20))

        tk.Label(
            info_box,
            text=f"Total Students Currently Saved: {len(self.students)}",
            bg=LIGHT_BLUE,
            fg=ACTIVE_NAV_BLUE,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w")

        # Grading & Passing Rules Reference
        rules_title = tk.Label(
            card,
            text="Grading & Passing Criteria",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 11, "bold")
        )
        rules_title.pack(anchor="w", pady=(4, 8))

        rules_text = (
            "• 5 Subjects: English, Mathematics, Physics, Chemistry, Computer Science (0–100 marks each)\n"
            "• Grades: A+ (90%+), A (80%+), B (70%+), C (60%+), D (50%+), F (Below 50%)\n"
            "• Passing Condition: At least 33 marks in every subject"
        )
        tk.Label(
            card,
            text=rules_text,
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10),
            justify="left"
        ).pack(anchor="w")

    # ------------------------------------------------------------------
    # 1. Add Student Screen
    # ------------------------------------------------------------------
    def show_add_student(self):
        """Display the Add Student form."""
        self.set_active_nav("add")
        self.clear_content()

        card = self.create_card(self.content_frame)

        tk.Label(
            card,
            text="Add New Student",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=(0, 4))

        tk.Label(
            card,
            text="Enter student details and marks (0 to 100) for all 5 subjects.",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(0, 16))

        form_frame = tk.Frame(card, bg=BG_CARD)
        form_frame.pack(fill="x")

        self.roll_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.subject_vars = {}

        # Roll Number
        tk.Label(
            form_frame,
            text="Roll Number:",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=0, sticky="w", pady=6, padx=(0, 16))

        roll_entry = tk.Entry(
            form_frame,
            textvariable=self.roll_var,
            font=("Segoe UI", 10),
            width=32,
            relief="solid",
            bd=1
        )
        roll_entry.grid(row=0, column=1, sticky="w", pady=6)
        roll_entry.focus_set()

        # Student Name
        tk.Label(
            form_frame,
            text="Student Name:",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 10, "bold")
        ).grid(row=1, column=0, sticky="w", pady=6, padx=(0, 16))

        tk.Entry(
            form_frame,
            textvariable=self.name_var,
            font=("Segoe UI", 10),
            width=32,
            relief="solid",
            bd=1
        ).grid(row=1, column=1, sticky="w", pady=6)

        # Subject Marks
        for index, subject in enumerate(sm.SUBJECTS, start=2):
            tk.Label(
                form_frame,
                text=f"{subject} Marks:",
                bg=BG_CARD,
                fg=TEXT_DARK,
                font=("Segoe UI", 10)
            ).grid(row=index, column=0, sticky="w", pady=6, padx=(0, 16))

            var = tk.StringVar()
            var.trace_add("write", lambda *args: self.update_add_preview())
            self.subject_vars[subject] = var

            tk.Entry(
                form_frame,
                textvariable=var,
                font=("Segoe UI", 10),
                width=32,
                relief="solid",
                bd=1
            ).grid(row=index, column=1, sticky="w", pady=6)

        # Live Total / Percentage / Grade Preview Box
        preview_box = tk.Frame(card, bg=LIGHT_BLUE, padx=14, pady=10)
        preview_box.pack(fill="x", pady=(16, 16))

        self.preview_label = tk.Label(
            preview_box,
            text="Total Marks: -- / 500    |    Percentage: --%    |    Grade: --",
            bg=LIGHT_BLUE,
            fg=ACTIVE_NAV_BLUE,
            font=("Segoe UI", 10, "bold")
        )
        self.preview_label.pack(anchor="w")

        # Buttons
        btn_frame = tk.Frame(card, bg=BG_CARD)
        btn_frame.pack(anchor="w")

        self.make_blue_button(btn_frame, "Save Student", self.handle_add_student).pack(
            side="left", padx=(0, 10)
        )

        clear_btn = tk.Button(
            btn_frame,
            text="Clear Fields",
            command=self.clear_add_form,
            bg="#E2E8F0",
            fg=TEXT_DARK,
            activebackground="#CBD5E1",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=14,
            pady=8
        )
        clear_btn.pack(side="left")

    def update_add_preview(self):
        """Automatically preview total, percentage, and grade when all 5 marks are valid."""
        if not hasattr(self, "preview_label"):
            return

        marks = []
        for subject in sm.SUBJECTS:
            val = self.subject_vars[subject].get().strip()
            if not val:
                self.preview_label.configure(
                    text="Total Marks: -- / 500    |    Percentage: --%    |    Grade: --"
                )
                return
            try:
                num = float(val)
                if not (0 <= num <= 100):
                    raise ValueError
                marks.append(num)
            except ValueError:
                self.preview_label.configure(
                    text="Total Marks: -- / 500    |    Percentage: --%    |    Grade: --"
                )
                return

        total = sum(marks)
        percentage = total / len(sm.SUBJECTS)
        grade = sm.calculate_grade(percentage)
        self.preview_label.configure(
            text=(
                f"Total Marks: {format_number(total)} / 500    |    "
                f"Percentage: {percentage:.2f}%    |    Grade: {grade}"
            )
        )

    def clear_add_form(self):
        """Reset all input fields in the Add Student form."""
        self.roll_var.set("")
        self.name_var.set("")
        for var in self.subject_vars.values():
            var.set("")

    def handle_add_student(self):
        """Validate inputs, add student record, save to JSON, and show feedback."""
        roll = self.roll_var.get()
        name = self.name_var.get()
        raw_marks = {subject: var.get() for subject, var in self.subject_vars.items()}

        success, message, student = sm.create_student_record(
            self.students, roll, name, raw_marks
        )

        if not success:
            messagebox.showerror("Invalid Input", message)
            return

        messagebox.showinfo(
            "Student Added",
            f"{message}\n\n"
            f"Roll Number: {student['roll']}\n"
            f"Name: {student['name']}\n"
            f"Total Marks: {format_number(student['total'])} / 500\n"
            f"Percentage: {student['percentage']:.2f}%\n"
            f"Grade: {student['grade']}"
        )
        self.clear_add_form()

    # ------------------------------------------------------------------
    # 2. View All Students Screen
    # ------------------------------------------------------------------
    def show_view_students(self):
        """Display all student records in a table with option to view subject marks."""
        self.set_active_nav("view")
        self.clear_content()

        card = self.create_card(self.content_frame)

        top_row = tk.Frame(card, bg=BG_CARD)
        top_row.pack(fill="x", pady=(0, 12))

        tk.Label(
            top_row,
            text="All Student Records",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 15, "bold")
        ).pack(side="left")

        self.record_count_label = tk.Label(
            top_row,
            text="",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10)
        )
        self.record_count_label.pack(side="right", pady=4)

        # Table Frame
        table_frame = tk.Frame(card, bg=BG_CARD)
        table_frame.pack(fill="both", expand=True)

        columns = ("roll", "name", "total", "percentage", "grade")
        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Student.Treeview",
            selectmode="browse"
        )

        self.tree.heading("roll", text="Roll Number")
        self.tree.heading("name", text="Name")
        self.tree.heading("total", text="Total Marks")
        self.tree.heading("percentage", text="Percentage")
        self.tree.heading("grade", text="Grade")

        self.tree.column("roll", width=110, anchor="center")
        self.tree.column("name", width=210, anchor="w")
        self.tree.column("total", width=110, anchor="center")
        self.tree.column("percentage", width=110, anchor="center")
        self.tree.column("grade", width=80, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Double-clicking a row also opens subject marks
        self.tree.bind("<Double-1>", lambda event: self.open_selected_subject_marks())

        # Action Buttons
        action_row = tk.Frame(card, bg=BG_CARD)
        action_row.pack(fill="x", pady=(14, 0))

        self.make_blue_button(
            action_row,
            "View Subject Marks",
            self.open_selected_subject_marks
        ).pack(side="left", padx=(0, 10))

        self.make_blue_button(
            action_row,
            "Refresh Table",
            self.populate_student_table
        ).pack(side="left")

        tk.Label(
            action_row,
            text="Tip: Select a student and click 'View Subject Marks' (or double-click a row).",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 9)
        ).pack(side="right")

        self.populate_student_table()

    def populate_student_table(self):
        """Reload records from memory and fill the Treeview table."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        if not self.students:
            self.record_count_label.configure(text="No student records found.")
            return

        self.record_count_label.configure(text=f"Total Records: {len(self.students)}")

        for student in self.students:
            self.tree.insert(
                "",
                "end",
                values=(
                    student["roll"],
                    student["name"],
                    f"{format_number(student['total'])} / 500",
                    f"{student['percentage']:.2f}%",
                    student["grade"]
                )
            )

    def open_selected_subject_marks(self):
        """Open a popup window showing individual subject marks for the selected student."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a student from the table first."
            )
            return

        row_values = self.tree.item(selected[0], "values")
        roll = str(row_values[0])
        student = sm.find_student(self.students, roll)

        if student is None:
            messagebox.showerror("Error", "Selected student record was not found.")
            return

        popup = tk.Toplevel(self.root)
        popup.title(f"Subject Marks - {student['name']}")
        popup.geometry("420x410")
        popup.resizable(False, False)
        popup.configure(bg=BG_MAIN)
        popup.transient(self.root)
        popup.grab_set()

        # Header
        top = tk.Frame(popup, bg=PRIMARY_BLUE, pady=12)
        top.pack(fill="x")

        tk.Label(
            top,
            text=f"{student['name']} (Roll No: {student['roll']})",
            bg=PRIMARY_BLUE,
            fg="white",
            font=("Segoe UI", 12, "bold")
        ).pack()

        # Details Card
        box = tk.Frame(
            popup,
            bg=BG_CARD,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1,
            padx=20,
            pady=16
        )
        box.pack(fill="both", expand=True, padx=16, pady=16)

        for row_idx, subject in enumerate(sm.SUBJECTS):
            tk.Label(
                box,
                text=subject,
                bg=BG_CARD,
                fg=TEXT_DARK,
                font=("Segoe UI", 10, "bold")
            ).grid(row=row_idx, column=0, sticky="w", pady=6)

            mark = student["marks"].get(subject, 0)
            tk.Label(
                box,
                text=f"{format_number(mark)} / 100",
                bg=BG_CARD,
                fg=TEXT_DARK,
                font=("Segoe UI", 10)
            ).grid(row=row_idx, column=1, sticky="e", pady=6, padx=(40, 0))

        box.columnconfigure(0, weight=1)
        box.columnconfigure(1, weight=1)

        # Divider
        sep = tk.Frame(box, bg=BORDER_COLOR, height=1)
        sep.grid(row=len(sm.SUBJECTS), column=0, columnspan=2, sticky="ew", pady=12)

        status_text = "PASSED" if sm.is_student_passed(student) else "FAILED"
        summary_text = (
            f"Total Marks: {format_number(student['total'])} / 500\n"
            f"Percentage: {student['percentage']:.2f}%\n"
            f"Grade: {student['grade']}   |   Status: {status_text}"
        )
        tk.Label(
            box,
            text=summary_text,
            bg=LIGHT_BLUE,
            fg=ACTIVE_NAV_BLUE,
            font=("Segoe UI", 10, "bold"),
            justify="left",
            padx=12,
            pady=10
        ).grid(row=len(sm.SUBJECTS) + 1, column=0, columnspan=2, sticky="ew")

        self.make_blue_button(popup, "Close", popup.destroy, width=12).pack(pady=(0, 14))

    # ------------------------------------------------------------------
    # 3. Search Student Screen
    # ------------------------------------------------------------------
    def show_search_student(self):
        """Display the Search Student by Roll Number screen."""
        self.set_active_nav("search")
        self.clear_content()

        card = self.create_card(self.content_frame)

        tk.Label(
            card,
            text="Search Student",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=(0, 4))

        tk.Label(
            card,
            text="Enter a student's roll number to view complete details.",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(0, 16))

        search_row = tk.Frame(card, bg=BG_CARD)
        search_row.pack(fill="x", pady=(0, 18))

        tk.Label(
            search_row,
            text="Roll Number:",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 10, "bold")
        ).pack(side="left", padx=(0, 10))

        self.search_roll_var = tk.StringVar()
        search_entry = tk.Entry(
            search_row,
            textvariable=self.search_roll_var,
            font=("Segoe UI", 10),
            width=26,
            relief="solid",
            bd=1
        )
        search_entry.pack(side="left", padx=(0, 10), ipady=3)
        search_entry.focus_set()
        search_entry.bind("<Return>", lambda event: self.handle_search_student())

        self.make_blue_button(search_row, "Search", self.handle_search_student).pack(side="left")

        # Result Area
        self.search_result_frame = tk.Frame(
            card,
            bg=LIGHT_BLUE,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1,
            padx=20,
            pady=16
        )
        self.search_result_frame.pack(fill="both", expand=True)

        tk.Label(
            self.search_result_frame,
            text="Student details will appear here.",
            bg=LIGHT_BLUE,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w")

    def handle_search_student(self):
        """Search for the entered roll number and display complete student details."""
        roll = self.search_roll_var.get().strip()
        if not roll:
            messagebox.showwarning("Input Required", "Please enter a roll number to search.")
            return

        for widget in self.search_result_frame.winfo_children():
            widget.destroy()

        student = sm.find_student(self.students, roll)
        if student is None:
            tk.Label(
                self.search_result_frame,
                text=f"No student found with Roll Number '{roll}'.",
                bg=LIGHT_BLUE,
                fg="#B91C1C",
                font=("Segoe UI", 11, "bold")
            ).pack(anchor="w")
            messagebox.showinfo("Not Found", f"Student with Roll Number '{roll}' does not exist.")
            return

        status_text = "Passed" if sm.is_student_passed(student) else "Failed"

        tk.Label(
            self.search_result_frame,
            text=f"Student Found: {student['name']} (Roll No: {student['roll']})",
            bg=LIGHT_BLUE,
            fg=ACTIVE_NAV_BLUE,
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", pady=(0, 12))

        details_grid = tk.Frame(self.search_result_frame, bg=LIGHT_BLUE)
        details_grid.pack(fill="x")

        for idx, subject in enumerate(sm.SUBJECTS):
            mark = student["marks"].get(subject, 0)
            tk.Label(
                details_grid,
                text=f"{subject}:",
                bg=LIGHT_BLUE,
                fg=TEXT_DARK,
                font=("Segoe UI", 10, "bold")
            ).grid(row=idx, column=0, sticky="w", pady=4, padx=(0, 30))

            tk.Label(
                details_grid,
                text=f"{format_number(mark)} / 100",
                bg=LIGHT_BLUE,
                fg=TEXT_DARK,
                font=("Segoe UI", 10)
            ).grid(row=idx, column=1, sticky="w", pady=4)

        summary_line = (
            f"Total Marks: {format_number(student['total'])} / 500     |     "
            f"Percentage: {student['percentage']:.2f}%     |     "
            f"Grade: {student['grade']}     |     "
            f"Result: {status_text}"
        )
        tk.Label(
            self.search_result_frame,
            text=summary_line,
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=10
        ).pack(fill="x", pady=(16, 0))

    # ------------------------------------------------------------------
    # 4. Delete Student Screen
    # ------------------------------------------------------------------
    def show_delete_student(self):
        """Display the Delete Student by Roll Number screen."""
        self.set_active_nav("delete")
        self.clear_content()

        card = self.create_card(self.content_frame)

        tk.Label(
            card,
            text="Delete Student",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=(0, 4))

        tk.Label(
            card,
            text="Enter the roll number of the student record you want to delete.",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(0, 18))

        delete_row = tk.Frame(card, bg=BG_CARD)
        delete_row.pack(fill="x", pady=(0, 16))

        tk.Label(
            delete_row,
            text="Roll Number:",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 10, "bold")
        ).pack(side="left", padx=(0, 10))

        self.delete_roll_var = tk.StringVar()
        del_entry = tk.Entry(
            delete_row,
            textvariable=self.delete_roll_var,
            font=("Segoe UI", 10),
            width=26,
            relief="solid",
            bd=1
        )
        del_entry.pack(side="left", padx=(0, 10), ipady=3)
        del_entry.focus_set()
        del_entry.bind("<Return>", lambda event: self.handle_delete_student())

        self.make_blue_button(delete_row, "Delete Student", self.handle_delete_student).pack(
            side="left"
        )

        self.delete_status_label = tk.Label(
            card,
            text="Confirmation will be asked before permanently removing a record.",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10)
        )
        self.delete_status_label.pack(anchor="w", pady=(8, 0))

    def handle_delete_student(self):
        """Confirm with the user and delete the matching student record."""
        roll = self.delete_roll_var.get().strip()
        if not roll:
            messagebox.showwarning("Input Required", "Please enter a roll number to delete.")
            return

        student = sm.find_student(self.students, roll)
        if student is None:
            messagebox.showinfo("Not Found", f"No student found with Roll Number '{roll}'.")
            return

        confirmed = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete this student?\n\n"
            f"Roll Number: {student['roll']}\n"
            f"Name: {student['name']}\n"
            f"Percentage: {student['percentage']:.2f}%"
        )

        if confirmed:
            sm.remove_student(self.students, roll)
            self.delete_roll_var.set("")
            self.delete_status_label.configure(
                text=f"Deleted student '{student['name']}' (Roll No: {student['roll']}).",
                fg=ACTIVE_NAV_BLUE
            )
            messagebox.showinfo("Deleted", "Student deleted successfully!")

    # ------------------------------------------------------------------
    # 5. Class Performance Summary Screen
    # ------------------------------------------------------------------
    def show_class_summary(self):
        """Display overall class statistics using existing pass and grade logic."""
        self.set_active_nav("summary")
        self.clear_content()

        card = self.create_card(self.content_frame)

        tk.Label(
            card,
            text="Class Performance Summary",
            bg=BG_CARD,
            fg=TEXT_DARK,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=(0, 4))

        tk.Label(
            card,
            text="Overall class statistics calculated from saved student records.",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(0, 18))

        summary = sm.get_class_summary(self.students)

        if summary is None:
            empty_box = tk.Frame(card, bg=LIGHT_BLUE, padx=18, pady=16)
            empty_box.pack(fill="x")
            tk.Label(
                empty_box,
                text="No student records available yet. Add students to view class performance.",
                bg=LIGHT_BLUE,
                fg=ACTIVE_NAV_BLUE,
                font=("Segoe UI", 11, "bold")
            ).pack(anchor="w")
            return

        stats = [
            ("Total Students", str(summary["total_students"])),
            ("Class Average Percentage", f"{summary['average_percentage']:.2f}%"),
            ("Students Passed", str(summary["passed"])),
            ("Students Failed", str(summary["failed"])),
            ("Class Topper", f"{summary['topper_name']} (Roll No: {summary['topper_roll']})"),
            ("Topper Percentage", f"{summary['topper_percentage']:.2f}%"),
        ]

        grid_frame = tk.Frame(card, bg=BG_CARD)
        grid_frame.pack(fill="x")

        for idx, (label, value) in enumerate(stats):
            row_box = tk.Frame(
                grid_frame,
                bg=LIGHT_BLUE,
                highlightbackground=BORDER_COLOR,
                highlightthickness=1,
                padx=16,
                pady=12
            )
            row_box.grid(row=idx // 2, column=idx % 2, sticky="nsew", padx=6, pady=6)

            tk.Label(
                row_box,
                text=label,
                bg=LIGHT_BLUE,
                fg=TEXT_MUTED,
                font=("Segoe UI", 9, "bold")
            ).pack(anchor="w")

            tk.Label(
                row_box,
                text=value,
                bg=LIGHT_BLUE,
                fg=ACTIVE_NAV_BLUE,
                font=("Segoe UI", 13, "bold")
            ).pack(anchor="w", pady=(4, 0))

        grid_frame.columnconfigure(0, weight=1)
        grid_frame.columnconfigure(1, weight=1)

        tk.Label(
            card,
            text="Passing Condition: Student must score 33 or above in every subject.",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(14, 0))

    # ------------------------------------------------------------------
    # 6. Exit
    # ------------------------------------------------------------------
    def exit_application(self):
        """Close the application cleanly."""
        self.root.destroy()


def main():
    root = tk.Tk()
    StudentManagementApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
