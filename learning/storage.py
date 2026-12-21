from expense_models import Expense
from expense_models import ExpenseBook
import csv

filepath = "expenses.csv"

expense_book = ExpenseBook()
expense_book.add(Expense("Tea", category="Beverages", amount=29))
expense_book.add(Expense("Apple", category="Fruits", amount=26.5))
expense_book.add(Expense("Boost", category="Beverages", amount=1))
expense_book.add(Expense("Lays", amount=10))

def save_expenses(expense_book: Expense, filename):
    try:
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Amount", "Category"])
            for book in expense_book:
                writer.writerow([book.name, book.amount, book.category])
    except FileNotFoundError:
        raise("File was not exists")

def load_expenses(expense_book: Expense, filename):
    book = ExpenseBook()
    try:
        with open(filename, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row.amount = float(row.amount)
                book.add(row)
        return book
    except FileNotFoundError:
        raise("File was not exists")

#save the expenses.csv file
try:
    save_expenses(expense_book.expenses, filepath)
except FileNotFoundError as e:
    print(e)

#save the expenses.csv file
try:
    load_expenses(expense_book.expenses, filepath)
except FileNotFoundError as e:
    print(e)
    


