"""
EXPENSE TRACKER

Create a class called ExpenseTracker in a separate file. Its constructor
should take a budget and start with an empty list of expenses. Assume the
budget and expenses are whole numbers.

Add these methods:
- add_expense(amount): add a positive amount to the list. If the amount is
  zero or negative, print "Error: expense must be positive." and change nothing.
- get_total(): return the total of all expenses.
- get_expenses_over(minimum): return a new list of expenses greater than
  minimum. Do not change the stored list.
- show_summary(): print the number of expenses and their total. Then print
  the amount remaining if the total is within the budget, or the amount over
  budget if it exceeds the budget. Use get_total() to calculate the total.
- Create the tracker with the value 100.

Use the code below to test your class.

EXPECTED OUTPUT:
Error: expense must be positive.
Expenses: 3
Total: 115
Over budget: 15
Expenses over 30: [50, 40]
"""
#

#
tracker.add_expense(25)
tracker.add_expense(50)
tracker.add_expense(40)
tracker.add_expense(-5)
tracker.show_summary()
print("Expenses over 30:", tracker.get_expenses_over(30))
