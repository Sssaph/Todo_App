import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from task_service import TaskService
from tkcalendar import DateEntry
from datetime import datetime
import tkinter as tk
from tkinter import ttk
from ui.date_field import create_date_fields


class MainWindow:

    def __init__(self, root):
        self.root = root
        self.root.title("My to-do list")
        self.root.geometry("750x500")

        self.service = TaskService()
        self.visible_tasks = []

        title = tk.Label(
            root,
            text="MY TASKS",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=15)

        self.filter_var = tk.StringVar(value="All")

        filter_frame = tk.Frame(root)
        filter_frame.pack(pady=5)

        tk.Label(filter_frame, text="Filter:").pack(side=tk.LEFT)

        filter_box = ttk.Combobox(
            filter_frame,
            textvariable=self.filter_var,
            values=["All", "Done", "To-Do"],
            state="readonly",
            width=18
        )
        filter_box.pack(side=tk.LEFT, padx=10)
        filter_box.bind(
            "<<ComboboxSelected>>",
            lambda event: self.refresh_tasks()
        )

        self.task_list = tk.Listbox(
            root,
            width=90,
            height=15,
            font=("Arial", 10)
        )
        self.task_list.pack(padx=15, pady=10)

        buttons = tk.Frame(root)
        buttons.pack(pady=10)

        tk.Button(
            buttons, text="Add",
            command=self.add_task, width=12
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            buttons, text="Delete",
            command=self.delete_task, width=12
        ).grid(row=0, column=2, padx=5)

        self.refresh_tasks()

    def refresh_tasks(self):
        self.task_list.delete(0, tk.END)

        tasks = self.service.get_tasks()
        selected_filter = self.filter_var.get()

        if selected_filter == "Done":
            tasks = [t for t in tasks if t["completed"]]

        elif selected_filter == "To-Do":
            tasks = [t for t in tasks if not t["completed"]]

        self.visible_tasks = tasks

        for task in tasks:
            status = "✓" if task["completed"] else "○"

            text = (
                f"{status} [{task['id']}] "
                f"{task['title']} | "
                f"Due Date: {task['due_date']} | "
                f"Category: {task['category']} | "
                f"Priority: {task['priority']}"
            )

            self.task_list.insert(tk.END, text)

    def selected_task(self):
        selection = self.task_list.curselection()

        if not selection:
            messagebox.showwarning(
                "Warning", "Choose a task first!"
            )
            return None

        return self.visible_tasks[selection[0]]

    def add_task(self):
        window = tk.Toplevel(self.root)
        window.title("New task")
        window.geometry("400x550")
        window.resizable(False, False)

        tk.Label(window, text="Title:").pack(pady=5)
        title_entry = ttk.Entry(window)
        title_entry.pack(pady=5)

        tk.Label(window, text="Description:").pack(pady=5)
        description_entry = ttk.Entry(window)
        description_entry.pack(pady=5)

        tk.Label(window, text="Due date:").pack(pady=5)

        date_frame, date_entry, hour_entry = create_date_fields(window)
        date_frame.pack(pady=5)

        ttk.Label(window, text="Category:").pack(pady=5)
        category_entry = ttk.Entry(window)
        category_entry.pack(pady=5)

        ttk.Label(window, text="Priority:").pack(pady=5)

        priority_combo = ttk.Combobox(
            window,
            values=["Low", "Medium", "High"],
            state="readonly"
        )
        priority_combo.set("Medium")
        priority_combo.pack(pady=5)

        completed_var = tk.BooleanVar(value=False)

        completed_check = ttk.Checkbutton(
            window,
            text="Completed",
            variable=completed_var
        )
        completed_check.pack(pady=10)

        def save_task():
            title = title_entry.get().strip()
            description = description_entry.get().strip()
            category = category_entry.get().strip()
            priority = priority_combo.get()
            completed = completed_var.get()

            if not title:
                messagebox.showerror("Error", "Title cannot be empty!")
                return

            try:
                due_date = datetime.strptime(
                    f"{date_entry.get()} {hour_entry.get()}",
                    "%Y-%m-%d %H:%M"
                )
            except ValueError:
                messagebox.showerror(
                    "Error",
                    "Enter the time in HH:MM format, e.g. 14:30!"
                )
                return

            self.service.add_task(
                title=title,
                description=description,
                due_date=due_date,
                category=category,
                priority=priority,
                completed=completed
            )

            window.destroy()
            self.refresh_tasks()

        ttk.Button(
            window,
            text="Save",
            command=save_task
        ).pack(pady=15)

    def delete_task(self):
        task = self.selected_task()
        if task is None:
            return

        if messagebox.askyesno(
            "Confirmation",
            f"Delete task: {task['title']}?"
        ):
            self.service.delete_task(task["id"])
            self.refresh_tasks()
