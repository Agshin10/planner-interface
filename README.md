# Planner Interface

Planner Interface is a study planner with both a command-line interface and a simple desktop window. Add tasks with deadlines, estimated hours, and importance. The planner ranks open tasks by urgency, tracks completed work, and saves data locally in `tasks.json`. It works for any subject and uses only the Python standard library.

## Requirements

- Python 3.10 or newer
- Tkinter, included with most standard Python for Windows installations
- No third-party packages

## Desktop app

From the project folder, run:

```bash
python planner-interface.py
```

Enter a task, a deadline in `YYYY-MM-DD` format, estimated hours, and priority from 1 (low) to 5 (high). Select a row and click **Mark selected complete** when you finish a task.

## Command-line version

```bash
python planner.py add "Calculus problem set" 2027-01-20 3 --priority 4
python planner.py list
python planner.py summary
python planner.py done 1
```

## How task ranking works

Each task gets a base score from its priority (10 points per priority level). The planner adds a deadline bonus: 10 points when due within seven days, 20 within three days, 30 within one day, and 40 when overdue. Tasks with higher scores appear first. This is a deliberately simple model that can be improved as the project grows.

## What this project demonstrates

- Python data classes and type hints
- JSON file storage
- Date calculations and input validation
- A graphical interface with Tkinter and a command-line interface with `argparse`
- Sorting and a transparent prioritization algorithm

## Possible next features

- Edit and delete tasks
- Group tasks by subject and show weekly workload
- Add tests for deadline and ranking behavior
- Use SQLite for storage
- Package the desktop app as a standalone Windows program

Before presenting the project, make sure you understand the code, try it with sample tasks, and add at least one feature of your own.


