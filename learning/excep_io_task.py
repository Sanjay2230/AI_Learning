#Prediction
#
# try:
#     print(int("42"))
#     print(int("abc"))
#     print("after")
# except ValueError:
#     print("bad number")
# print("done")
#
# Expected print flow
#
# 42
# bad number
# done
# after -> skipped, due to conversion issue of abc -> int

from helpers import min_max_avg
from helpers import ask_int
from helpers import is_prime
import csv

#is_prime
assert is_prime(1) == False
assert is_prime(2) == True
assert is_prime(17) == True
assert is_prime(18) == False

#min_max_avg
try:
    low, high, avg = min_max_avg([])
    assert round(avg, 1) == 80.0
except ValueError as e:
    print(e)



#ask_int
value = ask_int("Enter the value: ")
print(value)

#File read, write
with open("todo.txt", "w") as f:
    f.write("Learn python\n")
    f.write("Build project\n")
    f.write("Push to github\n")

with open("todo.txt", "a") as f:
    f.write("Fetch from github\n")

with open("todo.txt", "r") as f:
    for i, line in enumerate(f):
        print(f"{i+1}. {line.strip()}")

#CSV Read, write
with open("expenses.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "Amount"])
    writer.writerow(["Sanjay", 29])
    writer.writerow(["Livya", 26.5])
    writer.writerow(["Unknown", 1])

with open("expenses.csv", newline="") as f:
    reader = csv.DictReader(f)
    total = 0.0
    for row in reader:
        try:
            total += float(row["Amount"])
        except ValueError:
            print(f"Skipping the this row {row} due to invalid amount")

    print(f"Total is: {round(total, 2)}")


try:
    with open("missing.csv", newline="") as f:
        reader = csv.DictReader(f)
except FileNotFoundError:
    print(f"File {f.name} not exists")














