import csv
import os

FILENAME = "expenses.csv"

# 15 Sample Expenses (Automatically creates CSV file if not present)
sample_data = [
    ["2026-12-01", "Food", 250.0],
    ["2026-12-02", "Transport", 120.0],
    ["2026-12-03", "Groceries", 850.0],
    ["2026-12-04", "Food", 180.0],
    ["2026-12-05", "Utilities", 1200.0],
    ["2026-12-06", "Entertainment", 400.0],
    ["2026-12-07", "Transport", 150.0],
    ["2026-12-08", "Food", 300.0],
    ["2026-12-09", "Shopping", 1500.0],
    ["2026-12-10", "Groceries", 650.0],
    ["2026-12-11", "Health", 500.0],
    ["2026-12-12", "Transport", 100.0],
    ["2026-12-13", "Food", 220.0],
    ["2026-12-14", "Entertainment", 350.0],
    ["2026-12-15", "Shopping", 900.0]
]

if not os.path.exists(FILENAME):
    with open(FILENAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount"])
        writer.writerows(sample_data)

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food, Transport, Shopping, etc.): ")
    amount = float(input("Enter amount: "))
    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])
    print("Expense added and saved to CSV successfully!")

def view_expenses():
    print("\n--- All Saved Expenses ---")
    with open(FILENAME, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(f"{row[0]} | {row[1]} | Rs. {row[2]}")

def category_totals():
    totals = {}
    with open(FILENAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cat = row["Category"]
            amt = float(row["Amount"])
            totals[cat] = totals.get(cat, 0) + amt
    print("\n--- Total Spent Per Category ---")
    for cat, total in totals.items():
        print(f"{cat}: Rs. {total:.2f}")

def monthly_summary():
    totals = {}
    dates = set()
    total_spent = 0.0
    with open(FILENAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cat = row["Category"]
            amt = float(row["Amount"])
            dates.add(row["Date"])
            total_spent += amt
            totals[cat] = totals.get(cat, 0) + amt
    highest_cat = max(totals, key=totals.get) if totals else "None"
    avg_per_day = total_spent / len(dates) if dates else 0
    print("\n--- Monthly Expense Summary ---")
    print(f"Total Spent: Rs. {total_spent:.2f}")
    print(f"Highest Spending Category: {highest_cat} (Rs. {totals[highest_cat]:.2f})")
    print(f"Average Spent Per Day: Rs. {avg_per_day:.2f}")

while True:
    print("\n=== Personal Expense Tracker ===")
    print("1. Add New Expense")
    print("2. See All Expenses")
    print("3. See Total Spent Per Category")
    print("4. Print Monthly Summary")
    print("5. Exit")
    choice = input("Choose an option (1-5): ")
    
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        category_totals()
    elif choice == '4':
        monthly_summary()
    elif choice == '5':
        print("Exiting Expense Tracker. Data saved in expenses.csv!")
        break
    else:
        print("Invalid choice. Try again.")
