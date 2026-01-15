#Here we are going to create Transaction class 

# class Transaction:
#     def __init__(self, amount, amt_type, date, note, transactions):
#         self.a = amount
#         self.t = amt_type
#         self.d = date
#         self.n = note
#         self.transactions = []


#         self.date = datetime.now().strftime("%Y-%m-%d")

from datetime import datetime
import uuid


class Transaction:
    def __init__(self, amount, t_type, category, note="", date=None):
            self.id = str(uuid.uuid4())[:8]   # short unique ID
            self.amount = float(amount)
            self.t_type = t_type.lower()      # "income" or "expense"
            self.category = category.title()   #'Food' , 'Travel' etc.
            self.note = note

            # If date not given, use today's date
            if date is None:
                self.date = datetime.now().strftime("%Y-%m-%d")
            else:
                self.date = date


    def to_dict(self):
        """Convert object to dictionary (useful for JSON saving)."""
        return {
            "id": self.id,
            "amount": self.amount,
            "t_type": self.t_type,
            "category": self.category,
            "note": self.note,
            "date": self.date
        }
    
    @classmethod
    def from_dict(cls, data):
        """Re-create Transaction object from dictionary (useful for loading JSON)."""
        obj = cls(
            amount=data["amount"],
            t_type=data["t_type"],
            category=data["category"],
            note=data.get("note", ""),
            date=data.get("date")
        )
        obj.id = data["id"]  # preserve original ID
        return obj

    def __str__(self):
        """Nice printing format in CLI."""
        sign = "+" if self.t_type == "income" else "-"
        return f"[{self.id}] {self.date} | {self.category:<10} | {sign}₹{self.amount:.2f} | {self.note}"




# transactions = []

# while True:
#     print("\n--- Add Transaction ---")
    
#     amount = float(input("Enter amount: "))
#     t_type = input("Type (income/expense): ").strip().lower()
#     category = input("Category: ").strip()
#     note = input("Note (optional): ").strip()

#     # create object and store in list
#     t = Transaction(amount, t_type, category, note)
#     transactions.append(t)

#     print("\n✅ Transaction added!")
#     print(t)   # prints using __str__

#     choice = input("\nAdd another? (y/n): ").strip().lower()
#     if choice != "y":
#         break


# print("\n--- All Transactions ---")
# for tr in transactions:
#     print(tr)

