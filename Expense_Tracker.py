import csv

expenses = []
monthly_budget = 0.0


# === 1. Add Expense ===
def add_expense(expenses):
    print("\nEnter Expense Details:")

    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")

    try:
        amount = float(input("Enter amount: "))
    except:
        print("Invalid amount! Try again.")
        return

    description = input("Enter description: ")

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)
    print("Expense added successfully!")


# === 2. View Expenses ===
def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    for expense in expenses:
        if ("date" in expense and
            "category" in expense and
            "amount" in expense and
            "description" in expense):

            print("\nDate:", expense["date"])
            print("Category:", expense["category"])
            print("Amount:", expense["amount"])
            print("Description:", expense["description"])
        else:
            print("Incomplete expense skipped.")


# === 3a. Set Budget ===
def set_budget():
    try:
        budget = float(input("Enter your monthly budget: "))
        return budget
    except:
        print("Invalid input!")
        return 0


# === 3b. Track Budget ===
def track_budget(expenses, budget):
    total = 0

    for expense in expenses:
        if "amount" in expense:
            total = total + expense["amount"]

    print("Total spend:", total)

    if budget == 0:
        print("Please set budget first!")
    elif total > budget:
        print("You exceeded your budget!")
    else:
        print("Remaining:", budget - total)


# === 4a. Save Expenses ===
def save_expenses(expenses):
    try:
        file = open("expenses.csv", "w", newline="")
        writer = csv.writer(file)

        writer.writerow(["date", "category", "amount", "description"])

        for expense in expenses:
            writer.writerow([
                expense["date"],
                expense["category"],
                expense["amount"],
                expense["description"]
            ])

        file.close()
        print("Expenses saved!")

    except:
        print(" Error saving file (environment issue)")


# === 4b. Load Expenses ===
def load_expenses():
    expenses = []

    try:
        file = open("expenses.csv", "r")
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

        file.close()

    except:
        print("No old file found. Starting fresh.")

    return expenses


# === 5. Main Menu ===
def main():
    global expenses, monthly_budget

    expenses = load_expenses()

    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Set Budget")
        print("4. Track Budget")
        print("5. Save and Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            monthly_budget = set_budget()

        elif choice == "4":
            track_budget(expenses, monthly_budget)

        elif choice == "5":
            save_expenses(expenses)
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice!")


# Run
main()