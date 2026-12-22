# P8 Expense Tracker (Python + JSON)

A concise, menu-driven CLI expense tracker in Python (`p8_expense_tracker.py`) that stores records in `expenses.json`, lists entries, and calculates category-wise and total spending.

## Features
- **Add Expense (`1`)**: Records today's date, category, amount (`float`), and note.
- **View Expenses (`2`)**: Displays all saved expenses with serial numbers.
- **Category Summary (`3`)**: Aggregates spending by category and prints the overall total.
- **Exit (`4`)**: Stops the menu loop while keeping saved data in `expenses.json`.
- **Safe Loading**: Handles `FileNotFoundError` and `json.JSONDecodeError` by starting with an empty list.

## Project Structure
```text
p8-expense-tracker/
├── p8_expense_tracker.py
├── expenses.json          # Auto-created on first save
└── README.md
```

## How to Run
```bash
python p8_expense_tracker.py
```

## Sample Output
```text
1.Add  2.View  3.Summary  4.Exit: 1
Category: Food
Amount: 120
Note: Lunch
Saved!

1.Add  2.View  3.Summary  4.Exit: 2
1. 2026-12-22 | Food | 120.0 | Lunch

1.Add  2.View  3.Summary  4.Exit: 3
Food: 120.0
Total: 120.0

1.Add  2.View  3.Summary  4.Exit: 4
```

## Data Format (`expenses.json`)
```json
[
  {
    "date": "2026-12-22",
    "cat": "Food",
    "amt": 120.0,
    "note": "Lunch"
  }
]
```

## Notes & Limitations
- Entering non-numeric text for **Amount** raises a `ValueError` in the compact implementation.
- Uses direct `open()` calls for brevity; switch to `with open()` for larger production scripts.

