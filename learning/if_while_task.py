print("Prediction for Task: \n" 
"(7 // 2, 7 % 2, 7 / 2, 2 ** 3) is -> 3, 1, 3.5, 8 \n" 
"(ab*3) is -> ababab \n" 
"(10 > 5 and not (3 > 4)) is -> True")


print("Task A: Temperature")
celcius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celcius * 9/5) + 32
print(f"{celcius} Celsius is equal to {fahrenheit:.1f} Fahrenheit.")


print("Task B: FizzBuzz")
for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)


print("Task C: Vowels")
sentance = input("Enter a sentence: ")
vowels = "aeiou"
count = 0
for ch in sentance:
    if ch.lower() in vowels:
        count += 1
print(count)

print("Task D: Digit Sum")
data = int(input("Enter a number: "))
total = 0
while data > 0:
    digit = data % 10
    total += digit
    data //= 10
print(f"The sum of the digits is: {total}")

print("\n Task E: Multiplication Table")
value = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{value} x {i} = {value * i}")