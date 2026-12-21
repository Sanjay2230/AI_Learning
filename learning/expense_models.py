from collections import defaultdict

class Expense:
    amount: float
    name: str
    def __init__(self, name, amount, category="General"):
        if amount <= 0:
            raise ValueError(f"Due to invalid amount expense {name} was rejected")
        if name == "":
            raise ValueError(f"Due to invalid name expense within category {category}, amount {amount} is rejecteds")
        self.name = name
        self.category = category
        self.amount = amount

    def describe(self):
        return f"{self.name}, {self.amount:.2f}"

    def __str__(self):
        return f"{self.name} ({self.category}): {self.amount:.2f}"


class ExpenseBook:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)

    def total(self):
        return sum([e.amount for e in self.expenses])

    def totals_by_category(self):
        totals = defaultdict(float)
        for exp in self.expenses:
            totals[exp.category] += exp.amount
        return dict(totals)
        

    def biggest(self):
        if len(self.expenses) == 0:
            raise ValueError("There was no expenses recorded yet")
        return max(self.expenses, key=lambda e: e.amount)

