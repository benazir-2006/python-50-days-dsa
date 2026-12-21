# P7 — CLI Contact Book

A compact Python CLI script that stores, searches, updates, and manages contacts in memory using a dictionary.

## Operations Supported
- Initial contact count setup for loading starting entries
- Add or overwrite a contact (`name` and `phone`)
- Search a contact by name (case-insensitive)
- Update an existing contact's phone number
- Delete a contact safely without errors
- List all saved contacts

## Behavior & Methods
| Method / Pattern | Effect |
| :--- | :--- |
| `.strip().lower()` | Trims spaces and normalizes names |
| `.get()` | Safe lookup without `KeyError` |
| `.pop(name, None)` | Safe deletion without `KeyError` |
| `while True` | Keeps the `1`–`6` menu running until exit |

## Usage
```bash
python p7_CLI_contact_book.py

