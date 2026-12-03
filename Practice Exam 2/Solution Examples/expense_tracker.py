class ExpenseTracker:
    def __init__(self, budget):
        self.budget = budget
        self.expenses = []

    def add_expense(self, amount):
        if amount <= 0:
            print("Error: expense must be positive.")
        else:
            self.expenses.append(amount)

    def get_total(self):
        return sum(self.expenses)

    def get_expenses_over(self, minimum):
        result = []
        for expense in self.expenses:
            if expense > minimum:
                result.append(expense)
        return result

    def show_summary(self):
        total = self.get_total()
        print("Expenses:", len(self.expenses))
        print("Total:", total)
        if total <= self.budget:
            print("Remaining:", self.budget - total)
        else:
            print("Over budget:", total - self.budget)
