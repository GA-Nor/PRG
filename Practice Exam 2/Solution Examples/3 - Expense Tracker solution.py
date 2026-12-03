"""Example solution for the Expense Tracker task."""

from expense_tracker import ExpenseTracker

tracker = ExpenseTracker(100)
tracker.add_expense(25)
tracker.add_expense(50)
tracker.add_expense(40)
tracker.add_expense(-5)
tracker.show_summary()
print("Expenses over 30:", tracker.get_expenses_over(30))
