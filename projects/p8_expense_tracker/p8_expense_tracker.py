import json
from datetime import date
FILE = "expenses.json"
def load():
    try:
        return json.load(open(FILE, encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []
def save(data):
    json.dump(data, open(FILE, "w", encoding="utf-8"), indent=2)
expenses = load()
while True:
    ch = input("\n1.Add  2.View  3.Summary  4.Exit: ").strip()
    if ch == "1":
        expenses.append({
            "date": str(date.today()),
            "cat": input("Category: ").strip(),
            "amt": float(input("Amount: ")),
            "note": input("Note: ").strip(),
        })
        save(expenses)
        print("Saved!")
    elif ch == "2":
        for i, e in enumerate(expenses, 1):
            print(f"{i}. {e['date']} | {e['cat']} | {e['amt']} | {e['note']}")
    elif ch == "3":
        totals = {}
        for e in expenses:
            totals[e["cat"]] = totals.get(e["cat"], 0) + e["amt"]
        for k, v in totals.items():
            print(f"{k}: {v}")
        print("Total:", sum(totals.values()))
    elif ch == "4":
        break
