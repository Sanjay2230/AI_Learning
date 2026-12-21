from expense_models import Expense
from expense_models import ExpenseBook
import csv


def save_expenses(expense_book: ExpenseBook, filename = "expenses.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "amount", "category"])
        for expense in expense_book.expenses:
            writer.writerow([expense.name, expense.amount, expense.category])

def load_expenses(filename = "expenses.csv"):
    book = ExpenseBook()
    try:
        with open(filename, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    book.add(Expense(row["name"], category=row["category"], amount=float(row["amount"])))
                except ValueError as e:
                    print(e)
    except FileNotFoundError:
        print("File was not exists")
    
    return book


    


