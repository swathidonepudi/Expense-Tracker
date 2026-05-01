import sqlite3
import matplotlib.pyplot as plt
from datetime import datetime

# Connect database
conn = sqlite3.connect("expense.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT
)
""")
conn.commit()

# Add expense
def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/Bills/etc): ")
    date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)",
                   (amount, category, date))
    conn.commit()
    print("Expense Added Successfully!")

# View expenses
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    print("\n--- All Expenses ---")
    for row in rows:
        print(row)

# Monthly Summary
def summary():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cursor.fetchall()

    print("\n--- Summary ---")
    for row in rows:
        print(f"{row[0]} : ₹{row[1]}")

# Dashboard Chart
def chart():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cursor.fetchall()

    categories = [row[0] for row in rows]
    amounts = [row[1] for row in rows]

    plt.pie(amounts, labels=categories, autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.show()

# Menu
while True:
    print("\n1.Add Expense")
    print("2.View Expenses")
    print("3.Summary")
    print("4.Show Chart")
    print("5.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        summary()
    elif choice == "4":
        chart()
    elif choice == "5":
        break
    else:
        print("Invalid Choice")