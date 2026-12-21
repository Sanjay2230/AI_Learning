from expense_models import Expense
from expense_models import ExpenseBook
from storage import save_expenses
from storage import load_expenses
import csv

filepath = "test_data.csv"
test_file = "test_bad.csv"

def make_sample_book():
    expense_book = ExpenseBook()
    expense_book.add(Expense("Tea", category="Beverages", amount=29))
    expense_book.add(Expense("Apple", category="Fruits", amount=26.5))
    expense_book.add(Expense("Boost", category="Beverages", amount=1))
    expense_book.add(Expense("Lays", amount=10))
    return expense_book


def test_round_trip():
    book = make_sample_book()
    save_expenses(book, "test_data.csv")
    exp_book = load_expenses("test_data.csv")
    #loaded exp len
    assert len(exp_book.expenses) == 4

    #loaded exp total
    # assert round(exp_book.total()) == 66.5

    first_expense = exp_book.expenses[0]
    last_expense = exp_book.expenses[-1]

    #loaded exp first data 
    assert first_expense.name == "Tea"
    assert first_expense.category == "Beverages"
    assert first_expense.amount == 29.0

    #loaded exp last data
    assert last_expense.category == "General"

    #opening invalid file
    try:
        load_expenses("test_bad.csv")
    except FileNotFoundError as e:
        print(e)

    #Adding static data directly to the file
    with open("test_data_invalid.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "amount", "category"])
        writer.writerow(["Tea", 29, "Beverages"])
        writer.writerow(["Pen", "abc", "Fancy"])
        writer.writerow(["Gum", -5, "Snacks"])
        writer.writerow(["", 10, "General"])

    test_book = load_expenses("test_data.csv")
    assert len(test_book.expenses) == 1
    assert round(test_book.total()) == 29.0


test_round_trip()
    

# save_expenses(expense_book)

# book = load_expenses()

# assert round(book.total(), 2) == 66.50

# assert book.totals_by_category() == {"Beverages": 30.0, "Fruits": 26.5, "General": 10.0}