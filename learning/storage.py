from expense_models import Expense
from expense_models import ExpenseBook
import csv
import os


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
                    print(f"Row: {row} -> {e}")
    except FileNotFoundError:
        print(f"File: {filename} was not exists")
    
    return book

def book_header(filename):
    try:
        with open(filename) as f:
            return f.readline().strip()            
    except FileNotFoundError:
        print("File not exists")

def delete_file(filename):
    if os.path.exists(filename):
        os.remove(filename)
        print("File deleted..!")
    else:
        print("No file to delete..!")


    


