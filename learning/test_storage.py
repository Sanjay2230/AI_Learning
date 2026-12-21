from expense_models import Expense
from expense_models import ExpenseBook
from storage import save_expenses
from storage import load_expenses

filepath = "expenses.csv"
test_file = "test_data.csv"

expense_book = ExpenseBook()
expense_book.add(Expense("Tea", category="Beverages", amount=29))
expense_book.add(Expense("Apple", category="Fruits", amount=26.5))
expense_book.add(Expense("Boost", category="Beverages", amount=1))
expense_book.add(Expense("Lays", amount=10))