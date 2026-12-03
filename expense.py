# expense class - title, category, amount, date, note(fields)
class Expense:
    def __init__(self, id, title, category, amount, date, note):
        self.id = id
        self.title = title
        self.category = category
        self.amount = amount
        self.date = date
        self.note = note

    def is_valid(self):
        allowed = ["Food", "Transport", "Airtime", "Rent", "Data", "Other"]
        if self.title.strip() == "":
            return False, "Title cannot be empty!"
        if self.category not in allowed:
            return False, "Invalid category!"
        if self.amount <= 0:
            return False, "Amount must be more than 0!"
        if self.date.strip() == "":
            return False, "Date cannot be empty!"
        return True, "Valid!"

    def is_big_expense(self):
        return self.amount >= 1000