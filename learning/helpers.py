import math
from expense_models import ExpenseBook
from expense_models import Expense

#Check prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
        
    return True


def count_vowels(text):
    count = 0
    vowels = ['a', 'e', 'i', 'o', 'u']
    for ch in text:
        if ch.lower() in vowels:
            count += 1
    return count

def min_max_avg(numbers):
    if not numbers:
        raise ValueError("List cannot be empty")
    return min(numbers), max(numbers), float(sum(numbers) / len(numbers))
        
        
def ask_int(prompt) -> int:
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Please enter number")

def ask_float(prompt) -> float:
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Please enter number in decimal value")


