# class Counter:
#     def __init__(self):
#         self.count = 0
#     def increment(self):
#         self.count += 1

# a = Counter()
# b = Counter()
# a.increment()
# a.increment()
# b.increment()
# print(a.count, b.count) -> 2,1


from expense_models import Expense
from expense_models import ExpenseBook
from storage import save_expenses

filepath = "files/expenses.csv"

expense_book = ExpenseBook()
empty_book = ExpenseBook()
expense_book.add(Expense("Tea", category="Beverages", amount=29))
expense_book.add(Expense("Apple", category="Fruits", amount=26.5))
expense_book.add(Expense("Boost", category="Beverages", amount=1))
expense_book.add(Expense("Lays", amount=10))

save_expenses(expense_book = expense_book)

#total
assert round(expense_book.total(), 2) == 66.50

#total by category
assert expense_book.totals_by_category() == {"Beverages": 30.0, "Fruits": 26.5, "General": 10.0}

#biggest
top = expense_book.biggest()
assert top.amount == 29.0
assert top.name.strip() == "Tea"
print(f"Biggest: {top.name} ({top.amount})")

#negative
try:
    Expense("Biscuit", -3)
    assert False, "expected ValueError"
except ValueError:
    pass

try:
    Expense("", 14)
    assert False, "expected ValueError"
except ValueError:
    pass

#biggest with empty list
try:
    empty_book.biggest()
    assert False, "expected ValueError"
except ValueError as e:
    pass

