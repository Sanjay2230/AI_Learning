
from expense_models import ExpenseBook
from expense_models import Expense
from storage import save_expenses
from storage import load_expenses
from storage import delete_file
from helpers import ask_float

exp_book = load_expenses("expenses.csv")
def show_menu():
    menu_items = ["Add expense", "List", "Total", "Biggest", "Quit", "Delete"]
    for i, item in enumerate(menu_items):
        print(f"{i+1}. {item}")

def add_expense():
    name = input("Enter the expense name: ")
    amount = ask_float("Enter the expense amount: ")
    category = input("Enter the expense category: ")
    try:
        exp_book.add(Expense(name=name, amount=amount, category=category))
        save_expenses(exp_book, "expenses.csv")
    except ValueError as e:
        print(e)
def show_exp_list():
    exp_list = exp_book.expenses
    if len(exp_list) > 0:
        for item in exp_book.expenses:
            print(f"{item}")
    else:
        print("No expenses yet")

def show_totals():
    if len(exp_book.expenses) > 0:
        print(f"Overall Total: {exp_book.total():.2f}")
        print(f"Total by category: ")
        for category, total in exp_book.totals_by_category().items():
            print(f" {category}: {total:.2f}")
    else:
        print("No expenses yet")
    

def show_biggest():
    if len(exp_book.expenses) > 0:
        try:
            print(f"Biggest expense: {exp_book.biggest()}")
        except ValueError as e:
            print(e)
    else:
        print("No expenses yet")
    

def main():
    show_menu()
    while True:
        command = input("Choose the option: ")
        if command == "Add expense" or command == "1":
            add_expense()
        elif command == "List" or command == "2":
            show_exp_list()
        elif command == "Total" or command == "3":
            show_totals()
        elif command == "Biggest" or command == "4":
            show_biggest()
        elif command == "Quit" or command == "5":
            print("Goodbye!!")
            break
        elif command == "Delete" or command == "6":
            delete_confirm = input("Type YES to delete all expenses: ")
            if delete_confirm.lower() == "yes":
                delete_file("expenses.csv")
                exp_book.expenses.clear()
            else:
                print("File deletion was cancelled")
        else:
            print("Invalid choice")


main()