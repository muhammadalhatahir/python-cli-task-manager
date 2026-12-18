# Python CLI Task Manager

## Project Title and Overview

**Project:** Python CLI Task Manager  
**Repository:** `python-cli-task-manager`

This project helps users organize and track daily tasks. It contains two independent Python command-line programs and an additional HTML dashboard. Program 1 manages tasks interactively during a session, Program 2 independently collects task details and creates a progress report, and `index.html` displays example task information in a browser-based dashboard.

## Description of Both Programs

### 1. `task_manager.py` — CLI Task Manager

- Add tasks with a title, description, category, unique ID, and initial `Pending` status.
- Display all tasks and search by task ID or title.
- Update status between `Pending` and `Completed`.
- Delete tasks using their IDs.
- Filter tasks by `Study`, `Work`, `Personal`, or `Health`.
- Count total, pending, and completed tasks.
- Keep displaying the menu until the user chooses Exit.
- Validate empty fields, invalid categories, IDs, status choices, and menu options.

Tasks are held in a list of dictionaries while the program is running. They are not permanently saved after exit.

### 2. `task_summary_analyzer.py` — Task Summary and Progress Analyzer

- Independently asks how many tasks the user wants to analyze.
- Collects task title, category, and status for every task.
- Validates non-empty titles and allowed category/status values.
- Calculates total, completed, and pending task counts.
- Counts tasks in each category and calculates completion percentage.
- Displays separate lists of pending and completed tasks.
- Handles zero tasks without division by zero.

This program collects its own information and does not depend on data from `task_manager.py`.

## Python Concepts Used

- **Variables and data types:** strings, integers, floats, lists, tuples, and dictionaries.
- **Input/output:** `input()` and `print()`.
- **Conditional statements:** `if`, `elif`, and `else`.
- **Loops:** `while` for menus and validation; `for` for processing collections.
- **Functions:** reusable functions, parameters, and return values.
- **Scope:** local variables and module-level constants.
- **String methods:** `.strip()`, `.title()`, and `.casefold()`.
- **Lists:** `.append()`, `.remove()`, list comprehensions, and `len()`.
- **Tuples:** fixed category and status options.
- **Searching and filtering:** find tasks by ID/title and filter by category/status.
- **Error handling:** `try/except` for invalid numeric input in the analyzer.
- **Formatted output:** f-strings for readable reports.

The optional HTML dashboard also demonstrates HTML structure, responsive CSS, JavaScript functions, DOM manipulation, event listeners, and browser `localStorage`.

## How to Run Both Programs

1. Install Python 3.
2. Download or clone the repository.
3. Open a terminal inside the project folder.
4. Run each Python program separately:

```bash
python task_manager.py
```

```bash
python task_summary_analyzer.py
```

On some systems, use `python3` instead of `python`.

### Open the HTML Dashboard

1. Open the project folder.
2. Double-click `index.html`, or open it with a web browser.
3. The dashboard runs directly in the browser. No Python server or additional package is required.

## Sample Input and Output

### Program 1: `task_manager.py`

Example input:

```text
Enter your choice (1-8): 1
Task title: Complete Python assignment
Task description: Finish the task manager project
Select category: Study
```

Example output:

```text
Task added successfully. Task ID: 1

Task ID: 1
Title: Complete Python assignment
Description: Finish the task manager project
Category: Study
Status: Pending
```

### Program 2: `task_summary_analyzer.py`

Example input:

```text
How many tasks do you want to analyze? 2

Task title: Read Python chapter
Category (Study/Work/Personal/Health): Study
Status (Pending/Completed): Completed

Task title: Prepare project
Category (Study/Work/Personal/Health): Work
Status (Pending/Completed): Pending
```

Example output:

```text
Total tasks: 2
Completed tasks: 1
Pending tasks: 1

Tasks by category:
Study: 1
Work: 1
Personal: 0
Health: 0

Task completion: 50.0%

Pending tasks:
- Prepare project (Work)

Completed tasks:
- Read Python chapter (Study)
```

### HTML Dashboard: `index.html`

When opened in a browser, the page displays four sample tasks, summary cards, category totals, a progress bar, search and filter controls, and a form to add tasks. The user can mark tasks complete/reopen them and delete tasks.

**Important data note:** The HTML dashboard is a separate front-end demonstration. It starts with sample tasks and saves browser changes in that browser's `localStorage`. The Python CLI programs keep their data in memory while they run. Therefore, tasks entered in either Python program do not automatically appear in the HTML page, and browser changes are not written to the Python programs. Connecting the programs would require a shared data file or a backend/API and is outside the current assignment requirements.

## Unit Cases & Test Cases with Test Results

The following test scenarios were executed during project preparation. `PASS` means the actual behavior matched the expected result in the executed check.

| # | Program | Test scenario | Expected result | Actual result | Status |
|---:|---|---|---|---|---|
| 1 | Task Manager | Display tasks when list is empty | Show no-tasks message | Empty-list message displayed | PASS |
| 2 | Task Manager | Add a valid task | Assign unique ID and Pending status | Task added with ID and Pending status | PASS |
| 3 | Task Manager | Enter empty task title | Reject and request title again | Empty input rejected | PASS |
| 4 | Task Manager | Enter empty description | Reject and request description again | Empty input rejected | PASS |
| 5 | Task Manager | Select invalid category | Reject and request valid category | Invalid category rejected | PASS |
| 6 | Task Manager | Search for existing ID | Display matching task | Matching task details displayed | PASS |
| 7 | Task Manager | Search for missing task | Show not-found message | Not-found message displayed | PASS |
| 8 | Task Manager | Update status to Completed | Change task status | Status changed to Completed | PASS |
| 9 | Task Manager | Delete an existing task | Remove task and confirm | Task removed and confirmation displayed | PASS |
| 10 | Task Manager | Enter invalid menu option | Show error and continue | Invalid-option message displayed; menu continued | PASS |
| 11 | Task Manager | Choose Exit | End application | Goodbye message displayed and program ended | PASS |
| 12 | Analyzer | Enter multiple valid tasks | Collect tasks and calculate summary | Task totals and category counts calculated | PASS |
| 13 | Analyzer | Enter zero tasks | Show zero totals and 0% | Zero totals and 0.0% displayed | PASS |
| 14 | Analyzer | Enter empty title or invalid category/status | Reject invalid input and reprompt | Invalid values rejected | PASS |
| 15 | Analyzer | All completed, all pending, and mixed statuses | Show 100%, 0%, and correct mixed percentage | 100.0%, 0.0%, and 50.0% for a two-task mixed check | PASS |

**Testing note:** The Python files were syntax-compiled and the functional checks above were executed using simulated input. The HTML file was checked for its required structure and embedded JavaScript syntax. Please open the HTML page and run both CLI programs on your own computer before final submission.

## Author Details

- **GitHub Username:** `muhammadalhatahir`
- **GitHub Repository URL:** `https://github.com/muhammadalhatahir/python-cli-task-manager`
- **Email Address:** `muhammadtalhatahir01@gmail.com` 
