# Transaction Tracker

A command-line app I made with Python to keep track of income and expenses. It saves the information in a local SQLite database.

## What it does

- Add income and expense entries.
- View saved transactions.
- Check total income, expenses and current balance.
- See expenses grouped by category.
- Import entries from a CSV file.

## Run it

You need Python 3.9 or newer. No extra packages are needed.

```bash
python main.py
```

To try the CSV import, choose option 4 and use `sample_transactions.csv`. The database file is created automatically when the app starts.

## Built with

Python, SQLite, SQL and CSV.
