class ExpenseTracker:
    def __init__(self, budget=100):
        self.expenses = []
        self.budget = budget

    def add_expense(self, amount):
        if amount <= 0:
            print("Error: expense must be positive.")
            return
        else:
            self.expenses.append(amount)
            print(f"Added expense: {amount}")

    def get_total(self):
        return sum(self.expenses)

    def get_expenses_over(self, minimum):
        return [expense for expense in self.expenses if expense > minimum]

    def show_summary(self):
        total = self.get_total()
        print(f"Expenses: {len(self.expenses)}")
        print(f"Total: {total}")
        print(f"Over budget: {self.get_total() - self.budget}")
        print(f"Expenses over 30: {self.get_expenses_over(30)}")