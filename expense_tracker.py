import csv
import os

FILE_NAME = "expenses.csv"

def add_expense():
    desc = input("Enter expense description: ")
    amount = input("Enter amount: ")
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([desc, amount])

print("✅ Expense added successfully!\n")


def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("❌ No expenses found.\n")
        return

    print("\n📄 Expense List:")
    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(f"Item: {row[0]}, Amount: ₹{row[1]}")
    print()


def total_expenses():
    if not os.path.exists(FILE_NAME):
        print("❌ No expenses found.\n")
        return

    total = 0
    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            total += int(row[1])

    print(f"\n💰 Total Expenses: ₹{total}\n")


def menu():
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Expenses")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            print("👋 Exiting... Thank you!")
            break
        else:
            print("❌ Invalid choice. Try again.\n")


menu()