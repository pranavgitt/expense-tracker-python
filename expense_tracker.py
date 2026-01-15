from transaction import Transaction
import pandas as pd
import csv
import os 

class ExpenseTracker:
    def __init__(self):
        self.transactions = []   # list of Transaction objects

    def add_transaction(self, transaction: Transaction):
        self.transactions.append(transaction)

    def show_all(self):

        print("\n--- All Transactions ---")
        for t in self.transactions:
            print(t)

    def get_balance(self):
        income = 0
        expense = 0

        for t in self.transactions:
            if t.t_type == "income":
                income += t.amount
            elif t.t_type == "expense":
                expense += t.amount

        balance = income - expense
        return income, expense, balance
    
    def save_to_csv(self, filename="transactions.csv"):
        """Append transactions to CSV without deleting previous ones."""

        if not self.transactions:
            print("⚠️ No transactions to save.")
            return

        file_exists = os.path.isfile(filename)

        print("📌 Saving CSV at:", os.path.abspath("transactions.csv"))


        with open(filename, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Write header only if file doesn't exist or is empty
            if (not file_exists) or (os.path.getsize(filename) == 0):
                writer.writerow(["id", "date", "type", "category", "amount", "note"])

            for t in self.transactions:
                writer.writerow([t.id, t.date, t.t_type, t.category, t.amount, t.note])

        print(f"✅ Appended {len(self.transactions)} transactions to '{filename}'")

    def load_from_csv(self, filename="transactions.csv"):
        """Load transactions from CSV into self.transactions (dedupe by id)."""

        if not os.path.exists(filename):
            print("⚠️ CSV file not found. Nothing to load.")
            return

        self.transactions = []
        seen_ids = set()   # to track duplicates

        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                tx_id = row["id"]

                # ✅ skip duplicates
                if tx_id in seen_ids:
                    continue

                seen_ids.add(tx_id)

                t = Transaction(
                    amount=float(row["amount"]),
                    t_type=row["type"],
                    category=row["category"],
                    note=row.get("note", ""),
                    date=row["date"]
                )
                t.id = tx_id
                self.transactions.append(t)

        print(f"✅ Loaded {len(self.transactions)} unique transactions from '{filename}'")


        #Here we writing a function to delete row in csv by id.

    def delete_transaction_by_id(self, target_id, filename="transactions.csv"):
        """Delete a transaction from memory and update CSV."""
        
        target_id = target_id.strip()
        found = False

        # 1) Delete from in-memory list
        new_list = []
        for t in self.transactions:
            if t.id == target_id:
                found = True
                continue
            new_list.append(t)

        if not found:
            print("❌ Transaction ID not found.")
            return

        self.transactions = new_list
        print(f"✅ Deleted from memory: {target_id}")

        # 2) Rewrite CSV from updated list
        self._rewrite_csv(filename)
        print("✅ CSV updated successfully.")

    def _rewrite_csv(self, filename="transactions.csv"):
        """Rewrite full CSV file from self.transactions (private helper)."""

        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # header
            writer.writerow(["id", "date", "type", "category", "amount", "note"])

            # rows
            for t in self.transactions:
                writer.writerow([t.id, t.date, t.t_type, t.category, t.amount, t.note])







        
                
        