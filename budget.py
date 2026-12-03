#2nd Class - Budget with methods to check if over budget, remaining, % used, status message and validation of budget and month
# Fields are month and the budget limit

class Budget:
    def __init__(self, month="", budget_limit=0):
        self.month = month # e.g. "2026-12"
        self.budget_limit = budget_limit # e.g. 15000

    def is_valid(self):
        if len(self.month) != 7 or self.month[4] != "-":
            return False, "Month must be YYYY-MM e.g. 2026-12!"
        if self.budget_limit <= 0: # Budget must be more than 0
            return False, "Budget must be more than 0!"
        return True, "Valid!"

    # Method checks whether one is within the budget
    def is_over_budget(self, total_spent):
        return total_spent > self.budget_limit

    # Method that shows how much is left
    def get_remaining(self, total_spent):
        return self.budget_limit - total_spent

    # Method that calculates the percentage of the budget used
    def get_percentage_used(self, total_spent):
        if self.budget_limit == 0:
            return 0
        return (total_spent / self.budget_limit) * 100

    # Method that returns a status message
    def get_status(self, total_spent):
        if total_spent > self.budget_limit:
            return "OVER BUDGET"
        else:
            return "WITHIN BUDGET"