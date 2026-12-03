"""A small Tkinter employee record system for the MIS310 midterm project."""

import tkinter as tk
from tkinter import messagebox


DEPARTMENTS = (
    "Human Resources",
    "Finance",
    "Information Technology",
    "Marketing",
    "Operations",
)


class EmployeeRecordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Record System")
        self.root.geometry("620x540")
        self.root.minsize(520, 460)
        self.employees = []
        self.selected_index = None
        self.department_var = tk.StringVar(value="Select a department")
        self.full_time_var = tk.BooleanVar(value=False)
        self._build_interface()

    def _build_interface(self):
        outer = tk.Frame(self.root, padx=18, pady=16)
        outer.pack(fill=tk.BOTH, expand=True)
        tk.Label(
            outer, text="Employee Record System", font=("TkDefaultFont", 16, "bold"),
            relief=tk.GROOVE, borderwidth=2, padx=10, pady=8,
        ).pack(fill=tk.X, pady=(0, 14))

        form = tk.Frame(outer, padx=10, pady=10, relief=tk.GROOVE, borderwidth=2)
        form.pack(fill=tk.X, pady=(0, 12))
        form.columnconfigure(1, weight=1)
        tk.Label(
            form, text="Employee Name", anchor="w", relief=tk.RIDGE,
            borderwidth=1, padx=7, pady=5,
        ).grid(row=0, column=0, sticky="ew", padx=(0, 8), pady=5)
        self.name_entry = tk.Entry(form, relief=tk.SUNKEN, borderwidth=2)
        self.name_entry.grid(row=0, column=1, sticky="ew", padx=4, pady=5, ipady=4)

        tk.Label(
            form, text="Department", anchor="w", relief=tk.RIDGE,
            borderwidth=1, padx=7, pady=5,
        ).grid(row=1, column=0, sticky="ew", padx=(0, 8), pady=5)
        self.department_menu = tk.OptionMenu(form, self.department_var, *DEPARTMENTS)
        self.department_menu.config(relief=tk.RAISED, borderwidth=2, padx=5, pady=2)
        self.department_menu.grid(row=1, column=1, sticky="ew", padx=4, pady=5)

        tk.Label(
            form, text="Employment Status", anchor="w", relief=tk.RIDGE,
            borderwidth=1, padx=7, pady=5,
        ).grid(row=2, column=0, sticky="ew", padx=(0, 8), pady=5)
        tk.Checkbutton(
            form, text="Full-Time (checked) / Part-Time (unchecked)",
            variable=self.full_time_var, anchor="w",
        ).grid(row=2, column=1, sticky="w", padx=4, pady=5)

        buttons = tk.Frame(outer, pady=2)
        buttons.pack(fill=tk.X, pady=(0, 12))
        tk.Button(buttons, text="Add Employee", command=self.add_employee, padx=12, pady=6).pack(side=tk.LEFT, padx=(0, 8))
        tk.Button(buttons, text="Edit Employee", command=self.edit_employee, padx=12, pady=6).pack(side=tk.LEFT, padx=(0, 8))
        tk.Button(buttons, text="Update Employee", command=self.update_employee, padx=12, pady=6).pack(side=tk.LEFT)

        tk.Label(
            outer, text="Employee Record Display", anchor="w",
            font=("TkDefaultFont", 11, "bold"), relief=tk.GROOVE,
            borderwidth=2, padx=8, pady=6,
        ).pack(fill=tk.X, pady=(0, 5))
        list_frame = tk.Frame(outer, relief=tk.GROOVE, borderwidth=2, padx=5, pady=5)
        list_frame.pack(fill=tk.BOTH, expand=True)
        self.employee_listbox = tk.Listbox(
            list_frame, height=10, activestyle="dotbox", relief=tk.SUNKEN,
            borderwidth=2, exportselection=False,
        )
        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.employee_listbox.yview)
        self.employee_listbox.configure(yscrollcommand=scrollbar.set)
        self.employee_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.employee_listbox.bind("<<ListboxSelect>>", self.on_employee_select)
        tk.Button(outer, text="Quit", command=self.close_application, padx=18, pady=6).pack(anchor="e", pady=(12, 0))

    def validate_input(self):
        name = self.name_entry.get().strip()
        department = self.department_var.get()
        if not name:
            messagebox.showerror("Missing Employee Name", "Please enter the employee's full name.")
            self.name_entry.focus_set()
            return None
        if department not in DEPARTMENTS:
            messagebox.showerror("Missing Department", "Please select a department.")
            return None
        status = "Full-Time" if self.full_time_var.get() else "Part-Time"
        return {"name": name, "department": department, "status": status}

    def add_employee(self):
        employee = self.validate_input()
        if employee is None:
            return
        self.employees.append(employee)
        self.display_employees()
        self.clear_input_fields()

    def edit_employee(self):
        if self.selected_index is None:
            selection = self.employee_listbox.curselection()
            if not selection:
                messagebox.showerror("No Employee Selected", "Select an employee record in the list before editing.")
                return
            self.selected_index = selection[0]
        self.on_employee_select()

    def update_employee(self):
        if self.selected_index is None:
            messagebox.showerror("No Employee Selected", "Select an employee record in the list before updating.")
            return
        employee = self.validate_input()
        if employee is None:
            return
        self.employees[self.selected_index] = employee
        self.display_employees()
        self.clear_input_fields()
    def display_employees(self):
        self.employee_listbox.delete(0, tk.END)
        for employee in self.employees:
            self.employee_listbox.insert(
                tk.END,
                f"{employee['name']} | {employee['department']} | {employee['status']}",
            )

    def on_employee_select(self, _event=None):
        selection = self.employee_listbox.curselection()
        if not selection:
            self.selected_index = None
            return
        self.selected_index = selection[0]
        employee = self.employees[self.selected_index]
        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, employee["name"])
        self.department_var.set(employee["department"])
        self.full_time_var.set(employee["status"] == "Full-Time")

    def clear_input_fields(self):
        self.name_entry.delete(0, tk.END)
        self.department_var.set("Select a department")
        self.full_time_var.set(False)
        self.employee_listbox.selection_clear(0, tk.END)
        self.selected_index = None
        self.name_entry.focus_set()

    def close_application(self):
        self.root.destroy()


def main():
    root = tk.Tk()
    EmployeeRecordApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()



