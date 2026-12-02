"""A simple desktop task planner interface."""
import tkinter as tk
from datetime import date
from tkinter import messagebox, ttk

from planner import Task, load_tasks, save_tasks, urgency


class StudentPlannerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("Planner Interface")
        root.geometry("850x520")
        root.minsize(700, 430)

        form = ttk.LabelFrame(root, text="Add a task", padding=12)
        form.pack(fill="x", padx=14, pady=(14, 8))
        self.title_entry = self._field(form, "Task", 0, 0, 28)
        self.due_entry = self._field(form, "Deadline (YYYY-MM-DD)", 0, 1, 17)
        self.hours_entry = self._field(form, "Hours", 0, 2, 8)
        ttk.Label(form, text="Priority").grid(row=0, column=6, sticky="w", padx=(8, 4))
        self.priority = tk.StringVar(value="3")
        ttk.Spinbox(form, from_=1, to=5, width=5, textvariable=self.priority).grid(row=1, column=6, sticky="w", padx=(8, 4))
        ttk.Button(form, text="Add task", command=self.add_task).grid(row=1, column=7, padx=8)

        columns = ("id", "title", "due", "status", "priority", "hours", "score")
        self.table = ttk.Treeview(root, columns=columns, show="headings", selectmode="browse")
        headings = {"id": "ID", "title": "Task", "due": "Deadline", "status": "Status", "priority": "Priority", "hours": "Hours", "score": "Urgency"}
        widths = {"id": 45, "title": 280, "due": 115, "status": 110, "priority": 75, "hours": 70, "score": 75}
        for column in columns:
            self.table.heading(column, text=headings[column])
            self.table.column(column, width=widths[column], anchor="w" if column == "title" else "center")
        self.table.pack(fill="both", expand=True, padx=14, pady=8)

        actions = ttk.Frame(root, padding=(14, 4, 14, 14))
        actions.pack(fill="x")
        ttk.Button(actions, text="Mark selected complete", command=self.complete_task).pack(side="left")
        ttk.Button(actions, text="Refresh", command=self.refresh).pack(side="left", padx=8)
        self.summary = ttk.Label(actions, text="")
        self.summary.pack(side="right")
        self.refresh()

    @staticmethod
    def _field(parent: ttk.LabelFrame, label: str, row: int, column: int, width: int) -> ttk.Entry:
        ttk.Label(parent, text=label).grid(row=row, column=column * 2, sticky="w", padx=4)
        entry = ttk.Entry(parent, width=width)
        entry.grid(row=row + 1, column=column * 2, sticky="ew", padx=4, pady=(4, 0))
        return entry

    def add_task(self) -> None:
        title = self.title_entry.get().strip()
        due = self.due_entry.get().strip()
        try:
            date.fromisoformat(due)
            hours = float(self.hours_entry.get())
            priority = int(self.priority.get())
            if not title or hours <= 0 or not 1 <= priority <= 5:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid task", "Enter a task, a valid YYYY-MM-DD deadline, positive hours, and priority from 1 to 5.")
            return
        tasks = load_tasks()
        next_id = max((task.id for task in tasks), default=0) + 1
        tasks.append(Task(next_id, title, due, hours, priority))
        save_tasks(tasks)
        self.title_entry.delete(0, tk.END)
        self.due_entry.delete(0, tk.END)
        self.hours_entry.delete(0, tk.END)
        self.refresh()

    def complete_task(self) -> None:
        selected = self.table.selection()
        if not selected:
            messagebox.showinfo("Select a task", "Choose a task in the table first.")
            return
        task_id = int(self.table.item(selected[0], "values")[0])
        tasks = load_tasks()
        for task in tasks:
            if task.id == task_id:
                task.done = True
                break
        save_tasks(tasks)
        self.refresh()

    def refresh(self) -> None:
        for row in self.table.get_children():
            self.table.delete(row)
        tasks = load_tasks()
        open_tasks = sorted((task for task in tasks if not task.done), key=lambda task: (-urgency(task), task.due))
        for task in open_tasks:
            days_left = (date.fromisoformat(task.due) - date.today()).days
            status = "Overdue" if days_left < 0 else "Due today" if days_left == 0 else f"{days_left} days left"
            self.table.insert("", "end", values=(task.id, task.title, task.due, status, task.priority, f"{task.hours:g}", urgency(task)))
        overdue = sum(date.fromisoformat(task.due) < date.today() for task in open_tasks)
        total_hours = sum(task.hours for task in open_tasks)
        completed = sum(task.done for task in tasks)
        self.summary.config(text=f"Open: {len(open_tasks)}   Overdue: {overdue}   Workload: {total_hours:g} hours   Completed: {completed}")


def main() -> None:
    root = tk.Tk()
    StudentPlannerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()


