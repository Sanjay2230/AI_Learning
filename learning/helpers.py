import math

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
    return min(numbers), max(numbers), format(sum(numbers) / len(numbers), ".1f")
