# Debt Tracker - Track who you owe / who owes you

class Debt:
    def __init__(self, id=None, person="", amount=0, type="I OWE", date="", is_paid=0, note=""):
        self.id = id
        self.person = person # e.g. "Brian"
        self.amount = amount # e.g. 500
        self.type = type # "I OWE" = you owe them, "THEY OWE" = they owe you
        self.date = date # e.g. "2026-12-03"
        self.is_paid = is_paid # 0 = Not paid, 1 = Paid
        self.note = note # e.g. "For lunch"

    def is_valid(self):
        if self.person.strip() == "":
            return False, "Person name cannot be empty!"
        if self.type not in ["I OWE", "THEY OWE"]:
            return False, "Type must be I OWE or THEY OWE!"
        if self.amount <= 0:
            return False, "Amount must be more than 0!"
        if self.date.strip() == "":
            return False, "Date cannot be empty!"
        return True, "Valid!"

    def get_status(self):
        if self.is_paid == 1:
            return "PAID"
        else:
            return "UNPAID"

    def mark_as_paid(self):
        self.is_paid = 1
        return "Debt cleared!"
