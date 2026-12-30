# AI Learning

My journey from Android developer to AI engineer. This repo holds my practice code, starting with Week 1: Python fundamentals.

## Expense Tracker (Week 1 project)

A command-line app that records expenses and saves them to a CSV file, so the data is still there after restarting.

**Features**

- Add an expense with a name, amount and category (invalid input is rejected with a clear message)
- List all expenses
- Show the overall total and the total per category
- Show the biggest expense
- Delete all expenses (asks for confirmation first)
- Saves automatically after every successful add

### How to run

Requires Python 3.12 or newer. No extra packages are needed.

```
git clone https://github.com/Sanjay2230/AI_Learning.git
cd AI_Learning/learning
python tracker.py
```

Expenses are stored in `expenses.csv` in the folder you run the program from. That file is listed in `.gitignore`, so your own data is never uploaded.

### Menu

| Option | What it does |
|---|---|
| 1. Add expense | Asks for name, amount and category, then saves |
| 2. List | Prints every expense |
| 3. Total | Overall total and total per category |
| 4. Biggest | The single largest expense |
| 5. Quit | Exits the program |
| 6. Delete | Deletes all expenses after you type YES |

You can type either the number or the name of an option.

### Project structure

| File | Purpose |
|---|---|
| `learning/tracker.py` | The menu loop (the program you run) |
| `learning/expense_models.py` | `Expense` and `ExpenseBook` classes, including validation |
| `learning/storage.py` | Saving and loading the CSV file; bad rows are skipped with a message |
| `learning/helpers.py` | Input helpers (`ask_int`, `ask_float`) and small utility functions |
| `learning/test_expenses.py` | Tests for the models |
| `learning/test_storage.py` | Tests for saving and loading |
| `files/` | Sample data files used in exercises |
| `others/` | Other practice scripts |

### Running the tests

```
cd learning
python test_storage.py
python test_expenses.py
```

The tests use plain `assert` statements, so a failing test stops with an `AssertionError`.

## What I learned in Week 1

- Python basics: types, f-strings, loops, and the rule that `range` and slice end values are excluded
- Lists, dictionaries, sets and comprehensions
- Functions should return values; only the menu code prints
- Raise a clear error for bad input instead of printing a message and returning `None`
- Reading and writing text and CSV files, and handling a missing file
- Classes: `__init__`, `__str__`, and validating data when an object is created
- Good tests are repeatable, cover edge cases, and must really exercise the code they claim to test
- Git and GitHub workflow: `.gitignore`, commit messages, and keeping personal data out of a public repo
