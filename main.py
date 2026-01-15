from transaction import Transaction
from expense_tracker import ExpenseTracker

tracker = ExpenseTracker()

while True:
    print("\n==== Expense Tracker ====")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Show Summary")
    print("4. save to csv")
    print("5. load data from csv")
    print("6. Delete the row by its id")
    print("7. Exit")

    choice = input("Choose option: ").strip()

    if choice == "1":
        amount = float(input("Enter amount: "))
        t_type = input("Type (income/expense): ").strip().lower()
        category = input("Category: ").strip()
        note = input("Note (optional): ").strip()

        t = Transaction(amount, t_type, category, note)
        tracker.add_transaction(t)

        print("✅ Transaction added!")
        print(t)

    elif choice == "2":
        tracker.show_all()

    elif choice == "3":
        income, expense, balance = tracker.get_balance()
        print("\n--- Summary ---")
        print(f"Total Income : ₹{income}")
        print(f"Total Expense: ₹{expense}")
        print(f"Balance      : ₹{balance}")
       
    elif choice == "4":
        tracker.save_to_csv("transactions.csv")

    elif choice == "5":
        tracker.load_from_csv()

    elif choice == "6":
        target_id = input("Enter transaction ID to delete: ")
        tracker.delete_transaction_by_id(target_id, "transactions.csv")


    elif choice == "7":
        print("👋 Exiting...")

    else:
        print("❌ Invalid option. Try again.")
