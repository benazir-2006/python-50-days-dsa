# P8 Expense Tracker (Python + JSON)

A concise, menu-driven CLI expense tracker in Python (`p8_expense_tracker.py`) that stores records in `expenses.json`, lists entries, and calculates category-wise and total spending.

## Features
- **Add Expense (`1`)**: Records today's date, category, amount (`float`), and note.
- **View Expenses (`2`)**: Displays all saved expenses with serial numbers.
- **Category Summary (`3`)**: Aggregates spending by category and prints the overall total.
- **Exit (`4`)**: Stops the menu loop while keeping saved data in `expenses.json`.
- **Safe Loading**: Handles `FileNotFoundError` and `json.JSONDecodeError` by starting with an empty list.

## How to Run
```bash
python p8_expense_tracker.py
```

