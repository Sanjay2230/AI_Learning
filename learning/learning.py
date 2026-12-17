def add(a, b):
    return a + b

print(add(2,7))

def greeting(name, greet = "Hello"):
    return f"{greet}, {name}"

print(greeting("Sanjay"))
print(greeting("Sanjay", "Hi"))
print(greeting(greet = "Hey", name = "Sanjeev"))

def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([7,3,25])
print(f"{low}, {high}")
print(low, high)

def average(numbers: list) -> float:
    return sum(numbers) / len(numbers)

print(f"{average([5,8,6])}:.3f")