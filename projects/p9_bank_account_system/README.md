# P9 Bank Account System (Python OOP)

A concise, interactive CLI bank account system in Python (`p9_bank_account_system.py`) built with OOP (`BankAccount` class) to manage deposits, withdrawals, and balance checks using user input.

## Features
- **Account Setup:** Takes owner name and opening balance (float) via user input.
- **Deposit:** Adds valid positive amounts (`amount > 0`) to the balance and prints the updated total.
- **Withdraw:** Deducts amounts only after checking for valid input and sufficient balance.
- **Check Balance:** Displays the account owner's name and current balance.
- **Validation Guards:** Prevents invalid/negative transactions and overdrafts using early `return` checks.

## How to Run
```bash
python p9_bank_account_system.py

