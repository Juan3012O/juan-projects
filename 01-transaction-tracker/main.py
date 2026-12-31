import csv
import sqlite3
from datetime import datetime
from pathlib import Path

DB_FILE = "transactions.db"


def connect():
    return sqlite3.connect(DB_FILE)


def create_table():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                transaction_type TEXT NOT NULL
            )
        """)


def add_transaction(date, description, category, amount, transaction_type):
    with connect() as conn:
        conn.execute(
            """INSERT INTO transactions
               (date, description, category, amount, transaction_type)
               VALUES (?, ?, ?, ?, ?)""",
            (date, description, category, amount, transaction_type)
        )


def import_csv(file_name):
    added = 0
    with open(file_name, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            add_transaction(row["date"], row["description"], row["category"],
                            float(row["amount"]), row["type"].lower())
            added += 1
    print(f"{added} transactions imported.")


def show_transactions():
    with connect() as conn:
        rows = conn.execute(
            """SELECT id, date, description, category, amount, transaction_type
               FROM transactions ORDER BY date DESC"""
        ).fetchall()
    if not rows:
        print("No transactions found.")
        return
    print("\nID  DATE        DESCRIPTION              CATEGORY       AMOUNT  TYPE")
    print("-" * 76)
    for row in rows:
        print(f"{row[0]:<3} {row[1]:<11} {row[2][:23]:<24} "
              f"{row[3][:13]:<14} {row[4]:>8.2f}  {row[5]}")


def show_summary():
    with connect() as conn:
        totals = conn.execute("""
            SELECT transaction_type, SUM(amount) FROM transactions
            GROUP BY transaction_type
        """).fetchall()
        categories = conn.execute("""
            SELECT category, SUM(amount) FROM transactions
            WHERE transaction_type = 'expense'
            GROUP BY category ORDER BY SUM(amount) DESC
        """).fetchall()
    income = sum(total for kind, total in totals if kind == "income")
    expenses = sum(total for kind, total in totals if kind == "expense")
    print("\nACCOUNT SUMMARY")
    print(f"Total income:  ${income:.2f}")
    print(f"Total expenses: ${expenses:.2f}")
    print(f"Balance:        ${income - expenses:.2f}")
    if categories:
        print("\nExpenses by category:")
        for category, total in categories:
            print(f"- {category}: ${total:.2f}")


def get_amount():
    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Enter an amount greater than zero.")
                continue
            return amount
        except ValueError:
            print("Please enter a valid number.")


def main():
    create_table()
    while True:
        print("\nTRANSACTION TRACKER")
        print("1. Add transaction")
        print("2. View transactions")
        print("3. View summary")
        print("4. Import transactions from CSV")
        print("5. Exit")
        option = input("Choose an option: ")
        if option == "1":
            date = input("Date (YYYY-MM-DD): ")
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                print("Invalid date format.")
                continue
            description = input("Description: ").strip()
            category = input("Category: ").strip()
            transaction_type = input("Type (income/expense): ").lower()
            if not description or not category:
                print("Description and category are required.")
                continue
            if transaction_type not in ("income", "expense"):
                print("Type must be income or expense.")
                continue
            amount = get_amount()
            add_transaction(date, description, category, amount, transaction_type)
            print("Transaction saved.")
        elif option == "2":
            show_transactions()
        elif option == "3":
            show_summary()
        elif option == "4":
            file_name = input("CSV file path [sample_transactions.csv]: ").strip()
            if not file_name:
                file_name = "sample_transactions.csv"
            if Path(file_name).exists():
                try:
                    import_csv(file_name)
                except (KeyError, ValueError) as error:
                    print(f"Could not import file: {error}")
            else:
                print("File not found.")
        elif option == "5":
            print("Goodbye.")
            break
        else:
            print("Choose an option from 1 to 5.")


if __name__ == "__main__":
    main()
