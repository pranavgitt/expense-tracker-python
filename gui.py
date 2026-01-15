import tkinter as tk
from tkinter import ttk, messagebox

from transaction import Transaction
from expense_tracker import ExpenseTracker

class ExpenseTrackerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("800x500")

        self.tracker = ExpenseTracker()
        self.tracker.load_from_csv("transactions.csv")

        # ====== Input Frame ======
        input_frame = tk.Frame(root)
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Amount:").grid(row=0, column=0)
        self.amount_entry = tk.Entry(input_frame)
        self.amount_entry.grid(row=0, column=1)

        tk.Label(input_frame, text="Type:").grid(row=0, column=2)
        self.type_combo = ttk.Combobox(input_frame, values=["income", "expense"], state="readonly")
        self.type_combo.grid(row=0, column=3)
        self.type_combo.current(1)

        tk.Label(input_frame, text="Category:").grid(row=1, column=0)
        self.category_entry = tk.Entry(input_frame)
        self.category_entry.grid(row=1, column=1)

        tk.Label(input_frame, text="Note:").grid(row=1, column=2)
        self.note_entry = tk.Entry(input_frame)
        self.note_entry.grid(row=1, column=3)

        # ====== Buttons ======
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Add Transaction", command=self.add_transaction).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Delete Selected", command=self.delete_selected).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Save CSV", command=self.save_csv).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Reload CSV", command=self.reload_csv).grid(row=0, column=3, padx=5)

        # ====== Table ======
        self.tree = ttk.Treeview(root, columns=("id", "date", "type", "category", "amount", "note"), show="headings")
        self.tree.pack(fill="both", expand=True, pady=10)

        for col in ("id", "date", "type", "category", "amount", "note"):
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, width=120)

        self.refresh_table()

    def refresh_table(self):
        # clear table
        for item in self.tree.get_children():
            self.tree.delete(item)

        # insert transactions
        for t in self.tracker.transactions:
            self.tree.insert("", "end", values=(t.id, t.date, t.t_type, t.category, t.amount, t.note))

    def add_transaction(self):
        try:
            amount = float(self.amount_entry.get())
            t_type = self.type_combo.get()
            category = self.category_entry.get().strip()
            note = self.note_entry.get().strip()

            if not category:
                messagebox.showerror("Error", "Category cannot be empty.")
                return

            t = Transaction(amount, t_type, category, note)
            self.tracker.add_transaction(t)

            self.refresh_table()

            # clear inputs
            self.amount_entry.delete(0, tk.END)
            self.category_entry.delete(0, tk.END)
            self.note_entry.delete(0, tk.END)

        except ValueError:
            messagebox.showerror("Error", "Amount must be a number.")

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a transaction to delete.")
            return

        values = self.tree.item(selected[0], "values")
        target_id = values[0]

        self.tracker.delete_transaction_by_id(target_id, "transactions.csv")
        self.refresh_table()

    def save_csv(self):
        self.tracker._rewrite_csv("transactions.csv")
        messagebox.showinfo("Saved", "Transactions saved to CSV!")

    def reload_csv(self):
        self.tracker.load_from_csv("transactions.csv")
        self.refresh_table()
        messagebox.showinfo("Reloaded", "CSV reloaded successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerGUI(root)
    root.mainloop()
