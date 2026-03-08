# goit-pycore-hw-08

Simple CLI assistant for storing contacts (name + phones).
Data is automatically saved to disk with `pickle` and restored on the next launch.

## Run

```bash
python3 main.py
```

## Commands

- `hello`
- `add <name> <phone>`
- `change <name> <old_phone> <new_phone>`
- `phone <name>`
- `all`
- `add-birthday <name> <DD.MM.YYYY>`
- `show-birthday <name>`
- `birthdays`
- `exit` or `close`

## Data persistence

When app exits (`exit` or `close`), address book is saved to `addressbook.pkl`.
On next start, data is loaded from this file automatically.