# def greet(name, greeting="Hello"):
#     return f"{greeting}, {name}!"

# print(greet("Sanjay")) -> Hello, Sanjay!
# print(greet("Sanjay", "Hi")) -> Hi, Sanjay!
# print(greet(greeting="Hey", name="Sanjay")) -> Hey, Sanjay!

from helpers import is_prime
from helpers import count_vowels
from helpers import min_max_avg

assert is_prime(0) == False
assert count_vowels("Hello world") == 3
assert count_vowels("") == 0
low, high, avg = min_max_avg([72,85,90,65,88])
print(low, high, f"{avg:.f}")
print("All tests passed")