from expense_models import Expense
from expense_models import ExpenseBook
from storage import save_expenses
from storage import load_expenses
from storage import book_header
import csv
import os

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
    empty_book = ExpenseBook()
    book = make_sample_book()
    save_expenses(book, "test_data.csv")
    save_expenses(book, "test_data.csv")
    save_expenses(empty_book, "empty_test_data.csv")
    exp_book = load_expenses("test_data.csv")
    empty_exp_book = load_expenses("empty_test_data.csv")
    
    #loaded exp len
    assert len(exp_book.expenses) == 4
    assert len(empty_exp_book.expenses) == 0

    #loaded exp total
    assert round(exp_book.total(), 2) == 66.5

    first_expense = exp_book.expenses[0]
    last_expense = exp_book.expenses[-1]

    #loaded exp first data 
    assert first_expense.name == "Tea"
    assert first_expense.category == "Beverages"
    assert first_expense.amount == 29.0

    #loaded exp last data
    assert last_expense.category == "General"

    #Header of csv file
    assert book_header("test_data.csv") == "name,amount,category"


def test_missing_file():
    bad_book = load_expenses("test_bad.csv")
    assert len(bad_book.expenses) == 0

def test_bad_rows():
    #Adding static data directly to the file
    with open("test_data_invalid.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "amount", "category"])
        writer.writerow(["Tea", 29, "Beverages"])
        writer.writerow(["Pen", "abc", "Fancy"])
        writer.writerow(["Gum", -5, "Snacks"])
        writer.writerow(["", 10, "General"])

    test_book = load_expenses(filename="test_data_invalid.csv")
    assert len(test_book.expenses) == 1
    assert round(test_book.total(), 2) == 29.0


def delete_file_if_exists(filename):
    if os.path.exists(filename):
        os.remove(filename)


test_round_trip()
test_missing_file()
test_bad_rows()
print("All storage test passed")
delete_file_if_exists("test_data_invalid.csv")
delete_file_if_exists("test_data.csv")
